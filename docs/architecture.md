# Architecture

## System map

```
Suno track (album master .ogg, 48k stereo)
  → intake (lyrics sheet = word gospel; forced alignment = timing gospel)
  → timed storyboard / shot plan (96 lines, phrase groups)
  → plate stills (NEUTRAL closed-lip default; TWO_* for two-shots)
  → volleys (5s singing takes via mvfire → LoreMotion, Edge CDP 9222)
  → QC gates (ASR words exact + mouth articulation + identity + freeze)
  → fragment bank (FFME: usable spans of rejected-as-continuous takes)
  → assembly (per-line warp to FA spans, MV-35 planner pattern)
  → master (track01.ogg + karaoke_house.ass via mvass, frame-count asserted)
  → delivery (≤20MB chat encode; full master on disk)
```

## Components

- **C11 toolchain** (`wubutv-network/musicvideo/c11/`): `mvass` (karaoke ASS +
  gate), `mvvehicle` (plate/i2v vehicles), `mvfire` (volley transport),
  `mvdoc` (corpus miner), `poster.py` (bearer refresh shim).
- **Audio core** (`tools/c11_*` in this repo): TSM warp, separation, superflux,
  voice/vibrato/mir/casa/flow — check here before writing new DSP.
- **Skills** (`skills/` + Hermes profile): `slopcannon` (pipeline),
  `wubu-mv-c11` (toolchain law + mouth gate), `visual-mv-forms` (non-sung slots),
  `video-api-mastery` (what the APIs actually do).
- **Live project state** (workstation only): `~/wubu/loremotion/projects/MV-*/`
  with `takes/`, `work/qc_v9/TAKE_MAP_V9.md`, `work/plates/`, volley builders,
  and the Reflexion toolchain in `work/selfimprove/`.

## Decisions worth knowing

- Refs are **conditioners, not frame locks** — plates set identity/world,
  prompts steer motion; never expect pixel continuity from a ref.
- **Two-shot rule:** a second character must be *in* the plate. Describing them
  into the prompt spawns solo shots (S15b failure).
- **Fragment-first assembly:** ~half of takes loop-reset or close mid-line;
  the bank of usable spans (FFME) is a first-class asset, not salvage.
- **Sheet = word identity gospel; ASR = timing only.**
