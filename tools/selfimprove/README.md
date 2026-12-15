# tools/selfimprove — the pre-established fix kit (Reflexion-25 + Time-sink pass)

One copy of this toolset now drives **any** MV project. Do not copy it into a
project and do not write a `*_v2.py` beside a `*_v3.py` — that churn is the
time-sink these tools exist to stop (measured: MV-37 had 91 work scripts and 33
root master variants before the pass).

## Project resolution (no hardcoded paths)

Set these once per shell, then every tool below targets that project:

| Env var | Default | Meaning |
|---|---|---|
| `MV_PROJECT` | `~/wubu/loremotion/projects/MV-36_on-my-way` | project root |
| `MV_QC` | `qc_v9` | QC dir name under `work/` (MV-37 uses `qc_g1`) |
| `MV_TAKE_MAP` | `<QC>/TAKE_MAP_V9.md` | take map read/appended by audit + gate |
| `MV_CREDS` | `creds_v9.json` | poster creds file in `work/` (fire_wrap) |
| `MV_FIRE_LEDGER` | `fire_ledger_v9.jsonl` | mvfire ledger (fire_wrap) |

```bash
export MV_PROJECT="C:/Users/eman5/wubu/loremotion/projects/MV-37_intake_20261213"
export MV_QC="qc_g1"
```

## The five tools, in order of use

1. **`reflexion_tools.py timesink`** — run FIRST on any project you are asked to
   continue. Counts work scripts, plan/cutsheet/batch artifacts, takes, root
   masters and reports re-derivation churn (families with v2/v3/v4/wip chains).
   `VERDICT: FIX` means collapse to one canonical entrypoint before building.
2. **`search_bank.py "<phrase>"`** — bank-first. Never fire a line that already
   exists sung inside a take. Prints EXACT/fuzzy hits with take-time spans, else
   "fresh fire justified".
3. **`build_lib.py`** — the only sanctioned vehicle builder (`make_prompt`,
   `make_job`, `preflight`). `preflight` catches >12-word lines, stubborn tokens
   (stool/done did/prayin/seth), missing plates, two-shot-on-solo-plate and
   suspicious paths BEFORE any fire. Prompt CAP=2490 with auto-fit (staging →
   accent → LEG dropped), lyric text never altered.
4. **`fire_wrap.py <prompts.json> <log>`** — refresh-per-job bearer (kills the
   mid-volley captcha burn), captcha subset retry once, skips already-landed
   takes, sweeps zombie mvfire/ffmpeg.
5. **`gate_take.py <take> "<sheet line>" <song_span> [--append verdict]`** — one
   command per take: head crop, ASR words json, freeze total, mouth sheet, ratio,
   and an atomic verdict line into the take map. Replaces the copy-pasted gate
   snippet that lost sheets and wrote `[no result recorded]`.

`push_wubumv_api.py` publishes the repo via the GitHub API (git push hangs here).

## Standing rules that make this kit work

- Any token with **≥3 REJECTs** gets a **variable change** (plate / phrasing /
  split), never a blind reroll.
- Bank before fire; coverage before assembly.
- Before writing any new script: run `timesink` and check whether a family
  already exists. Add a flag to the canonical tool instead.
- Record every new failure→fix pair in `docs/REFLEXION_25.md`; the ledger is the
  memory, chat history is not.
