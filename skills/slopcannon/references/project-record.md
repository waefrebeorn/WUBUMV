# The project record (the engine's memory)

> Extracted verbatim from the slopcannon SKILL.md on 2026-12-14 (section: The project record). The skill body carries the always-on law; this file carries the measured depth for that topic.

## The project record (the engine's memory)

Chat history is never the project memory. Each project lives under
`~/workspace/wubutv-network/musicvideo/<slug>/` and its state is a set of
files, not a transcript. Every stage reads the record and writes its own
gate result before the next stage starts:

- `track.mp3` (+ `track.mp4` if supplied) — the delivered master, fingerprinted (md5), never overwritten or re-encoded.
- `lyrics.txt` — verbatim, the text of record.
- `LYRIC_TIMELINE.md` — measured section boundaries + per-line start/end times (see references/timeline.md).
- `ASSET_BOARD.md` — per-section search context + KEPT/DEMOTED/KILLED rows (see references/asset-search.md).
- `MV_PREPRO_MV-<n>.md` — the plan: one machine-readable row per scene (see references/direct.md).
- `POSE_CARDS.md` — one pose card per signature pose (see references/pose-reference.md).
- Vehicle files `mv<n>_s<kk>_vehicle[_v<n>].txt` — the full prompt per scene, written before firing.
- `takes/mv<n>_s<kk>_t<t>.mp4` — every take kept, including rejected takes, with md5.
- `TAKE_HISTORY.md` + `VOLLEY_PROGRESS.md` — fired scenes, active takes, flagged scenes with their reroll axis, scenes still to fire.
- `CUTLIST.md` — active take per scene + trim points.
- `MUSIC_VIDEO_LEDGER.md` — masters + provenance manifest (scene/take/QC/rights per master).

Name a project `MV-<n> "<Title>"`. Music videos take their own numbers
and never take bumper, episode, or commercial numbers. TAKE THE NEXT FREE NUMBER
FROM THE REPO, NEVER FROM MEMORY: list the `musicvideo/` tree (the local repo and
the media dataset both carry the shipped series) and pick one past the highest
MV-N there. A number chosen blind collides with a shipped project and forces a
rename — project dir, every hardcoded path in the work scripts, the masters and
the ledger — after the master already exists.

LAY IT OUT THE WAY THE REPO DOES, WHEREVER IT LIVES (user order: "use the
organization of the repos"). A project created outside the repo — the local
LoreMotion build, a scratch rebuild — mirrors the same file set in the same
places: root holds `MV_PREPRO_MV-<n>.md`, `MV<n>_PROGRESS.md`, `LYRIC_TIMELINE.md`,
`lyrics.txt`, `TAKE_HISTORY.md`, `REFERENCE_STACK.md`, `CUTLIST.md`, `GATE_LOG.md`;
`work/` holds `CHARACTER_LOCK.md`, `ASSET_BOARD.md`, `vehicles/mv<n>_s<kk>_vehicle[_v<n>].txt`
(one file per scene, never one shared bank doc), `stills/`, `qc/`; `takes/` holds
`mv<n>_s<kk>_t<t>.mp4`; `research/` holds the measurements and teardowns. Scene
numbers are stagings, in song order, and a take keeps its scene number even after
it is retired. An ad-hoc filename (`cle_t5_bath_gold_t3_tags.mp4`) is a file, not a
take: rename into the convention and log the md5 the moment it lands, because the
name is what the cutlist and the next session read.

USE THE REPO'S TOOLCHAIN BEFORE WRITING ANY OF YOUR OWN (user order: "wubumv
already has all the sauce"). WUBUMV ships the measurement and post layers this
engine needs; hand-rolling a worse copy is wasted work and produces numbers that
no other project can read.

- `tools/tempo-energy/analyze_tempo_energy.py` — tempo, beat period, phase,
  energy curve from the delivered audio. Set `PROJ`/`WAV` at the top and run it;
  it writes `analysis/tempo_energy_raw.json`, so create that directory first or
  the run finishes and still throws on the write.
- `tools/lyrics/` — the lyric-time method (README) and `scripts/build_grid.py`
  for the word grid. House config: faster-whisper large-v3-turbo int8,
  cpu_threads=2, `condition_on_previous_text=False`, `beam_size=1`,
  `repetition_penalty=1.1`, **`vad_filter=False`**. VAD on singing deletes sung
  phrases as silence — a whole track can collapse to a handful of lines.
- `tools/visual-forms/kinetic_ass.py` — words JSON to kinetic ASS (SLAM /
  CASCADE / HIGHLIGHT / STACK / MIXED, PlayRes 1280×720, Noto Sans, WuBu palette,
  accent bar). The default lyrical treatment is HIGHLIGHT.
- `projects/MV-10_aging-tropes/work/assembly_build.py` — the PCHIP assembly:
  measured take onsets mapped onto measured song onsets, explicit END anchor,
  fixed frame contract per scene, manifest checkpointed per segment. Copy and
  re-point `BASE`/`TAKES`/`SCENES` rather than rewriting the warp.
- `scripts/align_anchors.py` (this skill) — proposes the `pchip` anchor block for
  one take against one song window by aligning the two word lists, and prints
  every token dropped on either side. Every dropped song word is a lip-sync hole
  to cover with a cut; it is never a licence to stretch the song.

Two clocks, never confused: the SONG is the timing authority for cuts and
captions; a TAKE's own ASR words are only anchors for warping the PICTURE.
A CLIP MEDLEY IS NOT A MASTER (the failure the user calls "song skips around" /
"wrong base audio"). Published series clips are usually several 15 s excerpts of a
longer song, so concatenating them yields a bed that jumps sections mid-video and
makes every caption time approximate. Before treating any assembled bed as the
track, test continuity: read the last line of one clip and the first line of the
next — if they do not run on, the bed is an excerpt set. An excerpt set may be
measured for tempo, beat grid and cut rhythm only; it never carries a caption
layer or a cut plan. Stop and ask the user for the delivered track in its own
file format (an album is often delivered as ogg/mp3/wav per track), naming where
you looked and what the dataset actually holds — one request with evidence beats
a rebuild on the wrong audio. If the user insists on shipping the medley anyway,
the disclosure is theirs in the delivery note, not silently omitted.

