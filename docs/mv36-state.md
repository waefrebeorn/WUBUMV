# MV-36 "On My Way" — live state (2026-12-10)

Project dir (workstation only, media rule): `~/wubu/loremotion/projects/MV-36_on-my-way/`
This page is the repo-side index; the project dir holds takes, QC, and builders.

## Versions

- **v1** — improvised planner; quarantined (`quarantine_v1_rejected_2026-12-09/`).
- **v2** — house planner port (MV-35 pattern), 99 scenes / 5783f, delivered
  (`MV-36_delivery_v2.mp4`, `MV-36_v2_telegram.mp4`). State: `work/chain_state_v2.json`.
- **v3 (in progress)** — per-line rebuild: 96 FA lines, each with a banked
  continuous keep or FFME fragment source; warp per line to FA span.

## v3 assets

- Take map (verdicts): `work/qc_v9/TAKE_MAP_V9.md`
- Assembly plan: `work/qc_v9/ASSEMBLY_PLAN_V3.md`
- Reflexion ledger: `work/qc_v9/REFLEXION_25.md`
- Tools: `work/selfimprove/` (build_lib, fire_wrap, gate_take, search_bank, reflexion_tools)
- Karaoke (passing): `work/qc_v9/karaoke_house.ass` (450 cues, 0 violations)
- Master audio: `~/wubu/loremotion/album/ogg/track01.ogg` (240.96s → 5783f @24fps)

## Coverage (2026-12-10, ASR-match audit)

67/96 FA lines covered by banked KEEP/BANK takes. Still open at last audit:
L0–1 (intro), L55, L57, L71–72 reroll, L76–84 litany pairs, L86–91 charge build,
L93 — plus AE volley results (AE01–AE04 banked fragments, AE05 words-reject)
pending re-audit. Run `reflexion_tools.py coverage` for current truth; repeated
"Thirty years…" matches are candidates — verify by eye before trusting.

## Next steps

1. Volley AF: L55/L57, litany tails (chains/lonely), charge build L86–91, L93.
2. Re-run coverage; assemble v3 master (per-line warp, fragment splices at resets).
3. Verify: 5783 frames, karaoke PASS, freeze scan, mouth-onset audit on master.
