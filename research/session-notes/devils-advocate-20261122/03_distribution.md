# DEVIL'S ADVOCATE #3 — DISTRIBUTION (2026-11-22)

*Pass ordered by the user (msg 891, reaffirming msg 642): attack the system for
what is obviously slipping, with online research into what the best do.
Domain: release + distribution + audience, as it stands tonight.
Method: every claim below is tied to a file, a row, or a count I read tonight,
or to a cited outside source. Proposals only — nothing was posted, edited, or
committed.*

## The one-paragraph indictment

The release engine is a warehouse conveyor, not a growth system. It measures
success as "the queue drained a little," while the actual audience ledger for
the entire measured relaunch (metrics.jsonl, 74 data rows, 2026-11-17 →
2026-11-22) reads: **1,813 views, 7 likes, 0 comments, 16 shares — total.**
The only format the user has ever measured as performing (10-second bumpers)
is not in the catalogue at all. Everything the catalogue does post is long
(median 79.8 s; MVs median 187 s) and landscape (16:9) into vertical feeds,
on the platform where 16:9 is native (YouTube) not at all, and on the channel
that returns ~zero (Threads) at our highest cadence. The metrics tier of the
ranking is structurally incapable of ever activating, because the two fields
it would learn from — completion and blam_class — are null in 74 of 74 rows.
We are not failing at distribution. We are not doing distribution. We are
doing inventory disposal with posting attached.

---

## F1 — The only proven format is not in the pipeline: bumpers were dropped without a single data row

**The slip.** The release catalogue cannot post a bumper. `catalogue.py`
defines MV masters, MV alternates, new-era episodes, held episodes, and
ST-001…ST-079 — and no bumper tier. The conductor therefore never queues one.

**Evidence.**
- `inventory.json`: 167 items, **zero B- ids** (`inventory has B- ids: False`).
- `metrics.jsonl`: 76 rows, **zero bumper rows** — the current system has
  never measured a bumper, so it can neither confirm nor refute the format.
- Production never stopped: `bumpers/` holds **1,276 files**; the newest,
  B-1374 "The Waveform Analyzer," was produced **today** (2026-11-22) as a
  generation probe and ledgered in `slate/BUMPERS.md`. We manufacture the
  format daily and distribute none of it.
- Bumpers were the historical volume: `posted_registry.json` carries **172
  bumper post records** (TikTok 96, Instagram 48, Threads 28) from the
  pre-engine era.
- The user's standing calibration (2026-11-12): *"10s bumpers are the only
  format that has ever performed; first 3 seconds decide it."* The pipeline
  built on 2026-11-16/17 silently excluded the one format that calibration
  endorses.

**What the winners do instead.** Short AI video is where the measured reach
is: Revid's study of 292,784 TikToks found AI-generated videos at an
estimated **median 151.7k views vs 67.3k for real footage** (with a lower
like rate, 3.9% vs 7.7% — people watch AI, they just need a reason to
engage). Retention benchmarks put sub-15s video at 60–70% average retention
with 85%+ achievable — the only length band where completion, the metric
feeds actually pay out on, is routinely winnable.
Sources: https://www.revid.ai/blog/ai-generated-videos-youtube-shorts-tiktok ·
https://rgba.ai/blog/the-first-3-seconds-why-videos-go-viral-or-die

**The fix.** Add a bumper tier to `catalogue.py` (the files and the BUMPERS.md
ledger already exist), queue bumpers as a daily short lane — TikTok first,
IG second — and harvest their metrics like everything else. No new
production is required; the backlog alone is 1,200+ pieces.

**Cost.** Small: one catalogue section + lane config + the metrics rows.
The bumpers already exist.

---

## F2 — Everything we post is long; the feeds pay for short, and we die inside the test pool

**The slip.** The catalogue is a long-form library being fed into
short-form discovery feeds, uncut.

**Evidence** (inventory.json durations, all 167 items):
- Median duration **79.8 s**; MVs median **187.2 s**; ST episodes median
  79.8 s; show episodes 60 s.
- **54 of 167 items run over 120 s. Exactly 1 item is under 35 s.**
- Result, per metrics.jsonl: IG median **25 views** per measured post,
  Threads median **2**. The initial algorithmic test pool on TikTok/Reels
  is typically 200–500 views; our *best-ever* IG 24h post (CLAIM-WINDOW-
  PILOT, 185) doesn't clear the bottom of it. Most posts never leave it.

**What the winners do instead.** The retention literature is blunt:
losing >45% of viewers before second 3 caps a video in its test pool;
3-second hold above ~60–70% is the gate to wider distribution, and
videos holding ≥85% at 3 s earn roughly **2.8× the views** of sub-60%
ones. Completion thresholds for viral distribution sit near 70%;
60 s+ content averages ~30% retention. Length is not a quality, it's a
tax — winners cut a short, hook-first discovery version and let the
long version be the destination, not the bait.
Sources: https://www.grow-it.se/en/resources/short-form-video-retention-benchmarks ·
https://www.biogpt.io/how-to-write-hooks-that-increase-views/

**The fix.** Every MV and episode gets a 15–35 s hook excerpt (the BLAM
moment + the best line + the open question) cut for feed discovery;
the full piece is what the excerpt points to. The excerpt pass is an
ffmpeg job on files we already hold — the BLAM gate already identifies
the frames.

**Cost.** Low per item (one excerpt encode + one catalogue row), plus a
plan decision: excerpts become the default feed unit.

---

## F3 — 16:9 into 9:16 feeds — and the one 16:9-native platform isn't in the system

**The slip.** Two shape errors at once: (a) every queued file is a 16:9
landscape master posted into vertical full-screen feeds; (b) the release
engine's platform list is TikTok/Instagram/Threads only — **YouTube,
the platform where 16:9 music videos are native, searchable, and
evergreen, has no lane.** The user uploads MVs to YouTube by hand
while the automated system ignores the best-fit platform for its
flagship format.

**Evidence.**
- Standing rule (2026-11-05): ONE 16:9 master only. Every queue entry
  in `release_queue.json` points at a 16:9 file.
- `conductor.py`: `PLATFORMS = ["tiktok", "instagram", "threads"]`.
  No YouTube anywhere in the release directory.
- The catalogue itself proves vertical was considered exactly once:
  MV-3-ALT-vertical — and it is restricted to one platform over
  reused-content caution, while the same songs post to three platforms
  in 16:9 without discussion.

**What the winners do instead.** Platform-shape matching is the
cheapest reach lever in the literature: a 16:9 clip on TikTok/Reels
occupies ~56% of the screen with letterbox bars, which correlates with
higher swipe-away and lower completion; TikTok, Instagram and YouTube
have all publicly stated their recommenders prioritise native-format
vertical. Conversely, 16:9 long-form is YouTube's home format, where
music content accrues search and suggested-view life for years instead
of a 48-hour feed half-life.
Sources: https://blitzcutai.com/blog/vertical-vs-horizontal-video ·
https://dualcam.app/blog/vertical-vs-horizontal-video/

**The fix.** (a) Build the YouTube lane for the 16:9 masters — the
format's home, and the only platform where a 3-minute MV is a native
citizen. (b) For feed platforms, post the vertical excerpt (F2's cut,
reframed 9:16) instead of the letterboxed master. The 16:9 master
stays canonical — on the platform built for it.

**Cost.** YouTube lane = the known browser-session work (real, but
one-time). Reframes ride on the F2 excerpt pass.

---

## F4 — The metrics loop is dead by construction: the ranking's learning tier can never activate

**The slip.** The conductor's tier-4 ranking ("engagement metrics")
is gated on a condition the harvester makes impossible, and the two
fields that carry all the signal were never populated once.

**Evidence** (metrics.jsonl, 74 data rows):
- `completion`: **non-null in 0 of 74 rows.** The single most important
  retention number — the one F2's entire literature runs on — has
  never been recorded for any post.
- `features.blam_class`: **non-null in 0 of 74 rows.** The FIRST-3
  BLAM doctrine exists in production; its outcome field in
  distribution is permanently empty.
- `conductor.py` tier 4 reads: *"inert until a feature replicates
  across >=3 posts (no metrics exist yet in phase 1; hook kept)."* 
  Metrics exist now. But with blam_class always null, **no feature
  can ever replicate across 3 posts** — the activation condition is
  unreachable by construction, not by data shortage.
- Follower counts appear **nowhere** in the release directory. The
  user's calibration "nothing converts views to followers" is
  untestable in our own data: we have never once recorded a follower
  number.
- TikTok's entire metrics presence is **2 rows, both
  `{"request": "studio-read"}` placeholders for MV-10, unfulfilled
  for 4+ days.** The platform has never returned a single number.
- The harvest that does exist totals: **1,813 views, 7 likes,
  0 comments, 16 shares** across 74 posts. 69 of 74 posts have
  0 likes. 10 posts have 0 *views*.

**What the winners do instead.** Every cadence/retention study cited
in this report (Buffer's 2.1M-post Instagram analysis, Virlo's 7,348
account-weeks, PostPlanify's quarterly data) exists because those
operators record per-post reach, retention and follower deltas as a
matter of routine — and then *change behaviour* on what replicates.
Buffer's headline finding (posting 3–5×/week ≈ +12% reach/post and
~2× follower growth vs 1–2×/week) is a decision-grade number of
exactly the kind our tier 4 was designed to produce and structurally
cannot.
Sources: https://buffer.com/resources/social-media-frequency-guide/?source=blog ·
https://virlo.ai/data/how-often-should-you-post-on-tiktok

**The fix.** Patch the harvester before touching anything else in
ranking: populate `completion` and `blam_class` from the platform
insights the harvester already touches; add a weekly per-platform
follower snapshot row; either fulfill the TikTok studio-read path or
delete the request rows so the gap is honest. Then tier 4 can do
its one job: notice what replicates.

**Cost.** One harvester patch. This is the cheapest finding in the
report and the one every other finding depends on.

---

## F5 — Threads: our highest cadence into our worst channel, in the format Threads punishes

**The slip.** Threads has our highest daily ceiling (6/day) and
returns functionally nothing — and we feed it the one format
Threads' own ranking is built to ignore: bare video drops with
boilerplate captions and no conversation surface.

**Evidence** (metrics.jsonl, 39 Threads rows vs 35 IG rows):
- Threads **median 2 views, max 12** — across five days of posting.
  IG median 25, max 210.
- Same piece, same day: CLAIM-WINDOW-PILOT — **IG 185 views / Threads
  2**. MV-25 — **IG 80 / Threads 0**. MV-22 — **IG 25 / Threads 0**.
  MV-23, MV-24, MV-26, MV-28's Threads rows are 0–2 views where they
  exist at all.
- 10 of 74 measured posts platform-wide have **0 views**; Threads
  owns most of them.
- Threads captions carry the same 2 boilerplate hashtag sets as
  everything else (see F10) and no reply surface (see F6).

**What the winners do instead.** Meta describes Threads ranking as
predicting **replies** above almost everything; the consistent
practitioner pattern is video as punctuation on a text post that
stands alone — a short clip plus a caption with its own wit/hook —
and Meta states posts with a **topic tag** generally get more views
than those without. Wholesale-imported Reels/TikToks are the named
failure mode ("the mistake most marketing teams will make…
treating Threads video as a repost destination"). That is a
description of our lane.
Sources: https://posteverywhere.ai/blog/how-the-threads-algorithm-works ·
https://www.influencers-time.com/threads-video-playbook-keep-text-first-voice-win-the-algorit/

**The fix.** Either rebuild Threads as a conversation lane — clip +
standalone text hook + a direct question + topic tag, cadence cut
to 2–3/day — or cut Threads video to maintenance cadence and give
the slots to TikTok/IG. What cannot continue is 6/day of bare drops
into a 2-view median.

**Cost.** Caption work per Threads post; a lane-config decision.
No new tooling.

---

## F6 — Zero comments, ever: nothing we post asks the viewer for anything

**The slip.** Across every measured post on every platform, the
comment count is **0**. Not low. Zero, 74 times in a row. The
captions are labels, not invitations.

**Evidence.**
- `sum(comments) over metrics.jsonl = 0`. Likes total 7; shares 16
  (7 of them one MV-8 post — the only shareable-feeling thing we've
  shipped, per the data).
- Caption structure (per the lanes + metrics `tags`): title/label +
  boilerplate hashtags + "~ WuBu ~". No question, no prompt, no
  choice offered.
- The lore itself orders the opposite: the standing self-awareness
  doctrine (msgs 524/583) has characters *beckon to the viewer and
  ask questions in the comments*. The shows do it on screen. The
  captions — the actual place a viewer can answer — never do.

**What the winners do instead.** Comment/reply signals are ranking
inputs on Threads (Meta's own description) and Reels ranking leans
on **shares and saves** — "a Reel hook should promise something
worth sending to a friend." The standard mechanics are boring and
known: one direct question tied to the piece, a pinned first
comment, and replying to every comment the same day to train the
thread.
Source: https://rgba.ai/blog/the-first-3-seconds-why-videos-go-viral-or-die

**The fix.** Caption template v2 (with F10): every post carries one
specific question or pick-one prompt drawn from the piece ("Who
should have kept the bag?" beats "CLAIM WINDOW E3 · WuBuTV canon"),
plus a pinned comment and a same-day reply pass.

**Cost.** Near zero. A template change and a reply habit.

---

## F7 — The queue is a warehouse: it cannot drain, its head is an arithmetic accident, and the arc rotation is theatre

**The slip.** The conductor ranks 259 entries to produce queues of
IG 56 / Threads 62 / TikTok 50, plus 91 held/blocked — against an
observed real cadence of ~2 posts/day on IG, ~2 on Threads, and 0
on TikTok for five days. The IG queue alone is ~4 weeks deep and
grows with every delivery. Most of the catalogue will be posted
late, stale, or never — in an order nobody actually chose.

**Evidence.**
- Queue state (release_queue.json, computed 2026-11-22T08:02Z):
  IG 56 queued / 6 blocked-dup / 21 held; Threads 62 / 5 / 22;
  TikTok 50 / 16 / 21.
- Ranking weights (conductor.py): verdict ±500, new-work +300,
  arc **max ±20**. The queue head is therefore simply "the MVs the
  user most recently approved": IG head = MV-29 (1800), MV-27
  (1500) — fine — followed immediately by **MV-16-ALT-wrongtake
  (1400), MV-5-ALT-lyrics (1400), MV-5-ALT-v1 (1400)**: rejected-
  accepted *alternates* parked above every unapproved current
  master (1000) because a blanket "approve" verdict (+500) minus
  the alternate demotion (−100) still beats a master's base score.
  The code's own comment documents this pathology; the patch only
  covers the base-unposted case. Threads' top 5 has the same shape
  (three MV-5 alternates in the top 5).
- The tier-2 "lore-arc rotation" governs almost nothing: **137 of
  167 inventory items have `arc: None`** (every MV, every ST
  episode). The 30 items with arcs split 19 ARC-1 / 6 ARC-2 /
  5 ARC-3 — and even where an arc exists it's worth 4% of a verdict
  swing. `chain` is null for **all 167 items**: the serialization
  the arcs were built for exists in a research doc, not in anything
  the queue — or a viewer — can see.
- Posting times are cron times: metrics `hour` clusters at
  04:00–12:00 UTC (overnight/early-morning US) with prime US
  evening hours nearly absent. The hour is recorded as a feature
  and used for nothing.

**What the winners do instead.** Cadence research converges on
*consistency over volume*: Buffer found accounts posting in 20+ of
26 weeks earned ~450% more engagement per post than sporadic
posters, and the follower-growth ladder rewards a sustainable
3–5/week far more than a backlog firehose. Winners run a *slate* —
a small, deliberate, themed sequence — not a sorted warehouse.
Source: https://www.whattoupload.com/blog/how-often-to-post-on-instagram-and-tiktok

**The fix.** (1) Cap the live queue at ~14 days of slots per
platform; the rest waits as catalogue, unranked. (2) Demote
alternates below **all** current masters unconditionally.
(3) Replace the arithmetic head with a weekly editor's slate
(one show pushed as a named series, one MV line, bumpers daily)
chosen against F4's metrics. Arc rotation either gets real arcs
on real items or gets deleted from the ranking — theatre is worse
than absence.

**Cost.** One conductor patch + a weekly 10-minute slate decision.

---

## F8 — TikTok: armed, 50 deep, silent for five days — on the platform built for exactly our product

**The slip.** TikTok is simultaneously our highest-ceiling channel
(8/day), our deepest historical channel (295 registry records,
96 of them bumpers), the platform where AI video measurably
over-performs — and it has posted **nothing since 2026-11-17** and
returned **no metrics ever**.

**Evidence.**
- `platform_state.json`: tiktok `posting_armed: true`,
  `last_post_utc: 2026-11-17T05:05:00Z` — five days silent at the
  time of writing, with 50 items queued.
- metrics.jsonl: TikTok = 2 placeholder request rows, 0 data rows.
- The state's own note text still calls TikTok "DISARMED…
  parent-supervised phase 3" while its flag says armed — the
  paperwork disagrees with itself about whether the channel is on.

**What the winners do instead.** TikTok is the one platform that
built dedicated infrastructure for serialized AI-era drama:
**Drama Center / Minis** host episodic micro-series natively, and
TikTok reports series promotion driving 52% incremental reach.
Series mechanics convert viewers to followers at multiples of
standalone posts *when each part stands alone* — Blossom's library
data is the necessary cold water: series-labelled posts reached
1.28× account baseline vs 2.26× for typical posts, because a part
that opens with recap and withholds its ending bleeds completion.
Our best-performing measured item anywhere is a show episode
(CLAIM-WINDOW-PILOT, IG 185/3 likes) — a serialized show with
standalone episodes is precisely the product both the data and
the platform reward.
Sources: https://ads.tiktok.com/business/en-CA/blog/tiktok-growth-max-mini-series ·
https://www.blossai.com/blog/part-2-series-content ·
https://socialk.it/en/blog/tiktok-series-content-strategy
One compliance item for the revived lane: TikTok has required the
built-in AI-generated label for realistic AI content since March
2026; TikTok's published first-offence penalty for unlabeled
content is 48 hours of reduced distribution, while labeling itself
carries no reach penalty (YouTube's May 2026 statement says the
same for its label). Verify the lane sets the label before the
lane restarts — an avoidable self-inflicted demotion on day one.
Source: https://ideaequity.ai/blog/ai-content-rules-for-creators-2026

**The fix.** Restore a supervised TikTok lane at a sustainable
3–5/week: bumpers daily-ish (F1), CLAIM WINDOW and the morphed
shows as standalone-first episodes, Drama Center enrolment checked.
Close the metrics read path (F4) in the same pass so the revival
is measured from post one.

**Cost.** The known phase-3 browser-session supervision. Real but
bounded — and it's the highest-leverage channel work available.

---

## F9 — Duplicates and inferior copies are live in public, parked on "the user will get to it"

**The slip.** Known-bad public artifacts have no escalation path;
"user's in-app action" functions as a terminal state, so they stay
live indefinitely, splitting engagement and breaking our own rules
in public.

**Evidence.**
- Registry duplicates: **(MV-17, threads) and (MV-22, threads)
  posted twice**; the wider ledger audit counts **11 verified live
  double-posts** across platforms (IG E1M-034 / E2M-001 / E2M-023;
  Threads B-1293, E2M-009/010/019/053/056, MV-17, MV-22).
- MV-22's Threads pair is still unresolved: keeper
  18128969353809923 (burned-subs master), duplicate
  17886467211527740 (soft-track) awaiting in-app deletion.
- The live IG copy of MV-22 and the IG + Threads copies of MV-25
  are the **soft-subtitle versions** — posted before the
  burned-in-subtitle law (msgs 793/794) was applied to their
  masters. Replacement has awaited the user's word since
  2026-11-20. Our public catalogue currently violates our own
  subtitle standard in three places.
- Lane reliability feeds the problem: `attempts.jsonl` shows
  **36 of 38 attempts ending post-failed** (restarts, lock
  contention) — the MV-22 double-post itself was a lock-staleness
  failure (a >90 min upload outliving a 25 min lock).

**What the winners do instead.** Nothing exotic — this is basic
channel hygiene: one canonical post per piece per platform,
superseded versions replaced or deleted promptly, because split
posts split the engagement signals the recommender reads.

**The fix.** (1) A single weekly platform-hygiene digest to the
user: exact post links to delete/replace, nothing else, until the
count reaches zero. (2) A lane rule with teeth: never post a
master that a better master is scheduled to supersede within
7 days. (3) Fix or formally accept the Threads lock-staleness
failure mode (F5 in the zombie-shackles queue) — it has now
produced a public duplicate once.

**Cost.** One digest message; one lane rule. The deletions
themselves remain the user's in-app taps — but they stop being
invisible.

---

## F10 — A cold viewer cannot tell what any of this is

**The slip.** The network's public identity layer — captions,
tags, series naming — is internal bookkeeping language wearing a
hashtag. Nothing a stranger sees explains what WuBuTV is, what
show they're watching, or why the next post is the same world.

**Evidence.**
- **Two hashtag sets cover all 74 measured posts**: (#WuBuTV,
  #aishow, #aimusicvideo) ×46 and (#WuBuTV, #stationcanon) ×28.
  No per-piece tags, no topic tags, no discoverability terms —
  identical boilerplate on a station episode and a flagship MV.
- Captions name pieces in ledger language ("ST-007 · WuBuTV
  canon"). ST-007 means something to us. To a stranger it is a
  part number.
- `chain` is null for all 167 catalogue items; the three lore
  arcs (The One Viewer / The Roster That Keeps Everyone / The
  Count) exist in `research/` and in `arc_state.json` — and in
  nothing a viewer has ever seen. Serialization that the audience
  can't perceive is not serialization.
- The one measured bright spot supports the point: the best IG
  post we have is the one with a legible premise a stranger can
  parse in one line — CLAIM WINDOW's pilot (185 views, 3 of our
  7 total likes).

**What the winners do instead.** Named series with episode
identity in the caption, one-line premise hooks a cold viewer
can repeat, per-post specific tags (3–5 targeted beats 3
boilerplate), and topic tags on Threads where Meta says they
measurably lift views. The series research agrees on the shape:
standalone-first episodes under a banner a returning viewer
recognises — recognition is the retention mechanism.
Sources: https://posteverywhere.ai/blog/how-the-threads-algorithm-works ·
https://socialk.it/en/blog/tiktok-series-content-strategy

**The fix.** Caption system v2 (with F6): *Series name — episode
title — one-line hook — one question — 3–5 specific tags* (+
topic tag on Threads), closing with the ~ WuBu ~ mark. Retire
#stationcanon and part-number captions from public view; keep
them in the ledgers where they belong.

**Cost.** A caption-builder change. The lore work is already
done — this just lets viewers see it.

---

## The 3 fixes to implement first

1. **Put bumpers in the catalogue and start the daily short lane
   (F1 + F8).** The only format ever measured to perform, 1,276
   pieces already produced, zero new production cost. TikTok +
   IG, measured from post one. This is the single largest
   gap between what we make and what we ship.
2. **Fix the harvester (F4).** Populate completion + blam_class,
   add follower snapshots, close the TikTok read path. Until
   this lands, every ranking decision is arithmetic theatre —
   after it lands, tier 4 can finally notice what replicates
   and the slate (F7) becomes an evidence decision instead of
   a vibe.
3. **Caption system v2 + the Threads format change (F6 + F10 +
   F5).** Question-led, series-named, topic-tagged captions and
   a conversation-shaped Threads post. Near-zero cost, attacks
   the two most damning numbers in the file — 0 comments and a
   2-view median on our highest-cadence channel — in one pass.

## STOP doing this

**Stop feeding bare, boilerplate-captioned video drops into
Threads at the highest cadence we run.** Six slots a day of
16:9 reposts with part-number captions into a channel whose
ranking runs on replies has returned a 2-view median across 39
measured posts — it spends the catalogue, trains nothing,
measures nothing, and makes the network look like a bot to the
one audience that reads captions. Threads either becomes a
conversation or it goes quiet; the firehose ends either way.

---

*Evidence base: release/catalogue.py, conductor.py,
release_queue.json (computed 2026-11-22T08:02:57Z),
posted_registry.json (774 records), inventory.json (167 items),
metrics.jsonl (76 rows), verdicts.jsonl (55 rows),
attempts.jsonl (38 rows), platform_state.json, arc_state.json —
all read 2026-11-22. Outside sources cited inline. No posts, no
ledger edits, no commits were made for this pass.*
