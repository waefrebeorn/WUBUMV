# 39 — SPLICE MAP: take audio FA is the video timing

User correction, 2026-12-26:

> NOT mouth. ASR/forced-alignment of TAKE AUDIO — take audio is
> lip-synced to its video, that is the time splice. Per-syllable/
> phoneme timing from take audio FA matched to song audio FA,
> every syllable anchor, not sentence edges. That is the splice map.

## What was wrong

The splice existed (MMS_FA both sides, SAUCE/36) but two things
ignored it:

1. Anchors stopped at syllable onset + nucleus. Interior phonemes
   (codas) rode one squish ratio and their error was only measured,
   never anchored.
2. The hard gate (SAUCE/38) demanded conclusive generic-ROI mouth
   motion. ROI frame-diff with a guessed box is not mouth aperture;
   on MV-22 it was INCONCLUSIVE on nearly every scene, so proven
   splices REJECTED, zero scenes substituted, and the delivered MV
   stayed phrase-level warp — per-syllable timing ignored for
   sentence edges, exactly the complaint.

## The splice map (code)

- `syllable_sync.py --aligner fa`: transcript force-aligned to
  TAKE audio and to SONG audio (MMS_FA CTC, 20ms frames).
- Anchors: every syllable onset AND every interior phoneme onset
  with >40ms spacing on both sides (take phoneme onset -> song
  phoneme onset). Degenerate 1-frame phonemes are not anchored;
  their error is still measured.
- Gaps/breaths: time-morph only (SAUCE/25), unchanged.
- Gate (`phoneme.hard_gate`, thresholds unchanged): PASS requires
  zero BAD-SYLLABLE/BAD-GAP, alignment >=80%, phoneme error after
  warp median <=60ms / p90 <=120ms, worst nucleus <=150ms.
  Mouth ROI is advisory: INCONCLUSIVE does not reject a proven
  splice; conclusive mouth disagreement (corr >=0.3 with after-lag
  off, confident windowed scan on a conclusive signal, or
  conclusive mouth-peak errors over threshold) falsifies the take
  A/V premise for that take and REJECTS. Not synced proper is
  still REJECTED, never substituted (SAUCE/38 stands).

## Proof

MV-22 S09 (previously REJECTED): 10 syllables, 26 anchors,
BAD 0/0, phoneme median |err| 1ms, p90 86ms, nucleus max 7ms —
HARD-GATE PASS. The generic-ROI mouth scan that used to reject it
scored corr 0.15 (inconclusive signal, confident-looking offset):
a wrong box measuring head motion, not evidence against the splice.

Whole-video MV-22 results: see ALL_SCENES_TABLE from
`fix_whole_mv.py` (every singing scene, PASS/REJECTED named).
