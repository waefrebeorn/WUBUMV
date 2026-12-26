# 42 — Constrained warp solver + lyric sheet transcript (2026-12-26)

User: "CODE FIX SO ITS FIX ALL FOR ALL. PARTIAL IS UNACCEPTABLE."
Beginning good, middle/end bad = homework first paragraph only.
Hard gate (SAUCE/38) unchanged, never loosened.

## Root causes measured (MV-22, 22 singing scenes)

1. **Exact endpoint interpolation creates speed spikes.** Anchoring
   every phoneme beginning AND endpoint (SAUCE/40) and interpolating
   exactly makes tiny phonemes BAD by construction: 20ms FA frame
   vs 80ms song = 400% segment, even when a warp exists that is
   in-band everywhere AND within the phoneme error budget.
   BAD counts were 2–21 per scene; phoneme median error was 0ms.
2. **FA transcript was ASR text, not the lyric sheet.** Sheet text
   is authority, ASR is timing (CUTLIST law) — code did the
   opposite. 14/22 scenes anchored phonemes of words nobody sang
   (`panning` for penne, `and for the old mouse` for "Penne for
   the older mouths", phantom 4th/5th `yeah`, S21 whole line
   missing). Same wrong transcript forced onto the take side.
3. **ASR prior windows are blobs.** Contiguous Whisper spans,
   held notes inflate them (`love` 3.98s, `I` 2.0s); soft window
   prior + 2s context pad let first/last words land in
   neighbouring scenes (22 word spans outside their window).

## Fixes in code, for everybody

- **`tools/c11/splice_plan.c` constrained warp solver** (C11,
  deterministic ADMM + tridiagonal solve, IRLS robust rounds):
  minimize weighted squared anchor shift subject to per-segment
  speed-band constraints (syllable 25–300%, gap secant ≤240% =
  300% plateau peak, hold ≤0.5s). Redistributes dead time /
  duration mismatch across the WHOLE scene — phrase borrow is
  the special case. Every phoneme beginning+endpoint still
  anchored; shifts are phoneme error, gate-measured. IRLS makes
  one impossible phoneme absorb its own error instead of smearing
  shift across the scene. Infeasible scenes keep residual BAD
  segments. Band-edge epsilon: exactly 300.0%/25.0% is in band.
  Result on cached MV-22 splice inputs: BAD segments 0 in 21/22
  scenes (was 2–21 per scene); splice-level PASS 5/22 (was 1/22),
  thirds beginning 1/7 · middle 2/7 · end 2/8 before sheet fix.
- **Lyric sheet transcript** (`syllable_sync.py --lyrics
  LYRIC_TIMELINE.md --lyric-lines L24-L26`, wired in
  `fix_whole_mv.py` from the cutlist line range): transcript =
  sheet words exact. ASR words sequence-aligned to sheet words
  for prior windows only; unmatched ASR dropped, unmatched sheet
  words interpolated in their line span, >1.2s ASR windows
  replaced by syllable-proportional split, duplicate/missing
  line spans split by syllable count.
- **Hard scene bounds in the trellis** (`forced_align.py
  allowed_range`): context pad is emission context only; stated
  words may not land in neighbouring scenes.

## Honest limits

Remaining rejections are measured take/song mismatches: held
vowels in song vs short in take, take pauses vs no song gap
(and vice versa), alignment <80% on buried chorus. Those reject
named at master timing — never substituted, gate never loosened.
Sync is claimed only on whole-video gate PASS + user verdict.
