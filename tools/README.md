# Tools — the instruments

Everything in the Measurement Lab and the Forge that is a tool
rather than a document. Build rules: C11 tools are zero-dependency
and CPU-only; every measurer is proven against fixtures with known
answers before it is trusted.

## The cannon's own tools

- `lint_cast.py` — the plan linter (cast limits, cast leaks,
  recognised mouth forms, vocal verbs on non-singers).
- `c11/` — the same generation of tools in C11: `lint_cast.c`
  (the linter, output-matched to the Python version) and
  `take_sync.c` (windowed cross-correlation sync measurer with
  IN SYNC / FIXED OFFSET / GROWING DRIFT verdicts). See
  `c11/README.md` for builds and fixture results.
- `c11/syllable_sync.py` + `c11/syl_warp.c` + `c11/render_retime.py`
  — per-syllable lip-sync: one anchor per syllable, gaps
  time-morphed only (no jump cuts, fades, or freezes), refused
  takes rendered as `.REFUSED.mp4`. Method: `SAUCE/25`, run logs
  `SAUCE/26`/`27`/`28`/`29`.
- `c11/singing_gate.py` — proves a slot is really singing (vocal
  fraction, mouth motion, contact sheet) before delivery.
  Method: `SAUCE/24`.

## The C11 audio core (SLERM rebuilds)

- `c11_tsm/` — time-scale modification (the warp path).
- `c11_superflux/` — spectral-flux onset detection.
- `c11_mir/` — the beat tracker (the madmom/BeatNet path, rebuilt).
- `c11_casa/` — computational auditory scene analysis experiments.
- `c11_flow/` — optical-flow motion measurement.
- `c11_sep/` — source separation (STFT/FFT building blocks).
- `c11_voice/` — voice analysis (pYIN line).
- `c11_vibrato/` — vibrato measurement and validation.

## Lyrics, tempo, stems

- `lyrics/` — lyrics extraction on CPU (faster-whisper config,
  the Demucs/RMS-VAD hybrid, forced alignment; report inside).
- `tempo-energy/` — tempo and energy analysis of a track.
- `mdx_stemact/` — stem activity measurement (MDX line).
- `wubuwizard/` — the ONNX CPU parity checks for the stem models.

## Production support

- `mv37/` — MV-37 assembly/gate/ASR helpers plus a fire wrapper.
  OPERATOR-ONLY: the fire wrapper spends generation and reads
  browser-profile credentials — never run it yourself, on any
  assignment that does not name it. Paths are `$WUBU_HOME`-relative
  workstation paths. See `mv37/README.md`.
- `selfimprove/` — the Reflexion tooling: take gating, fire
  wrappers, the improvement library builder. Pinned to the
  workstation's MV-36 folder (hardcoded Windows paths) — it does
  not run on this shard; adapt the constants before any reuse,
  and treat its fire wrapper as operator-only like `mv37/`.
- `visual-forms/` — code-rendered visual forms: kinetic type
  (`kinetic_ass.py`), countdown and visualizer proof renders.
- `hyperframes-proof/` — the HyperFrames bumper proof.
