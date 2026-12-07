# StarSteer KB Scraper

Private Playwright crawler for the StarSteer knowledge base. It stores discovered same-host pages as Markdown and HTML and downloads linked documents and images.

## GitHub Actions setup

1. Open **Settings → Secrets and variables → Actions**.
2. Create repository secrets:
   - \`ROGII_USERNAME\` — your ROGII login email/username.
   - \`ROGII_PASSWORD\` — your ROGII password.
3. Optionally create repository variables:
   - \`KB_START_URL\` (default \`https://kb.solo.cloud/StarSteer\`)
   - \`KB_ALLOWED_HOSTS\` (default \`kb.solo.cloud\`)
   - \`MAX_PAGES\` (default \`5000\`)
4. Open **Actions → StarSteer KB crawl → Run workflow**.

The workflow uses \`ubuntu-latest\` GitHub-hosted runners. GitHub Free private-repository Actions minutes are subject to the account's included allowance, storage limits, and billing status. This setup does not guarantee a run if the account has an outstanding payment restriction or has exhausted its included minutes. Check **Settings → Billing & licensing → Usage** before running; do not enable paid overages if you want to stay within a zero-spend limit.

## Output

- \`output/pages/*.md\` — page content in Markdown
- \`output/pages/*.html\` — original rendered page HTML
- \`output/assets/*\` — downloaded images and linked attachments
- \`output/index.json\` — visited URLs and run summary
- \`output/crawl_report.md\` — summary
- \`output/failed_pages.csv\` — failed pages/assets

## Local Windows run

\`\`\`powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
$env:ROGII_USERNAME="your-login-email"
$env:ROGII_PASSWORD="your-password"
python crawler.py
\`\`\`

Do not commit credentials, browser cookies, or session-state files. Keep this repository private. The crawler does not bypass MFA, CAPTCHA, access controls, or licensing restrictions. If the ROGII identity provider requires MFA or a different SSO flow, the automated login may need an approved interactive authentication approach.
