# The shared fix kit + the re-derivation time sink

One copy of `tools/selfimprove/` serves **every** MV project. Do not copy it into a
project, and never fork a `_v2` beside a `_v3`.

## Use

```bash
export MV_PROJECT="C:/Users/eman5/wubu/loremotion/projects/MV-<n>_<slug>"
export MV_QC="qc_g1"        # MV-37's QC dir; MV-36 used qc_v9 (the default)
```

| Tool | Job |
|---|---|
| `reflexion_tools.py timesink` | churn audit — run FIRST in any session you are asked to continue |
| `reflexion_tools.py audit` / `coverage` | REJECT-reason tally, systematic tokens, FA-line coverage |
| `search_bank.py "<phrase>"` | bank-first; never fire a line already sung inside a take |
| `build_lib.py` | the only sanctioned vehicle builder + `preflight` |
| `fire_wrap.py <prompts> <log>` | refresh-per-job bearer, captcha retry once, skip landed takes |
| `gate_take.py <take> "<line>" <span> --append <verdict>` | one command per take, atomic map line |

Overrides: `MV_TAKE_MAP`, `MV_CREDS`, `MV_FIRE_LEDGER`. Defaults point at MV-36.

## Measured churn (2026-12-14)

- MV-36: 57 work scripts, churn 7.
- MV-37: 91 work scripts, 35 plan/cutsheet/batch artifacts, 47 MP4s (2.26 GB) at
  project root, **33 MASTER_37_*/DELIVERY_37_* renders in ~34 h**, churn 30.
  Archiving 13 `cap*.mjs` probes (replaced by `local9222_panel.mjs`) took it to
  78 scripts / churn 18.

## Rule (TIMESINK-1)

Before writing any script for an MV project, run `timesink`. If the job exists in
`tools/selfimprove/`, add a flag there instead of a new file. A family with more
than one variant is a defect to report, not a workspace to choose from. Per
project, name the canonical entrypoint in `work/PIPELINE.md` and the master index
in `SUPERSEDED_MASTERS.md` (both generated on MV-37, 2026-12-14).

## Trap found while doing this

MV-37's newest master `MASTER_37_WARP.mp4` is 1280×720 / 24 fps / h264 + aac /
187.200 s but **4486 frames against the 4492 the grid requires** (round(187.16×24)
= 4492). Frame-count assertion at assembly (Reflexion #23) is the check that
catches this; the delivery copy inherited the same 4486.

## Per-project looks without forking the builder

`build_lib` reads looks from `MV_LOOKS_JSON` — a `{name: look}` map where a look is a block
string or `{block, persona, style, tail_patch}`. Use it when a project's cast or wardrobe
differs from the defaults: the stock prompt hardcodes persona `Cleveland (S1)`, the
Cleveland LOOK prefix, and the TAIL clause "No hat, no headwear, no beard" — which directly
fights a powdered-wig costume. A `tail_patch` `{old: new}` fixes that in data (and
`persona` / `style` swap the subject and the cel register), after which `preflight` comes
back clean: 0 errors, 0 warnings, prompts ~2.0–2.1k chars under the 2,490 cap. Never copy
`build_lib.py` into the project to change a word.

Genuinely new project tools (a warp renderer, a tempo meter) belong in the project's
`work/` and get named in `work/PIPELINE.md`; when one generalises, move it into the kit
with an env override rather than keeping two copies.
