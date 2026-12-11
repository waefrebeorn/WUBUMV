# Getting started

> Scope: this page describes the **user's workstation**
> environment (Windows / Loremotion), where live production
> folders live. The repo itself and the agent VM are separate
> environments — do not apply these paths there.

## Environment (this workstation)

- Windows 11; shell is git-bash (POSIX syntax). Native tools need `C:/...` paths.
- gcc 16.2 at `~/wubu/tools/mingw64/bin` (no make). `popen`/`system` broken —
  use CreateProcessW in C11.
- Python: Hermes-bundled `python-3.14.9` (`~/AppData/Local/hermes/tools/...`);
  faster-whisper base model for ASR gating.
- ffmpeg at `~/wubu/tools/bin/ffmpeg.exe`.
- Edge CDP on `127.0.0.1:9222` (`~/lomo-edge`) — LoreMotion firing depends on it.
  Verify: `curl http://127.0.0.1:9222/json/version`.

## Credentials

- Tokens: `~/.secrets/wubu-tokens.env` (mirrored to `~/.git-credentials` + HF).
  Read, never print.
- LoreMotion bearer lives in the project `work/creds_v9.json`; refresh with
  `poster.py creds creds_v9.json`. **Refresh per job** (see operations.md) —
  `captcha_failed` on `/api/jobs` means expired bearer, not a prompt problem.

## First run (MV production loop)

1. Read `docs/architecture.md`, then the `wubu-mv-c11` skill.
2. Confirm Edge up; sweep zombies (`tasklist | grep -iE "mvfire|ffmpeg"`).
3. Bank-first check for every phrase you plan to fire:
   `python work/selfimprove/search_bank.py "<phrase>"`.
4. Build prompts with `work/selfimprove/build_lib.py` (canonical blocks,
   auto-fit, preflight). Never hand-copy prompt blocks between builders.
5. Fire with `fire_wrap.py`; gate with `gate_take.py`; log verdicts in
   `TAKE_MAP_V9.md` the same turn.
6. Before assembly: `reflexion_tools.py coverage` + `ASSEMBLY_PLAN_V3.md`.

## Hard rules

- NEVER Hermes-side image/video APIs for WuBu media — LoreMotion free tier only.
- Code/text only in this repo; media stays on the workstation/HF.
- `git push` hangs here — use the Git Data API pusher (verify raw 200 + sha).
