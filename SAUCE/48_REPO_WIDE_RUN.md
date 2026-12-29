# 48 — Repo-wide whole-video run + toolset package (2026-12-27/28)

Fixed workflow applied to every parseable project. Gate
unchanged (SAUCE/38 hard rule). Thirds + smoothness +
duplicate audit every video. REJECTED never substituted as
synced; coverage unique wordless only, labelled.

| Project | Singing | PASS | Thirds | Smooth | Dup |
|---|---|---|---|---|---|
| MV-2 | 27 | 1 | 1/9·0/9·0/9 | FAIL | REUSE |
| MV-4 | 29 | 8 | 3/9·3/10·2/10 | FAIL | REUSE |
| MV-5 | 29 | 3 | 2/9·0/10·1/10 | FAIL | REUSE |
| MV-16 | 28 | 7 | 2/9·3/9·2/10 | FAIL | REUSE |
| MV-17 | 32 | 8 | 1/10·4/11·3/11 | FAIL | REUSE |
| MV-18 | 34 | 15 | 2/11·8/11·5/12 | FAIL marginal | CLEAN |
| MV-19 | 36 | 18 | 9/12·8/12·1/12 | FAIL | REUSE |
| MV-22 | 22 | 19 | 6/7·7/7·6/8 | PASS scenes smooth | CLEAN |
| MV-23 | 24 | 11 | 4/8·6/8·1/8 | FAIL freeze 6 | CLEAN |
| MV-24 | 6 | 6 | 2/2·2/2·2/2 | PASS scenes smooth | CLEAN |
| MV-25 | 16 | 10 | 4/5·2/5·4/6 | FAIL freeze 6 | REUSE |

Older takes are weaker: early MVs pass far fewer scenes.
Assembled smoothness/reuse failures mostly come from master
spans kept for REJECTED scenes, named in each table.

## Bugs found only by running repo-wide (all fixed in code)

- HF tree URL missing `/api/datasets` returned HTML; only
  cached MV-22/24 ever worked. Every uncached project failed.
- `pick_master` refused MV-19 (sole master `*_chat.mp4`).
- Parallel whole-video workers OOM stem separation (7 GB box):
  run ONE project at a time. In TOOLSET.md.
- REJECTED/coverage not resume-cached: cell restarts (~2 h)
  redid everything. Verdict+coverage cache, code-mtime keyed,
  exit -9 never cached.
- MV-4 cutlist span in later column (parser saw 6/29 scenes);
  MV-5 S19a/S19b suffix scenes; master-span GAP tiling.
- Cached clip/coverage must match span duration (stale parse /
  partial moov clips never resume).

## Toolset for others

`tools/c11/TOOLSET.md` walkway, `setup.sh` (deps + link-depot
models), `requirements.txt`, one-command whole-video run,
fresh-copy `make test` TESTS-OK.
