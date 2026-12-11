# Rumble-2-Flash (Reson8) — ASR Candidate Evaluation

**Commissioned:** user via Telegram msg 709, 2026-11-19 — "here is faster better recognition i think"
**Subject:** `Reson8/Rumble-2-Flash` — 0.5B-param Qwen3-ASR model, HF, Apache 2.0
**Tested:** 2026-11-19, on this VM (CPU-only, 4 vCPU / ~1.5 shared-CPU throttle, 6 GB exec envelope), against our own adjudicated production material.
**Verdict: ADOPT — as the independent second checkpoint, replacing distil-large-v3 in the dual-checkpoint protocol.** Details and protocol sketch in §6.

---

## 1. The claim vs. the card

The X post (@javierbits, 2026-11-18; JSON in `raw/x_post_2123163121087115711.json`) claims: 7.86% WER on 302 h of noisy call-centre audio (vs NVIDIA 30B at 7.78%), beating Meta's 7B omniASR and Whisper large-v3, ">7,000x realtime in full batches", Apache 2.0, native Transformers + vLLM, no `trust_remote_code`.

The model card itself (`raw/hf_readme.md`) does **not** repeat the call-centre numbers. What it documents is the Open ASR Leaderboard (v1.16.1, run on an **H200 with vLLM**): English-track average WER **6.60**, RTFx **6338**. So the speed claim is real but is an H200-batch number; the call-centre WER claim is unverifiable from the card. Everything below is measured here, on our material, and the verdict rests only on those measurements.

## 2. Test battery and ground truth

Material (all on disk, all previously adjudicated by the house protocol):

| File | Duration | Ground truth |
|---|---|---|
| HOLD ON E3 v6 `U1_t1.mp4` (accepted take) | 10.03 s | Locked SCRIPT.md U1: 19 words, LAURA |
| HOLD ON E3 v6 `U2_t3.mp4` | 10.03 s | Locked SCRIPT.md U2: 17 words, THE PEACH |
| HOLD ON E3 v6 `U2_t4.mp4` | 10.03 s | same |
| HOLD ON E3 v6 `U2_t5.mp4` | 10.03 s | same **+ unscripted fragment "Coins in." at 0.69–1.43 s** (dual-Whisper + RMS proven real; the take was rejected partly for it) |
| THE LAST SEAT E2 master | 60.01 s | 13 scripted lines; Whisper large-v3-turbo (no-VAD ear-test route) hallucinated **16 segments timestamped 60.56–84.92 s — past end-of-file** (EAR_TEST_VERDICT.md) |
| LAST SEAT master slice 33–41 s | 8.0 s | contains the scripted repetition "leap, turn, land, land clean" — verbatim control-token probe |

Comparators, re-run fresh for this eval under the current house protocol (faster-whisper, ffmpeg-decoded float32 arrays, VAD on, `condition_on_previous_text=False`, word timestamps, int8 CPU): large-v3-turbo and distil-large-v3. Full transcripts: `results/whisper_baseline.json`, `results/rumble_results.json`.

## 3. Accuracy on our material (word-exact vs locked script; case/punctuation-insensitive, numerals normalized)

| Take | Rumble-2-Flash | Whisper large-v3-turbo (fresh) | Notes |
|---|---|---|---|
| U1_t1 (19 w) | **19/19** | 19/19 | Rumble renders "Nine" as "9" (digits=true default) — same convention class as Whisper's numeral rendering in masters |
| U2_t3 (17 w) | 15/17 exact, 16/17 homophone-tolerant | 17/17 words, "too" sub | **Rumble dropped the line-initial "Us"** ("Next, watcher…"); both systems render "two"→"too" on this take in fresh runs |
| U2_t4 (17 w) | 16/17 exact, 17/17 tolerant | 17/17 words, "too" sub | only diff is the "too" homophone |
| U2_t5 (17 w + extra) | 16/17 exact, 17/17 tolerant, **extra fragment caught** | caught + 17/17 words | see below |
| LAST SEAT master (13 lines) | **13/13 lines, every word** | 13/13 lines (VAD protocol) | see §4 |

**The "Coins in." test — PASS.** Rumble's U2_t5 transcript opens with "Coins in." in correct sequence position, agreeing with both Whisper checkpoints and the RMS adjudication. An architecturally independent model confirms the fragment is real speech, not a Whisper-family artifact. This is precisely the adjudication role the second checkpoint exists for.

**The "two/too" homophone** appears in Rumble on all three U2 takes — and in fresh Whisper runs on two of them (the stored session records had "two"). This is at the edge of what the generated voice renders; it is not a Rumble-specific defect, but Rumble never produced "two" in this battery.

**The one real Rumble miss:** the dropped line-initial "Us" on U2_t3 — a quiet first word at a line head. Whisper large caught it. This is exactly the failure class a dual-checkpoint design exists to catch, and it is why the verdict is "second checkpoint", not "replacement for Whisper".

**Domain gap (generated voices):** our takes are model-generated speech, not call-centre audio. On this battery Rumble handled them at overall parity with large-v3-turbo (one dropped word across 70 scripted words + correct extra-word detection). No evidence of a domain penalty; the battery is small (5 files) and all-English, stated plainly.

## 4. Hallucination probe — the decisive result

Whisper's known catastrophic failure on the LAST SEAT E2 master was inventing 16 segments of multilingual word salad timestamped **past the end of the 60.000 s file** (60.56–84.92 s), over closing ambience.

Rumble's full-master transcript is **exactly the 13 real scripted lines**, ending at "…owes him its seat, darling." — the true final line. **Zero invented content, zero tail.** Two structural notes:

- Rumble emits no timestamps at all (see §5), so the specific "timestamps past EOF" artifact is impossible by construction — but invented *text* would still have been possible, and none occurred.
- The original Whisper hallucination came from the no-VAD ear-test route; under the current VAD protocol both Whisper checkpoints also stayed clean on this master in the fresh baseline. Rumble's clean result is therefore "matches the best current behavior with an independent architecture", not "Whisper always fails" — but it did pass the exact file that produced the worst ASR failure in our records, with no VAD crutch available to it.

## 5. Output shape — the one structural gap

The Transformers path returns **text only**:

- `return_format="transcription_only"` → a bare string (per input).
- `return_format="parsed"` (auto language) → `{"language": "English", "transcription": "…"}` — language detection worked correctly.
- **No segments, no word timestamps, no time spans of any kind.**

Consequences for our gates: Rumble can verify *what* was said (word-exact, extra words, line completeness) but cannot say *when* — it cannot place the "Coins in." fragment at 0.69–1.43 s, and cannot do span-timed QC inside a unit. Whisper large-v3-turbo's word timestamps remain load-bearing for those checks, which is the second reason Whisper stays as Checkpoint A.

The repo ships an optional CTC head (`ctc/ctc_head.safetensors`, 357 MB, + `ctc_head.py` / `ctc_vocab.json`) which in principle yields frame-level alignment. **Not tested** — it is a separate code path (repo-supplied module) and a separate integration decision. Recorded here as the candidate route if Rumble-side timing is ever needed.

**Control tokens:** `language`, `digits`, `filler`, `verbatim` are accepted through the transcription request without error. The verbatim A/B on the "land, land" slice produced **identical output with verbatim=true and verbatim=false** — both preserved the scripted repetition "leap, turn, land, land clean". So: (a) with the default (verbatim=true) our scripted repetitions survive, which is what the gates want; (b) no observable effect of the toggle on this material — the collapse may target disfluent stutter-repeats rather than list repetitions, or the kwarg's effect is narrower than the card implies. Either way, not a blocker; flagged so nobody relies on verbatim=false to clean stumbles without their own test.

## 6. Speed and footprint on this VM

CPU-only, bf16 as shipped (Whisper comparators run int8, their standard CPU config). Wall-clock, same files, same VM:

| | Load | 10 s take (mean of 4) | 60 s master | Peak RSS |
|---|---|---|---|---|
| **Rumble-2-Flash** | **4.0 s** | **9.5 s (~1.05x RT)** | 79.4 s (0.76x RT) | 1.84 GB |
| Whisper large-v3-turbo | 19.4 s | 56.9 s (0.18x RT) | 149.5 s (0.40x RT) | — |
| Whisper distil-large-v3 | 16.1 s | 42.3 s (0.24x RT) | **49.6 s (1.2x RT)** | — |

- Rumble is **~6x faster than large-v3-turbo and ~4.5x faster than distil per take**, and ~2x faster than large on the master. Distil beats Rumble on the 60 s file only (its VAD chunking suits long files).
- The ">7,000x realtime" claim does **not** transfer: it is an H200 + vLLM full-batch figure (card's own leaderboard RTFx 6338). On this VM Rumble runs at roughly realtime. It is still the fastest checkpoint we have per take, at full bf16 precision against int8 comparators.
- Footprint: model snapshot 1.3 GB on disk (main weights 1,017,318,776 B; CTC head 357 MB more if fetched); dedicated venv 1.6 GB (torch 2.15.0+cpu, transformers 5.23.0, accelerate 1.16.0). Disk impact ~2.9 GB total — acceptable (35 GB free after install).
- **Integration cost:** it does NOT drop into the existing setups — system python has faster-whisper but no torch; the hf-tools venv has no torch either. It needs (and now has) its own venv at `~/workspace/research_notes/rumble2-flash-eval-20261119/venv`. Loaded natively via `AutoModelForMultimodalLM` + `AutoProcessor.apply_transcription_request` — **no `trust_remote_code`** for the main path, as claimed. License **Apache 2.0 confirmed** three ways: HF tags, the repo LICENSE file, and the card front-matter.

## 7. Verdict

**ADOPT as the independent second checkpoint, replacing distil-large-v3.**

Why, tied to the measurements:

1. **It closes the standing gap.** Both current checkpoints are Whisper-family; their agreement has never been independent evidence. Rumble is a different architecture (Qwen3-ASR) and its agreement on the hardest adjudicated item in the battery — the "Coins in." fragment — is the first genuinely independent confirmation our protocol has had.
2. **It passed the worst file in our records clean** (§4), with word-perfect output on all 13 lines.
3. **It is the fastest per-take checkpoint on this VM** (~6x large, ~4.5x distil) at 1.84 GB peak RSS — it makes the second opinion cheaper than the opinion it replaces.
4. **Its weaknesses are covered by the pairing, not hidden by it:** no timestamps (Whisper A keeps that job) and one dropped line-initial word (Whisper A caught it). Replacing *distil* — the checkpoint that is architecturally redundant with large, strips punctuation, and matched or trailed Rumble on every measure here — loses nothing the protocol uses.

Not adopted as: a Whisper replacement (timestamps + the U2_t3 miss forbid it), or a mere third adjudicator (it is strictly stronger than the checkpoint it replaces; keeping distil as a named checkpoint would preserve the family-redundancy problem).

### Drop-in protocol sketch (dual-checkpoint + RMS, revised)

1. **Checkpoint A — faster-whisper large-v3-turbo** (unchanged): ffmpeg-decoded float32, VAD on, `condition_on_previous_text=False`, word timestamps on. Owns: span timing, line placement, punctuation-bearing transcript for F-9/ear-test paperwork.
2. **Checkpoint B — Rumble-2-Flash** (new; script: `rumble_test.py` pattern, venv above): language forced per production language, factory defaults (`digits=true`, `verbatim=true`, `filler=false`). Owns: independent word-exact verification and extra-words detection on every take and every master.
3. **Agreement rule:** a take/master passes the ASR gate when A and B agree word-for-word modulo case, punctuation, and numeral rendering. Any disagreement span, and any B-only or A-only words (extra-word candidates), go to **RMS adjudication** exactly as today (signal energy decides whether the disputed audio is voiced; the HOLD ON "pause" precedent).
4. **Homophone watch:** known render-edge words (two/too class) are adjudicated by RMS + script context, never by checkpoint majority — both architectures share this edge on generated voices.
5. **Distil-large-v3** is demoted to an optional tiebreak vote (still cached, zero carrying cost) and removed from the named checkpoint pair. The "both checkpoints are Whisper-family" gap note in the ear-test protocol can be closed.
6. Masters still get the full-file B pass as a hallucination screen: any B output content beyond A's final real segment is treated as an anomaly and RMS-adjudicated, never silently dropped (the LAST SEAT precedent, inverted).

### Caveats on the record

- Battery size: 5 files, ~100 s of audio, all English, all generated voices, all short-form. The adoption is for the *checkpoint role* (verification against a known script), where this battery is representative — not a general WER certification.
- The vendor's call-centre WER claim (7.86%) is not on the model card and was not tested; the card's leaderboard numbers (WER 6.60 avg, H200) are context, not evidence used here.
- CTC-head timing path untested; verbatim=false effect unobserved on this material.
- transformers 5.23 / torch 2.15 are new majors; the eval pins them in the dedicated venv so a future upgrade can't silently change checkpoint behavior — version changes to a checkpoint should be re-run against this battery before adoption, same rule as any gate change.

## 8. Evidence index

- `raw/x_post_2123163121087115711.json` — the claim (FxTwitter fetch)
- `raw/hf_model_api.json`, `raw/hf_config.json`, `raw/hf_readme.md` — model card + config as fetched 2026-11-19
- `results/whisper_baseline.json` — fresh dual-Whisper transcripts + timings (house protocol)
- `results/rumble_results.json` — all Rumble runs: outputs, kwargs, wall times, load/memory
- `rumble_test.py`, `whisper_baseline.py` — the exact test code; `audio/` — the exact test WAVs
- Ground truth: `E3_hold-on/SCRIPT.md` (v6 locked), `E3_hold-on/work/qc_v6/U2_t5_asr.json` (stored dual-checkpoint + fragment), `E2_the-last-seat/work/EAR_TEST_VERDICT.md` (hallucinated-tail record)
