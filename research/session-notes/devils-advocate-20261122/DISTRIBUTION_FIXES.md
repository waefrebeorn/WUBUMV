# DISTRIBUTION FIXES — DA pass 2, report 03 (distribution) repair build

**Built:** 2026-11-22 · **Scope:** code + queue only. Nothing was posted,
no cron body or schedule was edited, no platform ledger was touched.
All changes live in `~/workspace/wubutv-network/release/`.

The indictment in one line: the relaunch posted 74 measured posts for
1,813 views / 7 likes / 0 comments / 16 shares, while the only format
that has ever performed (10s bumpers) sat outside the catalogue and the
metrics loop that was supposed to learn from the posts was dead by
construction. Four repairs, one per finding cluster:

---

## 1. BUMPER TIER (fixes F1/F2) — `release/catalogue.py`

**Change:** catalogue.py gains a BUMPER tier. A parser reads
`slate/BUMPERS.md` and yields one item per row whose File column names
a file in `bumpers/` — id `B-<n>`, title from the slate's quoted title,
kind `bumper`, tier `bumper`, plus `hook_line` (the bumper's spoken
line, extracted from the row's Line column) for the caption builder.
Rows that name no file (UNSHOT / DENIED numbers) never appear.

- **Excluded:** B-100..B-104 — the E1M movie assembler's reserved
  numbers (`assembly/E1M_QUEUE.md`) — via `BUMPER_RESERVED` in code, so
  the release queue can never spend the assembler's runway.
- **Already-posted exclusion is per-platform and automatic:** the
  conductor already skips any (item, platform) pair in
  `posted_registry.json` (which carries 172 historical bumper records:
  TikTok 96 / IG 48 / Threads 28). A bumper posted on TikTok in October
  still queues for Instagram and Threads; one posted everywhere queues
  nowhere. No bumper-specific posting logic was needed or added.
- **Noted overlap (parent's call, not changed):** `assembly/
  E2M_QUEUE.md` also reserves B-105 and B-116. The task scoped the
  exclusion to the E1M set, so B-105/B-116 are in the tier; if E2M
  assembles before they post, the assembler's own no-reuse check will
  skip them there.
- 44 slate rows name files that are not on disk in `bumpers/` today;
  they enter inventory as `exists: false` and never queue (same
  treatment as every other tier's missing files).

**Result (inventory scan 2026-11-22T12:34:58Z):** inventory grew
167 → **1,382 items**; the BUMPER tier contributes **1,215 items,
1,171 on disk** (44 slate files absent from `bumpers/` today), median
duration exactly 10.0s. Queued after the conductor recompute
(12:35:35Z): **Instagram 1,155 bumpers, Threads 1,161, TikTok 1,076**
— the spread is the per-platform posted exclusion working (TikTok
holds the most historical bumper posts, so the fewest remain for it).
Operational note: the scan itself took three attempts — two runtime
restarts and one VM reboot killed in-memory scans at 28/46/24 minutes
(the stock scan writes only at the end). It was finished with a
checkpointing driver (workspace sidecar, batches of 40) that calls
`scan_inventory.identity()` unchanged and writes inventory.json in
the stock format; future routine scans are incremental (size+mtime
cache) and will not repeat the cost.

`scan_inventory.py` needed no bumper-specific change — it consumes
`catalogue()` generically and stamps full content identity (md5,
duration, frames, dHash, audio fingerprint) on the new items exactly
as on the old. First scan with the tier is slow (every bumper probed);
the scan's size+mtime incremental cache makes later scans cheap.

## 2. METRICS PATCH (fixes F4) — why the fields were null, and the fix

### Diagnosis

`completion` and `features.blam_class` were null in **74/74** data
rows. Two separate structural causes, both proven against live data:

- **completion:** the harvest procedure only ever transcribed
  views/likes/comments/shares from the insights payload and wrote
  null. The Instagram payload it already fetches **does** expose
  retention — `ig_reels_avg_watch_time` (ms) and total view time —
  but nothing converted it: a completion ratio needs the item's
  duration, which lives in inventory, not in the payload. Threads
  exposes **no** watch-time metric at all (views/likes/replies/
  reposts only), so Threads completion is honestly unmeasurable.
- **blam_class:** the harvest spec copies features from "the item's
  inventory.json entry" — and inventory never carried a `blam_class`
  field. BLAM gate records existed on disk all along (the 2026-11-15
  FIRST-3 audit, per-project `blam_master.json` gate runs, GATE_LOG
  verdicts) but nothing wired them into inventory. Null by plumbing,
  not by absence of evidence.

### Changes

- **`release/blam_records.py` (new)** — resolves an item's recorded
  BLAM verdict (`"pass"` / `"fail"` / None) from, in order:
  (1) `work/qc/blam_master.json` gate dict in the item's project dir
  (all sub-checks true → pass, any false → fail); (2) GATE_LOG.md
  BLAM lines in the project dir (any FAIL → fail, else any PASS →
  pass); (3) the verdict tables of `research/
  FIRST3_BLAM_AUDIT_2026-11-15.md` §3/§5, copied verbatim into
  `AUDIT_VERDICTS`. No record → None. Nothing is inferred.
  Resolves 13 catalogue items today (MV-18/19/20/21, the five pilots,
  CLAIM-WINDOW pilot/E2/E3, MORPH-ONE-SHORT-E1).
- **`release/scan_inventory.py`** — `identity()` now stamps
  `blam_class` from the resolver onto every inventory item, fresh each
  scan. This alone un-breaks the existing hourly harvest cron's own
  spec ("features from the item's inventory.json entry") — its future
  rows can now carry a real blam_class without any cron edit.
- **`release/harvest_metrics.py` (new)** — the harvest procedure as
  code: due-mark detection (24h/72h/7d, ±3h windows, direct-ID
  lookups only, platform backoffs respected, 429 stops the platform
  and records a 1h backoff, TikTok → `studio-read` request rows).
  Instagram rows compute `completion = ig_reels_avg_watch_time /
  duration_s`; Threads rows leave it null (not exposed); features
  carry format + blam_class from inventory and tags parsed from the
  post's actual caption. `--dry-run` prints rows and writes nothing.
  The hourly cron still runs its own procedure; this script is the
  code form of the same job with the two fields fixed, ready to be
  pointed at by the parent whenever cron wiring is approved.
- **`release/backfill_metrics_blam.py` (new, run once)** — filled
  `features.blam_class` in existing metrics.jsonl rows where a gate
  record exists: **6 rows** (MV-21 ×4, CLAIM-WINDOW-PILOT ×2) of 77.
  **completion was deliberately NOT backfilled:** the only retention
  figure available is today's cumulative average watch time, and
  writing it into a row labelled with a past 24h/72h mark would
  fabricate that mark's measurement. Old completion values stay null
  — honest — and every future IG row gets a real one.

### Proof

- Harvest dry-run at build time: 0 due marks (the hourly cron had
  just harvested everything in-window — correct dedupe behaviour).
- Live row-builder demonstration on MV-24 (whose harvested 24h row
  says `completion: null`): Instagram → views 2, likes 0, comments 0,
  shares 0, **completion 0.0557** (9,271 ms average watch ÷ 166.42 s);
  Threads → completion None (no watch-time metric exists there).
- metrics.jsonl after backfill: blam_class non-null 6/75 data rows
  (was 0/74 at indictment; the denominator grew by one hourly row).

**Follow-on effect:** the conductor's tier-4 gate ("a feature
replicates across ≥3 posts") was unreachable while every feature of
interest was null. blam_class values now exist on both sides of the
loop (inventory + new harvest rows); completion will accumulate on
Instagram rows from the next harvests. Tier 4 stays inert until real
replication exists — as designed — but it is no longer inert by
construction.

## 3. CAPTION SYSTEM V2 (fixes F6/F10) — `release/captions.py` (new),
wired in `release/conductor.py`

**Change:** every queue entry now carries a `caption` built per item
by `captions.build_caption(item, arc_names)`; Threads entries also
carry `topic_tag: "WubuTV"` (set natively by the lane there). Shape:

```
[Alternate Take label — first line, alternates only (standing rule)]
<Series> — <Title>
<one-line hook>
<one direct question to the viewer>
<item-specific tags>
~ WuBu ~
```

- **Hook** comes only from data the item carries: the song/episode
  title, the bumper's own spoken line (`hook_line` from BUMPERS.md),
  the station episode's real title (parsed from
  `station/STATION_COLLECTION.md`), and the item's lore-arc name from
  arc_state.json. No ledger language, no part numbers, no invented
  plot claims.
- **Question:** per-show banks (Claim Window: "Ever lost something
  and never got it back? What was it?"), per-arc banks (ARC-1: "Have
  you ever spotted The One Viewer?"), per-kind fallbacks. Picked by
  md5 of the item id — stable across recomputes. This is the standing
  lore doctrine (msgs 524/583: characters ask viewers questions in
  comments) finally reaching the captions; 74 posts asked nothing and
  drew 0 comments.
- **Tags** are item-specific (kind + show + arc): e.g. Claim Window E3
  → `#WuBuTV #aishow #ClaimWindow #TheOneViewer`. The two boilerplate
  sets that covered all 74 posts — (#WuBuTV,#aishow,#aimusicvideo)×46
  and (#WuBuTV,#stationcanon)×28 — are retired, #stationcanon with
  them.
- Cadence and lane behaviour unchanged: lanes still decide when and
  whether to post; the queue simply carries a real caption now
  instead of leaving each lane to assemble the old boilerplate.

**Verified live:** the conductor's 10:02Z recompute wrote captions on
257/257 queue entries (pre-bumper inventory).

## 4. QUEUE HYGIENE (fixes F7) — `release/conductor.py`

**Defect:** the 2026-11-18 base-before-alternate block only parks an
alternate while its base is unposted on that platform. Once the base
has posted, the blanket approve verdict (+500) put every labeled
alternate at 1400 — above every unapproved current master (1000) —
and the lanes, which examine only the top of the queue, never reached
the masters. Before this fix (2026-11-22 09:50Z queue): IG head was
MV-27 (1500) followed by five alternates at 1400; the Threads head
was six alternates at 1400 and nothing else.

**Fix:** after all scoring, any `rejected-accepted` entry still in a
queued state is capped at **999** — below the 1000 base of an
unapproved current master, and below its own base's master wherever
that still queues (reason recorded: `tier:alternate-ceiling-999`).
The base-unposted block, the msg-518 different-enough guardrail, the
pair constraints, and the 7-day reused-content spacing rule (which
lives in the lane bodies, untouched) all stand as before.

**After (same recompute):** IG head — MV-27 (1500), CLAIM-WINDOW-E3
(1300), E2-SHOW-3-THE-ROSTER (1020), MORPH-NIGHT-LIST-E1 (1020), with
all alternates at 999 beneath them.

**Full before/after queue heads** (before = 2026-11-22 09:50Z queue,
167-item inventory; after = 12:35:35Z recompute, 1,382-item inventory
with the bumper tier):

| Platform | Before | After |
|---|---|---|
| Instagram | MV-27 (1500), MV-16-ALT-wrongtake (1400), MV-5-ALT-lyrics (1400), MV-5-ALT-v1 (1400), MV-5-ALT-v2 (1400), MV-5-ALT-v3 (1400) | MV-27 (1500), CLAIM-WINDOW-E3 (1300), E2-SHOW-3-THE-ROSTER (1020), MORPH-NIGHT-LIST-E1 (1020), PILOT-3-THE-ROSTER (1020), E2-SHOW-4-THE-COUNT (1010) |
| Threads | MV-16-ALT-wrongtake (1400), MV-5-ALT-v1…v5 (1400) — alternates only | CLAIM-WINDOW-E3 (1300), E2-SHOW-3-THE-ROSTER (1020), MORPH-NIGHT-LIST-E1 (1020), PILOT-3-THE-ROSTER (1020), E2-SHOW-4-THE-COUNT (1010), MORPH-ONE-SHORT-E1 (1010) |
| TikTok | MV-28 (1800), MV-29 (1800), CLAIM-WINDOW-PILOT (1500), MV-14/15/16 (1500) | unchanged (no alternates were parked there) |

Queue totals after: 3,649 entries — IG 1,210 queued / 6 blocked /
21 held; Threads 1,222 / 5 / 22; TikTok 1,126 / 16 / 21. Every one of
the 3,649 entries carries a v2 caption; Threads entries also carry
`topic_tag`. A queued bumper entry end-to-end (B-1, Instagram):
`WuBuTV Bumper — "Ident"` / `"You are watching the WuBu network."` /
`Ten seconds — enough, or too much?` / `#WuBuTV #aishorts
#stationident` / `~ WuBu ~`.

---

## Out of scope — recommendations for the parent/user (not built)

1. **Threads cadence (F5):** Threads runs the highest cadence (6/day)
   into the worst channel (median 2 views, max 12, vs IG median 25).
   Cutting Threads to IG's cadence and giving the freed slots to
   bumpers is a cron/lane decision — not touched here.
2. **YouTube lane (F3):** everything ships 16:9 and there is no
   YouTube lane at all (`PLATFORMS = tiktok/instagram/threads`). The
   long masters (median 187s) are native YouTube objects; adding the
   lane is a product decision for the user.
3. **Duplicate posts (F9):** known live doubles stay live — notably
   the MV-22 Threads soft-track copy `17886467211527740` (keeper:
   `18128969353809923`), which only the user can delete in-app, and
   the soft-subtitle MV-25 (IG+Threads) / MV-22 (IG) copies.
4. **TikTok compliance (F8):** the TikTok lane has been silent since
   2026-11-17 with ~50 items queued; before it restarts, verify the
   lane sets TikTok's AI-generated content label.
5. **Follower snapshots (F4 residue):** follower counts ride along in
   every accounts/insights payload (IG 160, Threads 21 at build time)
   but are recorded nowhere; one field in the harvest row would fix
   the "which channel is growing" blindness.
6. **Harvest wiring:** `harvest_metrics.py` is ready; pointing the
   hourly harvest cron at it (a cron-body edit) is the parent's call.
   Until then the cron's own rows still benefit from fix §2's
   inventory-side blam_class.
7. **E2M bumper reservations:** B-105 / B-116 are reserved in
   `assembly/E2M_QUEUE.md` and are in the new bumper tier (the task
   scoped exclusions to the E1M set B-100..B-104) — reconcile before
   either side spends them.

## Files

| File | Change |
|---|---|
| `release/catalogue.py` | BUMPER tier: BUMPERS.md parser, E1M-reserved exclusion, `hook_line` |
| `release/scan_inventory.py` | stamps `blam_class` on every inventory item |
| `release/blam_records.py` | **new** — BLAM verdict resolver (gate JSON / GATE_LOG / 2026-11-15 audit) |
| `release/captions.py` | **new** — caption system v2 |
| `release/conductor.py` | queue entries carry v2 captions (+ Threads topic_tag); alternate ceiling 999 |
| `release/harvest_metrics.py` | **new** — harvester with completion + blam_class populated |
| `release/backfill_metrics_blam.py` | **new** — one-shot honest backfill (ran: 6 rows) |
| `release/metrics.jsonl` | 6 rows gained blam_class (data, regenerated/committed by engine rhythm) |
| `release/inventory.json`, `release/release_queue.json` | regenerated by scan + conductor (engine outputs) |

**Git:** the seven code files above were staged explicitly (verified:
`git diff --cached` = 7 files, 837 insertions, zero binaries) and
landed in commit `72b45e41` — a lane's "rate guard" commit swept the
staged set in before a dedicated commit could be made, during one of
the runtime restarts. The content in history is exactly the staged
diff; no binaries, no unrelated release files from this build.
