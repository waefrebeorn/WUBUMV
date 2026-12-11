# MV-32 FIX2 LEDGER — capped-QP re-cut of the rejected fix1
User verdict on fix1 (msg 979): not synced; words not hitting the context rhythm. Fix1's endpoint-exact PCHIP maps put only 7/39 warp segments inside the [0.50, 2.00] warp-speed cap (worst local ratios 20.32 / 12.5 / 11.88). This re-cut uses fix1's landed takes ONLY — no new generation — and changes nothing but timing maps and chunk boundaries.
## Renderer
MV-30 fix2's capped-QP-by-construction frame-map renderer (`render_capped.py`, copied into `work/fix2/`). Per span: chunk map from the take's OWN performed word timings (ribbon ladder: slip -> roll cut point -> re-chunk at a word edge), then a capped QP for the residual with the derivative boxed inside the cap BY CONSTRUCTION (solver box tightened to [0.5005, 1.9995], exact-total endpoint correction, final polish — the shipped maps satisfy the true cap exactly). Endpoint-exact PCHIP is retired.
## Warp-slope histogram — PRE-ENCODE STRUCTURAL GATE: PASS
- map derivative (20001-sample, all 36 warp spans): [0.5004, 2.0]
- per-output-frame speed (continuous inverse, 1123 frames): [0.5, 1.9981], out-of-cap frames: 0
- realized render ratios: [0.5004, 2.0]
Cap [0.50, 2.00] holds on ALL THREE measures. Fix1's worst was 20.32.
## Chunking choice per run (merged run-span vs fix1 split)
- S02: **merged** (merged score [70.5, 147.8], split score [79.6, 142.3]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S04: **split** (merged score [255.3, 605.5], split score [43.2, 51.6]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S05: **split** (merged score [800.0, 801.5], split score [52.7, 54.4]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S06: **merged** (merged score [2.8, 6.8], split score [122.0, 206.4]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S08: **split** (merged score [281.3, 392.3], split score [170.3, 170.3]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S09: **merged** (merged score [360.5, 611.5], split score [1000.0, 1001.4]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S10: **split** (merged score [399.9, 1424.5], split score [60.4, 121.0]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S12: **split** (merged score [602.9, 2040.3], split score [33.2, 34.2]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S13: **split** (merged score [72.2, 73.9], split score [0.9, 0.9]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S14: **split** (merged score [383.5, 1082.8], split score [98.0, 148.9]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S15: **split** (merged score [571.0, 1523.8], split score [50.2, 50.2]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S16: **split** (merged score [370.4, 891.0], split score [370.3, 891.1]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S18: **split** (merged score [1252.1, 4288.8], split score [1000.0, 2221.7]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty
- S19: **split** (merged score [351.6, 1069.8], split score [350.9, 582.8]) — score = (worst |word residual| ms, sum |residuals| ms); unreachable word = 1000ms penalty

## Per-span chunk operations
- run000_S02 [capped warp]: none
- seg013 [chunk (already in cap)]: none
- seg014 [chunk-slip]: roll t1 4.06->3.7; trim t1 3.7->3.7 (span-avg feasibility)
- seg015 [chunk-slip]: trim t1 4.38->4.38 (span-avg feasibility)
- seg022 [chunk (already in cap)]: none
- seg024 [chunk (already in cap)]: none
- run003_S06 [chunk (already in cap)]: none
- seg033 [chunk-slip]: roll t1 3.04->2.44; trim t1 2.44->2.439 (span-avg feasibility)
- seg035 [both]: roll t1 5.04->4.96; trim t1 4.96->4.619 (span-avg feasibility)
- run005_S09 [capped warp]: none
- seg043 [chunk (already in cap)]: none
- seg044 [chunk (already in cap)]: none
- seg045 [chunk (already in cap)]: none
- seg047 [chunk (already in cap)]: none
- seg048 [chunk-slip]: roll t1 5.88->3.54; trim t1 3.54->3.539 (span-avg feasibility)
- seg049 [chunk-slip]: roll t1 6.22->6.2; trim t1 6.2->6.2 (span-avg feasibility)
- seg052 [chunk (already in cap)]: none
- seg053 [chunk-slip]: roll t1 5.56->2.92; trim t1 2.92->2.919 (span-avg feasibility)
- seg056 [chunk-slip]: roll t1 0.7->0.68; trim t1 0.68->0.679 (span-avg feasibility)
- seg059 [chunk (already in cap)]: none
- seg061 [chunk-slip]: trim t1 7.56->7.56 (span-avg feasibility)
- seg065 [chunk-slip]: roll t1 8.96->8.88; trim t1 8.88->8.88 (span-avg feasibility)
- seg066 [chunk-slip]: roll t1 1.9->0.76; trim t1 0.76->0.759 (span-avg feasibility)
- seg067 [chunk (already in cap)]: none
- seg068 [both]: roll t1 3.76->3.48; trim t1 3.48->3.379 (span-avg feasibility)
- seg070 [both]: roll t1 3.54->2.96
- seg077 [chunk-slip]: roll t1 0.7->0.44; trim t1 0.44->0.44 (span-avg feasibility)
- seg078 [chunk-slip]: roll t1 1.14->1.02; trim t1 1.02->1.02 (span-avg feasibility)
- seg079 [capped warp]: none
- seg080 [both]: trim t1 5.24->4.498 (span-avg feasibility)
- seg082 [chunk-slip]: roll t1 0.98->0.8; trim t1 0.8->0.799 (span-avg feasibility)
- seg083 [chunk-slip]: roll t1 1.66->1.38; trim t1 1.38->1.38 (span-avg feasibility)
- seg084 [chunk (already in cap)]: none
- seg086 [chunk (already in cap)]: none
- seg088 [chunk (already in cap)]: none
- seg092 [both]: trim t1 9.22->8.778 (span-avg feasibility)

## Per-word residuals — every word >120ms named
92 sung words sit inside warp spans; 11 exceed 120ms:
- seg035 'calling': +170ms (song 58.64s -> placed 58.81s)
- run005_S09 'your': +360ms (song 59.16s -> placed 59.52s)
- run005_S09 'bootyhole': +251ms (song 59.62s -> placed 59.871s)
- seg070 'your': +120ms (song 90.8s -> placed 90.92s)
- seg070 'bootyhole': +370ms (song 90.98s -> placed 91.35s)
- seg070 'in': -370ms (song 93.8s -> placed 93.43s)
- seg079 'smoove': +180ms (song 102.26s -> placed 102.44s)
- seg080 'your': +541ms (song 102.6s -> placed 103.141s)
- seg080 'shoulders': +501ms (song 102.78s -> placed 103.281s)
- seg092 'them': +231ms (song 114.34s -> placed 114.571s)
- seg092 'cheeks': +351ms (song 114.54s -> placed 114.891s)
- seg079 'off': UNREACHABLE in its segment's feasible window (song 102.4s) — carried by the neighbouring performance, disclosed

## Context rhythm (beat grid 77.0 BPM, phase 0.65s)
88/92 words remain inside their song beat cell. The 4 cell-crossers are cap-bound wall words:
- run005_S09 'bootyhole': +251ms, beat cell 75 -> 76
- seg070 'bootyhole': +370ms, beat cell 115 -> 116
- seg080 'your': +541ms, beat cell 130 -> 131
- seg092 'them': +231ms, beat cell 145 -> 146

## Walls (cap forces the drift — stated, never breached)
- S18 seg080 'your' +541ms / 'shoulders' +501ms: geometric bound of the segment's own span (take chunk 'Off'->'your' advances 1.28 take-s for 0.10 song-s; derivative floor 0.50 forces >=0.64 song-s of advance — the residuals sit AT the bound; the merged-run alternative was worse (+1250ms)
- S18 seg079 'off' UNREACHABLE: its performed onset (take 2.12s) lies outside the segment's onset-anchored feasible window; the word is carried by the tail of 'smoove' (+180ms) — disclosed, not hidden
- S09 merged 'your' +360ms / 'bootyhole' +251ms: wall of the merged span; the split alternative made 'your' unreachable entirely (scored 1000ms penalty) — merged chosen
- S16 seg070 'bootyhole' +370ms / 'in' -370ms: interior wall of the take's own chunk ratios; merged and split solves tie (370ms worst) — the drift is in the performance, not the map
- S19 seg092 'them' +231ms / 'cheeks' +351ms: capped-QP residual at the span's slow chunk; inside the MV-30 fix2 precedent (user approved -690ms worst there)

## Pacing (re-measured from the fix2 segment record)
26 shots — median 5.604s, mean 6.631s, sub-1s shots: 0, sub-0.5s: 0, worst 30s window: 8 segments. Identical partition to fix1.

## Outputs
- joined_fix2.mp4: 4138 frames, 172.414s, md5 08657e3c812d5da71cb16639ee36ab73 (ffprobe-verified BEFORE the master encode; one assembly pass)
- house master `masters/mv32_fries-in-the-bag_16x9_fix2.mp4`: md5 2fe90473f91f935c3540af7d89b98d68, 94726001 bytes, 1280x720 h264 24/1 4138f, 172.417s, 1 mov_text stream, burned-in karaoke + ~ WuBu ~ bug, AAC 192k 48k, faststart
- chat copy `masters/mv32_fries-in-the-bag_16x9_fix2_50mb.mp4`: md5 bc361de911babe6eb560f258259c299d, 33149107 bytes (<= 50MB)
- CRF proof: size differential 1.862x (CRF-18 master vs CRF-23 twin of the same joined file; SEI string not used — this VM stamps crf=23.0 regardless)

No DELIVERED flag written — the parent verifies and delivers. Fix1 and original masters untouched.
