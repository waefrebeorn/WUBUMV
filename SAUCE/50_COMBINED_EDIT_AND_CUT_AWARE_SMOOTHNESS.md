# 50 — Combined sync editing + cut-aware smoothness

Measured 2026-12-29/30, MV-6 lemons slopswap v6→v7
(32 sub-beats, PASS 27/32 → 29/32). Gate never loosened.

## Rejects can be fixed by creative cuts, honestly

A reject is often one word: 11b nucleus 193ms was only
"toxins", 16 nucleus 153ms only "lemonade". Alternate takes
of the same line usually said that word cleanly. Combined
sync editing: splice warped takes at a WORD boundary (angle
cut, never inside a word/phoneme), each segment from a take
whose own ASR proves it said those words. Recompute gate
stats from the chosen segments' phoneme_errors rows.

- 11b: v6 take to "of", v4 take "toxins" (nuc 60ms) →
  combined med 0 / p90 33 / nucleus 60, align 100% PASS.
- 16: v5 take to "some", v4 take "lemonade" (nuc 107ms) →
  med 8 / p90 81 / nucleus 83 PASS. "f***ing" was mouthed
  by no take; align stays 88% as measured, named in table.
- 11c: "toxins" nucleus 167ms in the best alternate too →
  combined still REJECTED. Combined editing cannot invent
  a clean nucleus no take has.
- 5a/13a stand-in spans (SAUCE/49): combined angle cut for
  the clean word ("lemons" from v4) + labelled plate
  COVERAGE over the stand-in span. Still REJECTED, never
  PASS: mouth never shown saying wrong words there.

Rule: verify word presence in take ASR before splicing.
Forced-alignment error alone is not proof — FA happily
aligns the true transcript onto stand-in audio with small
errors. ASR word list is the evidence.

## Pops at deliberate cuts are editing, not stutter

v6 pop_frac 0.0124 (45 pops) — nearly every pop sat exactly
on a sub-beat slot boundary or coverage in/out: intentional
angle cuts. The gate counted editing as stutter and hid the
real in-take pops. Fix in code: `stutter_metrics.py
--exclude-times t1,t2,...` declares deliberate cut times;
pops there are excluded, in-take pops still count, repeat/
freeze measured everywhere else. Report BOTH raw and
cut-aware numbers; exclusion list comes from the assembly
rows (slot bounds, coverage in/out, combined-cut times),
never hand-picked to hide a pop.

## Dead-time fill: real footage, not edge freeze

v6 gap fill stretched a 0.5s edge; short beats in long
slots froze (beat 12 post-fill repeat run 21 frames).
v7 fill: raw take head/tail footage at natural speed,
time-morph stretch max 2.5x with minterpolate, slow push +
lamp flicker on fill/coverage so static plates still move,
plate only for the remainder. Outro same, no freeze stretch.
Repeat_frac fell 0.069 → ~0.05; dark static lamp-room
content legitimately repeats more than singing MV footage,
so smoothness can still FAIL honestly — report it, don't
tune the gate to the content.

## Tests

test_stutter_metrics.py: cut-exclusion known-answer (pop at
declared cut excluded, undeclared pop still counts).
