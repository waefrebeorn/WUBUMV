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
borrow song time from the previous syllable tail, onsets never move).
No jump cut, no fade, no ghost, no freeze: legacy cut anchors count
BAD-GAP and strict refuses; hold survives only with zero dead footage,
capped 0.5s. Easing never crosses a gap boundary. --lyrics emits the
same typed gap anchors. See
SAUCE/20_LIPSYNC_WARP.md and SAUCE/25_SYLLABLE_SYNC.md.
```sh
cc -O2 -std=c11 -Wall -Wextra -o syl_warp syl_warp.c -lm
./syl_warp anchors.csv --fps 24 --out framemap.csv
./syl_warp --dtw take_open.csv song_env.csv --out anchors.csv
```

## render_retime

Renders a retimed mp4 from a `syl_warp` framemap (SAUCE/20 step 8):
take frames are extracted to jpg, each output frame picks the take frame
at its mapped `take_s`, and the sequence is encoded with the master's
audio. TIME MORPHING ONLY: this renderer never blends/fades/ghosts --
every output frame is one real take frame (user verdict 2026-12-24:
"FADE EWWW"). A framemap discontinuity beyond its own speed column is
a planner bug, reported loudly, rendered pure. Scratch goes in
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

Per-syllable lip-sync pipeline (SAUCE/25): ASR word timings both sides,
word alignment, syllable split + envelope-refined onsets, one anchor per
syllable into syl_warp, gap/breath segments classified and mapped
dead-to-dead (trim excess dead footage, extend at 70% + capped hold,
BAD-GAP refuse), render, independent mouth-motion verification
with per-syllable error table, per-segment speed table
(segment_table.md) and INCONCLUSIVE gate. Needs
faster-whisper + pillow in a venv (or supplied word JSONs).
```sh
venv/bin/python syllable_sync.py --take take.mp4 --master master.mp4 \
    --song-start 82.54 --song-end 88.72 --mouth-roi 0.12,0.08,0.30,0.28 \
    --out-dir work/s11 --render out.mp4
```
