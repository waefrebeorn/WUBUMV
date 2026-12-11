# Link audit — every http link in every session, file and registry

**Fixes applied the same day:** the six unregistered user-sent
posts are now registered in the master SOURCES registry
(#659–#664, verified on origin/main), the @xiaoying_eth study is
aggregated into this repo at `research/xiaoying-links-20261117/`,
and the recovered sources are folded into the playbook. See
MISSED_SAUCE.md for what was found.

Run 2026-12-11 on the user's order ("search all sessions and db for
http to categorize and find all links and find all the missed
sauce"). Method and results below; the finds are in MISSED_SAUCE.md,
the machine-readable inventories are X_POST_IDS.csv (989 rows) and
GITHUB_REPOS.csv (1,122 rows).

## What was searched

- The full filesystem text record: daily memory notes (~/memory —
  the session-derived summaries), ~/workspace/research_notes (all
  study folders, raw captures, both link registries), the
  wubutv-network repo, this repo (including the 1,600+ raw session
  notes copied in on 2026-12-11), goals, lilypads, and the Telegram
  inbox log (the user's link-sending channel).
- Result: **96,056 URL occurrences, 38,441 unique URLs.**
- The Muse database's message table was tried three times
  (count, date-bounded count, plain LIMIT 5) and timed out every
  time — the inspection view over messages is too slow to scan.
  Session coverage therefore comes from the daily memory notes and
  the session-note copies, which are derived from those same
  sessions. That gap is stated, not hidden: if a link was pasted
  into a chat and never landed in a note, a study, or a file, this
  audit cannot see it.

## Categories (unique URLs, filesystem-wide)

| Count | Category |
| ---: | --- |
| 18,808 | Other web (articles, blogs, tools — the bulk is third-party content cloned into the workspace with repos and eval packs, not user-sent links) |
| 6,317 | GitHub repos/code (1,122 distinct repos after cleaning) |
| 5,457 | Media/asset CDN URLs (posters, thumbnails, video files — noise for research purposes) |
| 2,148 | X posts/profiles (989 distinct post IDs) |
| 1,412 | Reference/encyclopedia (Wikipedia, Wolfram, NIST) |
| 1,364 | Tech docs/forums |
| 614 | YouTube |
| 479 | Meta platforms (mostly our own distribution) |
| 427 | Academic papers (arXiv/DOI) |
| 415 | Hugging Face models/datasets/spaces |
| 385 | TikTok (mostly our own distribution) |
| 300 | Other video/audio platforms |
| 81 | Web archive |
| 67 | ComfyUI workflows/models |
| 58 | Package registries |
| 52 | SlopCannon + Comfy docs |
| 42 | Placeholder/example URLs (noise) |

The user-sent universe is much smaller than the filesystem
universe, and it was audited ID by ID: the Telegram inbox holds
353 unique URLs (347 of them X), the 2026-11-27 registry holds 315
links, the 2026-12-04 intake holds 361 X IDs.

## X post coverage

- 989 distinct X post IDs exist anywhere in the record.
- 517 are covered by the master SOURCES registry, the 2026-11-27
  every-link registry, or this repo's research.
- 472 are not covered. Breaking those down by where they live:
  - **6 are user-sent posts that were never registered** — detailed
    in MISSED_SAUCE.md §2. This is the real missed list.
  - The remaining ~466 live inside research_notes raw captures
    (lilypad `raw/posts/*.json` FxTwitter dumps): they are the
    reply, quote and thread neighbourhood of studied posts —
    captured as raw data, never user-sent, never individually
    studied. They are on disk if ever wanted; they are not a
    backlog the user created.

## GitHub coverage

1,122 distinct repos are named anywhere in the record; ~102 are
covered by the registries. Most of the rest are dependencies,
cloned tooling, and repos cited inside studied articles (for
example the 24 repos inside the @xiaoying_eth link-set study —
see MISSED_SAUCE.md §3). The MV-relevant repos not covered by any
registry are listed and triaged in MISSED_SAUCE.md §4.
