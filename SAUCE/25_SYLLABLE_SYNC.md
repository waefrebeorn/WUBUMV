# Per-syllable lip-sync pipeline (2026-12-24)

User verdict that forced this: envelope-correlation retimes delivered
as "lip-synced" were not; "if you actually did it per syllable across
the entire way, it would be right." Correct. A global lag/drift number
cannot sync syllables, and after-numbers computed from the same anchors
used to warp are circular. The fix is a reusable tool any agent walking
into this repo can run, not a one-off model effort.

## The tool: tools/c11/syllable_sync.py

```
python3 -m venv venv && venv/bin/pip install faster-whisper pillow
venv/bin/python tools/c11/syllable_sync.py \
  --take take.mp4 --master master.mp4 \
  --song-start 82.54 --song-end 88.72 \
  --song-words projects/MV-24_the-jelqer/SONG_WORDS.json \
  --mouth-roi 0.12,0.08,0.30,0.28 --mouth-roi-end 0.12,0.25,0.30,0.48 \
  --out-dir work/s11 --render out.mp4
```

Steps, in order:
1. Word timings BOTH sides: song segment (master audio ASR, or the
   project's SONG_WORDS.json) and the take's own sung audio (ASR).
   Whisper word times are approximate; never present them as exact.
2. Words aligned take<->song by sequence DP. Mismatches printed,
   never silently paired. Alignment <80% = refuse (exit 4).
3. Every word split into syllables (vowel groups; silent-e incl. -es;
   horses keeps both). Intra-word onsets refined against the audio
   envelope within ±60ms of the proportional guess only — wider
   refinement chases the beat in the full mix (measured: "victims"
   onset dragged 100ms early, 620% BAD-SYLLABLE).
4. One anchor per syllable -> syl_warp monotone-cubic framemap.
   Per-syllable speed outside 25-300% = BAD-SYLLABLE, refuse.
5. render_retime.py renders warped take + master audio.
6. Independent verification: mouth-motion series from take frames
   (ROI from a viewed contact sheet; --mouth-roi-end if camera moves).
   Mouth data never builds anchors, so the check is not circular.
   Reports per-syllable mouth-peak error before/after AND mouth vs
   song-envelope correlation lag scan. If correlation <0.3 the tool
   prints INCONCLUSIVE and forbids claiming measured lip-sync.

Outputs: take_words.json, song_words.json, syllables.csv, anchors.csv,
framemap.csv, mouth_series.csv, error_table.md, contact.jpg (+render).

## Proof run: MV-24 S11 (82.54-88.72, "He looks for victims...")

- Take ASR 20/20 words exact vs song, 22 syllables anchored.
- Warp speeds 25.2-284%, 0 BAD-SYLLABLE, 3 easing warns (of, he, fight).
  Take sang slower with a pause before second "He" (take 3.58-4.08);
  that syllable compresses to 27% — real, disclosed, inside band.
- Rendered 6.21s clip, contact sheet viewed: singing to camera
  throughout.
- Independent mouth verification INCONCLUSIVE on this scene: mouth/
  envelope correlation 0.19 before, 0.23 after; nearest-peak median
  |err| 78ms before, 92ms after. Face is small, dark, bearded;
  ROI frame-diff measures head/camera motion, not mouth openness.
  MediaPipe face landmarks would fix this but need libEGL, absent on
  this shard. Do not claim measured sync for this clip; eye/ear decides.

## Rules for whoever runs this next

- Singing gate first (SAUCE/24): lips/SINGING slots only, known span.
- State plainly whether anchors are per-syllable or word-level; never
  upgrade an estimate to a measurement.
- INCONCLUSIVE verification = say so in the delivery message.
- Research basis (Keenable 2026-12-24): forced alignment (WhisperX/
  MFA) is the standard for word/phone times, Whisper's own timestamps
  run ~150ms off; SyncNet-style mouth/audio agreement is the lip-sync
  evaluation standard, envelope-only is not evidence.
- Tests: tools/c11/test_syllable_sync.py (in `make test`).
