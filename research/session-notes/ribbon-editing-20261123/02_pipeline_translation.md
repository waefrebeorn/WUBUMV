# Ribbon Editing — Pipeline Translation for WuBu MV Assembly

**From:** `01_ribbon_editing_research.md` (sources live there; this file is the engineering translation).
**Order:** Telegram msg 968 (2026-11-23) — take audio is the lineup; chunk timing and cutting before warp; frame smoothing for frame timing; keep temporal frame resolution.
**Standing law already in force:** warp speed cap [0.50, 2.00] (msg 966); PACING LAW (msg 954); take-audio anchors computed from the take's own ASR (msg 968 rule 1, already recorded in MEMORY.md).

---

## 1. Diagnosis: why sync is still missed (measured on the current build)

Current build, verified from disk (MV-30): `plan_build_mv30.py` → `plan.json` (38 segments: 1 TRIM, 28 WARP, 9 COVER) → `build_segments.py` renders WARP segments with `render_warp.py` (PCHIP frame map, mode nearest) → concat → encode. Three structural causes:

1. **Anchors are sparse by design.** `render_warp.build_map()` anchors only phrase edges, a hardcoded stressed-word set, and words deviating >1 frame from the *linear* prediction. Every other word is "carried by the map" — its timing is whatever the PCHIP curve interpolates between distant anchors. Interior drift is never measured, so it is never caught. The build cannot see its own misses.
2. **Anchor inputs are estimates.** Take word times come from faster-whisper word timestamps (attention-derived estimates); the WhisperX paper shows this class of timestamp drifts and accumulates error. Song words come from chunked ASR with dedupe. The warp faithfully connects two sets of approximate points and smooths over the difference.
3. **Whole-span fitting hides phrase-structure mismatch.** Real example, MV-30 plan.json scene 2 (song span 7.3–16.8 s, take span 0–9.22 s): the take sings phrase 1 with onsets that track the song closely ("calling" onset at +2.36 s into the take vs +2.50 s into the song span) but **holds** the last word for 3.3 s where the song holds 0.74 s, then starts phrase 2 immediately — while the song rests **2.92 s** before phrase 2. A single PCHIP map across the whole span must compress the sustain, stretch the gap, and re-expand, swinging local slope across the span and smearing the error over every word. The ribbon read of the same data: onsets were never the problem — the *gap structure* was. Two chunks, each slipped to its own onset, with the boundary rolled into the song's pause and the take's tail handle filling the gap at real speed, solve it with **zero warp**.

## 2. The redesign

### (a) Alignment authority — forced-align the take's own audio, every word

- For each take: **forced-align the take's audio against the text it was actually given** (the prompt line, resolved to the true lyric sheet). The transcript is known, so alignment only has to find *when* each word happens — the WhisperX result is that this is the accurate method, and free-ASR stamps are not. Output: onset+end for **every** word in the take.
- For the song: forced-align the locked track against the lyric sheet **once per project** → song word onsets (replaces chunked-ASR SONG_WORDS as the timing authority; ASR transcript remains a QC cross-check).
- Match take words to song words by sequence. A take whose performed words don't match the sheet (dropped/added/swallowed words) is flagged in the plan as a **word-mismatch take** — it is a QC fact about the take, never silently zip-aligned.
- Build artifact per segment: a **per-word residual table** (after the solver runs: song onset − placed onset, per word). If it isn't measured, it isn't shipped.

### (b) Chunking — the phrase is the unit, cut with handles

- A **chunk** is a maximal run of sung words bounded by pauses (inter-word gap ≥ 0.35 s in the song) or by line/scene edges. Chunks never split a word.
- Chunks are cut from the take **with handles**: all take frames from before the first word onset to after the last word end that belong to the phrase's performance (target ≥ 6 frames of handle each side where the take provides them). Handles are what slip and roll spend; a chunk cut bare word-edge to word-edge cannot be ribbon-edited (research §5).
- The song track is never cut. All joins are picture-side; the ribbon is the picture ribbon laid against the locked song.

### (c) The solver ladder — slip → roll → re-chunk → smooth → capped warp (last)

Run per chunk, in order. Stop at the first step that puts **every word residual** inside budget: **target** EBU window (+40 ms early / −60 ms late at word onsets), **hard fail** at ITU detectability (+45 / −125 ms). (Research §7.)

1. **SLIP** — one constant offset per chunk, set from the chunk's first word onset, verified against its last. *Applies when:* the take's internal phrase timing matches the song's (the common case — generated takes usually sing the phrase in time and are merely placed wrong). Integer-frame slip; the sub-frame remainder is carried by the renderer's existing earlier-frame onset bias. **Most chunks must end here.**
2. **ROLL** — the chunk is internally right but the boundary with a neighbour is wrong (gap too long/short): move the shared cut point inside the inter-chunk pause; both chunks stay at 1.00×. *Applies when:* a pause exists at that boundary in the song, and handle material exists on the side being extended. The song's pauses are the timeline's slack — spend them here, not inside words.
3. **RE-CHUNK** — one interior word is off while the chunk's edges are right (phrase-structure mismatch, §1 cause 3): split the chunk at the nearest word edge or internal pause and re-slip the pieces independently. *Applies when:* a split point exists at a word boundary with handle material on both sides. Never split inside a word. Each split is ledgered (the split count per scene is a take-quality signal).
4. **SMOOTH the join** — a boundary still shows a pose jump after slip/roll: apply a ≤2–3 frame blend across the boundary, inside the pause, fitted toward the adjacent word peaks. Morph-class (optical-flow) smoothing only when both sides match pose **and** motion direction, ≤8–10 frames absolute ceiling; QC the frames, and if it artifacts, remove it and ship the hard cut. (Rules consolidated in §3 below.)
5. **CAPPED WARP — residual only.** What survives steps 1–4 *inside* a chunk may be warped, under all of: slope within **[0.50, 2.00]** (standing law); slope **constant inside each word** — slope changes only inside word gaps, never across a sung phoneme; operating target for sung material **[0.80, 1.25]** (the renderer's own comfort band; practitioner speech bounds, research §7) — time outside that band is spent in gaps, not on words. After warping, re-measure every word residual; any word still outside the hard limit sends the chunk back to step 3 with a finer split. A chunk that cannot pass is a **failed chunk**: ledger it, cover it (COVER segment / callback per existing rules), do not stretch it into compliance.

### (d) What this changes vs the current warp-first build

| Component | Now (warp-first) | Ribbon build |
|---|---|---|
| `plan_build_mv30.py` / plan builders | Emits TRIM/WARP/COVER segments with song/take spans + ASR word lists | Emits **chunks** (word ranges, handles, forced-aligned onsets for take + song), word-mismatch flags, and the solver's per-chunk decision record |
| Timing inputs | faster-whisper word stamps (take), chunked ASR (song) | **Forced alignment against known text** for both; free ASR demoted to transcript QC only |
| `plan.json` anchors | Span endpoints + sparse anchor selection downstream | Every word is a measured point; plan carries the **per-word residual table** after solving |
| `render_warp.py` | Primary renderer for 28/38 segments; PCHIP over sparse anchors (stressed/deviant only) | Demoted to **residual corrector**: called only for chunks the plan marks `warp_residual`, with dense anchors (all words) and slope changes constrained to word gaps; its `nearest` mode remains the default sampler |
| `build_segments.py` | Renders each segment to exact frame count, warp by default | Renders chunks at **real speed** (slip/roll are arithmetic on in/out points — no renderer needed); segment kinds become TRIM / CHUNK / WARP_RESIDUAL / COVER |
| QC | Segment frame counts, warp report per scene | + per-scene **max \|word residual\|** (fail > hard limit), **warp-slope histogram** per master (any slope outside cap = fail; % of sung frames outside [0.80, 1.25] reported), **join ledger** (every blend: position, length, class, QC result) |

Net effect: warping goes from the mechanism that *creates* sync to the mechanism that *polishes the last few frames* of it — which is the only job the craft literature lets it do (research §§3, 6).

### (e) Join smoothing rules (consolidated, binding)

1. Blends live **only at chunk boundaries**, and only **inside pauses** — no sung phoneme ever crosses a blend. (Adobe: cut/blend at natural pauses found on the waveform.)
2. Dissolve-class blend: **≤3 frames**. Morph-class (optical flow): only with pose **and** momentum match on both sides, **≤10 frames** absolute ceiling, QC frames mandatory; artifact → remove, ship the hard cut. (ProVideo Coalition; CineMontage.)
3. A blend is fitted to the words: it starts/ends toward the peaks of the last and first words around the join (Adobe) — the words set the window, never the reverse.
4. **Roll before you blend**: if moving the cut point ±a few frames finds a better-matched pair of frames, that is the fix; blending over a badly placed cut is prohibited (research §6, rule 4).
5. No smoothing inside a chunk, ever. Interior problems are solved by re-chunking (step 3), not by blending.
6. Every blend is ledgered in the join ledger: position, length, class, why (which solver step sent it there), QC verdict.

---

## 3. Draft skill section — ready to fold into the Slopcannon skill

> Paste into `~/workspace/custom-skills/slopcannon/SKILL.md` as a new top-level section. It amends the assembly step: where older text describes warp-first assembly, this section governs.

```markdown
## Ribbon editing — chunk timing before warp

The timeline is a ribbon: one continuous strip of performed takes laid against the
locked song. You solve timing by cutting and re-joining the ribbon — slip, roll,
re-chunk, smooth the join — and only ever stretch it as the last resort. Stretching
destroys temporal frame resolution and reads as motion sickness (user verdicts,
msgs 966/968). Warp speed cap [0.50, 2.00] is standing law (msg 966) and is a legal
limit, not a comfort zone.

### The lineup authority

- The generated take's OWN audio is the exact timing lineup. Every sung span's
  anchors are computed from the take's performed word timings, matched to the song.
  Plan/assumed timings never anchor a span alone.
- Measure take word onsets by FORCED ALIGNMENT of the take audio against the text
  the take was given (resolved to the true lyric sheet). Free-ASR word timestamps
  are estimates that drift; they are a transcript QC check, never a timing input.
- Force-align the song against the lyric sheet once per project; that is the song's
  timing authority.
- A take whose performed words mismatch the sheet is flagged word-mismatch in the
  plan. Never zip-align a mismatched take silently.

### Chunking

- Chunk = a maximal run of sung words bounded by pauses (>= 0.35 s gap in the song)
  or line/scene edges. Never split a word.
- Cut chunks WITH handles (target >= 6 frames each side where the take provides
  them). Handles are what slip and roll spend; a bare chunk cannot be edited.
- The song track is never cut. All joins are picture-side.

### The solver ladder (per chunk, in order — stop at the first step that passes)

Budget: every word onset residual inside +40 ms early / -60 ms late (target);
hard fail at +45 / -125 ms (detectability). Measure the per-word residual table
for every chunk; if it isn't measured, it isn't shipped.

1. SLIP — one constant offset per chunk from its first word onset, verified against
   its last. Most chunks end here: takes usually sing the phrase in time and are
   merely placed wrong.
2. ROLL — chunk internally right, boundary wrong: move the shared cut point inside
   the inter-chunk pause. Both chunks stay at 1.00x. The song's pauses are the
   timeline's slack — spend them here, not inside words.
3. RE-CHUNK — one interior word off, edges right: split at the nearest word edge
   or internal pause, re-slip the pieces. Never split inside a word. Ledger every
   split (split count is a take-quality signal).
4. SMOOTH — boundary still jumps after slip/roll: <= 3-frame blend across the
   boundary, inside the pause, fitted toward the adjacent word peaks. Morph-class
   only with pose AND momentum match, <= 10 frames, QC frames mandatory; artifact
   -> remove it, ship the hard cut. Roll before you blend: a better-matched cut
   point beats any blend. No smoothing inside a chunk, ever.
5. WARP — LAST RESORT, residual only, inside a chunk: slope within [0.50, 2.00];
   slope constant inside each word (changes only in word gaps); sung material
   targets [0.80, 1.25]. Re-measure every word after warping; a word still outside
   the hard limit sends the chunk back to step 3 finer. A chunk that cannot pass
   is a FAILED chunk — ledger it and cover it; never stretch it into compliance.

### QC additions

- Per-scene max |word residual| reported; any word past the hard limit fails the
  scene's sync, however clean the render looks.
- Warp-slope histogram per master: any slope outside [0.50, 2.00] fails the build;
  % of sung frames outside [0.80, 1.25] is reported in the completion ledger.
- Join ledger: every blend (position, length, class, solver step that sent it
  there, QC verdict) ships with the master's paperwork.
```

---

## 4. Open items for the parent fold

- Forced-alignment tooling choice (WhisperX vs MFA vs the house ASR stack) is an implementation pick for the build step, not this draft; the draft only fixes the *requirement* (forced alignment against known text, both ends).
- The 0.35 s pause threshold for chunk boundaries and the ≥6-frame handle target are starting values from the research (pause-based cutting; handle practice), to be tuned against the fix-wave ledgers.
- MV-30 fix2 / MV-31 fix2 / MV-32 fix1 coordinators were steered with msg 968 rules (1)+(2) mid-flight; this translation is the full method those steers point at.
