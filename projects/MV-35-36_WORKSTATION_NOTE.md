# Beyond the archive: MV-35 and MV-36 (workstation productions)

The project archive in this folder runs MV-1 to MV-34. Production did not
stop at MV-34 — it moved. Two later videos, MV-35 and MV-36, were built on
the user's workstation under the Loremotion pipeline, and their project
folders live there by design (the media rule): `~/wubu/loremotion/projects/MV-*/`.
They are not on this machine, so there are no dossiers for them here. This
note records everything this repo itself knows about them, so the gap is
documented instead of silent.

## MV-35 — known only as the pattern source

No title, song, or project record for MV-35 exists in this repo or on this
machine. What the record does say, in three places, is that MV-35 shipped
with a house planner — a scene planner whose logic was worth porting
verbatim:

- `docs/REFLEXION_25.md`: "port shipped MV-35 planner logic verbatim;
  assert total == round(dur*24) before render."
- `docs/failures-and-fixes.md` #23: MV-36's planner mismatch (5731 ≠ 5783
  frames, intro double-count) was fixed by porting the shipped MV-35
  planner.
- `docs/architecture.md`: assembly runs "per-line warp to FA spans,
  MV-35 planner pattern."

So MV-35's durable contribution to the method is the planner: count the
song's frames from its duration first, assert the plan adds up to that
exact frame count, then build. Its own story — song, plan, versions,
verdict — is on the workstation, in `~/wubu/loremotion/projects/`, and is
not recorded here.

## MV-36 — "On My Way"

The repo-side live-state page is `docs/mv36-state.md` (2026-12-10). The
short version:

- **Song:** album track 1 (`album/ogg/track01.ogg`), 240.96s → 5,783
  frames at 24 fps.
- **v1** — improvised planner; rejected and quarantined
  (`quarantine_v1_rejected_2026-12-09/`).
- **v2** — rebuilt on the ported MV-35 house planner: 99 scenes, 5,783
  frames, delivered (house master + Telegram copy).
- **v3** — in progress at last record: a per-line rebuild over 96
  forced-alignment lines, each line warped to its FA span from a banked
  continuous keep or a fragment source. Karaoke passing (450 cues, 0
  violations). Coverage at the 2026-12-10 ASR-match audit: 67 of 96 lines
  covered by banked takes; the open spans are named in the state page.
- **Tooling:** the build's self-improvement tools (build_lib, fire_wrap,
  gate_take, search_bank, reflexion_tools) live in the project's
  `work/selfimprove/` on the workstation; `docs/operations.md` and
  `docs/REFLEXION_25.md` carry the transferable lessons on this side.

## Why this note exists

The MV-1…MV-34 dossiers were extrapolated from project folders on this
machine. MV-35 and MV-36 have no folders here to extrapolate from, and
inventing dossiers for them would break the rule the rest of the archive
runs on: the record, or a plain statement that the record is elsewhere.
If the workstation project folders are ever mirrored to this machine,
these two get full dossiers like the rest.
