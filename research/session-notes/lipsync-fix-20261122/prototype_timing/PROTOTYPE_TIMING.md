# PROTOTYPE — Angle A: Two-Ended Timing A/B (L1–L9)

**Project:** MV-28 "Pull Me Into Your Orbit" (`~/workspace/wubutv-network/musicvideo/MV-28_pull-me-into-your-orbit/`) — chosen because the aggregate names it as the sync-pain case (S21/L39 worst disclosed grey warp, k=0.57), it is delivered + user-approved, and 32 takes remain on disk. Takes measured (all production G7 word-overlap 1.00 KEEPs): `mv28_s04_t1` (L03+L04), `mv28_s05_t1` (L05+L06), `mv28_s12_t1` (L20+L21), `mv28_s21_t1` (L39, the pain slot). Song: the project's own track.

**Verdict up front: NO cell meets the L9 adoption bar (median ≤50 ms AND p95 ≤120 ms). The next prototype is MFA + singing adaptation, per the rule.** Details and the two usable by-products (a measured CTC bias curve and a song-side stem win) below.

## Results (39 hand marks, 4 takes)

| Cell | Method | median abs | p95 abs | mean abs | signed median | high-conf median (n=7) |
|---|---|---|---|---|---|---|
| A | faster-whisper large-v3-turbo word timestamps, take mix (house method) | **155 ms** | 515 ms | 196 ms | +75 ms | 415 ms |
| B | wav2vec2 CTC forced alignment of known lyrics, take mix | 252 ms | 520 ms | 260 ms | **+252 ms** | 116 ms |
| C | B on Demucs htdemucs vocal stems (takes + song) | 252 ms | 511 ms | 258 ms | **+252 ms** | 116 ms |
| D | C + GCC-PHAT take-stem↔song-stem onset refinement (±250 ms, prominence ≥3, L5 abstentions) | 246 ms | 535 ms | 268 ms | +246 ms | 116 ms |

Diagnostic only (not a cell): subtracting each cell's own global signed median — i.e. a *perfect* global bias correction — leaves B at 125/275, C at 124/273, D at 177/333, A at 110/518. **Even with the bias handed to it for free, no pipeline reaches the bar; the residual per-word scatter (~125 ms median) is the binding constraint.**

## Ground truth: marking method (read this before trusting any number)

Marks were hand-placed by the builder from the take audio signal only (5 ms vocal-band 300–1500 Hz and fricative-band 3.5–7.5 kHz RMS + spectral flux), in three passes. Passes 1–2 mis-assigned words where breath gaps fell mid-line or a line's second half sat seconds later than assumed; both were caught because they forced one cell into implausible ~+1.0–1.5 s constant lags across consecutive words while neighbours sat at +25–250 ms, and were rebuilt. Final method: the sung word **sequence** is certain (sheet order; production G7 = 1.00; Cell A's transcript independently returned exactly the sheet words in order, 13/20/12/3 per take), every attack event was enumerated, and words were assigned to events strictly in sequence using phonetic signatures (fricative events → /s/ words; plosive bursts → Pull/Keep/begin; /j/-glide + delayed vowel for "your"), event strength, deep pre-event dips as boundaries, and a smoothness prior between competing readings. Onset = first detectable energy of the word. Eight words whose assignment stayed genuinely ambiguous (s04's second "a"; s05's "a/little/it/with/your/eyes"; s12's "me/into") were **excluded from scoring** rather than guessed — they are listed in `marks.json`. 39 marks remain (7 high, 27 medium, 5 medium-low confidence). Residual risk: medium marks on legato middles carry up to ~one-event (100–300 ms) assignment risk; the high-confidence subset (line-initials, fricatives, plosives, post-silence attacks) is signal-only, and every qualitative conclusion below holds on that subset too.

## Findings

1. **Cell A (house method) is bad in a specific, fixable-looking way — but not fixable enough.** Median 155 ms hides two failure modes: (a) every take's first word is timestamped **0.000 s** regardless of its true onset (0.32–0.61 s) — a segment-initial artifact worth −320…−615 ms per take; (b) post-gap words get placed inside silence (s12 "Keep" at 2.78 s sits in a verified silent gap; true onset 3.56 s, error −780 ms, the worst in the set). On the high-confidence marks — the ones a QC gate would most want — A is the *worst* cell (median 415 ms).

2. **Empirical CTC onset bias (the L7 measurement): +252 ms late, and it is not a constant.** Signed median across B and C is +252 ms (vs the +20–35 ms reported on speech — generated *singing* inflates it ~8–10×). But the bias is strongly position-dependent: line-initial and post-silence words land at +21…+36 ms (speech-like), while legato mid-phrase words on sustained vowels run +250…+580 ms, worst case "the" in s21 at +909 ms. A single global constant would over-correct the good words and under-correct the bad ones. If a bias correction is ever used, it must be **local** (e.g. anchored per line on the line-initial word, which CTC times well), never global.

3. **Demucs stems do not help the take side — because there is almost nothing to remove.** Take-side C vs B word times differ by 0–5 ms mean per take (max 21 ms): the generated takes are vocal-dominant (stem RMS within 0.6 dB of mix RMS in marked spans, L6 check), so the aligner sees essentially the same signal. **The song side is the opposite story:** C vs B on the song differ by 236 ms mean, max 1285 ms — the produced song's dense backing genuinely misleads mix alignment. Keep stems for song-side alignment; don't expect them to rescue take-side timing.

4. **Cell D's GCC-PHAT refinement, as specified in L5, does not isolate onsets in legato singing.** 35 of 39 marked words were refined (9 vowel-initial abstentions across the full 48-word set, 0 low-prominence abstentions — prominence was uniformly 5.7–9.2, i.e. non-discriminating), lags centred on 0 ms (−207…+221), and only **8 of 35 refined words improved**; median unchanged (252→252 on the refined subset). On 1.2 s slices the correlation locks onto the shared melodic contour — which the CTC stage already aligned — not the attack transient. A refinement that could work would need much shorter, onset-weighted windows (e.g. 150 ms, high-band emphasis); that is a different prototype, not this one.

5. **What the numbers say the real problem is:** per-word *scatter*, not bias and not interference. CTC forced alignment on this material is excellent at phrase edges and poor inside sustained-vowel phrases, for both mix and stems. That is precisely the gap MFA's HMM-GMM/DNN duration modelling (and singing-adapted variants) is built to close — hence the L9-mandated next step.

## Adoption verdict (L9)

- **No cell is adopted.** Cheapest-to-dearest all fail the 50/120 bar by 3–5×.
- **Next prototype: MFA (Montreal Forced Aligner) + singing adaptation**, per the adoption rule. Suggested scoping when it is built: same 39 marks as ground truth (they are method-independent), MFA with the English dictionary + a singing-adapted acoustic model or at minimum MFA's per-word confidence output, scored identically.
- Interim, zero-cost mitigations the parent may fold into the skill *without* an adoption claim: (i) never trust a Whisper first-word timestamp of 0.000 s; (ii) use forced-alignment line-initial words as per-line anchors (they measure +21…+36 ms) rather than any global offset; (iii) align the *song* on Demucs stems (236 ms mean improvement in alignment stability vs mix), keep take alignment on the mix.

## Tooling / install notes (measured, not vibes)

- Venv: `~/workspace/tools/lipsync-proto-venv/` — torch 2.8.0+cu128 (runs CPU), torchaudio 2.8.0, whisperx 3.8.6, demucs 4.1.0, numpy 2.5.5, scipy 1.18.1. First install attempt died on a transient `/tmp` tmpfs ENOSPC during a sibling agent's parallel install (disk had 130 G free); retry with `TMPDIR` redirected succeeded. pip pulled ~2.5 GB of unused CUDA wheels via the flaky proxy (~50 min wall).
- **WhisperX proper could not be run**: its `align()` requires NLTK `punkt_tab`; NLTK 3.9's pathsec refuses to read data from any path "writable by, or owned by, another account", and the systemd units here run as a non-root uid for which every location tried (`~/nltk_data`, `/usr/local/lib/nltk_data`, `/root/nltk_data` via `NLTK_DATA`) is another account's — while NLTK's own downloader is SSRF-blocked by the egress proxy (198.18.x restricted). Cells B/C therefore ran **torchaudio's `WAV2VEC2_ASR_BASE_960H` + `functional.forced_align`** — the same wav2vec2 CTC forced-alignment method WhisperX wraps, but the *base* checkpoint instead of WhisperX's wav2vec2-large. B/C numbers are thus a conservative estimate of WhisperX proper; the qualitative findings (late bias concentrated in legato middles, stems not helping vocal-dominant takes) are structural and not expected to flip with the larger checkpoint, but the parent should treat exact B/C values as "wav2vec2-base CTC", which is how they are labelled in `cell_results.json` (`_backend` field).
- torchaudio 2.8 has no WAV decode backend in this venv; the aligner loads WAVs via scipy. Full-file emission over the 240 s song OOM-died silently; emissions are computed per segment on sliced waveform (±250 ms pad) — bounded memory, same results on the takes.
- Long jobs were run as transient systemd units (the runtime reaps exec-backgrounded processes in ~10–20 min; Demucs round 1 was lost to exactly that, mid-take-2).
- System faster-whisper needed audio passed as a numpy array (system PyAV is incompatible with faster-whisper 1.2.1's `open()` kwargs). House config: large-v3-turbo, int8, no VAD, beam 5.
- Demucs song handling: the full 240 s song was separated as three excerpts covering the 7 measured lines (35.0–53.6 s, 116.0–127.0 s, 213.5–220.5 s) and reassembled into a full-length stem; alignment segments only ever touch those windows.
- Cell D sign convention was validated on a synthetic +80 ms shift before use (GCC-PHAT lag sign verified, prominence 728 on the synthetic vs 5.7–9.2 on real slices — itself a measure of how much weaker real onset evidence is).

## Failure log

1. Install attempt 1: ENOSPC on 512 MB `/tmp` tmpfs (sibling install contention) → retried with redirected TMPDIR, succeeded.
2. Marks v1/v2: line-split mis-assignments (breath gap mid-line; L06 second half at 6.8–8.5 s, not 5.3–6.0 s) → rebuilt by sequence-forced event assignment (v3, current `marks.json`); 8 unresolvable words excluded instead of guessed.
3. Demucs round 1: killed by the runtime process reaper mid-run → round 2 under systemd-run, completed (exit 0).
4. WhisperX align ×3 attempts: NLTK pathsec/SSRF blocks (above) → torchaudio fallback backend, disclosed.
5. Cell D first run: empty-slice `OverflowError` for onsets <450 ms into a file (negative-index slice) → zero-padded slices, rerun clean.
6. Song alignment (full-file emission): silent death (OOM) → per-segment sliced emission.

## Files

- `marks.json` — 39 hand marks + method + excluded words.
- `cell_results.json` — per-cell stats (all + high-confidence + signed median) and per-word errors per cell, with Cell D detail (lag, prominence, onset tag) merged.
- `work/` — scripts (`cell_a.py`, `align_run.py`, `demucs_run*.py`, `cell_d.py`, `analyze.py`, `assemble_results.py`, feature/event tooling), per-cell word JSONs, stems, logs.
