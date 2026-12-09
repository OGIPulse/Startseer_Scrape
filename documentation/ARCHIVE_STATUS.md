# StarSteer archive status

## Objective

Maintain a durable, searchable StarSteer knowledge archive in this private repository for technical reference and ChatGPT-assisted development of Geosteering Pro. The repository archive is the canonical copy; Actions artifacts and caches are recovery/transfer mechanisms, not replacements.

## Current verified archive snapshot

Last successful authenticated crawl: **2026-12-09 09:33:57–10:41:53 UTC**.

- **680 pages saved** and **681 URLs seen**; all **8/8** configured root sections visited.
- **4,416 assets saved**, totaling **4,146,046,961 bytes**.
- Repository tree currently contains **4,246 image files** and **137 attachment files**.
- **183 unique video entities** indexed after merging **10 duplicate records**.
- All **175 generic video titles** have been backfilled, including filename-generic clips now labeled from their source-page context.
- **25 downloaded video files** are preserved under `documentation/videos/media/` (**227,973,430 bytes**). Video metadata, source-page links, local paths, sizes and hashes remain indexed.
- **26 legacy HTML asset responses** have been reclassified as knowledge-base pages. Each is also present in `documentation/pages/` as an HTML and/or Markdown page, rather than being treated as a downloadable binary.
- **7 genuine external asset failures** remain documented (HTTP 401/403); these are not counted as missing StarSteer HTML pages.

## Remaining action — one page retry

The persisted scope-v5 checkpoint contains exactly one retry URL:

`https://kb.solo.cloud/DrillSpot+Object+Tree`

The prior authenticated retry attempt (Actions run #30) reached the StarSteer KB, but the old crawler revision then exited with a zero-new-pages error before accepting the restored archive. The current crawler fixes that resume path and retries a slow page navigation at the response-commit stage if DOMContentLoaded times out.

The retry is **not yet verified complete**. Run the **StarSteer KB crawl** workflow from GitHub Actions using the current `main` branch. It restores the existing cache/checkpoint and should process the single queued page; it must not start a fresh archive. Afterward verify that the retry list is empty, the page is saved or its source-side failure is explicitly recorded, and all existing media files still reconcile with their manifests.

## Preservation guarantees

- Existing page snapshots, image files, attachments, non-video resources and downloaded video files are retained during incremental repairs.
- Video-index deduplication merges metadata by media URL and retains all source-page references, captions, and downloaded-file metadata.
- A resumed run must not delete or rewrite already downloaded media simply to rebuild metadata.
- Video binaries remain bounded by the crawler's existing per-file and total-download limits; video entities and accessible captions remain indexed even when a binary is not downloaded.

## Completion criteria

1. All configured root sections are visited.
2. The queue and retry list both reach zero.
3. Every discovered non-video resource is saved or has a documented, reviewed source-side failure/exclusion.
4. Every discovered video has a metadata entity; accessible captions/transcripts are retained.
5. Existing downloaded media and their hashes/paths reconcile with the manifests.
6. The final report, page index, media manifest and video index agree.
7. Report 100% completion only after the remaining `DrillSpot Object Tree` retry is resolved and the archive is reconciled.

## Authentication and access

The current crawl uses the configured ROGII/Solo credentials through GitHub Actions secrets. Do not bypass MFA/CAPTCHA or store passwords, cookies or browser profiles in the repository.

## Repository integrity audit — 2026-12-09

The full Git Trees API audit of `main` at commit `06b9588bf3de94dead36a32c011b6e4826113b81` returned **5,809 tree entries** with `truncated=false`. The archive is not missing the files hidden by GitHub's web directory browser.

GitHub's directory page truncation message is a presentation limit, not a repository deletion or upload error. For `documentation/assets/images/`, the exact reconciliation is **1,000 displayed + 3,246 omitted = 4,246 files**; the complete Git tree independently confirms all **4,246 image blobs**.

Verified tracked-file counts from that complete tree:

- Images: **4,246 files** (2,371,446,529 bytes).
- Attachments: **137 files** (69,192,470 bytes).
- Downloaded videos: **25 files** (227,973,430 bytes).
- HTML page snapshots: **668 files**.
- Markdown page snapshots: **669 files**.

The media manifest contains **4,635 records**: 4,413 with status `saved`, 3 `saved_inline`, 49 `skipped_html_page`, 163 `skipped_video`, and 7 `failed`. Thus the saved/saved-inline total is **4,416**, consistent with the crawl report. The 49 HTML-page classifications and 163 video skips are not binary-download failures; the seven `failed` records remain separately documented for review.

The latest validation workflow run [#51](https://github.com/OGIPulse/Startseer_Scrape/actions/runs/48347043221) completed successfully against this commit. The remaining crawl-completion blocker is still the single `DrillSpot+Object+Tree` retry recorded above; the integrity audit does not mark the crawl 100% complete.

