# 41 — WHOLE-VIDEO FALL-APART: beginning good, middle/end not

User, 2026-12-26: "in the middle and end of videos it's not good
but in the beginning of videos it's good... homework where the
first paragraph is really good and you didn't finish... fix the
workflow, fix the tools... per word, word for word, phoneme to
phoneme beginning endpoint and end endpoint with proper SLERM."

## Diagnosis (MV-22 endpoint run, 1/22 PASS, measured)

64 BAD segments / 741: 29 syllable-fast, 18 gap, 12 syllable-slow,
5 hold. Song FA median word score collapses by position:
beginning p=0.26-0.49, middle/end chorus p=0.02-0.15 (greedy
decode of a chorus segment: "aa" only). The fall-apart is real
and positional, not one bug:

1. **Song FA on exact scene crop, full mix.** First/last words
   truncated, no emissions context at edges; chorus/backing
   buries the lead vocal mid/end.
2. **CTC peakiness + endpoint anchoring artifact.** Phoneme raw
   char ends created absurd pairs (sauce~AO 3.2% + ~AO~end 325%
   while the word ratio was 186%); 1-char "I" = 20ms song vs
   220ms take = 1100% BAD + 1.1s hold, every chorus.
3. **Final-nucleus truncation.** FA word end before the final
   vowel char (lasagna S06/S13): sole blocker, nucleus err
   269/340ms.
4. **Take pauses vs song gaps.** 18 events take-pause >=0.5s
   where song gap <0.3s, 13 scenes. One-syllable tail borrow
   caps far below need.
5. **Marginal 300-330% segments** (12): frame quantization.
6. Transcript/window errors in places (SONG_WORDS vs lyrics),
   final-word absorption into outro tail. Named, not hidden.

## Fixes in code (hard gate thresholds UNCHANGED, SAUCE/38)

- **Endpoint tiling** (`phoneme.py`): a phoneme ends when the
  next phoneme begins; word-final end = word end, never before
  its onset. Sustain merge (`syllable_sync.py`): vowel-final /
  1-char word end extends to next onset (held vowel, <=1.25s).
  Word end never precedes its last phoneme/syllable end.
- **Song-side context + stem A/B + word windows**: FA runs on
  scene +-2s context (truncation fix), canonical stated-word
  spans are a trellis prior (word-for-word constraint), and
  mix vs center-channel stem are both aligned and the better
  median FA score wins, disclosed in the log. Proper SLERM
  render (interp + slow-span synthesis) unchanged.
- **Phrase borrow** (`_plan_gap`): long take pause borrows song
  time across the whole previous phrase (time-proportional ramp
  shift, capacity = segment headroom to 300%, cap 0.30s; tail
  borrow capped by remaining headroom). Shifted anchors' phoneme
  error is gate-measured; policy label discloses it. Next-phrase
  borrow stays banned (onset delay past 60ms reads late).
- **Marginal shift**: 300-345% syllable segment repaired by
  <=45ms endpoint shift, gate-counted as phoneme error.
- **Thirds table** (`fix_whole_mv.py`): beginning/middle/end
  PASS counts printed and tabled -- a total can no longer hide
  a dead final third. Alternate takes: best-of-takes kept as
  the named rejection, not first-listed.

## Honest ceiling

Even with all of the above, scenes where the take itself pauses
~1s against a 0.1s song gap, holds a note the song doesn't (or
vice versa), or sings unintelligibly (take FA p=0.05) cannot
pass a gate that means it. Those stay REJECTED at master
timing, named in the all-scene table. The gate does not loosen
to make the thirds look even.

## C11 core (user 2026-12-26: "make it C11")

`tools/c11/splice_plan.c`: core alignment plan, warp framemap
and hard gate in C11, programmatically every scene / second /
syllable / phoneme / beginning / endpoint. Python is glue only:
ASR + forced-alignment model inference, mouth check, render.
Input: phoneme spans both sides (`splice_input.csv`). Output:
anchors, segments, framemap, phoneme endpoint errors,
gate.json. Deterministic (no randomness, stable order, fixed
formatting; test runs it twice and diffs). Known-answer tests
`test_splice_plan.py` in `make test`; ASAN/UBSAN build in
`make sanitize`. Same hard gate, same thresholds (SAUCE/38) --
the C core cannot pass a scene by hand and neither can Python:
its verdict is authoritative, mouth falsification only
downgrades. Truncation clamp inside the C core: context-pad FA
endpoints outside the scene window clamp, never run backwards.

## Measured result 2026-12-26 (honest, not fixed yet)

MV-22 whole fresh with C11 core + context pad + center-stem
A/B + phrase borrow + marginal shift + endpoint tiling:
**PASS 1/22. Thirds: beginning 1/7, middle 0/7, end 0/8.**
Same pass count as endpoint run. Center stem won the A/B in
10/22 scenes, mix in 11 -- center extraction is not a real
vocal stem. Binding failure is song-side FA collapse in
chorus: song phoneme spans 20-60ms vs take 200-500ms
(e.g. S17 ea~IY 833%, i 1300%), so no planner can anchor
phoneme endpoints that the aligner did not hear. Next root
fix is a real CPU vocal stem (MDX-Net ONNX, link-depot) or a
stronger word-window/blank-penalty FA prior, measured A/B on
S14/S17 before any whole run. Hard gate unchanged; REJECTED
scenes keep master timing, never substituted.

## MDX stem measured 2026-12-26

`tools/c11/vocal_stem.py`: UVR-MDX-NET-Voc_FT ONNX (already on
box, hash-verified, link-depot, credit UVR/Anjok07/aufr33),
numpy STFT port of `tools/wubuwizard/mdx_onnx_cpu.py`, no
scipy/torch. Separation once per song cached
(`~/workspace/stems/<hash>/vocals.wav`); MV-22 174s separated
in 245s. `--song-stem auto|off|path`, A/B mix/center/mdx by
FA median word score per scene, disclosed.
Result MV-22 whole with stem: **PASS 1/22, thirds 1/7, 0/7,
0/8 -- unchanged.** MDX won A/B in 7 scenes, mix 6, center 4
(of 17 logged at count time); stem FA scores higher in
several chorus scenes (S11 0.636 vs mix 0.534) but BAD
segments persist: take-side timing vs song-side spans still
out of 25-300% band at phoneme endpoints. Stem is necessary
infrastructure, not sufficient. Remaining binding causes:
take pauses/holds vs song gaps, transcript/window errors,
phoneme endpoint span mismatch both sides. Do not claim
whole-video sync until thirds move.
