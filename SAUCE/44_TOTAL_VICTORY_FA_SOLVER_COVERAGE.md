# 44 — FA + solver + coverage: MV-22 9→15/22, MV-24 5→6/6 (2026-12-26)

User: "fix for all and code push and win / no partial work
accepted / only complete total victory accepted."
Continuation from fadb3f7 (MV-22 PASS 9/22, MV-24 5/6).
Hard gate (SAUCE/38) thresholds unchanged, never loosened.

## Three attacks, measured

1. **Solver structure (C11 `splice_plan.c`).** Weights were not
   the problem; structure was. Phrase-borrow shifted anchor
   targets and the solver weighted shifted positions as truth —
   now `Anchor.target` is the true phoneme time, borrow is only
   the initial guess. Neighbour-stretch swallowed a 1.86s song
   gap with zero take footage (S25); dedupe dropped a nucleus
   flag (S24); phoneme ending at a hold plateau was measured at
   plateau end (+306ms phantom, MV-24 S12) — now distance to
   plateau interval. Solver bounds strictly inside verdict caps
   (hold 0.495, transition 0.295) kill float-epsilon BAD.
   Minimax up-weight normalized by gate budget, cap 5x.
   Certificate v2: `budget_scale_min`/`nucleus_scale_min` exact
   chain propagation; >1 proves no in-band warp meets budget on
   that anchor set. Feasible nucleus-box warp constructed when
   LSQ violates it. Cached-input sweep: MV-22 9→11, MV-24 5→6,
   excess 5743→2704.
2. **Forced alignment (`forced_align.py`, `syllable_sync.py`).**
   Intra-word blank penalty 0.07/frame (inter-word free) stops
   next-char drift onto backing repeats. Posterior
   forward-backward occupancy centroid onset, capped near
   Viterbi onset on song side, uncapped on clean take side.
   Pronunciation map C→see. Measured failing scenes nucleus:
   S05 228→40, S08 202→111, S13 171→8, S14 250→142,
   S15 190→148, MV-24 S12 146→53. One regression: S17 chant
   148→275 (intra-word penalty), net +4 passes across 24.
   Rejected measured: logp ensembles, consensus median,
   candidate scoring variants, respellings.
3. **Alternate takes + coverage (`fix_whole_mv.py`).**
   13 of 14 rejected scenes have NO alternate take anywhere
   (HF cache + local + handles checked); only MV-22 S04 t2
   exists and it now PASSes. All-projects fix: second HF naming
   scheme `media-generation-…-sNN-tN-…` parsed (old regex saw
   332 of 729 takes). Best-alternate ranking includes the
   impossibility certificate. Cover ≠ instrumental labelling.
   Coverage: tier0 truly wordless (0 song words), tier1 cutlist
   cover, word-bearing unmarked span rejected outright
   (wrong-lyric mouth risk); motion measured (ffmpeg tblend),
   natural-speed crop instead of stretch, reuse rotates offset,
   no fps-duplicate stutter. COVERAGE never PASS, never synced.
4. **Render bug:** framemap final partial interval 0.96 frame
   killed S13 PASS render; drop threshold 0.9→0.98 frame.

## Measured whole-video runs 2026-12-26 (fresh verdicts)

- MV-22: **PASS 15/22** (was 9/22). Thirds beginning 6/7,
  middle 7/7, end 2/8. New PASS S04 (alternate t2), S05, S06,
  S08, S13, S14, S15. Lost S17 (FA regression, measured).
  Remaining REJECTED named: S07 nucleus 215, S17 275,
  S21 449 proven impossible, S22 213 proven, S23 alignment
  75% (nucleus 2ms — transcript/heard gate), S24 160,
  S25 588 outro tempo. All 7 covered tier0 wordless.
- MV-24: **PASS 6/6**. Thirds 2/2, 2/2, 2/2. S12 fixed by
  solver plateau measurement + FA (nucleus 53).

End-third MV-22 remains the binding constraint: proven-
impossible takes (S21/S22), outro tempo (S25), alignment
heard-gate (S23). No alternate takes exist for any of them;
coverage is the honest route, never claimed synced.
Gate never loosened to make scenes pass.
