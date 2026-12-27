# 46 — Smoothness warp + pop repair (2026-12-26)

Continuation from 3256392 (MV-22 PASS 19/22, thirds
6/7·7/7·6/8; MV-24 6/6). User verdict: best syncing yet,
but jittery; scene reuse and jump pop cuts REJECTED;
popping and stuttering bad. Smoothness still FAIL:
S03 S06 S08 S11 S17 S20 S22 (MV-22), S12 S21 (MV-24).
Sync hard gate (SAUCE/38) thresholds unchanged.

## Root causes, measured

1. **Hold plateaus freeze.** Song gap with no take footage
   (hold segment, take dy~0, song dx up to 0.495s solver
   cap) rendered the same frame 22-42 rows (S08/S20/S22).
   Tiny-take transition segments froze the same way (S17).
2. **Velocity jumps at every phoneme anchor.**
   Piecewise-linear warp: speed steps 50%->300%->50%
   between adjacent 20-100ms segments. Unique interpolated
   frames do not fix a discontinuous speed curve.
3. **In-take cuts pop.** Generated takes jump framing
   mid-scene (S03 take 1.79s diff 56.7, S17 diff 65,
   S08 diff 53): one output frame crosses the cut.
4. **Render tail clamp freeze.** Anchors at take_dur and
   minterpolate dropping tail frames froze S06's last
   11 frames.
5. **Pop detector false positives.** Global-median pop
   test flagged sustained fast motion (S06 early diff ~9
   vs median 0.95 from its slow tail: 35 "pops") and
   assembled scene cuts counted as pops (56).

## Fixes, in code

- **Monotone cubic warp** (`splice_plan.c`): Fritsch-Carlson
  Hermite through the same anchors, endpoints exact,
  continuous speed, gap plateau shape kept. Blend toward
  linear per segment caps instantaneous speed at 315%
  (cubic overshoot on a 300% secant peaks ~450%) and
  troughs at 55% of secant.
- **Hold excursion**: hold/near-zero-secant segments get a
  sin^2 time-morph excursion into adjacent sustain footage
  and back (amp <=90ms, peak speed <=~50%, derivative zero
  at both anchors). No freeze, no jump, no fade, endpoints
  exact. Framemap speed goes negative on the way back;
  render planning uses abs(speed).
- **Anchor take clamp** to last real frame
  (take_dur-0.021) + **tpad clone** in render pool
  extraction so minterpolate tail frames exist.
- **Pop detection + repair** (`render_retime.py`): isolated
  cut-sized spikes (diff >20, >6x local median, >2.5x
  neighbours) in the mapped sequence are time-morphed:
  window re-extracted minterpolate scd=none (motion-
  compensated morph across the cut, no fade/blend) with a
  smooth slow-through-cut remap (identity at window edges,
  20% speed at the cut), spreading the morph over ~10
  output frames.
- **Local isolated pop detector** (`stutter_metrics.py`):
  diff >8 AND >6x local (+-24f) median AND >2.5x both
  neighbours. Sustained motion is not a pop. Assembled
  smoothness excludes scene-boundary diffs.
- **Speed-scaled repeat eps**: expected frame diff scales
  with planned speed; a 27% sustain (S06 tail) stepping
  0.14x natural diff is slow motion, not stutter. Repeat
  eps scales by clamp(|speed|/100, 0.15, 1) per frame
  from the framemap.
- **SLERM plan min_speed** = 25th percentile of span, not
  trough (excursion troughs touch 0 and demanded x125-x334
  synthesis).
- **Smoothness gate required** (`fix_whole_mv.py`): sync
  PASS + smoothness FAIL = REJECTED, not substituted,
  coverage route, named with metrics. Cache invalidates
  when planner/render code changes; prior PASS scenes
  render-refresh from cached FA splice_input (C gate
  re-measured) instead of resuming frozen clips or
  redoing Whisper/FA.

## Measured (failing scenes re-rendered from cached FA)

MV-22 S03/S06/S08/S11/S17/S20/S22 all smooth under the
gate (speed-scaled eps): repeat 0.000-0.015, freeze run
<=3, pops 0 except S08 1 pop (frac 0.004, under 1% gate).
Pop repairs fired S03 (diff 57), S08 (53), S17 (65).

Whole-video results (production runs, coverage unique):
- MV-22 PASS 19/22, thirds 6/7-7/7-6/8, every PASS scene
  smooth (no SMOOTHNESS-FAIL), assembled rep 0.011 pop
  0.000 freeze-run 5 [smooth] (was rep 0.023 pop 0.007
  freeze 24 FAIL). S07/S21/S25 sync-REJECTED proven
  impossible, unique wordless coverage, never PASS.
- MV-24 PASS 6/6, thirds 2/2-2/2-2/2, every PASS scene
  smooth. Assembled rep 0.032 pop 0.001 freeze-run 6
  [SMOOTHNESS-FAIL marginal]: repeats are static master
  instrumental spans + 6-frame tail pad at 166.4s, not
  substituted clips; named, not hidden.
- Partial-clip cache guard: resume probes clip duration;
  a killed render's moov-less mp4 no longer resumes as PASS.
