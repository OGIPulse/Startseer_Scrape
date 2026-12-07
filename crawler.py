from __future__ import annotations
import asyncio, csv, json, os, re, hashlib
from collections import deque
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag, unquote
from datetime import datetime, timezone
from bs4 import BeautifulSoup
from markdownify import markdownify as to_markdown
from playwright.async_api import async_playwright

START_URL = os.getenv("KB_START_URL", "https://kb.solo.cloud/StarSteer")
ALLOWED_HOSTS = {x.strip().lower() for x in os.getenv("KB_ALLOWED_HOSTS", "kb.solo.cloud").split(",") if x.strip()}
MAX_PAGES_RAW = os.getenv("MAX_PAGES", "5000").strip().replace("\\\\", "").replace("\\", "").strip()
try:
    MAX_PAGES = int(MAX_PAGES_RAW or "5000")
    if MAX_PAGES < 1:
        raise ValueError
except ValueError:
    print(f"WARNING: Invalid MAX_PAGES value {os.getenv('MAX_PAGES')!r}; using safe default 5000.", flush=True)
    MAX_PAGES = 5000
DELAY = float(os.getenv("CRAWL_DELAY", "0.8"))
OUTPUT = Path(os.getenv("OUTPUT_DIR", "output"))
USERNAME = os.getenv("ROGII_USERNAME", "")
PASSWORD = os.getenv("ROGII_PASSWORD", "")
ATTACHMENTS = {".pdf",".doc",".docx",".xls",".xlsx",".ppt",".pptx",".zip",".csv",".txt",".mp4",".webm"}
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")
OUTPUT.mkdir(parents=True, exist_ok=True)

def safe_name(url: str) -> str:
    p = urlparse(url)
    raw = (p.netloc + p.path).strip("/")
    raw = re.sub(r"[^A-Za-z0-9._/-]+", "_", unquote(raw)) or "home"
    if p.query: raw += "_" + hashlib.sha1(p.query.encode()).hexdigest()[:8]
    return raw[:180]

def allowed(url: str) -> bool:
    p = urlparse(url)
    return p.scheme == "https" and (p.hostname or "").lower() in ALLOWED_HOSTS

async def authenticate(page):
    await page.goto(START_URL, wait_until="domcontentloaded", timeout=60000)
    await page.wait_for_timeout(1500)
    if not USERNAME or not PASSWORD:
        raise RuntimeError("Missing ROGII_USERNAME or ROGII_PASSWORD repository secrets.")
    # If the knowledge base already opened as an authenticated session, continue.
    if urlparse(page.url).hostname in ALLOWED_HOSTS and not any(k in page.url.lower() for k in ("login","signin","sso")):
        return
    user_selectors = ['input[type="email"]','input[name*="email" i]','input[name*="user" i]','input[id*="email" i]','input[autocomplete="username"]']
    pass_selectors = ['input[type="password"]','input[name*="password" i]','input[autocomplete="current-password"]']
    user = None
    for s in user_selectors:
        try:
            loc=page.locator(s).first
            if await loc.is_visible(timeout=1200): user=loc; break
        except Exception: pass
    pwd = None
    for s in pass_selectors:
        try:
            loc=page.locator(s).first
            if await loc.is_visible(timeout=1200): pwd=loc; break
        except Exception: pass
    if not user or not pwd:
        raise RuntimeError("Could not identify the ROGII/SSO login form. MFA/CAPTCHA or a changed login page may require local interactive authentication.")
    await user.fill(USERNAME)
    await pwd.fill(PASSWORD)
    submitted=False
    for s in ['button[type="submit"]','input[type="submit"]','button:has-text("Sign in")','button:has-text("Log in")','button:has-text("Login")']:
        try:
            loc=page.locator(s).first
            if await loc.is_visible(timeout=1000): await loc.click(); submitted=True; break
        except Exception: pass
    if not submitted: await pwd.press("Enter")
    try: await page.wait_for_load_state("domcontentloaded", timeout=30000)
    except Exception: pass
    await page.wait_for_timeout(2500)
    if urlparse(page.url).hostname not in ALLOWED_HOSTS or any(k in page.url.lower() for k in ("login","signin")):
        raise RuntimeError("Authentication did not reach the StarSteer knowledge base. Check SSO, MFA, CAPTCHA and the configured secrets.")

async def main():
    queue=deque([START_URL]); seen=set(); failures=[]; pages=0; assets=0
    (OUTPUT/"pages").mkdir(exist_ok=True); (OUTPUT/"assets").mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True)
        context=await browser.new_context(accept_downloads=True, ignore_https_errors=False)
        page=await context.new_page()
        await authenticate(page)
        while queue and pages < MAX_PAGES:
            url=urldefrag(queue.popleft())[0]
            if url in seen or not allowed(url): continue
            seen.add(url)
            try:
                response=await page.goto(url, wait_until="domcontentloaded", timeout=60000)
                if response and response.status >= 400: raise RuntimeError(f"HTTP {response.status}")
                await page.wait_for_timeout(400)
                final_url=urldefrag(page.url)[0]
                if not allowed(final_url): continue
                html=await page.content()
                soup=BeautifulSoup(html,"html.parser")
                for tag in soup(["script","style","noscript","nav","footer"]): tag.decompose()
                title=(soup.title.get_text(" ",strip=True) if soup.title else final_url)
                md=to_markdown(str(soup), heading_style="ATX")
                stem=safe_name(final_url)
                (OUTPUT/"pages"/(stem+".md")).write_text(f"# {title}\n\nSource: {final_url}\n\n{md}",encoding="utf-8")
                (OUTPUT/"pages"/(stem+".html")).write_text(html,encoding="utf-8")
                links=[]
                for a in soup.find_all("a",href=True):
                    target=urldefrag(urljoin(final_url,a["href"]))[0]
                    if target.startswith(SKIP_SCHEMES): continue
                    ext=Path(urlparse(target).path).suffix.lower()
                    if allowed(target) and ext not in ATTACHMENTS and target not in seen: queue.append(target)
                    elif ext in ATTACHMENTS and urlparse(target).scheme=="https":
                        links.append(target)
                for i, asset_url in enumerate(dict.fromkeys(links)):
                    try:
                        resp=await context.request.get(asset_url,timeout=60000)
                        if not resp.ok: continue
                        data=await resp.body()
                        name=Path(urlparse(asset_url).path).name or f"attachment_{i}"
                        name=re.sub(r"[^A-Za-z0-9._-]","_",name)[:120]
                        dest=OUTPUT/"assets"/(hashlib.sha1(asset_url.encode()).hexdigest()[:10]+"_"+name)
                        dest.write_bytes(data); assets+=1
                    except Exception as e: failures.append({"url":asset_url,"error":str(e)})
                for img in soup.find_all("img",src=True):
                    src=urljoin(final_url,img["src"])
                    if not src.startswith("https://"): continue
                    try:
                        resp=await context.request.get(src,timeout=30000)
                        if resp.ok:
                            name=Path(urlparse(src).path).name or "image"
                            name=re.sub(r"[^A-Za-z0-9._-]","_",name)[:100]
                            dest=OUTPUT/"assets"/(hashlib.sha1(src.encode()).hexdigest()[:10]+"_"+name)
                            if not dest.exists(): dest.write_bytes(await resp.body()); assets+=1
                    except Exception as e: failures.append({"url":src,"error":str(e)})
                pages+=1
                print(f"[{pages}] {final_url}",flush=True)
                await asyncio.sleep(DELAY)
            except Exception as e:
                failures.append({"url":url,"error":str(e)})
                print(f"[ERROR] {url}: {e}",flush=True)
        await browser.close()
    report={"started_at":datetime.now(timezone.utc).isoformat(),"start_url":START_URL,"pages_saved":pages,"assets_saved":assets,"failed_items":len(failures),"remaining_queue":len(queue)}
    (OUTPUT/"index.json").write_text(json.dumps({"report":report,"visited":sorted(seen)},indent=2),encoding="utf-8")
    (OUTPUT/"crawl_report.md").write_text("# StarSteer KB crawl report\n\n"+ "\n".join(f"- **{k}:** {v}" for k,v in report.items()),encoding="utf-8")
    with (OUTPUT/"failed_pages.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["url","error"]); w.writeheader(); w.writerows(failures)
    if pages==0: raise RuntimeError("No pages were saved. Review authentication and crawl diagnostics.")
    print(json.dumps(report,indent=2))

if __name__=="__main__": asyncio.run(main())
