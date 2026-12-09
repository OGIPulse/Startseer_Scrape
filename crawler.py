from __future__ import annotations
import asyncio, csv, json, os, re, hashlib, gc, mimetypes, base64, traceback
import aiohttp
from yarl import URL
from collections import deque
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag, unquote
from datetime import datetime, timezone
from bs4 import BeautifulSoup
from markdownify import markdownify as to_markdown
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeoutError
from archive_entities import extract_video_entities, deduplicate_video_entities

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
ATTACHMENTS = {".pdf",".doc",".docx",".xls",".xlsx",".ppt",".pptx",".odt",".ods",".odp",".rtf",".zip",".7z",".rar",".tar",".gz",".tgz",".bz2",".xz",".csv",".txt",".json",".xml",".py",".ipynb",".ps1",".las",".dlis",".sgy",".segy",".dat",".vtt",".srt",".png",".jpg",".jpeg",".gif",".webp",".svg",".tif",".tiff",".avif",".bmp",".ico",".mp3",".wav",".m4a",".aac",".flac"}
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

async def goto_with_fallback(page, url: str, timeout: int = 90000):
    """Retry a slow KB navigation at the response-commit stage before failing."""
    try:
        return await page.goto(url, wait_until="domcontentloaded", timeout=timeout)
    except PlaywrightTimeoutError as first_error:
        print(
            f"[PAGE-NAV-FALLBACK] domcontentloaded timed out for {safe_log_url(url)}; "
            f"retrying navigation at commit stage ({first_error}).",
            flush=True,
        )
        response = await page.goto(url, wait_until="commit", timeout=timeout)
        try:
            await page.wait_for_load_state("domcontentloaded", timeout=min(timeout, 15000))
        except PlaywrightTimeoutError:
            print(
                f"[PAGE-NAV-FALLBACK] DOMContentLoaded still pending for {safe_log_url(url)}; "
                "continuing with the committed response snapshot.",
                flush=True,
            )
        return response


def safe_log_url(url: str) -> str:
    """Remove query strings and fragments before writing URLs to logs/diagnostics."""
    try:
        return urlparse(url)._replace(query="", fragment="").geturl()
    except Exception:
        return ""


ASSET_RECORDS = []
SAVED_ASSET_URLS = set()
NETWORK_ASSETS = {}
NETWORK_TASKS = set()
VIDEO_ENTITIES = []

def persist_video_index():
    VIDEO_ENTITIES[:] = deduplicate_video_entities(VIDEO_ENTITIES)
    path = OUTPUT / "videos" / "video_index.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"videos": VIDEO_ENTITIES}, indent=2, ensure_ascii=False), encoding="utf-8")

# Direct ROGII-hosted tutorial clips are downloaded only when small enough to
# keep the Git repository practical. Larger videos remain fully indexed.
MAX_VIDEO_FILE_BYTES = 50 * 1024 * 1024
MAX_VIDEO_TOTAL_BYTES = 250 * 1024 * 1024


async def download_small_direct_videos(session):
    media_dir = OUTPUT / "videos" / "media"
    media_dir.mkdir(parents=True, exist_ok=True)
    downloaded_total = sum(p.stat().st_size for p in media_dir.glob("*") if p.is_file())
    for item in VIDEO_ENTITIES:
        url = item.get("video_url", "")
        parsed = urlparse(url)
        ext = Path(unquote(parsed.path)).suffix.lower()
        if parsed.hostname != "rogii-portal-prod.s3.amazonaws.com" or ext not in {".mp4", ".m4v", ".webm", ".mov"}:
            continue
        existing = item.get("local_path")
        if item.get("binary_downloaded") and existing and (OUTPUT / existing).is_file():
            continue
        if downloaded_total >= MAX_VIDEO_TOTAL_BYTES:
            item["binary_policy"] = "metadata_only_archive_budget_reached"
            continue
        raw_name = Path(unquote(parsed.path)).name or "tutorial" + ext
        safe_name = re.sub(r"[^A-Za-z0-9._-]", "_", raw_name)[:120]
        destination = media_dir / (hashlib.sha256(url.encode()).hexdigest()[:14] + "_" + safe_name)
        temporary = destination.with_suffix(destination.suffix + ".part")
        timeout = aiohttp.ClientTimeout(total=None, connect=45, sock_read=180)
        try:
            async with session.get(url, headers={"Referer": item.get("page_url") or START_URL},
                                   timeout=timeout, allow_redirects=True) as response:
                if response.status >= 400:
                    item["binary_policy"] = f"metadata_only_http_{response.status}"
                    item["download_error"] = f"HTTP {response.status}"
                    continue
                mime = response.headers.get("content-type", "").split(";", 1)[0].lower()
                declared = int(response.headers.get("content-length", "0") or 0)
                if declared > MAX_VIDEO_FILE_BYTES or (declared and downloaded_total + declared > MAX_VIDEO_TOTAL_BYTES):
                    item["binary_policy"] = "metadata_only_size_limit"
                    item["declared_bytes"] = declared
                    continue
                total = 0
                digest = hashlib.sha256()
                with temporary.open("wb") as out:
                    async for chunk in response.content.iter_chunked(1024 * 1024):
                        total += len(chunk)
                        if total > MAX_VIDEO_FILE_BYTES or downloaded_total + total > MAX_VIDEO_TOTAL_BYTES:
                            raise RuntimeError("video exceeded configured per-file or archive download budget")
                        out.write(chunk)
                        digest.update(chunk)
                if total == 0:
                    raise RuntimeError("empty video response")
                temporary.replace(destination)
                downloaded_total += total
                item["binary_downloaded"] = True
                item["binary_policy"] = "downloaded_within_repository_limits"
                item["local_path"] = str(destination.relative_to(OUTPUT))
                item["bytes"] = total
                item["sha256"] = digest.hexdigest()
                item["content_type"] = mime
                print(f"[VIDEO-SAVED] {total:,} bytes — {safe_log_url(url)}", flush=True)
        except Exception as exc:
            temporary.unlink(missing_ok=True)
            item["binary_policy"] = "metadata_only_download_error"
            item["download_error"] = str(exc)[:400]
            print(f"[VIDEO-METADATA-ONLY] {safe_log_url(url)}: {exc}", flush=True)
        persist_video_index()
    print(f"[VIDEO-SUMMARY] Downloaded {downloaded_total:,} bytes of direct ROGII-hosted video.", flush=True)

VIDEO_EXTENSIONS = {
    ".mp4", ".m4v", ".mov", ".avi", ".mkv", ".webm", ".ogv",
    ".mpeg", ".mpg", ".m3u8", ".m3u", ".mpd", ".ts", ".3gp", ".3g2", ".flv", ".f4v", ".wmv", ".asf", ".vob", ".m2ts", ".mts", ".m2v", ".rm", ".rmvb", ".mxf"
}
IMAGE_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".tif", ".tiff",
    ".avif", ".bmp", ".ico"
}
FONT_EXTENSIONS = {".woff", ".woff2", ".ttf", ".otf", ".eot"}
CODE_EXTENSIONS = {".css", ".js", ".mjs", ".map"}
DOCUMENT_EXTENSIONS = {
    ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt",
    ".ods", ".odp", ".rtf", ".zip", ".7z", ".rar", ".tar", ".gz",
    ".tgz", ".bz2", ".xz", ".csv", ".txt", ".json", ".xml", ".py",
    ".ipynb", ".ps1", ".las", ".dlis", ".sgy", ".segy", ".dat", ".vtt", ".srt"
}

def is_video_resource(url: str, content_type: str = "") -> bool:
    # Solo may double-encode the original filename and append encoded query
    # parameters inside the path (e.g. image.png%3Fversion=1).
    decoded_path = urlparse(url).path
    for _ in range(3):
        decoded_path = unquote(decoded_path)
    decoded_path = decoded_path.split("?", 1)[0]
    ext = Path(decoded_path).suffix.lower()
    mime = (content_type or "").split(";", 1)[0].strip().lower()
    return ext in VIDEO_EXTENSIONS or mime.startswith("video/") or mime in {
        "application/vnd.apple.mpegurl", "application/x-mpegurl", "application/dash+xml"
    }

def classify_asset(url: str, content_type: str = "", disposition: str = "",
                   resource_type: str = "", download_attr: bool = False):
    """Return a safe non-video asset category using URL, MIME and response headers."""
    if is_video_resource(url, content_type):
        return "video_skipped"
    decoded_path = urlparse(url).path
    for _ in range(3):
        decoded_path = unquote(decoded_path)
    decoded_path = decoded_path.split("?", 1)[0]
    ext = Path(decoded_path).suffix.lower()
    mime = (content_type or "").split(";", 1)[0].strip().lower()
    if mime in {"text/html", "application/xhtml+xml"}:
        return None
    if ext in IMAGE_EXTENSIONS or mime.startswith("image/") or resource_type == "image":
        return "images"
    if ext in FONT_EXTENSIONS or mime.startswith("font/") or "font" in mime or resource_type == "font":
        return "web_resources"
    if ext in CODE_EXTENSIONS or mime == "text/css" or "javascript" in mime or resource_type in {"stylesheet", "script"}:
        return "web_resources"
    if ext in DOCUMENT_EXTENSIONS:
        return "attachments"
    if mime in {
        "application/pdf", "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "application/vnd.ms-excel",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        "application/vnd.ms-powerpoint",
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
        "application/zip", "application/x-7z-compressed", "application/x-rar-compressed"
    }:
        return "attachments"
    if mime == "application/octet-stream" and (
        "attachment" in (disposition or "").lower() or download_attr
        or "/attachments/" in urlparse(url).path.lower()
        or "/static/kb/" in urlparse(url).path.lower()
    ):
        return "attachments"
    if "attachment" in (disposition or "").lower() or download_attr:
        return "attachments"
    if mime.startswith("audio/") or ext in {".mp3", ".wav", ".m4a", ".aac", ".flac"}:
        return "audio"
    if mime in {"application/json", "application/xml", "text/xml"} and ext in {".json", ".xml"}:
        return "attachments"
    return None

async def record_network_response(response):
    """Inventory browser-loaded resources by MIME and Content-Disposition, not extension alone."""
    try:
        request = response.request
        headers = await response.all_headers()
        url = response.url
        mime = headers.get("content-type", "")
        disposition = headers.get("content-disposition", "")
        resource_type = request.resource_type
        category = classify_asset(url, mime, disposition, resource_type)
        if category == "video_skipped":
            NETWORK_ASSETS[url] = {"url": url, "category": category, "content_type": mime, "status": "skipped_video"}
        elif category:
            NETWORK_ASSETS[url] = {
                "url": url, "category": category, "content_type": mime,
                "content_disposition": disposition, "resource_type": resource_type
            }
    except Exception:
        return

def on_network_response(response):
    task = asyncio.create_task(record_network_response(response))
    NETWORK_TASKS.add(task)
    task.add_done_callback(NETWORK_TASKS.discard)

def persist_asset_manifest():
    manifest_path = OUTPUT / "media_manifest.json"
    manifest_path.write_text(
        json.dumps({"assets": ASSET_RECORDS}, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

def save_inline_image_asset(asset_url: str) -> bool:
    """Recover base64 image payloads incorrectly converted to relative KB URLs."""
    path = unquote(urlparse(asset_url).path).lstrip("/")
    try:
        payload = base64.b64decode(path, validate=False)
        if payload.startswith(b"\x89PNG\r\n\x1a\n"):
            extension, mime = ".png", "image/png"
        elif payload.startswith((b"GIF87a", b"GIF89a")):
            extension, mime = ".gif", "image/gif"
        elif payload.startswith(b"RIFF") and payload[8:12] == b"WEBP":
            extension, mime = ".webp", "image/webp"
        elif payload.startswith(b"\xff\xd8\xff"):
            extension, mime = ".jpg", "image/jpeg"
        else:
            return False
        directory = OUTPUT / "assets" / "images"
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / (hashlib.sha256(asset_url.encode()).hexdigest()[:14] + "_inline" + extension)
        if not destination.exists():
            destination.write_bytes(payload)
        ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
        ASSET_RECORDS.append({
            "url": asset_url, "path": str(destination.relative_to(OUTPUT)),
            "bytes": len(payload), "content_type": mime, "category": "images",
            "status": "saved_inline", "source": "embedded_base64_recovered"
        })
        SAVED_ASSET_URLS.add(asset_url)
        persist_asset_manifest()
        return True
    except Exception as exc:
        print(f"[INLINE-IMAGE-WARNING] Could not decode embedded image ({len(path)} chars): {exc}", flush=True)
        return False


async def save_asset(session, asset_url: str, fallback_name: str = "asset",
                     download_attr: bool = False, observed: dict | None = None) -> bool:
    """Stream one authorized, non-video asset; classify using response MIME/headers."""
    if save_inline_image_asset(asset_url):
        return True
    if not asset_url.startswith("https://"):
        return False
    if asset_url in SAVED_ASSET_URLS:
        return False
    observed = observed or {}
    if is_video_resource(asset_url, observed.get("content_type", "")):
        ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
        ASSET_RECORDS.append({
            "url": asset_url, "status": "skipped_video",
            "content_type": observed.get("content_type", "")
        })
        persist_asset_manifest()
        return False

    raw_name = Path(urlparse(asset_url).path).name or fallback_name
    name = re.sub(r"[^A-Za-z0-9._-]", "_", unquote(raw_name))[:120] or fallback_name
    timeout = aiohttp.ClientTimeout(total=None, connect=45, sock_read=180)
    temporary = None
    try:
        request_headers = {"Referer": observed.get("referer") or START_URL}
        async with session.get(asset_url, headers=request_headers, timeout=timeout, allow_redirects=True) as response:
            if response.status >= 400:
                raise RuntimeError(f"HTTP {response.status} while downloading resource")
            mime = response.headers.get("content-type", observed.get("content_type", ""))
            disposition = response.headers.get("content-disposition", observed.get("content_disposition", ""))
            final_url = str(response.url)
            if is_video_resource(final_url, mime):
                ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
                ASSET_RECORDS.append({"url": asset_url, "status": "skipped_video", "content_type": mime})
                persist_asset_manifest()
                return False
            category = classify_asset(final_url, mime, disposition,
                                      observed.get("resource_type", ""), download_attr)
            if not category:
                # A link that resolves to an HTML landing/article page is not a
                # binary attachment. Preserve its source link in Markdown, but
                # do not pollute the failed-resource queue with an HTML page.
                if mime.split(";", 1)[0].strip().lower() in {"text/html", "application/xhtml+xml"}:
                    ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
                    ASSET_RECORDS.append({
                        "url": asset_url, "final_url": final_url,
                        "status": "skipped_html_page", "content_type": mime,
                        "referer": observed.get("referer", "")
                    })
                    persist_asset_manifest()
                    return False
                raise RuntimeError(f"Unclassified response; content-type={mime!r}, disposition={disposition!r}")
            if category == "video_skipped":
                return False

            # Prefer the server-provided attachment filename when present.
            match = re.search(r"filename\*=UTF-8''([^;]+)|filename=\"?([^\";]+)", disposition, re.I)
            if match:
                name = unquote(match.group(1) or match.group(2)).strip()
                name = re.sub(r"[^A-Za-z0-9._-]", "_", name)[:160] or fallback_name
            ext = Path(name).suffix.lower()
            if not ext:
                mime_ext = {
                    "application/pdf": ".pdf", "image/jpeg": ".jpg", "image/png": ".png",
                    "image/svg+xml": ".svg", "text/css": ".css", "text/javascript": ".js",
                    "application/javascript": ".js", "font/woff2": ".woff2",
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": ".xlsx",
                    "application/vnd.openxmlformats-officedocument.presentationml.presentation": ".pptx"
                }.get(mime.split(";", 1)[0].lower(), "")
                mime_ext = mime_ext or mimetypes.guess_extension(mime.split(";", 1)[0].lower()) or ""
                name += mime_ext or ".bin"

            directory = OUTPUT / "assets" / category
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / (hashlib.sha256(asset_url.encode()).hexdigest()[:14] + "_" + name)
            temporary = destination.with_suffix(destination.suffix + ".part")
            declared = int(response.headers.get("content-length", "0") or 0)
            if MAX_ASSET_BYTES and declared > MAX_ASSET_BYTES:
                raise RuntimeError(f"Resource exceeds configured limit ({declared} bytes)")
            total = 0
            with temporary.open("wb") as out:
                async for chunk in response.content.iter_chunked(1024 * 1024):
                    total += len(chunk)
                    if MAX_ASSET_BYTES and total > MAX_ASSET_BYTES:
                        raise RuntimeError(f"Resource exceeds configured limit ({total} bytes)")
                    out.write(chunk)
            if total == 0:
                raise RuntimeError("Empty response body")
            temporary.replace(destination)
            SAVED_ASSET_URLS.add(asset_url)
            ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
            ASSET_RECORDS.append({
                "url": asset_url, "final_url": final_url,
                "path": str(destination.relative_to(OUTPUT)), "bytes": total,
                "content_type": mime, "category": category, "status": "saved",
                "content_disposition": disposition
            })
            persist_asset_manifest()
            print(f"[ASSET] {category}: {total:,} bytes — {safe_log_url(asset_url)}", flush=True)
            return True
    except Exception as exc:
        if temporary and temporary.exists():
            temporary.unlink(missing_ok=True)
        ASSET_RECORDS[:] = [x for x in ASSET_RECORDS if x.get("url") != asset_url]
        ASSET_RECORDS.append({
            "url": asset_url, "status": "failed", "error": str(exc)[:500],
            "referer": observed.get("referer", ""),
            "traceback": traceback.format_exc()[-3000:]
        })
        persist_asset_manifest()
        raise

CSS_URL_PATTERN = re.compile(
    r"""url\(\s*['"]?([^'")]+)['"]?\s*\)|@import\s+['"]([^'"]+)""",
    re.I
)

def extract_css_urls(css_text: str):
    """Extract url(...) and @import references from CSS without matching data/blob URLs."""
    return [
        (match.group(1) or match.group(2)).strip()
        for match in CSS_URL_PATTERN.finditer(css_text or "")
        if (match.group(1) or match.group(2))
    ]

async def download_css_dependencies(session):
    """Download CSS-referenced images/fonts/imports in bounded discovery waves."""
    for _ in range(4):
        discovered = []
        for record in list(ASSET_RECORDS):
            if record.get("status") != "saved" or record.get("category") != "web_resources":
                continue
            if not (str(record.get("path", "")).lower().endswith(".css") or "text/css" in record.get("content_type", "").lower()):
                continue
            css_path = OUTPUT / record["path"]
            try:
                css = css_path.read_text(encoding="utf-8", errors="replace")
            except Exception:
                continue
            for raw in extract_css_urls(css):
                if not raw or raw.startswith(("data:", "blob:", "#")):
                    continue
                dep = urljoin(record.get("final_url") or record["url"], raw)
                if dep.startswith("https://") and dep not in SAVED_ASSET_URLS and not is_video_resource(dep):
                    discovered.append(dep)
        if not discovered:
            break
        for dep in dict.fromkeys(discovered):
            try:
                await save_asset(session, dep, "css_dependency")
            except Exception as exc:
                print(f"[CSS-DEPENDENCY-ERROR] {dep}: {exc}", flush=True)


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
async def block_video_request(route):
    """Prevent browser-side downloads of known video files and streaming manifests."""
    if is_video_resource(route.request.url):
        video_url = route.request.url
        if not any(item.get("url") == video_url for item in ASSET_RECORDS):
            ASSET_RECORDS.append({"url": video_url, "status": "skipped_video"})
            persist_asset_manifest()
        print(f"[VIDEO-SKIP] Browser request blocked: {urlparse(video_url).path}", flush=True)
        await route.abort()
    else:
        await route.continue_()

async def load_lazy_content(page):
    """Scroll through long articles so lazy images and other static help assets load."""
    for _ in range(60):
        metrics = await page.evaluate("""() => ({
            y: window.scrollY,
            height: Math.max(document.body.scrollHeight, document.documentElement.scrollHeight),
            viewport: window.innerHeight
        })""")
        if metrics["y"] + metrics["viewport"] >= metrics["height"] - 5:
            break
        await page.evaluate("window.scrollBy(0, Math.max(600, Math.floor(window.innerHeight * 0.8)))")
        await page.wait_for_timeout(180)
    await page.evaluate("window.scrollTo(0, 0)")
    await page.wait_for_timeout(250)

async def expand_navigation_tree(page):
    """Expand visible collapsed StarSteer tree nodes before collecting chapter links."""
    selectors = (
        '[role="tree"] [aria-expanded="false"]',
        '[role="treeitem"][aria-expanded="false"]',
        '.page-tree [aria-expanded="false"]',
        '.navigation-tree [aria-expanded="false"]',
        '.tree-view [aria-expanded="false"]',
        '[data-tree] [aria-expanded="false"]',
        '.sidebar [role="treeitem"][aria-expanded="false"]',
    )
    for _ in range(8):
        expanded = 0
        for selector in selectors:
            try:
                controls = page.locator(selector)
                count = min(await controls.count(), 80)
                for index in range(count):
                    control = controls.nth(index)
                    try:
                        if await control.is_visible():
                            await control.click(timeout=1500)
                            expanded += 1
                    except Exception:
                        continue
            except Exception:
                continue
        if not expanded:
            break
        await page.wait_for_timeout(300)

def is_global_navigation_node(node) -> bool:
    """Return whether a live BeautifulSoup node belongs to site chrome.

    Descendants can remain in a materialized list after an ancestor is
    decomposed. Those descendants have attrs=None; never call Tag.get() on them.
    """
    for parent in [node, *getattr(node, "parents", [])]:
        if getattr(parent, "name", None) in {"header", "footer", "nav", "aside"}:
            return True
        attrs = getattr(parent, "attrs", None)
        if not isinstance(attrs, dict):
            continue
        getter = getattr(parent, "get", None)
        if not callable(getter):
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
    established by graph traversal from the eight user-confirmed roots and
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
    details = {"reason": reason, "page_url": safe_log_url(page.url), "frames": [], "network_and_console_events": AUTH_EVENTS[-150:]}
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
                .filter(r => /solo\.cloud|rogii\.com/i.test(r.name))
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
        item = {"index": index, "url": safe_log_url(frame.url), "inputs": [], "buttons": []}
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
        "type": "requestfailed", "url": safe_log_url(req.url)[:700],
        "failure": (req.failure or "unknown")[:500]
    }))
    def record_auth_response(resp):
        parsed = urlparse(resp.url)
        # Record SSO/identity responses and every HTTP error without query strings,
        # which may contain short-lived signed tokens or session identifiers.
        if parsed.hostname and (
            parsed.hostname == "sso.solo.cloud"
            or parsed.hostname.endswith(".solo.cloud")
            or resp.status >= 400
        ):
            safe_url = parsed._replace(query="", fragment="").geturl()
            if resp.status >= 400 or "/js/" in parsed.path or "/assets/" in parsed.path:
                AUTH_EVENTS.append({
                    "type": "response", "status": resp.status,
                    "url": safe_url[:700], "resource_type": resp.request.resource_type
                })
    page.on("response", record_auth_response)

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
    AUTH_EVENTS.append({"type": "navigation", "text": f"Opened KB start URL; after redirect-settle wait current URL is {safe_log_url(page.url)!r}."})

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
    # Preserve media and video-entity inventories across resumed Actions runs.
    video_index_path = OUTPUT / "videos" / "video_index.json"
    if video_index_path.exists():
        try:
            VIDEO_ENTITIES.extend(deduplicate_video_entities(json.loads(video_index_path.read_text(encoding="utf-8")).get("videos", [])))
        except Exception as exc:
            print(f"[VIDEO-INDEX-WARNING] Could not restore prior video index: {exc}", flush=True)
    manifest_path = OUTPUT / "media_manifest.json"
    if manifest_path.exists():
        try:
            previous = json.loads(manifest_path.read_text(encoding="utf-8"))
            for record in previous.get("assets", []):
                url = record.get("url", "")
                if is_video_resource(url, record.get("content_type", "")) or record.get("status") == "skipped_video":
                    old_path = OUTPUT / record.get("path", "") if record.get("path") else None
                    # Keep previously downloaded video binaries intact. The video index
                    # remains the authoritative metadata inventory for these files.
                    continue
                ASSET_RECORDS.append(record)
            SAVED_ASSET_URLS.update(
                x.get("url") for x in ASSET_RECORDS
                if x.get("url") and x.get("status") in {"saved", "saved_inline"} and x.get("path")
                and (OUTPUT / x["path"]).is_file()
            )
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
                retry_urls = list(dict.fromkeys(saved_state.get("retry", [])))
                queue = deque(saved_state.get("queue", []))
                queue.extend(retry_urls)
                seen = set(saved_state.get("seen", []))
                # Failed pages are in "seen" for deduplication, but must be
                # removed from that set before their explicit retry is attempted.
                seen.difference_update(retry_urls)
                print(f"[RESUME] Restoring scope-v5 checkpoint: {len(seen)} saved URLs, {len(queue)} queued URLs ({len(retry_urls)} explicit retries).", flush=True)
        except Exception as exc:
            print(f"[RESUME-WARNING] Could not read checkpoint ({exc}); starting from the eight seed sections.", flush=True)
            queue = deque(seed_urls); seen = set()
    else:
        # A completed run removes crawl_state.json. Reuse its persisted index rather
        # than interpreting the missing checkpoint as an instruction to recrawl all roots.
        prior_index = OUTPUT / "index.json"
        prior_complete = False
        if prior_index.exists():
            try:
                prior_data = json.loads(prior_index.read_text(encoding="utf-8"))
                prior_report = prior_data.get("report", {})
                prior_seen = set(prior_data.get("visited", []))
                saved_html_pages = sum(1 for path in (OUTPUT/"pages").glob("*.html") if path.is_file())
                prior_complete = (
                    int(prior_report.get("remaining_queue", 1)) == 0
                    and int(prior_report.get("pages_to_retry", 0)) == 0
                    and int(prior_report.get("seed_urls_visited", 0)) == int(prior_report.get("seed_urls_total", -1))
                    and len(prior_seen) > 0
                    and saved_html_pages > 0
                )
                if prior_complete:
                    queue = deque()
                    seen = prior_seen
                    print(
                        f"[ARCHIVE-COMPLETE] Reusing completed archive: "
                        f"{len(seen)} indexed URLs and {saved_html_pages} saved HTML pages; "
                        "no full recrawl required.",
                        flush=True,
                    )
                elif int(prior_report.get("pages_to_retry", 0)) > 0:
                    # The report/CSV ledger may outlive the checkpoint. Recover only
                    # actual page-navigation timeouts, not unrelated asset failures.
                    retry_urls = []
                    retry_ledger = OUTPUT / "failed_pages.csv"
                    if retry_ledger.exists():
                        try:
                            with retry_ledger.open(newline="", encoding="utf-8") as handle:
                                for row in csv.DictReader(handle):
                                    error = row.get("error", "")
                                    url = row.get("url", "")
                                    if url and url.startswith("https://kb.solo.cloud/") and (
                                        "Page.goto:" in error or "Timeout" in error
                                    ):
                                        retry_urls.append(url)
                        except Exception as exc:
                            print(f"[RETRY-LEDGER-WARNING] Could not read failed_pages.csv ({exc}).", flush=True)
                    if retry_urls:
                        queue = deque(dict.fromkeys(retry_urls))
                        seen = prior_seen.difference(retry_urls)
                        print(
                            f"[RESUME-RETRY] Recovered {len(queue)} failed page URL(s) from the retry ledger; "
                            f"{len(seen)} previously saved URLs remain deduplicated.",
                            flush=True,
                        )
                    else:
                        queue = deque(seed_urls)
                        seen = set()
                        print("[RESUME-WARNING] Retry count is nonzero but no page-timeout URL was recoverable; restarting from the configured roots.", flush=True)
            except Exception as exc:
                print(f"[ARCHIVE-INDEX-WARNING] Could not verify prior completion ({exc}); starting from the eight seed sections.", flush=True)
        if not prior_complete:
            queue = deque(seed_urls); seen = set()
    failures=[]; page_failures=[]; pages=0; assets=0
    (OUTPUT/"pages").mkdir(exist_ok=True); (OUTPUT/"assets").mkdir(exist_ok=True)
    async with async_playwright() as p:
        browser=await p.chromium.launch(headless=True)
        context=await browser.new_context(accept_downloads=True, ignore_https_errors=False)
        page=await context.new_page()
        await authenticate(page)
        await context.route("**/*", block_video_request)
        page.on("response", on_network_response)
        from http.cookies import SimpleCookie
        cookie_jar = aiohttp.CookieJar(unsafe=True)
        for cookie in await context.cookies():
            domain = cookie.get("domain") or "kb.solo.cloud"
            cookie_host = domain.lstrip(".")
            morsels = SimpleCookie()
            morsels[cookie["name"]] = cookie["value"]
            morsels[cookie["name"]]["domain"] = domain
            morsels[cookie["name"]]["path"] = cookie.get("path") or "/"
            if cookie.get("secure"):
                morsels[cookie["name"]]["secure"] = True
            cookie_jar.update_cookies(morsels, response_url=URL("https://" + cookie_host + "/"))
        asset_session = aiohttp.ClientSession(cookie_jar=cookie_jar, headers={"User-Agent": "Mozilla/5.0 StarSteer-KB-Archive/1.0"})
        while queue and pages < MAX_PAGES:
            NETWORK_ASSETS.clear()
            url=urldefrag(queue.popleft())[0]
            if url in seen or not allowed(url): continue
            try:
                response=await goto_with_fallback(page, url, timeout=90000)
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
                await expand_navigation_tree(page)
                await load_lazy_content(page)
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
                page_title_for_video = soup.title.get_text(" ", strip=True) if soup.title else final_url
                VIDEO_ENTITIES.extend(extract_video_entities(soup, final_url, page_title_for_video))
                VIDEO_ENTITIES[:] = deduplicate_video_entities(VIDEO_ENTITIES)
                persist_video_index()
                stem=safe_name(final_url)
                diag_stem = f"{stem}_{hashlib.sha1(final_url.encode('utf-8')).hexdigest()[:8]}"
                content_root, content_anchors, scope_audit = documentation_anchors(soup)
                diagnostics_dir = OUTPUT / "diagnostics"
                diagnostics_dir.mkdir(parents=True, exist_ok=True)
                (diagnostics_dir / f"scope_{diag_stem}.json").write_text(
                    json.dumps({
                        "requested_url": url, "final_url": final_url,
                        "page_title": soup.title.get_text(" ", strip=True) if soup.title else "",
                        "scope": scope_audit,
                    }, indent=2), encoding="utf-8",
                )
                if content_root is None:
                    # Solo folder/container routes often have no article body but
                    # expose the next level of the documentation tree. Preserve
                    # their links and HTML instead of retrying them forever.
                    structural_links = list(dict.fromkeys(
                        list(soup.find_all("a", href=True)) + navigation_tree_anchors(soup)
                    ))
                    discovered_children = 0
                    for anchor in structural_links:
                        href = anchor.get("href") or anchor.get("data-href") or anchor.get("data-url")
                        if not href:
                            continue
                        target = urldefrag(urljoin(final_url, href))[0]
                        if in_starsteer_tree(target) and target not in seen and target not in queue:
                            queue.append(target)
                            discovered_children += 1
                    (diagnostics_dir / f"unparsed_{diag_stem}.html").write_text(html, encoding="utf-8")
                    if discovered_children:
                        title = soup.title.get_text(" ", strip=True) if soup.title else final_url
                        links_md = "\n".join(
                            f"- [{a.get_text(' ', strip=True) or a.get('href')}]({urljoin(final_url, a.get('href'))})"
                            for a in structural_links if a.get("href") and in_starsteer_tree(urljoin(final_url, a.get("href")))
                        )
                        (OUTPUT / "pages" / (stem + ".md")).write_text(
                            f"# {title}\n\nSource: {final_url}\n\nStructural navigation/container page; article body not exposed.\n\n{links_md}\n",
                            encoding="utf-8"
                        )
                        (OUTPUT / "pages" / (stem + ".html")).write_text(html, encoding="utf-8")
                        seen.add(url); seen.add(final_url); pages += 1
                        print(f"[CONTAINER] Preserved navigation container {final_url}; discovered {discovered_children} child links.", flush=True)
                    else:
                        # Source returned a page but exposed no article or child
                        # links. Preserve it as a snapshot and stop retrying.
                        title = soup.title.get_text(" ", strip=True) if soup.title else final_url
                        (OUTPUT / "pages" / (stem + ".html")).write_text(html, encoding="utf-8")
                        (OUTPUT / "pages" / (stem + ".md")).write_text(
                            f"# {title}\n\nSource: {final_url}\n\n"
                            "Archive note: Solo returned no extractable article body or child links. "
                            "The original HTML snapshot is preserved beside this file.\n",
                            encoding="utf-8"
                        )
                        seen.add(url); seen.add(final_url); pages += 1
                        failures.append({"url": url, "error": "source_unavailable: HTTP response received but no article body or child links were exposed; raw HTML snapshot preserved."})
                        print(f"[SOURCE-SKIP] Preserved empty/container response without retry: {final_url}", flush=True)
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
                    # Keep short/empty source pages searchable without retry loops.
                    (diagnostics_dir / f"unparsed_{stem}.html").write_text(html, encoding="utf-8")
                    (OUTPUT / "pages" / (stem + ".html")).write_text(html, encoding="utf-8")
                    (OUTPUT / "pages" / (stem + ".md")).write_text(
                        f"# {title}\n\nSource: {final_url}\n\n"
                        f"Archive note: source page exposed only {len(article_text)} extractable text characters. "
                        "Original HTML snapshot retained.\n",
                        encoding="utf-8"
                    )
                    seen.add(url); seen.add(final_url); pages += 1
                    failures.append({"url": url, "error": f"source_unavailable: article body too short ({len(article_text)} characters); raw HTML snapshot preserved."})
                    print(f"[SOURCE-SKIP] Preserved short source page without retry: {final_url}", flush=True)
                    continue
                md = to_markdown(str(article_soup), heading_style="ATX")
                (OUTPUT/"pages"/(stem+".md")).write_text(
                    f"# {title}\n\nSource: {final_url}\n\n{md}", encoding="utf-8"
                )
                (OUTPUT/"pages"/(stem+".html")).write_text(html, encoding="utf-8")
                seen.add(url)
                seen.add(final_url)
                links=[]
                download_links=[]
                tree_anchors = navigation_tree_anchors(soup)
                all_page_anchors = list(dict.fromkeys(content_anchors + tree_anchors))
                for anchor in all_page_anchors:
                    href = (anchor.get("href") or anchor.get("data-href")
                            or anchor.get("data-url") or anchor.get("data-download-url")
                            or anchor.get("data-file-url") or anchor.get("data-attachment-url"))
                    if not href:
                        continue
                    target = urldefrag(urljoin(final_url, href))[0]
                    if target.startswith(SKIP_SCHEMES):
                        continue
                    ext = Path(urlparse(target).path).suffix.lower()
                    download_attr = anchor.has_attr("download")
                    anchor_label = " ".join([
                        anchor.get_text(" ", strip=True),
                        str(anchor.get("title") or ""),
                        str(anchor.get("aria-label") or "")
                    ]).lower()
                    download_hint = bool(re.search(r"\b(download|attachment|export|pdf|document|file)\b", anchor_label))
                    attachment_path = any(part in urlparse(target).path.lower() for part in ("/download/", "/attachment/", "/attachments/", "/file/"))
                    if is_video_resource(target):
                        if not any(x.get("url") == target for x in ASSET_RECORDS):
                            ASSET_RECORDS.append({"url": target, "status": "skipped_video"})
                        continue
                    # Internal flat-URL knowledge-base pages must be crawled as
                    # pages even when their labels contain "Export", "PDF" or "File".
                    if allowed(target) and not ext and not download_attr and not attachment_path:
                        if in_starsteer_tree(target) and target not in seen and target not in queue:
                            queue.append(target)
                    elif download_attr or download_hint or attachment_path or ext in ATTACHMENTS:
                        if target.startswith("https://") and not is_video_resource(target):
                            download_links.append((target, download_attr or attachment_path))
                    elif in_starsteer_tree(target) and target not in seen and target not in queue:
                        queue.append(target)

                # Capture the entire visible tree even when chapter links are outside the article body.
                for anchor in tree_anchors:
                    target = urldefrag(urljoin(final_url, anchor.get("href", "")))[0]
                    if in_starsteer_tree(target) and target not in seen and target not in queue:
                        queue.append(target)

                # Gather DOM assets. Video source URLs are deliberately excluded; video posters remain images.
                resource_urls = {}
                # Captions/subtitles are text documentation assets, not video binaries.
                for video_entity in VIDEO_ENTITIES:
                    if video_entity.get("page_url") == final_url:
                        for caption_url in video_entity.get("captions", []):
                            if caption_url.startswith("https://"):
                                resource_urls[caption_url] = {"referer": final_url, "download_attr": True}
                for tag in soup.find_all(["img", "source", "video", "audio", "iframe", "object", "embed"]):
                    is_video_tag = tag.name == "video" or (tag.name == "source" and tag.find_parent("video"))
                    for attr in ("src", "poster", "data", "data-src", "data-original", "data-lazy-src"):
                        value = tag.get(attr)
                        if value and not (is_video_tag and attr == "src"):
                            absolute = urljoin(final_url, value)
                            if absolute.startswith("https://") and not is_video_resource(absolute):
                                resource_urls[absolute] = {"referer": final_url}
                    srcset = tag.get("srcset") or tag.get("data-srcset")
                    if srcset and tag.name not in {"video", "source"}:
                        for candidate in srcset.split(","):
                            value = candidate.strip().split(" ")[0]
                            absolute = urljoin(final_url, value) if value else ""
                            if absolute.startswith("https://") and not is_video_resource(absolute):
                                resource_urls[absolute] = {"referer": final_url}

                for tag in soup.find_all(["link", "script", "image"]):
                    value = tag.get("href") or tag.get("src") or tag.get("xlink:href")
                    if value:
                        absolute = urljoin(final_url, value)
                        if absolute.startswith("https://") and not is_video_resource(absolute):
                            resource_urls[absolute] = {"referer": final_url}

                for tag in soup.find_all(style=True):
                    for raw in extract_css_urls(tag.get("style", "")):
                        absolute = urljoin(final_url, raw)
                        if absolute.startswith("https://") and not is_video_resource(absolute):
                            resource_urls[absolute] = {"referer": final_url}
                for style_tag in soup.find_all("style"):
                    for raw in extract_css_urls(style_tag.get_text(" ")):
                        absolute = urljoin(final_url, raw)
                        if absolute.startswith("https://") and not is_video_resource(absolute):
                            resource_urls[absolute] = {"referer": final_url}

                # Wait for browser response metadata; this catches extensionless downloads and CDN resources.
                if NETWORK_TASKS:
                    await asyncio.gather(*list(NETWORK_TASKS), return_exceptions=True)
                for observed_url, observed in NETWORK_ASSETS.items():
                    if observed.get("category") == "video_skipped":
                        if not any(x.get("url") == observed_url for x in ASSET_RECORDS):
                            ASSET_RECORDS.append({"url": observed_url, "status": "skipped_video", "content_type": observed.get("content_type", "")})
                        continue
                    resource_urls[observed_url] = {**observed, "referer": final_url}

                for asset_url, metadata in resource_urls.items():
                    if is_video_resource(asset_url, metadata.get("content_type", "")):
                        continue
                    try:
                        if await save_asset(
                            asset_session, asset_url, "resource",
                            download_attr=metadata.get("download_attr", False),
                            observed={**metadata, "referer": final_url}
                        ):
                            assets += 1
                    except Exception as e:
                        failures.append({"url": asset_url, "error": str(e)})

                for asset_url, download_attr in download_links:
                    try:
                        if await save_asset(
                            asset_session, asset_url, "attachment",
                            download_attr=download_attr,
                            observed={"referer": final_url}
                        ):
                            assets += 1
                    except Exception as e:
                        failures.append({"url": asset_url, "error": str(e)})

                # CSS imports, images and fonts are second-level dependencies; expand in bounded waves.
                try:
                    await download_css_dependencies(asset_session)
                except Exception as css_error:
                    failures.append({"url": final_url, "error": f"CSS dependency discovery: {css_error}"})

                pages+=1
                print(f"[{pages}] {final_url}",flush=True)
                await asyncio.sleep(DELAY)
                # Save progress and recycle the renderer every five pages.
                if pages % 5 == 0:
                    state_file.write_text(json.dumps({"scope_version": 5, "seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
                    await page.close()
                    page = await context.new_page()
                    page.on("response", on_network_response)
                    gc.collect()
            except Exception as e:
                failures.append({"url":url,"error":str(e)})
                if url not in page_failures and url not in seen:
                    page_failures.append(url)
                print(f"[ERROR] {url}: {e}",flush=True)
                print(traceback.format_exc(), flush=True)
        persist_asset_manifest()
        await download_small_direct_videos(asset_session)
        persist_video_index()
        await asset_session.close()
        await browser.close()
    if queue or page_failures:
        state_file.write_text(json.dumps({"scope_version": 5, "seen": sorted(seen), "queue": list(queue), "retry": page_failures}, indent=2), encoding="utf-8")
        print(f"[CHECKPOINT] Saved {len(queue)} queued URLs and {len(page_failures)} failed pages for retry on the next run.", flush=True)
    else:
        state_file.unlink(missing_ok=True)
        print("[COMPLETE] All discovered documentation URLs have been processed.", flush=True)
    (OUTPUT/"media_manifest.json").write_text(json.dumps({"assets": ASSET_RECORDS}, indent=2), encoding="utf-8")
    report={"started_at":crawl_started_at,"finished_at":datetime.now(timezone.utc).isoformat(),"start_url":START_URL,"seed_urls":seed_urls,"allowed_hosts":sorted(ALLOWED_HOSTS),"pages_saved":pages,"pages_seen_total":len(seen),"seed_urls_total":len(seed_urls),"seed_urls_visited":sum(1 for seed in seed_urls if seed in seen),"assets_saved":sum(1 for x in ASSET_RECORDS if x.get("status") in {"saved", "saved_inline"}),"assets_bytes":sum(x.get("bytes",0) for x in ASSET_RECORDS if x.get("status") in {"saved", "saved_inline"}),"videos_skipped":sum(1 for x in ASSET_RECORDS if x.get("status")=="skipped_video"),"assets_failed":sum(1 for x in ASSET_RECORDS if x.get("status")=="failed"),"assets_skipped_html":sum(1 for x in ASSET_RECORDS if x.get("status")=="skipped_html_page"),"failed_items":len(failures),"remaining_queue":len(queue),"pages_to_retry":len(page_failures)}
    (OUTPUT/"index.json").write_text(json.dumps({"report":report,"visited":sorted(seen)},indent=2),encoding="utf-8")
    (OUTPUT/"crawl_report.md").write_text("# StarSteer KB crawl report\n\n"+ "\n".join(f"- **{k}:** {v}" for k,v in report.items()),encoding="utf-8")
    with (OUTPUT/"failed_pages.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["url","error"]); w.writeheader(); w.writerows(failures)
    saved_html_pages = sum(1 for path in (OUTPUT/"pages").glob("*.html") if path.is_file())
    if pages == 0 and saved_html_pages == 0:
        raise RuntimeError("No pages were saved in this run and no saved HTML pages exist in the restored archive. Review authentication and crawl diagnostics.")
    if pages == 0:
        print(f"[RESUME-OK] No new pages were needed; restored archive contains {saved_html_pages} saved HTML pages.", flush=True)
    print(json.dumps(report,indent=2))

if __name__=="__main__": asyncio.run(main())
