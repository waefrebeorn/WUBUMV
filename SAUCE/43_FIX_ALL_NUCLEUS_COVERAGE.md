# 43 — Fix-all: nucleus weighting, mouth evidence, coverage (2026-12-26)

User: "CODE FIX SO ITS FIX ALL FOR ALL. PARTIAL IS UNACCEPTABLE."
Continuation from 808f488 (MV-22 PASS 7/22, MV-24 3/6).
Hard gate (SAUCE/38) thresholds unchanged, never loosened.

## Diagnosed programmatically, fixed in code

1. **Solver sacrificed the gate anchor.** `splice_plan.c` IRLS
   down-weighted shifted anchors, so one nucleus absorbed
   240-660ms while phoneme p90 stayed 0 — and the gate is MAX
   nucleus. Now: nucleus anchors carry 20x base weight (anchor
   struct carries the nucleus flag), gentle minimax up-weighting
   by squared shift (swept on cached MV-22/MV-24 splice inputs;
   stronger minimax overshoots and regresses PASS scenes).
   Word-final nucleus endpoints are anchored (they relied on the
   gap anchor, which borrow can shift/omit); tiny-take transition
   segments get transition bounds, not syllable speed band.
2. **Mouth "conclusive" was noise.** Generic-ROI motion
   correlating 0.30-0.45 with the music envelope at the +-500ms
   scan boundary, window IQR 375-583ms, rejected phoneme-perfect
   scenes (MV-24 S19 median 0 / p90 3 / nucleus 10ms). User law:
   take-audio ASR is the splice. Mouth now falsifies only when
   strong AND consistent: corr>=0.45, lag inside scan range,
   scan confidence>=0.25, per-window IQR<=250ms — the signature
   of a real constant take A/V offset.
3. **FA candidate selection.** Song mix/center/MDX candidates now
   report heard-words + collapsed nuclei; selection is
   align-gate-aware (among >=80%-heard candidates, median score
   wins; heard count leads only when none reach 80%).
   Lexicographic heard-first picked center p=0.057 over MDX
   p=0.261 (MV-24 S11 PASS->REJECTED, caught and fixed).
   Take-side FA now gets ASR word windows (sequence-aligned to
   sheet transcript), same law as song side.
4. **Impossibility certificate.** C11 solver propagates feasible
   anchor intervals from speed-band bounds + fixed scene ends;
   `gate.json nucleus_min_possible_ms` = minimum nucleus error
   ANY in-band warp can achieve on that take. >150ms = take
   proven impossible, measured, in the all-scene table.
5. **Alternate/coverage route.** Best alternate take chosen by
   nucleus+p90 gate error (not BAD count). `--coverage` covers
   REJECTED singing scenes with nearest instrumental master span
   time-morphed to scene duration, labelled COVERAGE in table —
   never PASS, never claimed synced, no wrong-lyric mouth.

## Measured whole-video runs 2026-12-26

- MV-22: **PASS 9/22** (was 7/22). Thirds beginning 2/7,
  middle 4/7, end 3/8. New PASS S10 (mouth fix + alternate
  take), S17. Proven impossible (certificate >150ms): S06 240,
  S21 602, S22 213, S23 600 — coverage route. Remaining
  REJECTED measured: S04 nucleus 176/p90 130, S05 296, S07 374,
  S08 263, S13 180, S14 281, S15 334, S24 259, S25 933.
- MV-24: **PASS 5/6** (was 3/6). Thirds 2/2, 1/2, 2/2.
  S19/S22 PASS on mouth-evidence fix, S11 PASS restored.
  Only S12 REJECTED (nucleus 282, BAD-GAP, take pause 1.04s vs
  song gap 0.08s) — coverage route, no alternate take exists.

Whole-video sync NOT claimed: 13/22 MV-22 scenes still REJECTED
measured. Every rejected scene is named with its numbers,
certificate where proven, and coverage/alternate route in code.
Gate never loosened to make scenes pass.
