# Slopcannon Extraction Notes — Part A (SKILL.md lines 1–1200, first half)

> Mouth-repaint route removed 2026-12-14 (user order: never worked, hallucinated).

Source: `~/workspace/custom-skills/slopcannon/SKILL.md` (2398 lines, ~170 KB). This file
covers lines 1–~1200: the master format laws, WORD-SYNC, CONTINUITY METHOD, the project
record, Stages 0–7, the MV-2 v5/v6 earned lessons, text-only prompting discipline, hard
stops, and the vehicle template / look block. Everything below is procedural, quoted
numbers verbatim.

## The one rule above all stages

- The song is the timing authority. Story, cuts, captions follow the song, never the
  other way around.
- The user's track is muxed **untouched** as the sole master audio; generated audio is
  dropped — never a soundtrack, never a timing source.
- "Untouched" means content and timing — the CODEC is a delivery law: an MP4 master's
  audio stream is **AAC (48 kHz stereo, ~192k) with faststart**. NEVER stream-copy an
  MP3 track into an MP4: ffmpeg decodes it fine (so a PCM-identity gate passes) but
  phone players render the file silent. This bug shipped on MV-2 (2026-11-02) and again
  on MV-6 (2026-11-06). The master gate must **ffprobe the audio codec**, not just
  decode the audio.
- Video encode is a house format: **libx264 preset medium, CRF 18, yuv420p, 1280×720,
  24 fps**; the x264 core 164 SEI options string must read `crf=18.0`. Every shipped
  master (MV-2 v6, MV-3 corrected, MV-4, MV-5 v4) is CRF 18. MV-6 first shipped at
  CRF 15 (5.06 Mbps, 150 MB) and the user's phone would not load/play it (2026-11-06);
  the CRF-18 re-encode (111 MB) is the shipped master. The delivery gate reads the
  x264 SEI from the delivered file, not the encode command.

## Companion skills (read where they apply)

- `~/workspace/custom-skills/video-api-mastery/SKILL.md` — measured behavior of the
  generator: image refs are strong conditioners, never frame sources; character identity
  is the strongest carrier; duration/aspect steer exactly by text; audio is always
  synthesized. Read before any generation call using image refs, a specific duration
  or aspect, or multiple images.
- `~/workspace/custom-skills/visual-mv-forms/SKILL.md` — visual-first forms beyond
  singing (kinetic typography, visualizers, montage, graphic systems, stills in motion,
  code-rendered graphics, countdown forms) for structural slots, rap/bridge sections,
  instrumentals, hooks. Kinetic type/graphics are an ASSEMBLY layer in post, never
  generated in-clip text.
- One-page map: `wubutv-network/musicvideo/MONDO_INDEX.md`. Where a companion skill
  and this engine disagree, this engine governs.
- Learning library: `wubutv-network/musicvideo/slopcannon-learning/` (read file 08
  there before claiming any Slopcannon behavior for WuBu's tool). Toolset:
  `references/toolset.md` — read before claiming a tool exists, quoting a credit
  balance, or promising a recovery action.

---

## 1. Intake

### Stage 0 — Receipt (read `references/intake.md`)

- Copy the track, record its **md5**, log the receipt, keep the lyrics **verbatim**,
  measure duration with **ffprobe**.
- Ask the rights question **once**: does the user own or hold licence for this track,
  and are the characters original? Log the answer in the project record.
- **Never send a track back for a timing miss.**
- Defaults unless the user overrides per track: full song, WuBuTV cast performing in
  the world of the song.
- FORMAT RULE (user, 2026-11-05 01:31 EST, standing): **ONE 16:9 master only** — no
  9:16 reel, no chat copy. Fast and best.

### Project record (the engine's memory — chat history is never the memory)

Each project lives under `~/workspace/wubutv-network/musicvideo/<slug>/`. Every stage
reads the record and writes its own gate result before the next stage starts:

- `track.mp3` (+ `track.mp4` if supplied) — the delivered master, fingerprinted (md5),
  never overwritten or re-encoded.
- `lyrics.txt` — verbatim, the text of record.
- `LYRIC_TIMELINE.md` — measured section boundaries + per-line start/end times.
- `ASSET_BOARD.md` — per-section search context + KEPT/DEMOTED/KILLED rows.
- `MV_PREPRO_MV-<n>.md` — the plan: one machine-readable row per scene.
- `POSE_CARDS.md` — one pose card per signature pose.
- Vehicle files `mv<n>_s<kk>_vehicle[_v<n>].txt` — the full prompt per scene, written
  before firing.
- `takes/mv<n>_s<kk>_t<t>.mp4` — **every take kept, including rejected takes**, with md5.
- `TAKE_HISTORY.md` + `VOLLEY_PROGRESS.md` — fired scenes, active takes, flagged scenes
  with their reroll axis, scenes still to fire.
- `CUTLIST.md` — active take per scene + trim points.
- `MUSIC_VIDEO_LEDGER.md` — masters + provenance manifest (scene/take/QC/rights per
  master).
- Name a project `MV-<n> "<Title>"`. Music videos take their own numbers and never take
  bumper, episode, or commercial numbers.

### Stage 1 — Timeline (measure, never guess; read `references/timeline.md`)

- Build `LYRIC_TIMELINE.md` from the delivered track **before any scene is planned**:
  section boundaries, per-line times, confidence tags — `[confirmed]` measured,
  `[inferred]` section label or bracket estimate, `[assumed]` user claim.
- GATE: no plan may be drafted from a uniform grid or from timings measured against a
  different master. If the track is re-delivered, the timeline is re-measured; the old
  grid is void.
- WORD GRID (2026-11-22): `SONG_WORDS.json` stays the timing authority, but its word
  times are produced by **FORCED ALIGNMENT** of the sheet text against the separated
  vocal stem, written as `SONG_WORDS_FA.json` with a per-word aligner score. Whisper
  transcription of the track is a verification read (performed-vs-sheet differences,
  chant garble), **never the source of word times**.
- Per-phrase vocal stems are cut at this stage and cached in `work/swing/` — the input
  every later measurement consumes (alignment, SyncNet windows, envelope checks).

---

## 2. Scene planning

### Stage 2 — Bank (lock the look before spending a frame)

- Read `references/asset-search.md` and `references/pose-reference.md`. Build
  `ASSET_BOARD.md` (one row per scene: archetype, motif, pop-culture mechanic + its
  WuBu-native SLERM translation, first/last/new/transition slots,
  KEPT/DEMOTED/KILLED) and `POSE_CARDS.md`.
- Identity is selected from the bank per scene, **never re-described in prose**.
- LIKENESS EXCEPTION (2026-11-22): a character carried as a real person's likeness is
  banked as a full affirmation canon block + a locked panel sheet, built and graded at
  this stage before any vehicle is written (governed by the CONFORMANCE + ADHERENCE
  block at the end of the skill).
- Story changes become variants assigned only to later scenes, never edits to the
  original.
- SFW poses only; never copy a gallery image, prompt, or workflow file.
- NAMED PERMANENT ASSET REGISTRY (2026-11-27): every character, hero prop, and standing
  set in the bank carries **ONE canonical name**; a variant is a new named asset, never
  an overwrite of the old one; vehicles cite assets by their registry name. The
  registry outlives any single build (factories file identity: one character sheet
  used in 167 generations; 130 of 161 prompts in the alanxiao corpus cite a reference
  by exact name).
- GATE: **no vehicle may name a character, outfit, prop, or place that has no bank row.**

### Stage 3 — Plan (the contract; read `references/direct.md`)

- Write `MV_PREPRO` from the timeline: one row per scene in song order with number,
  song in/out, lyric lines covered, **SINGING or CUTAWAY** tag, setting, characters +
  bank references, one beat, one camera move, motif callback, transition.
- HERO LINES (2026-11-22): mark the hero sung lines in the cue sheet at plan time —
  chorus keys, the lines the video is remembered by. Hero lines get the reroll budget,
  the warp effort, and the bilabial QC row (Stage 5); non-hero sung lines are planned
  as coverage from the start. Sync effort is budgeted, not spread evenly: a few sung
  close-ups, chosen well.
- BANGER TEST (gate, 2026-11-13 — replaces the old "hook in the first 0.5–3 s" wording):
  - **FRAME 0 IS THE PEAK IMAGE**: carry element + a motion event + an open mouth if
    the intro is sung — no leader, no establishing still, no cloned pre-word frames.
  - START ALREADY TRANSFORMED (2026-11-15): where the intro slot carries a
    transformation or wrongness event, frame 0 shows the **TRANSFORMED** state — the
    hook is a state, not an event the viewer waits for; there is no "before" shot.
    The grab is a prediction error: one scene-inconsistent, disgust-textured thing
    inside an instantly legible space registers in **~100–200 ms**, before caption or
    narrative can — the space reads normal, the one thing in it does not.
  - The **FIRST CUT lands at ≤2.5 s**, on the first downbeat or first word onset,
    whichever is first.
  - The intro passes a **MUTED 3-SECOND TEST** at QC: motion visible, carry element
    visible, mouth open if sung.
  - A plan whose S01 vehicle describes a settle, a zoom-in, or "the scene opens"
    **fails this gate**.
- PER-SECTION ENERGY ARC in cuts/minute, measured at plan time: **verse 12–20,
  pre-chorus ramp 20→40, chorus 40–66, bridge 15–25** (a texture break — location,
  colour, speed, or one unbroken take; never just more of the same faster), **outro
  10–15**. The FINAL CHORUS is the densest section (**≥1.5× verse density**) and holds
  the visual peak.
- Never cut on every beat for a whole section — vary on-beat/off-beat; hold a shot
  across bars to build tension, then snap back.
- The plan NAMES, per section, the tension (what tightens) and the release (what lets
  go); a section with no named tension/release is an unplanned section.
- One repeatable motif returning **at least 3 times**, bridge contrast, final frame
  rhyming with the first.
- Short lines (~2–3 s) are pickups inside longer sections, never stretched to a full
  scene; long holds get an explicit coverage decision.
- CHORUS-HOOK TEST (cheap proof before full spend): the first volley leads with the
  hook scene; if its QC fails the plan's look, fix the plan before firing the rest —
  never fire a whole song on an unproven look.
- GATE: the plan is written to the project record and **self-approved under standing
  authorization (user, 2026-09-29)** — no per-plan user approval is sought or awaited
  before render spend; volleys proceed autonomously per Stage 4. Only identity,
  irreversible, and rights-and-money decisions surface to the user. The user sees the
  plan in the delivery, not before spend. Proposals are diffs to plan rows, not prose.
- PLAN SHAPE — THE FULL RESTAGE (2026-11-22, Bone study): the song's lyric stock is
  restaged onto a known story's plot beats **IN PLOT ORDER** (Bone's TITANIC restage
  of the Smoove song family: 23 segments, ~7.2 s average). GATE: at least **two lyric
  lines must land on story beats that illustrate their meaning** — doom/hook lines on
  consequence beats — else it is a costume montage, not a restage. Supporting laws:
  DESIGNATED HOOK SINGER + a recurring stage device carry the title phrase; DIEGETIC
  HOOK NAMING — one in-world proper name per video (a ship, a place, a crew name),
  never caption text; CAMEO ECONOMY — a likeness cameo is one scene, one signature
  garment, the pivotal line; PACING RULER — opening identity anchors hold **3.3–5.2 s**
  each, spectacle set pieces may hold **11–13.5 s**. (The FULL RESTAGE deliberately
  fails the episode shuffle test — plot order is the shape. It is an MV plan shape,
  not an episode-script shape.)
- EVERY SLOT CARRIES A NAMED EVENT (2026-11-13, user order): a scene row that is a
  subject at a place ("at the pier, she sings") is an atmosphere, not a scene. Before
  the banger test, every row carries an **EVENT column** naming one happening from the
  studio Event Library (`~/workspace/wubumv/studio/event-library/EVENT_LIBRARY.md` —
  64 events, 12 families) — start → peak → payoff, the peak on a named beat or word.
  1. **DISTINCT WITHIN THE VIDEO**: no library event repeats across the plan's rows; a
     returning motif is staged as a different event or an explicit escalation, never a
     re-run.
  2. **CHECKED AGAINST THE LEDGER**: the plan is checked against `USED_EVENTS.md` in
     the same directory — an event used in either of the **two most recent MVs** needs
     a materially different staging (named in the plan) or a different event;
     signature-tier events (library **1.1, 1.6, 3.1, 6.1, 10.5**) never appear in
     consecutive MVs.
  3. Montage rows draw EVENTS, not atmospheres — a montage row naming a mood instead of
     a happening fails this gate.
  4. The intro slot takes a **HIGH-energy event**, already in motion at frame 0.
  5. **THE VEHICLE LEADS WITH THE EVENT**: in every vehicle, the event sentence (what
     happens, peak on its beat/word) is written before the LOOK block and all other
     prompt detail. Full procedure: `studio/event-library/WORKFLOW.md`.
  6. **MOTION-MOTIF AXIS** (2026-11-15, MV-21 verdict — the user docked motif overlap
     at 85%): the plan also carries a **MOTIF column** naming each slot's motion motif
     (the locomotion/motion pattern: surfing, falling, passing through snow, rising,
     spinning, pouring, chasing…). **No motion motif repeats across slots within one
     video**, checked with the same rigour as event distinctness: slots that share a
     motif are a repeat even when every named event differs. A returning motif is
     legal only as an explicit escalation named in the plan.
  - A plan with no EVENT column, a duplicated event, a duplicated motion motif, or an
    unchecked ledger repeat **FAILS Stage 3**.
- EVENT OPTIONS (named classes the EVENT column may draw on; distinctness and ledger
  rules apply unchanged):
  - (a) GAG-TRANSFORMATION TIMING — a transformation staged like a manzai joke:
    mundane setup held just long enough to read as normal, the turn, then the morph as
    the punchline, its peak on the named beat/word. A transformation that starts wrong
    and stays wrong is a state (START ALREADY TRANSFORMED), not this event.
  - (b) COGNITIVE-GLITCH / SCALE-VIOLATION class — one impossible thing inside a
    legible space: a scale violation or impossible geometry with no creature at all,
    a morph left unresolved at the cut, texture wrongness, or impossible physics
    played deadpan by everyone on screen. One invasion per slot.
  - (c) THE SOFT THREAT — a caring, sacred, or beautiful gesture held one beat past
    comfort or turned slightly wrong: the slow register of the transformation family,
    no jump, no morph climax.
  - (d) ONE COHERENT ELSEWHERE — the plan names the single elsewhere its portals and
    transformations open onto; every take in the video is a grab from that same place.
  - (e) THE KEYHOLE — the slot framed as a keyhole glimpse of a larger unseen film: the
    plan names the unseen film and shows only the glimpse. A framing discipline for
    dread-register slots, not a footage technique.
  - (f) THE FOG SEAM — loop or bridge closure by one cyclical ambient mover (fog, rain,
    breathing, candle flicker) inside a held tableau. Bumper and instrumental/bridge
    slots only — sung slots stay under the motion law. Closure claim still subject to
    the LOOP IDENTITY GATE (Stage 6).
  - (g) THE LIQUID WALL — a peak-frame event: a visually complete photoreal scene in
    which exactly ONE load-bearing boundary behaves liquid (rippling wall, meniscus
    floor, sagging door), the failure placed on a contact line the eye checks, the
    subject kept solid as the verification anchor, the liquid state present at frame 0.
    No glitch vocabulary, no textural brokenness, one wrongness only. Its timing
    companion THE VERIFICATION FREEZE (a 6–12f suspension inside motion at the peak
    frame) is defined in visual-mv-forms.
  - Dose note (attention study): keep the threat obviously artificial — recreational
    fear has an inverted-U dose curve; threatening enough to hold, artificial enough
    not to repel.

### Continuity method (2026-11-10, user law — the MV-11 rejection rebuild)

MV-11 v1 passed every internal gate and was rejected on playback: "the same image and
then some 4 seconds of splash gen." The failure was structural: every take opened on
the same anchor still, held, burst, and stopped — stop-start flow. This method is a
**generation** method, not an assembly fix: continuity is made at fire time.

- **LAST FRAME → FIRST FRAME CHAINING.** Take N+1 is generated with take N's last frame
  as its first image reference (two-image call: first image = previous take's last
  frame, second image = the scene's own reference). Each take starts exactly where the
  last one ended.
- **NEW FIRST FRAMES ARE ALLOWED for cuts**: when a cut needs a fresh start (new angle,
  new setting, new scene), generate a new first frame for it — the rule exists to have
  MORE CONTINUITY, not to forbid new starts. A fresh first frame must still line up
  with the outgoing frame's world (same lighting, framing, subject position) so the
  joint doesn't jump; a new start that breaks the world is a continuity fail, same as
  a broken chain.
- Never chain from a rejected take; a chain break (a rejected or unusable take)
  restarts the chain from the last good take's last frame.
- **RESUME CHAINING** (2026-11-13, probe P1 measured): `resume_from_snapshot_id`
  carries the scene into a new clip with no image resent (frame-0 MAE 45.24 vs the
  resumed ending, same snapshot base id, new suffix). Resume is the **first-choice**
  chain for continuations; the two-image last-frame chain stays the fallback for fresh
  starts (resume needs a prior snapshot).
- **STATE IN PROMPT TEXT** (2026-11-27): every vehicle's action block ENDS with the
  shot's END STATE in prose (who is where, holding what, in what condition, the light
  as at the end), and every reference line states the element's CURRENT STATE (wardrobe
  state, body-ledger state, prop in hand). A shot with no end state in the text tends
  to drift or cut early; a chain break loses the frame but not the state.
- **PORTAL-CHAIN TRANSITIONS — THE LOOPHOLE** (2026-11-15): a take may be built as a
  link in a portal chain: it OPENS with an arrival (a character or object falls, drops,
  or enters from above into the world) and CLOSES with an exit through a clearly
  visible portal — hole, door, screen, mouth, drain — that the next take's world sits
  behind. UNIVERSAL-JOINT HEADS AND TAILS: give the takes of a chain one standard entry
  state (arrival-from-above) and one standard exit state (exit-through-portal) and any
  take can follow any take — a replacement-pack take only has to satisfy the joint
  contract, not match a specific neighbour. Bumper form: fall in on the downbeat, one
  threat/transformation event, run, jump out on the final hit — the exit loops back to
  the opening fall, making the bumper literally loopable.
- **AUTOGENERATED IMAGE-REFERENCE STACK, PER PROJECT.** At plan time, generate the
  project's own reference stack: one start/end reference pair per scene, built from the
  project's own material (its style lock, its KEEP takes, its anchor stills) — never
  one anchor still reused across scenes. The stack is a project file
  (`REFERENCE_STACK.md` + `work/stills/stack/`), written **before volley 1**, and every
  vehicle names the stack frames it uses.
- **TIME THE PROMPTS FROM THE MUSIC.** Prompt timing comes from the measured track:
  beat grid, onset times, word times (`LYRIC_TIMELINE.md` / `SONG_WORDS.json`). Each
  prompt carries its motion beats keyed to the song's own events (brass stabs, word
  onsets, downbeats) — never a generic "then it moves."
- **PLAN A FULL 10 SECONDS OF PROMPT.** Every 10s take gets motion planned across the
  whole duration: what moves in seconds 0–3, 3–7, 7–10, keyed to the song. A prompt
  that only describes an opening image and hopes for the rest is not a vehicle. Empty
  motion (a held frame with nothing moving) is cut at assembly — the take's usable
  span is its in-motion span.
- **EDIT USING IN-MOTION SHOTS.** Assembly cuts land only on frames already in motion
  (measured frame-diff above the scene's live baseline at the cut frame). Cuts never
  land on a still, a hold, or an anchor-still head: trim every take's anchor-still head
  before it enters the cut. A cut that lands on a still is a QC fail.
- **STOP-START FLOW IS A QC FAIL.** A take that reads still → burst → still, or a
  master that reads stop-start across joints, fails G6 even if every word lands.
  Continuity is checked at the joints: the last frame of take N and the first frame of
  take N+1 must match in framing, lighting, and subject position (frame-diff + eye
  read) before the joint ships.

---

## 3. Generation

### Stage 4 — Fire (volleys, capped, one variable per reroll)

Read `references/fire.md` and `references/performance-window.md`.

- Write each scene's vehicle **before** firing it, then fire the vehicle **verbatim**.
- **At most 6 videos per volley**, including videos made by handed-off agents — that
  cap is the budget unit. The volley manifest (scenes, takes owed, what each fixes) is
  stated before firing.
- Volleys proceed **autonomously on standing authorization** ("always fire, never ask",
  user 2026-11-03, re-asserted 2026-11-05 ~02:45 EST) — the cap is a batching limit,
  never a user-interaction gate: never present a volley as waiting on, triggered by, or
  "firing on" the user's message, and never beg for interaction to continue.
- SINGING vehicles follow performance-window staging: the vehicle names its line; the
  singer is (facing camera; static, MCU-or-closer) during the line; **all gesture and
  camera movement strictly before the first word or after the last word**.
- Reroll only the scenes that missed, **one named axis per reroll** (facing, delivery,
  staging, text, wordmark, style), changing exactly one variable.
- After **two denied rerolls** a scene retires: fresh staging drafted from scratch,
  never a third reroll of the same vehicle.
- A **REFUSED fire** (integrity check, no frames) is not a denied reroll: diagnose the
  checkpoint by failure timing before re-firing (see CONFORMANCE + ADHERENCE block
  diagnosis, end of skill).
- Keep every take; never chain from a rejected take; never auto-pick the newest.
- TWO-SPEED SPEND (2026-11-27): volume and coverage shots fire cheap — text-led, loose
  mode, no stills-first stack; hero shots (hero lines, peaks, locks) fire the full
  stack. A take rejected for its energy is recycled as tension or cutaway material
  before it is binned. (The factories run a draft/finish split: the cheap pass makes
  the scenes, the strong pass remakes only the shots that carry the piece.)
- GATE: after every volley, `VOLLEY_PROGRESS.md` + `TAKE_HISTORY.md` are updated
  **before anything else is fired**.

### Text-only prompting discipline (2026-11-04) — the backend reality

The generator takes prompt text (plus an optional still image) only. It receives **no
audio file, no word timings, no lip-sync parameter, and no duration-forcing signal**
beyond whatever clip-length controls the tool itself offers. Timed-plan cues — local
timestamps, control spans, exact lyric quotes — are directional: they raise the chance
of usable mouth movement and roughly correct pacing, but never guarantee frame-accurate
sync, and never make the generator "hear" the song. The pace floor measured through
volley 16 (short slots resisting compression below **~0.44x**) is structural for this
modality, not a prompting failure to be out-pulled.

- Production bible still mandatory, and it travels into every prompt: named cast with
  immutable speaker IDs (never remapped), identity locks restated in every prompt,
  vocal ownership per phrase, forbidden elements, camera grammar. The generator sees no
  global timeline, so each prompt must be self-contained.
- Cue sheet is a planning artifact, not generator input: build it from measured word
  onsets before writing prompts, cut only at phrase-safe boundaries, and mark any slot
  that has hit the pace floor as **STRUCTURAL** (assembly problem, not another
  generation pull). Record the duration the tool actually returns for a given request
  length — measure it, never trust the claimed length.
- **Prompt construction, in this fixed order:**
  1. Framing + identity lock first, mouth clearly visible and unobstructed, facing
     camera.
  2. Performance window with a local time bracket in whole or half seconds and the
     exact lyric string, **repeated at least twice** in the prompt.
  3. Silent-mouth instruction for every other visible character, in positive phrasing
     ("mouth remains closed and still for the entire line").
  4. Articulation emphasis — clear, open mouth shapes on every syllable, no whispering,
     no mumbling, visible jaw movement.
  5. Action ordering — entrances, camera moves, secondary action only before the first
     word or after the last word, never stacked on the vocal window.
  6. End state — mouth closes after the last word and stays closed, clean held pose.
  7. Reinforcement near the end restating that mouth movement follows the exact lyric.
- **"AT NOT OF"** (user standing rule, 2026-11-10): lead every scene prompt with
  `at <place>`, never `of <place>` — "iPhone video at a gas station", not "of a gas
  station". Applies to every vehicle prompt: the framing text opens by placing the
  camera at the place, then describes what happens there.
- Short slots: do not request impossible compression. Ask for the shortest reliable
  duration the tool actually returns, put the vocal performance in the first portion of
  the clip, describe the mouth closing after the last word with the remainder as a held
  pose or gentle exit. Accept the clip will be longer than the song slot; mark the
  excess for assembly trimming or a hard cut. Once the pace floor is measured for a
  slot, stop pulling on it.
- Multi-character: **one primary singer per prompt**. Keep any non-singer's mouth
  explicitly closed and the singer in tighter framing. For alternating lines, generate
  separate clips — a text-only model has no reliable way to hand off speakers mid-clip.
- Timing-first review after every generation: mouth visibly moving inside the described
  window, still or closed outside it, identity and framing intact, actual duration
  measured (ffprobe, not the tool's claim). If the mouth performs a different phrase or
  stays nearly still, revise the prompt — stronger articulation language, tighter
  framing, repeated lyric, vocal instruction placed earlier — rather than firing an
  identical pull. If duration stays systematically longer than the song slot and
  further pulls do not compress it, classify the slot structural and stop generating.
- Assembly for structural gaps: hard cuts, short cross-fades, or a cut to a non-singing
  reaction shot or visual accent in preference to stretching or looping a mismatched
  mouth. Generated clip audio is discarded. Disclose any remaining micro-gap honestly
  in the final notes.
- Proof from the 2026-11-04 test: an explicit 9-second request returned a measured
  **9.000s** clip; a corrected hook prompt naming "including the word baby in the middle
  and the second time saying toll roads are dumb" produced "Toll roads are dumb"
  (0–2.32s) followed by "Baby toll roads are dumb" (3.8–6.88s) — the full line, with a
  gap, not a compression fix. Repeated lyric + explicit completeness wording moves the
  output; it does not repeal the pace floor.

### The 55-rule fold (2026-11-04) — production bible and cue sheet first, always

(Research adjudication report:
`research_notes/text-only-sung-timing-devils-20261104-0030/report.md`. Where this
section and an older section disagree, this section governs for text-only work.)

- Before any scene prompt is drafted, write a **one-page production bible** locking
  character names, immutable speaker IDs (`LEAD=S1` and so on, never remapped),
  identity features, camera grammar, and forbidden elements.
- Build an internal word-timed cue sheet from measured song word onsets before writing
  prompts, even though the generator never sees it. Output the full timed plan JSON
  before writing individual prompts.
- Never plan a scene boundary through an intelligible word or held note. Land every cut
  on silence, breath, or phrase end, and document the choice. In the timed-plan beats,
  keep the H3-style span and the silent-mouth sentence so the prompt step has a clean
  source to copy from.
- Keep all local timing language in one format (`from X.X to Y.Y seconds`, whole or
  half seconds only) — the text-only model has no sub-second awareness.
- **Prompt construction, fixed order (every singing prompt fully self-contained —
  restate identity, framing, vocal ownership in every single prompt):**
  1. **Framing + identity lock in the first sentence**: face and mouth constraint
     before anything else. Medium close-up or tighter, mouth unobstructed, facing
     camera, head movement restrained. Restate the full identity lock (face shape,
     hair, wardrobe, signature prop) every time; consistency degrades faster than
     length hurts.
  2. **Performance window, not a vague "sings"**: `From 0.0 to 3.2 seconds LEAD (S1)
     sings clearly and articulately, mouth opening and closing on the words "exact
     line".` Put the exact lyric string in quotation marks **at least twice** per
     prompt — once early, once near the end. For completeness-critical lines, name
     every required word and every repeat explicitly ("including the word baby in the
     middle and the second time saying…").
  3. **Silent-mouth sentence immediately after the vocal window** for every other
     visible character, in positive phrasing: "mouth remains closed," "mouth stays
     closed and still," or "remains silent." For a character that must stay silent,
     repeat the closed-mouth instruction in both the middle and the end of the prompt.
     One primary singer per prompt; never ask one prompt to switch speakers mid-clip.
     When two characters share a frame, keep the non-singer in softer focus or slightly
     behind and restate the closed-mouth rule twice. For instrumental or non-singing
     sections, write "mouth remains closed and still throughout" so the model does not
     invent singing.
  4. **Articulation clause, always**: "Clear open mouth shapes on every syllable,
     visible jaw drop, lips forming distinct shapes, no still mouth." **Ban** "whisper,"
     "mumble," "hushed," "softly," and "under breath" from singing prompts; use
     "clear," "open," "articulated," and "visible jaw movement" instead.
  5. **Action ordering**: any entrance, camera move, or secondary action goes before
     the first word or after the last word, never stacked on the vocal window. Never
     stack a loud described event (splash, impact, shout, object interaction) on a
     vocal window — the model generates sound for the event and the mouth follows that
     instead of the lyric. Use "steady camera" or "locked-off camera" unless a
     deliberate post-vocal move is required.
  6. **End state + reinforcement**: "After the final word the mouth closes and stays
     closed for the remainder of the clip," plus a stable end pose so assembly trimming
     has a clean frame to cut on. Close with the forbidden checklist as a negative
     list: "no text, no logos, no extra limbs, no morphing."
- Positive anatomy language only ("one smooth head, two eyes, normal human mouth");
  avoid negative phrasing the model may invert. Limit cast per prompt to characters
  that must be visible. Carry one continuity anchor (same lighting direction, same
  background element, same wardrobe state) into consecutive prompts. For turnarounds or
  over-the-shoulder shots, add "seen from behind, back to camera" when the reference
  is front-facing. If a wide group shot is required, accept readable individual mouth
  sync is impossible and plan it as non-singing or as a cutaway.
- Short slots: request the shortest reliable duration the tool actually returns
  (measured, never trusted from the tool's claim) and describe the excess as a held
  closed-mouth pose or gentle exit. For very short fragments, expand the held pose
  rather than forcing the model to finish faster. For structural slots, write the vocal
  into the earliest portion of the clip and the rest as a static or gently exiting
  closed-mouth pose that trims cleanly. If the tool offers a duration parameter,
  request the shortest value that has previously returned a usable clip and describe
  content to fill exactly that length. Document the tool's actual minimum reliable
  generation length and use it as the hard floor for slot planning.

### Vehicle template — kinds, footer, macros, pilot (2026-11-13, loop 3)

Measured on slopcore's PROMPTS.md (101 prompts, 2026-11-12): kinds lips 8 / motion 44 /
insert 49, {END} footer on 91/101, timed beats on 100/101. The transfer is structure,
not length: slopcore prompts are NOT short (median 158 words macro-expanded) — the
template change stops appearance restatement from eating the vehicle budget; it does
not impose a word-count mandate. Validation bar: the next volley measured against the
MV-14 baseline (65/65 KEEP, 7 REJECTs, 5 of them G2 subtitle failures) — pass is KEEP
rate held + G2 subtitle failures down.

- **KINDS.** `lips`: the singer performs on camera; the vehicle names the line and the
  mouth rule. `motion`: nobody sings; the vehicle carries the action on the song's
  beats. `insert`: a still-first-frame plate, silent — the plate is the exact first
  frame. The kind sets plate + mouth rules; **a vehicle that does not declare its kind
  is not a vehicle.**
- **{END} FOOTER.** Every vehicle ends with the prohibition footer, verbatim:
  **"One continuous shot, no cuts. No text, letters or logos."** Plus the survey #3
  block: **"No on-screen text, no subtitles, no captions, no morphing, no duplicate
  props, no camera shake."** (MV-14: 5 of 7 REJECTs were G2 subtitle failures — the
  footer is aimed at those.)
- **ROLE SENTENCES** (2026-11-27): every image entry in an interleaved call carries a
  role sentence in the adjacent text — "Image 1: identity — [name]. Image 2: world —
  [set]." — one job per image, never two. Log role sentences in take telemetry until
  their adherence effect is measured.
- **MACRO-MANAGED IDENTITY.** Character and room are written once per project (identity
  macros in the project record) and expanded into every vehicle — never restated in
  full per vehicle. SUPERSESSION (2026-11-22): for a character carried as a real
  person's likeness, the compact macro is superseded by the **full affirmation canon
  block**, which IS restated in full in every vehicle — drift lives where the
  description is silent (MV-29 likeness lab).
- **PILOT PATTERN (volley-0).** Before any 6-video volley, fire **three test clips** on
  the new template (the pilot) — burns 3 of the budget to save the other 3 from a
  template error.
- **ASPECT LINE.** Whenever images are attached, write the aspect as **"in exactly 16:9
  aspect ratio (landscape)"** — bare "16:9" loses to attached images (probe P2 returned
  1152×768 3:2 despite "16:9" in the text). Exact hue does not reliably carry by name
  (magenta returned purple); when hue matters under an aspect conflict, put the TEXT
  FIRST — text-first held magenta at 20.31% where image-first lost it to 0.11%
  (probe P5).
- **DURATIONS.** Request **5 or 10 seconds only**. Durations quantize to {5, 10} on the
  current tool: "exactly 7 seconds" returned 10.000s (probe P4, 2026-11-12). Cut in
  assembly for anything else. 15s/20s untested.
- **DIALOGUE BUDGET — RATIFIED** (2026-11-27): one line per clip; spoken (non-sung)
  content budgets **~13–15 words per 10 s unit**, spelled non-lexical sound included.
  (Veo guidance 12–15 words per 8 s clip; fruit-drama tutorials one sentence per
  5–8 s clip.)
- **LOOK BLOCK** (2026-11-13 — name the hardware, not the vibe; vague adjectives
  "cinematic / moody / atmospheric" are banned as the ONLY style language). After the
  action text, every vehicle carries, in fixed order (**keep the whole block ≤40
  words**):
  1. **LENS + TEXTURE**: "Shot on 35mm film, [28mm|50mm|85mm] lens, [shallow depth of
     field, background dissolving | deep focus, sharp foreground to horizon]. Texture:
     visible fine 35mm grain, slight falloff toward the corners." Focal defaults:
     **35mm journeys/montage, 50mm performance, 85mm singing close-ups.**
  2. **THREE-LAYER DEPTH**: "Foreground: [object/texture within ~1m of lens, slightly
     soft, 5–15% of frame at an edge/corner] — Midground: [subject + action] —
     Background: [world, with one readable event or light change]." **A vehicle naming
     fewer than two layers is rejected at plan review.** Subject on a thirds
     intersection, never dead centre except a deliberate formal/confrontation beat;
     horizon on a thirds line, never mid-frame; declare any empty area meant for
     kinetic type. Frame-within-a-frame at least once per 10 s beat in montage
     sections.
  3. **ONE MOTIVATED LIGHT**: exactly one named key source + its in-frame motivation +
     direction + contrast, e.g. "Key: low warm sun through the window at frame left,
     45° to subject, 8:1 chiaroscuro, no fill." Contrast **~2:1–4:1** for comedy/pop
     brightness, **≥8:1** dramatic; EYES RULE — the key must leave both eyes readable;
     singing takes default to Rembrandt/loop lighting, full chiaroscuro is for
     montage/non-singing slots only.
  4. **PALETTE LINE**: "Palette: [2 primaries max] + bone + ink; accent [colour] on
     ≤10% of frame area (one prop / one lamp / one garment detail)." One warm accent
     per cool shot and vice versa. The PLAN carries a SECTION COLOUR MAP (verse
     cool/desaturated, chorus warm/saturated, bridge colour-shift not set-shift;
     Kelvin band stated when the section's emotion turns: warm **2000–3500K**, cool
     **5000–10000K**). Never generate grey/monochrome refs or takes — colour lives in
     the ref, the grade lives in post.
  5. **POSE SILHOUETTE SENTENCE**: "Pose: [one verb + one shape]" — limbs separated
     from the torso, head clear of the shoulder line; no "standing and singing" (a
     standing figure's silhouette is a rectangle). POSE-AS-CUT: at each 10 s boundary
     the pose changes while the world changes around it — the cut hides in the pose
     change.
  6. **ONE MOTIVATED MOVE**: move + reason + reveal, e.g. "Camera: slow push-in over
     10s, closing on her face as she realises — reveals the [carry] glowing behind
     her, 50mm." No vehicle names two moves; no "slow zoom" (a push-in is the honest
     version). Move vocabulary: singing close-up = locked-off or slow push-in ONLY;
     journey/montage = tracking or pull-out; hook hit = push-in landing on the
     downbeat; transition = whip pan (the blur hides the cut — pairs with the
     two-image morph, which is STAGED as the transition: the carry crosses the lens or
     passes behind the subject across the 0.5–1.0 s morph; never ask the morph to be
     invisible, and cut ON the morph landing in assembly, never hold on the end-anchor
     frame). A locked-off take must carry INTERNAL motion (subject moves, light
     changes, crowd crosses) — locked camera + still subject is the halted-photo
     failure, not a style.
  7. **STABILITY BLOCK** (positive phrasing — the tool has no negative-prompt field;
     exclusions are written as positive stable states): "Same face, same proportions,
     same [canon traits] throughout. Hands relaxed, fingers together, at rest or
     holding [one named object]. Locked camera, lighting and background unchanged."
     STAGING BANS (checkable): no open hand mid-gesture toward camera; no fingers
     spread; no hand gripping + turning + face acting in one take; no rapid expression
     change in a singing take; no extreme close-up of a face in motion (medium
     close-up is the safe floor); never two hard problems in one take (face acting +
     hand interaction + camera move — pick one).
- BACKS-TO-CAMERA IS FIRST-CLASS COVERAGE (MV-14 crowd precedent): backs, profiles,
  hands-on-objects, over-the-shoulder for any slot where the face is the risk; a mouth
  that can't be trusted is never shown — kinetic type carries the line.

---

## 4. QC

### Stage 5 — QC (scored gates, triage, no silent passes; read `references/qc.md`)

- Every take is scored against named gates with pass/flag/fail per scene and
  confidence tags:
  - **G1** character consistency
  - **G2** zero unwanted on-screen text
  - **G3** no licensed material
  - **G4** performance-window for SINGING scenes
  - **G5** audio-sync placement
  - **G6** banger check on the plan
  - **G7** wrong-lyric — what the take actually sings
  - **G8** MEASURED SYNC — joins at Stage 6, on the finished master
- A failed gate is a reroll reason or a plan rewrite, **never a note**.
- TRIAGE: the reviewer (agent + user) looks at only the worst scenes + first, chorus,
  and last scenes; the rest auto-advance with their best take, logged.
- When two reads disagree, **widen the sample instead of picking one**.
- GATE: **no take enters the cut without a QC row; no master assembles with a failed
  gate open.**

### SILENT-REWRITE AUDIT (2026-11-27 — Hedra's audit of 16,800 calls across 7 APIs)

Refusal has FIVE forms, not one: hard block (**~40%** of cases), SILENT REWRITE (the
call is billed and returns footage, but the subject, setting, or action was
substituted), soft degradation, latency throttle (**~2.3× median**), and post-hoc flag.
Counting hard refusals alone understates the refusal surface. Every landed take is
diffed against its vehicle for subject/setting/action substitution and graded for
degradation, not merely counted as landed; a take whose content was silently rewritten
is ledgered as a **refusal-class event** with the substitution named, and feeds the
refusal telemetry like a hard block.

### G6 counted rules + feel triage (2026-11-13 — the "gates passed, master still wrong" class ends here)

- (a) No single vantage held **>10 s** without a cutaway.
- (b) Every montage span **≥5 s** contains **≥3 distinct collision types per 10 s**
  (scale change, angle change, world/location change, graphic match, action match,
  light/tone flip) — metric-only cutting (uniform shot lengths regardless of content)
  **FAILS G6**.
- (c) A **MOUTH-LIE CUT** (singer change mid-phrase, or a cut to a closed/wrong mouth
  under a sung line) **FAILS G6**.
- (d) **RULE-OF-SIX TRIAGE READ**, per section, by a named reader: score emotion,
  story (new information per cut), and rhythm (tension→release, not flat) **1–5**
  each; **ANY section scoring ≤2 on emotion FAILS G6** even if every numeric gate
  passes (named failure mode: "MV-5 class").
- (e) **GRAIN-TOGGLE TEST** on the master: toggle the post grain pass off — if the
  frame does not suddenly look plastic, the grain is too light or absent.

### G7 WRONG-LYRIC GATE (2026-11-13, loop 7 — validated, adopted)

- A take is gated on WHAT it sings, not only how it looks or moves. Run take ASR (house
  lyrics config: **faster-whisper large-v3-turbo int8, cpu_threads=2, NO VAD**) and
  compute the word-set overlap `|A ∩ P| / |P|` between the take's screened ASR words A
  (word probability **≥0.5** in segments with avg_logprob **≥ −1.0**; the raw word set
  is always printed alongside, never hidden) and the slot's planned words P.
- P comes from the **SCENE PLAN's lyric fragment** for the slot — the song word grid is
  the TIMING authority, NOT the text authority (grid ASR garbles chant: loop-7 measured
  grid-sourced P false-REJECTing 6/65 own-pairs vs 1/65 for plan-sourced P).
- **overlap < 0.5 → REJECT.** A wordless slot (P empty) passes iff A is also empty;
  singing words into a wordless slot is the same failure.
- Tool: `detection-research/g7_wrong_lyric/g7_check.py`. Validation on the standing
  fixture (MV-14's 65 KEEP takes, md5-verified against the ledger, + MV-2 known
  positives): sung own-pairs 43/43 ≥ 0.5 (median 1.0); BOTH real wrong-segment takes
  caught (MV-2 S04 t3 at 0.125 — it sings a different segment; MV-2 S21 t1 at 0.0); the
  cross-pair discriminating stratum (1,692 pairs) medians 0.0.
- The pre-stated bar (zero false REJECTs on own-pairs) was missed by exactly one case,
  an ASR-layer artifact, NOT re-tuned away: **HAND-CHECK OVERRIDES** (log the override
  + reason in the take ledger; the REJECT stands in the gate output):
  - (a) homophones / ASR mishears the ear clears ("told" for "toll", "wanna" for
    "want to");
  - (b) sibling scenes whose planned sets have **Jaccard ≥ 0.5**: a cross-match
    against the sibling is expected and is not evidence against the take, BUT the take
    must contain at least one word of its own scene's set difference when that
    difference is non-empty (**distinctive-word rider** — G7 alone cannot catch a swap
    between one-word-apart lines);
  - (c) wordless-slot hallucination: whisper invents confident phrases on musical audio
    (MV-14 S14 precedent: "We'll be right back." at avg_logprob −0.959 on a
    verified-wordless empty-desk take) — override only with eye/RMS proof the take is
    wordless.
- STANDING FIXTURE: cross-pair every volley's takes against the project's other
  scenes' planned words at QC time; a take whose overlap vs a DIFFERENT scene exceeds
  its overlap vs its own scene is flagged **WRONG-SEGMENT** for hand-check even if both
  scores pass 0.5.
- G7's honest scope: it catches wrong-segment and invented-word takes; it cannot catch
  sibling swaps (rider above), hook-slot assignments, word order, or timing.

### SYNC CLASSIFICATION AT QC (2026-11-22 — every singing take is measured before it is warped)

1. **SYNCNET LAG CURVE** against the take's own audio (syncnet-python; INTERNAL
   measurement only — research-licensed weights, scores never appear in deliverables):
   record global AV offset + confidence and the lag-over-time curve. Classify
   mechanically, in Bone's taxonomy: constant lag → **OFFSET** (shift); lag that grows
   → **DRIFT** (warp input); low confidence throughout → **WRONG PERFORMANCE** (reroll
   or cover — never warp it, never slide audio to disguise it). When several takes
   cover a slot, rank by min |offset| / max confidence.
2. **BILABIAL SPOT-CHECK** (hero lines): verify one clear B/P/M closure near the take's
   start and one near its end against the song — the cheapest catch for the
   constant-offset class; a named QC row for hero lines.
3. **TIER A SYNC STATS**: the G8 statistics (bias, late/early share, scatter, drift)
   computed on the take's swing offsets, plus the swing residual report (WORD-SYNC). A
   take whose offsets cannot land inside the caps is flagged before assembly spends a
   warp on it. Tier A predicts; only Tier B (G8, Stage 6) gates.

### EVENT-READ TEST (2026-11-13)

- For every shipped scene the QC record carries **one sentence naming what HAPPENS** in
  it. A scene whose honest sentence is "the singer sings at [place]" fails like a
  motion-law fail, and the slot restages with a real event from the Event Library. The
  shipped master's event list is appended to `studio/event-library/USED_EVENTS.md` as
  part of delivery bookkeeping.
- MOTION-MOTIF READ (2026-11-15, MV-21 verdict): the QC record also names each shipped
  scene's MOTION MOTIF, read off the take itself — not off the plan. Two shipped scenes
  sharing a motion motif fail like a duplicated event, even when their event sentences
  differ; the slot restages on a different motif or ships as a disclosed escalation.
- TRANSFORMATION TIMING READ (2026-11-15): a shipped transformation slot is also read
  for gag timing — setup readable as normal, the turn, and the cut landing on the
  morph's **PEAK**, not its settle. A morph left unresolved at the cut is legal — it
  keeps the information gap open — and is not a fail.

### Master-level QC (from WORD-SYNC / Stage 6 — detailed in §5)

- GATE ON THE MASTER: before delivery, word-match-check the finished master itself —
  sampled sung words across the song, mouth/cut/caption against song word times.
  "Roughly occupying the window" no longer ships. What ships is measured word
  placement, or disclosed cover.
- MOTION QC IS A GATE, NOT A STILL CHECK (MV-2 v6 rule): verify the delivered master
  itself across whole vocal segments: sample frames through each segment and require
  continuous frame-to-frame motion during words; any frozen run over **~0.5 s** during
  words, or any interval playing noticeably slow or fast, is a QC fail and a reroll
  reason, not a disclosed nit. A cut that only passes as stills does not ship.
- FRAME RULE (2026-11-03, user: "anything with more frames is good, its less frames
  thats bad"): QC at **native fps**, not 0.5s samples — count frames that actually
  change INSIDE the vocal span and the longest near-duplicate run during the words.
  Gate (refined volley 9): **FAIL if vocal near-dup run ≥24 frames (1s) during vocal OR
  vocal mean diff <0.5**; changed fraction is a quality note, not the gate. (Why: S08
  t9 is 49% changed but mean diff 1.92 with max run 3 — moving at half rate; S16 t4 is
  29% with mean 0.35 — essentially still. The old 0.5s-sample motion gate passed
  frame-poor takes like S16 t4 and is superseded for the vocal window.)
- Also check the RAW word list for repeat defects: the second-delivery scan flags
  full-line repeats only, so a repeated final word (R4 t4's second "done") slips past
  it — the scan must check for **ANY beat-word subsequence recurring after the first
  delivery**, not just a full-beat recurrence from the beat start (volley 10: S16 t6
  re-sang its tail "for a dollar and a dime" 5.52–8.04 after a grey first delivery, and
  S22 t2 repeated its final "done" — both slipped past the full-line scan). **A take
  sings its line exactly once, no part of it a second time.**
- SPLIT-HALF RULE (volley 12): a zero-word full-clip Whisper result is NOT a no-line
  verdict — S22 t4's full-clip decode blanked on loud audio while the 0–5s half decoded
  the line cleanly. **Split-half recheck before calling any take lineless.** Mishear
  classes normalized before matching: tall=toll, told=toll, toe=toll, paid=pay,
  tell=sell (volley 12).

---

## 5. Assembly

### Stage 6 — Assembly (window-first section-timing; read `references/assemble.md`)

- QC-passed takes only, trimmed to their true lyric windows with uniform fit per
  scene, cuts on line/section boundaries.
- WORD-SYNC standard applies: place by measured word times (take word timestamps vs
  song word times), warp within caps, montage cover where no take syncs.
- **NO peak warp, NO time-stretch of the song, NO stretching a short line to a scene.**
- Suno track sole master audio.
- Captions in post as a **subtitle track, never burned into footage**. `~ WuBu ~`
  corner bug.
- **ONE 16:9 master only** (standing rule 2026-11-05 — no 9:16 reframe, no chat copy).
- ffprobe + md5 verification, `CUTLIST.md` + `MUSIC_VIDEO_LEDGER.md` written.
- GATE: master boundaries equal lyric times; spot-check frames at line starts.

### PACING LAW (2026-11-23, standing — the cut rate is a gate, not a taste call)

Earned on MV-32: its held cut measured 107 segments in 172 s at a 1.33 s median and
read on playback as cut-rate slop. The law, measured on the edit plan **BEFORE** the
master encode and ledgered with the master's paperwork:

- **Median shot ≥2.5 s AND mean shot ≥2.5 s** per master.
- **Sub-1 s shots ≤5% of runtime AND ≤8 per master**, each one a NAMED hit (the hit is
  named in the cutlist before encode, not justified after).
- **Sub-0.5 s shots ZERO**, except one pre-named BLAM frame-hit.
- **≤15 segments in any 30 s window.**
- **One shot per sung line**, with at most ONE named callback cutaway per line.
- Warp sub-segments are RENDER units, not edit units — a line split into warp pieces
  for sync is still ONE shot for every cap above. Callback/cutaway footage counts
  toward every cap.
- Density lives in the frame and the scene, never in the cut rate: a master that needs
  more energy gets a denser scene, not a shorter shot.
- A plan that fails any line of this law is **re-cut before encode; there is no
  disclose-and-ship path.**

### WORD-SYNC — the assembly method itself (2026-11-04, user standard)

Word sync is not a QC extra; it is the assembly itself. Every word on screen is synced
to the word in the song, by conversion math:

**MEASURE BOTH SIDES** (anchors re-based 2026-11-22): the song's word times and each
take's word times come from **FORCED ALIGNMENT of the known lyric text — never from
Whisper cross-attention word timestamps**. Whisper word times measure at **100.8 ms
mean abs error** (43% of boundaries within 50 ms; production p95 drift ±380 ms; up to
~1.2 s misattribution on sustained vowels) — the least accurate timing source in the
literature, and the swing offset was the difference of two such guesses, so the errors
added. Pipeline:

1. **SEPARATE vocals both ends** (Demucs htdemucs two-stem; song once per project, each
   take on arrival). Keep the mix: if a phrase's alignment confidence is low, retry
   that phrase on the mix and keep the better score, and verify every accepted onset
   against the original mix's RMS — separation artefacts invent onsets the mix does
   not have.
2. **FORCED-ALIGN per line/phrase, never whole-track** (alignment error builds over
   long stretches): WhisperX primary, torchaudio MMS-FA as cross-check. Words where the
   two aligners disagree by **>80 ms** are **CONTESTED**. Outputs: `SONG_WORDS_FA.json`
   (song side) and per-take `words_fa.json` — every word carries start, end, aligner
   score.
3. **LANDMARK DTW** between the two performances per phrase: pin the path through
   words where the two ends already agree within **40 ms**, DTW on phonetic-posterior
   features (the aligner's own emissions), Sakoe-Chiba band set from landmark
   disagreement (default **±400 ms**), open-end mode for partial spans. Measured:
   **−47.5% word-boundary error** vs aligning each side independently (Sharma & Li
   2019). Skip DTW where landmarks agree everywhere — agreement is already the
   measurement.
4. **PER-WORD ONSET REFINEMENT** by cross-correlation in **±250 ms** windows (GCC-PHAT,
   or RMS-novelty correlation): accept only on peak prominence, else tag the word
   `onset:soft` and keep its alignment value — vowel-initial legato words have no
   attack and the refinement must abstain rather than manufacture precision.
5. **RMS SILENT-SPAN GATE**: a word whose stem RMS sits below **−42 dBFS** across its
   span is flagged **silent-span** — a bad-word candidate regardless of transcript.
   Whisper's job is now TRANSCRIPT ONLY: what was sung (G7, bad-word witness). It is no
   longer the clock.
- Slot alignment is not word alignment: a take placed by its window while its words sit
  elsewhere in that window is NOT synced, and never ships as sync.

**CONVERT, THEN PLACE**: for every sung word, compute offset (take word time minus song
word time) and pace drift (first-word vs last-word offset). Shift and warp the picture
so the take's words land on the song's words. **Warp the picture, never the song.**

**PER-WORD TIME WARPING IS THE METHOD** (user law 2026-11-06): anchor every word. Warp
the interval between each pair of word anchors — each take word is time-warped
individually so it lands on its song word — instead of relying on one uniform warp per
scene or line. **SPEEDING UP is fine**, including hard squeezes (disclose extremes in
the assembly notes). **SLOWING DOWN is the capped direction: never slow any interval
past 2x slow (playback speed below 0.5x)** — past that the picture visibly degrades. A
slot whose words cannot land inside those bounds is structural: montage or cover,
never a >2x slow stretch. Gates re-run on the warped output.

**V4 CORRECTION** (2026-11-06, earned on MV-5 v3's rejection — amends how the per-word
law is APPLIED): per-word data PLACES phrases; it does not chop words. The warp actually
applied is a **WHOLE-TAKE PCHIP MAP** (2026-11-22 — supersedes the phrase factor/ramp):
a monotone piecewise-cubic (Fritsch–Carlson) time map through the eligible anchors,
rendered by the frame-map renderer (Stage 6). PCHIP is C1 (speed continuous — no lurch
at anchors), monotone by construction (time never reverses), overshoot-free, and local
(one bad anchor poisons only its two adjacent intervals). **Per-word setpts steps stay
banned (MV-5 v3).** Per-phrase factor/ramp warps are retired for sung content: they
concentrate every slope jump on line/hook onsets — the frames the master gate reads.
Natural cubic splines and Catmull-Rom are disqualified: both can go non-monotone on
swing-shaped data (dense words, then a held note). Per-word stepping lurches the
playback speed at every word boundary and reads on screen as jarring jumps even when
every word "lands."

- Anchors are **VISIBLE MOUTH EVENTS** in the take, not the take's audio words:
  audio-word warping preserves the mouth lag (~0.5–1s inside some takes). **Every
  hook/refrain occurrence gets its OWN mouth-verified anchor** — hooks are the weakest
  anchors in the song (ASR may hear the hook word zero times) and must never ride
  inferred or neighbouring anchors.
- The master gate **READS MOUTH STATE at every line onset AND every hook onset** (open
  / transitional-open / closed, at onset and +0.15s); **any hook onset closed is a GATE
  FAIL**. Placement evidence (pixel-diff frame matching) is NOT a sync gate:
  donor/cover frames sitting on an onset pass placement while the singer's mouth is
  shut.
- If a phrase's smooth warp cannot fit inside the caps, swap to another existing KEEP
  take; if none fits, flag the slot **STRUCTURAL** and take the least-bad smooth warp,
  disclosed. A hook that cannot land open-mouthed at a phrase edge gets the sanctioned
  bad-word treatment: beat-cut to montage for exactly that hook, back at the next good
  anchor.
- Insert candidates chosen to fix an onset must be verified from **FULL-RES candidate
  strips** — tile/contact scans of take tails are unreliable and land inserts on calm
  frames.
- Proven on MV-5 v4 (2026-11-06): hooks 6/30 open (v3) → **29/29 open-or-transitional**;
  in-phrase judder steps **89 → 0**.

**SWING KEYFRAMES + BAD-WORD MONTAGE CUTS** (user law 2026-11-06): the per-word warp is
built from SWING KEYFRAMES measured off the take's own generated audio (the measurement
source is superseded by the forced-alignment pipeline above).

- KEYFRAME ELIGIBILITY (2026-11-22): every word carries a confidence (aligner score ×
  two-aligner agreement × refinement status). A word anchors the curve only if it is
  high-confidence: not CONTESTED, not silent-span, not onset:soft without
  corroboration. Ineligible words are **INTERPOLATED** from their neighbours, never
  anchored.
- MAP ANCHOR DENSITY: the warp map anchors only phrase edges, hook onsets, stressed
  words, and words whose measured offset deviates from their neighbours by **>1
  frame**; the map carries the words in between. (Adjacent-word offsets are correlated
  — drift is smooth, per-word jitter is noise; per-word anchors inject the noise into
  the map.) Hooks still get their OWN mouth-verified anchor per occurrence.
- BAD-WORD detection gains two independent triggers beside Whisper transcript
  disagreement: forced-alignment confidence and the silent-span RMS gate. **A word all
  three dislike is a bad word however good its timestamp looks.**
- RESIDUAL REPORT: after the warp map is built, apply it arithmetically to the take's
  aligned word times and report per-phrase residual RMS and p95 against the song grid.
  **Residual p95 > ~120 ms** = the phrase's warp is built on sand: route to take-swap /
  structural treatment BEFORE assembly. Free — no render, no re-transcription.
- Transcribe every take per word; each word's offset (take word start − song word
  start) and the drift to the next word form the swing curve, and the keyframes sit on
  the words themselves — warp interval by interval between keyframes so the take's
  timing swings land on the song's.
- Compare against the **BEAT MIX**: measure the song's beat grid (tempo, beat times,
  downbeats) and use it as the hint layer — montage cuts land ON beats, return cuts
  land ON word onsets, accents land on stressed words.
- When a take **MESSES UP a word** (wrong word, missing word, repeated word, or an
  interval that cannot land inside the warp caps), that word span is **BAD**: never
  warp it into place, never freeze it — **FAST CUT on the nearest beat to montage/
  B-roll for exactly that span, then cut BACK to the lipsync take (or the alternate
  proper take for that line) at the next good word anchor**. A bad word is the
  sanctioned exception to sustained lyrical cutting: out for the bad span only, back on
  the next good word.
- Caution (earned 2026-11-02): take audio words are HINTS — they can lead the visible
  mouth by **up to ~1s** inside a take; if the master gate shows a consistent mouth lag
  for a scene, shift that scene's keyframes by the measured mouth offset. Tooling:
  `work/swing/` per project (`beat_grid.json`, `swing_keyframes.py`, `SWING_METHOD.md`).

**WARP, NEVER FREEZE**: gaps are covered by bounded time-warp and by moving picture. A
still frame during words is a fail, not coverage. Slow drift is motion; a repeated
frame is a freeze.

**MONTAGE IS MATERIAL**: where no take syncs, cutaway / B-roll / reaction / dead
footage edited to the music is legitimate picture — edited together into a good music
video, not a failure to hide. A cover slot gets a QC row flagged "not a mouth-sung
slot" with its caption still keyed to song word times; the audience hears the word
while the picture looks elsewhere.

**SNAPPER ERROR MODEL** (2026-11-13, loop 6 measured): mix-snap anchors are
accompaniment-locked, not voice onsets. A stem-snap on the same words differs by a
median **32–48 ms**, agreeing within one 16 ms STFT frame on only **69–73 of 212
words** — the stem lattice is not the mix lattice. Never use a mix-snap position as
voice-onset ground truth; a snapper position is an anchor, not a measurement of when
the voice starts.

**F0 SOURCE RULE** (2026-11-13, loops 5–6): never use a saved pYIN track's `f0_hz` as
"the voice's F0" without a pinning audit. Sprint 8's saved tracks are NOT voice-F0
tracks: the mix track is pinned at the **50 Hz floor on 81%** of voiced frames, the
stem track pinned at the **800 Hz ceiling on 63%**. The correct source until
RMVPE-on-stem replaces it is **stem autocorrelation** (median F0 238.8 Hz on the
measured track). Any F0 claim from a pinned track is withdrawn, not cited.

**MOUTH-OPENNESS RULE** (2026-11-13, loop 6 CCA): the visual feature for mouth motion
is mouth **OPENNESS (lip distance)**, never raw frame-diff in a mouth box. Frame-diff
in a mouth box correlated with shuffled controls at **r 0.93** — above the true mouth
signal at **r 0.698** — so it cannot separate mouth motion from any other motion. Any
AV-sync or mouth-gate measurement built on frame-diff is invalid until re-run on
openness.

**SINGER-CUT DISCIPLINE** (2026-11-13 — the MV-5 verdict, "cat talking when she is"):
inside a sung phrase, the ONLY legal singer change is at a phrase boundary, and it is
reached via **look → cut → reaction**: the outgoing shot ends on a look, a breath, or
the other singer's reaction — never a hard cut from one open mouth to another open
mouth mid-phrase. A singer change mid-phrase, or a cut to a closed or wrong mouth
under a sung line, is a **MOUTH-LIE CUT** — a named G6 GATE FAIL, not a disclosed nit.
For alternating lines, the plan writes the listener's reaction as its own planned slot
in the vehicle — the listener's face is a planned shot, not assembly salvage.

### FRAME-MAP WARP RENDERER (2026-11-22 — replaces per-phrase setpts warps for SUNG segments)

1. `work/swing/swing_keyframes.py` emits, beside the keyframe table, `warp_map.json`
   per take: the anchor list actually used (after eligibility + density filtering and
   the mouth-lag shift). The map is a ledger artifact — reproducible, diffable, not an
   ffmpeg command line.
2. `work/swing/render_warp.py` fits **PchipInterpolator** (scipy) to `warp_map.json`,
   verifies monotonicity and realized per-frame speed numerically, and logs cap
   violations BEFORE rendering — a violation is a structural finding, not a render
   error. It renders the warped PNG sequence from the inverse map:
   - comfort band **0.80–1.25** → nearest real frame;
   - speedups → nearest frame, with **SHUTTER INTEGRATION above 1.25x** (average ≈ s/2
     source frames per output frame at speed s — the 180° equivalent; kills strobing,
     does not move onsets);
   - slow band **0.50–0.80** → RIFE arbitrary-t synthesis at exact fractional
     positions, GATED on the warp prototype — until it passes, slow-band spans render
     nearest-frame and are disclosed grey; the pipeline never blocks on RIFE.
   - Output frame count = **round(span × 24) BY CONSTRUCTION** — the frame-exactness
     gate becomes arithmetic, and the gate still verifies.
3. **QUANTIZATION BIAS**: when an anchor's ideal position falls between frames, snap
   the mouth event to the **EARLIER** frame (worst case −41.7 ms, inside the −125 ms
   tolerance, instead of +41.7 ms at the +45 ms detectability edge). Same bias for
   real-frame onset snapping: nudge anchors ≤½ frame so line/hook onsets land on real
   source frames wherever the caps allow.
4. **SYNTHESIS DISCIPLINE**: never interpolate across a cut; a synthesized frame never
   substitutes for a real onset frame — synthesized onset frames pass the mouth-state
   gate + eye check like real frames (interpolators can be temporally right and
   visemically wrong — Adobe LiFi: lips stay static in synthesized frames while speech
   continues); **frame blending is banned on mouths** (double-mouth ghosting);
   minterpolate mci is emergency-only; FILM is the large-motion fallback. The M6
   dup-run gate runs on synthesized spans too.
5. Assembly notes gain two mandatory lines per sung segment, from
   `warp_render_log.json`: **"warp: PCHIP, anchors N, onset error mean/max X/Y
   frames"** and **"synthesis: RIFE k frames / none"**. A realized Δspeed > 0.25
   within one output frame flags an anchor review (prototype tunable, not a gate
   line). Non-sung covers, montage and bad-word spans render as today (setpts/concat).
- **CAPS UNCHANGED**: comfort band 0.80–1.25 (nearest-frame, no synthesis); slow floor
  0.5x for sung content, synthesis or not; speedups uncapped but disclosed; out-of-cap
  intervals are structural — swap take or beat-cut montage. No execution trick rescues
  an out-of-band ratio.

### G8 MEASURED SYNC (2026-11-22 — runs on the finished master, after assembly)

Per singing insert, measure per-word mouth-anchor error **e = t_mouth − t_song ON THE
MASTER**. Mouth anchor = the MAR rising edge nearest each sung word (Face Mesh
landmarks 13/14 over 61/291, raw landmark geometry only — never blendshape
coefficients; openness only, never frame-diff, per the MOUTH-OPENNESS RULE), matched
monotonically in word order. Calibrate the zero on user-approved masters (natural
mouths lead voice by 100–300 ms): report calibrated error **e′ = e − e₀**. Windowed
SyncNet offsets (vocal-stem audio, windows = sung lines, never across a cut)
corroborate: median offset, drift fit, jumps ≥2f. LSE-C/LSE-D are read only against the
house baseline from approved masters — **LSE can downgrade a PASS to WARN, never create
closed-lip fraction inside song-silent gaps **≥0.5 s** where the singer's face is
visible, excluding the 3f before the next onset.

- **COVERAGE LAW: unscored ≠ passed.** Coverage = anchored words / sung words per
  insert; face-not-found spans count against it. **≥80% scored; 60–80% scored but
  capped at WARN; <60% INCONCLUSIVE** — routed to the eye/structural decision, and a
  master with any INCONCLUSIVE singing insert cannot report a clean PASS. Declared
  cover slots are listed, never scored.
- **BANDS (per insert, on e′)**: bias |median| PASS ≤1f / WARN ≤2f / FAIL >2f. Late
  share (e′ > +1f) PASS ≤10% / WARN ≤25% / FAIL >25%. Early share (e′ < −3f) PASS ≤10%
  / WARN ≤25% / FAIL >25%. Scatter (MAD) PASS ≤1f / WARN ≤1.5f / FAIL >1.5f. Drift
  PASS ≤1f end-to-end / WARN ≤2f / FAIL >2f. **Any window jump ≥2f = FAIL**, frame
  address reported. Gap score PASS ≥0.80 / WARN 0.65–0.80 / FAIL <0.65 (the 0.80 line
  is borrowed — HighSync's silence-test floor — until Phase-1 calibration replaces it
  with a house number).
- The asymmetry is perceptual law: viewers detect audio leading at **≈+45 ms (≈1f)**
  and tolerate audio lagging to **≈−125 ms (≈3f)** (ITU-R BT.1359-1); jitter is
  detected at ~40 ms even under a tolerated constant delay, which is why scatter gets
  its own band.
- **VERDICT COMPOSITION**: any insert FAIL → master FAIL; any insert WARN or
  INCONCLUSIVE → master capped at **PASS WITH FLAGS**, flags disclosed at delivery.
  Output: `work/qc/sync_gate.json` + a GATE_LOG.md section with per-insert rows and the
  frame addresses of jumps and worst words. Script: `detection-research/sync_gate.py`.
- **VALIDATION BEFORE BLOCKING**: Phase 0 synthetic controls (±2f shifts, 1.02×/0.98×
  re-warps of MV-8 v3 inserts; recovered bias within ±0.5f on 6/6) → Phase 1
  calibration on approved masters (MV-8 v3, MV-7 rebuild2, MV-5 v4, MV-2 v7, MV-23,
  MV-29) → Phase 2 separation on rejected masters (MV-8 v2, MV-5 v3, MV-2 v6 — every
  negative must FAIL; MV-2 v6 strictly worse than v7) → Phase 3 shadow mode,
  report-only, on the next two builds. **G8 blocks only after its verdict agrees with
  the user's playback verdict on both shadow builds.** Bands move at most once, per
  the Phase-2 recalibration rule. F-27 flow warping error is EXCLUDED from sync
  verdicts (tested inverted on the MV-8 v2/v3 pair); F-40 BAS and the F-36 coupling
  approximation are report-only companions.

### LOOP IDENTITY GATE (2026-11-15, MV-21 verdict)

If the build claims a loop (bumper loop, FOG SEAM closure, a LOOPHOLE chain returning
to its opening), the master's END frame must match its BEGINNING frame in subject
identity, pose, and state — frame-matched, verified by eye side-by-side. A
frame-difference or MAE number is supporting evidence only and never passes the joint
by itself: MV-21's joint passed internally at MAE 17.81 on a composition rhyme and the
user judged the end frame a different identity — "an esoteric idea instead of actually
being a loop." A build that cannot frame-match its joint does not claim a loop; it
ships disclosed as a **RHYME, not a loop**.

### HEAD/TAIL TRIM LAW (2026-11-13)

- No take enters the cut with **>0.5 s of pre-action settle** — scene in-point = the
  latest of (first frame with frame-diff above the scene's live baseline, first mouth
  event −0.25 s); scene out-point = the last motion frame + ≤0.3 s; a tail settle
  longer than **12 frames** is trimmed, not shipped.
- Where a take's mouth LAGS its own audio (MV-10 class, **0.5–1.4 s**), trim the lag
  out and place the mouth event on the song onset — do not warp the lag into place and
  do not ship it as a disclosed nit; if trimming breaks the warp caps, the slot goes to
  montage (bad-word rule).
- **PICTURE LEADS THE BEAT**: at every SECTION boundary the incoming shot's first frame
  lands **2–6 frames BEFORE** the downbeat (verify on the master: section-boundary cuts
  sit in **[−6f, −2f]** relative to the downbeat); at every PHRASE end the outgoing
  singer's reaction holds **0.3–0.5 s** into the next phrase before the cut.
- **MOTION MATCH AT EVERY JOINT** (extends the CONTINUITY METHOD joint check from
  static to motion): every cut lands **2–4 frames BEFORE a motion peak** inside the
  outgoing take, never on a settle; the incoming take's first 6 frames contain motion
  in the same screen direction or a matched shape/position (graphic match), verified
  by frame-diff + eye read; a joint where outgoing motion is ~0 is a QC fail even if
  the frames match statically. Vehicles therefore name their exit motion ("ends
  mid-reach / mid-turn / mid-crest") so assembly has motion to cut on.

### Master spec (summary)

- Video: **libx264 preset medium, CRF 18, yuv420p, 1280×720, 24 fps** (SEI must read
  `crf=18.0`).
- Audio: the user's track untouched in content/timing, encoded **AAC 48 kHz stereo
  ~192k, faststart**. Never MP3 stream-copied into the MP4.
- Captions: subtitle track in post, never burned in. `~ WuBu ~` corner bug.
- One 16:9 master only.

### MV-2 v6 TIME-RATIO RULE (2026-11-02) — the warp-rescue numbers

v5 passed internal word-frame checks and was still rejected on playback: words with no
video covering them, frozen motion, halted moments from too-slow time splices. v5's
numbers: **49.56 s of the 268.01 s master is frozen picture** (36.72 s of pure freeze
segments + 12.84 s frozen inside warped intervals via the >2.5x freeze branch) —
**18.5% still image**. Of 270 warped word intervals, only 68 sit near natural speed
(0.80–1.25x); 74 are slowed 1.25–2.5x, 83 sped 0.4–0.8x, 32 squeezed below 0.4x, 13
frozen outright. Frame-accurate word placement is worthless if the picture between the
frames does not move at natural speed.

- **TIME RATIO IS A GENERATION CRITERION, NOT AN ASSEMBLY FIX.** For each candidate
  take, measure its prompted line against the song line it must cover: **line ratio =
  song line duration / take line duration** (first word onset to last word end, both
  sides). A take is usable only if its line ratio sits in **0.80–1.25** AND its word
  intervals do not need warping outside that band to land. Assembly may trim and cut on
  word boundaries; it may NOT setpts-warp a word interval outside 0.80–1.25x, may NOT
  freeze a frame while words are playing, and may NOT stretch, squeeze, or slow a mouth
  to fit.
- **REROLL FOR RATIO.** A take outside the band is a generation miss, not an assembly
  problem: reroll it with **PACING** as the named axis — prompt the line faster or
  slower to match the song slot, shorten or split the vehicle line so one take covers
  what fits the slot, or restage the scene around a shorter line. One variable per
  reroll, same volley cap (6 per volley), same two-denied-rerolls retirement. Worst v5
  offenders, reroll first: S13 (0.34x — a 5.40 s take squeezed onto a 1.82 s song
  line), S23 (0.42x), S10 (0.46x), S05 (0.47x), S16 (0.51x), S06/R1 (1.49x/1.81x —
  stretched, then frozen), S08 (1.41x), S18 (1.41x).
- **EVERY SONG OCCURRENCE GETS ITS OWN TAKE.** A take anchors to its own line at its
  own song position, and that position only. Reused footage no longer covers vocal
  words: a repeated chorus line at a later song position needs a fresh take generated
  for that position, not a Chorus 1 take replayed. **Reuse is retired as vocal
  coverage.** Words with no take singing them in that position are a generation gap to
  fill by firing, never a freeze or a repeat to paper over.
- **FREEZE IS BANNED DURING WORDS.** Frozen frames are allowed only in true no-word
  windows (instrumental gaps, pre-first-word leader), and even there they must read as
  a held shot, not a stalled video. While any word plays, the picture must move.
- **10-SECOND-FIT + PROPER CUTS** (2026-11-02, user order + triple devil's-advocate
  adjudication; full plan in the MV-2 project `V6_10S_CUT_PLAN.md`). **No assembly
  segment over 10 seconds.** Hard cut on a word/line boundary only — never mid-word. A
  song line over 10s at natural pace is **SPLIT before generation** at a phrase/breath
  boundary into sub-slots each under 10s, each with its own take. Pacing words are a
  HYPOTHESIS, not a method: they move energy directionally, but no evidence shows a
  2–3.4x span compression, so a pacing reroll is judged as a selection test, and the
  structural fixes are split/shorter lines, not a third pacing rewrite. The band is
  narrowed with a **GREY ZONE**: clear miss **<0.60x or >1.60x** = reroll/split; grey
  **0.60–0.80x or 1.25–1.60x** = re-measure with forced alignment against the known
  lyric sheet plus ear check on first/last words before calling it a miss. **Never QC
  on raw Whisper timestamps alone.** Per-word warp figures are diagnostics, not gates.
  Report corrections folded in: Kling multi-shot per-shot seconds and Seedance 2.5
  integer-second timestamps ARE documented (shot/beat level only, not word level) —
  neither changes the T2V-only word-timing verdict.
- Audio-driven lip-sync, Kling multi-shot, Seedance timestamps, and performance capture
  are the honest escalation ladder if T2V-only keeps missing; each needs its own user
  go-ahead and is not used by default.

---

## 6. Delivery

### Stage 7 — Delivery + provenance

- Deliver the master **in chat as an attachment, never as a bare link**.
- CHAT SIZE RULE (user order 2026-11-06): a chat-sent master must be **50 MB or
  under**. If the house master exceeds that, send a **bitrate-capped delivery encode**
  of the same cut (video only; the AAC audio stream is copied untouched, faststart on)
  and say so plainly — the CRF-18 house master stays the canonical master on disk and
  on the CDN.
- END CARD (2026-11-22, Bone study): an MV cut for X posting carries a final **3–4 s
  end card** — song title / creator / tool credit ("Made with slopcannon") — as a post
  layer, never as generated in-clip text. Chat/CDN masters are unaffected unless the
  delivery is the X cut.
- Announce it to `#wubu-mv-6a90e1` like every other delivery.
- The delivery message **discloses flags and the honest lipsync limit**: this pipeline
  maximizes the plausibility of mouth motion against the master — it has **no
  audio-conditioned generation** and must not claim phoneme-accurate lipsync.
- The provenance manifest (scene/take/QC/rights per master) ships in the project
  record (`MUSIC_VIDEO_LEDGER.md`).
- The shipped master's event list is appended to
  `studio/event-library/USED_EVENTS.md` as part of delivery bookkeeping.
- The MV kickstand jobs read `VOLLEY_PROGRESS.md`: mv-kickstand-watch (hourly,
  read-only) and mv-kickstand-nag (hourly, nudges only when a project has waited over
  **6 hours** on the user). Kickstand jobs never fire, reroll, or edit a project —
  volleys proceed autonomously on standing authorization; they never wait on the
  user's message.

### Versioning / naming (from the project record and proof sections)

- Project: `MV-<n> "<Title>"` under `~/workspace/wubutv-network/musicvideo/<slug>/`.
- Vehicles: `mv<n>_s<kk>_vehicle[_v<n>].txt`. Takes: `takes/mv<n>_s<kk>_t<t>.mp4` —
  every take kept, including rejected, with md5.
- Masters are versioned (v3, v4, v5, v6, v7…); a rejected version is superseded, never
  silently overwritten in the record — the ledger carries masters + provenance per
  master.

### MV-2 v5 proof (2026-11-02) — verification lessons, apply on every build

MV-2 "Toll Roads Are Dumb" v5 is the proof cut: every take anchors only to its own
vehicle's line, at that line's own song position, in order. It supersedes v3 (disputed
sync) and v4 (Whisper-LCS matching, wrong chorus occurrence, noise-merge anchor
drops). These are gates, not notes:

- **Prompt-grounded anchoring**: the vehicle prompt (BEAT line) is the ground truth for
  what a take sings. A take anchors only to its own prompted line, at that line's song
  position. No cross-line matching, no noise-merge dropping of anchors, no shifting a
  first anchor to a visible open mouth — **word identity outranks open-mouth state**.
- **Validate anchor-table indexing before building**: anchor indices must be raw
  `take_words` indices, not filler-excluded numbering (v5 caught S16/S17/S18 written in
  filler-excluded numbering and fixed them).
- **Never format a possibly-None timeline value** in a flag/log line: the S21
  zero-duration Whisper burst (song words 333–338 all at 205.20) crashed the first v5
  build on exactly that.
- **Freeze frames are selected by frame index, never by time + `end_frame=1`**:
  `end_frame` is an absolute stream frame number, so the old form selected nothing and
  the first v5 render lost ~11.8s, shipping 256.21s of video against 268.01s of audio.
- **Enforce exact frame counts per segment before concat**: each warped segment renders
  1–3 frames long from fps-after-concat rounding, and that accumulates — the second v5
  render drifted +0.99s by the tail (S26 vocal 1.05s late; a master frame at song
  257.97 showed postvocal, mouth closed). Fix: force every intermediate to
  **`round(span*24)` frames** (trim tail / clone last frame), then re-concat. After the
  fix every vocal start sat within **0.062s** of its song position.
- **Verify the master the way v5 was verified, never from the cutlist alone**: real
  video-stream duration + frame count, per-clip durations against cutlist spans,
  cumulative drift, AND frames pulled from the master itself at song word times (scene
  identity + facing + mouth). A cutlist's intended spans are not proof — two v5 renders
  proved it.
- **Disclose the honest limit at delivery**: v5 fixes WHICH words are on screen WHEN,
  at frame accuracy. It does not claim phoneme-perfect mouths — the generator's mouth
  lags its own take audio inside takes.

---

## 7. Failure doctrine

### Refusals and silent rewrites

- Refusal has FIVE forms (Hedra audit, 16,800 calls / 7 APIs): hard block (~40%),
  SILENT REWRITE (billed, returns footage with subject/setting/action substituted),
  soft degradation, latency throttle (~2.3× median), post-hoc flag. Every landed take
  is diffed against its vehicle; a silently rewritten take is ledgered as a
  refusal-class event with the substitution named and feeds refusal telemetry like a
  hard block.
- A **REFUSED fire** (integrity check, no frames) is **not** a denied reroll: diagnose
  the checkpoint by failure timing before re-firing (CONFORMANCE + ADHERENCE block
  diagnosis, end of skill).

### Reroll discipline

- Reroll only scenes that missed; **one named axis per reroll** (facing, delivery,
  staging, text, wordmark, style, PACING); change exactly one variable.
- **After two denied rerolls a scene retires**: fresh staging drafted from scratch —
  never a third reroll of the same vehicle.
- A take outside the time-ratio band (0.80–1.25) is a **generation miss**, not an
  assembly problem: reroll with PACING as the named axis, shorten/split the vehicle
  line, or restage around a shorter line. Pacing rerolls are judged as selection
  tests; the structural fixes are split/shorter lines, not a third pacing rewrite.
- If a scene keeps missing on the same axis, restage it from scratch instead of
  rerolling the same vehicle a third time.

### Bad words and unsyncable slots

- A word the take messes up (wrong, missing, repeated, or an interval that cannot land
  inside the warp caps) is BAD: never warp it into place, never freeze it — **FAST CUT
  on the nearest beat to montage/B-roll for exactly that span**, cut back at the next
  good word anchor.
- A word all three detectors dislike (Whisper transcript disagreement +
  forced-alignment confidence + silent-span RMS gate) is a bad word however good its
  timestamp looks.
- Residual p95 > ~120 ms on a phrase → take-swap / structural treatment BEFORE
  assembly.
- SyncNet classification: constant lag → OFFSET (shift); growing lag → DRIFT (warp
  input); low confidence throughout → WRONG PERFORMANCE (reroll or cover — never warp
  it, never slide audio to disguise it).
- A phrase whose smooth warp cannot fit the caps: swap to another existing KEEP take;
  if none fits, flag the slot STRUCTURAL and take the least-bad smooth warp, disclosed.
- A hook that cannot land open-mouthed at a phrase edge: beat-cut to montage for
  exactly that hook, back at the next good anchor.
- A take whose mouth lags its own audio (0.5–1.4 s): trim the lag out; if trimming
  breaks the warp caps, the slot goes to montage.
- Structural slots (pace floor hit, ~0.44x compression limit on text-only generation):
  stop pulling; assembly covers with hard cuts, short cross-fades, reaction shots, or
  visual accents — never stretch or loop a mismatched mouth. Disclose remaining
  micro-gaps honestly in the final notes.
- Words with no take singing them at that song position are a **generation gap to fill
  by firing** — never a freeze or a repeat to paper over.

### Verification failures that already happened (do not repeat)

- MP3-in-MP4 ships silent on phones (MV-2, MV-6) → the delivery gate ffprobes
  `codec_name` and refuses anything but `aac`.
- CRF 15 master (150 MB, 5.06 Mbps) would not load on the user's phone (MV-6) → CRF 18
  is the house format; the gate reads the SEI from the delivered file.
- v5 froze 18.5% of the master → freeze banned during words; motion QC on the master
  itself.
- Still-frame QC passed frozen/slowed takes → motion gate at native fps (near-dup run
  ≥24f or mean diff <0.5 during vocal = FAIL).
- `end_frame=1` time-based freeze selection lost ~11.8s → select freeze frames by frame
  index.
- Segment frame-count drift (+0.99s by the tail) → force every intermediate to
  `round(span*24)` frames before concat.
- Anchor-still stop-start flow passed all gates, rejected on playback (MV-11) →
  continuity is made at fire time (chaining, in-motion cuts), and stop-start flow is a
  G6 fail.
- Loop joint passed internally at MAE 17.81 but the user judged a different identity
  (MV-21) → loop identity is verified by eye, frame-matched; otherwise ship disclosed
  as a RHYME.

### Alternatives / escalation

- If a track is short, a single volley may cover the whole song. Say so in the plan
  instead of padding scenes.
- If the user names a character, a setting, or a story beat with the track, that
  direction outranks the defaults for that track only.
- If the media tool ever accepts audio input, the Meyer black-frame audio-driving
  method becomes available and replaces prompt-steering for sync — until then,
  prompt-steering + coverage budget is the whole sync story. A MuseTalk/LatentSync
  repaint test on one flat-cartoon take is the other future path; it needs user
  approval for GPU/cloud spend and is not built.
- Escalation ladder if T2V-only keeps missing: audio-driven lip-sync, Kling multi-shot,
  Seedance timestamps, performance capture — each needs its own user go-ahead, not
  used by default.

---

## 8. Hard rules and bans

From "What this engine refuses (hard stops)" plus standing laws throughout the first
half:

- **A plan from a uniform grid or an unmeasured timeline.** (Refused.)
- **A SINGING vehicle without performance-window staging.** (Refused.)
- **A take in the cut without a QC row, or a master with a failed gate open.**
  (Refused.)
- **A third reroll of the same vehicle** (retire + restage instead). (Refused.)
- **Generated audio as soundtrack or timing source; any time-stretch of the song.**
  (Refused.)
- **A master in an MP4 container whose audio stream is not AAC** — the delivery gate
  ffprobes `codec_name` and refuses anything but `aac`. (Refused.)
- **Captions burned into generated footage; text or logos generated inside a clip.**
  (Refused.)
- **Licensed characters, plots, dialogue, logos, or real-person likeness for
  commercial use.** (Refused.)
- **The peak-tween assembly method, in any form, forever.** It produced fake alignment
  on MV-2 v1 and was rejected by the user. (Refused.)
- **Any slow-down warp past 2x slow (playback speed below 0.5x) on any interval, any
  frozen frame while words are playing, and any reused take covering vocal words at a
  different song position.** (Per-word time warping itself is the sanctioned method
  since 2026-11-06 — speedups are fine, slowdowns are capped.)
- **Stop-start flow**: a take that opens on a held still and bursts late, or joints
  that do not line up frame-to-frame. A master that reads still → burst → still fails
  even if every word lands.
- **A hard jump cut inside a lyrical passage, or a closed-mouth cover under a sung
  line.** Both produced the MV-5 v2 playback rejection (2026-11-06).
- **Slopcannon's name, cannon branding, contest/merch mechanics, wiki text, prompts,
  or UI** — the workflow is rebuilt, the brand is not. Never copy another workstation's
  UI, credit system, branding, or prompt format.
- Never send a track back for a timing miss.
- Never chain from a rejected take. Never auto-pick the newest take. Keep every take,
  including rejected takes.
- Never warp the song; warp the picture. No time-stretch of the song, ever.
- Never use Whisper word timestamps as the clock (transcript only). Never use a
  mix-snap position as voice-onset ground truth. Never cite F0 from a pinned pYIN
  track. Never build a mouth measurement on frame-diff (openness only).
- Never slow any interval past 0.5x playback; never freeze a frame while words play;
  never setpts-warp a word interval outside 0.80–1.25x at assembly (v6 rule); per-word
  setpts steps banned; frame blending banned on mouths.
- No assembly segment over 10 seconds; hard cuts on word/line boundaries only, never
  mid-word.
- One 16:9 master only — no 9:16 reframe, no chat copy. Chat-sent master ≤50 MB or a
  disclosed bitrate-capped delivery encode.
- No vehicle may name a character, outfit, prop, or place with no bank row. No event
  or motion motif repeats within a video (except a named escalation). Signature-tier
  events (1.1, 1.6, 3.1, 6.1, 10.5) never in consecutive MVs.
- Prompt bans: no "whisper / mumble / hushed / softly / under breath" in singing
  prompts; no vague style adjectives ("cinematic / moody / atmospheric") as the only
  style language; no "slow zoom"; no bare "16:9" with images attached (write "in
  exactly 16:9 aspect ratio (landscape)"); durations requested are 5 or 10 s only;
  every vehicle ends with the {END} footer verbatim: "One continuous shot, no cuts. No
  text, letters or logos." + "No on-screen text, no subtitles, no captions, no
  morphing, no duplicate props, no camera shake."
- Lead every scene prompt with `at <place>`, never `of <place>` ("AT NOT OF",
  2026-11-10).
- SFW poses only; never copy a gallery image, prompt, or workflow file.
- SyncNet scores are INTERNAL only (research-licensed weights) — never in deliverables.
- Never claim phoneme-accurate lipsync at delivery; disclose the honest limit.
- A loop that cannot frame-match its joint ships disclosed as a RHYME, not a loop.
- Volleys never wait on the user: "always fire, never ask" — only identity,
  irreversible, and rights-and-money decisions surface to the user.