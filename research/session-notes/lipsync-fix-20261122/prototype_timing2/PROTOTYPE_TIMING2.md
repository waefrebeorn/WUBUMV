# PROTOTYPE 2 — MFA (Montreal Forced Aligner) + Singing Adaptation

**Mandate:** prototype #1's L9 adoption rule — all four of its cells (Whisper
timestamps, wav2vec2 CTC on mix/stems, CTC + GCC-PHAT) failed the bar, and the
rule named the next prototype: MFA + singing adaptation, same 39 hand marks,
same scoring. **Project/takes identical to prototype #1:** MV-28
`mv28_s04_t1`, `mv28_s05_t1`, `mv28_s12_t1`, `mv28_s21_t1`; ground truth =
`prototype_timing/marks.json` (method-independent). Scoring code is prototype
#1's matching/stats verbatim (sequential pointer match on normalized words;
median / p95 / mean of |error|; high-confidence subset n=7; signed median),
extended with the anchoring and confidence tests. Adoption bar: **median
≤50 ms AND p95 ≤120 ms**.

**Verdict up front: NO MFA cell meets the adoption bar. MFA is NOT adopted.**
Raw MFA lands at median 165 ms / p95 869 ms — a slightly worse median than
the house Whisper cell (155 ms) and a far worse tail than every prototype-#1
cell (p95 ≈ 510–535 ms). MFA's duration modelling did not close the
legato-middle scatter that prototype #1 identified as the binding constraint,
and it adds a new failure class CTC does not have: whole-line collapse on
long-gap lines. The singing-adaptation routes MFA offers were both run and
both measured as exact no-ops (evidence below). Per-word confidence
(phone_goodness) does not discriminate good from bad placements on this
material — if anything it inverts.

## Results (39 hand marks, 4 takes)

| Cell | Method | median abs | p95 abs | mean abs | signed median | high-conf median (n=7) |
|---|---|---|---|---|---|---|
| E | MFA 3.4.4, english_mfa acoustic model + english_mfa dictionary, take mix | **165 ms** | 869 ms | 246 ms | +130 ms | 20 ms |
| E2 | E on Demucs htdemucs vocal stems (prototype #1's stems) | 165 ms | 869 ms | 246 ms | +130 ms | 20 ms |
| F | MFA singing adaptation: `mfa adapt` of english_mfa on the 4 takes, mix | = E (see note) | = E | = E | = E | = E |
| F2 | F on stems | = E2 | = E2 | = E2 | = E2 | = E2 |
| G | E + `--fine_tune` boundary-refinement stage | = E | = E | = E | = E | = E |

Notes on the identical rows — these are measured facts, not copy errors:

- **F/F2:** `mfa adapt` ran end-to-end (first/second-pass alignment, fMLLR,
  statistics accumulation, "Adapting pretrained model...") but the exported
  adapted model is **byte-identical to the base model** — md5-verified on
  `final.mdl`, `final.alimdl`, and `lda.mat` after unzipping both zips. On
  40 s of single-singer material, MFA's adaptation path changes zero bytes.
  Cells F/F2 were then aligned fresh (own corpus directories, real first- and
  second-pass runs in the logs) and reproduce E/E2 word-for-word (0 of 48
  word intervals differ).
- **G:** the fine-tune stage ran (logged, 1.0 s) and changed **zero** of the
  48 word boundaries. MFA's boundary refinement is a no-op on this material.
- Only 9/39 words land within ±50 ms and 16/39 within ±120 ms in cell E —
  versus the bar's implied ~39/39 at p95 ≤120 ms.

For reference, prototype #1's cells on the same marks: A (Whisper) 155/515,
B (CTC mix) 252/520, C (CTC stems) 252/511, D (C + GCC-PHAT) 246/535
(median/p95 ms). MFA beats CTC's median by ~90 ms but its tail is ~350 ms
worse than every other cell ever measured here.

## Findings

1. **MFA is bimodal: superb phrase edges, catastrophic line collapses.**
   Five of the seven line-initial words are placed within 25 ms of the mark
   (A −15, Come −25, Pull −20, Keep −10, Until −15 ms) — better than CTC's
   +21…+36 ms on the same words, and the reason the high-confidence median
   (20 ms) is the best single number in either prototype. But the other two
   anchors collapse: L04's "We" is +900 ms late and L06's "Say" is
   **+1585 ms** late. L06 is the take whose second half sits ~3 s after its
   first (the long-gap line that broke prototype #1's early marking passes);
   MFA smears the line's first words across the gap instead of holding them
   at the phrase edge. CTC never loses a whole line this way (its worst
   anchor error is +377 ms). A pipeline that is right to 20 ms on 5 lines
   and wrong by 1.6 s on the 6th is not a timing authority.

2. **The legato-middle disease is unchanged.** Mid-phrase words on sustained
   vowels carry the same late scatter as CTC: begin +485, turn +435,
   room +405, what +465, where +375 ms. MFA's HMM duration modelling —
   the mechanism prototype #1 predicted might close this gap — does not,
   because the model's duration statistics come from *speech*; a sung
   sustained vowel is out-of-distribution in duration as much as in spectrum,
   and the aligner still walks the boundary deep into the vowel before the
   next phone's likelihood wins.

3. **Per-line anchoring FAILS for MFA — worse than for CTC, and it fails
   even with good anchors.** The mandated test (bias = the line-initial
   word's own error, subtracted from every word in its line):
   - All lines: non-anchor median 165 → **408 ms**; anchored-all median
     250 ms. The correction imports the two collapsed anchors' errors
     (+900, +1585 ms) into every word of L04 and L06.
   - Restricted (diagnostic only) to the 5 lines whose anchor is within
     50 ms: anchored median 222.5 ms vs raw 217.5 ms on the same 20 words —
     **no gain even when the anchor is known-good.** MFA's within-line
     errors are per-word scatter around ~+130 ms signed median, not a
     shared line offset, so there is no local bias for an anchor to remove.
   Conclusion: per-line anchoring is dead as a post-correction for both
   aligner families. (This does not contradict prototype #1's narrower
   observation that CTC *times line-initial words themselves* accurately —
   an anchor word can be a good onset marker while being useless as a
   bias estimate for its neighbours.)

4. **MFA's per-word confidence does not discriminate.** Per-word score =
   mean `phone_goodness` over the word's phones, read from MFA's corpus
   database (`word_interval`/`phone_interval` tables; MFA's JSON/TextGrid
   exports carry no scores). Splitting the 39 marks at the median score:
   high-score half median |err| 172.5 ms / p95 934 ms; low-score half
   165 ms / 467 ms. The "confident" half is *worse*, driven by confident
   placements inside the collapsed lines. Do not use phone_goodness as a
   QC gate or an anchor-eligibility filter on sung material. Per-utterance
   log likelihood (alignment_analysis.csv) is equally blunt: the worst
   take by likelihood (s12, −46.9) is MFA's *best* take by mark error
   (median 157.5 ms), and the best-likelihood take (s21, −39.6) contains
   the +865 ms "the".

5. **Stems are neutral for MFA too.** E2 ≈ E to within rounding (identical
   median/p95; 15 vs 16 words within 120 ms). Same explanation as
   prototype #1: the generated takes are vocal-dominant, so the stem is
   nearly the mix. (Prototype #1's song-side stem win is unaffected — that
   was about aligning the produced *song*, not the takes.)

6. **No singing-adapted acoustic model exists in MFA's model repository.**
   The downloadable acoustic models are all speech models. The only
   singing-adaptation routes MFA itself offers are `mfa adapt` (cell F —
   byte-identical no-op at this data scale) and `--fine_tune` (cell G —
   zero boundary changes). A real singing adaptation would mean *training*
   (MFA `train` on a sung corpus we do not have) — out of scope for a
   timing prototype and not obviously promising given findings 1–2.

## Adoption verdict (L9, applied identically)

- **No cell is adopted.** Best MFA cell (E) misses the bar by 3.3× on
  median and 7.2× on p95.
- **Where MFA genuinely wins:** line-initial placement on lines it does
  not collapse (5/7 within 25 ms). If a future pipeline wants MFA at all,
  the only defensible role is as one *voter* on phrase-edge onsets,
  cross-checked against CTC/Whisper, with a collapse detector (e.g. an
  anchor that disagrees with both other methods by >250 ms is rejected,
  not trusted). That is a new prototype design, not an adoption.
- **The standing interim mitigations from prototype #1 remain the best
  available recipe:** never trust a Whisper first-word 0.000 s timestamp;
  align the song on Demucs stems; keep take alignment on the mix; treat
  every aligner's mid-phrase word times as ±250 ms evidence, not truth.
- **What neither prototype has beaten:** per-word scatter inside sustained
  sung phrases (~125–250 ms median across *every* method tried: Whisper,
  wav2vec2 CTC, Kaldi HMM-GMM/DNN). The remaining untried family is
  onset-evidence methods (short-window, high-band-weighted refinement —
  prototype #1's cell-D post-mortem specifies the shape) rather than
  another sequence aligner.

## Tooling / install notes (measured, not vibes)

- **Working install = conda-forge via micromamba** (MFA's recommended
  channel): micromamba 2.10.0 static binary in `~/workspace/tools/micromamba/`,
  env `mfa` at `~/workspace/tools/micromamba-root/envs/mfa` — MFA 3.4.4,
  kalpy 0.10.5, Python 3.14. Invoke as
  `MAMBA_ROOT_PREFIX=~/workspace/tools/micromamba-root ~/workspace/tools/micromamba/bin/micromamba run -n mfa mfa ...`.
  Env creation took ~11 min through the egress proxy (2.1 GB cache).
- **The pip route is a trap:** `pip install montreal-forced-aligner` into
  `~/workspace/tools/lipsync-mfa-venv` completed after ~18 min of resolver
  churn, but the kalpy wheel is broken — `mfa` dies at import with
  `ModuleNotFoundError: No module named '_kalpy'`. That venv is
  non-functional; do not use it.
- **Model download needs two workarounds on this box:** (1) the conda
  env's `requests` rejects the egress proxy's MITM certificate — set
  `REQUESTS_CA_BUNDLE`/`SSL_CERT_FILE=/run/hatch/egress-tls/ca-bundle.pem`;
  (2) `mfa model download` then hits the GitHub API's unauthenticated
  60/hour rate limit (shared egress IP, already burned). Bypassed by
  fetching the release assets directly (no API): acoustic
  `english_mfa` v3.1.0 zip (92 MB) and dictionary v3.1.0 `.dict` from
  `github.com/MontrealCorpusTools/mfa-models/releases/download/...`,
  placed in `~/Documents/MFA/pretrained_models/{acoustic,dictionary}/`,
  where `mfa model list` picks them up. The dictionary (42,353 entries)
  covers every transcript word including "we're".
- **MFA alignment caching trap (costliest lesson of this prototype):**
  re-running `mfa align` on a corpus whose workflow is already aligned
  logs `Alignment already done, skipping.` and re-exports the stored
  intervals — *regardless of the acoustic model or flags passed*. The
  first F/F2/G measurements were exactly this artefact and were caught
  only because three different pipelines produced byte-identical JSON
  (md5-checked). Remedy used: one corpus directory per cell (MFA keys
  its cache DB by corpus directory name) and verification in each
  corpus's own working log that first/second-pass alignment (and the
  fine-tune stage, for G) actually ran.
- Corpora: the 4 take WAVs are already 16 kHz mono; transcripts are the
  known sheet lines (48 words total, from prototype #1's cell-B word
  lists, sequence-identical to the sheet). Mix corpus = `corpus_mix*`,
  stem corpus = `corpus_stem*` (prototype #1's Demucs take stems).
- Wall times (CPU-only, 4 cores): fresh-corpus align ≈ 55 s; `mfa adapt`
  ≈ 157 s; cached re-export ≈ 8–18 s (the tell that nothing recomputed).
- All long jobs ran as transient systemd units with output to log files;
  nothing was generation, nothing ships from this prototype.

## Failure log

1. pip install: resolver churn ~18 min, then a broken kalpy wheel
   (`_kalpy` extension missing) → pip route abandoned; micromamba +
   conda-forge succeeded (above).
2. `mfa model download` attempt 1: SSL certificate verify failed
   (proxy MITM CA untrusted by the conda env) → fixed with the egress
   CA bundle env vars.
3. `mfa model download` attempt 2: GitHub API hourly rate limit
   exceeded (shared egress IP) → bypassed via direct release-asset
   URLs into the pretrained_models store; no API calls needed.
4. `mfa adapt` attempts 1–2: crashed at adapted-model export —
   `KeyError: None` in `adapting.py`'s `meta` property
   (`self._default_dictionary_id` is only set when dictionaries are
   loaded in-process; a reused corpus DB skips that load). Fixed by
   deleting the cached corpus directory so the adapt run loads corpus
   + dictionary itself. Attempt 3 completed and exported the model —
   which proved byte-identical to the base (finding F).
5. First F/F2/G scoring: invalid — MFA had re-exported cell E/E2's
   cached intervals ("Alignment already done, skipping"). Detected via
   byte-identical output JSONs across supposedly different pipelines;
   redone with per-cell corpus directories and log-verified real runs.
   The identical final numbers for F/G are therefore *findings*
   (adaptation and fine-tune are no-ops here), not the artefact —
   the artefact is documented so the distinction is auditable.
6. First models unit died on a triviality: the script was invoked
   without its execute bit / interpreter prefix under systemd-run
   ("Permission denied") → relaunched as `/bin/bash <script>`.

## Files

- `cell_results2.json` — per-cell stats (all + high-confidence + signed
  median), anchored variants, confidence strata, per-word errors for all
  five cells, plus a `diagnostics` block (within-50/120 ms counts,
  per-take medians, anchor errors, good-anchor-lines anchoring test).
- `work/` — corpora (`corpus_mix*`, `corpus_stem*`), MFA exports
  (`out_e_json`, `out_e_tg`, `out_e2_json`, `out_f_json`, `out_f2_json`,
  `out_g_json`, `out_adapt_train`), per-cell word JSONs
  (`cell_{e,e2,f,f2,g}_words.json`, with per-word phone_goodness scores),
  `adapted_singing.zip` (the byte-identical "adapted" model), all
  scripts (`parse_mfa.py`, `score.py`, `install_mfa*.sh`, `models*.sh`,
  `align*.sh`) and their logs.
- MFA corpora databases and working logs: `~/Documents/MFA/corpus_*/`
  (per-cell `*.log` files are the audit trail that each alignment
  actually ran).
