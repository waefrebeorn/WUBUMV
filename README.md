# WUBUMV — music videos for ~ WuBu ~

How to turn a finished song into a finished music video: method, prompts,
characters, research, tools, and the records for MV-1 through MV-38.
Text and code only. Media lives on Hugging Face
(`WaefreBeorn/wubutv-network-media`) and the workstations.

**Agent, new here? Read [START_HERE.md](START_HERE.md) first. It tells you
what to read next and the order to work in.**
Human, new here? Read [ONBOARDING.md](ONBOARDING.md).

## Contents
[Read order](#read-order) · [SAUCE index](#sauce-index) ·
[Projects](#projects) · [Tools](#tools) · [Rules](#rules) ·
[Start a new MV](#start-a-new-mv)

## Read order
This is the canonical entry order; START_HERE and SAUCE/README
repeat it. Inside step 2, follow the SAUCE path for your task.
1. [START_HERE.md](START_HERE.md) — the paste to give an agent, the job
   steps, the templates.
2. [SAUCE/README.md](SAUCE/README.md) — the short version of everything
   WuBu learned. Pick the path for your task.
3. [ONBOARDING.md](ONBOARDING.md) — the standing rules. Taste first.
4. [THE_WUBU_MV_PLAYBOOK.md](THE_WUBU_MV_PLAYBOOK.md) — the full method.
5. [THE_SINGING_TAKE_GUIDE.md](THE_SINGING_TAKE_GUIDE.md) — singing takes.
6. [research/prompt-craft/PROMPT_CRAFT.md](research/prompt-craft/PROMPT_CRAFT.md)
   — how to write the prompts.
7. [MIND_PALACE.md](MIND_PALACE.md) — map of this repo.
8. [HISTORY.md](HISTORY.md) — past eras, and what the old work is for.

## SAUCE index
[SAUCE/](SAUCE/README.md) 01 Doctrine · 02 Prompts · 03 QC · 04 Autopsies ·
05 Synthesis Index · 06 Casting Law · 07 Distribution · 08 Engine/wuBu3D ·
09 Restart Playbook · 10 Worked Examples · 11 Before/After ·
12 Decision Trees · 13 Per-MV Lessons · 14 Timeline ·
15 Plates & Storyboards · 16 Walk-in Audit · 17 QC Numbers ·
18 Model Routing · 19 Contradiction Sweep · 20 Lipsync Warp ·
21 Testbed Results · 22 Research Lipsync · 23 Research Wave 2 ·
24 Singing Gate · 25 Syllable Sync · 26 Time-Morph Other Scenes ·
27 Time-Morph Batch 2 · 28 Time-Morph Wave 2 · 29 Time-Morph Wave 3 ·
30 Time-Morph Wave 4 · 31 Smooth Interp + Full MV.
Which files to read for which job: [SAUCE/README.md](SAUCE/README.md).

## Projects
`projects/` — 36 folders: MV-1…MV-34 plus MV-37 and MV-38 (MV-35/36
are workstation productions, note only, no folder): notes, storyboards,
records.
See [projects/README.md](projects/README.md) and
[projects/ASSETS.md](projects/ASSETS.md). Latest:
[MV-38 glue-smooth-on](projects/MV-38_glue-smooth-on/) — action follows the
lyrics, stick-figure plates, singing and action takes kept separate.
MV-35/36 were made on the workstation
([note](projects/MV-35-36_WORKSTATION_NOTE.md)). MV-37 is the user's
Slopcannon project. Never fire it yourself.

## Tools
- **Lipsync toolset: [tools/c11/TOOLSET.md](tools/c11/TOOLSET.md)**
  — install (`sh tools/c11/setup.sh`), one-command whole-video
  fix, every scene measured, thirds + smoothness + duplicate audit.
- `tools/` — C11 tools (lint_cast, take_sync, syl_warp) plus
  `tools/c11/syllable_sync.py` (per-syllable sync, time-morph gaps),
  `singing_gate.py`, `render_retime.py` (motion-interpolated retime),
  `assemble_mv.py` (full-MV assembly), `stutter_metrics.py`, lyrics extraction,
  tempo/energy measurement, visual forms, wubuwizard.
- `templates/` — spirit brief, production bible, identity canon, scene plan.
- `skills/` — slopcannon, video-api-mastery, visual-mv-forms.
- `SLOPVAULT/` — Slopcannon characters ranked by real audience evidence.
  Cast crossovers from here. Credit the maker.
- `research/` — 664 studied sources and the
  [synthesis](research/AGGREGATE_LEARNING_SYNTHESIS.md) drawn from them.
- `docs/` — architecture, operations, failures and fixes.
- `WUBU3D_*.md` — animation canon, brainrot slate, rejected stories.

## Rules
- Bland is the failure. Every scene has a named event, something happens
  every 3 seconds, and frame 0 is the strongest image.
- The lyrics are the script. Follow them.
- A real person's likeness comes from reference images, never from a text
  description.
- Text and code only on GitHub. Never pay. CPU-first, free and local.
- Push finished work at once and check it landed on the remote.
  Exception: a swarm/coordinator assignment that says do not push —
  leave the working tree for the coordinator to integrate; that
  instruction beats this rule for that assignment only.
- Newest wins: where rules conflict, the newest dated rule wins;
  inside SAUCE the higher-numbered file wins over a lower one, and
  SAUCE wins over older playbook/onboarding text (SAUCE/19).
- Plain language. No invented jargon.
- Held pieces and TikTok bans: [SAUCE/07](SAUCE/07_DISTRIBUTION.md).
  Check before posting anything.

## Start a new MV
1. Read [START_HERE.md](START_HERE.md), then the SAUCE path
   "Making a music video".
2. Measure the song: duration, BPM, sections in bars.
3. Storyboard from the lyrics
   ([SAUCE/15](SAUCE/15_PLATES_AND_STORYBOARDS.md)). Cast from SLOPVAULT.
   Plates first. Singing takes and action takes separate.
4. Sync singing takes per syllable ([SAUCE/25](SAUCE/25_SYLLABLE_SYNC.md));
   gaps are time-morphed, never jump-cut or faded
   ([SAUCE/26](SAUCE/26_TIME_MORPH_OTHER_SCENES.md),
   [27](SAUCE/27_TIME_MORPH_BATCH2.md),
   [28](SAUCE/28_TIME_MORPH_WAVE2.md),
   [29](SAUCE/29_TIME_MORPH_WAVE3.md),
   [30](SAUCE/30_TIME_MORPH_WAVE4.md)). Smooth interpolation +
   full-MV assembly: [SAUCE/31](SAUCE/31_SMOOTH_INTERP_FULL_MV.md),
   SLERM slow frames: [SAUCE/32](SAUCE/32_SLERM_SLOW_FRAMES.md),
   jump cuts + blandness: [SAUCE/33](SAUCE/33_JUMP_CUT_AND_BLANDNESS.md),
   full-MV batch: [SAUCE/34](SAUCE/34_FULL_MV_BATCH.md),
   desync diagnosis + fixes: [SAUCE/35](SAUCE/35_DESYNC_DIAGNOSIS.md),
   true forced-alignment anchors (MMS_FA, default):
   [SAUCE/36](SAUCE/36_FORCED_ALIGNMENT.md). Whole-video rule — every
   singing scene FA-checked, all-scene verdict table, no partial
   shipping: [SAUCE/37](SAUCE/37_WHOLE_VIDEO_RULE.md), tool
   `tools/c11/fix_whole_mv.py` (`--all projects` batches every MV).
   HARD RULE — not synced proper = REJECTED, phoneme timing matched
   to the song, INCONCLUSIVE mouth = REJECTED, never substituted:
   [SAUCE/38](SAUCE/38_HARD_RULE_REJECTED.md) + [SAUCE/39 splice map](SAUCE/39_SPLICE_MAP.md)
   + [SAUCE/40 endpoint alignment](SAUCE/40_ENDPOINT_ALIGNMENT.md)
   (anchor beginning AND end of every phoneme)
   + [SAUCE/41 whole-video fall-apart](SAUCE/41_WHOLE_VIDEO_FALL_APART.md)
   (beginning/middle/end thirds counts; C11 core
   `tools/c11/splice_plan.c` -- plan/warp/gate in C, Python glue
   for ASR/FA inference only, deterministic, tested)
   + [SAUCE/42 constrained solver + sheet transcript](SAUCE/42_CONSTRAINED_SOLVER_SHEET.md)
   (solver redistributes dead time whole-scene in-band; lyric
   sheet = FA transcript authority, ASR = timing prior only)
   + [SAUCE/43 fix-all nucleus/coverage](SAUCE/43_FIX_ALL_NUCLEUS_COVERAGE.md)
   (nucleus-weighted minimax solver, mouth falsifies only on
   strong consistent evidence, impossibility certificate,
   alternate-take/coverage route; MV-22 9/22, MV-24 5/6).
   Run the singing
   gate ([SAUCE/24](SAUCE/24_SINGING_GATE.md)) before delivery.
5. Make the whole video. Do not stop halfway for approval. Check it cold.
   Push, verify on the remote, report.


Repair/slopswap bootleg work: read [SAUCE/SLOPSWAP_BOOTLEG.md](SAUCE/SLOPSWAP_BOOTLEG.md) via SAUCE/README path "Slopswap bootleg / repairing an existing MV".
