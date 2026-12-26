# C11 tools for the home cannon

Zero-dependency C11 builds of the cannon's two measurement tools.
CPU-only, single files, no libraries beyond libc/libm. Built and
fixture-tested 2026-12-11.

## lint_cast

The plan linter (same checks as `tools/lint_cast.py`): cast-limit
presence and membership, cast leaks into scene prose, recognised
closed-mouth forms only, vocal verbs on non-singers.

```sh
cc -O2 -std=c11 -Wall -o lint_cast lint_cast.c
./lint_cast PLAN.md   # exit 0 = clean, 1 = findings
```

## take_sync

Measures a take's own sound against the song by windowed
cross-correlation (1.0 s windows, 0.25 s hop, ±1.6 s search, 8 kHz),
then classifies the error's shape: IN SYNC (under 80 ms), FIXED
OFFSET (one shift fixes it), or GROWING DRIFT (a global nudge would
make the start better and the end worse). Thresholds follow the
Slop Cannon kit's take-sound-sync (correlation ≥ 0.35 to trust a
window; a healthy take reads 0 or about +21 ms).

```sh
cc -O2 -std=c11 -Wall -o take_sync take_sync.c -lm
./take_sync TAKE.wav SONG.wav --song-start 12.5 --envelope --anchors-out anchors.csv
./take_sync TAKE.wav SONG.wav --find-start --json   # locate take in song
python3 testbed.py --jobs 3   # sweep every old MV project (HF testbed)
```

Verified against synthetic fixtures with known answers, the way
the kit's own sync-conformance script does it: an aligned take
reads 0.0 ms; a take delayed 320 ms reads a fixed offset of
−320.0 ms; a take whose delay grows 50 ms per second reads as
growing drift (+250 ms across the thirds). A take that cannot be
measured (wrong passage, too quiet) reports UNMEASURED instead of
inventing a number.

## syl_warp
Per-syllable timing spline warp: monotone cubic (Fritsch-Carlson)
through syllable anchors, speed band 25%-300% checked per syllable,
BAD-SYLLABLE spans cut away, DTW anchor proposal from mouth-openness.
Typed anchors (take,song,label,type): gap segments (breath/dead time)
are TIME-MORPHED ONLY -- plateau speed ramp through the dead footage
(ease in ~100%, peak ~243% at the 200% secant cap, ease out; planners
borrow song time from the previous syllable tail first, onsets never
move, then from the next syllable head capped at 120ms if the tail
is not enough). No jump cut, no fade, no ghost, no freeze: legacy
cut anchors count BAD-GAP and strict refuses; hold survives only
with zero dead footage, capped 0.5s. Easing never crosses a gap
boundary. An easing peak past 300% in an in-band syllable warns by
default; --peak-refuse makes it BAD-SYLLABLE. --lyrics emits the
same typed gap anchors. See
SAUCE/20_LIPSYNC_WARP.md and SAUCE/25_SYLLABLE_SYNC.md.
```sh
cc -O2 -std=c11 -Wall -Wextra -o syl_warp syl_warp.c -lm
./syl_warp anchors.csv --fps 24 --out framemap.csv
./syl_warp --dtw take_open.csv song_env.csv --out anchors.csv
```

## render_retime

Renders a retimed mp4 from a `syl_warp` framemap (SAUCE/20 step 8):
the used take span is motion-interpolated (ffmpeg minterpolate
mci/aobmc/vsbmc, adaptive factor from slowest speed; `--interp off`
for pure frames), each output frame picks the nearest upsampled frame
at its mapped `take_s`, and the sequence is encoded with the master's
audio. TIME MORPHING ONLY: never fades/ghosts/jump-cut repair (user
verdicts 2026-12-24: "FADE EWWW", then "stuttery... need natural
frame interpolation"). A framemap discontinuity beyond its own speed
column is a planner bug, reported loudly, rendered as a jump.
See SAUCE/31. Measure stutter with `stutter_metrics.py`; stitch a
full MV (fixed scenes into master timeline, 48fps interpolated) with
`assemble_mv.py`. Scratch goes in
`.scratch/render_retime-<pid>` inside the
workspace (never `/tmp`) and is deleted on exit.

```sh
./syl_warp anchors.csv --fps 24 --out framemap.csv
python3 render_retime.py --framemap framemap.csv --take take.mp4 \
    --master master.mp4 --out retimed.mp4
```

Output fps is inferred from the framemap row spacing (`--fps` to
override); output size follows the master (scale + pad, `--keep-size`
to keep the take size). If the framemap's first `song_s` is not zero,
the master audio is seeked to it. Options: `--crf`, `--audio-bitrate`,
`--scratch DIR`, `--keep-scratch`.

Verified on synthetic fixtures (test_render_retime.py): a reversed
framemap reproduces the source colors in reversed order with master
audio present, scratch is cleaned up, `/tmp` scratch is refused, a
non-increasing framemap is refused, and a non-zero song start seeks the
audio. Needs `ffmpeg`/`ffprobe`.

## syllable_sync

Per-syllable lip-sync pipeline (SAUCE/25, anchors SAUCE/36): TRUE CTC
forced alignment by default (--aligner fa): known transcript aligned
with MMS_FA (forced_align.py, ONNX int8 CPU, model link-depot local
only -- download commands in its docstring) to song AND take audio;
syllable onset = first aligned character frame. Whisper only supplies
transcript text / locates the take rendition; --aligner whisper is the
legacy Whisper-times + envelope-guess path, do not ship from it.
Sub-span rendition selection, syllable split, one anchor per
syllable into syl_warp, gap/breath segments time-morphed (borrow from
previous tail, then next head capped 120ms; BAD-GAP refuse), render,
independent mouth-motion verification with per-syllable error table,
SyncNet-style windowed offset scan (protocol mirror with hand
features, NOT LSE-C/D -- real SyncNet needs torch/weights/face crops),
per-segment speed table (segment_table.md), phoneme nucleus anchors
+ per-phoneme error table (phonemes.csv, phoneme.py), and the HARD
GATE (SAUCE/38, default ON): PASS only if phoneme timing and mouth
verification measure synced proper; INCONCLUSIVE mouth = REJECTED
(exit 4, .REJECTED.mp4 inspection only, never substituted).
--allow-unverified is the legacy escape hatch, never ship from it.
Easing peaks past 300% refuse by default. Needs
faster-whisper + onnxruntime + pillow in a venv (or supplied word JSONs).
```sh
venv/bin/python syllable_sync.py --take take.mp4 --master master.mp4 \
    --song-start 82.54 --song-end 88.72 --mouth-roi 0.12,0.08,0.30,0.28 \
    --out-dir work/s11 --render out.mp4
```

- `fix_whole_mv.py` — WHOLE-video fix (SAUCE/37+38): parse cutlist, download master+takes from HF, forced-align EVERY singing scene, all-scene verdict table (PASS/REJECTED/INSTRUMENTAL/NO-MEDIA) with phoneme-gate numbers, assemble full MV substituting ONLY hard-gate PASS clips; REJECTED stays at master timing, named. Strict exit 4 by default (`--no-strict` legacy escape). `--all projects` batches every MV. No partial-scene shipping.
- `phoneme.py` — grapheme-to-phoneme grouping over FA char spans + `hard_gate()` REJECTED verdict (SAUCE/38).
- `lint_prompt.py` — jump-cut/blandness lint for scene plans (SAUCE/33): `python3 lint_prompt.py --strict PLAN.md`
