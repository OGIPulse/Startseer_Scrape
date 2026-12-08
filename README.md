# StarSteer Knowledge Base archive crawler

Private Playwright crawler for the authorized StarSteer Knowledge Base on Solo Cloud.

## Authentication and access

Configure these repository secrets under **Settings → Secrets and variables → Actions**:

- `ROGII_USERNAME` — your authorized Solo/ROGII login
- `ROGII_PASSWORD` — your password

The crawler follows the normal Solo SSO flow. It does not bypass CAPTCHA, MFA, licensing, or other access controls. If human verification is required, the run stops and uploads diagnostics. Never put credentials, cookies, or session state in the repository. Keep this repository private.

## Crawl scope

The crawl seeds all eight entry points in the StarSteer tree:

1. `/StarSteer`
2. `/StarSteer+Quick+Start+Guide`
3. `/StarSteer+Manual`
4. `/Best+Geosteering+Practices`
5. `/Webinar+Recordings`
6. `/Additional+Modules`
7. `/Python+Script+Database`
8. `/Limitations`

It recursively follows same-KB links found in article content and likely chapter-tree/sidebar containers. It captures rendered page HTML and Markdown, linked attachments, embedded image/video/audio sources, responsive image candidates, stylesheet/script references, fonts, and resource URLs observed by the browser. CSS `url(...)` references in page HTML are also inventoried. The scope audit and failed-resource report are retained for review; the crawler must not silently treat failed downloads as successful.

## Running the crawl

Open **Actions → StarSteer KB crawl → Run workflow** and select `main`. Each run can process up to 1,000 pages (subject to the six-hour runner timeout). The checkpoint resumes unprocessed pages on the next run. The workflow restores the asset and rendered-HTML cache before crawling and stores updated cache content after the run.

The crawler streams downloads to disk. `MAX_ASSET_BYTES=0` means no configured per-file size cap. This removes the previous 50 MiB rejection, but the runner's available disk space, network access, source permissions, and GitHub artifact/storage limits still apply.

## Storage design

- **Git repository:** Markdown pages, crawl index, media manifest, reports, and resumable checkpoint. Large binary assets and rendered HTML are not committed to Git history.
- **Actions cache:** retains downloaded assets and rendered HTML between resumable runs. Cache is a convenience and can be evicted; it is not the permanent archive.
- **Actions artifact:** uploads the complete current `documentation/` folder, including HTML, assets, attachments, manifests and diagnostics, with 30-day retention.

Download and preserve the final artifact outside GitHub when the crawl is complete. Check **Settings → Billing and licensing → Usage** for Actions, cache and artifact-storage allowances before a large run. A 900 MB archive is a target estimate, not a guaranteed result; the report records actual bytes downloaded.

## Main output

- `documentation/pages/*.md` — searchable Markdown copies
- `documentation/pages/*.html` — rendered HTML copies, retained in cache/artifact
- `documentation/assets/images/` — images
- `documentation/assets/media/` — video and audio
- `documentation/assets/attachments/` — PDF, Office, ZIP and other attachments
- `documentation/assets/web_resources/` — CSS, JavaScript, fonts and source maps
- `documentation/media_manifest.json` — source URL, local path, byte size and content type for each saved asset
- `documentation/index.json` and `documentation/crawl_report.md` — crawl totals, bytes and queue state
- `documentation/failed_pages.csv` — page and resource failures
- `documentation/crawl_state.json` — resumable queue when work remains

## Local Windows run

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
$env:ROGII_USERNAME = "your-login-email"
$env:ROGII_PASSWORD = "your-password"
python crawler.py
```

Do not commit credentials, browser cookies, or session-state files.
