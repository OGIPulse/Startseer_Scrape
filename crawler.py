from __future__ import annotations
import asyncio, csv, json, os, re, hashlib, gc
import aiohttp
from yarl import URL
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
if MAX_PAGES > 1000:
    print(f"WARNING: MAX_PAGES={MAX_PAGES} exceeds the safe batch cap; limiting this run to 1000 pages.", flush=True)
    MAX_PAGES = 1000
DELAY = float(os.getenv("CRAWL_DELAY", "0.8"))
OUTPUT = Path(os.getenv("OUTPUT_DIR", "documentation"))
USERNAME = os.getenv("ROGII_USERNAME", "")
PASSWORD = os.getenv("ROGII_PASSWORD", "")
ATTACHMENTS = {".pdf",".doc",".docx",".xls",".xlsx",".ppt",".pptx",".odt",".ods",".odp",".rtf",".zip",".7z",".rar",".tar",".gz",".tgz",".bz2",".xz",".exe",".msi",".csv",".txt",".json",".xml",".py",".ipynb",".ps1",".m3u8",".m3u",".ts",".vtt",".srt",".mp4",".webm",".mov",".m4v",".avi",".mp3",".wav",".m4a",".png",".jpg",".jpeg",".gif",".webp",".svg",".tif",".tiff"}
# Keep large media from exhausting runner memory or exceeding GitHub's file-size limit.
MAX_ASSET_BYTES = int(os.getenv("MAX_ASSET_BYTES", "0"))  # 0 = unlimited; downloads are streamed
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


ASSET_RECORDS = []
SAVED_ASSET_URLS = set()

async def save_asset(session, asset_url: str, fallback_name: str = "asset") -> bool:
    """Stream one asset to disk so large media is not buffered in memory."""
    if not asset_url.startswith(("https://", "http://")) or asset_url in SAVED_ASSET_URLS:
        return False
    raw_name = Path(urlparse(asset_url).path).name or fallback_name
    name = re.sub(r"[^A-Za-z0-9._-]", "_", raw_name)[:120] or fallback_name
    ext = Path(name).suffix.lower()
    if ext in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".tif", ".tiff", ".avif"}: category = "images"
    elif ext in {".mp4", ".webm", ".mov", ".m4v", ".avi", ".mp3", ".wav", ".m4a"}: category = "media"
    elif ext in {".css", ".js", ".mjs", ".map", ".woff", ".woff2", ".ttf", ".otf", ".eot"}: category = "web_resources"
    elif ext in {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".ods", ".odp", ".rtf", ".zip", ".7z", ".rar", ".tar", ".gz", ".tgz", ".bz2", ".xz", ".exe", ".msi", ".csv", ".txt", ".json", ".xml", ".py", ".ipynb", ".ps1", ".m3u8", ".m3u", ".ts", ".vtt", ".srt"}: category = "attachments"
    else: category = "other"
    directory = OUTPUT / "assets" / category
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / (hashlib.sha1(asset_url.encode()).hexdigest()[:12] + "_" + name)
    temporary = destination.with_suffix(destination.suffix + ".part")
    total = 0
    try:
        timeout = aiohttp.ClientTimeout(total=None, connect=45, sock_read=180)
        async with session.get(asset_url, timeout=timeout, allow_redirects=True) as response:
            if response.status >= 400: raise RuntimeError(f"HTTP {response.status} while downloading asset")
            declared = int(response.headers.get("content-length", "0") or 0)
            if MAX_ASSET_BYTES and declared > MAX_ASSET_BYTES: raise RuntimeError(f"Asset exceeds configured limit ({declared} bytes)")
            with temporary.open("wb") as out:
                async for chunk in response.content.iter_chunked(1024 * 1024):
                    total += len(chunk)
                    if MAX_ASSET_BYTES and total > MAX_ASSET_BYTES: raise RuntimeError(f"Asset exceeds configured limit ({total} bytes)")
                    out.write(chunk)
            temporary.replace(destination)
            SAVED_ASSET_URLS.add(asset_url)
            ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
            ASSET_RECORDS.append({"url": asset_url, "path": str(destination.relative_to(OUTPUT)), "bytes": total, "content_type": response.headers.get("content-type", ""), "status": "saved"})
            return True
    except Exception:
        temporary.unlink(missing_ok=True)
        raise

# Explicit StarSteer entry points confirmed by the user. Solo KB uses
# flat page URLs (not nested paths), so host-only filtering is NOT sufficient.
STARSTEER_ROOT_PATHS = {
    # Preserve the exact canonical path casing observed on kb.solo.cloud.
    # The KB's SPA treats lowercase variants as a failed content request.
    "/StarSteer",
    "/StarSteer+Quick+Start+Guide",
    "/StarSteer+Manual",
    "/Best+Geosteering+Practices",
    "/Webinar+Recordings",
    "/Additional+Modules",
    "/Python+Script+Database",
    "/Limitations",
}
def is_global_navigation_node(node) -> bool:
    for parent in [node, *getattr(node, "parents", [])]:
        if getattr(parent, "name", None) in {"header", "footer", "nav", "aside"}:
            return True
        getter = getattr(parent, "get", None)
        if not getter:
            continue
        role = str(getter("role", "") or "").lower()
        marker = " ".join([
            str(getter("id", "") or ""),
            *(str(x) for x in (getter("class", []) or [])),
        ]).lower()
        if role == "navigation" or re.search(
            r"(?:^|[\s_-])(sidebar|site[-_]?nav|global[-_]?nav|primary[-_]?nav|breadcrumb|toolbar|site[-_]?menu|global[-_]?menu)(?:$|[\s_-])",
            marker,
        ):
            return True
    return False


def navigation_tree_anchors(soup):
    """Collect chapter links from Solo KB tree/sidebar containers."""
    selectors = ('[role="tree"] a[href]', '[role="treeitem"] a[href]', '[role="treeitem"][href]', '.page-tree a[href]', '.navigation-tree a[href]', '.tree-view a[href]', '[data-tree] a[href]', '.tree a[href]', '.tree-item a[href]', '.sidebar a[href]', '.side-bar a[href]', '.left-nav a[href]', '#sidebar a[href]', '#page-tree a[href]', 'aside a[href]')
    result, seen = [], set()
    for selector in selectors:
        for anchor in soup.select(selector):
            if anchor in seen: continue
            seen.add(anchor)
            if any(getattr(p, "name", None) in {"header", "footer"} for p in [anchor, *anchor.parents]): continue
            if anchor.get("href"): result.append(anchor)
    return result


def in_starsteer_tree(url: str) -> bool:
    """Accept same-KB links discovered from a validated StarSteer page or chapter tree.

    Solo KB uses flat, non-hierarchical URLs. Tree membership is therefore
    established by graph traversal from the nine user-confirmed roots and
    article-body links, never by a URL-prefix assumption or global sidebar.
    """
    if not allowed(url):
        return False
    path = (urlparse(url).path or "/").lower().rstrip("/") or "/"
    blocked = {
        "/", "/solo+status", "/solo+feed", "/projects",
        "/well+streaming", "/data+sources",
    }
    return path not in blocked


def documentation_anchors(soup):
    """Score varied Solo Cloud DOM containers and select the strongest article body."""
    candidates = []
    for selector in (
        "article", '[itemprop="articleBody"]', '[role="main"]',
        ".wiki-content", ".page-content", ".article-content",
        ".document-content", ".markdown-body", "#main-content", "#content", "main",
    ):
        try:
            candidates.extend(soup.select(selector))
        except Exception:
            pass
    for node in soup.find_all(["div", "section"], limit=2500):
        if node.find(["h1", "h2", "h3", "p", "table"]) or node.get("itemprop") == "articleBody":
            candidates.append(node)

    unique, seen_ids = [], set()
    for node in candidates:
        if id(node) not in seen_ids and not is_global_navigation_node(node):
            seen_ids.add(id(node))
            unique.append(node)

    scored = []
    for node in unique:
        text_len = len(node.get_text(" ", strip=True))
        paragraphs = len(node.find_all("p"))
        headings = len(node.find_all(["h1", "h2", "h3", "h4"]))
        tables = len(node.find_all("table"))
        images = len(node.find_all("img"))
        anchors = [a for a in node.find_all("a", href=True) if not is_global_navigation_node(a)]
        link_chars = sum(len(a.get_text(" ", strip=True)) for a in anchors)
        ident = " ".join([
            str(node.get("id", "") or ""),
            " ".join(str(x) for x in (node.get("class", []) or [])),
            str(node.get("itemprop", "") or ""),
        ]).lower()
        semantic_bonus = 1800 if re.search(r"(article|document|wiki|markdown|content|page-body|pagebody|knowledge)", ident) else 0
        score = (
            min(text_len, 12000) + paragraphs * 180 + headings * 260
            + tables * 220 + images * 70 + semantic_bonus
            - len(anchors) * 18 - min(link_chars, 3000) * 0.15
        )
        if text_len < 80 and paragraphs == 0 and headings == 0:
            continue
        scored.append((score, node, {
            "tag": node.name, "id": node.get("id"), "classes": node.get("class", []),
            "text_chars": text_len, "paragraphs": paragraphs, "headings": headings,
            "tables": tables, "images": images, "body_links": len(anchors),
            "score": round(score, 2),
        }))
    if not scored:
        return None, [], {"selected": None, "candidates": []}
    scored.sort(key=lambda item: item[0], reverse=True)
    _, root, selected = scored[0]
    anchors = [a for a in root.find_all("a", href=True) if not is_global_navigation_node(a)]
    return root, anchors, {
        "selected": selected,
        "candidates": [item[2] for item in scored[:12]],
        "sample_links": [
            {"text": a.get_text(" ", strip=True)[:180], "href": a.get("href")}
            for a in anchors[:100]
        ],
    }

async def auth_frames(page):
    """Return the top-level page and all current child frames."""
    return list(page.frames)


async def visible_login_input(page):
    """Find a visible username/email textbox, including accessible and editable controls."""
    selectors = (
        'input:not([type="hidden"]):not([type="password"]):not([type="submit"]):not([type="button"]):not([type="checkbox"]):not([type="radio"]):not([type="file"])',
        'textarea',
        '[role="textbox"]',
        '[contenteditable="true"]',
    )
    for frame in await auth_frames(page):
        for selector in selectors:
            try:
                fields = frame.locator(selector)
                for i in range(min(await fields.count(), 30)):
                    field = fields.nth(i)
                    try:
                        if await field.is_visible():
                            return frame, field
                    except Exception:
                        continue
            except Exception:
                continue
    return None, None


async def visible_password_input(page):
    for frame in await auth_frames(page):
        for selector in ('input[type="password"]', '[role="textbox"][data-password="true"]'):
            try:
                fields = frame.locator(selector)
                for i in range(min(await fields.count(), 10)):
                    field = fields.nth(i)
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
    details = {"reason": reason, "page_url": page.url, "frames": [], "network_and_console_events": AUTH_EVENTS[-150:]}
    try:
        details["auth_app_state"] = await page.evaluate("""() => {
            const root = document.querySelector('#auth-app');
            const safeText = el => (el && (el.innerText || el.textContent) || '').replace(/\s+/g, ' ').trim().slice(0, 2500);
            const controls = Array.from(document.querySelectorAll('input,textarea,button,[role="textbox"],[contenteditable="true"]'))
                .slice(0, 100).map(el => ({
                    tag: el.tagName, type: el.getAttribute('type'), name: el.getAttribute('name'),
                    id: el.id || '', placeholder: el.getAttribute('placeholder'),
                    aria_label: el.getAttribute('aria-label'), role: el.getAttribute('role'),
                    visible: !!(el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden'),
                    text: el.tagName === 'BUTTON' ? safeText(el).slice(0, 160) : ''
                }));
            const forms = Array.from(document.forms).slice(0, 30).map(form => ({
                action: form.action, method: form.method, text: safeText(form).slice(0, 500),
                controls: form.querySelectorAll('input,textarea,button').length
            }));
            const scripts = Array.from(document.scripts).map(s => ({src: s.src, loaded: !!s.src}));
            const resources = performance.getEntriesByType('resource')
                .filter(r => /sso\.solo\.cloud|\/js\/|\/assets\//i.test(r.name))
                .slice(-100).map(r => ({name: r.name, duration_ms: Math.round(r.duration), transfer_size: r.transferSize || 0}));
            return {
                ready_state: document.readyState, title: document.title,
                root_exists: !!root, root_children: root ? root.childElementCount : 0,
                root_text: root ? safeText(root) : '', body_text: safeText(document.body),
                controls, forms, scripts, resources,
                iframe_count: document.querySelectorAll('iframe').length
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
    """Poll SSO state and emit sanitized progress diagnostics while the SPA loads."""
    deadline = asyncio.get_running_loop().time() + timeout_ms / 1000
    next_report = asyncio.get_running_loop().time()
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

        now = asyncio.get_running_loop().time()
        if now >= next_report:
            try:
                body = re.sub(r"\s+", " ", await page.locator("body").inner_text(timeout=1200))[:260]
            except Exception:
                body = ""
            print(
                f"[AUTH-WAIT] stage={stage} url={page.url!r} "
                f"frames={len(page.frames)} body_excerpt={body!r}",
                flush=True,
            )
            next_report = now + 15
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
    # Preserve the media inventory across resumed Actions runs.
    manifest_path = OUTPUT / "media_manifest.json"
    if manifest_path.exists():
        try:
            previous = json.loads(manifest_path.read_text(encoding="utf-8"))
            ASSET_RECORDS.extend(previous.get("assets", []))
            SAVED_ASSET_URLS.update(x.get("url") for x in ASSET_RECORDS if x.get("url") and x.get("path") and (OUTPUT / x["path"]).is_file())
        except Exception as exc:
            print(f"[MANIFEST-WARNING] Could not restore prior media manifest: {exc}", flush=True)
    # Seed the landing page and all seven child sections in the supplied tree.
    base = urlparse(START_URL)
    seed_urls = list(dict.fromkeys([f"{base.scheme}://{base.netloc}/StarSteer"] + [f"{base.scheme}://{base.netloc}{path}" for path in sorted(STARSTEER_ROOT_PATHS) if path != "/StarSteer"]))
    state_file = OUTPUT / "crawl_state.json"
    if state_file.exists():
        try:
            saved_state = json.loads(state_file.read_text(encoding="utf-8"))
            if saved_state.get("scope_version") != 5:
                print("[RESUME-RESET] Discarding old checkpoint and restarting from the eight StarSteer roots.", flush=True)
                queue = deque(seed_urls)
                seen = set()
            else:
                queue = deque(saved_state.get("queue", []))
                queue.extend(saved_state.get("retry", []))
                seen = set(saved_state.get("seen", []))
                print(f"[RESUME] Restoring scope-v5 checkpoint: {len(seen)} saved URLs, {len(queue)} queued URLs.", flush=True)
        except Exception as exc:
            print(f"[RESUME-WARNING] Could not read checkpoint ({exc}); starting from the nine seed sections.", flush=True)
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
        cookie_jar = aiohttp.CookieJar(unsafe=True)
        for cookie in await context.cookies():
            domain = (cookie.get("domain") or "kb.solo.cloud").lstrip(".")
            cookie_jar.update_cookies({cookie["name"]: cookie["value"]}, response_url=URL("https://" + domain + "/"))
        asset_session = aiohttp.ClientSession(cookie_jar=cookie_jar, headers={"User-Agent": "Mozilla/5.0 StarSteer-KB-Archive/1.0"})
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
                stem=safe_name(final_url)
                content_root, content_anchors, scope_audit = documentation_anchors(soup)
                diagnostics_dir = OUTPUT / "diagnostics"
                diagnostics_dir.mkdir(parents=True, exist_ok=True)
                (diagnostics_dir / f"scope_{stem}.json").write_text(
                    json.dumps({
                        "requested_url": url, "final_url": final_url,
                        "page_title": soup.title.get_text(" ", strip=True) if soup.title else "",
                        "scope": scope_audit,
                    }, indent=2), encoding="utf-8",
                )
                if content_root is None:
                    (diagnostics_dir / f"unparsed_{stem}.html").write_text(html, encoding="utf-8")
                    failures.append({"url": url, "error": "No trustworthy article body detected; raw HTML and scope audit saved."})
                    if url not in page_failures:
                        page_failures.append(url)
                    print(f"[SCOPE-ERROR] No trustworthy article body found on {final_url}; raw HTML and DOM audit saved; URL retained for retry.", flush=True)
                    continue

                article_soup = BeautifulSoup(str(content_root), "html.parser")
                for tag in list(article_soup(["script", "style", "noscript", "nav", "header", "footer", "aside"])):
                    tag.decompose()
                # Remove class/id-based site chrome nested inside otherwise valid roots.
                for tag in list(article_soup.find_all(True)):
                    if is_global_navigation_node(tag):
                        tag.decompose()
                title = soup.title.get_text(" ", strip=True) if soup.title else final_url
                article_text = article_soup.get_text(" ", strip=True)
                if len(article_text) < 80:
                    (diagnostics_dir / f"unparsed_{stem}.html").write_text(html, encoding="utf-8")
                    failures.append({"url": url, "error": f"Article body too short to trust ({len(article_text)} characters)."})
                    if url not in page_failures:
                        page_failures.append(url)
                    print(f"[SCOPE-ERROR] Article body on {final_url} is too short to trust; raw HTML retained.", flush=True)
                    continue
                md = to_markdown(str(article_soup), heading_style="ATX")
                (OUTPUT/"pages"/(stem+".md")).write_text(
                    f"# {title}\n\nSource: {final_url}\n\n{md}", encoding="utf-8"
                )
                (OUTPUT/"pages"/(stem+".html")).write_text(html, encoding="utf-8")
                seen.add(url)
                links=[]
                tree_anchors = navigation_tree_anchors(soup)
                all_page_anchors = list(dict.fromkeys(content_anchors + tree_anchors))
                for anchor in all_page_anchors:
                    href = anchor.get("href")
                    if not href:
                        continue
                    target = urldefrag(urljoin(final_url, href))[0]
                    if target.startswith(SKIP_SCHEMES):
                        continue
                    ext = Path(urlparse(target).path).suffix.lower()
                    if in_starsteer_tree(target) and ext not in ATTACHMENTS and target not in seen:
                        if target not in queue:
                            queue.append(target)
                    elif ext in ATTACHMENTS and urlparse(target).scheme == "https":
                        links.append(target)
                for i, asset_url in enumerate(dict.fromkeys(links)):
                    try:
                        if await save_asset(asset_session, asset_url, f"attachment_{i}"):
                            assets += 1
                    except Exception as e:
                        failures.append({"url":asset_url,"error":str(e)})
                # Download embedded images, responsive image candidates, video/audio
                # sources and poster frames in addition to linked attachments.
                media_urls = set()
                for tag in soup.find_all(["img", "source", "video", "audio", "iframe", "object", "embed"]):
                    for attr in ("src", "poster", "data"):
                        value = tag.get(attr)
                        if value:
                            media_urls.add(urljoin(final_url, value))
                    srcset = tag.get("srcset")
                    if srcset:
                        for candidate in srcset.split(","):
                            value = candidate.strip().split(" ")[0]
                            if value:
                                media_urls.add(urljoin(final_url, value))
                for tag in soup.find_all(["link", "script"]):
                    value = tag.get("href") or tag.get("src")
                    if value: media_urls.add(urljoin(final_url, value))
                for tag in soup.find_all(style=True):
                    for match in re.findall(r"url\(([^)]*)\)", tag.get("style", ""), flags=re.I): media_urls.add(urljoin(final_url, match.strip().strip("'").strip('"')))
                for style_tag in soup.find_all("style"):
                    for match in re.findall(r"url\(([^)]*)\)", style_tag.get_text(" "), flags=re.I): media_urls.add(urljoin(final_url, match.strip().strip("'").strip('"')))
                # Preserve the browser-loaded web-help dependencies as well:
                # stylesheets, scripts, fonts and other same-page resources. These are
                # distinct from article attachments and embedded media.
                try:
                    loaded_resources = await page.evaluate("""() => performance.getEntriesByType('resource')
                        .map(entry => entry.name)
                        .filter(name => /^https?:\\/\\//i.test(name))""")
                    for resource_url in loaded_resources:
                        parsed_resource = urlparse(resource_url)
                        resource_ext = Path(parsed_resource.path).suffix.lower()
                        if resource_ext in {
                            ".css", ".js", ".mjs", ".woff", ".woff2", ".ttf", ".otf",
                            ".eot", ".map", ".png", ".jpg", ".jpeg", ".gif", ".webp",
                            ".svg", ".avif", ".mp4", ".webm", ".pdf",
                        }:
                            media_urls.add(resource_url)
                except Exception as resource_error:
                    failures.append({"url": final_url, "error": f"Resource inventory failed: {resource_error}"})
                for media_url in sorted(media_urls):
                    if not media_url.startswith("https://"):
                        continue
                    try:
                        if await save_asset(asset_session, media_url, "media"):
                            assets += 1
                    except Exception as e:
                        failures.append({"url":media_url,"error":str(e)})
                pages+=1
                print(f"[{pages}] {final_url}",flush=True)
                await asyncio.sleep(DELAY)
                # Save progress and recycle the renderer every five pages.
                if pages % 5 == 0:
                    state_file.write_text(json.dumps({"scope_version": 5, "seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
                    await page.close()
                    page = await context.new_page()
                    gc.collect()
            except Exception as e:
                failures.append({"url":url,"error":str(e)})
                if url not in page_failures and url not in seen:
                    page_failures.append(url)
                print(f"[ERROR] {url}: {e}",flush=True)
        await asset_session.close()
        await browser.close()
    if queue or page_failures:
        state_file.write_text(json.dumps({"scope_version": 5, "seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
        print(f"[CHECKPOINT] Saved {len(queue)} queued URLs and {len(page_failures)} failed pages for retry on the next run.", flush=True)
    else:
        state_file.unlink(missing_ok=True)
        print("[COMPLETE] All discovered documentation URLs have been processed.", flush=True)
    (OUTPUT/"media_manifest.json").write_text(json.dumps({"assets": ASSET_RECORDS}, indent=2), encoding="utf-8")
    report={"started_at":crawl_started_at,"finished_at":datetime.now(timezone.utc).isoformat(),"start_url":START_URL,"seed_urls":seed_urls,"allowed_hosts":sorted(ALLOWED_HOSTS),"pages_saved":pages,"assets_saved":len(ASSET_RECORDS),"assets_bytes":sum(x.get("bytes",0) for x in ASSET_RECORDS),"failed_items":len(failures),"remaining_queue":len(queue),"pages_to_retry":len(page_failures)}
    (OUTPUT/"index.json").write_text(json.dumps({"report":report,"visited":sorted(seen)},indent=2),encoding="utf-8")
    (OUTPUT/"crawl_report.md").write_text("# StarSteer KB crawl report\n\n"+ "\n".join(f"- **{k}:** {v}" for k,v in report.items()),encoding="utf-8")
    with (OUTPUT/"failed_pages.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["url","error"]); w.writeheader(); w.writerows(failures)
    if pages==0: raise RuntimeError("No pages were saved. Review authentication and crawl diagnostics.")
    print(json.dumps(report,indent=2))

if __name__=="__main__": asyncio.run(main())
