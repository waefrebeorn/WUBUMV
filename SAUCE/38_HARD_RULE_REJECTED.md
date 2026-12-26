# 38 — HARD RULE: not synced proper = REJECTED

User, 2026-12-25, verbatim:

> ok / hard rule / if its not synced proper / ITS REJECTED /
> again you squished footage and did not match its phenome timing
> to the song / I SAID PER SYLLABLE / I MEAN IT

## What was wrong

Scenes shipped as PASS with mouth verification INCONCLUSIVE, and
the warp anchored only syllable onsets — inside a syllable the
footage was squished by one ratio, phoneme timing unmatched.
MV-22 whole-video: 7 PASS, every one mouth INCONCLUSIVE. That
loophole is closed in code, not in promises.

## The rule

A singing scene is substituted into a music video ONLY if sync is
measured proper. Anything else is **REJECTED**: named REJECTED in
the all-scene table, kept at master timing in the assembly, render
written as `.REJECTED.mp4` for inspection only, never substituted.
`assemble_mv.py` refuses `.REJECTED.` clips outright.

## Phoneme timing (per syllable means it)

- MMS_FA forced alignment (36) gives a span per character on BOTH
  the song side and the take side.
- Characters group into phoneme units (`tools/c11/phoneme.py`:
  digraphs ch/sh/th/ph/ng/ck/qu/wh, vowel teams, r-controlled
  vowels, silent final e, doubled consonants). Each phoneme
  inherits the aligned span of its own letters — timing is never
  invented, only grouped.
- Anchors at every syllable onset AND every syllable nucleus
  (first vowel phoneme, the mouth-open point), so the time-morph
  warp follows phoneme timing inside the syllable.
- Every phoneme onset is measured after the warp: take phoneme
  onset pushed through the framemap vs the same phoneme's song
  onset (`phonemes.csv`, per-phoneme table in `error_table.md`).

## Hard gate thresholds (`phoneme.hard_gate`, default ON)

PASS requires ALL of:

| check | threshold |
|---|---|
| BAD-SYLLABLE / BAD-GAP segments | zero (easing peak >300% counts) |
| word alignment heard both sides | >= 80% |
| mouth verification | CONCLUSIVE: corr >= 0.30, after-lag within 2 frames, windowed scan not confidently disagreeing |
| mouth-peak error after warp | >= 70% of syllables have a peak; median \|err\| <= 80ms; <= 25% of syllables > 120ms |
| phoneme error after warp | median \|err\| <= 60ms; p90 <= 120ms |
| nucleus (vowel) phoneme error | worst <= 150ms |

**INCONCLUSIVE = unproven = REJECTED.** No phoneme measurement
(legacy `--aligner whisper`) can never pass. `--allow-unverified`
(syllable_sync) and `--no-strict` (fix_whole_mv) are explicit
legacy escape hatches for comparison runs; never ship an MV from
them. `fix_whole_mv.py` strict is the DEFAULT: exit 4 if any
singing scene is REJECTED/NO-MEDIA. Cached PASSes from before
this rule are invalid — resume cache requires `HARD-GATE PASS`
in the scene log.

## Consequences, stated plainly

Most existing scenes will REJECT: generated mouths often do not
match their own singing phoneme-by-phoneme, and ROI mouth motion
is often inconclusive. That is the rule working. A rejected scene
needs a better take (alternate take retry is automatic), a better
mouth signal (face crop / SyncNet-class verifier), or it stays at
master timing named REJECTED. It never gets squished in and
called synced.

## MV-22 proof run

Run 2026-12-25, every singing scene re-run under the gate
(alternate takes retried): **25 scenes, 22 singing, PASS 0,
REJECTED 22, INSTRUMENTAL 3. Zero scenes substituted** — the
delivered full MV is master timing throughout, named as such.
The 7 pre-rule PASSes (S01/S03/S06/S09/S10/S13/S16) all REJECT:
mouth INCONCLUSIVE on most, and nucleus anchors exposed BAD
segments the syllable-only warp hid (S09 0/0 -> 2/0, S06 0/0 ->
1/0 with worst nucleus 492ms, S13 nucleus 320ms). Phoneme
median error is small (1-18ms, anchored nuclei) but p90 tails
run 20-313ms and mouth-peak medians 48-320ms with coverage
17-100% — not synced proper, so rejected. Full per-scene
phoneme numbers: `MV-22_ALL_SCENES_TABLE_hard-rule.md` next to
the render. Next work is better takes / face-crop mouth signal /
vocal-stem FA — never loosening this gate to make scenes pass.


## Update 2026-12-26 (SAUCE/39)

Gate evidence corrected: take audio is lip-synced to its video, so the take-audio FA splice map is the sync measurement. Mouth ROI inconclusive no longer rejects a proven per-phoneme splice; conclusive mouth disagreement still rejects. Thresholds unchanged. See [39_SPLICE_MAP.md](39_SPLICE_MAP.md).
