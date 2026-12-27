# 47 — No scene reuse: coverage from unused footage only (2026-12-27)

User verdict on MV-22 smooth: "spaghetti has bad scene reuse,
but lipsync is way way way better." Both halves measured true.

## The bug

Coverage for REJECTED scenes picked master instrumental spans
(S07 ← S02, S21 ← S19, S25 ← S18). Each source was used once
*as coverage*, so the bookkeeping called it unique — but every
instrumental span already appears in the assembly at its own
position. The viewer sees the scene twice. "Unique among
coverage" is not unique in the video.

## The audit (measure what the viewer sees)

`tools/c11/duplicate_audit.py`: d-hash (9x8 gradient, 64 bit)
every 0.5s of the assembled video, chain near-duplicate frame
pairs separated by >4s into duplicate spans. Exit 4 on reuse.

Calibrated on MV-22 smooth: the three reused spans chained at
mean dhash distance 1.9–3.2/64 (8.0–14.5s replayed at
41.5–47.0s; 116.0–123.5s at 128.5–135.5s; 108.0–116.0s at
163.0–174.5s, the last time-morphed +46%). Nearest
similar-but-different shots (S06 chef vs pasta machine, same
set) sat at 6.7/64. Threshold 6/64 separates replay from
similar framing. `fix_whole_mv.py` now runs the audit on every
assembly and writes the verdict into the all-scene table.

## The fix (code, `fix_whole_mv.py`)

- Master spans are NEVER coverage again.
- Coverage inventory = take footage the assembly does not
  show, with ASR evidence it is wordless (no wrong-lyric
  mouth): PASS-scene takes outside the framemap interval the
  assembly shows and outside take-ASR words (+0.3s margin);
  alternate takes never substituted, outside their ASR words.
  REJECTED/instrumental scene takes are blocked whole — the
  master span's offset inside the take is unmeasured, so no
  part is provably unseen.
- A hole is filled with a montage of unique pieces, each
  allocated once ever across the whole video, adjacent pieces
  from different source scenes (varied framing, no jump pop),
  neighbour assembly scenes excluded, per-piece time-morph
  ratio 0.85–1.18 (near-natural speed; never one span
  stretched to fill, never replayed).
- Coverage assignment is deferred until all scene verdicts are
  known — inventory needs every PASS framemap.
- Smoothness gate applies to coverage clips too (piece cuts
  excluded). Sync hard gate unchanged; coverage is never
  PASS, never claimed synced.
- Exhaustion: master timing kept and labelled REJECTED in the
  table. Reuse is never the fallback.

## MV-22 result

Inventory: 12 unique wordless segments, 32.5s. All three
holes filled, no master fallback needed:
- S07 (5.34s): S15 tail @7.2s + S14 tail @6.6s, x1.05
- S21 (7.28s): S09 tail @5.6s + S16 tail @7.0s, x1.05
- S25 (11.86s): S22 + S10-t2 + S11 + S12 + S08 tails, x1.05
Whole MV-22: PASS 19/22, thirds 6/7 - 7/7 - 6/8 (sync gate
unchanged), assembled smoothness rep 0.011 pop 0.001
freeze-run 5 [smooth], **duplicate audit CLEAN** (was 3
replayed spans). Coverage scenes smooth individually
(rep 0.003-0.009). REJECTED scenes remain REJECTED, coverage
labelled not synced, never PASS.

Allocator/render lessons measured en route: greedy full-length
pieces stranded S25 (shorten to leave a usable final piece);
minterpolate never extrapolates past the last source frame
(tpad clone gives it frames; fps dup fails smoothness);
segment bounds must survive allocation mutation or the render
pad clamp truncates pieces; rendered duration is validated
against the hole before coverage is accepted.
