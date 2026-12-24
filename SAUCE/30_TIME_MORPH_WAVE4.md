# Time-morph wave 4 — all remaining singing candidates (2026-12-24)

SAUCE/29 left ~229 unattempted; exact fresh count by the wave-2/3
candidate catalogue (362 singing candidates MV-1..34, 8/21 none by
design) minus wave-2/3 attempted and clips already in your_files:
221. All 221 run. Pipeline tools/c11/syllable_sync.py, time-morph
only, singing gate first, canonical SONG_WORDS always, alternate
takes (up to 2, gate+screen first) tried on gate-refusal and on
pipeline refusal. Videos + segment/error tables + contacts in
~/workspace/your_files/ (media never committed). Driver + manifest
+ full results: ~/workspace/.scratch-wave4/ (driver.py, post.py,
manifest.json, results.json, delivered-grid1-4.jpg). NOT pushed
(parent integrates).

## Counts (221 attempted, 0 unattempted)
- DELIVERED 45 (exit 0, BAD-SYLLABLE 0 / BAD-GAP 0, contacts
  viewed). 2 via alternate take: MV-19 S11, MV-28 S19.
- REFUSED 136 (render published as .REFUSED.mp4, inspection only).
- REFUSED-NORENDER 10 (0 exact-matched words, no render).
- GATE-REFUSED 18 (orig + alts failed vocal_frac/mouth_motion).
- NO-MEDIA 12 (no take on HF: MV-18 S01/S07/S11/S22, MV-29 S04,
  MV-31 S06/S11/S14/S16/S19/S24, MV-32 S03).
- Refusal reasons: alignment <80% 70, BAD-GAP(+syllable) 46,
  BAD-SYLLABLE only 29, gate 18, no-media 12, norender-other 1.
  Alignment refusals are mostly the take singing a different line
  than the plan span — not label-fixed, that would paper over real
  lyric differences.

## Delivered (45)
MV-3 S08/S15/S22, MV-4 S04/S11/S13/S17, MV-5 S05, MV-16 S10,
MV-17 S04/S05/S06/S17/S18/S20/S24/S32/S34, MV-18 S27/S31,
MV-19 S05/S07/S11/S23/S31, MV-20 S01/S19/S22/S24/S25,
MV-22 S03/S06/S08, MV-23 S08/S20/S21, MV-25 S16/S20, MV-28 S19,
MV-29 S18, MV-31 S02/S03, MV-33 S02/S04/S13.
- Mouth verification: INCONCLUSIVE 32/45, lag-not-near-0 12/45,
  usable+near-0 only MV-33 S02. Per-syllable ASR anchors exact by
  construction; measured lip-sync NOT claimed; eye/ear decides.
- Contacts viewed (4 labelled grids + refused sample): singing /
  performance throughout on most. Weakest delivered: MV-20 S24
  (in bed, eyes closed, mouth barely visible), MV-5 S05 (cat
  close-up, singer small in background), MV-25 S16 (backs at a
  dinner table), MV-17 S34 (profile at fridge). Gate + alignment
  passed on all four; flagged, not reclassified.

## Driver bugs fixed (scratch driver; no repo code changed)
1. HF tree listing re-fetched per scene (media + alt_takes):
   cached per process.
2. Sharding by MV was unbalanced (58/91/72) and existed only to
   avoid shared-master download races; download now writes a
   per-pid .part and renames atomically, so shards split by tag
   (5 shards). A refused/delivered publish race cannot truncate.
3. One crashing scene killed its whole shard (no guard in wave-3
   remaining loop): per-item try/except records ERROR and moves
   on. Zero ERRORs this wave.
4. Post-merge initially dropped the 16 pre-restart results held in
   results.json BASE; merge now includes BASE + shard files and
   asserts attempted == manifest (221, overlap 0).

## Open gaps
- Catalogue exhausted: 0 unattempted singing candidates remain.
  Further delivered clips need new takes generated upstream
  (136 refused + 18 gate + 12 no-media scenes), or plan-span
  corrections where the take sings a neighbouring line
  (alignment<80% is the biggest bucket, 70).
- MV-31 is the worst-covered MV: 6/11 fresh scenes have no take
  on HF at all.
