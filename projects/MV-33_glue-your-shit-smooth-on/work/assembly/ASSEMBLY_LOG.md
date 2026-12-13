# MV-33 ASSEMBLY LOG — coordinator f0b95d4c (parent-spawned 2026-11-24 ~08:08 EST)

Running log; the parent reads progress from here. GATE_LOG.md + COMPLETION.json
are written at the end. One assembly pass owns work/joined.mp4.

## Reading done (all in full)
INTAKE.md, lyrics.txt, MV_PREPRO_MV-33.md, VOLLEY_PROGRESS.md (incl. run-11
assembly notes), TAKE_HISTORY.md V-01..V-59, LYRIC_TIMELINE.md.
Tooling lineage surveyed: MV-30 fix2 build_maps2.py + render_capped.py
(capped-QP, derivative in [0.50, 2.00] by construction), MV-29 fix1
build_fix1.py + encode_fix1.sh + build_captions_fix1.py, MV-28 shipped
captions_karaoke.ass header (copied verbatim for the karaoke ASS).

## Take inventory — VERIFIED
All 30 KEEP files on disk, md5 == TAKE_HISTORY ledger for every one
(S12 = re-delivered render cce660118984b251e3764de46463fcfc, NOT the lost
V-40 original; S23 keep = t2 ca0139f2ce76910580bfa1404750b649, t1 never
used; S14 = t2; S06 = t2). S05b has NO keep (G7-rejected paraphrase on
disk — never used as a sung take). S24 = 1152x768, centre-crop per parent
ruling.

## Forced-alignment inputs
- Song side: SONG_WORDS.json (turbo no-VAD word stamps) grouped into the
  65 sheet lines by start-based assignment (MV-29 captions method).
  L47 ASR first token "do" = "Glue" mishear; performed repeat tokens at
  135.14–136.96 confirmed present. L57: ASR hears a hook repeat where the
  sheet has the blow line — paired positionally (sheet governs identity,
  ASR stamps govern the track's performed timing). L49: ASR-silent
  (inferred) — cover span, captions syllable-split.
- Take side: per-take word stamps from the ledgered QC g7.json files
  (large-v3 = Checkpoint A primary; distil = adjudication). S02 + S08 had
  old-format g7 (word sets only) — re-ran house qc_take.py into
  work/assembly/asr/ (ledgered g7 files untouched).

## Adjudications (assembly, from the takes' own audio)
1. **S08 (HERO hook occ. 1) — continuous double pass.** Fresh ASR hears one
   5-word stream (repeat suppression), but the RMS envelope (100 ms) shows
   TWO vocal bursts (0.3–1.75 s and 2.05–3.4 s, dip at 1.8–2.0 s, quiet
   after 3.5 s) — exactly V-07's ledgered read ("both hook passes
   performed; assembly re-verifies by forced alignment"). ASR word
   boundaries inside a continuous repeated line are stitch artefacts.
   FA model: pass 1 = take [0.00, 1.85], pass 2 = take [1.95, 3.45];
   seam anchor (1.95 -> song 57.80); per-pass word anchors proportional
   to the song lines' relative onsets at the bursts' measured scale.
   Disclosed in GATE_LOG as modelled FA.
2. **S26 L2 onset — distil wins.** Large-v3 stamps "It" at 3.78–4.94, but
   the RMS envelope shows 4.4–6.9 s at ambient level (0.003–0.013) — the
   3.78 token rides L1's reverb tail. Distil's L2 set (It 6.60, is 7.12,
   not 7.40, over 7.74) matches the energy rise at 6.9 s. L2 anchors from
   distil; L1 anchors from large-v3 (checkpoints agree there).
3. **S11 sung span is the build's tightest.** Line 22 performed over take
   1.84–6.22 (4.38 s) for a 2.14 s song line. Re-chunk: sung sub-segment
   take [1.84, 6.22] -> song [71.99, 74.18] (mean ratio 0.5004, in cap);
   the doublet cover span [67.90, 71.99] rides the take's post-line salute
   hold [6.85, 10.00] at constant ratio 1.30. Sub-cap inter-word chunks
   ("in"/"the" sustained in the take) are QP-capped; realized word drift
   ledgered from the render log.
4. **Gap excisions (chunk-before-warp, re-chunk at word edges):**
   - S15: the take's wordless gap (1.72–5.06) cannot compress into the
     song's zero gap between L30/L31. Excised: it becomes the scene's
     doublet cover picture (song 95.24–98.16, take [1.85, 5.00], r=0.93 —
     the V-47 flag's "elsewhere in the take" route). Sung lines render as
     two sub-segments cut at the profile->front turn (song 100.00).
   - S19: inter-line gap (4.42–6.22) excised the same way; its frames +
     the end-state hold form the doublet cover (two pieces, r≈1.26).
   - S23: the 2.69 s breath between hook passes excised at the line
     boundary (song 157.14); pass renders are take [0, 2.30] and
     [4.85, 8.00].
   - S25: doublet cover built from the take's three wordless pieces
     ([0, 0.78] ovation head, [4.48, 4.90] inter-line breath, [8.85, 10.00]
     seated-court tail) at ratios 1.79/1.79/1.87 — all >= 0.5 s shots;
     the 0.75 s breath piece is a named sub-1s hit.
   - S05b cover: S05a's own tail [4.45, 5.00] (r=1.60) + S02's performed
     tail [8.10, 10.00] (r=1.47) — the run-11 note's sanctioned sources.
   - S20 L48 ("It is not over", never staged by the vehicle): cover from
     S20's chin-up hold tail [7.40, 9.86] at r=0.59.
   - S12: chunk-start at 3.00 s per brief (clean pass 3.00–6.04); the
     false start (1.14–2.90) is never shown; instrumental tail rides the
     take's frozen-court hold [6.30, 9.78] at r=1.0.
   - S27-A: take span starts at 0.10 s — the performed pickup "And"
     (0.00–0.10) is trimmed at the chunk head per brief.

## Segment plan
45 edit units (seg01..seg45), frame-quantized cumulatively at 24 fps,
4743 frames total (197.625 s vs track 197.611 s). WARP units use the
capped-QP map builder (MV-30 fix2 lineage, ported); PLAIN/COVER units use
constant-ratio maps through the same renderer. Pacing pre-check: median
shot ~4.2 s, mean ~4.4 s; sub-1s shots = 2 (seg08 S05b insert 0.88 s,
seg40 S25 breath insert 0.75 s), both named; sub-0.5 s = 0; densest 30 s
window ~6 units. Full plan in segment_plan.json (written by prep_plan.py).

## Map run v1 -> v2 (drift-driven re-chunk round)
v1 (full-take spans) forced infeasible head/tail chunks: worst drifts
S27-A -2437 ms, S13 -1025 ms, S07 +982 ms. v2 fixes, all ledgered in
prep_plan.py's header: WARP take spans computed from the performed
words (head = first onset - 0.04 + song head room; tail = last onset +
tail_song/mean-ratio, mean clamped feasible); S13 re-paired from
distil wholesale (v3's L24->L25 chunks 0.39/2.88 infeasible, distil's
uniformly feasible, texts agree); S26 split at the take's silent gap;
carried-word drops only for >=1.0 s sustain-merge clusters (S16 is/not,
S19b is, S21 is/not, S25 L62 is/not, S17 to); S11 span (1.81, 6.22)
mean 0.5008; S20 WARP extended to 8.44 so its cover starts at 8.44
(no frame overlap). Plan is now 46 units, 4743 frames, pacing:
median shot 4.1 s, mean 4.3 s, sub-1s = 2 (named), sub-0.5s = 0.

**WARP-SLOPE HISTOGRAM GATE (pre-encode, structural): PASS.**
17,505 derivative samples across all 46 maps: min 0.500, max 2.000,
out-of-cap 0. (histogram.json)

Map-level word residuals (264 paired words): 205 within ±120 ms.
Anchored phrase edges are tight (worst anchored: S03 "glue" -632 ms —
the take's Pray->glue gap is 0.56 s vs the song's 1.84 s, a genuine
performance-shape mismatch the cap cannot close; S14 "advised"
-475 ms, same class). Carried sustain-cluster words land late inside
their held phrases with both edges anchored (S21 is +1005 / not +515
with it -105 / over +115; S16 is +739 / not +460 with It +30 / over
+3; S25 is +465 / not +255 with It +25 / over +75). S27-A "on"
-815 ms: the take sings the final line in ~2.5 s against the track's
5.96 s sustain; the map runs [1.775, 2.000] and the sustain plays
over the heart-fold. All named in GATE_LOG with the realized
(render-log) errors, which supersede these map-level numbers.

## Captions
build_captions.py done: 66 caption lines (65 sheet + the performed
L47 repeat), 324 word events, MV-28 header verbatim (Format includes
Layer), only L49 on syllable-split (ASR-silent inferred line, as
designed).

## Status
- [x] Reading + tooling survey
- [x] Take md5 verification
- [x] S02/S08 word-stamp ASR; S08/S26 RMS adjudications
- [x] prep_plan.py -> segment_plan.json + pairings.json (46 units)
- [x] build_maps.py -> maps + warp-slope histogram GATE PASS
- [x] build_captions.py -> captions_karaoke.ass + lyrics.srt
- [x] build_master.py -> segments, work/joined.mp4, joined probe PASS
      (4743 frames, 197.623 s). Ran under systemd unit
      wubu-mv33-assembly after the exec-reaper risk was identified
      (first launch killed cleanly, PNG extraction sped up with
      -compression_level 1, resumed from the ledger).
- [x] HUANG EXPRESSION LAW eye check on S04 extracted frames:
      f_0024 mouth closed/grave inside the sung span, f_0072
      departure from behind — PASS, agrees with V-09.
- [x] encode (systemd unit wubu-mv33-encode) -> master CRF 18
      131,524,332 B md5 9d2fb5c61089b9ac2eed75b3e47f17a1; CRF-23
      twin 69,069,828 B -> differential 1.904x; chat copy
      37,120,990 B md5 2513537d8c78e947150a6a0e0ac8e905.
      Master re-probed end to end: 4743f, 197.625 s, AAC 48k,
      mov_text 66 cues, faststart ✓. Spot frames t=57/163/190
      verified (karaoke highlight + bug + S24 crop + finale).
      Rhythm (realized): 264 words, 202 within ±120 ms, 238
      within ±250 ms, 210 in beat cell (rhythm_table.json).
- [x] GATE_LOG.md + COMPLETION.json (assembly; supersedes prepro)
