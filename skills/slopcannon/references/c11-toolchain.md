# C11 toolchain for this pipeline

Standing rule from the owner: **pipeline tooling is C11, not Python.** Python is
not accepted for the tools that plan, gate or render this work. Shelling out for
media I/O is fine; the logic that decides anything lives in the C11 binaries.

## Compiler (one-time setup)

This box ships no compiler. A portable GCC is a download, not an install:

```bash
mkdir -p ~/wubu/tools/dl && cd ~/wubu/tools/dl
curl -sL -o mingw.zip https://github.com/brechtsanders/winlibs_mingw/releases/download/16.2.0posix-23.1.3-14.0.0-ucrt-r3/winlibs-x86_64-posix-seh-gcc-16.2.0-mingw-w64ucrt-14.0.0-r3.zip
unzip -q -o mingw.zip -d ~/wubu/tools       # -> ~/wubu/tools/mingw64/bin/gcc.exe
```

Put `~/wubu/tools/mingw64/bin` on PATH, or call the exe by absolute path. Nothing
is installed system-wide and nothing is paid for.

## Layout

`musicvideo/c11/` builds with `make -C musicvideo/c11` into `c11/bin/`:

| tool | job |
|---|---|
| `mvjson` | dependency-free JSON reader (`.h` + `.c`), shared by everything else |
| `mvass` | karaoke ASS builder and the §7 validator (`build` / `check`) |
| `mvvehicle` | vehicle/prompt builder — encodes the singing-take bans |
| `mvplan` | frame-count, coverage and pacing-law validation of a plan |
| `mvgate` | master probe: frames, stream durations, `start_time`, freezedetect, CRF-23 size differential |
| `mvplates` | plate cutter (mouth-closed frames from approved takes) |

Flags: `-std=c11 -O2 -Wall -Wextra -Wpedantic -Wshadow -Wconversion -lm`. Warnings
are not decoration here — `-Wconversion` catches the frame/sample arithmetic that
silently breaks a 24 fps contract.

## Division of labour

- **C decides and gates.** Parsing, timing arithmetic, planning constraints, the
  pacing law, warp caps, subtitle spec, checksums, verdicts.
- **ffmpeg/ffprobe do media I/O.** The C tool invokes them (`system()`), reads
their JSON/text output, and reasons over it. Do not link image or video libraries
into these tools.
- **No silent second implementation.** When a Python prototype exists, the C port
is accepted only when it reproduces the prototype's known numbers exactly — same
cue count, same violation counts, same frame totals. Parity is the test; "looks
right" is not.

## Port discipline

1. Port the gate first, not the generator: a wrong verdict is more expensive than
   a slow build.
2. Keep each tool single-purpose with a `build`/`check`-style verb pair where it
   applies; one binary that both produces and validates is how specs drift.
3. Exit code is the verdict (0 pass, 1 fail, 2 usage/IO), so a volley can gate on
   `&&` instead of parsing log prose.
4. Print the measured numbers on failure, not just `FAIL` — the numbers are what a
   later session compares against.

## Corollary: do not invent a metric

If a measurement cannot be made honestly with these tools (for example, mouth
openness on stylised cel art — a photo face detector returns false positives and
frame-differencing is invalid), say so and use sampled-frame eye checks. A made-up
numeric gate is worse than an admitted eye check, because it gets trusted.
