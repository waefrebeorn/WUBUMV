# MV-29 FIX1 — ASSEMBLY LEDGER

Master: `masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4`
- md5 `26239c687fd432c5bf40d32589d38774` · 79,513,425 B · 4445 frames · 185.216s · 1280x720 24fps CRF 18, AAC 48kHz, mov_text + burned-in karaoke, `~ WuBu ~` bug, faststart
- chat copy `..._fix1_50mb.mp4`: md5 `0156b19d797e75eba8371fd7eaff35eb` · 35,895,861 B
- CRF proof: CRF-18 master / CRF-23 twin (`work/fix/master_crf23_fix1.mp4`, md5 `93666ac1553bef90d4efd9d5fbd5e33d`, 45,328,831 B) = **1.754x** (size differential; SEI string is not a valid proof on this ffmpeg)
- shipped master untouched: md5 `b63bd7a08330cab46bafec2be4101aab` (expected b63bd7a08330cab46bafec2be4101aab)
- joined: 4445 frames / 185.208s (asserted = segment sum before encode); per-frame rendered ratio range [0.5005, 1.9995]

## Structural gate (msg 979) — warp-slope histogram
- samples 800000 (20001-point sample per warp span) · min 0.5005 · max 1.9995 · out-of-cap 0 · **GATE PASS**
- linear cover/carried derivatives: 22, all in cap: True

## Pacing law (pre-encode, from the segment record)
- edit units = 25 scene windows (unchanged from the shipped, user-approved cut): median shot 7.64s, mean 7.41s, sub-1s shots 0, max scenes in any 30s window: 6
- render segments: 62 (62 shipped incl. chunk splits; fix1 = 62 line-level spans + cover pieces — warp sub-segments are render units, not edit units, per pacing law clause 6): median 3.27s, mean 2.99s; sub-1s render fragments 12 (4.1% of runtime — line/cover joints inside scene shots, not cuts); sub-0.5s 1 (seg023, S09 head-b: the 0.375s inter-hook-pause piece of the head cover, inside the 8.64s S09 scene window — a render fragment, not an edit; the law's zero-sub-0.5s rule governs shots, and there are zero sub-0.5s shots); max segments in any 30s window 13
- one shot per sung line within each scene window; covers are same-take material at line joints (no callback cutaways)

## Method per span (chunk-before-warp; capped-QP only; PCHIP retired)

| seg | scene/line | take | method | take span used | ratios | worst resid |
|---|---|---|---|---|---|---|
| 0 | S01 L01 | mv29_s01_fix2.mp4 | chunk (already in cap) | [0.0, 2.5] | [0.6667, 1.0213] | 1ms |
| 1 | S01 L02 | mv29_s01_fix2.mp4 | chunk-slip | [5.52, 6.686] | [0.5005, 0.5005] | 13ms |
| 2 | S01 tail | mv29_s01_fix2.mp4 | linear cover | [7.27, 7.87] | k=0.9722 | — |
| 3 | S02 L03 | mv29_s02_fix1.mp4 | capped warp | [0.0, 3.94] | [0.5005, 1.0532] | 87ms |
| 4 | S02 gap | mv29_s02_fix1.mp4 | linear cover | [7.9, 8.983333333333334] | k=1.0 | — |
| 5 | S02 L04 | mv29_s02_fix1.mp4 | chunk (already in cap) | [4.16, 7.9] | [0.5556, 0.8849] | 68ms |
| 6 | S03 L05 | mv29_s03_fix1.mp4 | capped warp | [0.0, 3.7] | [0.5005, 1.5387] | 49ms |
| 7 | S03 L06 | mv29_s03_fix1.mp4 | chunk (already in cap) | [5.38, 9.12] | [0.5005, 1.5742] | 68ms |
| 8 | S04 L07 | mv29_s04_fix1.mp4 | capped warp | [0.0, 4.18] | [0.6195, 1.9995] | 112ms |
| 9 | S04 gap | mv29_s04_fix1.mp4 | linear cover | [4.18, 4.86] | k=1.1029 | — |
| 10 | S04 L08 | mv29_s04_fix1.mp4 | capped warp | [4.86, 8.98] | [0.5005, 1.2679] | 151ms |
| 11 | S04 tail | mv29_s04_fix1.mp4 | linear cover | [8.98, 9.48] | k=1.0 | — |
| 12 | S05 carried-s05_t1 | mv29_s05_t1.mp4 | linear cover | [0.0, 7.5] | k=1.0 | — |
| 13 | S06 L09 | mv29_s06_fix1.mp4 | capped warp | [0.0, 3.48] | [0.7111, 1.9995] | 128ms |
| 14 | S06 L10 | mv29_s06_fix1.mp4 | capped warp | [4.41, 8.5] | [0.5518, 1.9995] | 100ms |
| 15 | S07 L11 | mv29_s07_fix2.mp4 | capped warp | [0.0, 3.78] | [0.5005, 1.7992] | 35ms |
| 16 | S07 L12 | mv29_s07_fix2.mp4 | chunk-slip | [4.9, 8.727] | [0.5136, 1.9995] | 3ms |
| 17 | S08 L13 | mv29_s08_fix1.mp4 | capped warp | [0.0, 4.12] | [0.5005, 1.2548] | 18ms |
| 18 | S08 gap | mv29_s08_fix1.mp4 | linear cover | [7.08, 7.913333333333333] | k=1.0 | — |
| 19 | S08 L14 | mv29_s08_fix1.mp4 | capped warp | [4.12, 6.6] | [0.5005, 1.3814] | 221ms |
| 20 | S08 L14-talk | mv29_s08_fix1.mp4 | linear cover | [6.6, 7.08] | k=1.0417 | — |
| 21 | S08 L14-hold | mv29_s08_fix1.mp4 | linear cover | [7.92, 10.0] | k=1.1218 | — |
| 22 | S09 head-a | mv29_s09_fix1.mp4 | linear cover | [9.26, 10.0] | k=1.3514 | — |
| 23 | S09 head-b | mv29_s09_fix1.mp4 | linear cover | [4.76, 5.04] | k=1.3393 | — |
| 24 | S09 L15 | mv29_s09_fix1.mp4 | capped warp | [0.0, 4.76] | [0.5005, 1.0876] | 136ms |
| 25 | S09 L16 | mv29_s09_fix1.mp4 | capped warp | [5.04, 9.26] | [0.5005, 1.4583] | 48ms |
| 26 | S10 L17 | mv29_s10_fix2.mp4 | capped warp | [0.0, 3.6] | [0.6455, 1.9995] | 84ms |
| 27 | S10 L18 | mv29_s10_fix2.mp4 | capped warp | [4.8, 8.06] | [0.5005, 1.8434] | 7ms |
| 28 | S11 L19 | mv29_s11_fix1.mp4 | capped warp | [0.0, 3.84] | [0.6266, 1.9995] | 77ms |
| 29 | S11 L20 | mv29_s11_fix1.mp4 | chunk (already in cap) | [4.5, 8.4] | [0.5294, 1.6433] | 126ms |
| 30 | S11 tail | mv29_s11_fix1.mp4 | linear cover | [8.4, 8.983333333333334] | k=1.0 | — |
| 31 | S12 L21 | mv29_s12_fix1.mp4 | capped warp | [0.0, 3.54] | [0.5005, 0.6845] | 38ms |
| 32 | S12 L22 | mv29_s12_fix1.mp4 | capped warp | [4.2, 7.68] | [0.5005, 0.5953] | 163ms |
| 33 | S13 L23 | mv29_s13_fix4.mp4 | capped warp | [0.0, 3.64] | [0.5005, 0.6478] | 76ms |
| 34 | S13 L24 | mv29_s13_fix4.mp4 | both | [4.34, 7.58] | [0.5005, 0.6467] | 67ms |
| 35 | S14 L25 | mv29_s14_fix1.mp4 | chunk (already in cap) | [0.0, 4.02] | [0.5889, 1.0811] | 51ms |
| 36 | S14 L26 | mv29_s14_fix1.mp4 | chunk (already in cap) | [5.24, 8.16] | [0.5517, 1.8472] | 7ms |
| 37 | S15 carried-s15_t1 | mv29_s15_t1.mp4 | linear cover | [4.58, 9.996666666666666] | k=1.0 | — |
| 38 | S16 L27 | mv29_s16_fix1.mp4 | capped warp | [0.0, 6.0] | [0.5005, 0.612] | 236ms |
| 39 | S16 L28 | mv29_s16_fix2.mp4 | capped warp | [0.0, 5.5] | [0.5005, 1.3753] | 137ms |
| 40 | S17 L29 | mv29_s17_fix1.mp4 | chunk (already in cap) | [0.0, 3.92] | [1.0523, 1.0523] | 0ms |
| 41 | S17 gap | mv29_s17_fix1.mp4 | linear cover | [3.92, 4.711666666666667] | k=1.0 | — |
| 42 | S17 L30 | mv29_s17_fix1.mp4 | chunk (already in cap) | [5.78, 8.74] | [0.625, 1.2292] | 122ms |
| 43 | S18 L31 | mv29_s18_fix1.mp4 | capped warp | [0.0, 4.48] | [0.5005, 1.931] | 174ms |
| 44 | S18 gap-a | mv29_s18_fix1.mp4 | linear cover | [4.48, 5.58] | k=1.0227 | — |
| 45 | S18 gap-b | mv29_s18_fix1.mp4 | linear cover | [8.46, 9.6] | k=0.9868 | — |
| 46 | S18 L32 | mv29_s18_fix1.mp4 | capped warp | [5.58, 8.46] | [0.9195, 1.9995] | 94ms |
| 47 | S19 carried-s19_t1 | mv29_s19_t1.mp4 | linear cover | [2.36, 9.985] | k=1.0 | — |
| 48 | S20 carried-s20_t1 | mv29_s20_t1.mp4 | linear cover | [2.14, 10.015] | k=1.0 | — |
| 49 | S21 L39 | mv29_s21_fix1.mp4 | chunk (already in cap) | [0.0, 3.86] | [0.6032, 1.5072] | 99ms |
| 50 | S21 L39-hold | mv29_s21_fix1.mp4 | linear cover | [8.3, 9.3] | k=0.6667 | — |
| 51 | S21 L40 | mv29_s21_fix1.mp4 | capped warp | [3.86, 8.3] | [0.5005, 1.9072] | 95ms |
| 52 | S22 L41 | mv29_s22_fix1.mp4 | chunk (already in cap) | [0.0, 3.48] | [0.5758, 1.756] | 17ms |
| 53 | S22 L42 | mv29_s22_fix1.mp4 | capped warp | [5.5, 8.84] | [0.5005, 1.5835] | 30ms |
| 54 | S23 L43 | mv29_s23_fix1.mp4 | capped warp | [0.0, 4.0] | [0.5407, 1.9995] | 80ms |
| 55 | S23 gap-a | mv29_s23_fix1.mp4 | linear cover | [4.0, 4.46] | k=1.1775 | — |
| 56 | S23 gap-b | mv29_s23_fix1.mp4 | linear cover | [8.34, 10.0] | k=1.2048 | — |
| 57 | S23 L44 | mv29_s23_fix1.mp4 | chunk (already in cap) | [4.46, 8.34] | [0.7163, 1.5769] | 12ms |
| 58 | S24 L45 | mv29_s24_fix1.mp4 | chunk (already in cap) | [0.0, 0.82] | [1.0163, 1.0163] | 18ms |
| 59 | S24 L46 | mv29_s24_fix1.mp4 | capped warp | [3.38, 5.6] | [0.9047, 1.9995] | 126ms |
| 60 | S25 carried-s25_tb | mv29_s25_tb.mp4 | linear cover | [0.0, 2.2916666666666665] | k=1.0 | — |
| 61 | S25 carried-s25_ta | mv29_s25_ta.mp4 | linear cover | [0.0, 10.0] | k=1.0 | — |

## Word residuals + context rhythm (beat grid 122.5 BPM, period 0.4898s, phase 0.310s)
- warp-span words scored: 241; |residual| <= 60ms: 196; <= 120ms: 224; > 120ms: 17 (named below)
- context rhythm: 103/241 realized word onsets land within a quarter-period (122ms) of the beat grid
- words over 120ms (msg 966 naming rule):
  - "Rubber" song @104.04s: +236ms
  - "chips" song @52.58s: +221ms
  - "IPO" song @119.62s: +174ms
  - "the" song @103.94s: +165ms
  - "the" song @85.3s: +163ms
  - "in" song @23.32s: -151ms
  - "the" song @119.46s: -147ms
  - "Rubber" song @108.0s: +137ms
  - "in" song @60.62s: -136ms
  - "belongs" song @107.02s: -135ms
  - "in" song @107.72s: -134ms
  - "weapons" song @85.4s: +133ms
  - "the" song @33.6s: -128ms
  - "Rubber" song @80.5s: +126ms
  - "belongs" song @103.04s: -126ms
  - "room," song @172.3s: -126ms
  - "Room" song @116.36s: -122ms

## Span notes / disclosed flaws
- S01 L02 "Yeah": take-level span ratio was 2.333 (performed 1.40s into a 0.60s slot). Solved by the solver's feasibility trim — performed decay tail cut to take [5.52, 6.72], onset never cut; rendered map constant 0.5005, word residual +13ms. In cap by construction; histogram PASS includes this span.
- S08 L14 (first sung take of this line): the song sings the line fast and holds "talk" 2.8s. Re-chunked at the word edge: W span ends at talk's onset (take 6.60s), the take's own performed "talk" follows as a continuous cover piece, and post-line tail material covers the hold at k=1.12. Residual floor: "chips" +221ms — the take's "China" is performed 1.10s vs the song's 0.34s; the capped map cannot compress the head chunk further inside [0.50, 2.00].
- S14 L25/L26: the song's true line joint is at 93.34s ("China", misheard by the song ASR as "But"); the shipped cut boundary (94.08s) would have forced "China" +743ms late. One boundary slipped 18 frames inside S14 (scene window and frame total unchanged); L26 then solves as a pure chunk map, worst residual 7ms.
- S21 L39: the song holds "Room" 1.36s (the song ASR blobbed it into the next line). The W span reaches into the hold (tail chunk 1.507, in cap) and the last 0.67s is covered by the take's post-performance tail at k=0.667. L40's song anchors are ESTIMATED from L39's identical preceding hook (the ASR never segmented L40); realized worst residual vs the estimates 95ms.
- S17 L29: the song ASR decodes this TALKS slot as the hook (hook-bias; word segmentation unusable). Edges-only span warp at 1.052 — no interior song anchors exist; interior word drift is bounded by the near-unity ratio but not measured. Same treatment the shipped build effectively used (constant k=1.171).
- S16 L27: span average 0.521 sits at the cap floor; interior drift peaks +236ms mid-span (structural — the performance is nearly twice the slot length). Named per the >120ms rule.
- S04 is no longer a cover: the fix take performs L07+L08 end to end; the scene is built from that take alone (W + its own inter-line pause + W + its own tail).
- 1248x704 fix takes (S03, S08) scaled to 1280x720 at frame extraction, as in the shipped build's segment scaler.
- S20 carried segment: shipped plan k=1.0 from take_start 2.14s runs 0.015s past the take's end; the renderer clamps to the final frame (same as shipped).
- Segment count 62 = shipped count, different composition: shipped chunk splits and the S16 stumble workaround are gone; line-level spans plus the S08/S21 hold covers take their place. Scene windows, order and frame counts are unchanged.

## Per-word table

| scene/line | word | song onset | take onset | residual ms | beat off (song) | beat off (realized) |
|---|---|---|---|---|---|---|
| S01 L01 | Rubber | 0.0 | 0.0 | 0.0 | 179.8 | 179.8 |
| S01 L01 | Room | 1.92 | 1.88 | -0.9 | 140.6 | 139.7 |
| S01 L02 | Yeah! | 2.32 | 5.52 | 13.3 | 50.8 | 64.1 |
| S02 L03 | Dario | 3.52 | 0.0 | -20.0 | -218.6 | -238.6 |
| S02 L03 | belongs | 4.4 | 0.84 | -15.4 | 171.6 | 156.2 |
| S02 L03 | in | 5.12 | 1.92 | -86.6 | -88.0 | -174.6 |
| S02 L03 | the | 5.3 | 2.56 | 53.8 | 92.0 | 145.8 |
| S02 L03 | Rubber | 5.38 | 2.76 | 74.0 | 172.0 | -243.8 |
| S02 L03 | Room | 5.82 | 3.36 | 18.9 | 122.2 | 141.1 |
| S02 L04 | Dario | 7.38 | 4.16 | -5.0 | 212.9 | 207.9 |
| S02 L04 | belongs | 8.38 | 5.56 | -41.0 | 233.3 | 192.3 |
| S02 L04 | in | 9.0 | 6.52 | -0.0 | -126.3 | -126.3 |
| S02 L04 | the | 9.24 | 6.88 | -0.2 | 113.7 | 113.5 |
| S02 L04 | Rubber | 9.34 | 7.06 | 0.4 | 213.7 | 214.1 |
| S02 L04 | Room | 9.78 | 7.48 | -68.3 | 163.9 | 95.6 |
| S03 L05 | Talks | 10.08 | 0.0 | 3.3 | -25.9 | -22.6 |
| S03 L05 | the | 10.6 | 0.54 | -49.3 | 4.3 | -45.0 |
| S03 L05 | doom | 10.7 | 0.86 | 11.0 | 104.3 | 115.3 |
| S03 L05 | And | 11.02 | 1.56 | 42.3 | -65.5 | -23.2 |
| S03 L05 | he | 11.52 | 1.9 | 15.5 | -55.3 | -39.8 |
| S03 L05 | takes | 11.74 | 2.26 | 7.0 | 164.7 | 171.7 |
| S03 L05 | the | 12.24 | 2.92 | 1.5 | 174.9 | 176.4 |
| S03 L05 | cash | 12.46 | 3.16 | 0.8 | -94.9 | -94.1 |
| S03 L06 | Dario | 13.28 | 5.38 | 11.7 | 235.3 | -242.8 |
| S03 L06 | belongs | 14.74 | 6.3 | -2.3 | 225.9 | 223.6 |
| S03 L06 | in | 15.4 | 7.22 | -0.3 | -93.7 | -94.0 |
| S03 L06 | the | 15.62 | 7.66 | 1.0 | 126.3 | 127.3 |
| S03 L06 | Rubber | 15.72 | 7.86 | 67.6 | 226.3 | -195.9 |
| S03 L06 | Room | 16.24 | 8.4 | 0.5 | -233.3 | -232.8 |
| S04 L07 | Huang | 16.98 | 0.0 | 20.0 | 16.9 | 36.9 |
| S04 L07 | is | 18.16 | 0.78 | 8.6 | 217.3 | 225.9 |
| S04 L07 | gone | 18.62 | 1.18 | 21.0 | 187.6 | 208.6 |
| S04 L07 | and | 19.08 | 2.02 | 111.5 | 157.8 | -220.5 |
| S04 L07 | the | 19.4 | 2.08 | -88.9 | -12.0 | -100.9 |
| S04 L07 | IPO | 19.6 | 2.34 | -43.7 | 188.0 | 144.3 |
| S04 L07 | flash | 20.22 | 3.26 | -8.9 | -171.6 | -180.5 |
| S04 L08 | Dario | 21.62 | 4.86 | 5.0 | -241.0 | -236.0 |
| S04 L08 | belongs | 22.6 | 5.86 | -27.4 | -240.6 | 221.8 |
| S04 L08 | in | 23.32 | 6.96 | -151.3 | -10.4 | -161.7 |
| S04 L08 | the | 23.48 | 7.7 | 59.1 | 149.6 | 208.7 |
| S04 L08 | Rubber | 23.58 | 7.96 | 89.2 | -240.2 | -151.0 |
| S04 L08 | Room | 24.16 | 8.5 | 23.5 | -150.0 | -126.5 |
| S06 L09 | Left | 32.8 | 0.0 | -8.3 | 163.5 | 155.2 |
| S06 L09 | the | 33.6 | 0.34 | -128.5 | -16.1 | -144.6 |
| S06 L09 | old | 33.88 | 0.64 | -54.2 | -225.9 | 209.7 |
| S06 L09 | team | 34.22 | 1.16 | -14.9 | 114.1 | 99.2 |
| S06 L09 | for | 34.68 | 1.58 | -5.0 | 84.3 | 79.3 |
| S06 L09 | the | 35.08 | 1.88 | -1.8 | -5.5 | -7.3 |
| S06 L09 | safety | 35.3 | 2.08 | -1.3 | 214.5 | 213.2 |
| S06 L09 | line | 35.74 | 2.62 | -0.3 | 164.7 | 164.4 |
| S06 L10 | Half | 36.6 | 4.41 | -16.7 | 45.1 | 28.4 |
| S06 L10 | the | 37.5 | 4.82 | -100.0 | -34.5 | -134.5 |
| S06 L10 | job's | 37.72 | 5.06 | -48.6 | 185.5 | 136.9 |
| S06 L10 | gone | 38.26 | 5.64 | -13.8 | 235.7 | 221.9 |
| S06 L10 | in | 38.62 | 6.16 | -4.6 | 105.9 | 101.3 |
| S06 L10 | a | 39.06 | 6.74 | -2.9 | 56.1 | 53.2 |
| S06 L10 | short, | 39.22 | 7.12 | 47.1 | 216.1 | -226.6 |
| S06 L10 | short | 39.64 | 7.78 | -0.7 | 146.3 | 145.6 |
| S06 L10 | time | 39.86 | 7.98 | -0.8 | -123.5 | -124.3 |
| S07 L11 | Law | 40.48 | 0.0 | 20.0 | 6.7 | 26.7 |
| S07 L11 | and | 41.3 | 0.66 | -1.4 | -152.9 | -154.3 |
| S07 L11 | finance, | 41.74 | 0.96 | -5.4 | -202.7 | -208.1 |
| S07 L11 | the | 42.58 | 2.12 | -34.7 | 147.6 | 112.9 |
| S07 L11 | white | 42.68 | 2.44 | 27.7 | -242.2 | -214.5 |
| S07 L11 | collar | 43.08 | 2.82 | 9.6 | 157.8 | 167.4 |
| S07 L11 | fall | 43.66 | 3.14 | 2.6 | -241.8 | -239.2 |
| S07 L12 | Huang | 44.42 | 4.9 | -3.3 | 28.4 | 25.1 |
| S07 L12 | said | 45.2 | 5.56 | -1.2 | -171.2 | -172.4 |
| S07 L12 | only | 45.68 | 6.22 | -0.1 | -181.0 | -181.1 |
| S07 L12 | they | 46.06 | 6.96 | 0.4 | 199.0 | 199.4 |
| S07 L12 | should | 46.32 | 7.3 | -0.0 | -30.8 | -30.8 |
| S07 L12 | do | 46.6 | 7.72 | 0.5 | -240.6 | -240.1 |
| S07 L12 | it | 46.86 | 8.02 | 0.1 | 19.4 | 19.5 |
| S07 L12 | all | 47.06 | 8.34 | 2.3 | 219.4 | 221.7 |
| S08 L13 | Outrageous | 47.82 | 0.0 | 13.3 | -0.2 | 13.1 |
| S08 L13 | lies | 49.06 | 1.38 | 17.9 | -229.6 | -211.7 |
| S08 L13 | But | 49.46 | 1.8 | -1.4 | 170.4 | 169.0 |
| S08 L13 | the | 50.44 | 2.58 | -2.7 | 170.8 | 168.1 |
| S08 L13 | race | 50.56 | 2.78 | -4.8 | -199.0 | -203.8 |
| S08 L13 | stays | 50.76 | 3.2 | 5.4 | 1.0 | 6.4 |
| S08 L13 | hot | 51.0 | 3.52 | 1.7 | 241.0 | 242.7 |
| S08 L14 | China | 52.24 | 4.12 | 10.0 | 11.6 | 21.6 |
| S08 L14 | chips | 52.58 | 5.22 | 220.6 | -138.2 | 82.4 |
| S08 L14 | and | 53.34 | 5.66 | 67.7 | 132.0 | 199.7 |
| S08 L14 | the | 53.8 | 5.98 | 22.9 | 102.2 | 125.1 |
| S08 L14 | nuclear | 53.96 | 6.14 | 12.5 | -227.6 | -215.1 |
| S09 L15 | Dario | 58.76 | 0.0 | -10.0 | 164.3 | 154.3 |
| S09 L15 | belongs | 59.84 | 0.96 | -47.0 | -225.1 | 217.7 |
| S09 L15 | in | 60.62 | 2.34 | -136.3 | 65.1 | -71.2 |
| S09 L15 | the | 60.8 | 3.06 | 44.1 | -244.7 | -200.6 |
| S09 L15 | Rubber | 60.88 | 3.36 | 114.2 | -164.7 | -50.5 |
| S09 L15 | Room | 61.42 | 4.04 | 28.0 | -114.5 | -86.5 |
| S09 L16 | Dario | 62.12 | 5.04 | 5.0 | 95.7 | 100.7 |
| S09 L16 | belongs | 63.88 | 6.24 | -9.3 | -103.5 | -112.8 |
| S09 L16 | in | 64.54 | 7.4 | -47.6 | 66.7 | 19.1 |
| S09 L16 | the | 64.72 | 7.84 | -7.4 | -243.1 | 239.3 |
| S09 L16 | Rubber | 64.8 | 8.1 | 43.5 | -163.1 | -119.6 |
| S09 L16 | Room | 65.34 | 8.8 | 9.8 | -112.9 | -103.1 |
| S10 L17 | Talks | 66.0 | 0.0 | 0.0 | 57.3 | 57.3 |
| S10 L17 | the | 67.48 | 0.7 | -84.0 | 68.0 | -16.0 |
| S10 L17 | doom | 67.68 | 1.08 | -31.0 | -221.8 | 237.0 |
| S10 L17 | And | 68.14 | 1.64 | -8.1 | 238.2 | 230.1 |
| S10 L17 | he | 68.38 | 1.9 | -4.1 | -11.6 | -15.7 |
| S10 L17 | takes | 68.6 | 2.24 | -0.9 | 208.4 | 207.5 |
| S10 L17 | the | 69.14 | 2.84 | -0.1 | -231.2 | -231.3 |
| S10 L17 | cash | 69.38 | 3.1 | 0.1 | 8.8 | 8.9 |
| S10 L18 | Dario | 70.34 | 4.8 | -6.7 | -10.8 | -17.5 |
| S10 L18 | belongs | 71.66 | 5.52 | -0.5 | -160.2 | -160.7 |
| S10 L18 | in | 72.38 | 6.24 | -2.3 | 70.0 | 67.7 |
| S10 L18 | the | 72.58 | 6.58 | -5.0 | -219.8 | -224.8 |
| S10 L18 | Rubber | 72.68 | 6.8 | 5.3 | -119.8 | -114.5 |
| S10 L18 | Room | 73.16 | 7.28 | 1.7 | -129.6 | -127.9 |
| S11 L19 | Huang | 73.86 | 0.0 | 15.0 | 80.6 | 95.6 |
| S11 L19 | is | 75.08 | 0.6 | -5.3 | -168.8 | -174.1 |
| S11 L19 | gone | 75.52 | 1.16 | -0.1 | -218.6 | -218.7 |
| S11 L19 | and | 76.1 | 1.66 | -1.0 | -128.4 | -129.4 |
| S11 L19 | the | 76.34 | 2.04 | -0.2 | 111.6 | 111.4 |
| S11 L19 | IPO | 76.48 | 2.26 | -1.0 | -238.2 | -239.2 |
| S11 L19 | flash | 77.14 | 3.08 | 77.2 | -68.0 | 9.2 |
| S11 L20 | Dario | 77.9 | 4.5 | 16.7 | 202.2 | 218.9 |
| S11 L20 | belongs | 79.56 | 5.5 | -1.4 | -96.9 | -98.3 |
| S11 L20 | in | 80.24 | 6.56 | -0.1 | 93.3 | 93.2 |
| S11 L20 | the | 80.42 | 6.9 | 0.9 | -216.5 | -215.6 |
| S11 L20 | Rubber | 80.5 | 7.1 | 126.2 | -136.5 | -10.3 |
| S11 L20 | Room | 81.08 | 7.54 | -0.3 | -46.3 | -46.6 |
| S12 L21 | Pentagon | 82.42 | 0.0 | -3.3 | -175.7 | -179.0 |
| S12 L21 | call | 82.78 | 0.72 | -3.0 | 184.3 | 181.3 |
| S12 L21 | and | 83.2 | 1.56 | -2.6 | 114.5 | 111.9 |
| S12 L21 | the | 83.34 | 1.92 | 37.6 | -235.3 | -197.7 |
| S12 L21 | deal | 83.44 | 2.1 | 27.7 | -135.3 | -107.6 |
| S12 L21 | went | 83.68 | 2.54 | 7.9 | 104.7 | 112.6 |
| S12 L21 | cold | 83.88 | 2.98 | 28.5 | -185.1 | -156.6 |
| S12 L22 | No | 84.28 | 4.2 | 11.7 | 214.9 | 226.6 |
| S12 L22 | mass | 84.64 | 5.08 | 92.1 | 85.1 | 177.2 |
| S12 L22 | watch | 84.88 | 5.48 | 52.3 | -164.7 | -112.4 |
| S12 L22 | and | 85.2 | 6.2 | 92.7 | 155.3 | -241.8 |
| S12 L22 | the | 85.3 | 6.54 | 162.8 | -234.5 | -71.7 |
| S12 L22 | weapons | 85.4 | 6.68 | 132.9 | -134.5 | -1.6 |
| S12 L22 | hold | 85.84 | 7.16 | -21.6 | -184.3 | -205.9 |
| S13 L23 | And | 86.12 | 0.0 | 5.0 | 95.7 | 100.7 |
| S13 L23 | the | 86.26 | 0.4 | 65.2 | 235.7 | -188.9 |
| S13 L23 | board | 86.4 | 0.66 | 55.3 | -114.1 | -58.8 |
| S13 L23 | met | 86.6 | 1.1 | 75.6 | 85.9 | 161.5 |
| S13 L23 | and | 86.8 | 1.5 | 75.9 | -203.9 | -128.0 |
| S13 L23 | the | 87.1 | 1.9 | 25.1 | 96.1 | 121.2 |
| S13 L23 | Huang | 87.24 | 2.12 | 14.8 | 236.1 | -238.9 |
| S13 L23 | went | 87.52 | 2.48 | -46.3 | 26.3 | -20.0 |
| S13 L23 | down | 87.82 | 3.08 | 11.3 | -163.5 | -152.2 |
| S13 L24 | Spy | 88.16 | 4.34 | 6.7 | 176.5 | 183.2 |
| S13 L24 | reports | 88.52 | 5.18 | 67.1 | 46.7 | 113.8 |
| S13 L24 | and | 88.92 | 5.88 | 23.7 | -43.1 | -19.4 |
| S13 L24 | the | 89.18 | 6.18 | -42.5 | 216.9 | 174.4 |
| S13 L24 | staff | 89.3 | 6.34 | -60.8 | -152.9 | -213.7 |
| S13 L24 | went | 89.52 | 6.78 | -8.0 | 67.1 | 59.1 |
| S13 L24 | round | 89.76 | 7.1 | -50.3 | -182.7 | -233.0 |
| S14 L25 | Outrageous | 90.02 | 0.0 | -20.0 | 77.3 | 57.3 |
| S14 L25 | lies | 90.88 | 0.98 | -0.1 | -42.2 | -42.3 |
| S14 L25 | But | 91.42 | 1.64 | -0.2 | 8.0 | 7.8 |
| S14 L25 | the | 92.06 | 2.5 | -11.5 | 158.2 | 146.7 |
| S14 L25 | race | 92.18 | 2.68 | 0.8 | -211.6 | -210.8 |
| S14 L25 | stays | 92.54 | 3.06 | 50.8 | 148.4 | 199.2 |
| S14 L25 | hot | 92.98 | 3.42 | -1.2 | 98.6 | 97.4 |
| S14 L26 | China | 93.34 | 5.24 | -6.7 | -31.2 | -37.9 |
| S14 L26 | chips | 94.1 | 6.12 | 0.8 | 239.0 | 239.8 |
| S14 L26 | and | 94.64 | 6.56 | -0.2 | -200.6 | -200.8 |
| S14 L26 | the | 94.96 | 7.14 | 1.2 | 119.4 | 120.6 |
| S14 L26 | nuclear | 95.16 | 7.28 | 0.3 | -170.4 | -170.1 |
| S14 L26 | talk | 95.78 | 7.68 | 0.5 | -40.2 | -39.7 |
| S16 L27 | Dario | 102.08 | 0.0 | 3.3 | -107.6 | -104.3 |
| S16 L27 | belongs | 103.04 | 1.66 | -125.8 | -127.1 | 236.9 |
| S16 L27 | in | 103.76 | 3.16 | -95.1 | 103.1 | 8.0 |
| S16 L27 | the | 103.94 | 4.04 | 165.4 | -206.7 | -41.3 |
| S16 L27 | Rubber | 104.04 | 4.38 | 235.5 | -106.7 | 128.8 |
| S16 L27 | Room | 104.56 | 4.96 | 69.7 | -76.5 | -6.8 |
| S16 L28 | Dario | 105.22 | 0.0 | -11.7 | 93.7 | 82.0 |
| S16 L28 | belongs | 107.02 | 1.22 | -134.8 | -65.5 | -200.3 |
| S16 L28 | in | 107.72 | 2.62 | -134.1 | 144.7 | 10.6 |
| S16 L28 | the | 107.88 | 3.44 | 116.3 | -185.1 | -68.8 |
| S16 L28 | Rubber | 108.0 | 3.72 | 136.6 | -65.1 | 71.5 |
| S16 L28 | Room | 108.5 | 4.32 | 40.2 | -54.9 | -14.7 |
| S17 L30 | Dario | 114.1 | 5.78 | -16.7 | 157.3 | 140.6 |
| S17 L30 | belongs | 114.84 | 6.5 | -0.7 | -82.2 | -82.9 |
| S17 L30 | in | 115.38 | 7.22 | 0.2 | -32.0 | -31.8 |
| S17 L30 | the | 115.72 | 7.62 | -0.3 | -181.8 | -182.1 |
| S17 L30 | Rubber | 115.82 | 7.78 | 1.5 | -81.8 | -80.3 |
| S17 L30 | Room | 116.36 | 8.12 | -122.1 | -31.6 | -153.7 |
| S18 L31 | Huang | 116.98 | 0.0 | 20.0 | 98.6 | 118.6 |
| S18 L31 | is | 118.24 | 0.92 | -4.2 | -110.8 | -115.0 |
| S18 L31 | gone | 118.68 | 1.2 | -14.8 | -160.6 | -175.4 |
| S18 L31 | and | 119.2 | 2.02 | -67.3 | -130.4 | -197.7 |
| S18 L31 | the | 119.46 | 2.38 | -147.0 | 129.6 | -17.4 |
| S18 L31 | IPO | 119.62 | 3.34 | 174.0 | -200.2 | -26.2 |
| S18 L31 | flash | 120.4 | 4.1 | 33.2 | 90.0 | 123.2 |
| S18 L32 | Dario | 123.4 | 5.58 | 16.7 | 151.2 | 167.9 |
| S18 L32 | belongs | 124.64 | 6.3 | 21.0 | -78.2 | -57.2 |
| S18 L32 | in | 125.54 | 7.02 | 93.6 | -157.8 | -64.2 |
| S18 L32 | the | 126.26 | 7.3 | -68.1 | 72.4 | 4.3 |
| S18 L32 | Rubber | 126.48 | 7.46 | -39.7 | -197.3 | -237.0 |
| S18 L32 | Room | 126.98 | 8.02 | -9.6 | -187.1 | -196.7 |
| S21 L39 | Dario | 142.86 | 0.0 | 15.0 | 19.4 | 34.4 |
| S21 L39 | belongs | 144.1 | 1.2 | -1.0 | -210.0 | -211.0 |
| S21 L39 | in | 144.86 | 2.46 | 0.0 | 60.2 | 60.2 |
| S21 L39 | the | 145.02 | 2.72 | 0.8 | 220.2 | 221.0 |
| S21 L39 | Rubber | 145.12 | 2.72 | -99.2 | -169.6 | 221.0 |
| S21 L39 | Room | 145.64 | 3.4 | 1.0 | -139.4 | -138.4 |
| S21 L40 | Dario | 147.0 | 3.86 | 0.0 | 241.0 | 241.0 |
| S21 L40 | belongs | 148.08 | 5.54 | -20.5 | -148.4 | -168.9 |
| S21 L40 | in | 148.74 | 6.52 | -95.3 | 21.8 | -73.5 |
| S21 L40 | the | 148.88 | 7.06 | 35.1 | 161.8 | 196.9 |
| S21 L40 | Rubber | 148.97 | 7.28 | 55.2 | -238.0 | -182.8 |
| S21 L40 | Room | 149.42 | 7.7 | 19.1 | 212.0 | 231.1 |
| S22 L41 | Toss | 150.6 | 0.0 | -16.7 | -77.3 | -94.0 |
| S22 L41 | the | 151.66 | 0.7 | -1.3 | 3.1 | 1.8 |
| S22 L41 | doom | 151.9 | 0.94 | -1.1 | 243.1 | 242.0 |
| S22 L41 | and | 152.28 | 1.6 | 0.1 | 133.3 | 133.4 |
| S22 L41 | he | 152.6 | 1.88 | -0.1 | -36.5 | -36.6 |
| S22 L41 | takes | 152.84 | 2.14 | 0.0 | 203.5 | 203.5 |
| S22 L41 | the | 153.36 | 2.68 | 0.0 | 233.7 | 233.7 |
| S22 L41 | cash | 153.6 | 2.92 | 0.7 | -16.1 | -15.4 |
| S22 L42 | Dario | 154.58 | 5.5 | 3.3 | -15.7 | -12.4 |
| S22 L42 | belongs | 155.92 | 6.34 | -6.6 | -145.1 | -151.7 |
| S22 L42 | in | 156.6 | 7.18 | -29.5 | 45.1 | 15.6 |
| S22 L42 | the | 156.76 | 7.6 | 20.7 | 205.1 | 225.8 |
| S22 L42 | rubber | 156.88 | 7.78 | 10.8 | -164.7 | -153.9 |
| S22 L42 | room | 157.24 | 8.2 | 4.8 | 195.3 | 200.1 |
| S23 L43 | While | 158.22 | 0.0 | -11.7 | 195.7 | 184.0 |
| S23 L43 | he's | 159.34 | 0.56 | -11.9 | -153.7 | -165.6 |
| S23 L43 | gone | 159.72 | 1.04 | -2.9 | 226.3 | 223.4 |
| S23 L43 | and | 160.24 | 1.54 | -1.4 | -233.3 | -234.7 |
| S23 L43 | the | 160.5 | 2.02 | -0.9 | 26.7 | 25.8 |
| S23 L43 | IPO | 160.66 | 2.24 | -1.8 | 186.7 | 184.9 |
| S23 L43 | flash | 161.34 | 3.14 | 80.4 | -112.9 | -32.5 |
| S23 L44 | Dario | 164.72 | 4.46 | -11.7 | -161.4 | -173.1 |
| S23 L44 | belongs | 165.72 | 5.4 | -0.6 | -141.0 | -141.6 |
| S23 L44 | in | 166.52 | 6.36 | 1.7 | 169.2 | 170.9 |
| S23 L44 | the | 167.34 | 6.88 | -1.6 | 9.6 | 8.0 |
| S23 L44 | rubber | 167.52 | 7.08 | 0.1 | 189.6 | 189.7 |
| S23 L44 | room | 167.94 | 7.5 | -0.5 | 119.8 | 119.3 |
| S24 L45 | Yeah, | 168.56 | 0.0 | -18.3 | -239.8 | 231.7 |
| S24 L46 | rubber | 169.38 | 3.38 | -5.0 | 90.4 | 85.4 |
| S24 L46 | room, | 172.3 | 4.78 | -125.7 | 71.6 | -54.1 |
