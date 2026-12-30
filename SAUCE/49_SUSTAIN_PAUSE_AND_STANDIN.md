# 49 — One-sided pause is dead time; stand-in lines cannot pass

Measured 2026-12-29/30 on the MV-6 lemons slopswap (H3 takes,
32 sub-beats, PASS 26/32). Two rejects looked like take
quality and were not. Gate unchanged throughout.

## 2a nucleus 489ms "solver wall" — fake nucleus from sustain merge

Line: "No. First you roll out a multimedia campaign."
Song pauses 1.32s after "No."; take pauses 1.02s. The sustain
merge (vowel-final short word, gap <=1.25s, built for held
chorus vowels like MV-22 "I") fired on the take side only and
stretched the take nucleus across the pause: fake 1.04s take
vowel vs 0.08s song vowel. No in-band warp can place that
endpoint; nucleus err stuck at 489ms on every reroll,
budget_scale_min 3.85 — solver was innocent, input was fake.

Fix, in code both places (keep in sync):
`syllable_sync.merge_sustain_ends` and `splice_plan.c` sustain
merge. Long-gap (0.30-1.25s) merge only when BOTH sides pause
long at the same boundary (held vowel both sides). One-sided
long pause is dead time: nucleus end stays at the FA end and
the pause becomes a gap anchor — dead time to dead time.
Short gap (<0.30s) merge unchanged. Gaps are precomputed
before mutating either side, or merging one side erases the
other side's evidence (caught by the new unit test).

Same 2a take after fix: **PASS, nucleus_max 80ms** (was
489ms), phoneme median 0ms, p90 47ms, BAD 0/0.

Rule: a nucleus endpoint inside a pause is pause placement,
not phoneme timing. Never anchor it as a held vowel unless
both sides hold.

## 5a/13a alignment rejects — prompted stand-in, not bad takes

5a was prompted with a clean stand-in dropping "that say she
won't have sex with you"; 13a prompted "look different" for
"look just a little more like tits". Take audio says the
stand-in words; force-aligning the true transcript onto it
scores ~0 on the stand-in span and the scene rejects as
generic "alignment 62%/53% < 80%" — on every reroll of the
same prompt, forever. The prompt is the defect, not the take.

Fix, in code: `syllable_sync.standin_mismatch` compares take
ASR text to the transcript before FA. Coverage <80% prints
`STANDIN-MISMATCH` with the exact missing song span(s), writes
`standin.json`, and the hard-gate reason names it:
"prompt exact line or split stand-in span; same-prompt
rerolls cannot pass". Advisory diagnosis only — gate
thresholds unchanged, stand-in span never counted as synced
(mouth says different words there by construction).

Rule for generation: prompt the exact line. If moderation
blocks it, split so the blocked phrase is its own sub-beat
and cover that span honestly (labelled coverage, never PASS)
or use another free model for that span. Never burn rerolls
expecting a stand-in prompt to pass alignment.

## Tests

`test_syllable_sync.py`: asymmetric pause not merged, held
vowel both sides still merged, 5a-shaped stand-in detected,
exact line not flagged. `test_splice_plan.py`: 2a-shaped
fixture nucleus_max <=150ms. Full `make test` TESTS-OK.
