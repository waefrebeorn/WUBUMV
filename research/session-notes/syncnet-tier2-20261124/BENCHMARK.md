# SyncNet Tier-2 — CPU benchmark + promotion decision

**Date:** 2026-11-24 · **Question:** promote Tier-2 SyncNet to PRIMARY lip-sync
estimator for gate G8 (MAR per-word method failed validation 2026-11-22,
gate report-only since), CPU-cost first.
**Verdict: DO NOT PROMOTE. Both prongs of the decision rule fail.**
SyncNet runs correctly on this box (proven on real speech, §3) but extracts
**no AV-sync signal from AI-generated singing takes** — its distance surface
is flat on our material, so offsets are noise and good/bad takes do not
separate. It is also too slow as run: ~3× realtime for the estimator alone,
~7× realtime for the full per-take pipeline, against a ≤2× realtime bar.

---

## 1. What was run

- **Implementation:** canonical SyncNet — `joonson/syncnet_python` (Chung &
  Zisserman), weights `syncnet_v2.model` (40,783,872 B, Oxford VGG source),
  vendored at `vendor/syncnet_python/`. No SyncNet code existed on this box
  before this benchmark: G8's `sync_gate.py` skipped Tier 2 in v1 and the
  lipsync prototypes were timing/warp only. This benchmark is the first
  SyncNet build here.
- **Preprocessing:** syncnet_python's `run_pipeline.py` crop stage replicated
  exactly (25 fps, face track, medfilt-13 box smoothing, crop_scale 0.4,
  224×224 crops, clip's own audio), with S3FD replaced by the house YuNet
  detector (`detection-research/face_detection_yunet_2023mar.onnx` — the same
  model G8 uses). Harness: `work/preproc.py`; driver: `work/bench.py`;
  curves: `work/curves.py`; raw numbers: `work/results.json`.
- **Runtime:** `~/workspace/tools/lipsync-proto-venv` (torch 2.8.0 CPU,
  4 threads), AMD EPYC 9D64, this VM's standing throttle (1.5 shared CPUs).
  `vshift=15` (±15 frames = ±600 ms search), `batch_size=20` (upstream
  defaults). Model load: 0.43 s wall — negligible, paid once per gate run.

## 2. Test set

| Clip | Source | Ground truth |
|---|---|---|
| mv34_s07 | MV-34 take S07 t1, md5 `0ff653470b17fb05859df76f4d846228` | KEEP, G7 1.0 — all 4 Pre-Chorus lines verbatim; delivered master, gate-passed sync |
| mv34_s08 | MV-34 take S08 t2, md5 `47640f7b99037e75872b6259a51bf18a` | KEEP, G7 1.0 — Chorus take of the delivered master |
| mv34_s09 | MV-34 take S09 t2, md5 `7b58b4b57a25acc56859a5ab0046b5ae` | KEEP, G7 1.0 — delivered master |
| mv34_s08_shift200 | S08 take, audio delayed +200 ms (video untouched) | Injected-offset control: a working estimator must move its argmin ≈5 frames |
| mv32_fix1_bad | MV-32 **fix1** master, t=121–131 s window | Known-bad sync: fix1 was REJECTED by the user (msg 979) — worst local warp 20.32×, "words not hitting context rhythm". Window chosen for the largest, most persistent face in the master (YuNet probe: ~460–477 px faces at 122–126 s, track coverage 1.0, mean face 355 px — the best test conditions in the file) |
| example | syncnet_python's `example.avi` (real BBC speech) | Harness sanity control |

Face tracks: coverage 0.89–1.0 on every clip; mean face size 162–355 px.
Detection/coverage is not the variable — the same failure pattern as MAR,
one layer deeper.

## 3. Harness sanity — the model works on real speech

`example.avi` through the identical pipeline: **offset +3 frames,
confidence 9.196**, distance curve with a deep sharp minimum (5.74 against a
~15.7 plateau). SyncNet + this harness + these weights measure AV sync
correctly on the material SyncNet was trained on. What follows is therefore
a property of our material, not of the build.

## 4. Results — no separation

| Clip | Offset (frames @25 fps) | Confidence | Curve range over ±15 shifts |
|---|---|---|---|
| mv34_s07 (good) | −13 | 0.438 | — (flat class) |
| mv34_s08 (good) | −12 | 0.356 | **11.27 – 11.85 (Δ 0.58)** |
| mv34_s09 (good) | −15 (railed) | 0.402 | — (flat class) |
| mv34_s08_shift200 (control) | −15 (railed) | 0.363 | **11.27 – 11.85 (Δ 0.58)** |
| mv32_fix1_bad (bad) | −15 (railed) | **0.433** | — (flat class) |
| example (real speech) | +3 | **9.196** | 5.74 – 16.20 (Δ 10.46) |

- The good takes' distance curves are **flat**: across the full ±600 ms
  search the mean AV distance varies by ~0.6 (vs 10.5 on real speech). There
  is no sync peak to find; the reported "offsets" (−12…−15, three of five
  railed at the search boundary) are argmins of a shallow noise slope.
- The injected +200 ms shift is **not recovered**: base −12 → shifted −15,
  a 3-frame wander on a flat curve that rails at the window edge, at
  unchanged confidence (0.356 → 0.363). A +5-frame peak shift is what a
  working estimator shows (cf. the example's peak).
- The known-bad take reads **confidence 0.433 — higher than two of the three
  known-good takes**. Any threshold that passes the good takes passes the
  bad one; any threshold that fails the bad one fails the goods. Separation
  is not weak, it is absent (and inverted on this sample).
- Interpretation: SyncNet's embeddings encode phoneme-level mouth-shape
  correlation learned from real human speech. AI-generated singing faces —
  the same sustained-vowel / continuous-flap mouth motion that starved the
  MAR edge matcher — do not carry that correlation at a measurable level,
  and the music bed further dilutes it. This is the MAR indictment one
  level down: **the statistic itself does not exist in this material**, for
  either estimator.

## 5. Cost — over the bar even before separation

Per 10 s take, this box, CPU only (wall / CPU-seconds):

| Stage | Wall | CPU | × realtime (wall) |
|---|---|---|---|
| Preproc: frame+audio extract | 2.7–4.4 s | — | |
| Preproc: YuNet detect, 250 frames @720p | 26.2–29.6 s | — | |
| Preproc: crop + mux | 2.9–4.3 s | — | |
| **Preproc total** | **35.7–38.3 s** | 39.8–44.8 s | **~3.7×** |
| **SyncNet evaluate** (their ffmpeg extract + forward + offset) | **29.4–38.5 s** | 39.8–50.8 s | **2.9–3.8×** |
| **Full pipeline per take** | **65–74 s** | ~85–95 s | **~7×** |

Notes: evaluate wall includes upstream's single-threaded ffmpeg frame
extraction; detection cost is resolution-scalable and house practice (G8)
already audits YuNet sparsely — but no accounting gets the estimator under
the ≤2× realtime bar on this box, and §4 makes the accounting moot.

## 6. Decision

**SyncNet Tier-2 is NOT promoted.** Per the decision rule, both conditions
failed (cost >2× realtime; scores do not separate good from bad), so
`~/workspace/custom-skills/slopcannon/SKILL.md` is **unchanged**:

- G8 stays **report-only, blocks nothing** (its status since 2026-11-22).
- MAR per-word stays **failed / indicted** (VALIDATION.md, lipsync-fix-20261122).
- SyncNet Tier-2 joins it as **measured and rejected on this material**
  (this file). Do not re-run this experiment expecting a different answer
  unless the material class changes (e.g. real recorded faces) — the
  control proves the instrument, the flat curves condemn the pairing.
- The standing sync authority remains what production already uses:
  forced alignment of the take's own audio + the capped-QP warp histogram
  gate + human playback verdict. Face-presence auditing (YuNet/FaceMesh
  rates) remains valid as a coverage report, as the MAR validation found.

Reproduce: `work/preproc.py` per clip, then `work/bench.py` /
`work/curves.py` with the proto venv python; weights + code vendored in
`vendor/syncnet_python/` (data/syncnet_v2.model, data/example.avi).
