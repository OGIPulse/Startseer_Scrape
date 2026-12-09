"""Video entity extraction for the StarSteer knowledge archive.

Video binaries are intentionally not fetched. This module preserves the knowledge
entity and references needed to find, identify and understand each video later.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag

VIDEO_EXTENSIONS = {
    ".mp4", ".m4v", ".mov", ".avi", ".mkv", ".webm", ".ogv", ".mpeg",
    ".mpg", ".m3u8", ".m3u", ".mpd", ".3gp", ".3g2", ".flv", ".f4v",
    ".wmv", ".asf", ".vob", ".m2ts", ".mts", ".m2v", ".rm", ".rmvb", ".mxf",
}
VIDEO_HOST_HINTS = (
    "youtube.com", "youtu.be", "vimeo.com", "wistia.", "brightcove.",
    "kaltura.", "jwplayer.", "vidyard.", "player.vimeo.com",
)
CAPTION_EXTENSIONS = {".vtt", ".srt", ".ass", ".ssa", ".ttml", ".dfxp"}
VIDEO_MIME = {"video/mp4", "video/webm", "video/ogg", "application/vnd.apple.mpegurl", "application/dash+xml"}


def _absolute(base: str, value: str | None) -> str:
    if not value:
        return ""
    value = value.strip()
    if not value or value.startswith(("data:", "blob:", "javascript:", "#")):
        return ""
    return urldefrag(urljoin(base, value))[0]


def _is_video_url(url: str, mime: str = "") -> bool:
    parsed = urlparse(url)
    return (
        parsed.path.lower().endswith(tuple(VIDEO_EXTENSIONS))
        or mime.lower().split(";", 1)[0].strip() in VIDEO_MIME
        or any(host in (parsed.hostname or "").lower() for host in VIDEO_HOST_HINTS)
        or "video" in parsed.path.lower() and any(k in parsed.path.lower() for k in ("embed", "player", "watch"))
    )


def extract_video_entities(soup, page_url: str, page_title: str = "") -> list[dict]:
    """Extract video objects, embeds, source URLs, posters and caption references."""
    entities: dict[str, dict] = {}

    def add(url: str, *, title: str = "", description: str = "", poster: str = "",
            embed_url: str = "", source_type: str = "", captions: list[str] | None = None):
        url = _absolute(page_url, url)
        embed_url = _absolute(page_url, embed_url)
        if not url and not embed_url:
            return
        # Prefer a useful source filename over the generic Solo page title.
        candidate = title.strip()
        filename = re.sub(r"[_-]+", " ", Path(urlparse(url or embed_url).path).stem).strip()
        generic = {"", "video", "watch the video", "watch video", "rogii | help resources"}
        if candidate.lower() in generic or candidate == page_title:
            title = filename.title() if filename else candidate or page_title
        key = url or embed_url
        item = entities.setdefault(key, {
            "entity_type": "video",
            "page_url": page_url,
            "page_title": page_title,
            "video_url": url or embed_url,
            "embed_url": embed_url,
            "title": "",
            "description": "",
            "poster_url": "",
            "source_type": source_type or "embedded_or_linked",
            "captions": [],
            "binary_downloaded": False,
            "binary_policy": "not_downloaded_video_metadata_only",
        })
        for field, value in (("title", title), ("description", description), ("poster_url", _absolute(page_url, poster))):
            if value and not item.get(field):
                item[field] = value.strip() if isinstance(value, str) else value
        if source_type and item["source_type"] == "embedded_or_linked":
            item["source_type"] = source_type
        for caption in captions or []:
            absolute = _absolute(page_url, caption)
            if absolute and absolute not in item["captions"]:
                item["captions"].append(absolute)

    # OpenGraph/Twitter metadata and JSON-LD VideoObject entities.
    meta = {}
    for tag in soup.find_all("meta"):
        key = (tag.get("property") or tag.get("name") or "").lower()
        value = tag.get("content") or ""
        if key and value:
            meta[key] = value
    og_video = meta.get("og:video:secure_url") or meta.get("og:video") or meta.get("twitter:player")
    if og_video:
        add(og_video, title=meta.get("og:title") or page_title,
            description=meta.get("og:description", ""),
            poster=meta.get("og:image") or meta.get("twitter:image", ""),
            source_type="open_graph_or_twitter")

    def walk_jsonld(value):
        if isinstance(value, list):
            for child in value:
                walk_jsonld(child)
        elif isinstance(value, dict):
            kind = value.get("@type", "")
            kinds = kind if isinstance(kind, list) else [kind]
            if any(str(k).lower() == "videoobject" for k in kinds):
                content_url = value.get("contentUrl") or value.get("url") or ""
                embed = value.get("embedUrl") or ""
                thumb = value.get("thumbnailUrl") or ""
                if isinstance(thumb, list):
                    thumb = thumb[0] if thumb else ""
                add(content_url or embed, title=value.get("name", ""),
                    description=value.get("description", ""), poster=thumb,
                    embed_url=embed, source_type="schema.org/VideoObject")
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk_jsonld(child)

    for script in soup.find_all("script", attrs={"type": re.compile(r"ld\+json", re.I)}):
        try:
            walk_jsonld(json.loads(script.string or script.get_text() or "{}"))
        except (ValueError, TypeError):
            continue

    # Native HTML5 video and source/track elements.
    for video in soup.find_all("video"):
        sources = []
        for source in video.find_all(["source"]):
            src = source.get("src")
            if src:
                sources.append(_absolute(page_url, src))
        direct = video.get("src") or (sources[0] if sources else "")
        captions = [track.get("src") for track in video.find_all("track") if track.get("src")]
        add(direct, title=video.get("title") or video.get("aria-label") or page_title,
            poster=video.get("poster", ""), source_type="html5_video", captions=captions)
        for source_url in sources[1:]:
            add(source_url, title=video.get("title") or page_title,
                poster=video.get("poster", ""), source_type="html5_video",
                captions=captions)

    # Embedded video players. Avoid treating generic site iframes as videos.
    for frame in soup.find_all(["iframe", "embed"]):
        src = frame.get("src") or frame.get("data-src") or frame.get("data")
        absolute = _absolute(page_url, src)
        if absolute and _is_video_url(absolute):
            add(absolute, title=frame.get("title") or frame.get("aria-label") or page_title,
                source_type="iframe_or_embed")

    # Direct video hyperlinks and caption tracks.
    for anchor in soup.find_all("a", href=True):
        href = _absolute(page_url, anchor.get("href"))
        label = anchor.get_text(" ", strip=True) or anchor.get("title") or ""
        ext = urlparse(href).path.lower().rsplit(".", 1)[-1] if "." in urlparse(href).path else ""
        if _is_video_url(href):
            add(href, title=label or page_title, source_type="video_hyperlink")
        elif "." + ext in CAPTION_EXTENSIONS:
            # Attach captions to the only video on this page when unambiguous.
            if len(entities) == 1:
                only = next(iter(entities.values()))
                if href not in only["captions"]:
                    only["captions"].append(href)

    # Explicit track elements outside a video container.
    for track in soup.find_all("track", src=True):
        caption = _absolute(page_url, track.get("src"))
        if caption and len(entities) == 1:
            only = next(iter(entities.values()))
            if caption not in only["captions"]:
                only["captions"].append(caption)

    return list(entities.values())


_GENERIC_VIDEO_TITLES = {"", "video", "watch the video", "watch video", "rogii | help resources"}

def _video_filename_title(url: str) -> str:
    from urllib.parse import unquote
    from pathlib import PurePosixPath
    name = re.sub(r"[_-]+", " ", unquote(PurePosixPath(urlparse(url).path).stem)).strip()
    if not name:
        return ""
    acronyms = {"xyz":"XYZ","api":"API","pdf":"PDF","las":"LAS","segy":"SEGY","rop":"ROP","tvd":"TVD","md":"MD","ssug":"SSUG","witsml":"WITSML"}
    return " ".join(acronyms.get(word.lower(), word[:1].upper()+word[1:]) for word in name.split())


def _video_fallback_title(url: str, page_url: str = "") -> str:
    """Use page context when the media filename itself is only 'video'."""
    filename = _video_filename_title(url)
    if filename and filename.lower() not in _GENERIC_VIDEO_TITLES:
        return filename
    from urllib.parse import unquote
    page_name = unquote(urlparse(page_url).path.rsplit("/", 1)[-1]).replace("+", " ")
    page_name = re.sub(r"\\s+", " ", page_name).strip(" ._-")
    page_name = re.sub(r"^\\d+(?:\\.\\d+)*\\s*", "", page_name).strip()
    if page_name and page_name.lower() not in _GENERIC_VIDEO_TITLES:
        return f"{page_name} video"
    return filename or page_name


def deduplicate_video_entities(items):
    """Merge records by media URL; retain source pages, captions and downloaded-file metadata."""
    merged = {}
    for raw in items:
        item = dict(raw)
        url = (item.get("video_url") or item.get("embed_url") or "").strip()
        if not url:
            continue
        key = urldefrag(url)[0]
        page = item.get("page_url", "")
        item["source_pages"] = list(dict.fromkeys((item.get("source_pages") or []) + ([page] if page else [])))
        title = (item.get("title") or "").strip()
        if title.lower() in _GENERIC_VIDEO_TITLES or title.lower() == (item.get("page_title") or "").strip().lower():
            item["title"] = _video_fallback_title(url, item.get("page_url", "")) or title
        if key not in merged:
            merged[key] = item
            continue
        current = merged[key]
        current["source_pages"] = list(dict.fromkeys((current.get("source_pages") or []) + item["source_pages"]))
        for field in ("description","poster_url","embed_url","content_type","sha256","local_path","bytes"):
            if not current.get(field) and item.get(field):
                current[field] = item[field]
        if (not current.get("title") or current["title"].lower() in _GENERIC_VIDEO_TITLES) and item.get("title"):
            current["title"] = item["title"]
        current["captions"] = list(dict.fromkeys((current.get("captions") or []) + (item.get("captions") or [])))
        if item.get("binary_downloaded"):
            for field in ("binary_downloaded","binary_policy","local_path","bytes","sha256","content_type"):
                if item.get(field) is not None:
                    current[field] = item[field]
        if current.get("source_type") in ("","embedded_or_linked") and item.get("source_type"):
            current["source_type"] = item["source_type"]
    return list(merged.values())
