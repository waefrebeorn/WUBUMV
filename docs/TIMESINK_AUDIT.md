# Time-sink audit — the re-derivation problem (2026-12-14)

User order: "go through the repository and fix the time sink issues by using our
already pre-established solution." The pre-established solution is the
Reflexion-25 kit in `tools/selfimprove/` (build_lib · fire_wrap · gate_take ·
search_bank · reflexion_tools). It had one defect that made it unusable outside
its birth project: every path was hardcoded to MV-36. So the kit was re-derived
in each new project instead of reused — which is the time sink itself.

## Measured, before the pass

| Project | work scripts | plan/cutsheet/batch json | takes | MP4 at root | re-derivation churn |
|---|---|---|---|---|---|
| MV-36_on-my-way | 57 | 6 | 344 | 0 | 7 superseded siblings (3 script families, 1 artifact family) |
| MV-37_intake_20261213 | 91 (72 py + 19 mjs) | 35 | 537 | 47 (2.26 GB) | 30 superseded siblings (6 script families, 6 artifact families) |

The MV-37 shape is the disease in one picture: `cap2..cap13.mjs` (13 browser
probes), `build_plan_v2/v3/v4.py`, `build_cutsheet_v3/v6.py`,
`cutsheet_hold1-5.json`, `cutsheet_v3/v4/v6/v7.json`, `plan_v1/v2/v4.json`,
and **33 MASTER_37_*/DELIVERY_37_* renders in ~34 hours** — each attempt
starting from a fresh script rather than the proven one.

## Fixes applied

1. **Project-agnostic toolset.** `tools/selfimprove/{build_lib,fire_wrap,gate_take,search_bank,reflexion_tools}.py`
   now resolve the project at import time from `MV_PROJECT`, with `MV_QC`
   (QC dir name), `MV_TAKE_MAP`, `MV_CREDS`, `MV_FIRE_LEDGER` as overrides and
   MV-36 as the historical default. One copy drives every project; no more
   copy-into-project-edit-paths.
2. **`reflexion_tools.py timesink`** — new mode. Counts work scripts, plan /
   cutsheet / batch artifacts, takes and root MP4s, collapses file names into
   intent families (stripping `_v2`, `_wip`, `_final`, `capN`), and reports
   re-derivation churn with a FIX/clean verdict. Run it first in any session.
3. **Runbook.** `tools/selfimprove/README.md` — the five tools in order of use,
   the env vars, and the standing rules (≥3 REJECTs = variable change; bank
   before fire; coverage before assembly).
4. **Archive of the worst script family.** The 13 `cap*.mjs` CDP probes were
   moved to `work/_archive/20261214/probes/` in MV-37 (canonical driver
   `local9222_panel.mjs` retained), with a manifest and a one-line rollback.
   Verified effect: MV-37 work scripts 91 → 78, churn 30 → 18.
5. **Canonical-entrypoint docs.** `MV-37/work/PIPELINE.md` names the one
   canonical file per job and the command set; `MV-37/SUPERSEDED_MASTERS.md`
   indexes all 47 MP4s by attempt family with the newest per family. No keeper
   was named by guess — the index is the authority until the user rules.

## Verified after the pass

```
$ MV_PROJECT=.../MV-37_intake_20261213 MV_QC=qc_g1 python reflexion_tools.py timesink
work scripts: 78  plan/cutsheet/batch json: 35  takes: 537  roots masters: 33
RE-DERIVATION CHURN: 18 superseded siblings (5 script families, 6 artifact families)

$ MV_PROJECT=.../MV-37_intake_20261213 MV_QC=qc_g1 python search_bank.py "coal mines calling"
query: coal mines calling
no bank fragment: fresh fire justified
```

Both ran against MV-37 with the same code that still defaults to MV-36 — that is
the proof the kit is now shared rather than forked.

## What is deliberately NOT done

- No master was deleted or moved: which MV-37 render is the delivery is the
  user's call, and 2.26 GB of evidence is cheaper than a wrong keeper.
- The `build_plan_*` / `cutsheet_*` chains were left in place and named in
  `PIPELINE.md`; collapsing them needs a ruling on which plan is live.

## Standing rule added

**TIMESINK-1.** Before writing any script for an MV project, run
`reflexion_tools.py timesink`. If the job exists in `tools/selfimprove/`, add a
flag there instead of a new file. A family with more than one variant is a
defect to report, not a workspace to choose from.
