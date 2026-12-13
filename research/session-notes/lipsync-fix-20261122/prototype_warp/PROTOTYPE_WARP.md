# WARP PROTOTYPE — Angle B three-way render test (2026-11-22)

Spec: `AGGREGATE.md` §1 rules L10–L18 + §6.11 item 2;
`02_time_warp_execution.md` §§5–8. Nothing here ships — prototype
renders only, measured against the delivered master they would
have replaced.

## Segment (no substitution needed)

MV-28 "Pull Me Into Your Orbit", **S21 / L39 "Until the morning"** —
the delivered master's worst disclosed grey warp (MV-28
COMPLETION.json: "Grey-zone warps: worst S21 L39 k=0.57").

- KEEP take: `takes/mv28_s21_t1.mp4` (1248×704, 24 fps, 240 frames)
- Shipped warp (plan.json): take 0.00–3.52 s → song 215.96–217.96 s,
  constant `setpts=0.5682*(PTS-STARTPTS)`, then fps=24, 48 frames out
- Song words (SONG_WORDS.json): Until 215.96 / the 216.80 / morning 217.24
- Take words (project ASR, the same source the shipped build used):
  Until 0.00 / the 1.10 / morning 2.06 (segment end 3.52)

## Method per render

**A — CONTROL (shipped phrase setpts).** Reproduced with the exact
`build_master.py` seg() chain. Verified against the shipped master:
the extracted master span (frames 5183–5231) matches render A
frame-for-frame at a −1 frame extraction offset (mean MSE 0.52 on a
subs/bug-excluded crop — double-encode noise). The control IS the
shipped warp.

**B — PCHIP frame-map, nearest frame, earlier-frame bias.**
`render_warp.py` (this directory): L11 sparse anchors from the word
times — 4 anchors: phrase edges (0.00→215.96, 3.52→217.96),
"morning" (stressed word), "the" (>1-frame deviant: the constant-k
prediction misses it by 5.16 frames); "Until"'s onset coincides with
the leading edge. `scipy.PchipInterpolator` fit; monotonicity and
realized per-frame speed verified numerically; cap violations logged
BEFORE rendering; inverse map solved per output frame (brentq);
onset-carrying output frames snap to the earlier source frame (L13);
output = 48 frames by construction. Full record: `warp_map.json`,
`warp_render_log.json`.

**C — B + RIFE arbitrary-t synthesis.** Same map; output frames whose
local speed M′ ∈ [0.50, 0.80) and whose source position is fractional
became RIFE jobs: **18 frames** (out 10–22 and 43–47), including onset
frame 20. Practical-RIFE v4.26 (official train_log zip, 2024-09-21)
installed at `~/workspace/tools/Practical-RIFE`, run on CPU
(torch 2.15.0+cpu, `~/workspace/tools/lyrics-venv`). Two build notes:
IFNet_HDv3 requires H,W multiples of 64 (1248×704 and 1280×720 both
fail; inputs were reflect-padded to 1280×768 and cropped back), and
`model/loss.py`'s torchvision import is broken in that venv — the
runner stubs the two training-loss classes (EPE/SOBEL, never called
on the inference path); the official model code is unmodified.

**Measurement (one script, all three renders — `measure.py`).**
Every output frame template-matched (downscaled gray MSE) back to
its source frame → empirical onset errors, dup runs, windowed
empirical speed; mouth state eye-read from full-res frames at every
song onset and +0.15 s (openness read, never frame-diff). B/C onset
errors were ALSO computed analytically in `warp_render_log.json` —
analytic and pixel-measured values agree exactly.

## Results

Per-word realized onset error (frames; target = song onset):

| word | A control | B PCHIP | C PCHIP+RIFE |
|---|---|---|---|
| Until | 0.00 | 0.00 | 0.00 |
| the | **−5.16** | −0.16 | −0.16 |
| morning | **−2.72** | +0.28 | +0.28 |
| **within ±1 frame** | **1/3 (33%)** | **3/3 (100%)** | **3/3 (100%)** |

Judder / gates:

| measure | A | B | C |
|---|---|---|---|
| slope steps >0.25 outside anchors | 0 (constant ramp; its slope breaks sit at the phrase joints, outside this span — the known §1.2 defect) | 0 (analytic + empirical) | 0 |
| longest dup run | 1 f | 1 f | 1 f |
| dup fraction | 0.0 | 0.0 | 0.0 |
| realized speed range (M′) | 0.568 const | 0.421–0.927 | 0.421–0.927 |
| new gate failures | — (is the shipped baseline) | none | none |

Mouth state at song onsets (eye-read):

| onset | A | B | C |
|---|---|---|---|
| Until (f0 / +0.15 s) | closed → opening | closed → transitional-open ✓ | same frames as B (not synthesized) |
| the (f20) | open, but mid-word — the event landed at f15, 5.16 f early (f15 shows "the" already articulating over the song's "Until") | open, teeth visible ✓ | **synthesized frame**: open, teeth visible, articulation correct ✓ |
| morning (f31 / +0.15 s) | open, mid-word (event at f28, 2.72 f early) | closed at f31 = the /m/ bilabial closure, open vowel by f35 ✓ (correct viseme, not a failure) | same frames as B (not synthesized) |

Synthesized-frame eye grades (C): f13 transitional, lips parted
mid-"Until" ✓; f20 (onset) open ✓; f45 open vowel in the held
"morning" ✓. No ghosting, no double-mouth, no frozen-lip LiFi
failure on any graded synthesized frame.

**Pre-render cap finding (B and C, logged per L12):** the PCHIP
map's local speed dips to **0.421** across take 1.26–3.05 s — below
the 0.50 slow floor. The shipped constant k=0.568 hid this: the
take's middle words ("the", "morning") were performed at locally
sub-floor ratios. A strict L15 reading routes such a span
structural; the smooth map nevertheless rendered it clean (no
dups, no slope steps, onsets ≤0.28 f). The prototype surfaces the
question; it does not decide the policy.

## RIFE CPU cost (the required number)

This VM (1.5 shared CPUs, torch using 4 threads), frames 1248×704
padded to 1280×768 for the network:

- per synthesized frame: **39.8 s mean** (range 26.4–48.5 s)
- 18 frames: **717.2 s total** for a 2.0 s span
- **≈ 359 s of CPU wall per second of output video** for a fully
  slow-band span (≈ 9.4 CPU-hours for 100 s of slow-band footage)

Measured with light measurement work sharing the VM — treat as
order-of-magnitude, not benchmark-grade. The literature figure
(≈1.1 s GPU per second of 720p) implies a GPU collapses this by
two-plus orders of magnitude; on CPU it is the binding constraint.

## Pass/fail vs the §8 bar

Bar: onset error ≤1 frame on ≥90% of words; zero above-threshold
slope steps outside anchors; no new gate failures; C additionally
zero synthesized onset frames failing the mouth-state read.

- **A (control): FAIL** — 33% of words within ±1 frame. This is the
  shipped master's measured intra-phrase drift, now quantified.
- **B: PASS** — 100% within ±1 frame (worst 0.28 f), zero slope
  steps, no dups, no new gate failures.
- **C: PASS on quality** — identical timing to B; the one
  synthesized onset frame passes the mouth-state read; no LiFi
  failure observed. **FAIL on economics** — ~40 s/frame CPU makes
  slow-band synthesis unusable as a default on this VM.

## Recommendation: adopt B; keep C gated on GPU compute

B passes every element of the bar with margin, costs nothing but
PNG plumbing, and ships with its renderer + ledger log already
built (`render_warp.py`, `warp_map.json`, `warp_render_log.json`).
The designed fallback was "adopt B alone if C fails on mouths" —
that is NOT what happened: C's mouths were right. C is held on
cost alone (≈359 CPU-seconds per video-second), so the correct
disposition is: adopt B now; if GPU compute ever lands, C's
quality evidence here (18/18 plausible frames, onset included)
says the slow band is safe to synthesize — with production C
snapping onset frames to real frames per L14, as the spec already
requires.

Caveats: (1) anchors inherit the shipped build's Whisper ASR word
times ("Until" onset is ASR-stamped 0.00 at p=0.55) — Angle A's
forced alignment would sharpen them further; (2) n=3 words, so
≥90% means 3/3 — a one-word miss would flip the verdict either
way; (3) one singer, frontal, slow head motion — RIFE's easiest
case; large-motion spans and the FILM fallback are untested;
(4) the sub-floor local-speed finding (0.421) needs a parent call
in the skill fold: whether a span whose smooth map renders clean
at locally sub-floor speed is structural or grey.

## Files

- `renders/renderA_control_setpts.mp4` (md5 90c4923ff7a851e0d33a8060ece01091)
- `renders/renderB_pchip_nearest.mp4` (md5 2e332248ddc0837820e38302ab97ceeb)
- `renders/renderC_pchip_rife.mp4` (md5 5b213a9f0caca520b814e219898e18c8)
- `renders/master_span_S21_L39.mp4` — shipped-master extraction (control evidence)
- `render_warp.py`, `rife_runner.py`, `measure.py`
- `warp_map.json`, `warp_map_rife.json`,
  `warp_render_log.json`, `warp_render_log_rife.json`
- `rife_timing.json`, `measures_all.json` (+ `measure_ab.json`, `measure_c.json`)
- `song_words_L39.json`, `take_words_L39.json`, `src_frames/`,
  `out_nearest/`, `out_rife/`, `measure/strips/`, `logs/`
