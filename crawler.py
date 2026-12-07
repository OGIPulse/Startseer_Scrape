from __future__ import annotations
import asyncio, csv, json, os, re, hashlib, gc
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
    MAX_PAGES = int(MAX_PAGES_RAW or "100")
    if MAX_PAGES < 1:
        raise ValueError
except ValueError:
    print(f"WARNING: Invalid MAX_PAGES value {os.getenv('MAX_PAGES')!r}; using safe default 100.", flush=True)
    MAX_PAGES = 100
# Run in small resumable batches to protect the hosted runner.
if MAX_PAGES > 100:
    print(f"WARNING: MAX_PAGES={MAX_PAGES} exceeds the safe batch cap; limiting this run to 100 pages.", flush=True)
    MAX_PAGES = 100
DELAY = float(os.getenv("CRAWL_DELAY", "0.8"))
OUTPUT = Path(os.getenv("OUTPUT_DIR", "documentation"))
USERNAME = os.getenv("ROGII_USERNAME", "")
PASSWORD = os.getenv("ROGII_PASSWORD", "")
ATTACHMENTS = {".pdf",".doc",".docx",".xls",".xlsx",".ppt",".pptx",".zip",".csv",".txt",".mp4",".webm",".mov",".m4v",".avi",".mp3",".wav",".m4a",".png",".jpg",".jpeg",".gif",".webp",".svg",".tif",".tiff"}
# Keep large media from exhausting runner memory or exceeding GitHub's file-size limit.
MAX_ASSET_BYTES = int(os.getenv("MAX_ASSET_BYTES", str(50 * 1024 * 1024)))
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")
OUTPUT.mkdir(parents=True, exist_ok=True)
AUTH_EVENTS = []

def safe_name(url: str) -> str:
    p = urlparse(url)
    raw = (p.netloc + p.path).strip("/")
    # Keep each page as one flat filename. URL path separators must not
    # become filesystem directories (e.g. kb.solo.cloud/StarSteer.md).
    raw = re.sub(r"[^A-Za-z0-9._-]+", "_", unquote(raw))
    raw = re.sub(r"_+", "_", raw).strip("._-") or "home"
    if p.query:
        raw += "_" + hashlib.sha1(p.query.encode()).hexdigest()[:8]
    return raw[:180]

def allowed(url: str) -> bool:
    p = urlparse(url)
    return p.scheme == "https" and (p.hostname or "").lower() in ALLOWED_HOSTS


async def save_asset(context, asset_url: str, fallback_name: str = "asset") -> bool:
    """Download one asset with a strict size guard; return True when newly saved."""
    if not asset_url.startswith("https://"):
        return False
    response = await context.request.get(asset_url, timeout=60000)
    if not response.ok:
        raise RuntimeError(f"HTTP {response.status} while downloading asset")
    declared_size = int(response.headers.get("content-length", "0") or 0)
    if declared_size > MAX_ASSET_BYTES:
        raise RuntimeError(f"Asset exceeds MAX_ASSET_BYTES ({declared_size} bytes)")
    data = await response.body()
    if len(data) > MAX_ASSET_BYTES:
        raise RuntimeError(f"Asset exceeds MAX_ASSET_BYTES ({len(data)} bytes)")
    raw_name = Path(urlparse(asset_url).path).name or fallback_name
    name = re.sub(r"[^A-Za-z0-9._-]", "_", raw_name)[:120]
    destination = OUTPUT / "assets" / (hashlib.sha1(asset_url.encode()).hexdigest()[:10] + "_" + name)
    if destination.exists():
        return False
    destination.write_bytes(data)
    return True

# Explicit StarSteer entry points confirmed by the user. Solo KB uses
# flat page URLs (not nested paths), so host-only filtering is NOT sufficient.
STARSTEER_ROOT_PATHS = {
    "/starsteer",
    "/starsteer+quick+start+guide",
    "/starsteer+manual",
    "/python+script+database",
    "/webinar+recordings",
    "/best+geosteering+practices",
    "/starsteer+what+s+new",
}
def in_starsteer_tree(url: str) -> bool:
    """Host gate for URLs discovered from StarSteer article-body links.

    Solo KB pages use flat URL paths, so path-prefix filtering would miss valid
    chapters. Scope is therefore established by the seven explicit seed pages
    plus links extracted only from recognized documentation-body containers.
    Global navigation, sidebars, breadcrumbs, and footer links are excluded.
    """
    return allowed(url)

def documentation_anchors(soup):
    """Return links inside the article/document body only; never site-wide navigation."""
    selectors = (
        "main", "article", '[role="main"]', "#content", "#main-content",
        ".wiki-content", ".page-content", ".article-content",
        ".main-content", ".markdown-body", ".document-content",
    )
    roots = []
    for selector in selectors:
        try:
            roots.extend(soup.select(selector))
        except Exception:
            pass
    # Deduplicate nested/overlapping content roots while preserving order.
    unique = []
    seen_ids = set()
    for root in roots:
        marker = id(root)
        if marker not in seen_ids:
            seen_ids.add(marker)
            unique.append(root)
    anchors = []
    seen_anchors = set()
    for root in unique:
        for anchor in root.find_all("a", href=True):
            marker = id(anchor)
            if marker not in seen_anchors and not is_global_navigation_link(anchor):
                seen_anchors.add(marker)
                anchors.append(anchor)
    return anchors

def is_global_navigation_link(anchor) -> bool:
    for parent in [anchor, *anchor.parents]:
        if getattr(parent, "name", None) in {"nav", "header", "footer", "aside"}:
            return True
        role = (getattr(parent, "get", lambda *_: "")("role", "") or "").lower()
        ident = " ".join([
            str(getattr(parent, "get", lambda *_: "")("id", "") or ""),
            " ".join(getattr(parent, "get", lambda *_: "")("class", []) or []),
        ]).lower()
        if role == "navigation" or any(word in ident for word in ("sidebar", "site-nav", "global-nav", "breadcrumb", "toolbar")):
            return True
    return False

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


async def detect_verification_challenge(page):
    """Detect common human-verification challenges; never attempt to solve or bypass them."""
    markers = []
    for frame in page.frames:
        u = (frame.url or "").lower()
        if any(host in u for host in (
            "recaptcha", "hcaptcha", "challenges.cloudflare.com", "turnstile"
        )):
            markers.append("verification iframe: " + u[:300])
    try:
        text = (await page.locator("body").inner_text(timeout=1500)).lower()
        for phrase in (
            "verify you are human", "verify that you are human",
            "i'm not a robot", "im not a robot", "security check",
            "complete the captcha", "captcha", "unusual traffic",
            "one-time passcode", "verification code", "authenticator",
            "approve sign-in", "multi-factor"
        ):
            if phrase in text:
                markers.append("page text contains: " + phrase)
    except Exception:
        pass
    return list(dict.fromkeys(markers))


async def wait_for_auth_stage(page, stage, timeout_ms=90000):
    """Poll for the expected next SSO state instead of relying on fixed sleeps."""
    deadline = asyncio.get_running_loop().time() + timeout_ms / 1000
    while asyncio.get_running_loop().time() < deadline:
        challenge = await detect_verification_challenge(page)
        if challenge:
            return "verification", challenge

        host = (urlparse(page.url).hostname or "").lower()
        path = urlparse(page.url).path.lower()
        if host in ALLOWED_HOSTS and not any(
            marker in path for marker in ("login", "signin", "password", "sso")
        ):
            return "authenticated", None

        if stage != "after_password":
            password_frame, password_field = await visible_password_input(page)
            if password_field is not None:
                return "password", (password_frame, password_field)

        if stage == "initial":
            login_frame, login_field = await visible_login_input(page)
            if login_field is not None:
                return "login", (login_frame, login_field)

        await page.wait_for_timeout(750)
    return "timeout", None


async def confirm_kb_access(page):
    """Re-open the configured KB entry point and verify the final response."""
    response = await page.goto(START_URL, wait_until="domcontentloaded", timeout=60000)
    try:
        await page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    final_host = (urlparse(page.url).hostname or "").lower()
    if (response is not None and response.status >= 400) or final_host not in ALLOWED_HOSTS or any(
        marker in page.url.lower() for marker in ("login", "signin", "sso", "/password")
    ):
        await save_auth_diagnostics(page, "KB access check failed after SSO reported success")
        status = response.status if response is not None else "unknown"
        raise RuntimeError(
            f"Final KB access check failed (HTTP {status}, URL: {page.url!r}). "
            "See documentation/diagnostics/auth_debug.json and auth_page.png."
        )


async def authenticate(page):
    """Follow Solo's redirect/SPA flow and stop safely for human verification."""
    AUTH_EVENTS.clear()
    page.on("console", lambda msg: AUTH_EVENTS.append({
        "type": "console", "level": msg.type, "text": msg.text[:500]
    }))
    page.on("pageerror", lambda exc: AUTH_EVENTS.append({
        "type": "pageerror", "text": str(exc)[:1000]
    }))
    page.on("requestfailed", lambda req: AUTH_EVENTS.append({
        "type": "requestfailed", "url": req.url[:700],
        "failure": (req.failure or "unknown")[:500]
    }))
    page.on("response", lambda resp: AUTH_EVENTS.append({
        "type": "response", "status": resp.status, "url": resp.url[:700]
    }) if urlparse(resp.url).hostname in {"sso.solo.cloud"} and (
        "/js/" in resp.url or "/assets/" in resp.url or resp.status >= 400
    ) else None)

    if not USERNAME or not PASSWORD:
        raise RuntimeError("Missing ROGII_USERNAME or ROGII_PASSWORD repository secrets.")

    await page.goto(START_URL, wait_until="domcontentloaded", timeout=60000)
    # The KB may initially return HTTP 200 while client-side code redirects an
    # unauthenticated browser to Solo SSO. Do not classify the session from the
    # first URL: allow redirects and the SSO SPA to settle before checking state.
    try:
        await page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    await page.wait_for_timeout(2500)
    AUTH_EVENTS.append({"type": "navigation", "text": f"Opened KB start URL; after redirect-settle wait current URL is {page.url!r}."})

    state, payload = await wait_for_auth_stage(page, "initial", timeout_ms=120000)
    if state == "authenticated":
        await confirm_kb_access(page)
        print("[AUTH] Existing session is authenticated; KB access confirmed.", flush=True)
        return
    if state == "verification":
        await save_auth_diagnostics(page, "Human verification challenge detected before credential entry")
        raise RuntimeError(
            "Solo SSO requires human verification (CAPTCHA/MFA/security check). "
            "The crawler will not bypass it. See documentation/diagnostics/auth_debug.json and auth_page.png."
        )
    if state == "timeout":
        await save_auth_diagnostics(page, "Timed out waiting for the Solo login/password interface")
        raise RuntimeError(
            f"Solo SSO did not present a recognizable login state within 120 seconds "
            f"(current URL: {page.url!r}). Check the diagnostic artifact."
        )

    # Some Solo tenants show password directly; others ask for email/Login first.
    if state == "login":
        login_frame, user_field = payload
        await user_field.fill(USERNAME)
        if not await click_named_button(login_frame, ["Next", "Continue"]):
            await user_field.press("Enter")

        state, payload = await wait_for_auth_stage(page, "after_login", timeout_ms=90000)
        if state == "verification":
            await save_auth_diagnostics(page, "Human verification challenge appeared after Login submission")
            raise RuntimeError(
                "Solo SSO requested human verification after the Login step. "
                "No CAPTCHA/MFA bypass was attempted. See the diagnostic artifact."
            )
        if state == "timeout":
            await save_auth_diagnostics(page, "Password step did not appear after Login submission")
            raise RuntimeError(
                f"Solo SSO did not show the password step within 90 seconds "
                f"(current URL: {page.url!r}). See the diagnostic artifact."
            )
        if state == "authenticated":
            await confirm_kb_access(page)
            print("[AUTH] KB access granted after Login step and verified.", flush=True)
            return

    if state != "password":
        await save_auth_diagnostics(page, "Unexpected Solo SSO state before password submission")
        raise RuntimeError(f"Unexpected Solo SSO state {state!r} at {page.url!r}.")

    password_frame, password_field = payload
    await password_field.fill(PASSWORD)
    if not await click_named_button(
        password_frame, ["Sign in", "Log in", "Login", "Continue", "Next"]
    ):
        await password_field.press("Enter")

    state, payload = await wait_for_auth_stage(page, "after_password", timeout_ms=120000)
    if state == "verification":
        await save_auth_diagnostics(page, "Human verification challenge appeared after password submission")
        raise RuntimeError(
            "Solo SSO requires human verification after password submission "
            "(CAPTCHA/MFA/security check). GitHub Actions cannot complete an interactive challenge "
            "and the crawler will not bypass it. See the diagnostic artifact."
        )
    if state != "authenticated":
        await save_auth_diagnostics(page, "Authentication did not reach the StarSteer Knowledge Base")
        raise RuntimeError(
            f"Solo SSO did not grant KB access within 120 seconds "
            f"(state: {state}; current URL: {page.url!r}). "
            "Check credentials, account status, and the diagnostic artifact."
        )

    await confirm_kb_access(page)
    print(f"[AUTH] Authenticated KB access confirmed: {page.url}", flush=True)

async def main():
    crawl_started_at = datetime.now(timezone.utc).isoformat()
    # Seed the StarSteer landing page and the six additional sections supplied by the user.
    base = urlparse(START_URL)
    seed_urls = [START_URL] + [
        f"{base.scheme}://{base.netloc}{path}" for path in sorted(STARSTEER_ROOT_PATHS)
        if path.lower() != (urlparse(START_URL).path or "").lower()
    ]
    state_file = OUTPUT / "crawl_state.json"
    if state_file.exists():
        try:
            saved_state = json.loads(state_file.read_text(encoding="utf-8"))
            queue = deque(saved_state.get("queue", []))
            queue.extend(saved_state.get("retry", []))
            seen = set(saved_state.get("seen", []))
            print(f"[RESUME] Restoring crawl checkpoint: {len(seen)} visited URLs, {len(queue)} queued URLs.", flush=True)
        except Exception as exc:
            print(f"[RESUME-WARNING] Could not read checkpoint ({exc}); starting from the seven seed sections.", flush=True)
            queue = deque(seed_urls); seen = set()
    else:
        queue = deque(seed_urls); seen = set()
    failures=[]; page_failures=[]; pages=0; assets=0
    (OUTPUT/"pages").mkdir(exist_ok=True); (OUTPUT/"assets").mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True)
        context=await browser.new_context(accept_downloads=True, ignore_https_errors=False)
        page=await context.new_page()
        await authenticate(page)
        while queue and pages < MAX_PAGES:
            url=urldefrag(queue.popleft())[0]
            if url in seen or not allowed(url): continue
            try:
                response=await page.goto(url, wait_until="domcontentloaded", timeout=60000)
                status = response.status if response else None
                response_url = response.url if response else page.url
                print(f"[PAGE] requested={url} status={status} response_url={response_url} final_url={page.url}", flush=True)
                if response and response.status >= 400:
                    raise RuntimeError(f"HTTP {response.status} for {response.url}")
                # Give client-rendered knowledge-base content time to hydrate.
                try:
                    await page.wait_for_load_state("networkidle", timeout=10000)
                except Exception:
                    pass
                await page.wait_for_timeout(1200)
                final_url=urldefrag(page.url)[0]
                if not allowed(final_url):
                    # Never silently discard redirects: this is the most likely
                    # explanation when authentication passes but pages_saved=0.
                    try:
                        redirect_title = await page.title()
                    except Exception:
                        redirect_title = ""
                    try:
                        redirect_text = (await page.locator("body").inner_text(timeout=5000))[:2500]
                    except Exception:
                        redirect_text = ""
                    diag = OUTPUT / "diagnostics"
                    diag.mkdir(parents=True, exist_ok=True)
                    redirect_info = {
                        "requested_url": url,
                        "response_status": status,
                        "response_url": response_url,
                        "final_url": final_url,
                        "page_title": redirect_title,
                        "body_text_excerpt": redirect_text,
                    }
                    (diag / "page_access_debug.json").write_text(
                        json.dumps(redirect_info, indent=2), encoding="utf-8"
                    )
                    failures.append({
                        "url": url,
                        "error": f"Redirected outside allowed hosts: {final_url} (HTTP {status})"
                    })
                    if url not in page_failures:
                        page_failures.append(url)
                    print(f"[REDIRECT-BLOCKED] {url} -> {final_url}; host is outside KB_ALLOWED_HOSTS={sorted(ALLOWED_HOSTS)}", flush=True)
                    continue
                html=await page.content()
                soup=BeautifulSoup(html,"html.parser")
                # Collect links before removing navigation/footer: some KB pages
                # expose their only child-page links in those rendered regions.
                content_anchors = documentation_anchors(soup)
                discovered_hrefs = [(a.get("href"), False) for a in content_anchors]
                if not content_anchors:
                    print(f"[SCOPE-WARNING] No recognized article-content container on {final_url}; not following page links.", flush=True)
                for tag in soup(["script","style","noscript","nav","footer"]): tag.decompose()
                title=(soup.title.get_text(" ",strip=True) if soup.title else final_url)
                md=to_markdown(str(soup), heading_style="ATX")
                stem=safe_name(final_url)
                (OUTPUT/"pages"/(stem+".md")).write_text(f"# {title}\n\nSource: {final_url}\n\n{md}",encoding="utf-8")
                (OUTPUT/"pages"/(stem+".html")).write_text(html,encoding="utf-8")
                # Only mark the page visited after both page copies are persisted.
                seen.add(url)
                links=[]
                for href, is_global_nav in discovered_hrefs:
                    if is_global_nav or not href: continue
                    target=urldefrag(urljoin(final_url,href))[0]
                    if target.startswith(SKIP_SCHEMES): continue
                    ext=Path(urlparse(target).path).suffix.lower()
                    if in_starsteer_tree(target) and ext not in ATTACHMENTS and target not in seen: queue.append(target)
                    elif ext in ATTACHMENTS and urlparse(target).scheme=="https":
                        links.append(target)
                for i, asset_url in enumerate(dict.fromkeys(links)):
                    try:
                        if await save_asset(context, asset_url, f"attachment_{i}"):
                            assets += 1
                    except Exception as e:
                        failures.append({"url":asset_url,"error":str(e)})
                # Download embedded images, responsive image candidates, video/audio
                # sources and poster frames in addition to linked attachments.
                media_urls = set()
                for tag in soup.find_all(["img", "source", "video", "audio"]):
                    for attr in ("src", "poster"):
                        value = tag.get(attr)
                        if value:
                            media_urls.add(urljoin(final_url, value))
                    srcset = tag.get("srcset")
                    if srcset:
                        for candidate in srcset.split(","):
                            value = candidate.strip().split(" ")[0]
                            if value:
                                media_urls.add(urljoin(final_url, value))
                for media_url in sorted(media_urls):
                    if not media_url.startswith("https://"):
                        continue
                    try:
                        if await save_asset(context, media_url, "media"):
                            assets += 1
                    except Exception as e:
                        failures.append({"url":media_url,"error":str(e)})
                pages+=1
                print(f"[{pages}] {final_url}",flush=True)
                await asyncio.sleep(DELAY)
                # Save progress and recycle the renderer every five pages.
                if pages % 5 == 0:
                    state_file.write_text(json.dumps({"seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
                    await page.close()
                    page = await context.new_page()
                    gc.collect()
            except Exception as e:
                failures.append({"url":url,"error":str(e)})
                if url not in page_failures and url not in seen:
                    page_failures.append(url)
                print(f"[ERROR] {url}: {e}",flush=True)
        await browser.close()
    if queue or page_failures:
        state_file.write_text(json.dumps({"seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
        print(f"[CHECKPOINT] Saved {len(queue)} queued URLs and {len(page_failures)} failed pages for retry on the next run.", flush=True)
    else:
        state_file.unlink(missing_ok=True)
        print("[COMPLETE] All discovered documentation URLs have been processed.", flush=True)
    report={"started_at":crawl_started_at,"finished_at":datetime.now(timezone.utc).isoformat(),"start_url":START_URL,"allowed_hosts":sorted(ALLOWED_HOSTS),"pages_saved":pages,"assets_saved":assets,"failed_items":len(failures),"remaining_queue":len(queue),"pages_to_retry":len(page_failures)}
    (OUTPUT/"index.json").write_text(json.dumps({"report":report,"visited":sorted(seen)},indent=2),encoding="utf-8")
    (OUTPUT/"crawl_report.md").write_text("# StarSteer KB crawl report\n\n"+ "\n".join(f"- **{k}:** {v}" for k,v in report.items()),encoding="utf-8")
    with (OUTPUT/"failed_pages.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["url","error"]); w.writeheader(); w.writerows(failures)
    if pages==0: raise RuntimeError("No pages were saved. Review authentication and crawl diagnostics.")
    print(json.dumps(report,indent=2))

if __name__=="__main__": asyncio.run(main())
