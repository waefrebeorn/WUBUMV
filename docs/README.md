# WUBUMV docs — start here

This repo is the music room: code and text only (no audio/video/Suno tracks —
those stay on user machines / HF). These docs organize what exists so a new
reader (human or agent) can learn the system in order.

## Reading order

1. [architecture.md](architecture.md) — what the pieces are and how an MV flows
   intake → plan → volleys → QC → assembly → delivery.
2. [getting-started.md](getting-started.md) — environment, credentials, first run.
3. [operations.md](operations.md) — runbooks: firing volleys, gating takes,
   captcha/queue failure handling, assembly + delivery checks.
4. [failures-and-fixes.md](failures-and-fixes.md) — the Reflexion-25 ledger:
   every major failure class from MV-36 v3, its root cause, and the applied fix.
5. [mv36-state.md](mv36-state.md) — MV-36 "On My Way" live state: bank coverage,
   open lines, assembly plan pointers (project dir itself is not in this repo).

## Where things live

- `projects/` — MV-1…MV-38 shipped histories and ledgers.
- `skills/` — slopcannon, video-api-mastery, visual-mv-forms (agent skills).
- `tools/` — C11 audio core (`c11_tsm` warp, `c11_sep`, `c11_superflux`,
  `c11_voice`, `c11_vibrato`, `c11_mir`, `c11_casa`, `c11_flow`) +
  lyrics/tempo tools; `tools/c11/` (`lint_cast`, `take_sync`, `syl_warp`);
  `tools/selfimprove/` mirror (build_lib, fire_wrap, gate_take, search_bank,
  reflexion_tools).
- `studio/event-library/` — event library.
- `research/` — research notes.
- Live MV production (takes, QC maps, volley builders) stays in
  `~/wubu/loremotion/projects/MV-*` on the workstation by design (media rule);
  this repo carries the code, doctrine, and indexes that describe it.

## Conventions

- One 16:9 master per MV; the song is the tempo gospel.
- Docs link up to their parent index and across to related pages.
- New failure lessons go in `failures-and-fixes.md` first, then the skill.
