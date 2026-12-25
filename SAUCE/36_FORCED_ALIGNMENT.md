# 36 — True forced alignment anchors (2026-12-25)

User verdict: "per syllable per word sync was not done, i can tell
you cheat." Correct. Whisper word times (~100-150ms class, silence-
bleed) + proportional syllable guesses nudged by envelope rise is
not per-syllable sync, no matter how the segment table reads.

## What replaced it

`tools/c11/forced_align.py` + `syllable_sync.py --aligner fa`
(now the DEFAULT; `--aligner whisper` is legacy, do not ship):

- Known transcript (SONG_WORDS text, or Whisper song ASR *text only*)
  force-aligned to BOTH audios with MMS_FA (wav2vec2 CTC,
  MahmoudAshraf/mms-300m-1130-forced-aligner, ONNX int8 via
  onnxruntime, CPU, ~2.5s inference per 5.6s clip on this shard).
- Own CTC Viterbi trellis in numpy (blank-interleaved states,
  skip rule for repeated chars) — no torch needed.
- Every character gets an aligned frame span (20ms frames). Word
  span = first..last char; **syllable onset = start frame of its
  first aligned character**. Measured, not guessed.
- Whisper's remaining jobs: transcript text when no SONG_WORDS,
  and locating the take rendition span to crop before FA. Its
  word *times* anchor nothing.
- Per-word FA score (mean char prob) printed both sides; alignment
  quality = words heard (min-side score >= 0.02) on both sides.
  A word sung wrong/absent scores near zero instead of anchoring
  silently.
- CTC word ends are peaky (vowel sustain excluded): ends extend
  into inter-word gaps <0.30s and final word toward span end,
  else final syllables compress absurdly (MV-22 S03 "it" 450%).
  Real breath gaps keep the FA end; gap time-morph law unchanged.

Model is link-depot only (CC-BY-NC-4.0, 317MB int8, gitignored):
download commands in forced_align.py docstring; default location
~/workspace/models/mms-fa, override --fa-model / $WUBU_MMS_FA_DIR.
Research (Keenable): torchaudio CTC forced-alignment tutorial is
the reference algorithm; MMS_FA ~16ms median on songs (SAUCE/35).

## Proof: MV-22 (worst desync MV), 4 previously-fixed scenes

Greedy decode sanity: take S09 "withthesasandmeetbalsyeyeye" —
model hears the take cleanly. Song side is full mix, scores lower
(median word p: S03 0.26, S06 0.49, S08 0.056, S09 0.11) but
onsets move hundreds of ms vs Whisper bleed (S09 "with": Whisper
51.76 scene-start bleed, FA 52.58; S03 "I": Whisper 14.72, FA 16.46).

- S03 14.72-19.72: 9 syllables, BAD 0/0, exit 0 (after sustain fix)
- S06 31.24-41.68: 24 syllables, BAD 0/0, exit 0
- S09 51.76-57.32: 10 syllables, BAD 0/0, exit 0; windowed
  mouth scan AFTER +42ms best / 0ms per-window median
  (was -250ms best under Whisper anchors, wrong ROI aside)
- S08 47.02-51.76: REFUSED honestly — take has ~1s dead between
  phrases, song does not (BAD-GAP 386%/367%); master span stays
  in the full MV. Song-side FA scores very low there.

Full MV re-rendered with FA clips substituted (S03/S06/S09),
master audio unbroken, 48fps smooth assembly.

## Honest limits

- Mouth verification still INCONCLUSIVE (ROI frame-diff, corr<0.3)
  on every scene; mouth-peak median |err| after warp 60-179ms
  across scenes, coarse nearest-peak metric. FA anchors are exact
  by construction against the *audio*; whether the generated
  mouth matches its own singing phoneme-by-phoneme is not proven
  by this and eye/ear on the render decides.
- Song side aligns against full mix, not a vocal stem; scores
  show where that is weak (S08). Vocal-stem separation before FA
  is the next improvement, not more warp.
- Syllable onset = first character (consonant) frame; mouth
  opening peaks at the vowel. If eye/ear says systematically
  early/late, anchor at first vowel char is a one-line change
  to test — measure, don't vibe.
