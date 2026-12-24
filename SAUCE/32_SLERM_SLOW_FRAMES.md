# 32 — SLERM slow frames + slow floor (2026-12-24)

User verdict on the smooth-interp renders (SAUCE/31): slow parts at
x0.25 feel too slow, need SLERM frames. Two different problems hide
in that sentence, and they get two different fixes:

1. **Repeated frames in slow spans** — synthesis problem, fixed in
   the renderer.
2. **Tempo itself** — a syllable planned at 25% plays at 25% no
   matter how many in-betweens you synthesize. Fixed (where
   possible) in the planner, flagged where not. Synthesis must
   never be sold as a tempo fix.

## Why x0.25 still repeated frames after SAUCE/31

- A 25% *secant* is not the slowest instant. Easing troughs and
  morph-slow gap ramps dip under their secant: a 25% gap troughs
  at ~18.6% mid-gap, a 40% gap at ~29.7%. The old interp cap was
  x4, so at 18.6% each output step was 0.74 upsampled frames —
  one output frame in four was a repeat, exactly where motion was
  slowest.
- The factor math also assumed take fps == output fps. Output step
  in source frames is `speed * take_fps / out_fps`: 25% from a
  24fps take to 48fps output needs x8, not x4. Rendering to a
  higher output fps silently reintroduced repeats.

## Renderer: SLERM spans (`render_retime.py`)

- Contiguous framemap rows under `--slow-pct` (default 40%) are
  detected from the instantaneous speed column (troughs caught,
  holds at 0% excluded — a hold repeats by design). Spans closer
  than 0.25s merge; spans covering >80% of rows become one
  whole-take extraction.
- Each slow span is re-extracted span-locally with
  `minterpolate=mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=fdiff` at a
  SLERM factor: **at least x8**, more when the span minimum or the
  output/take fps ratio requires it
  (`required = ceil(100/min_pct * out_fps/take_fps)`; 10% trough
  → x10, 12.5% at 24→48fps → x16). Every output frame in the span
  is then a unique motion-compensated in-between between adjacent
  real frames. No blend, no fade, scene-change detection still
  stops synthesis across a cut, framemap jumps still jump.
- The rest of the take keeps the cheap base factor (default cap
  x4; slow-span default cap x16), so x8 cost is paid only on the
  slow span's take footage, not the whole scene.
- `--interp-max-factor` is now optional: unset = adaptive caps
  above; set = hard cap on both, never silently overridden. A cap
  that starves a slow span warns (`starved ... needs x8, repeats
  may remain`). `--interp off` with slow spans warns too.
- Report lines name each span (`SLERM slow span song A-Bs ...
  x8 -> 192 fps`) and the mapped-frame summary now counts
  adjacent repeats, so uniqueness is measured, not claimed.

Measured (synthetic moving testsrc2, 24fps, constant 18.6% =
trough of a 25% gap, 72 output frames): old x4 cap → 54 unique
mapped frames, 18 adjacent repeats, `stutter_metrics` diff_cv
0.59. SLERM x8 → 72/72 unique, 0 repeats, diff_cv 0.43.
repeat_frac barely moved (0.25 → 0.24): at x0.186 the synthesized
motion per frame is genuinely tiny. That is the tempo problem,
and no factor fixes it.

## Planner: slow floor (`syllable_sync.py`, `syl_warp.c`)

- `--slow-floor` (default 0.40, 0 disables) in both tools.
  In-band segments under the floor are flagged
  `SLOW-SYLLABLE` / `SLOW-GAP` in the segment table. **Warn only**:
  BAD-SYLLABLE/BAD-GAP and `--strict` refusal semantics are
  unchanged; a slow segment does not refuse a scene by itself.
  syl_warp also notes `slow-trough` when the secant is in-floor
  but the easing trough dips under it, counts both in the summary
  line and `--json` (`slow`, `slow_trough`).
- Before flagging, `plan_segments` borrows **take footage** across
  the shared boundary from a neighbour with surplus above the
  floor: a slow syllable eats into the following dead span, a
  slow gap eats into the previous syllable's tail. Song times and
  every syllable onset stay put; the lender never drops under the
  floor (no new slow segment created); policy column shows
  `+slow-borrow` / `+slow-lent`. Example: 30% syllable + 120% gap
  → 40% / 110%, onsets unmoved.
- What cannot borrow — intra-word syllable, no surplus neighbour —
  stays flagged. That flag is the honest signal to replan, pick
  another take, or cut away to an action take for that span; the
  renderer still gives it SLERM frames so it at least moves
  smoothly while it plays slow.
- `syllable_sync.py` threads the floor through: planner, syl_warp
  `--slow-floor`, renderer `--slow-pct`. Floor 0 disables
  planner flag/borrow; renderer SLERM stays (smoothness is not
  optional just because tempo flagging is off).

## Rules that did not change

No jump cuts. No fades/ghosts/blends. Gap dead time is still
time-morphed upstream. SLERM synthesis is between adjacent real
frames on the source timeline only and never repairs a planner
discontinuity. A flagged SLOW segment rendered smooth is still
slow — say so; do not claim the tempo was fixed.
