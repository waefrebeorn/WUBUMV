# Time-morph wave 3 — 11 delivered (2026-12-24)

Retry of SAUCE/27+28 refusals with sub-span/borrow-next code, plus
alternate takes, plus remaining singing scenes (next 2 per MV).
Pipeline tools/c11/syllable_sync.py, time-morph only, singing gate
first, canonical SONG_WORDS always. Videos + segment/error tables +
contacts in ~/workspace/your_files/ (media never committed). Driver
+ full results: ~/workspace/.scratch-wave3/ (driver.py, results.json).
Committed locally in the wave-3 commit; remote push is the
parent's call (wave-4 audit note).

## Counts
- Retry SAUCE/27 pipeline refusals, same inputs: 15 run,
  2 delivered, 13 refused.
- Retry SAUCE/28 refusals, same inputs: 41 run, 1 delivered,
  35 refused, 5 REFUSED-NORENDER (0 exact-matched words).
- Alternate takes (up to 2/scene, gate+screen first) for the 53
  still-refused + 13 wave-2 gate/no-media: 66 tags, 1 delivered,
  65 still refused. Most scenes have only t1 on HF — that, not the
  planner, is now the binding constraint.
- SAUCE/27 gate list rechecked: MV-18 S30 delivered (remaining
  phase), MV-18 S05 still no take on HF, other 6 gate-refused
  again (vocal_frac 0.61-0.68, MV-19 S21 mouth_motion 1.95),
  alt takes absent or gate-refused too.
- Remaining scenes: 362 singing candidates catalogued across
  MV-1..34 (8/21 none by design), 270 unattempted before wave 3;
  41 run (next 2/MV by candidate score): 7 delivered, 20 refused,
  4 REFUSED-NORENDER, 6 gate-refused, 4 no-media. ~229 candidates
  still unattempted — wave 4 material, same driver.

## Delivered (exit 0, BAD 0/0, contacts viewed, singing throughout)
- Retry: MV-17 S15 (sub-span: take sang line twice, 2nd rendition
  9/9 100%), MV-16 S09 (neighbour-stretch, below),
  MV-28 S18 (span tightened, below; only delivered clip with
  mouth signal usable AND after-lag near 0).
- Alt take: MV-4 S18 t2 (11/12).
- Remaining: MV-3 S17, MV-15 S01, MV-18 S30, MV-28 S10,
  MV-17 S21, MV-23 S06, MV-29 S06.
- Mouth verification INCONCLUSIVE or lag-not-near-0 on 10/11 —
  per-syllable ASR anchors exact by construction, measured
  lip-sync NOT claimed; eye/ear decides. MV-3 S17 contact: fixed-
  grin smiley head, mouth barely moves — weakest delivered clip.

## Code fixes (tests pass: make test TESTS-OK)
1. Neighbour-stretch (syllable_sync.py + syl_warp --lyrics parity):
   gap secant out of 25-200% band or zero dead footage no longer
   freezes/refuses outright when prev syllable + dead span merged
   sits inside the 25-300% syllable band — no gap anchor, prev
   segment morphs over the breath, onsets unmoved, merged speed
   carries the verdict, policy `syllable+neighbour-stretch` in the
   segment table. Out-of-band merged still holds/refuses honestly
   (MV-18 S12 merged 11% stays refused). Guard: real dead span
   only (>=0.12s one side), else label noise on every syllable.
2. Driver span tightening (scratch driver, disclosed per table
   header): song span far wider than the matched line (lead/tail
   dead song time, no take footage -> hold BAD-GAP, e.g. MV-10 S03
   lead 2.74s) tightens to matched word extent + <=0.3s where take
   footage exists. Guards: >=5 matched, extent >=2.5s, alignment
   in tightened span >=80% — a 2-word match cannot shrink its way
   to delivered.
3. Driver bugs found by the run: segment-table header span format
   `[a, b]` vs `a-b` (9 tags NO-INFO, rerun); alt-take exclusion by
   filename only re-tried the same rendition under its short name
   (now excluded by scene-letter+take-id); REFUSED-NORENDER tags
   have no segment table, song-words fall back to wave-2 record.

## Open gaps
- Alternate takes barely exist on HF (mostly t1 only): refused
  scenes stay refused until new takes are generated upstream.
- Alignment refusals are mostly take ASR hearing a different line
  (0-2 exact words) or morphology variants (smoove/move,
  stopped/stop) — not blanket label-fixed; that would paper over
  real lyric differences.
- ~229 unattempted singing candidates remain (2/MV/wave pace).
