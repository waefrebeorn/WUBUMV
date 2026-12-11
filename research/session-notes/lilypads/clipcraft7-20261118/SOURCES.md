> **CANONICAL FOLDER: ~/workspace/research_notes/lilypads/clipcraft7-20261127/** (DA4 F6, 2026-11-27) — this folder is a split record for the same creator; the canonical study folder is the one named. Pointer only — nothing here was moved or deleted.

# Sources — @clipcraft7 deep study refresh, 2026-11-18

Every source actually consulted, with what it established. Raw captures saved in `raw/` alongside this study.

## Primary — X via FxTwitter API

- `https://api.fxtwitter.com/clipcraft7` (profile endpoint) — account identity: "ClipCraft AI", bio "Not Filmed • Prompted • Welcome To The Future", 156,661 followers, 31 following, 2,081 tweets, 1,329 media, joined 2026-01-31, website → youtube.com/@clip_craft7, verified. Saved: `raw/profile.json`.
- `https://api.fxtwitter.com/status/<id>` for 10 posts (IDs harvested from DuckDuckGo Lite index results for `site:x.com/clipcraft7/status` and follow-up queries) — caption text, media type/dimensions/duration, view/like/RT counts, quote relationships. Saved: `raw/tw_*.json`.
  - 2105767396581810357 (Oct 1) — "Part 1:", 576×1024, 257s, 1,380,338 views.
  - 2107833055486337468 (Oct 7) — "Part 2:", 720×1264, 113s, 856,131 views; **quote-posts Part 1** (serialization chaining).
  - 2109752203003011082 (Oct 12) — empty caption, 576×1024, 103s, **6,580,542 views**.
  - 2110045817675428000 (Oct 13) — empty caption, 720×1310, 79s, 53,002 views.
  - 2110139385890914395 (Oct 13) — empty caption, 576×1024, 86s, 56,037 views.
  - 2111904485664592372 (Oct 18) — empty caption, 576×1024, 158s, **6,524,491 views**; poster frame inspected (peach family / carrot-skeleton father).
  - 2112265553624838297 (Oct 19) — "Part 1:", 576×1024, 87s, 100,978 views.
  - 2112560302483010018 (Oct 20) — empty caption, 576×1024, 161s, 361,339 views.
  - 2112872208112427183 (Oct 21) — "Part 1:", 576×1024, 86s, 1,313,945 views; poster frame inspected (pineapple/strawberry lifespan headbands).
  - 2122011497257660463 (Nov 15) — "Part 1:", 720×1280, 126s, 82,694 views; proves format still running in November.
- Poster-frame thumbnails (pbs.twimg.com amplify_video_thumb) downloaded and visually inspected: `raw/thumb_viral.jpg` (Oct 18), `raw/thumb_part1.jpg` (Oct 1 — mango family, "IM TRANS FRUIT" shirt), `raw/thumb_oct21.jpg` (Oct 21 — LED lifespan headbands "5 YEARS / 3 YEARS / 6 MONTHS").

## Primary — YouTube (@clip_craft7, channel UCLVqN4VLbnlvVrsf5zFymJw)

- `https://www.youtube.com/@clip_craft7/videos` (page + embedded ytInitialData) — channel title/description ("Not Filmed • Prompted…", links to X and to Facebook page ID 61554432208661), **1.09K subscribers**, ~30 most recent uploads with titles/views/ages. Saved: `raw/yt_videos.html`.
- `https://www.youtube.com/feeds/videos.xml?channel_id=UCLVqN4VLbnlvVrsf5zFymJw` (RSS) — 15 most recent uploads with exact publish dates (Oct 23 – Nov 16, 2026) and view counts. Saved: `raw/yt_rss.xml`.
- Watch pages (embedded player data) — durations and the fact that descriptions are empty (`shortDescription: ""`):
  - `https://www.youtube.com/watch?v=bPMXvd8K9TM` — GRANNY'S DIRTY LITTLE SECRET | FULL STORY, **1,770s**.
  - `https://www.youtube.com/watch?v=XUT1z0uAA0U` — FULL STORY | MY LIFE WAS NEVER YOURS, **2,580s**, 6,220 views.
  - `https://www.youtube.com/watch?v=QhDkf_4JoQI` — "Part 1:", **214s**.
  Saved: `raw/watch_*.html`.
- `https://www.youtube.com/@clip_craft7/shorts` — Shorts titles incl. funnel mechanics: "Full Story link | https://youtu.be/aHGJVK2XV5E. Go watch out!!", "Go to profile for the Full Story🤭", "A Billionaire Father tests his daughter's humility | Part 1". Saved: `raw/yt_shorts.html`.
- `https://www.youtube.com/@clip_craft7/playlists` — fetched; parse inconclusive (page returned video lockups), not used for claims. Saved: `raw/yt_playlists.html`.

## Negative / lead checks (workflow disclosure hunt)

- DuckDuckGo Lite queries for clipcraft7 + prompt/tutorial/"how I make" — no process or tutorial post by the account surfaced; only content posts. (Negative.)
- Web search "clipcraft7 AI video creator" and "\"clipcraft7\" OR \"ClipCraft AI\" x.com video prompt" — all hits were unrelated "ClipCraft" software products (apps/SaaS) or genre guides; no interview, breakdown, or workflow post about this account. (Negative.)
- Facebook page `https://www.facebook.com/profile.php?id=61554432208661` — exists per the YouTube description; fetch returned HTTP 400 (login wall). Content unverifiable without a logged-in browser. **LEAD.**
- TikTok — searches for a clipcraft7 TikTok presence returned only other fruit-drama accounts (@creationofpeople, @fruitdrama0, etc.). No clipcraft7 TikTok found. (Negative.)
- X mirrors xcancel.com/clipcraft7 (HTTP 451) and twstalker.com/clipcraft7 (HTTP 403) — blocked; FxTwitter + search-index route used instead.

## Genre context (secondary, used only for placement — not for claims about this account)

- FunGen blog, "AI Fruit Love Island Video Generator" (fungen.ai) — genre origin (@ai.cinema021, Mar 2026), still→animate two-step shape.
- Brainrotify, "What Is Fruit Love Island?" (brainrotify.me, 2026-09-22) — 28 episodes, 2–4 min, cliffhanger serialization, format beats.
- MakeViral, "AI Fruit Story" template page (makeviral.ai) — genre timeline (@trombonechef Mar 1 2026; frutinovelas), genre-scale hashtag counts (Oct 20 2026).
- FacelessGenie blog, "How to Make AI Fruit Videos and Viral Fruit Drama" (2026-11-01) — genre pipeline description (per-scene images animated, characters voice their lines, recurring cast).
- Wondershare Filmora guide, "What's Fruit Drama AI on TikTok" (2026-07-28) — genre tool shape (image model → image-to-video model → editor).
- Cristea (2026), "Melodramatic gender relations: The case of anthropomorphized fruits on TikTok", Journal of Comparative Research in Anthropology and Sociology 17(1) — academic framing of the melodrama wing.
- Walaw press (2026-03-28) — Fruit Love Island takedown history; context for why operators may prefer X over TikTok (context only, not a claim about clipcraft7's motives).
