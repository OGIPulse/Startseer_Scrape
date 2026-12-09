# StarSteer archive status — roadmap implementation

## Objective

Build a durable, searchable, repository-hosted StarSteer knowledge archive for technical reference and ChatGPT-assisted development of Geosteering Pro. The private repository—not an expiring Actions artifact—is the canonical archive.

## Implemented in this roadmap branch

- Added video entity extraction for HTML5 video/source/track elements, common embedded players, direct video links, OpenGraph/Twitter metadata and Schema.org VideoObject metadata.
- Added a persistent documentation/videos/video_index.json containing page/video identity, URLs, title, description, poster, source type, caption references and explicit metadata-only binary policy.
- Caption/subtitle text assets (VTT/SRT) are eligible for download as documentation resources; video binaries remain excluded.
- Added unit tests for native video, player embeds, JSON-LD and transcript references.
- Changed the crawler workflow to retain the video index in the resume cache.
- Changed repository handling so pages, rendered HTML, non-video assets, manifests, indexes and reports are intended to be committed to the private repository.
- Added automatic Git LFS tracking for individual downloaded assets larger than 50 MiB. LFS quota failures must be treated as failures, not as successful archiving.
- Updated the README and documentation ignore rules to describe repository-first storage.

## Still unverified / blocked

- No successful authenticated full crawl has yet been completed. Previous runs stopped during Solo SSO initialization before entering the KB.
- The full page queue and all resources have not been discovered or reconciled.
- Git LFS quota and large-file uploads have not yet been exercised by a successful crawl.
- The video entity extractor captures metadata exposed in the rendered HTML; it cannot guarantee a transcript if Solo does not expose captions/transcript text.
- The current committed Markdown corpus remains partial and is not the complete manual.

## Acceptance criteria

1. All eight configured StarSteer root sections are successfully visited.
2. Discovered page queue and retries reach zero.
3. Every discovered non-video media/attachment is downloaded or has a documented reviewed failure/exclusion.
4. Every discovered video has a metadata entity; accessible captions/transcripts are preserved.
5. No video binary or stream segment is stored.
6. Git LFS uploads complete for all tracked large files, and actual repository files reconcile with the media manifest.
7. Page, media and video indexes agree with actual files and the final crawl report.

## Known authentication blocker

The previous GitHub-hosted run showed a blank Solo Auth application, no login controls, a 401 from the KB auth extension endpoint and a failed/empty feature-flag response. Resolve the supported GitHub-runner authentication path with ROGII/Solo. Do not bypass MFA/CAPTCHA or store passwords, cookies or browser profiles in the repository.
