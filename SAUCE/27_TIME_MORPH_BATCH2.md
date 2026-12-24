# Time-morph batch 2 — 11 delivered, 15 refused (2026-12-24)

Pipeline: tools/c11/syllable_sync.py, time-morph only, singing gate
first (lips/SINGING slots only), canonical song-words always
(projects/*/work/analysis/SONG_WORDS.json — MV-15..20 have them
there, not at project root; segment-ASR in isolation is what
flawed MV-20 S09 last batch). Label corrections disclosed in each
segment-table header, timings untouched (Joker->Jelker = take ASR
spelling MV-24 S19/S21; MV-15 S11 yet/now/kutak/unred ->
the/group/chat/unread; MV-18 S12 complain->explain;
MV-16 S12 being->been). Contact sheets of takes AND finals viewed:
singing throughout on all delivered. Mouth verification
INCONCLUSIVE or lag-not-near-0 on every delivered clip — anchors
are per-syllable ASR exact, measured lip-sync is NOT claimed;
eye/ear decides. Videos + segment/error tables in
~/workspace/your_files/ (media never committed).

## Delivered (exit 0, BAD 0/0)
- MV-24 S19 139.14-145.40 s19_t1: 16/16, 19 syl, 50-200%
- MV-24 S21 148.48-154.14 s21_t1: 18/18, 21 syl, 27-222%
- MV-15 S11 63.12-69.54 s11_t1: 11/11, 13 syl, 36-152%
  (was align-58% refuse last batch; canonical labels fixed it)
- MV-15 S16 96.76-102.66 s16_t2: 11/11, 14 syl, 39-220%
- MV-19 S04 12.82-17.28 s04_t1: 9/9, 9 syl, 79-153%
- MV-19 S06 21.88-26.62 s06_t1: 9/9, 12 syl, 32-151%
- MV-19 S09 34.18-38.66 s09_t1 (shipped t2; alt take): 9/9, 16 syl
- MV-19 S10 38.66-43.12 s10_t1: 8/10 (song "in to" vs take
  "into" unanchored), 14 syl, 62-227%
- MV-17 S29 127.08-131.68 s29_t1: 12/12, 16 syl, 29-244%
- MV-20 S12 60.54-64.80 s12_t1: 10/10, 11 syl, 40-192%
- MV-20 S20 100.86-106.70 s20_t1: 9/10 (it's/it), 10 syl

## Refused (kept .REFUSED.mp4 + tables, NOT deliverable)
Gate (not run): MV-17 S08 vocal 0.68, MV-20 S08 0.61, MV-20 S10
0.68, MV-19 S21 mouth 1.95, MV-19 S29 0.61, MV-18 S30 0.64,
MV-20 S14 0.62. MV-18 S05 take download 404 (path unverified).
Pipeline: MV-24 S22 (lead hold 1.36s + tell 411%), MV-17 S13
(align 59%, take sang 2nd phrase only; canonical grid collapses
4 words to zero at 48.68), MV-17 S15 + MV-18 S10 (take sings line
twice, align 47/60% — sub-span selection unbuilt), MV-17 S30
(ra 317%), MV-17 S03 (o 543%), MV-19 S12 (and/why 467/475%),
MV-19 S24 (i 18%), MV-20 S05 (nothing-end gap 500%, borrow cap
exhausted), MV-20 S09 (align 70%, span truncates line),
MV-20 S26 (align 64%, take sings fuller line than span),
MV-18 S12 (hold 0.82s, no dead footage), MV-18 S15 (me 350%),
MV-16 S09 (decade-end hold 1.10s), MV-16 S12 (cade 300.1%).
MV-16 spans: SCENE_PLAN is pre-rebuild — CUTLIST windows govern
(S09 58.84-65.70 s09_t1, S12 77.58-86.65 s12_t2).

## Code fixes (this batch, tests pass: make test TESTS-OK)
1. singing_gate vocal_frac was whole-take: shipped lips takes sing
   ~5s of a 10s take then go dead, scored 0.43-0.68 and refused.
   Now --span SECONDS scores best slot-span window (whole printed
   too). test_singing_gate.py added + wired into Makefile.
2. ffmpeg ate batch drivers' piped stdin (alternating candidate
   lines vanished). stdin=DEVNULL in singing_gate, syllable_sync
   run()+probe, render_retime run().
3. Tiny transition (20ms song gap, 120ms take pause) scored 600%
   BAD-SYLLABLE, refused MV-24 S21 whole. _plan_gap: transition
   only if secant in gap band, else gap morph-borrow.
4. Zero-duration canonical words (MV-15 yet 63.12-63.12, MV-17
   four at 48.68) crashed syl_warp exit 1, no REFUSED render.
   plan_segments drops them (next onset covers the instant).
5. Overlapping word ends (MV-16 singing ends 60.02, the starts
   60.00) crashed backwards-anchor check. Ends clamp to next start.
6. Verdict "usable" judged max(before,after) corr: MV-24 S19
   before 0.30 / after 0.20 called usable. Now after only.

## Open gaps
- Hold >0.5s when song breath has no take dead footage (MV-18
  S12, MV-16 S09, MV-24 S22 lead): neighbour-stretch unbuilt.
- Borrow only from previous syllable tail (MV-20 S05 gap 500%).
- Take sings line twice / fuller than span (MV-17 S15, MV-18 S10,
  MV-20 S26): sub-span selection unbuilt; align denominator
  counts repeats, so these refuse honestly for now.
- Canonical grids contain zero-duration + overlapping words and
  label garbles — eyeball every span's word list before running.
