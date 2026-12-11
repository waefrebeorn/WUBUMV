# G8 SYNC GATE — Validation Report (Tier B v1, MAR per-word method)

**Date:** 2026-11-22 · **Gate:** `detection-research/sync_gate.py` (report-only; blocks nothing)
**Spec:** AGGREGATE.md §4 + L25–L31 + §6.8 · **Verdict: METHOD INDICTED — do not promote G8 in this form.**

The gate was built exactly to spec and run over the full 9-master corpus. It FAILs
every delivered (positive) master, cannot separate the rejected (negative) masters
from the delivered ones, and its one sanctioned recalibration destroys what
separation exists. The failure is in the **per-word MAR anchoring model**, not in
face detection: on the classes where faces landmark nearly perfectly, word→edge
anchoring still collapses. Details and numbers below; the SyncNet-only fallback
path is specified at the end.

---

## 1. What was built

`sync_gate.py` implements G8 Tier B v1 as specified:

- Per singing insert on a finished master: MAR series from MediaPipe Face Mesh
  landmarks 13/14 over 61/291, **raw landmark geometry only** (blendshape outputs
  never requested), openness only, never frame-diff.
- Extractor v2: FaceLandmarker (Tasks API, VIDEO mode) at 768 px width (MAR is
  scale-free), plus a YuNet-guided crop IMAGE-mode fallback for frames the
  VIDEO-mode tracker misses (landmarks still pure Face Mesh). Tier 0 YuNet via
  onnxruntime audits face presence on every 6th frame + on landmarker misses.
- Monotonic word→edge assignment, candidate edge = crossing whose peak falls
  within ±0.6 s of the song word onset (SONG_WORDS.json + segment map);
  calibrated error e′ = e − e₀; per-insert bias (median e′), late share (>+1f),
  early share (<−3f), MAD scatter, Theil–Sen drift, window jumps ≥2f from
  MAR line-window medians (labelled `source=mar_windows`); gap score =
  closed-lip fraction in song-silent gaps ≥0.5 s excluding 3f before next onset.
- Coverage law (≥80% scored / 60–80% capped WARN / <60% INCONCLUSIVE; cover
  slots listed, never scored) and CineQC composition (any insert FAIL → master
  FAIL; any WARN/INCONCLUSIVE → PASS WITH FLAGS). Outputs `sync_gate.json` +
  GATE_LOG-ready text section per master.
- MAR caches are checkpointed every 250 frames and resumable — this VM reboots
  and reaps long processes; without checkpointing the corpus could not have
  been measured at all.

**Deviations (all declared in script header + output JSON):** Tier 2 SyncNet
SKIPPED in v1 (window jumps from MAR windows, labelled); envelope cross-check
uses the master **mix** (no Demucs stems cached for the corpus), labelled
`mix_envelope`; landmarking at 768 px width, recorded per output; MV-2 has no
segment map on disk → spec's line-grouping fallback (gap ≥0.9 s) with the
2026-11-12 redo word grid used for both v6 and v7 (same grid = honest A/B;
v7's picture is the Q6 base kept after the caption verdict, per
LYRICS_REDO_NOTES.md); MV-8 segment maps mark all scenes sing (wordless scenes
drop out via the gate's NO WORDS path).

## 2. Phase 0 — synthetic controls (MV-8 v3 inserts): **FAIL, 1/6**

Controls on the two best-covered ≥8 s inserts that exist (H2-B, FH-A). Note
first: **no MV-8 v3 insert reaches the 60% coverage floor at ≥8 s in master
context** (best 0.556) — the controls ran on the best material that exists,
with coverage recomputed on the isolated clips.

| Control | Expected | Recovered | Verdict |
|---|---|---|---|
| A (H2-B) shift +2f | Δbias +2.0f | **+2.29f** (clip cov 0.78, 7/9 anchored) | PASS |
| A shift −2f | Δbias −2.0f | unscored — coverage collapsed 0.78 → 0.44 (anchor set changed) | FAIL |
| A warp 1.02× | Δdrift −5.61f | −1.04f (sign ✓, magnitude under-recovered) | FAIL |
| A warp 0.98× | Δdrift +5.84f | +3.80f (sign ✓, magnitude under-recovered) | FAIL |
| B (FH-A) shift +2f | Δbias +2.0f | unscored — clip coverage 0.45 (5/11 anchored) | FAIL |
| B shift −2f | Δbias −2.0f | unscored — coverage 0.45 | FAIL |

Anatomy: where ≥7 words anchor on a short insert, the estimator **does** track
a +2f shift inside tolerance. But (a) a −2f shift changes which words anchor
and the measurement evaporates; (b) drift resolution is far below the noise
floor (the *unwarped* insert reads −5.0f of spurious drift; per-word scatter
on cartoon material runs MAD ≈ 9f, so a 5.6f end-to-end slope is inside the
noise); (c) insert B cannot be scored at all. B's unscored raw biases did move
monotonically with the injected shifts (plain −1.79f, +2f → +0.85f, −2f →
−2.88f) — signal exists below the coverage floor, but the gate's own law
correctly refuses to score it.

An estimator v3 experiment (3-frame median filter + presence-gated edges) was
tried once and **reverted**: it destroyed narrow mouth excursions and cut
coverage further (FH-A 0.45 → 0.18). All corpus numbers below are estimator v2,
the configuration Phase 0 measured.

## 3. Phase 1 — calibration on positives: **FAIL**

House zero from pooled positives: **e₀(MAR) = +1.09f**, **e₀(envelope) =
+0.72f**, **house e₀ = +0.905f** (median of the two method estimates).

### 3.1 Face-detection rate PER CHARACTER CLASS (the named single point of failure)

| Master | Class | Role | FaceMesh presence | YuNet presence | Singing inserts | Scored | Mean coverage |
|---|---|---|---|---|---|---|---|
| MV-8 v3 | stylised-cartoon | positive | **0.345** | 0.472 | 10 | 2 | 0.438 |
| MV-8 v2 | stylised-cartoon | negative | 0.634 | 0.776 | 11 | 4 | 0.458 |
| MV-7 rebuild2 | stylised-anime | positive | **0.963** | 0.985 | 59 | 24 | 0.553 |
| MV-5 v4 | photorealish-ai-human | positive | 0.694 | 0.914 | 29 | 1 | 0.236 |
| MV-2 v7 | photorealish-ai-human | positive | **0.955** | 0.963 | 22 | 2 | 0.376 |
| MV-23 | photorealish-likeness | positive | 0.856 | 0.974 | 24 | 1 | 0.384 |
| MV-29 | photorealish-likeness | positive | 0.736 | 0.884 | 23 | 2 | 0.389 |
| MV-5 v3 | photorealish-ai-human | negative | 0.662 | 0.877 | 29 | 1 | 0.269 |
| MV-2 v6 | photorealish-ai-human | negative | 0.953 | 0.959 | 22 | 5 | 0.408 |

Reading: detection is **not** the binding constraint except on stylised-cartoon
MV-8 v3 (0.345 — the YuNet-crop fallback doubled v1's 0.161 but cartoon faces
still defeat the tracker; interestingly the rejected v2 cut's takes landmark
far better, 0.634). On anime and photorealish material presence is 0.85–0.96 —
and anchoring *still* collapses (MV-5 v4: 1/29 inserts scored at 0.694
presence; MV-2 v7: 2/22 at 0.955). **The single point of failure moved: it is
the per-word rising-edge anchoring model.** Sustained-vowel singing (the MV-2
crooner, MV-5's held lines) does not produce one clean MAR rising edge per
word; continuous cartoon mouth-flap produces too many. Either way the
monotonic matcher starves or scatters.

### 3.2 Phase 1 pass bar — NOT MET

Bar: ≥90% of scored positive inserts PASS, no positive master FAILs.
Result at house e₀ with spec bands: **32 scored positive inserts, PASS share
0.0 (zero)**, and **all six positive masters FAIL** (MV-8 v3, MV-7 rebuild2,
MV-5 v4 — delivered flag verified on disk before the run — MV-2 v7, MV-23,
MV-29). Representative scored inserts: MV-29 S01 bias −14.18f / early share
1.00 (a consistent −14f lock — matcher riding the previous phrase's edges at
the ±0.6 s window edge, or a genuinely mis-timed insert; either way unusable
as a gate reading); MV-7 S01a bias +7.92f / late share 1.00 while S01a-occ3
reads −6.36f — **per-insert bias changes sign within one master**, so no
single e₀ can centre it; MV-5 v4 S22 bias −3.86f / early share 0.67 against
MV-2 v7's ending inserts at ≈ +1.5f late — opposite-signed systematics across
masters.

### 3.3 Gap-score distribution

Pooled over all 9 masters: n = 54 inserts with measurable gaps, median
**0.545**, range 0.0–1.0, only 26% ≥ the 0.80 PASS line. Positives and
negatives interleave completely (negative MV-5 v3 posts five scores ≥0.83
including three 1.0s; positive MV-8 v3 maxes at 0.72). The gap score does not
separate delivered from rejected material either.

## 4. Phase 2 — separation on negatives: **FAIL**

Bar: every negative master FAILs, ≥1 insert FAIL each, MV-2 v6 strictly worse
than v7 on median |e′| AND late share.

- Negatives do all FAIL (MV-8 v2: 4 scored inserts, biases −2.2f…−9.8f,
  systematically earlier than v3's matched inserts; MV-5 v3: S01 FAIL; MV-2
  v6: 5 scored inserts FAIL) — but trivially, since everything FAILs.
- MV-2 A/B: median |e′| v6 **3.97f** vs v7 **2.75f** (v6 worse ✓); late share
  v6 **0.28** vs v7 **0.43** (v6 *better* ✗). Strict-worse conjunction:
  **false**. Caveat recorded: v6/v7 share most picture (v7 = caption redo on
  the Q6 base); their two common scored inserts (L21/L22) read nearly
  identically, and the scored subsets are tiny (5 vs 2 inserts).

### 4.1 The one sanctioned recalibration — spent, still FAIL

FAIL lines moved to positives' worst observed + margin (bias 15.09f → FAIL
>15.59f; scatter MAD 8.97f → >9.47f; drift 17.93f → >18.43f; late/early share
worst 1.00 → FAIL line saturates at 1.0; gap worst 0.69 → FAIL <0.64), PASS/
WARN lines unchanged, same e₀, one re-run:

- Phase 1: positive master FAILs eliminated (all PASS WITH FLAGS), but scored
  insert PASS share is still **0.0** (the worst inserts are WARN, not PASS) —
  bar unmet.
- Phase 2: negative **MV-5 v3 flips to PASS WITH FLAGS** — separation
  destroyed; MV-2 strict-worse still false — bar unmet.

Per protocol, tuning stops here.

## 5. Verdict and the fallback path

**The MAR per-word anchoring method (G8 Tier B v1 as specified) is indicted
on this corpus.** It is not a detection problem and not a band problem: the
statistic itself — one MAR rising edge per song word, matched monotonically —
does not exist reliably in AI-generated singing (sustained vowels, continuous
flap, non-syllabic mouth motion), and where edges do match, per-word error
scatter (MAD up to 9f) swamps the ±1–2f effects the gate exists to catch.
Secondary findings: the mix-audio envelope cross-check is not a corroborator
(offsets swing ±13f against MAR on identical spans — music envelope ≠ mouth);
the gap score does not separate versions.

**What the measurement did prove usable:**
- Face-presence auditing (YuNet + FaceMesh rates per class) is reliable and
  cheap — keep as a Tier 0/1 *coverage* report.
- On short inserts with ≥7 anchored words, MAR bias tracked a known +2f shift
  to +2.29f. A *bias-only, high-coverage-inserts-only* MAR reading may serve
  as an advisory signal, never a gate.

**SyncNet-only fallback (the spec's designated path):** promote Tier 2 to the
primary estimator — windowed SyncNet (or equivalent AV-offset) confidence +
offset per 1–2 s window over each singing insert, median offset = insert
bias, window-offset steps = jumps; keep this gate's coverage law, verdict
composition, e₀ calibration protocol, and Phase 0/1/2 validation harness
unchanged (the drivers in this directory are estimator-agnostic below the
MAR layer). CPU-only per standing doctrine: SyncNet-SyncScore class models
run at well under real-time on CPU at 25 fps crops; measure cost per second
of output before adopting, per the CPU-only rule. Until that build validates,
**G8 remains report-only and blocks nothing** — which is its current status.

## 6. Environment notes (for whoever resumes this)

- mediapipe 1.2.3 has no legacy `mp.solutions`; the script uses the Tasks API
  (`face_landmarker.task` in detection-research/). The Tasks C library needs
  libEGL/libGLESv2, which VM reboots wipe from apt — durable copies live in
  `gate_validation/syslibs/` and every driver here sets `LD_LIBRARY_PATH`.
- Working venv: `gate_validation/venv` (--system-site-packages, numpy pinned
  1.26.4 — mediapipe's numpy 2.x breaks system scipy).
- Throughput on this throttled shared VM: ~40–250 ms/frame effective,
  wildly load-dependent; the 9-master corpus (≈41k frames) took ~5 h of
  grinding across repeated VM reboots, all of it recoverable only because of
  the 250-frame cache checkpoints.
- Reproduce: `venv/bin/python calibrate.py` (calibration + phase scoring from
  caches, ~1 min), `venv/bin/python recalibrate.py`, `venv/bin/python
  phase0.py`. Per-master calibrated outputs: `sync_gate_<id>.json` beside
  this report; full raw/cal/recal JSON + text in `results/`.
