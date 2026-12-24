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
See SAUCE/20_LIPSYNC_WARP.md.
```sh
cc -O2 -std=c11 -Wall -Wextra -o syl_warp syl_warp.c -lm
./syl_warp anchors.csv --fps 24 --out framemap.csv
./syl_warp --dtw take_open.csv song_env.csv --out anchors.csv
```
