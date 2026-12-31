# WuBu lipsync toolset — start here

Fix a whole music video's lip sync, every scene, measured.
Take audio is lip-synced to its own video, so the splice is:
**take-audio phoneme timing matched word-for-word, phoneme-to-
phoneme, beginning AND endpoint, to song-audio phoneme timing.**
Time morphing only — no jump cuts, no fades, no scene reuse,
no popping/stutter. Not synced proper = **REJECTED**, never
substituted, never claimed synced. Gate never loosens.

## One command (whole video)

```sh
git clone https://github.com/waefrebeorn/WUBUMV && cd WUBUMV
sh tools/c11/setup.sh            # deps + models (link-depot, local)
python3 tools/c11/fix_whole_mv.py \
  --project projects/MV-24_the-jelqer \
  --work ~/whole-mv/MV-24 \
  --out ~/MV-24_FULL.mp4 --coverage
```

Exit 4 = some singing scenes REJECTED (honest, video + table
still written). Read `<work>/ALL_SCENES_TABLE.md`: every scene,
PASS/REJECTED, thirds (beginning/middle/end), assembled
smoothness, duplicate audit. REJECTED scenes keep master timing
or labelled unique wordless coverage — never PASS, never synced.

**Run ONE project at a time.** Vocal-stem separation peaks
~1.8 GB; parallel whole-video workers OOM each other on a
7 GB box (measured: every scene `exit -9`). Resume is built
in: rerun the same command, PASS scenes are cached.

## Install

Needs: C compiler, Python 3.10+, ffmpeg, curl.
Python deps in `requirements.txt` (numpy, onnxruntime,
faster-whisper). Models are link-depot only — downloaded
locally by `setup.sh`, never committed:

- MMS_FA forced alignment (CC-BY-NC, local use): wav2vec2 CTC
  ONNX int8 + vocab → `~/workspace/models/mms-fa/`
- UVR-MDX-NET-Voc_FT vocal stem (credit UVR/Anjok07/aufr33)
  → `~/workspace/tools/audio-separator-models/`
- Whisper model downloads itself on first ASR run.

Overrides: `$WUBU_PYTHON` (python with deps), `$WUBU_MDX_MODEL`,
MMS_FA dir env in `forced_align.py --help`.

## Pieces

| Tool | Job |
|---|---|
| `fix_whole_mv.py` | Whole video: parse CUTLIST, every singing scene, thirds, smoothness + duplicate audit, assembly |
| `syllable_sync.py` | One scene: take↔song phoneme splice, warp, hard gate |
| `splice_plan.c` | C11 core: plan, warp framemap, gate — every phoneme beginning+endpoint, deterministic |
| `forced_align.py` | MMS_FA CTC forced alignment, both sides; Whisper anchors nothing |
| `phoneme.py` | Grapheme→phoneme grouping, nucleus flags, hard gate |
| `vocal_stem.py` | MDX vocal stem for song-side alignment (run alone, memory) |
| `render_retime.py` | Time-morph render, natural interpolation, SLERM slow frames |
| `syl_warp.c` | Per-syllable warp spline, 25–300% band, gap dead-time morph |
| `take_sync.c` | Take-vs-song lag/drift measurement |
| `duplicate_audit.py` | Assembled-video reuse audit (dhash spans) |
| `stutter_metrics.py` | Repeat/pop/freeze smoothness measurement |
| `overlap_matrix.py` | Syllable overlap matrix across all takes incl rejects; director spans (SAUCE/51) |
| `singing_gate.py` | Singing-section evidence gate |
| `lint_cast.c`, `lint_prompt.py` | Plan/prompt linters |

## Your own project

`projects/MV-XX_name/CUTLIST.md` (scene windows, takes, lyric
lines — copy an existing project's format; unparseable fails
loudly) + media on the HF dataset
`WaefreBeorn/wubutv-network-media` under
`musicvideo/MV-XX_name/{masters,takes}/`, or `--scenes-csv`
override. Canonical lyric sheet beats ASR transcript.

## Verify

```sh
cd tools/c11 && PATH=$PWD/../../venv/bin:$PATH make test
# TESTS-OK, known-answer fixtures (fresh-copy verified 2026-12-28)
make sanitize                # ASAN/UBSAN
```

## Rules (why results look strict)

SAUCE/37 whole-video, /38 hard rule REJECTED, /39 splice map,
/40 endpoint alignment, /41–47 solver, smoothness, no reuse,
/49 one-sided pause is dead time (never a fake held nucleus)
and prompted stand-in lines cannot pass alignment
(STANDIN-MISMATCH names the missing span; prompt exact).
/50 combined sync editing (word-boundary splice from takes
whose ASR proves the word) + cut-aware smoothness
(stutter_metrics --exclude-times for deliberate cuts;
report raw and cut-aware, in-take pops still count).
/51 syllable overlap matrix: green parts of reject takes,
director cuts at syllable boundaries, unsaid = coverage.
Beginning-good/middle-end-bad is unfinished: thirds are
printed every run. Mouth check is advisory unless conclusive;
INCONCLUSIVE never ships as fixed.

## C11 tools (all core tools C11, python = model glue only)
syl_warp, take_sync, lint_cast, splice_plan, duplicate_audit (dhash reuse spans), overlap_matrix (green/red syllables), kinetic_ass (word-timed kinetic lyrics), scene_inventory (clips+durations, each once). `make -C tools/c11` builds all.

## Agent tools that make bangers (only good ones)
Build: `make -C tools/c11` (10 C11 tools, zero warnings, `make test` green).
- taste_gate plan.csv — anti-bland/staring-talky/dance-machine, BEFORE generating
- duplicate_audit VIDEO — reuse spans; + contact sheet eye check
- smoothness_gate VIDEO — freeze + talking-hold >3s
- scene_inventory CLIP... — inventory, each clip once
- kinetic_ass < lines.csv — word-timed kinetic lyrics, montage windows only
- overlap_matrix < rows.csv — green/red syllables, cut green spans
- syl_warp / splice_plan / take_sync — phoneme splice, time-morph only
- lint_cast — cast discipline in plans
External (free, proven): Loremotion H3 (ads, no credits), ffmpeg (native
frames, no blanket minterpolate), Keenable search, FxTwitter for X links,
Agentastic swarm. Rejected: LTX mush, real human hands, stills in MV gaps,
talking gap filler, double-burned lyrics, generated substitute refs.
