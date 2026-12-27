# 45 — End-third attack + smoothness + unique coverage (2026-12-26)

Continuation from b6f1119 (MV-22 PASS 15/22, thirds 6/7·7/7·2/8;
MV-24 6/6). Hard gate (SAUCE/38) thresholds unchanged.
Mid-run user verdict: syncing improving, best yet — but jittery,
popping, stuttering; scene reuse and jump pop cuts REJECTED.

## Sync fixes (all programmatic, measured on cached emissions,
## all 28 singing scenes MV-22+MV-24, frozen solver)

1. **Word-window cap 1.2s** (`syllable_sync.sheet_song_words`).
   Proportional word priors over long lyric-line spans are blobs;
   the final word window inherited seconds of span (S22 meatballs
   FA drifted to a backing repeat at 6.74s vs ASR 5.36s). Capping
   the last window at 1.2s: MV-22 16→17/22 harness, MV-24 6/6.
2. **Single-char onset −1σ** (`forced_align.onset_std_single`,
   take side only). A held single-char word ("I") posterior
   centroid sits at the sustain centre, not the onset (S24 song
   held 1.2s vs take 0.22s). Onset = centroid − σ of occupancy
   mass: MV-22 17→18/22, MV-24 6/6. All-token and song-side
   variants measured worse (flipped passing scenes) — rejected.
3. **Repeat-word blank-penalty exemption**
   (`forced_align.repeat_penalty_exempt`, song side). Adjacent
   repeated words ("spaghetti spaghetti" chant, S17) collapsed
   under the intra-word blank penalty; exempting repeat groups:
   MV-22 18→19/22 harness, MV-24 6/6. Production S23 then
   regressed ("yeah yeah yeah" sprawled, nucleus 240ms):
   exemption restricted to words >=5 chars; S23 PASS nucleus
   0ms align 83%, S17 PASS unchanged (both production-measured). Bigram-repeat
   exemption measured worse (16/22) — rejected.
4. **Gate reasons are C-authoritative numbers** (Python reasons
   overstated: S17 563 vs C 275, S25 883 vs 588).
5. **Scale certificate in table**: `nucleus_scale_min > 1`
   appended to rejection reasons (proven impossible on anchor
   set), not only `nucleus_min_possible > 150`.

Rejected experiments (measured, do not retry): end-quantile /
Viterbi-end nucleus ends, onset quantiles, posterior cap changes,
window-weight sweep, blob trust-start, sticky-token bonus,
take-side penalty, S21 transcript variants (doubled sheet lines
are what the take sings; variants worse), candidate-selection
rule changes (current ≥80%-heard viable → median−0.01·collapsed
measured best; loglik across different audio not comparable).

Remaining REJECTED (production whole-video run):
- S07 nucleus 215ms, scale_min 1.231 — take pause 1.2s before
  "So" vs contiguous song + held song "I" 0.86s vs take 0.12s.
- S21 nucleus 419ms, cert 419 — take pause 1.14s before "I",
  song has no pause; doubled rendition vs single song line.
- S25 nucleus 582ms, scale_min 3.395 — outro ritardando: song
  gaps stretch to ~9% speed, outside the 25% band floor.
No alternate takes exist for these scenes (HF tree checked).
Proven impossible on current anchor sets; coverage labelled,
never PASS.

## Smoothness (jitter/pop/stutter verdict)

Diagnosis, measured: scene clips were fairly smooth (repeat_frac
≤1.6%) but the assembled full MV was not: repeat_frac 3.4%,
jump_frac 3.6%, longest freeze run 32 frames, diff_cv 0.91 —
SMOOTHNESS-FAIL under the new gate. Root causes:
- render_retime base pool (cap 4x) + span-local SLERM pools
  switched extractions at slow-span boundaries; same take_s
  mapped to differently-synthesized frames across the switch.
- Assembly re-minterpolated every segment 24→48fps, restarting
  interpolation at each boundary (dup/freeze at segment starts).
- Coverage reuse with offset rotation (now banned).

Fixes:
- **All-segment interpolation**: base factor covers the slowest
  non-slow speed (cap 8x, was 4x), slow spans stronger (cap
  16x), pools frame-grid aligned; every segment steps >=1
  upsampled frame, no repeats unless a cap starves (warned).
  Single whole-span pool at global-min factor measured
  impractical (one 10.7% trough row forced 384fps extraction).
- **48fps framemap/render** (`syllable_sync --render-fps 48`;
  analysis stays 24fps): clips are assembly-rate, assembly
  passes them through untouched; only 24fps master spans
  interpolate up. Coverage renders setpts+minterpolate to 48
  in fix_whole_mv, also passthrough.
- **Unique coverage only**: a used coverage source scene is
  ineligible, offset-reuse included. Exhaustion reports the
  measured shortage; reuse refused, master span kept, labelled.
- **Smoothness gate** (`stutter_metrics.smoothness_verdict`):
  repeat_frac >3% (non-static), freeze run ≥6 frames, or
  pop_frac >1% (diff >6x median and >8 gray) =>
  SMOOTHNESS-FAIL, named per scene in the all-scene table with
  rep/pop/cv/run metrics; assembled video measured too, with
  per-scene-boundary diffs. A smoothness-failed scene does not
  ship as PASS-quality render.

Production result: MV-22 PASS 19/22, thirds 6/7·7/7·6/8
(was 15/22, 6/7·7/7·2/8). Coverage unique: S07<-S02,
S21<-S19, S25<-S18 (all wordless tier0, no reuse; exactly
enough unique footage). Assembled smoothness rep 0.023
(was 0.061), pop 0.007, freeze-run 24 — still
SMOOTHNESS-FAIL: planner hold plateaus freeze (S08 42 hold
rows, S20/S22 22) and pops in S03/S06/S11. Named per scene
in the table: S03,S06,S08,S11,S17,S20,S22 do not ship as
PASS-quality render. Hold-freeze is the next root cause:
hold consumes no take footage, so render repeats by design.

Tests: test_render_retime (single-pool factors), test_fix_whole_mv
(unique coverage, exhaustion None), test_stutter_metrics (gate),
test_forced_align (repeat exemption, single-char onset),
test_syllable_sync (window cap). `make test` green.
