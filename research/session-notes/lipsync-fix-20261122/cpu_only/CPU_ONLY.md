# CPU-ONLY LIPSYNC FINISHING — cost / viability pass

Date: 2026-11-22. Directive: user msg 910, "learn to be cpu only" — no cloud-GPU
spend, no GPU-dependent lanes. Every figure below is a timed run on THIS box,
stated with the segment it was measured on and the load at the time.

**Box:** 4 vCPUs visible, 1.5 shared-CPU allocation, 6 GB RAM. The box is shared
with the rest of the production fleet; during this pass the 1-minute load average
swung from 3.5 to 59.7, and the VM rebooted once mid-pass (killing the first
profile attempt; results were logged incrementally and survived). Absolute wall
times on this box therefore vary by ~2× with neighbour load. Where a number is
load-sensitive, both the raw measurement and the load context are given; anything
derived rather than measured is labelled ESTIMATE.

**Test segment (all tests):** MV-28 "Pull Me Into Your Orbit", S21 / L39
"Until the morning", KEEP take `mv28_s21_t1.mp4` (1248×704, 24 fps), shipped
span take 0.00–3.52 s → song 215.96–217.96 s, 48 output frames (2.0 s of output).
This is the prototype_warp test segment; renderer B (PCHIP frame-map warp) is the
adopted renderer and variant C (B + RIFE synthesis of 18 frames) is the baseline
for the crop test.

---

## 1. Mouth-crop RIFE cost test

**Mouth location.** The prototype carries no landmark data (verified by grep).
Two chroma heuristics for auto-locating the mouth were tried and FAILED —
under this take's warm grade, sampled lipstick and skin have identical R−G
medians (62 vs 62); the failed scripts and their output are kept in `work/`
(`locate_mouth.py`, `locate_mouth2.py`, `mouth_boxes.json` — the JSON is the
FAILED heuristic output, not ground truth). The mouth was located by eye from
zoomed crops of source frames 12, 27 and 84 (the bracketing extremes of the
span): mouth union across the segment = **x 484–565, y 323–368** (1248×704
frame). Crop chosen: **(384, 256)–(640, 448) = 256×192 px** — both dimensions
multiples of 64 (IFNet requirement), ≥64 px margin on every side of the mouth
union, feathered paste-back over 24 px. The crop is 49,152 px = **5.0 %** of the
padded full frame (1280×768).

**Method.** The exact 18 synthesis jobs of variant C (output frames 10–22 and
43–47, same frame pairs, same t values, from `prototype_warp/warp_render_log_rife.json`),
re-run on the crops with the prototype's own runner approach (Practical-RIFE
v4.26, IFNet_HDv3, torch CPU, the two broken training-loss classes stubbed,
inference path unmodified). Synthesized crops were feather-pasted onto renderer
B's nearest frames, producing a full 48-frame crop-variant sequence
(`out_crop_rife/`). Inference-call wall time is what is timed (warm-up excluded).

**Cost.**

| run | per synthesized frame | notes |
|---|---|---|
| Full-frame baseline (prototype, quieter box) | **39.85 s** mean | 717.2 s for the 18 frames = 358.6 CPU-s per output second |
| Crop, standalone run | 38.35 s mean (690.3 s total inference) | load rose through the run, peaking at 51.8 — load-contaminated |
| Crop, matched control | **41.89 s** mean (8 calls) | interleaved with full-frame, alternating order, load logged per call |
| Full-frame, matched control | **75.76 s** mean (8 calls) | same jobs, same hour |

The control is the defensible comparison: **crop speedup = 1.81×**, not the ~20×
the pixel ratio suggests. (Hypothesis, labelled as such: IFNet_HDv3's fixed
multi-scale architecture plus torch thread synchronisation on a throttled
shared-CPU box dominate over raw pixel count.) The full-frame control ran ~1.9×
slower than the prototype's quieter-time baseline, i.e. the box was roughly 2×
slower during this pass; applying the 1.81× ratio to the prototype baseline
gives a load-normalised crop ESTIMATE of ≈22 s per frame.

**Quality — PASS.** Crop-paste vs the full-frame variant C output, same frames:
mean PSNR inside the mouth box **59.46 dB** (worst frame 45.33 dB), mean PSNR
across the whole crop interior **60.65 dB** (`crop_quality.json`). Seam metric:
mean border-step ratio (pasted vs natural gradient) = **1.000** on every frame —
note this metric is weak evidence by construction, since the 24 px feather makes
the border alpha ≈0.02 at the edge row; the PSNR figures and the eye-read carry
the verdict. Eye-read of side-by-side zooms (`work/eye_20_*.png`,
`work/eye_13_*.png`): onset frame 20 (the word "the") — the crop version
preserves the mouth state exactly (open mouth, teeth visible, articulation
indistinguishable from full-frame C); frame 13 (mid-"Until", lips parted) —
likewise identical. Crop synthesis does not degrade the mouth.

**Verdict.** Quality passes; economics do not. A full slow-band span needs 18
synthesized frames per 2.0 s of output: **≈377 CPU-s per output second** at
control rates (≈198 load-normalised ESTIMATE) — an order of magnitude above the
≤30 CPU-s/output-second production bar under every condition measured.
**Crop-RIFE is viable for hero frames only**: ≤3 synthesized frames per hero
line (e.g. the single onset frame) ≈ 66–126 CPU-s per line, one-off. It is not
a span treatment.

Data: `crop_rife_timing.json`, `control_timing.json`, `crop_quality.json`.

---

## 2. Renderer throughput profile (render_warp.py)

Pipeline profiled exactly as the prototype runs it, on the same segment:
decode take span → 96 PNGs (1248×704) → `render_warp.py --mode nearest`
(48 output PNGs at 1280×720) → encode PNG sequence to libx264 CRF 18. Two full
datasets were collected under different load regimes; stage shares are stable
across both, absolute totals are not.

| stage (median of 3) | Run A — heavy load | Run B — post-reboot, load 9→35 |
|---|---|---|
| decode (ffmpeg → PNG) | 171.0 s | 111.2 s |
| map (render_warp.py) | 20.8 s | 22.9 s |
| encode (libx264 CRF 18) | 68.4 s | 37.8 s |
| **total per 2.0 s segment** | **253.9 s** | **174.0 s** |
| per output second | 127.0 CPU-s | 87.0 CPU-s |

**Where the time goes:** decode ≈64 %, encode ≈22 %, map ≈13 % (Run B shares).
The PCHIP map math itself is trivial; the pipeline cost is PNG plumbing and
x264. The map stage's wall time is mostly interpreter/scipy startup plus 48
file copies.

**Wins applied (all verified pixel-safe):**

1. **Parallel segment processing — the one big lever.** 4 pipelines run
   concurrently (segments are independent): wall 288.1 s for 4 segments vs
   677.6 s sequential estimate = **2.35× throughput**, spot frames identical.
   Effective cost at Run B rates: ≈**36 CPU-s per output second**.
2. **Hardlink instead of copy** for the map stage's frame placement
   (`work/render_warp_link.py`, one-line change): map stage median 22.9 → 15.2 s
   (Run B), 20.8 → 11.5 s (Run A iter 0). Pixel-identical by construction.
3. **ffmpeg `-threads 4`** on decode and encode: no gain separable from load
   noise in the medians (Run B optimized total 169.4 s vs baseline 174.0 s),
   but output frames are bit-identical, so it is safe to enable — just don't
   expect it to rescue an oversubscribed box.

**Verification:** optimized vs baseline — **all 48 decoded output frames
md5-identical**, frame counts 48 = 48; parallel copies' spot frames (0/20/47)
identical to the sequential render. Nothing that changes pixels is included in
the "optimized" figures.

**Amortization note:** this profile charges a full 96-frame take decode to one
2 s segment. In production a take's frames are decoded once and reused by every
segment rendered from that take (~5 spans per 10 s take here), cutting the
per-segment decode charge roughly 5×. The standing production configuration is
therefore: decode once per take + hardlink map + 4-way parallel segments.

**Not done (flagged, not hidden):** replacing the PNG intermediates with a
pipe/raw intermediate would attack the largest stage (decode) but changes the
tool's file-based design; it is a redesign, out of scope for a pixel-safe wins
pass, and is the obvious next step if render cost ever gates production.

Data: `profile/profile_results.json`, `profile/profile_runs.jsonl` (Run B),
`profile/profile_runs_contended.jsonl` (Run A).

---

## 3. Forced-alignment timing (for the recommendation table)

Backend = the production aligner, imported unmodified from the sibling
prototype_timing job (torchaudio WAV2VEC2_ASR_BASE_960H + `functional.forced_align`
— the wav2vec2 CTC aligner WhisperX wraps). Model load from cache: 45.3 s wall
(under load). Three repetitions each, `alignment_timing.json`:

| target | segment | wall per run | wall per audio second |
|---|---|---|---|
| take S21 span | 3.9 s | 94.2 / 86.9 / 75.7 s | 19.4–24.2 |
| song L39 span | 2.6 s | 78.6 / 66.5 / 68.4 s | 25.6–30.2 |

So aligning both ends of one 2 s finished span costs ≈160–175 s of wall under
production load, plus one model load per process. That is a once-per-song batch
cost, not a per-render cost, and segments are independent — it parallelizes
across takes exactly like the renderer. Context figure (sibling-measured,
prototype_timing `demucs2.log`, not re-measured here): Demucs stem separation
ran 41 s wall for 11.7 s of audio ≈ 3.6 s per audio second.

---

## 4. Standing recommendation table

Costs are CPU-seconds per second of finished output unless stated, measured on
this box on the MV-28 S21 segment, load context as noted.

| operation | measured cost | verdict |
|---|---|---|
| **PCHIP warp render** (render_warp.py, nearest) | 87–127 per output s single-pipeline; **≈36 effective** with 4-way segment parallelism + per-take decode amortization improving it further | **VIABLE** — the standing renderer. Run segments 4-way parallel; decode once per take; hardlink frame placement. |
| **RIFE slow-band, full-frame** | 359 per output s (prototype, quieter box); ≈682 at this pass's control rates (75.76 s × 9 frames/output-s) | **NOT VIABLE** |
| **RIFE slow-band, mouth-crop** (256×192) | ≈377 per output s at control rates (≈198 load-normalised ESTIMATE); quality PASS (mouth PSNR 59.5 dB, onset eye-read identical) | **VIABLE FOR HEROES ONLY** — ≤3 frames per hero line (≈66–126 CPU-s per line, one-off). Never a span treatment. |
| **Forced alignment** (wav2vec2 CTC, both ends) | 19–30 s wall per audio second per segment under load; ≈160–175 s per 2 s finished span + 45 s model load per process | **VIABLE** as a batch step — run once per song/take set, parallel across segments; budget ~25× realtime under production load. |
| **SyncNet / G8 measurement** | **Not timed in this pass.** The sibling gate_validation job owns the gate; its MV-8 v3 result is on disk (PASS WITH FLAGS, e0 = +0.00 f) but no clean per-master wall time was captured there or here. | **COST MEASUREMENT OWED** — do not quote a figure until someone times a full gate run end-to-end. |

**Bottom line for the CPU-only doctrine:** the adopted pipeline stands as-is —
PCHIP warp is the finisher, alignment is a parallel batch step, and RIFE
survives only as a hero-frame tool (crop version, a few frames per song at
most). Full-frame RIFE and crop-RIFE spans are both dead on this box at any
load level observed. The renderer's real cost driver is PNG plumbing under
neighbour load, and the only large measured win is segment parallelism (2.35×).

---

## Caveats

- All wall times are from a shared, oversubscribed box; load at measurement
  time is stated per figure. Ratios measured inside one interleaved control
  (the 1.81× crop speedup, the 2.35× parallel speedup, stage shares) are the
  load-robust numbers; absolute seconds are planning figures, not guarantees.
- The first profile attempt was killed by a VM reboot mid-run; its incremental
  per-iteration log survived (`profile_runs_contended.jsonl`) and is reported
  as Run A rather than discarded.
- Mouth position for the crop test was located by eye (documented above); a
  production hero-frame workflow needs the singer's mouth located per take the
  same way until a landmark detector exists — budget a human/agent minute, not
  CPU.
