# Per-syllable lip-sync pipeline (2026-12-24)

User verdict that forced this: envelope-correlation retimes delivered
as "lip-synced" were not; "if you actually did it per syllable across
the entire way, it would be right." Correct. A global lag/drift number
cannot sync syllables, and after-numbers computed from the same anchors
used to warp are circular. The fix is a reusable tool any agent walking
into this repo can run, not a one-off model effort.

## The tool: tools/c11/syllable_sync.py

```
python3 -m venv venv && venv/bin/pip install faster-whisper==1.2.1 av==18.1.0 pillow
# av pinned <19: PyAV 19 removed av.open(metadata_errors=...), which
# faster-whisper 1.2.1 still passes — a fresh unpinned install fails
# at first decode (tools/lyrics/README.md; Keenable check 2026-12-24,
# github.com/SYSTRAN/faster-whisper/issues/1738).
venv/bin/python tools/c11/syllable_sync.py \
  --take take.mp4 --master master.mp4 \
  --song-start 82.54 --song-end 88.72 \
  --song-words projects/MV-24_the-jelqer/SONG_WORDS.json \
  --mouth-roi 0.12,0.08,0.30,0.28 --mouth-roi-end 0.12,0.25,0.30,0.48 \
  --out-dir work/s11 --render out.mp4
```

Steps, in order:
1. Word timings BOTH sides: canonical song words (search order:
   project-root SONG_WORDS.json, then work/analysis/SONG_WORDS.json,
   then stop and make them by forced alignment — segment ASR alone
   only screens, it hallucinates/drops words) and the take's own
   sung audio (ASR).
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
4b. Gap/breath segments: TIME MORPHING ONLY. User verdicts
   2026-12-24 in order: dead time in footage must serve dead time in
   music; trim-by-cut = "it had a jump cut noooo"; crossfade fix =
   "FADE EWWW / TIME MORPHING ONLY". So gaps are never cut, faded,
   ghosted, or frozen. Segments between words (plus lead-in/tail)
   classified syllable vs gap (either side >=0.12s = gap). Typed
   anchors (take,song,label,type): syllable|gap|hold|cut.
   syl_warp evaluates a gap as a plateau speed ramp through the
   whole take dead span: ease in at ~100% (edge), fast/slow plateau
   mid-gap (peak ~243% at the 200% secant cap; trough when
   stretching), ease back out. Analytic integral, take time
   continuous/monotone, every output frame a real take frame.
   Policies (planner, syllable_sync + syl_warp --lyrics):
   - direct: secant near natural, ramp ~flat
   - morph-fast / morph-slow: ramp carries the mismatch
   - morph-borrow: song gap too short for the 200% cap -> borrow
     song time from the previous syllable's tail (compress toward
     300% cap, keep >=80ms); syllable onsets NEVER move
   - hold: only when there is literally no dead footage; >0.5s =
     BAD-GAP. Legacy cut anchors parse but count BAD-GAP, strict
     refuses -- jump cuts are banned in code, not just in taste.
   Gap secant outside 25-200% = BAD-GAP, refuse (exit 4) same as
   BAD-SYLLABLE. Easing runs break at gap boundaries. Outputs add
   segments.csv + segment_table.md. render_retime.py never fades or
   ghosts: a framemap discontinuity (step beyond its own speed
   column) is reported as a planner bug and rendered as a jump.
   (2026-12-24 stutter verdict: nearest-frame picking repeated/
   dropped frames choppily, so the take is now motion-interpolated
   before mapping -- SAUCE/31. Smoothness only, law unchanged.)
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
- **HISTORY — superseded trim/fade attempts below (this bullet, the
  morph-rerun bullet under Rules, and the fade numbers): record of
  what the user rejected, NOT method. Current law is §4b above and
  the time-morph rerun: time-morph only, never trim-by-cut, fade,
  blend, ghost, or freeze.**
  Gap rerun (2026-12-24, MV-24_S11_gap-sync.mp4): that 0.50s take
  pause was then classified gap (song gap 0) and trimmed by cut --
  dead footage skipped, not smeared. Segment table: light 72%,
  light-end cut 0.500s skipped, he 27.3% (song holds "He" 0.88s vs
  take 0.24s -- a held syllable, not a gap), BAD-GAP 0, contact
  sheet viewed singing throughout. Mouth verification still
  INCONCLUSIVE (corr 0.19->0.25); eye/ear decides.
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

- **HISTORY (superseded, do not use):** Morph rerun (2026-12-24,
  MV-24_S11_gap-morph.mp4) -- SUPERSEDED by time-morph below, fade
  rejected: user verdict on
  gap-sync was "it had a jump cut noooo" -- correct, trim was a hard
  cut. Fix in render_retime.py for everybody: framemap discontinuities
  (take_s jump >2.5x local quartile delta) render as an 8-frame morph
  blend (smoothstep crossfade, pre-stream continued / post-stream
  started early at local speeds; --morph-frames N, 0 = hard cut).
  Keenable research: Morph Cut/frame interpolation is the standard
  talking-head jump-cut fix; dissolve ghosts, RIFE/optical-flow needs
  GPU this shard lacks, so blend is the CPU-feasible form. Measured on
  S11 cut (song 85.37s, +0.52s jump): cut-window max frame-diff
  14.05 hard -> 3.24 morph. Frames around former cut + contact sheet
  viewed: head position moves gradually, slight ghost mid-blend.

- Time-morph rerun (2026-12-24, MV-24_S11_time-morph.mp4): fade
  rejected, blend code deleted from render_retime.py. The 0.50s take
  pause (song gap 0) now borrows 0.25s from "light" (72%->144%),
  gap secant 200%, speed ramp 100%->243% plateau->100%, "he" onset
  unmoved at 85.36; tail gap same treatment. Zero cuts/holds,
  BAD-GAP 0, strict passes. Gap-window max adjacent frame-diff:
  hard cut 14.47, fade 3.59 (ghosted, rejected), time-morph 6.55 --
  higher than the fade because real frames fast-forward through the
  dead time instead of dissolving; no single-frame jump, no ghost.
  Contact sheet viewed, singing throughout. Mouth verification
  still INCONCLUSIVE on this scene; eye/ear decides.

## Wave 2 code (2026-12-24, built and tested; in tree)
Status, consistent everywhere: sub-span selection is BUILT (this
section). Older "sub-span selection unbuilt" lines in 26/27 and
older guide/template text describe those runs at that time and are
superseded as method by this section (newest wins).

Four upgrades, all tested (`make test` + `make sanitize` in tools/c11):

1. **Sub-span selection** (`select_take_span` in syllable_sync.py):
   semi-global DP aligns the song against the best contiguous span
   of the take. A take that sings the line twice no longer refuses
   at ~50% coverage: the better rendition is chosen (text score
   first, word-duration tempo match breaks ties, earliest wins
   exact ties), discarded prefix/suffix printed and written to
   error_table.md, alignment % counts only inside-span extras.
   Lead/tail dead footage stops at the discarded rendition's
   boundary (take floor/ceiling); mouth verification reads only
   the chosen rendition. `--no-sub-span` = old whole-take alignment.
2. **Borrow from next syllable**: gap planning borrows previous
   tail first (onset-safe); only if insufficient, borrows the rest
   from the next syllable's head -- same 300%/80ms caps plus a
   120ms ceiling because it delays that onset. Policies
   `morph-borrow-next` / `morph-borrow-both` in segment_table.md.
   Parity in `syl_warp --lyrics`. Still no cut/fade/hold.
3. **Easing peak refuse option**: peak past 300% inside an in-band
   syllable stays `warn: easing peak` by default;
   `syl_warp --peak-refuse` (syllable_sync `--refuse-peak`) makes
   it BAD-SYLLABLE, so strict/refuse/REFUSED-render follow.
4. **SyncNet-style verification, CPU form**: real LSE-C/D needs
   torch + SyncNet weights + face crops (absent on this shard;
   Keenable check 2026-12-24: syncnet-python is PyTorch 2 based).
   Implemented the protocol instead: 0.4s windows, offsets ±0.5s
   in 1-frame steps, mouth motion vs audio onset strength
   (positive log-RMS jumps), mean correlation per offset, best
   offset + confidence margin (best − median) + distance (1 −
   score) + per-window offset median/IQR, before and after warp.
   A confident after-scan disagreement (>2 frames) downgrades a
   usable verdict; a confident near-zero scan supports but never
   certifies. Named NOT LSE-C/D everywhere it prints.

Research basis (Keenable 2026-12-24): SyncNet LSE-C/LSE-D is the
lip-sync evaluation standard (Wav2Lip protocol); semi-global /
Smith-Waterman-family alignment is the standard shape for matching
a known lyric sequence inside a longer transcript.
