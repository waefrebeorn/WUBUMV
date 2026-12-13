# FIVE SHOWS — CRAFT APPLICATION

**Date:** 2026-11-12 · **Coordinator:** 01577f02 · **Order:** Telegram msg 331
(2026-11-12 10:26 EST) — "use Slopcannon research improvements for the 5 new
TV shows … work autonomously while he sleeps."
**Status:** craft document only. No show file edited, no video generated, no
commit, no Telegram, no Freeq outbox. The parent applies this.

**Sources read in full:** all five show files
(`~/workspace/wubutv-network/new-era/shows/SHOW-1..5`); the lore bible
(`~/workspace/wubutv-network/research/WUBU_LORE_AND_LONG_ARCS_2026-10-27.md`);
the Slopcannon skill (`~/workspace/custom-skills/slopcannon/SKILL.md`);
improvement-loop reports loop-01 through loop-05
(`~/workspace/research_notes/slopcannon-improvement-loop/loop-0{1..5}/report.md`);
the visual-forms repo (`musicvideo/visual-forms/`: `VISUAL_FORMS_TAXONOMY.md`,
`KINETIC_TYPE_PLAYBOOK.md`, `LILYPAD_ROTATION.md`, `SOURCES.md`);
the media survey (`research_notes/media-capabilities-survey-2026-11-12/report.md`)
and its probes (`probes.md`, P0–P5, measured 2026-11-12 ~04:00 EST);
the MV improvement program audit
(`research_notes/mv-improvement-program-2026-11-12/program.md`).
Loop 6 is still running — not used here; nothing below waits on it.

**How to use this document.** §0 is the law every show obeys. §1 is the
research map (what each loop actually proved or killed, with the numbers).
§2 is the dead list — what not to do, with the reason each item died. §3 is
the timing doctrine for the shows (which is NOT the MV timing doctrine —
the shows are dialogue-first, and the difference matters). §4 is the
per-show application: transition device, which findings apply, concrete
vehicle templates, fitting visual forms, show-specific bans, QC gates.
§5 is the ranked build order across the five shows. §6 lists what this
document does not decide.

---

## §0. Standing law — applies to all five shows, no exceptions

These are not findings; they are the user's standing rules, carried in from
the skill, the lore bible, and the show files. A vehicle, a volley, or a cut
that breaks one of these is wrong before QC looks at it.

1. **The 10-second atom.** One episode = 3–4 units of 10s (30–40s), one
   conversation / one job / one name / one counting / one act across the
   whole episode, exactly one spoken line per unit at 7–9s, ≤9 words, named
   character. Unit structure 0–1.5 HOOK / 1.5–4 STATE / 4–7 TURN / 7–9 LINE /
   9–10 CLIFF. Chains link by bridge cliff: a chain's final cliff is the
   next chain's first frame. (Show files, STATION grammar kept.)
2. **Dialogue-first, narrator test.** Every line is a speech act to a named
   addressee; no line could be spoken over the frame by a narrator. Lore is
   shown, never explained. Canon = shipped pieces only.
3. **Adults only, in every frame.** No children anywhere.
4. **No generated text, ever.** Generated clips carry zero text/logos (G2
   hard stop). Every word, name, number, or title the audience reads is a
   POST layer — ASS via `tools/kinetic_ass.py`, PNG overlay, or code render —
   timed from a measured grid. A show whose transition device needs a
   readable word in frame (SHOW-3's name, SHOW-4's number) gets it from
   post, never from the generator. (See §4 for the per-show consequence.)
5. **One 16:9 master.** 1280×720, 24 fps, house encode libx264 CRF 18,
   AAC 48k stereo, faststart. No 9:16 reframe.
6. **Motion law.** A take must already be moving at the cut point; a
   halted-photo start is a QC fail. No frozen frame while words play — the
   graphic layer counts as motion only if pixels actually change.
7. **Wordmark hard gate.** UNC's hoodie reads exactly `~ WuBu ~` in
   CADMIUM, tildes part of the wordmark. Drift = HARD FAIL, re-fire once;
   if the re-fire drifts too, the take does not ship. The wordmark lock
   travels in UNC's identity macro in every vehicle that shows him.
8. **Originals only.** WuBu-native original characters, designs, and
   worlds. No licensed characters, plots, dialogue, or likeness. (MV-4's
   licensed-boundary thread is OPEN and untouched by this document.)
9. **No TTS / generated audio as soundtrack, ever.** Where a show unit
   carries a song, the song track is the sole master audio. Clip audio is
   muted in assembly; lipsync is judged against visible mouths, never take
   audio.
10. **The 429 budget is a hard stop.** A `429 video_daily_budget_exhausted`
    ends firing for the day — never retry on your own. Volleys fire in
    batches of ≤6; the cap is a batching limit, never a reason to wait for
    interaction.
11. **A pilot before every volley.** Three test clips before any 6-video
    volley (slopcore pilot pattern, loop 3 §2 #7). A template error caught
    on 3 clips costs 3; caught on a volley, it costs 6.
12. **Per-project reference stack.** Before volley 1, generate the show's
    own reference stack: one start/end reference pair per unit type, built
    from the show's own material (style lock, KEEP takes, anchor stills) —
    never one anchor still reused across units. Every vehicle names the
    stack frames it uses.
13. **The Critic loop is the stopping rule.** Contact sheet at 2 fps, 6
    frames across; phone test at 360px (type and the key graphic still
    read); loop check (first/last frames rhyme or the seam is intentional);
    determinism check for code-rendered sections. Score each check 1–10;
    fix ONLY the worst 3 defects; repeat until every score is 8+. A section
    does not advance on "looks fine" — it advances at 8+.

---

## §1. The research map — what each loop actually proved or killed

Read this before §4: the per-show sections cite these entries by number
(L1-#n, L2-#n, …). Numbers are quoted from the loop reports; "FAIL" means
the bar was held and the entry did not meet it — the bar was never lowered.

### Loop 1 — word-sync grid (the timing foundation)
- **L1-#1 Forced-align the known sheet.** The anchor is ~150 ms early
  (Whisper timestamps) AND the visible mouth leads the acoustic word by
  ~120 ms (anticipatory coarticulation) — swing keyframes anchored on the
  ASR onset are wrong twice over, word-class-dependently (plosive-initial
  words like "compass" hardest). Fix: Demucs stem + whisper.cpp/Parakeet +
  C11 snapper + stay-rule, aligning the KNOWN lyric sheet.
- **L1-#2 Anticipatory visual anchors.** Visemes lead phones by ~0.10–0.15 s
  (Bregler & Konig: visual leads acoustic by ~120 ms; lip-rounding cues
  usable from 15 ms into onset). Visual anchors sit ~0.10–0.15 s BEFORE
  the acoustic onset.
- **L1-#3 Asymmetric sync tolerance + mouth-open-vs-quiet gate.** ITU-R
  BT.1359: audio-leading detected at +45 ms, audio-lagging at −125 ms.
  Gate: MAR × vocal RMS — mouth-open vs quiet. **Validation still owed**
  (needs a vocal-activity curve; see §1 loop 5).
- **L1-#4 Piecewise beat grid.** One global phase is the loose part (sprint
  3); per-section phase on measured boundaries. **Validation still owed**
  (needs MSAF boundaries, loop 2 #4).
- **L1-#5 Kinetic type measured via fontTools.** Char-width estimator
  (0.52×fs) underestimates real glyph widths 6–15% — MV-13 v1's kinetic
  overflow. Fix: per-line fs scaling capped at 1100px estimated width.
  (R11: calibrate a measured per-font glyph-width table, bar ±5%.)
- **Banked form idea: THE COMPASS.**

### Loop 2 — dismissed tools, rescued cores
- **L2-#1 C11 voicing gate (YIN + pYIN + CPP + HNR)** — top-1 sprint
  (c11_voice). **FAILED STRUCTURAL in sprint 8** (see below).
- **L2-#2 Birdsong syllable splitter (Sound Analysis Pro / Chipper)** —
  spectral-entropy segmentation as a second, independent segmentation.
  **Entropy leg FAILED in loop 4** (see below).
- **L2-#3 CCA audio-visual synchrony** — SyncNet's classical core: CCA
  peak height = sync score, peak lag = offset. Bar: 2× separation on the
  MV-8 v2/v3 pair to pass, 4× to beat M6. **Unbuilt; needs a face box
  (L2-#5) or hand-marked mouth boxes, and a vocal-activity curve.**
- **L2-#4 MSAF classical structure (Foote + CBM + OLDA)** — audio-derived
  section boundaries. Bar: ≥6/7 interior boundaries within ±0.5 s on
  MV-14/13/12. **Unbuilt.**
- **L2-#5 Viola-Jones face box** — the mouth-region supplier for the MAR
  gate and CCA. Weights adopted (OpenCV cascade, like Whisper's), algorithm
  slermed. Bar: IoU ≥0.7 vs InsightFace on 20 takes; mouth proxy contains
  the mouth in ≥90% of hand-checked frames. **Unbuilt; gated on c11_frames.**
- **L2-#6 Sakoe-Chiba DTW forced alignment** — the classical forced
  aligner; a second word grid to cross-check the snapper. Bar: median
  |offset| vs MFA ≤50 ms. **Unbuilt.**
- **L2-#7 TransNetV2 classical shell** — histogram-difference +
  frame-similarity + NMS to locate the ~0.5 s morph point in two-image
  takes within ±0.2 s. **Unbuilt; gated on c11_frames.**
- **L2-#8 Thayer arousal/valence** — arousal from measured RMS/tempo,
  valence from chroma-template mode. Bar: valence separates MV-14 bridge
  from final chorus by ≥0.3. **Unbuilt.**
- **L2-#9/#10/#11 Parakeet / Demucs residue / Whisper residue — adopt
  as-is, do not SLERM.** Parakeet A/B test and Qwen3-ASR trial still owed
  as *tests*; whisper.cpp adoption still owed as a *test*.
- **L2-#12 AV-HuBERT residue — speculative.** Viseme-template matcher
  only after CCA + MAR land. Do not sprint.
- **L2-#13 wubu_synth — TOY (loop 3 verdict).** 82 + 69 lines, printf-style
  templates, zero scaffolding templates. The residue is a hand-built
  `c11_scaffold` library, never "generated from wubu_synth."
- **Banked form idea: THE VESSEL** — the song carried in a vessel; the cut
  hides in the pour or the handoff.

### Loop 3 — the stall branch (sprint 8 failed)
- **L3-#1 Vibrato signature (5–7 Hz F0 modulation)** — top-1 sprint
  (c11_vibrato). **FAILED FAST: the MV-14 chant is straight-tone**
  (sung 2.55c vs instrumental 3.32c; stem voice itself 2.68c). Loop 5
  re-measured on the correct F0 source: verdict STANDS, basis corrected
  (§1 loop 5). **Vibrato does not re-enter as a sensor.**
- **L3-#2 CASA correlogram + ideal binary mask** — the principled unmixing
  route. **FAILED FAST in the c11_casa sprint** (Bar A 0/22; Bar E 0.5606
  vs ≤0.20). **The classical sensor search is over.**
- **L3-#3 R8 jitter/shimmer/voice-break** — blind draw. **FAILED at
  pre-check in loop 5** (mix SNR −4.55 dB, Type-1 stable fraction 4.64%,
  HNR 1.69 dB). **The voice-quality shelf is closed.**
- **L3-#4 R5 flow interpolation (symmetric-flow MCFI, Raket 2012)** —
  warp/blend/hole-fill on C11 Farneback flow for 0.3–0.5 s BAD-WORD spans.
  Bar: M6 in KEEP range + eye can't tell + interpolated mouths must not
  read as another word + at least as clean as ffmpeg `minterpolate` mci.
  **Unbuilt. The only assembly rescue that routes around the vocal-activity
  gap instead of through it.**
- **L3-#5 R9 G7 wrong-lyric gate** — word-set overlap between take ASR and
  planned words, <0.5 → REJECT. Real positive exists: MV-2 S04 t3 (proven:
  t3 sang 30–40 s lyrics at 43–48 s). Bar: cross-pairing positives from the
  65 MV-14 KEEP takes + MV-2 S04 t3, zero false REJECTs on own-pairs.
  **Unbuilt small build (QC script + ledger rule, not a sprint).**
- **L3-#6 Formant / LPC tracking** — **MEASURED, FAILED in loop 4**
  (order-14 mix M sung 386.83 vs instr 290.95, wrong direction, p=0.52;
  order-18 parameter-unstable; stem fails the same way).
- **L3-#7 Slopcore vehicle-template changes (MEASURED, 101 prompts).**
  The correction that matters: slopcore prompts are NOT short — expanded
  median **158 words** (lips 251.5, motion 188.5, insert 114); 100/101 carry
  timed beats; 91/101 end with the {END} prohibition footer. What transfers
  is **structure, not length**: (a) the **kinds system** (lips / motion /
  insert — a vehicle declares its kind, and the kind sets the plate + mouth
  rules); (b) the **{END} prohibition footer** on every vehicle; (c)
  **macro-managed identity** (character/room written once, expanded
  everywhere); (d) the **pilot pattern** (three test clips before the batch).
  These are PROPOSED skill edits (parent applies) — this document implements
  them as show-level practice in §4, not as skill law.
- **L3-#9 Birdsong spectral entropy** — **MEASURED, FAILED in loop 4**
  (mix vocal band sung 0.9072 vs instr 0.9129, IQRs overlap; full band wrong
  direction; stem fails the same way). **Entropy cannot serve as the
  snapper stay-rule evidence.**
- **Break-the-sync probe: PASS on MV-14** (loop 4 ran it): "Clip it, post
  it" ×3, 0 collapse hits across 212 words — the snapper does not glue
  repeats. **MV-13 "Fourth law" ×4 probe UNRUN** (no MV-13 snapper output
  exists; only Whisper ASR `SONG_WORDS.json`, 394 words).

### Loop 4 — both experiments fail, on the stem too
- **L4-#1 CASA** — top-1 sprint scope written; then FAILED FAST (see L3-#2).
- **L4-#2 Entropy — FAIL** (see L3-#9). **L4-#3 Formant — FAIL** (see
  L3-#6). The decisive detail: both failed on the **stem** too — the stall
  is not "the mix is too dense," it is "the chant voice itself carries no
  separable signature in these features."
- **L4-#4 G7** — highest-certainty deliverable left; unbuilt.
  **L4-#5 R5** — unbuilt. **L4-#6 R8** — failed at pre-check in loop 5.

### Loop 5 — the adoption branch
- **L5-#1 c11_sep separation runner — DONE, PASS, all 4 bars**
  (committed a2b435bd): stem corr vs Demucs **0.9675** (bar ≥0.95);
  RMS-VAD boundaries max |dStart| **0.21 s** (bar ±0.5 s); active/silent
  **242.7×** (bar ≥100×); runtime **840.4 s** clean single run (bar <894 s,
  target <650 s NOT met — next speed lever is wubuwizard int8
  quantized-matmul, scoped not built). **Lesson banked: any job >~1h on
  this blade must checkpoint per unit of work** (two full runs were
  SIGTERM'd by VM reboots; the resilient dump mode saved it).
- **L5-#2 MDX-Net ONNX adopted as-is as the pipeline segmenter NOW**
  (full-track corr **0.9676** vs Demucs, 17 RMS-VAD segments, active/silent
  248.8×). Speed 1,592 s vs Demucs' 894 s accepted — torch Demucs is BROKEN
  in the current venv, so MDX is the only WORKING separator.
- **L5-#3 MDX stem activity as the stay-rule / gate sensor — the ONLY
  in-span candidate left.** Bar (loop 6 is validating): MDX stem-activity
  boundaries within ±0.5 s of the Demucs stem curve + non-overlapping IQRs
  on the 25 ms RMS envelope. **Until loop 6 validates it, the snapper
  stay-rule patch, the mouth-open-vs-quiet gate, and CCA AV-sync are all
  still blocked — they calibrate on this curve, in that order.**
- **L5-#4 G7** — unbuilt. **L5-#5 R5** — unbuilt.
- **L5-#6 RMVPE on the MDX stem: the definitive vibrato arbiter.**
  WuBuRVC's RMVPE tracker (corr 0.9999, already built) on the MDX stem,
  then the c11_vibrato falsifier method. Bar: 5–7 Hz PSD peak AND sung
  median depth ≥20c with non-overlapping IQRs, or the straight-tone verdict
  closes for good. **Unrun (loop 6 #5).**
- **L5-#7 Snapper vocal-flux — MEASURED, FAIL both flavours**
  (mix p=0.63, vocal p=0.50; errors 0.5043 vs correct 0.4714). The mechanism
  is structural: the snapper snaps TO flux peaks, so error snaps sit near
  peaks too. **Dead as stay-rule evidence.**
- **L5-#8 F0-source rule (NEW, from the vibrato re-measurement): never use
  a saved pYIN track's f0_hz as "the voice's F0" without a pinning audit.**
  Sprint 8's saved tracks are NOT voice-F0 tracks (mix 81% pinned at the
  50 Hz floor, stem 63% pinned at the 800 Hz ceiling). The
  stem-autocorrelation reference (median F0 238.8 Hz) is the correct voice
  source on MV-14 until RMVPE-on-stem replaces it.
- **L5-#9 TSM squeeze-guard band — LANDED in c11_tsm** (committed
  90a7ea62, all 7 bars PASS): guard hard 0.5 CONFIRMED (0.33× fatal, 0.60×
  survives); operational guard stays 0.7, [0.5,0.6) stays WARN. M7
  words-3+ onset RMS **52.9 ms** (prototype 69.3 ms); identity **19/23**
  with guard; OLA256 fallback **23/23**. **Still owed: the listening check
  (human ear — ASR cannot judge perceived quality).**

### Sprint 7 / TSM validation / media probes (the measured tooling the shows stand on)
- **C11 Farneback flow (sprint 7)** — validated vs cv2; the flow estimator
  R5 builds on. `flow_curve.py` exists and has never been run on a
  delivered master as the GAP-1 cut-energy check — wire it into volley QC.
- **TSM M6 duplicate ratio (sprint 1/2)** — the live motion gate: flag for
  EYE REVIEW when usable-window M6 > 0.10 AND longest duplicate run ≥
  0.30 s; never auto-reject; never full-take scope. Master-level: MV-8 v2
  0.197 vs v3 0.049 (4.0× separation).
- **Media probes P0–P5 (measured 2026-11-12):** P1 resume chaining PASS
  (snapshot id alone continued V-03's pier ending; frame-0 MAE 45.24 vs
  the resumed ending; navy 62.2% at f0); P2 three-image PASS (three worlds
  visited, clean subject handoffs, ~1.5s / ~4.5s / ~4s per world); P3
  style-only PASS (style carries to an unrelated subject; no leak past the
  f0 anchor; frame 0 IS the ref); P4 **7 seconds FAIL — snaps to 10.000s**
  (durations quantize to {5, 10} only); P5 text-first PASS (hue held:
  magenta 20.31% vs 0.11% image-first — text-first when hue matters under
  aspect conflict). P2 aspect note: bare "16:9" LOSES to attached images
  (returned 3:2) — use "in exactly 16:9 aspect ratio" (survey ranked #4).
- **Anabology "Escape Velocity" (lilypad 2026-11-12):** the word grid as
  the contract (third independent build of Demucs → word-grid → director);
  measured lip-sync, cut on drift (cut on the last eighth note before
  drift, continue from that frame; 86% of sung seconds verified in sync);
  identity lives in the prompt text, not reference images; the through-line
  device (code-drawn split-flap countdown as the spine); type mode per shot
  (subtitle/coverline/masthead/strobe); keep generation inputs in colour,
  apply the look in post; two clips must never start from the same frame.
- **SoundBoost (lilypad 2026-11-10):** cut density follows measured
  loudness; storyboard-first as a cost gate (the reference-stack still is
  the cheap gate — a scene whose still fails never spends a volley slot);
  surgical re-fire; auto-retake with model switch (a take failing the same
  gate twice gets a different axis, not the same brief re-rolled); one
  location, light as the scene change; cover as final frame.
- **@nu_vogue_art (lilypad 2026-11-11):** the pose is the cut (a held
  editorial pose at each 10s boundary, the world changing around the pose);
  one look, many genres (the look as the carry); calm as a gear (a slow
  meditative float for bridges/outros); Grok Imagine as quick-test sketch
  tool; the one-line mood brief.
- **@deadsun_0 (lilypad 2026-11-09):** section-review the long prompt
  (Seedance prompts run to thousands of words; unreviewed sections hide
  the failures); locked-off camera + escalation + shout punchline as a
  10s-beat structure; model-role split; let-the-AI-decide-the-shot loose
  mode; foley as a named beat.
- **@clawdslop (lilypad 2026-11-08):** deadpan one-liner as the whole
  concept (one premise per 10s beat); scale play (tiny figure vs oversized
  world); one-object worlds; lens choice as the joke.
- **@pixhell (lilypad 2026-11-07):** loose-prompt + strong curation
  (a second mode beside Slopcannon's tight brief, for visual slots that
  want surprise); contest-as-shipping-engine.
- **Blind-draw form ideas banked so far:** THE COMPASS (L1), THE VESSEL
  (L2), THE CRADLE SHOT, THE SATELLITE ORBIT, THE HARBOR, THE RIVER,
  THE FEATHER, THE SAILBOAT. Each is a continuity object; test as a
  still-chain pair before volley use.

---

## §2. What NOT to do — the dead list

Every item here has a measured failure behind it. "Do not" means do not
spend a sprint, a volley, or a planning cycle on it — the bar was held and
it did not meet it, or the measurement says the premise is false.

### Dead sensors (do not build, do not re-run, do not cite as a plan)
1. **C11 voicing gate (YIN/pYIN + CPP + HNR) as a boundary sensor.**
   Sprint 8: boundaries 8/24 mix, 14/24 stem best of 150 combos vs the
   ≥80% bar; 0 combos reach it; medians within 0.04 dB; recall ~0.52–0.55.
   Demucs/MDX stays the segmenter. (The pYIN *implementation* is validated
   — corr 1.0000 on the mix leg — but the F0 tracks it saves are pinned,
   L5-#8. Implementation ≠ measurement.)
2. **Vibrato (5–7 Hz F0 modulation) as a sensor.** Straight-tone chant;
   re-measured on the correct F0 source, the measurement is ambiguous by
   its own rule (sung 114c vs instrumental 71c, IQRs overlap, bleed
   highest). Only RMVPE-on-stem (L5-#6) can reopen this, and only if it
   shows a 5–7 Hz PSD peak AND ≥20c with non-overlapping IQRs.
3. **Formant / LPC stability.** Wrong direction on the mix (p=0.52),
   parameter-unstable across orders (14 vs 18 disagree in direction), and
   fails on the stem too.
4. **Spectral entropy (birdsong).** Vocal-band effect 0.006 with IQRs
   overlapping almost completely (a large-n artifact, p=1.8e-10 on a
   useless separator); full band wrong direction; stem fails the same way.
5. **Jitter / shimmer / voice-break degree.** Pre-check fails on all three
   Titze conditions (SNR −4.55 dB, Type-1 4.64%, HNR 1.69 dB). The
   voice-quality shelf is closed.
6. **HPSS harmonic power as a vocal-activity boundary.** Sprint 6: 12.5%
   vs the 80% bar. Harmonic ≠ vocal.
7. **Snapper vocal-flux as stay-rule evidence.** Both flavours fail all
   three statistics; the mechanism is structural (the snapper snaps TO flux
   peaks). Dead.
8. **CCA AV-sync and the MAR mouth-open gate as *buildable now*.** Both are
   owed and valid as research, but both are blocked on a sensor that passes
   the held bar — currently only MDX stem activity (L5-#3, loop 6
   validating). Do not schedule a CCA or MAR build until loop 6's #2 lands.
9. **MSAF / DTW / Viola-Jones as *buildable now*.** Valid, unbuilt, and
   gated on dependencies that do not exist yet (c11_frames for the face
   box and the TransNetV2 shell; MSAF needs no gate but no one has run it).
   They are queue items, not available tooling. Do not write a show plan
   that assumes a face box exists.
10. **wubu_synth as a code generator.** Toy; see L2-#13. The
    `c11_scaffold` template library is a build from hand-written templates,
    not an adoption.

### Dead axes and dead myths (do not plan around these)
11. **The short-vehicle myth.** Slopcore prompts are NOT short (158-word
    median expanded; lips 251.5). The survey's ranked #1 ("short vehicles")
    was built on a false premise. What transfers is structure — kinds,
    footer, macros, pilot (L3-#7) — not length. The short-vs-long A/B test
    is still a legitimate *experiment* for a first show volley; it is not a
    settled rule, and no show plan may claim short vehicles are proven.
12. **"Request any duration."** Durations quantize to {5, 10} (P4: "exactly
    7 seconds" → 10.000s). Plan takes in 5s or 10s only; cut in assembly
    for anything else. (Note a discrepancy on file: a 2026-11-04 skill note
    records a 9-second request returning 9.000s. The P4 measurement is
    newer and on the current tool; {5,10} is the planning rule until a new
    probe re-tests 9s. Do not plan a unit on a 9s take.)
13. **Bare "16:9" in vehicle text.** Loses to attached images (P2 returned
    3:2). Every vehicle with an image attached carries "in exactly 16:9
    aspect ratio" in the exact form.
14. **Image-first ordering when hue matters.** Image-first lost the magenta
    walls (0.11%); text-first held them (20.31%, P5). When a show's palette
    must survive an aspect conflict, the text entry goes first.
15. **Restating appearance per vehicle.** Appearance restatement eats the
    vehicle budget and invites the model to redraw the frame (Larund;
    Runway Gen-4 guide). Identity lives in macros + the reference stack,
    written once and expanded everywhere (L3-#7c). A vehicle restates the
    macro name, not the whole description.
16. **Asking the generator to write text.** Any name, number, title, or
    lyric the audience must read is post. The generator's text is garbled
    text; five of MV-14's seven REJECTs were G2 subtitle failures, and the
    audit's lesson stands: the anti-text WORDING axis is dead — the
    COMPOSITIONAL axis (fill the bottom third with set, so there is nowhere
    for a subtitle to land) is 2/2. For the shows: stage the bottom third
    full (set, object, hands) AND put the readable word in post.
17. **A third reroll of the same vehicle.** Retire + restage from scratch
    instead (skill hard stop). A take failing the same gate twice gets a
    different axis, not the same brief re-rolled (SoundBoost auto-retake).
18. **Two clips starting from the same frame.** Anabology's storyboard rule
    (and WuBu's no-reuse law): every unit's first frame differs from every
    other unit's first frame. The continuity object may repeat; the frame
    may not.
19. **Frozen frames during words, and frozen graphic layers.** The motion
    law applies to the post layer too: a kinetic line that sits still while
    words play is a frozen frame. The graphic layer must move (slow drift,
    pulse, counter tick) while words sound.
20. **Lowering a bar because the sensor failed.** The 80% boundary bar, the
    M6 gate, the 0.5 TSM guard, the wordmark gate — all held, not lowered.
    A show plan that needs a lowered bar is a show plan that needs a
    different method.

---

## §3. Timing doctrine for the shows — how it differs from the MV doctrine

The MV timing doctrine (WORD-SYNC, per-word warping, tempo gospel, the
snapper as timing authority) was built for songs. The shows are
dialogue-first: one spoken line per unit at 7–9s, ≤9 words, and most units
have no song at all. Applying the MV doctrine literally would warp dialogue
takes to a song grid that does not exist. This section states the show
doctrine, and where the MV doctrine still applies.

### 3.1 The line placement dodges the take-head lag — by construction
The measured take-head mouth-lag (program audit R3; MV-10: visible mouths
lag their own generated audio ~0.5–1.4s at take heads) is the MVs' central
sync failure. The shows dodge it structurally: the unit's spoken line lands
at **7–9s into a 10s take**, six seconds past the lag window. By the time
the line is spoken, the mouth has been moving for seven seconds. The cliff
mouth (9–10s) is likewise late in the take. **The only take-head risk in
the shows is the HOOK (0–1.5s)** — and only where the hook is a mouth event
at frame 0. That is exactly one place: SHOW-1's next-unit hook mouth
(mid-word at 0.0s). Every other show's hook is a hand, an object, a written
word, a shown number, or a new world — none of which is a mouth event, and
three of which are post layers that cannot lag at all. See §4.1 for the
SHOW-1 fix (resume chaining, not fresh takes).

### 3.2 The transition device is the timing authority, not a song
In an MV, the song grid decides where every word lands. In a show, the
**transition device decides where every unit lands**: the mouth handoff
(SHOW-1), the carry (SHOW-2), the spoken→written name (SHOW-3), the
spoken→shown number (SHOW-4), the seat's gaze (SHOW-5). Each device has a
frame-exact contract:
- SHOW-1: the cliff mouth at 9–10s and the next hook mouth at 0–1.5s must
  be the SAME mouth, mid-word, different angle or different singer. The
  word carries the cut.
- SHOW-2: the carried object must be legible at 9.9s AND at 0.0s, same hand,
  same object. The object carries the cut.
- SHOW-3: the spoken name at 9–10s must be audible; the written name must
  be legible in frame at 0.0s of the next unit. The name carries the cut.
- SHOW-4: the spoken number at 9–10s must be audible; the shown number
  must be visible at 0.0s of the next unit, incremented exactly once. The
  number carries the cut.
- SHOW-5: the turn to the seat must land on the beat at 9–10s; the next
  unit must open FROM the seat's POV in a NEW world. The gaze carries the cut.
A unit that fails its device contract fails the episode, whatever else it
does well. The device contract is checked on extracted frames (onset
frames + the 0.0s/9.9s pair), never on the plan alone.

### 3.3 Where the MV doctrine still applies in full
- **Any sung line in any show** (SHOW-1's singer, SHOW-5's singer): the
  word-grid-as-contract applies. The sung line gets a word grid from the
  track (Demucs/MDX stem + Whisper ASR + snapper), anticipatory visual
  anchors sit ~0.10–0.15 s before the acoustic onset (L1-#2), sync tolerance
  is asymmetric (+45/−125 ms, L1-#3), and a bad span is repaired by a
  replacement visuals pack, never by heroic warp (user's standing rule).
  Per-word warping of a sung take uses the M7/TSM guard: hard 0.5, operational
  0.7, [0.5,0.6) WARN-flagged; OLA256 fallback when the guard trips
  (L5-#9). **The listening check is owed on every M7 warp** (human ear —
  ASR cannot judge perceived quality).
- **Kinetic type over any show unit:** the playbook applies in full —
  highlight leads 2–4 frames before onset, rest ≥1 beat of full legibility,
  no word-pop for fast fragments, per-line fs scaling capped at 1100px,
  zero double-backslashes (the MV-12/MV-13 defect: an extra `\` eats the
  following `\an` tag), frame-audit at word onsets.
- **Montage sections in any show:** cut density follows measured loudness
  (SoundBoost); cuts land on beats/word onsets (1–2 frames early is the pro
  feel); M6 gate on every take (flag for EYE REVIEW at window M6 > 0.10
  AND longest-dup-run ≥ 0.30 s); `flow_curve.py` (F-05) as the cut-energy
  check — wire it into volley QC, it has never been run on a delivered
  master.
- **The snapper stay-rule is still unbuildable** until loop 6 validates MDX
  stem activity (L5-#3). Do not plan a show re-warp that depends on the
  snapper's stay rule. Where a sung line needs re-timing, use the MDX stem
  directly (it exists now) and hand-check the anchors.
- **G7 (L3-#5) applies to show takes the moment it is built:** a take
  singing/speaking the wrong unit's line is a wrong-segment take. Until G7
  is built, the volley QC eye-read must check the line against the unit's
  planned line — the ledger cannot distinguish "doesn't happen" from
  "nobody caught it" (MV-2 proves it happens).

### 3.4 The dialogue-line tension, resolved
Two standing rules collide on the shows' spoken line, and this document
resolves the collision so no vehicle writer has to:
- The Slopcannon skill requires the exact lyric string in the performance
  window at least twice (it moves mouth completeness — the 2026-11-04 hook
  proof).
- The MV-11 rebuild hardening rule says **no lyric quotes in vehicles**
  (lyric quotes were the vector for burned-in text / subtitle failures).
- **Resolution:** the shows' spoken line is DIALOGUE (≤9 words, one line
  per unit), not a song lyric. The exact dialogue line stays in the
  performance window — twice, as the skill requires — because the mouth
  needs it. It stays there ONLY inside the "says/sings" instruction, and
  the {END} prohibition footer ("No text, letters or logos") plus the
  kinds system is what keeps the generator from rendering it. A SONG lyric
  (any line from a track) never appears in a show vehicle as quotable text.
  If a unit's line is a sung line from a track, the vehicle names the line's
  position ("the third line of the chorus") and the performance window
  carries the words once, inside the sings-instruction only — never as a
  standalone quoted block.

### 3.5 The 0.0s rule (the hook corollary)
The take-head lag window (0–1.5s) means: **never plan a mouth event at
0.0s of a fresh take.** A unit's HOOK (0–1.5s) may be, in order of
preference: (a) a resume-chained continuation (P1 — the mouth/hand is
already moving at frame 0 because the snapshot carries it); (b) a post-layer
graphic (name, number, counter, chalk — frame-exact at 0.0s by
construction); (c) a fresh world (seat POV, new location — nothing to
continue, nothing to lag). It may NOT be a fresh-take mouth opening on a
word at 0.0s. SHOW-1's hook mouth is case (a). SHOW-3's written name and
SHOW-4's shown number are case (b). SHOW-5's seat POV is case (c). SHOW-2's
carry is case (a) — the hand holding at 0.0s is a resumed hand.

---

## §4. Per-show application

Each show section: (a) the device and its craft problem, restated from the
show file; (b) which findings apply, and why; (c) concrete vehicle/prompt
templates; (d) fitting visual forms; (e) show-specific bans; (f) QC gates.
Templates are skeletons with slots in ⟨angle brackets⟩ — the vehicle writer
expands the macros and fills the slots per unit. Kinds are declared per
template (L3-#7a). Every template ends with the {END} footer (L3-#7b) and
the exact aspect line (survey #4). Identity is macro-managed (L3-#7c):
macros are defined once per show in the show's production bible
(`⟨MACRO:UNC⟩`, `⟨MACRO:LAURA⟩`, …) and the vehicle names the macro, never
restates the description.

**Shared template spine (all shows, all templates):**
```
KIND: ⟨lips | motion | insert⟩
[Text-first when hue matters: the text entry goes first; the image entry follows.]
at ⟨place⟩ — ⟨macro:character(s)⟩, ⟨macro:room/world⟩, ⟨one look, locked⟩.
Motion beats, keyed to the unit clock: 0–3s ⟨…⟩; 3–7s ⟨…⟩; 7–10s ⟨…⟩.
[Performance window for lips kind only — see §3.4.]
⟨Camera: one move, stated; light: stated; the carry/object: stated.⟩
Exactly 10 seconds, in exactly 16:9 aspect ratio.
{END} One continuous shot, no cuts. No text, letters or logos. No morphing, no duplicate props, no camera shake.
```
Duration line: "Exactly 10 seconds" (P4: {5,10} only). A 5-second take is
an insert or a cover slot, never a unit. Never request any other duration.

### SHOW-1 — THE MACHINE

**(a) Device.** THE MOUTH HANDOFF. Every unit ends on a sung word's onset —
a mouth visibly opening on a word. The next unit opens on the SAME mouth,
mid-word, from a different angle or a different singer. "No unit ends on a
closed mouth; no unit opens on a freeze." The show's central craft problem
IS its transition device — and it is the hardest device in the five shows,
because it depends on the one measurement the loops could not deliver: a
vocal-activity sensor that passes the held bar (§1, L5-#3).

**(b) Which findings apply.**
- **L1-#2 anticipatory anchors — LOAD-BEARING.** The cliff mouth must be
  OPEN at the word onset, which means the viseme starts ~0.10–0.15 s
  BEFORE the onset. The vehicle stages the mouth opening at 9–10s so the
  open lands on the onset; the next unit's hook mouth is mid-word at 0.0s,
  which is a take-head event — see (c) template M1-H.
- **L1-#3 mouth-open-vs-quiet gate — BLOCKED, then the show's QC.** The
  gate calibrates on MDX stem activity once loop 6 validates it (L5-#3).
  Until then the handoff is eye-checked on extracted frames (mouth OPEN at
  both onsets, 68.42/68.74-style paired reads — the MV-13 Q4 method: S25's
  pre-roll WORKED, S04's did not; pre-roll is necessary, not sufficient —
  the mouth event must be MEASURED, never assumed).
- **R3 take-head mouth-lag — the show's central risk, dodged everywhere
  except the hook.** The line at 7–9s is past the lag window (§3.1). The
  hook mouth at 0.0s is INSIDE it — hence resume chaining.
- **P1 resume chaining — THE handoff mechanism.** A snapshot id alone
  continued V-03's pier ending into a new 10s clip (MAE 45.24, navy 62.2%
  at f0). For SHOW-1: the cliff unit's snapshot IS the next unit's
  continuation — the same mouth, already moving at frame 0, from a
  different angle or a different singer. Resume is the fixed-seed
  substitute; the two-image last-frame chain is the fallback for fresh
  starts (resume needs a prior snapshot). **Do not build a SHOW-1 handoff
  on two fresh takes and hope the mouths match — that is the MV-10 failure
  repeated as a format.**
- **P2 three-image journey — the wrong-singer flip.** The viral bet (cat →
  girl, same word, same pitch) is a subject change at a world boundary:
  P2 proved the subject changes cleanly at the boundary (cat → dog, no
  leak either way) with ~1.5s / ~4.5s / ~4s per world. The flip unit is a
  three-image call: singer A world → morph → singer B world, the word
  carried across the boundary.
- **L3-#5 G7 — load-bearing for this show.** A take singing the WRONG line
  breaks a handoff silently (the mouth opens on a word that is not in the
  song — which in SHOW-1 is also the show's cliff device, so a wrong-segment
  take reads as a plot event instead of a QC failure). Until G7 is built,
  every SHOW-1 take's ASR is hand-checked against its unit's planned line.
- **L2-#3 CCA AV-sync — the future measurement.** Once a face box exists
  (L2-#5) and the MDX stem-activity curve is validated, CCA gives every
  handoff a number (peak lag = offset, peak height = sync score) instead of
  an eye-read. Bar: 2× separation on MV-8 v2/v3 to pass. Unbuilt; do not
  plan on it.
- **A1/A4 kinetic type — the dropped-word chorus.** The hook the machine
  cannot hear is carried by picture alone: the line is post type (HIGHLIGHT
  preset, full line visible, active word pops 2–4 frames before onset) over
  a plate. The audience completes the sing-along.
- **L2-#2 birdsong / L3-#1 vibrato / L4 formant+entropy — DEAD for this
  show.** The machine's mishearing is a plot point, not a sensor problem;
  no classical voice feature will find the dropped word. The dropped word
  is found by the MDX stem (L5-#2) or by ear.

**(c) Vehicle templates.**
- **M1-H — mouth-handoff unit (the show's atom).** KIND: lips. Resume from
  the previous unit's snapshot id (P1) — never a fresh take for the hook
  mouth. Text-first. "at ⟨the cutting room / control room⟩ — ⟨MACRO:the
  singer⟩, mouth already open mid-word at frame 0, same mouth as the
  previous unit, new angle. 0–3s: the mouth finishes the carried word, the
  crew works around it; 3–7s: the machine answers wrong (⟨a readout flips /
  a take file appears⟩); 7–10s: ⟨CHARACTER⟩ speaks the unit line at 7–9s
  (performance window, §3.4), mouth opens on the cliff word at 9–10s and
  HOLDS open into the cut. Exactly 10 seconds, in exactly 16:9 aspect
  ratio. {END} …" — plus the never-leaves-the-place clause (MV-11
  hardening): "the camera never leaves the ⟨room⟩."
- **M1-F — wrong-singer flip unit (viral bet).** KIND: lips, three-image
  call (P2). Images: singer-A world → singer-B world (the third image is
  the flip's landing world). "at ⟨place⟩ — ⟨MACRO:singer A⟩ sings the word;
  at the boundary the world changes and ⟨MACRO:singer B⟩ continues the
  SAME word, same pitch, mouth open on the same vowel. The word never
  breaks. Exactly 10 seconds, in exactly 16:9 aspect ratio. {END} …"
  Budget ~1.5s / ~4.5s / ~4s; the flip lands in the middle world, not at
  the cut.
- **M1-W — machine-answers-wrong unit (STATE/TURN coverage).** KIND:
  motion. No singing. "at ⟨place⟩ — ⟨MACRO:crew⟩ works; the machine's
  ⟨readout / roster page / take file⟩ changes on its own at ⟨beat⟩. Mouths
  remain closed and still throughout. Exactly 10 seconds, in exactly 16:9
  aspect ratio. {END} …" The wrongness is shown (a fix arriving BEFORE its
  mistake), never explained.
- **M1-D — dropped-word chorus unit.** KIND: insert (plate = exact first
  frame, silent) + post kinetic type. The generated take is a plate (the
  crew listening, mouths closed); the hook line is A1/A4 kinetic type in
  post. The vehicle carries NO lyric text (see §3.4).

**(d) Fitting visual forms.** A1 kinetic lyric video (dropped-word chorus);
A4 karaoke-highlight (sing-along); C1 beat-matched montage (the machine's
wrong answers as a cut sequence); D2 HUD overlays (machine readouts, roster
pages — post, never generated); F3 hero object (the take file with no volley
— the object that proves someone is firing without UNC). The VESSEL as the
continuity object for the take file (handed on each unit).
**(e) Bans.** No fresh-take hook mouth at 0.0s (§3.5). No unit ending on a
closed mouth. No singing character at center for a whole unit (visual-first
directive — the mouth is the instrument, the room is the picture). No
generated text on the machine's readouts (D2 post only). No third reroll of
a handoff vehicle — restage the handoff (different angle, different singer,
resume instead of fresh).
**(f) QC gates.** Handoff pair check: extracted frames at the cliff onset
(9–10s) and the next hook (0.0s) — same mouth, OPEN at both, different
angle/singer. G1 identity (the singer is who the macro says). G2 text
(zero generated text). M6 on the take. Mouth gate on the master: every cliff
mouth reads OPEN at onset. G7 on the take ASR vs the unit's planned line
(hand-check until the gate is built).

### SHOW-2 — THE TENTH SECOND

**(a) Device.** THE CARRY. Whatever a character is holding, touching, or
mid-word on when the cull hits is CARRIED into the next unit — same object,
same hand, same sentence fragment, new world around it. "If nothing is
carried, the unit is a cold open and the character has to re-earn the
audience from zero." The craft problem is legibility: the carried object
must be legible in both units or the audience loses the thread.

**(b) Which findings apply.**
- **P1 resume chaining + P2 three-image journey — THE device mechanics.**
  The carry IS a continuation: P1 (snapshot continues the scene, no image
  resent) is the default carry; P2 (three worlds, subject/object handoff
  at the boundary, ~1.5s / ~4.5s / ~4s) is the carry across a world change.
  The parcel held at 9.9s is a parcel held at 0.0s because the snapshot
  carries it — not because two takes happened to match.
- **L2-#7 TransNetV2 shell — the morph-point locator (unbuilt, queued).**
  The carry survives the morph only if the morph does not eat the object:
  histogram-difference + frame-similarity locates the ~0.5 s morph point
  within ±0.2 s. Until it is built, the morph point is eye-checked on the
  contact sheet (the object legible on both sides of it). Larund's rule,
  inverted for this show: keep the OBJECT identical between frames, change
  only the world — if the world and the object both change, the model blends
  them into a warped morph and the carry is lost.
- **The blind-draw carry objects — test as still-chain pairs first.**
  THE VESSEL (carried), THE FEATHER (weightless, falls the same way in any
  world), THE SAILBOAT (travelling), THE RIVER (flowing), THE CRADLE SHOT
  (swinging between worlds), THE SATELLITE ORBIT (orbits once per 10s
  beat, cut hides as it passes behind the subject). The parcel is the
  show's own carry; the blind-draw forms are the alternate carries for
  units where the parcel is not in play. Each is tested as a still-chain
  pair before volley use (loop-report rule).
- **SoundBoost "one location, light as the scene change" — the world-change
  economy.** The street/depot/wall are few locations; section changes ride
  on light colour, not on moving camera or set. Cheaper, and the carry stays
  legible because the camera does not move.
- **@nu_vogue_art "the pose is the cut" — the courier's held pose.**
  Strike a held editorial pose at each 10s boundary (hand holding the
  parcel, mid-stride) and let the world change around the pose. Body-carried
  continuity, same family as MV-13's tablet / MV-14's CLIP.
- **I1 countdown form + D1 counter graphic — the visible countdown.**
  The chalk tally, the parcel stamp, the number called by SUPER NUMBER HEAD
  are post graphics (ASS/PNG), incrementing ON the beat that names them.
  The tally is a state-list container (one morphing graphic through fixed
  beat windows), not a cut.
- **Cut density follows measured loudness (SoundBoost)** — the cull hits
  every 10s regardless, but the cutting INSIDE a unit follows the unit's
  energy curve, not a uniform grid.
- **L1-#4 piecewise grid — the cull IS the section structure.** The world
  rebuilds every 10s; the grid's sections are the units themselves. No
  global-phase assumption survives a cull by definition.

**(c) Vehicle templates.**
- **T2-C — carry unit (the show's atom).** KIND: motion. Resume from the
  previous unit's snapshot id (P1). Text-first when the parcel's hue matters.
  "at ⟨the depot door / the street / the chalk wall⟩ — ⟨MACRO:THE COURIER⟩,
  ⟨hand⟩ holding ⟨the parcel⟩ at frame 0, already mid-stride, already moving.
  0–3s: the carry is shown (hand, object, half-sentence); 3–7s: the job in
  this version of the world (⟨the street has moved / a door is gone⟩);
  7–10s: ⟨CHARACTER⟩ speaks the unit line at 7–9s; 9–10s: the cull hits
  mid-gesture, the hand is STILL holding at 10.0s. Exactly 10 seconds, in
  exactly 16:9 aspect ratio. {END} …" + "the camera never leaves the
  ⟨street/depot⟩."
- **T2-W — chalk-wall unit.** KIND: insert (plate = exact first frame,
  silent) + post graphic. The generated take is the wall and the Watcher's
  hand with chalk; the tally/detail is a D1 post graphic that increments ON
  the naming beat. The vehicle stages the hand and the wall; it never asks
  the generator to write the detail.
- **T2-N — count-called unit.** KIND: motion. SUPER NUMBER HEAD calls the
  cull number; the number is post type (A1 SLAM on the number word) + a
  D1 counter tick exactly ON the naming word.
- **T2-J — world-change unit (three-image).** KIND: motion, three-image
  call (P2). "at ⟨world A⟩ — the courier carries the parcel through ⟨world
  A⟩; the world becomes ⟨world B⟩; the parcel never leaves the hand. Exactly
  10 seconds, in exactly 16:9 aspect ratio. {END} …" Budget ~1.5s / ~4.5s /
  ~4s; the parcel is the constant, the world is the variable.

**(d) Fitting visual forms.** F3 hero object (the parcel); F2 environment
journey (the street/depot as a travelling world); D1 counter graphic (the
tally); D2 HUD (parcel stamps, depot readouts); I1 countdown/list form (the
chalk wall as a state-list container); C1 montage (the job's beats inside a
unit); H3 crowd layer (the street lived-in behind the courier).
**(e) Bans.** No uncarried cut except a deliberate cold open (and the show
file treats an uncarried cut as a planning failure — flag it in the plan,
don't discover it in QC). No morph that eats the carried object (check both
sides of the morph point). No world change that moves the camera AND the
object (one moves; the other holds). No generated chalk writing (post only).
**(f) QC gates.** Carry-pair check: frames at 9.9s and 0.0s — same object,
same hand, legible in both. Morph-point check: object legible on both sides
of the ~0.5 s morph. M6 on the take. Count audit: the tally/counter
increments exactly once per unit (frame reads at onsets). G1 identity (the
courier is the courier). The carry challenge (viral bet) is itself a QC
signal: if a viewer can duet the next ten seconds from the carried object
alone, the carry worked.

### SHOW-3 — THE ROSTER

**(a) Device.** THE NAME SPOKEN ALOUD. Every unit ends with a name spoken
aloud. The next unit opens with that name ALREADY WRITTEN somewhere new: on
a different page, in a different hand, on a door, on a shift board. "A name
the audience cannot read is a transition that failed — and the keeper
notices, because a name that cannot be read is a name the roster is hiding."
The craft problem is legibility twice over: the spoken name must be audible,
the written name must be readable.

**(b) Which findings apply.**
- **§0 rule 4 (no generated text) — LOAD-BEARING, more than any other
  show.** The written name is the transition device, and the generator
  cannot be trusted to write it. The name is ALWAYS post: ASS/PNG overlay,
  timed from the unit grid, burned over a generated plate (the hand, the
  page, the roster, the door — staged with the bottom third full of set so
  there is nowhere for a subtitle to land, the compositional axis that is
  2/2 in MV-14). **A SHOW-3 vehicle that asks the generator to render a
  name is wrong before firing.**
- **A1/A3 kinetic type + D1 roster grid — the name as design.** The roster
  page is a typographic poster (A3: big display name, small credit lines,
  rules/bars, WuBu palette, max 2 primaries + bone + ink); the roster grid
  gains a name per unit (D1: the graphic's state change lands ON the word
  that names it). The circled name is a post-drawn circle (ASS `\p1` or PNG)
  over the post-set name.
- **I1 state-list — the roster board as one morphing container.** Instead
  of cutting between roster pages, carry the whole roster in one container
  that transforms through fixed beat windows (hook → problem → reveal →
  proof → close), each state landing on its window's onset. The container's
  continuity IS the structure.
- **SoundBoost "one location, light as the scene change" — the room.**
  One room, one roster, one lamp, one chair. Section changes ride on light,
  not on set moves. The gothic register is a lighting register.
- **L1-#2 anticipatory anchors — the spoken name.** The name at 9–10s is
  spoken at 7–9s (the unit line) AND as the cliff (the name spoken aloud
  at 9–10s). The cliff name is a mouth event late in the take (past the lag
  window); the next unit's written name is post (no lag possible). The
  handoff's fragile half is the spoken half — stage the mouth opening
  0.10–0.15 s before the name's onset.
- **L3-#5 G7 — the name IS the lyric set.** A take speaking the wrong name
  is a wrong-segment take that reads as a lore event (a name the roster is
  hiding). Hand-check every take's ASR against its unit's planned name
  until G7 is built.
- **@clawdslop deadpan one-liner — the register.** One flat absurd premise
  per 10s beat, held, no plot: "Two keepers, one night." The roster room's
  deadpan is the joke and the dread at once.
- **The Critic loop's phone test — the legibility bar.** The written name
  must read at 360px wide. If it doesn't, the transition failed regardless
  of its frame scores — restage the name (bigger, higher contrast, different
  slot), don't polish the take.

**(c) Vehicle templates.**
- **R3-S — name-spoken unit.** KIND: lips. "at ⟨the roster room⟩ —
  ⟨MACRO:THE KEEPER⟩ reads aloud, mouth clearly visible, the roster open
  before him. 0–3s: the name, written — show the page, the hand, the
  circle (post name added in assembly; the take shows the hand and the
  page only); 3–7s: the room answers (⟨a second keeper / a kept shift /
  a name in the wrong hand⟩); 7–10s: ⟨CHARACTER⟩ speaks the unit line at
  7–9s, then speaks the name aloud at 9–10s, mouth open on the name.
  Exactly 10 seconds, in exactly 16:9 aspect ratio. {END} …" + "the camera
  never leaves the roster room."
- **R3-W — name-written unit (the next unit's hook).** KIND: insert (plate
  = exact first frame, silent) + post name. The generated take is the page /
  door / shift board, the hand, the lamp — NO text in frame. The name is
  burned in post at 0.0s, already legible. The vehicle stages the surface
  the name will sit on (clean, well-lit, bottom third full of set).
- **R3-R — roster-room unit (STATE/TURN coverage).** KIND: motion. The
  keeper reads; the room answers. Mouths closed except the unit line.
  Light changes carry the section change (golden memory / blue present —
  the SoundBoost "If You Turn Your Back" device: 42 scenes in ONE house,
  light as the scene change).
- **R3-C — circled-name unit (viral bet).** KIND: insert + post. A hand
  circles a name on the roster; the circle is post-drawn; the name is post-
  set. The take is the hand and the page. Built for the duet: the audience
  circles their own name.

**(d) Fitting visual forms.** A1 kinetic lyric video (the name as hero type);
A3 typographic poster (the roster page as design); D1 graphic shapes (the
roster grid gaining a name); I1 countdown/list form (the roster board as a
state-list container); E1 stop-motion / paper-cutout (the roster as a
physical book, stepped motion — the gothic register's texture); H2
procedural texture (paper/grain plates under the type, palette-exact, no
drift between units).
**(e) Bans.** No generated handwriting, ever. No name that only becomes
readable once it stops moving (Playbook: legible mid-flight, not just at
rest — audit a frame mid-move). No word-pop for the name (HIGHLIGHT form:
the full name visible, the circle lands on it). No unit ending without a
name; no unit opening without that name already visible in frame (show
file's rule — a violation is a failed transition, not a nit).
**(f) QC gates.** Name-pair check: the spoken name (ASR + mouth read at
9–10s) matches the written name (frame read at 0.0s of the next unit) —
same name, same spelling. Phone test at 360px on the written name. G2 text
(zero generated text — any text in a frame must trace to the post layer).
M6 on the take. Stranger test on the hook: a viewer who has never seen the
plan watches once and can say whose name it is.

### SHOW-4 — THE COUNT

**(a) Device.** THE NUMBER ITSELF. Every unit ends on a number spoken aloud.
The next unit opens on that number ALREADY VISIBLE somewhere new: chalked,
stamped, lit on a board, worn on a badge — one higher. "The number must
increment exactly once per unit, in order, or the audience catches the show
cheating — and the characters know the audience counts too." The craft
problem is arithmetic: the show's central failure mode is a skipped number,
and a skipped number is also the show's central mystery. The number must be
exactly right everywhere, including the places where the plot says it is
wrong.

**(b) Which findings apply.**
- **Family G code-rendered graphics — the deterministic answer.** The
  counter is a number that must increment exactly once, in order, across
  episodes. Generation is approximate; code is frame-exact. The counting
  desk, the tally board, the stamp are G1 code-rendered scenes: `renderAt(t)`
  is a pure function of time, events land on exact frames, a fix is a code
  edit + re-render (deterministic — same input, same frames). **Proof gate
  (Taxonomy): no plan may promise a Family G scene until its renderer has
  passed a 10-second proof render on this VM, frame-audited.** Until the
  proof lands, the fallback is ASS/PNG (Families A/D) — which ships.
  The one-clock rule: code-rendered transitions key off the project's
  EXISTING beat grid — never a second beat extraction.
- **I1 countdown/list form — the show's native form.** A persistent overlay
  (the tally clerk's ledger, the counter, the badge) + a progress counter
  that increments ON the word/beat that names the next item. The counter
  increments on the naming word — never between items; the overlay reacts
  (pop/shift) on each increment and otherwise stays quiet.
- **D1 counter graphic + A1 SLAM + B2 beat accents — the number's grammar.**
  The number word gets the SLAM (hook word, ≤1 per line); the counter ticks
  exactly ON the naming word (D1 rule); beat accents peak ON the beat frame
  (1–2 frames early reads as groove, late reads as error). One accent family
  per section.
- **L2-#4 MSAF structure — the count's sections.** The count's episodes are
  sections; Foote/CBM boundaries are the fences for the piecewise grid
  (L1-#4). Unbuilt; until it lands, the section list is hand-marked and
  audited against the count itself (the count IS the audit: if the numbers
  don't add up, either the boundary or the count is wrong).
- **L2-#8 Thayer valence — the count's second axis.** Arousal (energy +
  tempo) plans cut density; valence (mode from chroma) is the second opinion
  on section boundaries. Unbuilt; the hand-marked section map stands until
  then.
- **C3 split-screen — the two ledgers.** The counter's count and the tally
  clerk's audit count disagree by exactly one, every time. Two panels: the
  counter + the clerk, the number + the number-one-higher. Panel emphasis
  (scale-up of the active panel) lands on the singer-change frame — here,
  on the count-change frame.
- **@anabology through-line device — the split-flap countdown as spine.**
  A code-drawn split-flap board that counts through the episode and flips
  its message at the climax. SHOW-4's version: the board counts the
  episode's number and flips to the skipped number at the turn.
- **The count audit IS the QC.** Every episode's count starts where the
  last episode's ended — numbers continuous across episodes, audience can
  check. The frame-audit loop verifies the number at every onset: extract
  frames at number onsets, read the number, check +1. A skipped number the
  plot did not order is a failed take, not a mystery.

**(c) Vehicle templates.**
- **C4-N — counting unit (the show's atom).** KIND: motion + post counter.
  "at ⟨the counting desk⟩ — ⟨MACRO:SUPER NUMBER HEAD⟩ counts, ⟨MACRO:THE
  TALLY CLERK⟩ keeps the second count in her ledger. 0–3s: the number,
  shown (post counter/tick at 0.0s, already visible); 3–7s: the counting in
  this version of the world (⟨a chair appears / a viewer leaves / a cull
  eats a digit⟩); 7–10s: ⟨CHARACTER⟩ speaks the unit line at 7–9s, then
  counts the number aloud at 9–10s, one higher. Exactly 10 seconds, in
  exactly 16:9 aspect ratio. {END} …" + "the camera never leaves the
  counting desk." The number is post (ASS counter / PNG tick); the vehicle
  stages the desk and the hands, never the digits.
- **C4-L — two-ledgers unit.** KIND: motion, C3 split-screen in assembly.
  Two takes (counter's desk, clerk's ledger) cut as panels; the panel
  emphasis lands on the count-change frame. Each take is a single-panel
  vehicle; the split is assembly, not generation.
- **C4-S — skipped-number unit.** KIND: motion. The count jumps; the
  audience hunts the missing digit. The vehicle stages the jump (the
  counter will not say the number — silence as subtext, the number he will
  not say does the work). The skipped digit is recorded in the plan (which
  number, which unit) so QC can tell an ordered skip from a failed take.
- **C4-P — sell-the-count unit.** KIND: lips. PETER sells the count as an
  audience; the contract with the empty signature line is a post graphic
  (D2 HUD). The line at 7–9s is the pitch; the cliff is the count spoken
  aloud.

**(d) Fitting visual forms.** I1 countdown/list form (primary — the show IS
a list); G1 code-rendered scenes (the counting desk, the split-flap board);
D1 counter graphic; D2 HUD (tally readouts, stamps, badges); A1 SLAM (the
number word); B2 beat accents (the count's pulse); C3 split-screen (the two
ledgers); G2 code-rendered kinetic type for the hero count moment (if the
renderer proof lands).
**(e) Bans.** No generated digits, ever (same as SHOW-3's names). No number
that increments between items or twice in a unit (the counter increments ON
the naming word, never between). No second beat extraction for a project
that already has a beat grid (one-clock rule). No Family G scene promised
before the 10-second proof render passes. No rounding down (the counter
refuses to round down — the comedy is that the world refuses to add up).
**(f) QC gates.** Count audit: frame reads at every number onset — the
number increments exactly once per unit, in order, continuous across
episodes; ordered skips recorded in the plan, unordered skips are failed
takes. Phone test on the shown number. G2 text (zero generated text). M6
on the take. Stranger test: a viewer who has never seen the plan watches
once and can say what number it is.

### SHOW-5 — THE LAST SEAT

**(a) Device.** THE SEAT'S GAZE. Every unit ends with the camera turning to
the seat — a slow turn, a glance, a performer looking straight down the lens
at the one viewer. The next unit opens FROM the seat: the camera is the
viewer now, looking back at a different act on a different stage. "The
seat's view must be a NEW world, not the same room from the other side."
The craft problem is eyeline and scale: the turn must land on the beat, and
the seat's view must be a new world.

**(b) Which findings apply.**
- **F1 dance / movement performance — the show's native language.** The
  Dancer's one move per episode is the viral engine: one move the audience
  can steal, repeat, duet. The hit of the move (landing, clap-frame,
  turn-stop) lands ON the beat/onset; continuous movement need not mime
  words. Mouths closed or unreadable; the body carries the beat. **Dance
  needs no lip-sync — SHOW-5 is the least sync-dependent show, which is
  why it ranks high in the build order (§5).**
- **P2 three-image journey + P1 resume chaining — the gaze handoff.**
  Looked-at → looking is a camera-position handoff: the cliff unit ends on
  the performer's eyeline down the lens; the next unit opens from the seat's
  POV. As a three-image call, the worlds are performer → seat → new stage,
  ~1.5s / ~4.5s / ~4s; as resume chaining, the seat's POV continues the
  room the performer was looking at — but the show file forbids the same
  room from the other side, so the seat's POV is a FRESH world: use the
  two-image/three-image call for the handoff, not resume (resume continues
  the same world; the seat's view must be new). This is the one show where
  resume is the WRONG tool for the transition — a sharp, deliberate
  exception to the P1 default.
- **@nu_vogue_art "calm as a gear" — the bridge/outro slot.** The
  high-energy show's slow meditative float is a deliberate device for
  bridges and outros: a unit that floats instead of performing. SHOW-5's
  variety bill needs the calm gear or every episode is a shout.
- **@deadsun_0 locked-off camera + escalation + shout punchline — the
  10s-beat structure for the act.** One fixed frame, rhythmic escalation in
  pulses, one shouted line. The seat answers (a light, a sound, a warm
  chair) as the punchline's punctuation — H1 particle layer / B2 beat
  accent, apex ON the beat.
- **A2 word-fly — the sung line beside the act.** The Singer's line flies
  beside the dancer, not under her: type choreographed against the picture,
  landing ON the word onset (start the move 150–300 ms early so it settles
  ON the word). The line is post; the dance is generated.
- **SHOW-1's wrong-singer flip, shared.** "Sing to the seat" is the same
  cat-vs-girl flip (M1-F template, P2 three-image call). The audience picks
  a side. The flip is SHOW-1's device borrowed for one chain — the two
  shows share the singer, so they share the flip.
- **C3 split-screen — performer + seat reaction.** The act plays in one
  panel; the seat answers in the other (a light, a warmth, the chair). The
  reaction must play DURING the other's line without covering it with a
  closed mouth in full frame — PiP insert cuts on beats.
- **L1-#2 anticipatory anchors — the turn to the seat.** The eyeline turn
  at 9–10s must LAND on the beat; the turn starts 0.10–0.15 s before it
  (the visual lead is the same shape as the viseme lead — the eye moves
  before the beat it is answering).

**(c) Vehicle templates.**
- **S5-D — dance unit (the show's atom).** KIND: motion. "at ⟨the stage⟩
  — ⟨MACRO:THE DANCER⟩, already mid-step at frame 0, already moving
  (motion law). 0–3s: the step, the move the audience can steal; 3–7s: the
  act changes for the seat — bigger, stranger, more honest; 7–10s: the
  turn to the seat begins, eyeline down the lens, landing ON the beat at
  9–10s. Mouth remains closed and still throughout. Exactly 10 seconds, in
  exactly 16:9 aspect ratio. {END} …" + "the camera never leaves the
  ⟨stage⟩." One move per unit; the move is named in the plan so the audience
  can steal it.
- **S5-P — seat-POV unit (the next unit's hook).** KIND: motion, fresh
  world (NOT resume). "at ⟨a new stage⟩ — from the seat's point of view,
  looking back at ⟨a different act⟩. The world is NEW, not the same room
  from the other side. 0–3s: the act, mid-motion; 3–7s: the act plays for
  the seat; 7–10s: the turn to the seat. Exactly 10 seconds, in exactly
  16:9 aspect ratio. {END} …" Two-image call with the cliff unit's last
  frame as the first image (the eyeline) and the new stage as the second —
  the morph carries the gaze across the cut.
- **S5-S — sing-to-the-seat unit.** KIND: lips (M1-F flip template, shared).
  The Singer sings the unit line at 7–9s; the seat hears the mouth. Post
  type (A2 word-fly) carries the line beside the singer. The cat/girl
  question stays open — the show keeps which one it is as an open question,
  so the vehicle never settles it.
- **S5-A — audition unit (song / story / joke / plea).** KIND: motion or
  lips by act. One act per episode; the register changes every episode, the
  seat stays. The act is staged for the seat, not the room ("play to the
  seat, not the room — the room rebuilds, the seat remembers").

**(d) Fitting visual forms.** F1 dance/movement (primary); F2 environment
journey (the stage that changes every episode); A2 word-fly (the sung line
beside the act); C3 split-screen (performer + seat reaction); H1 particle
layer (the seat's answer — a light, a burst, apex ON the beat); B2 beat
accents (the act's pulse); E3 animated cover plate (the episode's one-image
identity — the act's poster, push-in landing on the first vocal onset).
**(e) Bans.** No seat POV that is the same room from the other side (show
file's rule). No unit that forgets the seat (a unit performed for nobody is
a failed unit). No singing character at center for a whole unit (visual-first
directive). No resume chaining for the gaze handoff (it continues the same
world; the seat's view must be new). No dance move the audience cannot steal
(if the move can't be repeated by a viewer in 10 seconds, it is not the
viral bet).
**(f) QC gates.** Gaze-pair check: the cliff eyeline (9–10s) and the next
unit's seat POV (0.0s) — the look lands on the beat, the POV is a NEW world.
Dance-beat check: the move's hit lands ON the beat/onset (frame reads).
M6 on the take. G1 identity (the Dancer is the Dancer; the Singer's
cat/girl question stays open — never resolve it in a vehicle). The duet
test: a viewer can repeat the move from the clip alone — if not, restage
the move, don't polish the take.

---

## §5. Ranked build order across the five shows

Ranked by (1) how much of the show's craft is already measured and
buildable today, (2) how little it depends on the still-blocked sensors
(MDX stem activity, face box, CCA), and (3) the era order's stated goal:
"the goal is to best fix the transitions" (2026-11-08) and "viral
cartoons/stories/moments/dances/music explosions" as the engine. Each show
starts with a pilot (3 test clips, §0 rule 11) before any volley. The order
is a build sequence, not a value judgment — SHOW-1 is the era's flagship
subject (the machine) and it goes last precisely because its device is the
least solved.

### 1. SHOW-2 — THE TENTH SECOND (build first)
**Why first:** the carry is the purest test of the era's central craft (the
transition), and its mechanics are the best-proven in the research: P1
resume chaining PASS, P2 three-image journey PASS, the pose-is-the-cut
carry, one-location-light-as-scene-change. Nothing in SHOW-2 needs a
vocal-activity sensor, a face box, or a code renderer — the chalk tally and
the parcel stamp are post graphics that exist today (ASS/PNG). The count
called aloud is kinetic type. The pilot (3 clips: one carry, one chalk-wall,
one world-change) exercises the cull itself as craft, and a carry that
fails is visible in one frame pair (9.9s vs 0.0s) — the cheapest possible
failure signal in the five shows.
**First volley:** the pilot chains T1-1 "The Parcel" (OPEN) — 3 units, one
carry, one chalk wall, one world change. **Dependency:** none. **Risk:**
the carried object eaten by the morph (mitigated: still-chain pair test
before the volley; TransNetV2 shell queued to locate the morph point).

### 2. SHOW-5 — THE LAST SEAT (build second)
**Why second:** the viral engine. Dance needs no lip-sync (F1), the sung
line is one line per unit at 7–9s (past the lag window), and the gaze
handoff is a camera handoff (two/three-image call), not a mouth handoff.
The seat's answer (light/sound/warm chair) is a post layer. The pilot (3
clips: one dance, one seat-POV, one sing-to-the-seat) exercises the variety
bill and the duet test — if a viewer can steal the move, the show works.
**First volley:** the pilot chains S1-2 "The Dance the Seat Liked"
(DEVELOP) — the dance the seat liked is the format's proof. **Dependency:**
none for the dance/act units; the sing-to-the-seat unit shares SHOW-1's
flip template (P2, proven). **Risk:** the seat POV reading as the same room
from the other side (mitigated: the POV unit is a fresh world by plan, and
the gaze-pair check catches it).

### 3. SHOW-4 — THE COUNT (build third)
**Why third:** the counter is deterministic, and the deterministic answer
(Family G code render) has a proof gate in front of it — a 10-second proof
render on this VM, frame-audited. Until the proof lands, the ASS/PNG
fallback ships (the counter as post type exists today), so the show can
start on the fallback and escalate to code render when the proof passes.
The two-ledgers split-screen is assembly, not generation. The count audit
is its own QC — the numbers either add up or they don't. **First volley:**
the pilot chains C1-1 "The Round Number" (OPEN) on the ASS/PNG fallback.
**Dependency:** Family G proof render (for the code-rendered escalation
only — not for starting). **Risk:** the skipped number reading as a failed
take instead of a mystery (mitigated: ordered skips recorded in the plan;
the count audit distinguishes them).

### 4. SHOW-3 — THE ROSTER (build fourth)
**Why fourth:** the name handoff's generated half is easy (a hand, a page,
a lamp) but its legibility bar is the highest in the five shows — the
written name must read at 360px, and the hand/page staging that carries a
post-set name is untested. The gothic register is a slow burn; it benefits
from the mechanics proven on SHOW-2/5/4 first (post-layer legibility, the
state-list container, one-location lighting). The circled-name duet is a
strong viral bet, but it needs the name-pair check to be routine before it
is a format. **First volley:** the pilot chains R1-1 "The Keeper Who
Returned Twice" (OPEN). **Dependency:** none to start; G7 (when built)
strengthens the name check. **Risk:** the written name failing the phone
test (mitigated: the name is post — restage the name, don't re-fire the
take).

### 5. SHOW-1 — THE MACHINE (build last)
**Why last:** the mouth handoff is the hardest transition in the five shows
because it depends on the one measurement the loops could not deliver — a
vocal-activity sensor that passes the held bar. The mouth-open-vs-quiet
gate, CCA AV-sync, and the snapper stay-rule all calibrate on MDX stem
activity, which loop 6 is still validating. Building SHOW-1 first would
mean building the era's flagship on an eye-read where the research says a
number is needed. **The pilot can still proceed now** — on resume chaining
(P1) as the handoff mechanism, which is proven — but the full show (the
handoff as a measured gate, not an eye-read) waits on loop 6's #2. **First
volley (when it opens):** the pilot chains M1-1 "The Dropped Word" (OPEN),
resume-chained throughout. **Dependency:** loop 6 #2 (MDX stem-activity
validation) for the measured handoff gate; RMVPE arbiter (loop 6 #5) for the
final straight-tone answer. **Risk:** a handoff that looks right and
measures wrong (mitigated: the handoff pair check on extracted frames at
both onsets, every unit, no exceptions — the MV-13 Q4 method).

**Cross-show sequencing note.** The five shows share one pipeline and one
daily video budget. Do not run two shows' volleys in the same day until the
first show's pilot has passed its gates — the pilot is the template test,
and a template error in two shows costs twelve clips. Arcs interleave in
rotation (lore bible Part 3): no arc runs two chains in a row — the build
order above is a build sequence for pilots, not a broadcast order.

---

## §6. What this document does not decide

1. **Loop 6 outcomes.** Loop 6 (coordinator 35b1f020, running) owns: MDX
   stem-activity sensor validation (#2), G7 (#3), R5 (#4), RMVPE vibrato
   arbiter (#5). If #2 passes, the snapper stay-rule patch, the
   mouth-open-vs-quiet gate, and CCA AV-sync unblock in that order — and
   SHOW-1's build order (§5.5) moves up. If #2 fails, the stay-rule patch
   has no sensor at all, and SHOW-1 stays resume-chained + eye-checked.
   This document does not pre-judge loop 6.
2. **The lilypad series research.** A separate coordinator (2c8953b1,
   running) is doing the msg-331 Kevin-Bacon research on the best Sep–Nov
   2026 AI-generated series/channels to shape these shows. Its findings
   will land as rotation entries + a report; when they do, the per-show
   §4 sections should be amended with any series mechanics that fit a
   show's device — this document is written from the research that exists
   today, not from that research.
3. **Loop 1 skill edits.** Loop 1's proposed skill edits (survey #3
   prohibition block + #4 aspect line + #1 short-vehicle template, probe
   findings, loop 3's kinds/footer/macros/pilot, loop 5 §9's G7/F0-source/
   conditional BAD-WORD/stay-rule clauses) are still parent-owned for
   verification and application. This document implements their substance as
   show-level practice in §4; it does not apply them to the skill file.
4. **G7 and R5 builds.** Both are scoped, unbuilt, and proceed on their own
   bars regardless of loop 6. G7 is a small build (QC script + ledger rule);
   R5 is a build (Farneback warp/blend/hole-fill + symmetric-flow pass).
   Neither is a show dependency to start, but G7 strengthens SHOW-1 and
   SHOW-3 the moment it lands, and R5 (if it passes) adds an "interpolate
   first, cut second" branch to the BAD-WORD RULE for 0.3–0.5 s spans.
5. **The MV improvement program queue.** Msg 331's "refresh older tracks"
   is the program queue (Q3 blocked on the snapper stay-rule patch; Q5
   chained as coordinator 3e440d96; Q6–Q7, Q10–Q16 after Q5). The shows do
   not consume the queue's generation budget, and the queue does not consume
   the shows' — but both draw on the same daily 429 budget, so the parent
   sequences volleys across both.
6. **Family G renderer proof.** The 10-second proof render for the
   code-rendered layer (Remotion/HyperFrames/GSAP/Three.js class) has not
   been run on this VM. SHOW-4's code-rendered escalation waits on it; the
   ASS/PNG fallback does not.
7. **The 9-second duration discrepancy.** A 2026-11-04 skill note records a
   9-second request returning 9.000s; P4 (2026-11-12) measured 7s snapping
   to 10s. The planning rule is {5,10} until a new probe re-tests 9s.
8. **Ear checks.** The TSM listening check (human ear on every M7 warp) and
   the MV-2/MV-5 ear items are parent/user decisions. No show plan decides
   an ear call.

---

## Appendix — source index (where each claim lives)

- Show files: `~/workspace/wubutv-network/new-era/shows/SHOW-{1..5}_*.md`
- Lore bible: `~/workspace/wubutv-network/research/WUBU_LORE_AND_LONG_ARCS_2026-10-27.md`
- Slopcannon skill: `~/workspace/custom-skills/slopcannon/SKILL.md`
- Loop reports: `~/workspace/research_notes/slopcannon-improvement-loop/loop-0{1..5}/report.md`
  (+ `loop-0{2..5}/SPRINT_SCOPE.md` for the scoped sprints)
- Visual forms: `~/workspace/wubutv-network/musicvideo/visual-forms/` —
  `VISUAL_FORMS_TAXONOMY.md`, `KINETIC_TYPE_PLAYBOOK.md`,
  `LILYPAD_ROTATION.md`, `SOURCES.md` (entries 1–68)
- Media survey + probes:
  `~/workspace/research_notes/media-capabilities-survey-2026-11-12/report.md`
  and `probes.md`
- MV improvement program:
  `~/workspace/research_notes/mv-improvement-program-2026-11-12/program.md`
- Sprint reports cited: `SPRINT_2026-11-12_C11_SEP.md`,
  `SPRINT_2026-11-12_C11_TSM.md`, `SPRINT_2026-11-12_C11_VIBRATO.md`,
  `SPRINT_2026-11-12_C11_CASA.md` (all under
  `~/workspace/wubutv-network/musicvideo/detection-research/`)
- Lilypad reports cited: `research_notes/lilypads/{pixhell-20261107,
  clawdslop-20261108, deadsun_0-20261109, soundboostcom-20261110,
  nu_vogue_art-20261111, anabology-20261112}/report.md`
