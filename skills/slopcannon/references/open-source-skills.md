# Open-source agent skills worth having (assessed 2026-12-04)

Cloned under `~/wubu/repos/`. Four projects from one X thread; two matter to a music
video, one is QC infrastructure, one is the route the user already rejected.

## 1. rea-video — reverse-engineer any video, shot by shot  ← USE THIS

`JuneYaooo/rea-video` (152 MB, needs ffmpeg + Python ≥3.10). Produces `VIDEO.md`
(a layered format agents read), `breakdown.json`, `storyboard.jpg`, `audio.png`,
`shots/`, `stems/`, plus a human report. Per shot it classifies **filmed vs
AI-generated vs coded**, extracts the performance (emotion, intensity, visible
expression, movement, tone of voice), the narrative role, overlay text, and the
audio stems, then can write a **recreation prompt**.

Why it matters here: it is the machine version of "rip their uploads and learn" —
point it at a reference music video and it returns the shot grammar, the pacing and
the performance notes as data. Use it on the album's own shipped clips before
planning, and on any reference video the user sends.

## 2. cinematic-skill — narrated films drawn entirely in code  ← USE FOR GRAPHIC SLOTS

`Moh4696/cinematic-skill` (4.3 MB, skia-python). One continuous camera move over
one designed world: photos, clippings, typeset documents, big type, counters,
stamps, maps, red string; every visual hit timed to the narrator's word; film
finish (glow, S-curve, vignette, grain). Deterministic — the same project renders
the same film every time, and a new voice re-times the whole thing.

Why it matters here: the deterministic answer to kinetic type, lyric cards, and
"visualizer" slots — a code-rendered slot cannot drift, cannot garble text, and
costs nothing per take. It is a *local* lane beside the generator, not a
replacement for a performance take.

## 3. claude-video / `watch` — video evidence for an agent

`bradautomates/claude-video`. Turns a URL or local file into timestamped frames
plus a transcript (native captions first, then WhisperX or Groq/OpenAI).
We already do the equivalent with ffmpeg + faster-whisper, so this is a
convenience wrapper — but its transcript/frames split is a clean QC evidence
format. Low priority.

## 4. three.js — code-built 3D in the browser

`mrdoob/three.js`. This is the 3D-previs lane again, which the user rejected
explicitly ("it looked like garbage, don't use it"). Not adopted. If 3D is ever
revisited, it is the user's call, not a default.

## Running rea-video (measured, works)

Install once: `PYTHON_BIN=python bash scripts/install_skill.sh` (it links the
skill into `~/.claude/skills/rea-video` and installs its deps). Then:

- **ffmpeg must come from a spawnable copy.** The tool shells out to bare
  `ffmpeg`/`ffprobe`; the WindowsApps aliases raise `PermissionError: [WinError 5]`
  from Python. Prepend the good binaries: `PATH="$HOME/wubu/tools/bin:$PATH"`.
- `python -m rea_video.cli decompose <video> --no-vlm --no-stems --lang en -o out/<name>`
  — a 15 s clip takes ~53 s. `--no-stems` skips ~200 MB of model downloads.
- `summary` takes `out/<name>/breakdown.json`, **not** the directory.
- Without a VLM the material calls are pixel statistics at ~0.6 confidence; the
  tool says so itself. Raise it by reading `storyboard.jpg` and each
  `shots/shot_00N.jpg` yourself, then filling `review_answers.json` (`review`
  writes the tasks, `apply-review` merges them). Reads are in Chinese.
- **Judge the numbers, then look at the strip.** Shot lengths, BPM and the
  packaging inventory are trustworthy; the "AI-generated vs filmed" label is a
  guess until you have seen the frames — and the frames can overturn what series
  the clip even belongs to.

## Standing rule

Installing or absorbing an open-source skill is welcome; building a bespoke tool
that reimplements one is not. Prefer the skill, cite its path, and keep the album's
own doctrine on top of it.
