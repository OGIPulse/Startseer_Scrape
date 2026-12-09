# StarSteer Knowledge Base archive

Private, GitHub Actions–operated archive of the authorized StarSteer Knowledge Base on Solo Cloud. The purpose is to preserve the complete help corpus as a searchable technical reference for ChatGPT-assisted development of Geosteering Pro.

## GitHub-only operation

1. Keep this repository **private**.
2. Configure ROGII_USERNAME and ROGII_PASSWORD under **Settings → Secrets and variables → Actions**.
3. Run **Actions → StarSteer KB crawl → Run workflow** on main after reviewing/merging the archive implementation.
4. Repeat the workflow until the crawl report confirms that all discovered pages and resources are accounted for.
5. Inspect the archive and workflow artifact after each run.

Credentials are injected only as process environment variables from Actions Secrets. They are never written to source, logs, artifacts, caches or browser-state files. The crawler respects Solo authentication and licensing controls; it does not bypass MFA, CAPTCHA or access restrictions.

## Scope

The crawler seeds all eight known StarSteer sections:

1. /StarSteer
2. /StarSteer+Quick+Start+Guide
3. /StarSteer+Manual
4. /Best+Geosteering+Practices
5. /Webinar+Recordings
6. /Additional+Modules
7. /Python+Script+Database
8. /Limitations

It recursively follows discovered article/chapter links and inventories/downloads resources exposed by the pages, including images, responsive images, diagrams, GIFs, PDFs, Office files, ZIP/sample archives, scripts, datasets, fonts, CSS, JavaScript, source maps and audio.

### Video policy: preserve the knowledge, not necessarily the binary

Streaming manifests and segments are never downloaded. Direct ROGII-hosted tutorial videos may be downloaded only within the configured limits (50 MiB per file and 250 MiB total); other videos remain indexed as metadata. Every discovered video is represented in documentation/videos/video_index.json with source-page associations, page title, media/embed URL, title, description, poster/thumbnail URL, source type, caption/transcript references and binary-download status. Captions/subtitles such as VTT and SRT are treated as text documentation and downloaded when accessible. Video posters remain normal image assets.

The index captures native HTML5 video, source/track elements, common embedded players, OpenGraph/Twitter metadata, Schema.org VideoObject metadata and direct video links. It cannot guarantee a transcript where the provider does not expose captions or transcript text.

## Repository storage policy

**The repository is the durable archive; Actions artifacts and cache are supplementary.**

- Markdown pages, rendered HTML, media files, manifests, video metadata, crawl indexes and reports are committed to this private repository.
- Assets up to the LFS threshold remain ordinary Git files.
- Individual assets larger than 50 MiB are tracked with Git LFS by the workflow. LFS storage/bandwidth quotas still apply; an LFS quota failure must be treated as an archive failure, not as successful preservation.
- The crawler has no per-file download cap by default (MAX_ASSET_BYTES=0), and streams downloads to disk rather than buffering entire files in memory.
- Actions cache is used only to resume the crawl. The artifact is a convenience copy, not the sole location of the archive.

GitHub rejects ordinary Git files above 100 MiB. Git LFS is used for large individual assets; check the account's LFS quota before a large archive run. Keep the repository private because the help materials may be proprietary.

## Output layout

    documentation/
    ├── pages/                 # Markdown + rendered HTML for every visited page
    ├── assets/
    │   ├── images/            # Screenshots, diagrams, posters, GIFs
    │   ├── attachments/       # PDFs, Office docs, ZIPs, scripts, datasets
    │   ├── web_resources/     # CSS, JS, source maps, fonts
    │   └── audio/             # Audio help resources, when present
    ├── videos/
    │   ├── video_index.json  # Deduplicated video entities, source pages, metadata and captions\n    │   └── media/             # Small direct ROGII-hosted videos within strict limits
    ├── media_manifest.json   # Per-resource URL, path, bytes, MIME and status
    ├── index.json            # Visited pages and crawl totals
    ├── crawl_report.md       # Human-readable completion/coverage report
    ├── failed_pages.csv      # Failed page and resource attempts
    └── crawl_state.json      # Resume queue while work remains

## Completion criteria

A green workflow or a large archive is not proof of completeness. The archive is complete only when:

1. All eight seed sections are visited successfully.
2. The discovered page queue and retry queue are empty.
3. Every discovered image, GIF, document, attachment, script, dataset and other non-video resource has a recorded status.
4. Every discovered video has a metadata entity, and any available captions/transcripts are captured.
5. No streaming manifests or segments are present; direct ROGII video binaries obey the per-file and aggregate limits.
6. Failures, inaccessible resources, unsupported formats and oversized/LFS quota errors are explicitly reviewed.
7. The page/resource manifests reconcile with files actually present in the repository.

A provider-side authentication failure means the crawl is blocked; it must not be reported as complete. If Solo SSO fails to initialize on GitHub-hosted runners, retain the diagnostic artifact and request a supported automation path from ROGII/Solo. Never add passwords, cookies or browser profiles to the repository.

## Current status

The current implementation is still subject to a successful authenticated full crawl. Previous attempts were blocked before the Solo login interface initialized, and the earlier crawl checkpoint had a non-empty queue. Do not treat the existing partial Markdown corpus as the complete StarSteer manual.
