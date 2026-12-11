# WUBUMV — the music room

Everything music video and music for the WuBuTV network. The home for all
remade tools for working with music files — to create a music video, or to
create music. Anything that has to do with an audio file in the music sense
lives here.

## What lives here (moving in)

- **Slopcannon** — the MV pipeline (Suno intake → timed scene plan → volleys → QC → assembly)
- **Kinetic type** — post-rendered lyric graphics
- **Lyrics extraction on CPU** — faster-whisper config, Demucs / RMS-VAD hybrid, forced alignment
- **Tempo + grid measurement** — spectral-flux onset envelope, autocorrelation, phase search
- **Detection research** — motion gates (TSM / M6), beat tracking, sync measurement
- **C11 beat tracker** — SLERM rebuild of the madmom / BeatNet beat path (in progress)
- **Blender impact frames** — content-aware impact-frame designs

## Rules

- Code and text only — no audio files, no video files, no Suno tracks.
  Those stay on the user machines / the HF media dataset.
- One 16:9 master only per MV; the song is the tempo gospel.
- SLERM: everything here is rebuilt from scratch, not forked.

## The project archive (complete as of 2026-12-11)

All 34 MV project histories live here now, under [`projects/`](projects/):
every project's intake sheet, audio analysis, lyric timeline, scene plan,
take history, cutlist, QC record, and completion record — plus a
`PROJECT.md` dossier in each folder that tells the story of how that video
was made: the plan, the generation fights, the rejections and re-fires, the
versions, and where it shipped. Start with
[`projects/README.md`](projects/README.md) for the full index.

The method itself is written down in full:

- [`THE_WUBU_MV_PLAYBOOK.md`](THE_WUBU_MV_PLAYBOOK.md) — the complete
  method: intake, measurement, scene planning, casting and likeness,
  firing takes, refusal doctrine, the QC gates, assembly and word-sync,
  subtitles, master spec and delivery, and the failure museum.
- [`THE_SINGING_TAKE_GUIDE.md`](THE_SINGING_TAKE_GUIDE.md) — how singing
  takes are prompted, screened, and synced.
- [`skills/slopcannon/`](skills/slopcannon/) — the pipeline manual in
  stage-by-stage references (intake, direct, timeline, fire, QC,
  assemble).
## Learn the system

Start at [`docs/README.md`](docs/README.md) — architecture, getting-started,
operations runbooks, the failures-and-fixes ledger, and live MV state.
Reflexion tooling lives in `tools/selfimprove/`.

