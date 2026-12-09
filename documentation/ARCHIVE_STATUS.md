# StarSteer archive status — audit 2026-12-09

## Current verified state

- Default branch: `main`.
- Current committed page corpus: 115 Markdown pages under `documentation/pages/`.
- Current committed video files: 0.
- Current committed binary assets and generated diagnostics: removed from the current `main` tree; the workflow stores these in Actions artifacts/cache instead.
- The repository remains private.

## Is the archive complete?

**No. Full coverage has not been demonstrated.** The latest authenticated GitHub Actions crawl did not reach the KB. It stopped at the Solo SSO login page before credentials could be entered.

The most recent available partial crawl report (from the earlier run artifact) recorded:

- 100 pages saved in that run.
- 525 URLs remaining in its queue.
- 7 pages marked for retry.
- 14 failed items.
- 26 assets saved in that run.
- Two large StarSteer installer ZIPs (about 503 MB and 473 MB) and the Python libraries ZIP (about 224 MB) were reported as over the then-active 50 MiB asset cap.
- Two large instructional GIFs (about 79 MB and 68 MB) were also over that cap.

Those are not completion metrics. The 115 Markdown files in the current repository are a previously accumulated partial corpus and must not be interpreted as all accessible KB articles.

## Required completion criteria

A final non-video archive can only be certified after a successful authenticated crawl demonstrates all of the following:

1. All eight configured root sections were opened and their content parsed.
2. The discovered article/chapter queue is empty after retries.
3. Every discovered non-video image, GIF, PDF, office document, downloadable sample, script, data file, stylesheet, font and other in-scope resource is either saved or has a documented, reviewed reason for exclusion.
4. No video file, HLS/DASH playlist or video segment is present in the archive.
5. The manifest, page index and failure report agree with the actual downloaded files.
6. Any large software installers are explicitly classified as software distributions rather than help-documentation resources, unless the owner requests that they be included.

## Authentication blocker

The latest SSO diagnostic showed an empty Solo Auth application, no visible login controls, a 401 response from `kb.solo.cloud/auth/api/v2/authext`, and a failed/empty transfer from the SSO feature-flag service. This is a provider-side authentication initialization issue to resolve with ROGII/Solo. The crawler does not bypass MFA, CAPTCHA or access controls.

## Video exclusion correction

The current `main` tree has been cleaned of video files. The workflow also purges old video files from restored caches and runs a video-free output check. Older Git commits may still retain the previously committed video blobs in repository history; removing those historical objects would require a coordinated history rewrite and force-update of branches.
