# StarSteer Knowledge Base archive crawler

Private GitHub Actions crawler for the authorized StarSteer Knowledge Base on Solo Cloud. **The intended execution environment is GitHub Actions; no crawler installation or execution on your PC is required.**

## GitHub-only operation

1. Keep this repository **private**.
2. Configure repository secrets under **Settings → Secrets and variables → Actions**:
   - `ROGII_USERNAME` — authorized Solo/ROGII login
   - `ROGII_PASSWORD` — password
3. Open **Actions → StarSteer KB crawl → Run workflow → Run workflow**.
4. Open the run to monitor page/resource discovery, authentication, test results and artifact upload.
5. Download the `starsteer-kb-nonvideo-crawl` artifact from the completed run. It contains the rendered pages and downloaded non-video resources.

The workflow uses a GitHub-hosted Ubuntu runner, Python 3.11 and Playwright Chromium. Credentials are injected only as process environment variables from Actions Secrets. They are not written to the repository, logs, artifacts, cache or crawler source.

Solo authentication remains subject to the provider's access controls. The crawler does not bypass CAPTCHA, MFA, licensing or other verification. If Solo presents an interactive challenge that cannot be completed non-interactively in GitHub Actions, the run stops and uploads diagnostics. Do not place cookies or browser profiles in the repository as a workaround.

## Crawl scope

The crawler starts from all eight known StarSteer sections:

1. `/StarSteer`
2. `/StarSteer+Quick+Start+Guide`
3. `/StarSteer+Manual`
4. `/Best+Geosteering+Practices`
5. `/Webinar+Recordings`
6. `/Additional+Modules`
7. `/Python+Script+Database`
8. `/Limitations`

It follows same-KB article and chapter-tree links and saves rendered HTML plus searchable Markdown. It discovers resources from page markup and observed browser responses, including:

- Images and responsive image variants
- PDF, Word, Excel, PowerPoint, ZIP and other linked documents/attachments
- Extensionless downloads identified through response MIME type, `Content-Disposition`, download attributes, and download-oriented link metadata
- CSS, JavaScript, source maps and fonts
- CSS-referenced images, fonts and imported stylesheets
- Audio files where they are exposed as help resources

**Video files and streams are deliberately excluded.** MP4, WebM, MOV, AVI, MKV, HLS playlists, DASH manifests and video-segment responses are marked `skipped_video`; they are not downloaded. Video poster images remain eligible as ordinary images.

The crawler does not blindly save arbitrary HTML or API responses as attachments. It uses MIME types and response headers to identify extensionless files and records failures rather than silently treating them as successful.

## GitHub Actions limits and resume

- Each run processes at most 1,000 pages, subject to the six-hour runner timeout.
- The workflow restores the previous archive cache and saves a new cache even if a run fails, preserving the crawl checkpoint and resource inventory where the runner reaches the save step.
- Run the workflow again to continue remaining pages and retry failed pages.
- The cache is temporary and may be evicted; it is not the permanent archive.
- The Actions artifact is retained for 30 days by this workflow. Download and preserve the final artifact in an approved storage location before it expires.
- The workflow commits searchable Markdown and crawl reports to the private repository. Large binary assets, rendered HTML and diagnostics are excluded from Git history and retained in the artifact/cache.
- `MAX_ASSET_BYTES=0` means there is no crawler-imposed per-file size cap. GitHub runner disk capacity, network limits, artifact limits and Solo permissions still apply. A 900 MB archive is not guaranteed; use the coverage report to assess completeness.

## Output layout

- `documentation/pages/*.md` — searchable Markdown copies
- `documentation/pages/*.html` — rendered HTML copies (artifact/cache, not Git history)
- `documentation/assets/images/` — images
- `documentation/assets/attachments/` — documents and downloadable attachments
- `documentation/assets/web_resources/` — CSS, JavaScript, source maps and fonts
- `documentation/assets/audio/` — audio help resources, if any
- `documentation/media_manifest.json` — URL, local path, byte size, MIME type and status
- `documentation/index.json` and `documentation/crawl_report.md` — crawl totals, bytes, queue state and skipped-video counts
- `documentation/failed_pages.csv` — failed page/resource attempts
- `documentation/crawl_state.json` — resumable page queue when work remains
- `documentation/diagnostics/` — authentication and page-scope diagnostics (artifact only)

## Acceptance checks

A crawl is not complete merely because the workflow is green or the artifact is large. Review:

1. All eight seed URLs have been visited successfully.
2. The remaining page queue is zero.
3. The page count is plausible compared with all visible StarSteer tree branches.
4. Images, documents, web resources and audio (if present) have meaningful downloaded counts.
5. Failed resources are reviewed; repeated 401/403, 404, unclassified MIME or download errors are resolved or explicitly accepted.
6. The manifest shows videos as skipped, with no downloaded video category.

## Security and licensing

Use only the account's authorized access and comply with Solo/ROGII licensing and terms. Keep the repository private. Never commit passwords, tokens, cookies, browser state or proprietary archive binaries to Git history. Actions artifacts and caches are still hosted copies of proprietary documentation; restrict repository and artifact access accordingly.
