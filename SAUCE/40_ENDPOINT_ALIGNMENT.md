# 40 — ENDPOINT ALIGNMENT: beginning AND end of every phoneme

User, 2026-12-26: "beginning and end of phenome alignment.
ENDPOINT ALINGMENT"

## What was wrong

The splice map (SAUCE/39) anchored phoneme ONSETS only. A
phoneme's duration then rode the squish ratio between its onset
anchor and the next onset anchor: a vowel held too long in the
take, a coda released early — invisible until the next onset,
and the hard gate only measured onset error, so duration error
never rejected anything.

## The rule (code)

- Anchors at BOTH endpoints of EVERY phoneme:
  take phoneme start -> song phoneme start AND
  take phoneme end -> song phoneme end
  (`syllable_sync.py`, FA mode; phoneme spans from
  `phoneme.phoneme_spans` over MMS_FA character spans, both sides).
- Where a phoneme end is contiguous with the next phoneme onset,
  that onset anchor already is the end anchor (40ms spacing guard
  dedups). Where CTC blanks, sustain, or word-final release
  separate end from next onset, the end gets its own anchor.
- Nucleus (vowel) ends and word-final phoneme ends are mandatory:
  never dropped, BAD there REJECTS the scene. Other endpoints
  drop only if their segment speed leaves the safe band.
- Warp is piecewise-linear between endpoint anchors
  (`syl_warp --linear`), so each phoneme duration maps exactly
  with no cubic speed spike inside a phoneme.
- Hard gate thresholds UNCHANGED (SAUCE/38), evidence completed:
  BOTH endpoint errors after warp feed the phoneme median/p90
  and nucleus-max checks (`phonemes.csv` carries start and end
  error per phoneme). Not synced proper is still REJECTED,
  never substituted.

## Proof

MV-22 whole video, every singing scene re-run under endpoint
alignment: see ALL_SCENES_TABLE from `fix_whole_mv.py`.
