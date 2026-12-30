# 51 — Syllable overlap matrix: director cuts from every take

Measured 2026-12-30, MV-6 lemons slopswap v10. Operator:
"go through the reject takes and find just the good parts by
doing a syllable per syllable overlap matrix of how each take
even reject takes actually green checkmarks... choose from to
create different video motion and be like a director."

## The matrix

`tools/c11/overlap_matrix.py --takes 'work/lipsync_h3*/sub*'`
reads every gated take dir's `phoneme_errors.csv` (87 takes,
all rounds, rejects included) and lines them up syllable by
syllable against canonical song syllables.

- Green syllable ✅: every phoneme beginning AND endpoint
  error within gate budget — nucleus ≤150ms, other ≤120ms.
  Same budgets as the hard gate; gate never loosens.
- Absent ·: the take never said that word. Proof is the
  take's own ASR + gate align_frac, same criterion as
  STANDIN-MISMATCH (SAUCE/49): ASR covering <80% of the
  transcript = stand-in line, only matching-block words
  were said. FA phoneme errors alone are NOT proof — a
  stand-in take scores green on words it never spoke
  (measured: 5a stand-in 16/16 green by errors, said 3 words).
- Director pick: DP over syllables, cost = worst error
  fraction + switch penalty (1.5) + red penalty + nucleus
  >150ms gate-kill penalty. Cuts only at syllable
  boundaries. Syllables said by no take = COVERAGE.
- Combined verdict recomputed from picked phonemes with
  gate-equivalent stats (pooled beginning+endpoint p90
  ≤120, nucleus ≤150, no coverage syllables).

## What it found (lemons, 32 sub-beats)

PASS 29/32, thirds 10/11 · 11/11 · 8/10 — same count as
v9, but spans are now the best green parts of every take:
6a, 11b, 14a director-spliced mid-take; bad syllables of
good takes replaced from rejects. Still REJECTED, honestly:

- 5a/13a: middle/tail words said by NO take (stand-in
  prompts, SAUCE/49) → single best take + labelled lemon
  picture COVERAGE over the unsaid span. Micro-cutting
  every green syllable there was 7–9 spans = pop city;
  director means knowing when not to cut.
- 11c: "toxins" nucleus 167ms best of 11 takes → REJECTED
  + B-roll coverage over toxins. Matrix proves no take
  has it; only a new take can fix it.

## Filler is pictures, not lamp pans

Operator: cuts to the lamp / jitter face zooms make no
sense; cut to lemons and Sell Lemons Roblox references.
Dead-time fill, coverage and outro = lemon/game pictures
with slow Ken Burns pan. Mouth footage only where it is
actually synced; pictures where it is not. Smoothness
repeat_frac is partly dark static content — pictures with
real detail measure and look better than a dark lamp room.
