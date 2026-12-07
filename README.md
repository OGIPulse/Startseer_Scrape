# StarSteer Knowledge Base crawler

Private Playwright crawler for the StarSteer Knowledge Base at Solo Cloud.

## Authentication and access

Create these repository secrets under **Settings → Secrets and variables → Actions**:

- `ROGII_USERNAME` — your authorized ROGII/Solo login.
- `ROGII_PASSWORD` — your password.

The crawler follows the Solo SSO login flow and confirms access to the StarSteer KB before crawling. It does **not** bypass CAPTCHA, MFA, human verification, licensing, or other access controls. If SSO presents an interactive verification step or a changed login page, the run stops and uploads diagnostics.

Never place credentials in repository files, workflow variables, commits, or issue comments. Keep this repository private.

## Scope

The crawl starts from the seven StarSteer entry pages:

1. `/StarSteer`
2. `/StarSteer+Quick+Start+Guide`
3. `/StarSteer+Manual`
4. `/Python+Script+Database`
5. `/Webinar+Recordings`
6. `/Best+Geosteering+Practices`
7. `/StarSteer+What+s+new`

Solo KB uses flat page URLs rather than nested chapter paths. The crawler therefore discovers chapters through links in recognized article/document-body containers, not URL-prefix matching. Global navigation, sidebars, breadcrumbs, and footer links are excluded. Review the crawl report and scope warnings to verify the pages actually discovered; cross-links inside article content may still lead to related Solo KB material.

## Running

Open **Actions → StarSteer KB crawl → Run workflow** and select `main`.

The workflow is manual-only to avoid unexpected scheduled runs consuming the account's included GitHub Actions minutes. Each run processes at most **100 pages** and saves a checkpoint in `documentation/crawl_state.json` when more URLs remain. Run the workflow again to continue. Do not delete the checkpoint unless you intentionally want to restart the crawl.

Optional repository variables:

- `KB_START_URL` — default `https://kb.solo.cloud/StarSteer`
- `KB_ALLOWED_HOSTS` — default `kb.solo.cloud`
- `MAX_PAGES` — requested batch size; the crawler enforces a hard maximum of 100 per run.
- `MAX_ASSET_BYTES` — maximum size of an individual downloaded attachment/media file; defaults to 50 MiB. Larger files are recorded as failed assets rather than loaded into runner memory or committed.

GitHub Free includes a limited Actions allowance for private repositories. Check **Settings → Billing and licensing → Usage** before running; this workflow does not enable paid overages.

## Output

Successful runs commit crawler output to `documentation/` and also upload a ZIP artifact as a backup:

- `documentation/pages/*.md` — Markdown page copies
- `documentation/pages/*.html` — rendered HTML page copies
- `documentation/assets/*` — downloaded images, media, and linked attachments
- `documentation/index.json` — run summary and visited URLs
- `documentation/crawl_report.md` — crawl summary
- `documentation/failed_pages.csv` — failed page and asset requests
- `documentation/diagnostics/*` — authentication or redirect diagnostics when generated
- `documentation/crawl_state.json` — resumable queue and failed-page retry list when a batch is incomplete

If authentication fails, the workflow skips the repository commit but still uploads the diagnostics artifact. Page URLs are marked visited only after their Markdown and HTML copies are saved; failed pages are retained for retry in the next batch.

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
