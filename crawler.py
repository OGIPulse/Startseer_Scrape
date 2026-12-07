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
AUTH_EVENTS = []

def safe_name(url: str) -> str:
    p = urlparse(url)
    raw = (p.netloc + p.path).strip("/")
    raw = re.sub(r"[^A-Za-z0-9._/-]+", "_", unquote(raw)) or "home"
    if p.query: raw += "_" + hashlib.sha1(p.query.encode()).hexdigest()[:8]
    return raw[:180]

def allowed(url: str) -> bool:
    p = urlparse(url)
    return p.scheme == "https" and (p.hostname or "").lower() in ALLOWED_HOSTS

async def auth_frames(page):
    """Return the top-level page and all current child frames."""
    return list(page.frames)


async def visible_login_input(page):
    """Find a visible non-password input in the main document or any iframe."""
    for frame in await auth_frames(page):
        try:
            inputs = frame.locator("input")
            count = await inputs.count()
            for i in range(min(count, 30)):
                field = inputs.nth(i)
                try:
                    if not await field.is_visible():
                        continue
                    typ = (await field.get_attribute("type") or "text").lower()
                    if typ in {"hidden", "password", "submit", "button", "checkbox", "radio", "file"}:
                        continue
                    return frame, field
                except Exception:
                    continue
        except Exception:
            continue
    return None, None


async def visible_password_input(page):
    for frame in await auth_frames(page):
        try:
            field = frame.locator('input[type="password"]').first
            if await field.is_visible():
                return frame, field
        except Exception:
            continue
    return None, None


async def click_named_button(frame, names):
    for name in names:
        try:
            button = frame.get_by_role("button", name=re.compile(name, re.I)).first
            if await button.is_visible(timeout=500):
                await button.click()
                return True
        except Exception:
            pass
    for selector in ['input[type="submit"]', 'button[type="submit"]']:
        try:
            button = frame.locator(selector).first
            if await button.is_visible(timeout=500):
                await button.click()
                return True
        except Exception:
            pass
    return False


async def save_auth_diagnostics(page, reason):
    """Save a privacy-conscious page snapshot without input values or full HTML."""
    diag = OUTPUT / "diagnostics"
    diag.mkdir(parents=True, exist_ok=True)
    details = {"reason": reason, "page_url": page.url, "frames": [], "network_and_console_events": AUTH_EVENTS[-100:]}
    try:
        details["auth_app_state"] = await page.evaluate("""() => {
            const root = document.querySelector('#auth-app');
            const scripts = Array.from(document.scripts).map(s => ({src: s.src, loaded: !!s.src}));
            const resources = performance.getEntriesByType('resource')
                .filter(r => /sso\\.solo\\.cloud|\\/js\\//i.test(r.name))
                .slice(-60).map(r => ({name: r.name, duration_ms: Math.round(r.duration), transfer_size: r.transferSize || 0}));
            return {
                ready_state: document.readyState,
                root_exists: !!root,
                root_children: root ? root.childElementCount : 0,
                root_text: root ? (root.innerText || '').slice(0, 1500) : '',
                scripts,
                resources
            };
        }""")
    except Exception as exc:
        details["auth_app_state_error"] = str(exc)
    for index, frame in enumerate(await auth_frames(page)):
        item = {"index": index, "url": frame.url, "inputs": [], "buttons": []}
        try:
            item["title"] = await frame.title()
        except Exception:
            item["title"] = ""
        try:
            inputs = frame.locator("input")
            for i in range(min(await inputs.count(), 40)):
                el = inputs.nth(i)
                try:
                    item["inputs"].append({
                        "type": await el.get_attribute("type"),
                        "name": await el.get_attribute("name"),
                        "id": await el.get_attribute("id"),
                        "placeholder": await el.get_attribute("placeholder"),
                        "aria_label": await el.get_attribute("aria-label"),
                        "visible": await el.is_visible(),
                    })
                except Exception:
                    pass
        except Exception:
            pass
        try:
            buttons = frame.locator("button")
            for i in range(min(await buttons.count(), 30)):
                el = buttons.nth(i)
                try:
                    item["buttons"].append({
                        "text": (await el.inner_text())[:120],
                        "type": await el.get_attribute("type"),
                        "visible": await el.is_visible(),
                    })
                except Exception:
                    pass
        except Exception:
            pass
        try:
            item["body_text"] = (await frame.locator("body").inner_text())[:3000]
        except Exception:
            item["body_text"] = ""
        details["frames"].append(item)
    (diag / "auth_debug.json").write_text(json.dumps(details, indent=2), encoding="utf-8")
    try:
        await page.screenshot(
            path=str(diag / "auth_page.png"),
            full_page=True,
            timeout=15000,
            style="input, textarea { color: transparent !important; text-shadow: none !important; }",
        )
    except Exception:
            pass


async def authenticate(page):
    """Authenticate through Solo SSO after its JavaScript application has rendered."""
    AUTH_EVENTS.clear()
    page.on("console", lambda msg: AUTH_EVENTS.append({"type": "console", "level": msg.type, "text": msg.text[:500]}))
    page.on("pageerror", lambda exc: AUTH_EVENTS.append({"type": "pageerror", "text": str(exc)[:1000]}))
    page.on("requestfailed", lambda req: AUTH_EVENTS.append({
        "type": "requestfailed", "url": req.url[:700],
        "failure": (req.failure or "unknown")[:500]
    }))
    page.on("response", lambda resp: AUTH_EVENTS.append({
        "type": "response", "status": resp.status, "url": resp.url[:700]
    }) if urlparse(resp.url).hostname in {"sso.solo.cloud"} and (
        "/js/" in resp.url or "/assets/" in resp.url or resp.status >= 400
    ) else None)

    await page.goto(START_URL, wait_until="domcontentloaded", timeout=60000)
    # Solo Auth is a JavaScript SPA. The initial HTML contains an empty #auth-app
    # mount point; the Login form is injected only after its deferred bundles run.
    try:
        await page.wait_for_load_state("load", timeout=20000)
    except Exception:
        AUTH_EVENTS.append({"type": "wait", "text": "Timed out waiting for window load; continuing to SPA render wait."})
    try:
        await page.wait_for_function(
            """() => {
                const root = document.querySelector('#auth-app');
                return !!root && (root.childElementCount > 0 || (root.innerText || '').trim().length > 0);
            }""",
            timeout=30000,
        )
        await page.wait_for_timeout(1500)
    except Exception:
        AUTH_EVENTS.append({"type": "wait", "text": "Solo #auth-app did not render within 30 seconds."})
        await page.wait_for_timeout(2000)

    if not USERNAME or not PASSWORD:
        raise RuntimeError("Missing ROGII_USERNAME or ROGII_PASSWORD repository secrets.")

    if urlparse(page.url).hostname in ALLOWED_HOSTS and not any(
        k in page.url.lower() for k in ("login", "signin", "sso")
    ):
        return

    # Solo's login widget may be hosted in a child iframe, so inspect all frames.
    login_frame, user = await visible_login_input(page)
    if user is None:
        await save_auth_diagnostics(page, "No visible non-password login input found")
        raise RuntimeError(
            f"Could not find a visible Login input in the Solo SSO page or its frames "
            f"(URL: {page.url!r}). Authentication diagnostics were saved to "
            "output/diagnostics/auth_debug.json and auth_page.png."
        )

    await user.fill(USERNAME)
    clicked = await click_named_button(login_frame, ["Next", "Continue"])
    if not clicked:
        await user.press("Enter")

    # The password page can replace the top-level document or load in a frame.
    password_frame = None
    password_field = None
    for _ in range(50):
        password_frame, password_field = await visible_password_input(page)
        if password_field is not None:
            break
        await page.wait_for_timeout(500)

    if password_field is None:
        await save_auth_diagnostics(page, "Password input did not appear after Login submission")
        raise RuntimeError(
            f"Solo SSO did not display a visible password input after submitting Login "
            f"(URL: {page.url!r}). See output/diagnostics/auth_debug.json and auth_page.png."
        )

    await password_field.fill(PASSWORD)
    clicked = await click_named_button(
        password_frame, ["Sign in", "Log in", "Login", "Continue", "Next"]
    )
    if not clicked:
        await password_field.press("Enter")

    await page.wait_for_timeout(4000)
    await page.goto(START_URL, wait_until="domcontentloaded", timeout=60000)
    await page.wait_for_timeout(2000)
    final_host = (urlparse(page.url).hostname or "").lower()
    if final_host not in ALLOWED_HOSTS or any(
        k in page.url.lower() for k in ("login", "signin", "sso", "/password")
    ):
        await save_auth_diagnostics(page, "Authentication did not reach the Knowledge Base")
        raise RuntimeError(
            f"Solo SSO did not grant access to the StarSteer Knowledge Base "
            f"(final URL: {page.url!r}). Check MFA, CAPTCHA, account approval, or credentials. "
            "See output/diagnostics/auth_debug.json and auth_page.png."
        )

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
