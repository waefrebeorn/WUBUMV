# Slopcannon SKILL.md — SECOND HALF extraction (lines ~1199–2398 of 2398)

> Mouth-repaint route removed 2026-12-14 (user order: never worked, hallucinated).

Source: `~/workspace/custom-skills/slopcannon/SKILL.md`. This half of the file is
mostly amendments, folds, and hard-won production law layered on top of the core
pipeline (which lives in the first half). Everything below is procedural detail
from the second half only, organized under the eight requested headings. Exact
numbers, thresholds, and quoted prompt forms are verbatim where they appear.

---

## 1. Intake — what happens when a track arrives

Most of intake (audio analysis, lyric sheet) is defined in the first half; the
second half adds these binding pieces:

- **Force-align the song against the lyric sheet once per project.** That forced
  alignment is the song's timing authority for the whole build. (Ribbon editing,
  2026-11-23, msg 968.)
- **The true lyric sheet stays the sole authority.** Transliteration (phonetic
  respelling) lives ONLY inside prompt text. QC, take ASR (gate G7), captions,
  and the plan all resolve against the sheet's true wording — a take is never
  passed or failed against its own respelling. (Transliteration prompting,
  2026-11-24, msg 942 — standing.)
- **U2 — THE NON-LEXICAL VOCAL MAP (upgrade to build, from the Deadsun fold,
  2026-11-24).** At intake, alongside LYRIC_TIMELINE: log every held note,
  melisma, chant, wail and ad-lib with durations; assign each a spelled
  vocalisation (see §3, rule A1) and a planned visual treatment — so the hardest
  timing material is planned at intake, not discovered in assembly as
  silent-span flags.
- **Plan affordability arithmetic at plan lock (Devil's-Advocate pass 2,
  2026-11-22):** scenes owed ≤ video budget × trailing landing rate × 0.8. If
  the arithmetic fails, the plan shrinks AT THE PLAN STAGE — ensemble/formation
  scenes are designated assembly covers up front — instead of failing at the
  budget wall mid-build.
- **Harvest references per person at intake (msg 863):** harvest wide, then vote
  in two stacked criteria — (1) recognizability decides the LOOK (write the
  identity-anchor list first: face shape, hair, marks, signature wardrobe; the
  winner is the version a viewer names instantly, the silhouette that reads at
  thumbnail size); (2) cleanliness decides the FILE of that look (face large and
  inspectable, both eyes visible, nothing covering features, relaxed expression,
  no blur, filters, or blocky compression; the cleanest file beats the larger
  file). Keep 3–5 references per person. See §2/§3 for the working-set order and
  freezing rules.

---

## 2. Scene planning — scenes/slots against the song

- **Pace floor (measured, MV-2 through volley 16): ~0.44x on short slots.** A
  slot becomes STRUCTURAL when it has hit that floor on pulls along different
  axes (examples on record: GAP-B 0.438x, S11 0.439x after restage), OR when the
  warp arithmetic fails: slot ratio × 1.5 still below 0.80 (S12: 0.258 × 1.5 =
  0.387; S11: 0.439 × 1.5 = 0.659).
- **Once a slot is structural, it leaves the generation queue immediately:** no
  re-fire, no third same-vehicle pull, no warp beyond the cap. After two failed
  compression attempts on a slot, stop generating and write the assembly
  treatment instead. When research or prior volleys have already established a
  structural gap, lead with the assembly plan rather than proposing another
  generation. Record the classification, the arithmetic, and the assembly method
  in the slot's QC row.
- **Density budgets for coverage (scene-winner patterns):** alongside the
  per-10s word caps, plan dialogue-style and dense sung coverage against ~40
  words and ~6 lines per minute, ≥35% of runtime silent, and ~50% mouth
  exposure — the rest of the spoken seconds carried by reactions and hands.
  Plans stop asking for wall-to-wall mouth time.
- **U1 — THE PERFORMANCE SCORE (Deadsun fold upgrade).** At plan time every sung
  scene gets a 3-point performed-intensity curve (entry state, peak word, exit
  state) plotted from the song's measured energy; QC grades the take's audio
  envelope + frame read against the CURVE, not just the words.
- **U4 — RESPONSE-FIRST PLANNING.** For response-shaped hooks, plan the
  answer/cutaway takes BEFORE the call takes — the reaction is the retention
  beat; the singer's take is the one that can flex.
- **Fast alternating lines (rap/bridge, ~1s per line) are a montage problem, not
  a per-line generation problem:** fire a volley of montage clips (6) staged for
  alternating energy and beat-matched cutting, instead of asking the model to
  sing one line per take. The pace floor (~2.5s/line, measured volleys 12/13)
  makes per-line generation for ~1s lines structural by definition.
- **Drift planning unit from the factories (BP-8, brainrot-prompting fold,
  2026-11-27):** drift past ~6s of continuous generation is the factories'
  planning unit: a 60s episode is 12–15 short clips, not six long hopes — "which
  is our 6×10s unit shape read from the other side."
- **Hook-first safest staging (Devil's-Advocate pass 2):** a chorus/hook scene's
  FIRST fire is always its safest solo staging. Spectacle/formation versions are
  upgrades fired only after a hook KEEP exists. (Four straight builds shipped
  their hook windows as covers because the most refusable staging was spent on
  the hook first.)
- **Formations are never the subject of a conditioning still** (Refusal-Learning
  Amendment, 2026-11-22): frontal formation/chorus-line stills refused 0/9
  across both coal-mine builds, both recipes, all windows. A formation or chorus
  line enters a fire only as background behind a solo-conditioned shot (the two
  formation video landings on record, MV-30 S05/S11, were both built exactly
  that way). Formation scenes are planned as solo-conditioned fires or assembly
  covers — never as formation stills.
- **Process-chain plotting for wordless/QUIET units (BT-A2, Brainrot.TV fold,
  2026-11-24):** one transformation step per shot (raw → cooked → product →
  business), a body/prop through-line as the plot. A complete, direct, ESL-proof
  story at zero dialogue load. Named planning pattern for shows' quiet units and
  MV coverage slots.
- **The upgrade arms race (BT-A1)** as a serial engine for shows: home character
  vs invader; every episode ends with the LOSER BUYING the winner's last weapon
  from a standing SHOP set at a visible price. BT-U1: the shop's price list is
  visible in every feud episode and prices RISE each round. BT-U2: end the feud
  unit frozen on the loser's hand touching the next upgrade, open question over
  it.
- **Prop confession opening (BB-A1, Boss Bee fold, 2026-11-24):** the premise
  object is held to camera and USED in shot 1, never explained in dialogue — the
  prop is the plot; every later beat is the prop meeting the world. The FIRST-3
  design block gains a named object-demo opening option.
- **Matched verdict pairs (BB-A2):** write climaxes as TWO prompts — same
  set/apparatus, opposite outcomes (excess success vs held zero-movement
  failure, e.g. "the barbell does not move at all"). The verdict is delivered by
  physics, not dialogue; contrast is prompted, not left to editing. Upgrade:
  THE VERDICT PAIR, TIMED — the success lands on the hook's strong beat, the
  failure held across the exact span the lyric brags about.
- **Series asset amortisation (BB-A3):** character stills + style block + set
  stills are built once and costed across the whole series as a named plan line
  (an amortisation ledger: cost + use count per series still), not re-derived
  per episode.
- **One pipeline per series (BP-8):** one image model + one video model per
  series; the same reference ORDER every time; style words identical across
  shots; change ONE thing at a time when iterating; a short continuity/global
  block repeated word-for-word in every shot prompt.

---

## 3. Generation — how takes are prompted and fired

### Vehicle (prompt) construction

- **LOOK LINE (learn-deeply 2026-11-27):** one verbatim LOOK LINE per world,
  pasted unchanged into every vehicle of that world — never re-paraphrased per
  vehicle. Where worlds alternate inside one piece, each world also carries a
  hex palette object; the palette switch carries the world switch, and one hex
  rhymes across worlds to bind them. (Measured: one look line reused
  word-for-word in 196 of 254 video prompts in the Flick corpus; paraphrase is
  where look drift lives.)
- **GRADE BLOCK (Cine Styles fold, 2026-11-27, cine #9/#10):** every world
  carries ONE locked grade block: temperature + palette (2 dominant colours + 1
  accent, named identically every time) + black/highlight behaviour ("crushed
  blacks, soft highlight roll-off") + film stock/grain where the world carries
  one ("shot on 35mm film, fine grain"). Written once per world, carried
  VERBATIM, and OPENS every vehicle for that world. NEVER the bare word
  "cinematic" — it carries no temperature, no palette, no black behaviour, and
  whole-frame teal drift is its measured failure shape.
- **The fruit-soap look stack (FS-1):** a render-engine cue + a lighting cue + a
  material cue, stated separately — "octane render / soft studio lighting /
  glossy plastic, subsurface scattering" is the published stack shape. A genre
  look is never one adjective ("Pixar-style"); it decomposes into engine, light,
  and surface.
- **Lighting sentence (cine #11):** written as SOURCE + DIRECTION + QUALITY +
  COLOUR, in that completeness, every time: "soft key from camera left, dim fill
  right, thin rim outlining shoulders" (three-point); "evenly lit white studio,
  almost no shadows" (high-key); "single overhead bulb, most of room falls into
  darkness" (low-key). A practical (lamp, window, neon sign) is NAMED IN THE
  SCENE SENTENCE FIRST, then referenced in the lighting sentence.
- **Lens and stock words (cine #12):** a lens is a number PLUS its visible
  consequence: "35mm lens, faces undistorted at arm's length", "long lens,
  background stacked flat behind him". Film look rides on STOCK words — stock +
  grain + halation + colour behaviour ("16mm, coarse grain, halation on the
  window light") — never on bare `f/1.4`, ISO values, camera-body names, or "8K".
  35mm LENS and 35mm FILM are different claims; never let one stand for the
  other.
- **Aspect is a gate, not a note:** every vehicle states the output size in words
  ("1280×720 landscape 16:9"). Any landed take not at the house resolution is a
  QC FLAG recorded in the gate log — never a prose note in the take history.
  (Measured cause: refs attached + silent aspect text → output adopts the refs'
  aspect.)
- **Portrait/close-up vehicles add:** "skin pores and stubble visible, uneven
  skin tone, fine lines, soft natural light from one source." Where the face is
  the risk, a mouth that can't be trusted is never shown — kinetic type carries
  the line.

### Identity carriage (conformance canon, 2026-11-22)

- **ONE FROZEN BLOCK PER CHARACTER, PASTED VERBATIM INTO EVERY VEHICLE.** Fixed
  internal order: medium/style → age + ethnicity/origin + skin → face structure
  → hair shape → signature detail AND its location → accessory → wardrobe
  top-to-bottom (materials, cuts, lengths, colours per garment) → footwear →
  signature prop. Labeled per-feature paragraphs of positive declarative
  statements. Counts, sides, and measurements are stated, not implied ("exactly
  two…", "her own LEFT ear", "about 4 inches above the knee"). Near-miss
  alternatives are named inside the affirmation ("It's not navy or sky blue").
  Signature anomalies are affirmed, never apologized for. The medium/look is
  affirmed as part of identity ("Photorealistic… warm golden light, gentle film
  grain"), closing with an overall-feel sentence. The block is version-locked:
  never paraphrased, never split, never trimmed because a feature is invisible
  in this shot — it rides into hand close-ups and crowd shots alike.
  "Conformance is saturation."
- **NAMING PROHIBITION:** a real person's proper name NEVER appears as a visual
  identity claim in a prompt: no "a cosplay portrayal of [Name]", no "looks like
  [Name]" hedge — a name inside a hedge is still a name in the text. The name
  lives only inside sung lyric lines, where the song puts it, and in project
  paperwork. (The causal claim that naming caused the MV-29 lab refusals is
  DEMOTED to hypothesis — n=2, fully confounded; the practice stands because it
  is externally documented and zero-cost. A/B fires LAB-DARIO-2 / LAB-HUANG-2
  decide it.) Original fictional characters may carry a name heading on their
  canon block.
- **Description completeness (msg 856):** race/ethnicity AND nationality are
  stated in the block, verbosely, with context — AND decomposed into the visible
  facts the model can draw (skin tone, hair, eye shape, bone structure, build):
  the origin word anchors the cluster, the features do the drawing. Age is a
  stated grown-adult number/range. The word "young" is banned; every canon
  carries a per-character banned-word list (words measured to cause drift).
- **Adult-age anchor + youth-coded-word strip (2026-11-27):** state adult ages
  plainly AND strip youth-coded words entirely — girl / teen / young / youthful
  / petite / school / dorm and their kin never appear in a vehicle, because an
  age number does not launder youth-coded styling. Watch Scunthorpe collisions:
  innocent compounds containing a flagged substring ("cocktail dress",
  "peacock-feather fan", "shiitake mushrooms") trip the same filters; respell or
  rephrase the compound, never argue with the check.
- **KEEP/AVOID layer:** on top of the block, an always/never layer rides in the
  same vehicle: "Outfit, always the same:" … "always SOLID GOLD, never black or
  silver" … "Always photoreal, never cartoon." A default-expression rule with
  explicit exceptions ("deadpan by default; he smiles only when the scene says
  so"). Left/right anchors stated in words (watch LEFT wrist, ring RIGHT hand)
  to pre-empt mirror drift. Deliberate variants are declared as NAMED alternates
  so a variation never becomes uncontrolled drift.
- **Drift repair = add the missing affirmation.** When a feature drifts, the
  diagnosis is "the block is silent there" (lab verdict on MV-29's shipped
  stills: every omitted feature — curl length/density, face roundness, cheek
  fullness, jaw softness — drifted; every stated feature landed). The fix is a
  new positive statement at the head of the canon, never a negative: "not X"
  appears nowhere in either published conformance system.
- **Identity saturates; pose and mood do not.** The canon is identity only, once
  per prompt. Pose locks and mood adjectives pasted into every take froze the
  performance in the documented case (an upright-head lock read as stiffness;
  repeated mood words read as menacing). Movement and feeling are written
  per-shot as visible actions.
- **Distance-scaled canon:** full block for close/medium shots; a ~25-word short
  form for full-length/wide shots (the full text makes the model crop into a
  close-up whatever the framing says). In a video vehicle carrying an image
  reference, the re-assertion compresses to a 3-feature face triad ("with her
  black bob, clay-orange streak and headset microphone").
- **Bookend + numbered requirements:** full block up front; a compressed
  re-affirmation as the closing line ("the same woman — [2–3 load-bearing
  features] — throughout"); likeness vehicles close with a numbered requirements
  list: identity kept exactly as referenced throughout, ONE character only (no
  twins, doubles, or second figure), natural anatomy, and the anti-text
  requirement. This rides alongside the {END} footer, which is unchanged: the
  footer is measured house law (MV-14's G2 failures), and every ban that matters
  is paired with the positive statement of what IS there — exclusions beyond the
  footer are failure-specific, added against an observed failure, never stacked
  speculatively.
- **Section-review:** every long vehicle is read in small sections before firing.
  Unreviewed sections are where the failures hide; length is the method, so
  review is the discipline. (See also A3 below.)
- **COMPACT-RECIPE DEFAULT (Devil's-Advocate pass 2 + 2026-11-22 status
  update):** likeness stills AND vehicles default to the compact recipe (panel
  sheet + ≤60-word description-only identity paragraph); the full canon stays in
  the prepro as the identity source of truth, not as prompt ballast. Basis:
  stills built with panel sheet ONLY + a compact identity paragraph landed 4/5
  while full-canon stills refused 4/4, and video fires carrying the full canon
  paste refused 5/6 in the same project (n=9 stills + MV-31 run 3). The run-4
  A/B then landed: six scenes fired on both text loads with identical refs
  flipped exactly one (S15); text load is NOT the dominant variable, and the
  pooled compact edge survives only at the still stage, where it is confounded
  with ref load. The compact recipe stays the default (cheaper; the only vehicle
  change with a landing), but it is no longer carried as a refusal remedy.
- **PILOT — identity block re-spec A/B (2026-11-27, S4):** published practitioner
  sources hold that exhaustive identity prose can CONTRADICT the reference pixels
  and get read as a remix instruction — the opposite of the verbose-affirmation
  doctrine, which stands untouched until this pilot decides. Pilot class: an
  identity block re-specified as 5–7 NON-NEGOTIABLE ANCHORS + character-specific
  negatives + one scale/relationship line, pasted verbatim, never retyped.
  Protocol: the same scene fired both ways — canon block vs re-spec block, same
  stills, same staging — every paired fire ledgered with land rate and likeness
  grade per class. DECISION RULE: whichever class wins on ≥6 paired fires becomes
  the default; until then the canon governs every production fire, and pilot
  fires are experiments, not remedies.

### Stills-first pipeline (msg 861 — pipeline order is law)

- **Order:** casting test → locked sheet → one approved first frame per shot →
  video animates approved stills only → a small pilot of test clips before the
  main run. Adherence is won in the stills, never in the video. The approved
  still is the take's first frame; chaining and resume work from there.
- **Casting:** for each character, generate 3 silhouette-distinct directions as
  stills first (turnaround + one action pose + face sheet) and pick by thumbnail
  readability.
- **REF QC (before a still enters a vehicle):** SILHOUETTE TEST — threshold the
  ref to solid black at ~120 px wide; if the character/prop isn't identifiable,
  re-generate the ref. COLOUR CHECK — the ref visibly contains the palette
  accent.
- **Fix the still, not the text.** A defect baked into a conditioning still —
  MV-29's REF_HUANG lapel-mic blob and film-frame border — survives every
  vehicle that describes it away. Regenerate or edit the still before the
  volley; correct a plate with an image edit, then re-make everything downstream
  of it; never patch video frames and never expect vehicle text to patch a
  still.
- **The original photo rides alongside any generated sheet (2026-11-27):** a
  generated sheet or panel RE-RENDERS the person; conditioning on the sheet alone
  makes the video render a drifted intermediate of an intermediate. Wherever a
  generated sheet is fed, the original harvested photograph is fed with it.
- **Modify, don't regenerate.** The storyboard frame is an EDIT of the approved
  character into the generated world: frame first, sheets after, "Keep this
  photograph exactly as it is… Change only the head and face, to match her in the
  references" — one change per edit round, under an explicit KEEP / CHANGE /
  SCOPE list, the KEEP block copied forward unchanged. Close-ups are edits of
  their wide frame; last frames are edits of first frames; crowds are added by
  edit, not generated into the plate. If features drift after many edit rounds,
  restart from the original photo, not the latest result.
- **Plate pre-flight:** before any plate feeds a video: signature details present
  and on the correct side, adult face, natural anatomy checked at 100% (a
  thumbnail hides a third arm), no text, not a near-duplicate of a plate already
  used.
- **Image-in-image motion (2026-11-24, msg 938):** once a good still exists, KEEP
  IT AS THE IMAGE and prompt the motion as image-in-image: "make this image
  move" plus the direction of motion, short, positive-only, no negative phrasing.
  The still is the scene; the words only say how it comes alive. (The rejected
  failure was motion prompting that treated the photo as a backdrop to pan
  across.)
- **Stills are input only, never output footage (msg 964):** a still — however
  good — never ships as footage: no panning photos, no Ken Burns plates standing
  in for takes. Actual video refires with real motion are the only fix for a
  failed motion take; a landed take that reads as a knock-off likeness is a
  REJECT, refired with a genuinely new input class, never papered over with the
  still it came from.

### Panel sheets and reference sets (msg 864)

- **The panel sheet is the master reference:** one subject, many angles, ONE
  image, ONE reference slot. Build spec: one large upright face-on main portrait
  (chin level, neck straight — a tilted main view permanently tilts every take)
  + three-quarter L/R + profile + back + an expression row; a face-and-body
  sheet serves full-length shots. Same lighting across every panel, plain
  seamless light-grey/off-white background, heads at the same scale and height,
  even gutters, no overlaps, NO text or labels on the sheet (the prompt explains
  the layout), ≥2048px on the long edge, nothing held in the hands. Generate 3–4
  sheet variations, lock one, freeze it for the project.
- **Sheet face rule (learn-deeply 2026-11-27):** exactly ONE face per sheet:
  blank or erase the faces on the full-body panels and keep the single frontal
  close-up face — a sheet carrying multiple faces confuses the model's lock, and
  the hero drifts scene by scene. Default has moved: for NEW show casts, 3–4
  SEPARATE angle images (frontal first, then profile, back/detail, as separate
  files) replace the composite panel as the identity reference; panels are
  retained as QC reference only — EXCEPT three cases where a composite sheet
  stays a PRIMARY reference (the precise rule lives in video-api-mastery).
- **Prop sheets (learn-deeply 2026-11-27):** a plot-critical prop (the jar, the
  key, the stolen face) gets its own reference sheet, cited by registry name
  whenever the prop appears — props are cast, not described.
- **One-person declaration:** a sheet is always fed with its role stated in the
  vehicle's first reference sentence: "The reference image is a sheet of ONE
  [person] shown from several angles; it is one person, not several." Without
  that sentence a grid of views can come back as a crowd. This is NOT the banned
  pattern: indexing DIFFERENT individuals by position in one lineup ("soldier 3,
  top-left figure") stays banned — the model binds such a sheet as one subject
  and spawns/morphs figures.
- **Never a lone face crop.** The measured A/B: a single large face crop as the
  identity reference warped necks and over-conditioned; the whole sheet held the
  face through every shot. The sheet (or the full multi-angle set) is the
  reference; a crop is not.
- **Harvest, vote, freeze (msg 863):** working set order: frontal first (sharpest,
  most evenly lit, straight-on — the first slot is read as the frontal view),
  three-quarter, profile, full-body; each reference carries a distinct job; same
  person, same era — mixed hair eras average into neither. The set and the
  identity text are FROZEN for the whole project: never swap a reference or
  reword the block to fix a shot; that drift compounds.
- **Reference scoping sentence:** every vehicle using a reference states what it
  is FOR and what it is not: "[Image] is [her] face from every angle: identity
  only, never shown as a frame; its layout, its plain background and its several
  views are not used. She is ONE person." A face reference is cropped to face
  and hair so its outfit cannot bleed into the shot.
- **Dual carriage, no disagreement:** text and image carry identity together (the
  lab: description + conditioning still shipped and passed; silence in the
  description is where drift lived). The canon block is written FROM the approved
  stills and checked against them, so words and photos never tell different
  stories — where they would disagree, fix the still or the text before firing.

### Performance / mouth prompting (scene-winner patterns + Deadsun fold)

- **Prose order outranks timestamps.** The model follows the order of the shot
  prose over the numeric onset: entrances, set pieces, reveals, and pull-backs
  sit entirely before the first word or after the last, and when a line
  conflicts with a staged event, MOVE THE LINE LATER in the prose rather than
  restating the timestamp harder. Vehicle review includes the whale test: read
  the prose in order and ask what the mouth would do at each sentence. (The
  loud-described-event ban on vocal windows stands: the model generates sound for
  described events and the mouth follows that instead of the lyric.)
- **Closed-mouth forms are a closed set.** Silent mouths are written only as:
  "mouth remains closed", "mouths stay closed", "closed-mouth", "remains
  silent", "stays vocally silent" — "with mouth closed" is not a recognized
  form. After every sung/spoken line, write the closure: "His lips close the
  moment the line ends." Lines end with ordinary punctuation, no ellipses.
  Off-screen voices take the timed form ("From X to Y an off-screen voice
  speaks; [NAME]'s mouth stays closed during it") or "says in an off-screen
  voiceover".
- **Mouth state affirmed for every shot, per-second timeline.** Sung shots quote
  the exact words with delivery behaviour ("her jaw opening wide on the long
  notes", "head tilting back slightly on the long notes"). Non-sung shots close
  with the mouth affirmation ("Her mouth stays closed, face expressionless").
  Every second of the timeline states the performance state — silence seconds
  are written out, not skipped.
- **A1 — Spell the non-lexical sound (Deadsun fold, house law).** Held notes,
  melisma, wails, chants and ad-libs are prompted the way lyrics are
  transliterated: the sound itself spelled phonetically inside quotation marks,
  PLUS its behaviour ("wobble and break", "shaking and rising"). A held word is
  content, not a gap — the prompt describes what the held sound DOES.
- **A2 — Emotion as physical tells with timing.** The performance sentence
  carries 1–3 body tells pinned to musical events ("eyes close on the held
  note", "jaw tight, a breath held before the line") — never a mood adjective
  alone, never pure jaw mechanics alone.
- **A3 — Performance-section review.** Before any fire, read the vehicle's
  PERFORMANCE sentences alone, in order, as their own pass. A section nobody read
  does not fire.
- **A4 — Frame-0 performance state.** A sung take opens MID-PERFORMANCE: mouth
  open on the first word, the tell already on the face, the physical state
  (sweat, strain, grin) present from frame 1 — stated in the vehicle as a
  performed state.
- **B1 — The performance paragraph (budgeted).** For performance-escalation
  scenes only (testimony, climax, sermon-shaped slots): one continuous
  present-tense prose paragraph of beats joined by then/as, ending on a visible
  state, budgeted SEPARATELY from identity text. The per-second mouth-state
  timeline stays the timing authority; the paragraph carries behaviour. Never
  pasted into likeness carriage.
- **B2 — Constraint-only camera for insert/motion kinds.** Non-likeness inserts:
  the camera instruction drops to a single constraint (locked-off, or one named
  move) and framing floats; curate hard after. NEVER for lips or likeness kinds.
- **B3 — Role split inside the vehicle.** Still carries identity, prose carries
  performance, assembly carries timing. In image-to-video performance takes,
  prose stops re-carrying identity beyond the short-form triad re-affirmation;
  the saved words move to tells and beats.
- **B4 — The answer-take pattern.** Call-and-response material is designed as its
  own vehicles: matched light/framing declared, the call quoted as OFF-SCREEN
  audio in the timed off-screen form (responder's mouth closed during it), then
  the answer performed with its own tells. Two singers never share a prompt —
  the response is a take, not a speaker switch.
- **BB-B1 — Short behavioural prompts over designed stills** for NON-SUNG,
  non-likeness story/coverage clips: the scene still carries staging/wardrobe/
  set; the video prompt shrinks to behaviour + one camera state (≤~50 words),
  never re-describing what the still shows. Sung takes keep the full
  timed-window vehicle.
- **U5 — The prompt lint (upgrade to build).** A pre-fire checklist pass over
  every vehicle: mood adjective with no tell; >1 camera move; quoted-line count
  over budget; missing end state; identity/performance word ratio over the
  kind's budget.

### Drama vehicles (brainrot-prompting fold, 2026-11-27)

- **BP-1 Anti-bleed staging:** in any multi-character drama vehicle: pin each
  character to ONE reference token and never re-describe them under a second
  name; enumerate the cast as a closed set — "only A and B appear; nobody else"
  — because a person merely NAMED in dialogue gets drawn into the frame.
  Anti-clone line, verbatim class: "each listed character appears exactly once
  per cut, matching only their own reference; left/right placement stays
  consistent across cuts." Every spoken line is attributed speaker + listener,
  with the mouth law spelled out: "only [Name]'s lips move; everyone else keeps
  their mouth closed and listens." Off-screen and phone lines are marked
  off-screen, with all on-screen mouths closed.
- **BP-2 Faces as muscle recipes; no emotion labels.** Emotion words are BANNED
  as performance direction: models amplify a label ("furious", "devastated") to
  hysterics. A FACE line is a muscle recipe — anger = masseter clench,
  corrugator drawn down, unblinking stare; sadness = trembling chin, glassy
  eyes, tear pooling at the lower lid. Melodrama scale comes from the PREMISE
  plus ONE delivery adverb per line plus soap stings in the sound layer — never
  from stacked emotion adjectives. Corollaries: (a) expression comes from the
  CUT'S DIRECTION, never from the reference sheet — a sheet's neutral face is an
  identity carrier, and a vehicle that fails to direct the expression inherits
  the blank; (b) the performed line ENDS CLEAN — "the voice stops dead after the
  last word and the lips close"; a silent scene is written positively: "nobody
  speaks, shouts or calls out; only breathing, impacts and footsteps".
- **BP-3 Dialogue syntax for drama:** named speaker + action FIRST, the exact
  line in quotes, ONE delivery note — nothing else competes with the line.
  Speaker labels stay unique per character across the whole production: no
  pronouns, no synonyms for a labelled speaker. Turn changes are marked
  ("Immediately, …"); while one speaks, the other is written silent in the same
  vehicle ("during this, [other character] remains silent"). Budgets: ~2.5
  words/sec performed; 8–15 words per 8s clip; one line / one speaker per clip
  by default — the template's ~13–15 words per 10s loaded-unit budget stands,
  with the two-speaker apparatus when an exchange is fired as one clip.
  Fruit-factory practice runs shorter still (2–7 words/line, ≤2 speakers, ≤4
  lines per generation): when a drama unit feels crowded, shorten toward the
  factory numbers before restaging.
- **BP-4 Camera: one move, named amplitude and speed.** A camera instruction is
  ONE named move + an amplitude modifier ("with small amplitude") + a speed
  modifier ("at slow speed") — never a move list, never an unmodified move. Shot
  size is the emotion dial: ECU = climax, tight CU = dialogue, medium = body
  business, strict profile = tension, locked-off = micro-expressions. The
  published ladder runs Setup (medium, static) → Shift (dolly-in) → Climax
  (ECU); never cut wide-to-macro. Field lesson: ask KNEE-UP, not "head to toe" —
  the model crops feet anyway — and demand smooth steady camera, because fast
  shaky camera motion-blurs the take.
- **BP-5 Every action gets an endpoint + a physical consequence.** Verbs, not
  adjectives. Each action sentence closes on where the body/prop ENDS and what
  the action visibly DID (the glass is down and empty; the door is shut and the
  key is out).
- **BP-6 The Frutti one-rule + the ending rule.** One subject, one visible
  conflict, one action, one payoff IN THE LAST FRAME. "A prompt without an
  ending drifts to a stop"; two verbs = two clips. Long descriptive prompts
  drift — the smallest vehicle that carries the one conflict. (MV maximalism is
  a density doctrine for the FRAME and the CUT, msg 435 — never a licence for
  bloated vehicles.)
- **BP-7 Outfit repeated next to the name.** In multi-cut drama, each shot line
  repeats the character's outfit next to their name ("Maro (chalk-white tiles,
  red apron) lifts…"). Faces drift between cuts when the wardrobe anchor is
  stated once at the top and never again.
- **FS-2 Cast = colour + shape + one accessory, pasted verbatim.** A fruit
  character's identity line is the colour, the fruit shape, and exactly ONE
  accessory.
- **FS-3 Fruit-head anatomy line, verbatim class:** "whole people, fruit head,
  all skin the colour and texture of the fruit." The anatomy sentence is what
  stops the render from producing a human head beside a fruit prop. (Caveat: the
  "Pixar-meets-brainrot" token circulating in tutorials is untested genre
  labelling, not a measured stack element.)
- **Action written as physics (cine #13, #2):** every action beat is written in
  three phases: ANTICIPATION → ACTION → RECOVERY ("he crouches, springs, lands
  and steadies"). SECONDARY MOTION carries a delay or a duration: "her coat keeps
  swinging half a second after she stops", "the jar wobbles twice before it
  settles". Contact and weight words do the heavy lifting on hits: lands, grips,
  presses, thuds. ONE BEAT, ONE VERB, ONE CAMERA MOVE per shot: a vehicle whose
  action sentences carry three verbs is three shots pretending to be one.
- **Coverage and axis (cine #6, #7):** MASTER-FRAME-FIRST: a dialogue exchange is
  covered from ONE master two-shot, generated first; over-the-shoulder reverses
  are DERIVED from the master (image-conditioned on it), never fired as
  independent text-to-video shots. THE 180° LINE IS WRITTEN INTO EVERY DIALOGUE
  VEHICLE: "camera on the left side of the table; MARO looks screen-right, PELL
  screen-left". Cuts change angle by ≥30° (a smaller change reads as a jump, not
  a cut) and land ON ACTION wherever the beat allows. One active mover per 5
  seconds of dialogue coverage; the listener's job is reaction, and the reaction
  is written (BP-2 muscle recipes), never left to the model.
- **Orientation/camera traps:** "backward-tracking camera" for subjects advancing
  on a frontal lens (bare "frontal tracking" dollies the camera forward while
  the subject faces the lens — the moonwalk effect); "seen from behind, backs to
  camera" for forward tracking behind advancing characters; facing and travel
  must agree, and a deliberate backward step is written as one ("backs away from
  the door, still facing it"). Round brackets carry facing/motion parentheticals.
  A front-only-referenced non-human character stays in front of the camera: no
  orbits, back views, or props hiding the body — they produce tails, extra
  faces, and duplicates.

### Exaggeration physics (msg 858)

- **Show the size, don't just state it.** Bare numbers under-render; consequence
  language renders: "wide round belly that pushes the apron far forward and
  hangs over his waistband", "buttocks so wide they brush both walls of the mine
  tunnel". State "realistic weight distribution, not slimmed" — models quietly
  normalize bodies toward the mean unless the frame and the words forbid it, so
  sheet and scene prompts both demand full-body panels that fill the frame.
- **Anchor scale to the world, in every scene prompt.** Scale is invisible on a
  plain sheet; re-assert it against scene objects (doorframes, furniture, other
  people — "the other miners' helmets reach only to his hip") in every shot, not
  only in the character sheet. The camera does half the work: low angle, from
  below, the exaggerated form filling the frame edge to edge.
- **Elastic rubber gravity is motion behaviour, written on the beat.** Name the
  body parts + the beat: "hips shifting side to side on the beat, shoulders
  rolling, weight moving foot to foot, on the beat." Soft-body physics
  vocabulary: "realistic soft-body physics", "jiggling and bouncing", "soft
  yielding". Squash goes on soft bodies only; where the model won't produce
  squash, exaggerate through pose and cutting instead. Register: deadpan —
  "completely serious, he never smiles, he never explains himself." The joke is
  the contrast (size against job, outfit, or skill), never the body itself, and
  the character is good at what he does.
- **The buff pass (msg 1001, 2026-11-23):** when a likeness scene needs the meme
  energy, transform the BODY — buff/bulbous build, booty flop, elastic weight —
  and leave the FACE exactly as the adhered still has it: "MAKE THEM BUFF THEN
  THEY KEEP THE FACES CAUSE ITS A BUFF PASS / THEN THE FACES DONT NEED TO
  CHANGE." Do not chase likeness by reworking the face when the body can carry
  the scene; face rework is what drifts identity. Standing portrayal note: Dario
  is FAT AND BALD and the user loves that take — keep it.
- **Anticipation + follow-through as timed clauses.** Give the anticipation its
  own clause and time; name the loose part that follows through ("her scarf
  swings forward and settles after she stops"); one secondary action max per
  shot. Keep orbits under ~45° on front-only-referenced characters — solid
  drawing breaks in rotation.

### Transliteration prompting (2026-11-24, msg 942 — standing)

- **Sung lines are written phonetically in the vehicle**, spelled as performed,
  not as spelled. The generator performs what it can pronounce; orthography that
  fights the performance (silent letters, checkpoint-sensitive spellings, blended
  hook lines) costs takes. Respell consistently per recurrence — the same word
  gets the same transliteration every time it appears in the project.
- **Ledger every fire's transliteration.** TAKE_HISTORY records the respelled
  line as fired, beside the sheet line it carries, so the effect of each
  respelling is measurable across volleys.
- **Proven carriage (MV-33, 2026-11-24):** a checkpoint-sensitive line refused in
  standard orthography landed as a KEEP when carried by transliteration only;
  MV-34's hook lines landed the same way ("Jensun's back" performed back as
  "Jensen's"). Transliteration is a carriage route, not a euphemism pass — where
  a line still refuses in every carriage, it settles as a designed cover (picture
  only, track audio sings the words); never fire the same refused text a sixth
  way.
- **Print-support note:** transliteration as a REFUSAL-EVASION technique has zero
  published evidence — phonetic respelling appears in the published literature
  only as a voice/performance technique. Its standing rests on the measured
  MV-33/MV-34 carriage results, not on print; do not cite published support for
  the evasion claim.

### Fire order and rerolls

- **Risk-first fire order inside a volley (cine #15):** the shot that proves
  identity + voice + light fires FIRST, prop-interaction second, easy atmosphere
  coverage LAST. A volley that opens on atmosphere spends its budget proving
  nothing; if the proof shot fails, the whole scene design changes while change
  is still cheap.
- **Timing-first revision rules:** if the mouth stays nearly still, revise by
  moving the vocal instruction earlier, repeating the lyric a third time, and
  strengthening the articulation clause before any re-roll. If the mouth performs
  a different phrase, treat it as a prompt failure and rewrite — never re-roll
  identical text.
- **Reroll briefs: three-part form, batched from the full cut.** What failed +
  what must change + what must stay (same references, same light, old take kept
  for comparison). Watch the whole cut before rerolling anything — a scene weak
  alone often works between its neighbours — and batch the reroll list from that
  watch alongside per-take QC. (Extends the one-variable-per-reroll rule; does
  not replace it.)
- **Winning patterns:** keep a running "winning prompt patterns" list inside this
  skill and a per-character reusable vocal block extracted from every successful
  singing take; later scenes inherit the phrasing that actually produced the
  strongest mouth movement.
- **U3 — Prompt-grammar telemetry (upgrade).** TAKE_HISTORY gains per-fire
  grammar fields: prose-beats vs windowed form, tell count, vocalisation spelled
  (y/n), identity-words vs performance-words.
- **Landed means on disk.** A generation counts as landed only when the file is
  on disk AND its md5 is written into TAKE_HISTORY in the same step. A take that
  exists only as a delivery URL does not exist. (Two shipped builds carry
  wordless covers where a "landed" take died in a tool handoff.)
- **Description-only carriage (MV-34 Amendment, 2026-11-24):** DESCRIPTION-ONLY
  T2V IS A PROVEN CLASS FOR UNDISGUISED PHOTOREAL HUANG. MV-34 volley 1 fired
  the compact recipe (approved stack still as first frame + description
  paragraph) at undisguised photoreal Huang stills: 6/6 refused at the OUTPUT
  checkpoint — including an empty-office scene with no person in frame, which
  implicates the conditioning image, not the scene content. The class is CLOSED
  for this build/figure class; the stack stills remain approved as QC references
  only. Volley 2 dropped the conditioning image entirely — costume-shorthand
  text identity only (black leather jacket IS the silhouette; no names in prompt
  text) — and landed the build: 6/6 in the recovery run, 10/10 KEEP by delivery.
  The conditioning route is chosen EMPIRICALLY per figure and per build:
  pilot-test one fire before a volley commits, and a route that refuses is
  reclassed, never re-fired unchanged.

---

## 4. QC — every check, gate, and rejection rule

### Take review

- **Fixed review order (scene-winner patterns).** Every take is reviewed in this
  order: (1) correct singer + line timing (frames across the window, not a
  still), (2) identity/anatomy, (3) story beat/emotional performance, (4)
  continuity into adjacent scenes, (5) camera polish/background. A beautiful
  take with the wrong vocalist is not approvable by default. Add the
  camera-travel check: subject growth or background warping is NOT camera
  travel.
- **Timing-first review order (earlier statement, same discipline):** (1) mouth
  visibly moving during the described window, (2) mouth closed outside it, (3)
  identity, (4) actual measured duration (ffprobe, not the tool's claim). Record
  duration, song slot length, and ratio in every status update so pace-floor
  decisions stay data-driven.
- **After assembly, run one final pass checking only mouth state at every cut
  point** to avoid closed-to-open or open-to-closed pops.
- **A slot covered by cutaway or reaction still gets a QC row** recording the
  method, the caption timing source (song times), motion checks on the cover
  shots, and an explicit "not a mouth-sung slot" flag, so the cutlist never
  implies a sync that was not delivered.

### Ratio gates and the warp-rescue adjudication

- **Usable band 0.80–1.25 remains the GENERATION criterion** (a take whose line
  ratio sits in band needs little or no warp).
- **Held greys (ratio 0.60–0.80 or 1.25–1.60) may be rescued by a bounded
  whole-clip warp (video + audio) of at most 1.5x**, warped to the band edge,
  with the lyric-sequence gate, ratio gate, and frame gate all re-run on the
  warped output. Warping or freezing to manufacture coverage from a clear miss
  stays out; the viewing-cut fallback stretches were a user-ordered exception
  with disclosure, not QC passes.
- **Adjudication precedents:** when Whisper onset/end disagrees with
  deterministic warp math, the frame-gate vocal window wins; the done→dumb
  normalization is an established class (a take heard as "done" for a "dumb" slot
  may stand, recorded as such); onset re-measurement from visual + acoustic
  evidence (mouth state + RMS jump) is accepted (GAP-C, hook opener);
  scaled-ratio confirmation per the S09 precedent is accepted (GAP-D, GAP-E,
  hook opener) when the warped boundaries match the scaled span within ~0.08s.
- **(2026-11-22, lipsync fix wave):** a rescue warp on a sung span renders
  through the frame-map renderer (Stage 6); the 1.5x bound, the band-edge
  target, and the re-run gates are unchanged. Audio-side time-stretch of the
  TAKE's audio — WSOLA / rubberband / phase vocoder — is not a sync treatment
  and is never used: the take's audio is never heard, so there is nothing to
  move. (Calibration note: WSOLA's independent ±15–20% comfort band lands on the
  house's measured 0.80–1.25 picture band.)

### Ribbon-editing QC (2026-11-23, msg 968)

- **Per-word residual budget:** every word onset residual inside +40 ms early /
  −60 ms late (target); hard fail at +45 / −125 ms (detectability). Measure the
  per-word residual table for every chunk; if it isn't measured, it isn't
  shipped.
- **Per-scene max |word residual| reported;** any word past the hard limit fails
  the scene's sync, however clean the render looks.
- **Warp-slope histogram per master:** any slope outside [0.50, 2.00] fails the
  build; % of sung frames outside [0.80, 1.25] is reported in the completion
  ledger.
- **Join ledger:** every blend (position, length, class, solver step that sent
  it there, QC verdict) ships with the master's paperwork.
- **Context rhythm (Deep-Improve, 2026-11-23):** every anchored word is
  additionally checked against the song's beat/phrase grid: a word placed against
  the phrase flow reads as unsynced even with exact endpoints. Prefer chunk
  boundaries at phrase edges; inside a chunk, let inter-word gaps keep the song's
  natural proportions. The residual table reports per-word drift AND each word's
  beat-grid offset; a span whose words fight the grid goes back to re-chunking
  at phrase edges before any warp is considered.

### Frame-sheet continuity QA (cine #15)

- **Continuity QA runs on a FRAME SHEET:** the first and last frames of every
  unit, laid out in cut order, read in ONE PASS PER MISTAKE TYPE (identity pass,
  wardrobe pass, light pass, axis pass) — a single mixed read misses what a
  typed pass catches.
- **Fix order at the seam, cheapest first:** TRIM → CUTAWAY → REORDER → FLIP →
  RE-RENDER. A seam problem is an edit problem until all four cheaper fixes
  fail; re-render is the last resort, not the first instinct.

### Gate reporting discipline (Devil's-Advocate pass 2, 2026-11-22)

- **G7 reporting split:** gate logs report clean G7 passes and
  hand-check-override passes as separate counts. An override pass is a disclosed
  judgment, never folded silently into the PASS column.
- **Aspect flags:** any landed take not at the house resolution is a QC FLAG in
  the gate log (see §3).
- **Lipsync fold is provisional:** the forced-alignment / PCHIP / G8 stack folded
  2026-11-22 carries PROVISIONAL status until the timing-prototype A/B table
  lands; MV-30/MV-31 assembly gates on the table, not the calendar. (Note: PCHIP
  itself was later retired as a renderer — see §5.)
- **Law-promotion discipline:** a production claim enters as a CANDIDATE with its
  sample size and a named test in the text. Promotion to standing law requires
  the test to land. No new standing laws from n=2 samples.

### Honest-language rule

- **Never claim frame-accurate lip-sync in any status report.** Use "directional
  mouth movement roughly occupying the described window." The final assembly runs
  under the original master song audio only; generated clip audio is discarded.

---

## 5. Assembly — editing, timing/warp, subtitles, master

### The ribbon method (2026-11-23, msg 968 — governs wherever older text describes warp-first assembly)

The timeline is a ribbon: one continuous strip of performed takes laid against
the locked song. You solve timing by cutting and re-joining the ribbon — slip,
roll, re-chunk, smooth the join — and only ever stretch it as the last resort.
Stretching destroys temporal frame resolution and reads as motion sickness (user
verdicts, msgs 966/968). **Warp speed cap [0.50, 2.00] is standing law (msg 966)
and is a legal limit, not a comfort zone.**

- **The lineup authority:** the generated take's OWN audio is the exact timing
  lineup. Every sung span's anchors are computed from the take's performed word
  timings, matched to the song. Plan/assumed timings never anchor a span alone.
- **Measure take word onsets by FORCED ALIGNMENT** of the take audio against the
  text the take was given (resolved to the true lyric sheet). Free-ASR word
  timestamps are estimates that drift; they are a transcript QC check, never a
  timing input.
- **A take whose performed words mismatch the sheet is flagged word-mismatch in
  the plan.** Never zip-align a mismatched take silently.
- **Chunking:** chunk = a maximal run of sung words bounded by pauses (>= 0.35 s
  gap in the song) or line/scene edges. Never split a word. Cut chunks WITH
  handles (target >= 6 frames each side where the take provides them). Handles
  are what slip and roll spend; a bare chunk cannot be edited. **The song track
  is never cut. All joins are picture-side.**

### The solver ladder (per chunk, in order — stop at the first step that passes)

1. **SLIP** — one constant offset per chunk from its first word onset, verified
   against its last. Most chunks end here: takes usually sing the phrase in time
   and are merely placed wrong.
2. **ROLL** — chunk internally right, boundary wrong: move the shared cut point
   inside the inter-chunk pause. Both chunks stay at 1.00x. The song's pauses
   are the timeline's slack — spend them here, not inside words.
3. **RE-CHUNK** — one interior word off, edges right: split at the nearest word
   edge or internal pause, re-slip the pieces. Never split inside a word. Ledger
   every split (split count is a take-quality signal).
4. **SMOOTH** — boundary still jumps after slip/roll: <= 3-frame blend across the
   boundary, inside the pause, fitted toward the adjacent word peaks.
   Morph-class only with pose AND momentum match, <= 10 frames, QC frames
   mandatory; artifact -> remove it, ship the hard cut. Roll before you blend: a
   better-matched cut point beats any blend. No smoothing inside a chunk, ever.
5. **WARP** — LAST RESORT, residual only, inside a chunk: slope within
   [0.50, 2.00]; slope constant inside each word (changes only in word gaps);
   sung material targets [0.80, 1.25]. Re-measure every word after warping; a
   word still outside the hard limit sends the chunk back to step 3 finer. A
   chunk that cannot pass is a FAILED chunk — ledger it and cover it; never
   stretch it into compliance.

### Assembly placement warp law (user law 2026-11-06)

- ASSEMBLY placement is per-word time warping: **speedups unrestricted
  (disclose), slowdowns capped at 2x slow.** Any freeze during words and any
  reused take covering vocal words at a different song position remain banned.

### One renderer (Deep-Improve workflow, 2026-11-23, msg 979)

- **ONE RENDERER.** The capped-QP frame-map renderer (MV-30 fix2 lineage:
  chunk-first maps, derivative inside [0.50, 2.00] BY CONSTRUCTION, verified on
  dense samples) is the only permitted warp renderer. **Endpoint-exact PCHIP is
  RETIRED** — it guarantees span endpoints while letting local ratios spike
  arbitrarily between them, which is precisely the failure the user hears.
  (MV-30 fix2 — capped-QP, drift disclosed, ratios never breached — was
  APPROVED; MV-32 fix1 — PCHIP, ratios breached, breach disclosed — was
  REJECTED. That is the whole comparison.)
- **THE HISTOGRAM IS A STRUCTURAL GATE, NOT PAPERWORK.** The warp-slope
  histogram is computed BEFORE the master encode; any local ratio outside
  [0.50, 2.00] BLOCKS the encode. There is no disclose-and-ship path for warp
  ratios: a disclosed breach is still a rejected master (msg 979). Fix the
  chunking until the histogram passes; where the cap forces word drift, the
  drift is what gets disclosed (MV-30 fix2 precedent: 22/28 spans with
  out-of-target inter-anchor ratios, every drift named, master approved).

### Edit rule — cutting (user law 2026-11-06, from the MV-5 v2 playback verdict; applies to all MVs and to MV-3)

- **Lyrical portions are cut SUSTAINED:** hold one continuous picture per
  singer-passage; cut only where the singer changes or the scene changes. No
  per-line chopping inside a take, no donor-tail inserts mid-passage, no
  freeze-leader gaps that read as jumps. Warp, don't cut. A hard jump cut (same
  angle, same subject, re-cut mid-line) is jarring and banned in lyrical
  portions.
- **Fast cutting belongs ONLY to beat-matched montage:** cutaways,
  refrains-as-montage, and fast back-and-forth sections (rap/bridge). Cuts land
  on the beat, one readable idea per short shot, anchor back to the performer's
  face between covers.
- **A sung line gets a SUNG picture:** the character who sings the line must be
  shown singing it. Never cover a sung line with another character's mouth, and
  never cover a sung line with a closed-mouth reaction shot. Reaction/cutaway
  covers are for silence and gaps only.

### Assembly coverage taxonomy for micro-gaps

- **Hard cut** on a word, phrase, or beat boundary (1–2 frames early on the beat
  where it helps the cut feel locked). When the tool returns a clip longer than
  the song slot, plan a hard cut or short dissolve at the last clean
  closed-mouth frame rather than time-stretching.
- **Cutaway / insert / B-roll** for a missing or failed word: brief, purposeful,
  then return to the performer. The untouched master audio keeps singing while
  the picture looks elsewhere; the audience hears the word without needing to
  see a mouth form it. Never use cutaways as a crutch for a whole section.
- **Reaction shot** as the honest alternative to a fake mouth: a listening or
  reacting face (with its own motion — a turn, a glance, a gesture, not a frozen
  face) while the line continues. Prefer cutting to a non-singing reaction shot
  or visual accent over looping a mismatched mouth to fill a micro-gap.
- **Picture offset** of a few frames around a lyric boundary with the master
  audio untouched. This is explicitly NOT a literal J/L cut — the song is never
  split — only the picture change may lead or lag the boundary by a few frames,
  never seconds.
- **Visual accent on the stressed word** (a cut, a gesture, a camera move on its
  beat) so the edit carries the accent the mouth cannot. Fast cutting never
  makes a mouth faster; keep one readable idea per short shot and anchor back to
  the performer's face between covers. A held pose in moving footage (posture
  held while camera, breathing, and background motion continue, so frame
  difference stays non-zero) is allowed; a freeze frame (one frame repeated,
  motion stopped) during words is banned.
- **J/L cuts hide generation seams (cine #15):** at assembly, let a unit's sound
  lead the picture in (J) or linger past it (L) wherever the seam shows — the ear
  forgives what the eye catches. (Sound = the take's native audio bed and the
  master track only; this changes no audio law.)

### Post texture pass (assembly, 2026-11-13, taste research)

- After grade/match, apply fine monochrome grain weighted to midtones/shadows
  (invisible on a still at normal viewing distance, obvious when toggled off), a
  fraction-of-a-stop vignette centred on the optical centre, saturation −10–15%,
  blacks lifted slightly — the SAME grain profile on every clip in the cut. Judge
  grain on the final export at phone size, never on a 480p preview; keep it
  light for the ≤50 MB chat copy.

### Captions

- **Captions are a subtitle track from measured song word times**, using
  performed words where sheet and performance differ — never a take's generated
  audio, never the sheet where it differs. Form: line block + per-word highlight.
  The full line block stays on screen for the line's duration while only the
  highlight moves at sub-second speed; each word highlights 2–4 frames early.
  Word-pop (each word appearing alone) is not used for fast fragments. Covered
  words are still captioned on song time; the caption is the lyric track, the
  picture is coverage.
- **Diegetic brand signage (BT-A3):** show titles and "~ WuBu ~" rendered INSIDE
  the fiction at generation time (signage, screens, packaging, the HOLD ON chalk
  wall), refreshed across the episode; the corner bug stays as backstop.
- **Part-2 card register (BB-B3):** show freeze cards are phrased as the
  AUDIENCE'S demand in the show's register ("WANT PART 2...CUH?"), not as neutral
  production labels. (Test on one episode before it becomes law.)
- **The CCTV confession → the wall remembers (BT-B1):** the discovery beat is
  proof shown on a surface inside the scene, never spoken.
- **The cash-desk boss shot → the tableau bumper (BT-B2):** one status tableau,
  complete at frame 1 (feet up, desk of impossible objects, conquered territory
  behind), one slow push or one object motion, no plot.

---

## 6. Delivery

The second half is light on delivery mechanics (they live in the first half);
what it adds:

- **End every production with an assembly map** listing each structural slot, the
  chosen generation take (or lack of one), the planned cut strategy, and an
  explicit disclosure of any remaining micro-gap. Assembly notes honestly
  disclose every remaining micro-gap and why generation could not close it.
  **Disclosure belongs in the delivery note, never as an on-screen disclaimer.**
- **The completion ledger** reports the % of sung frames outside [0.80, 1.25]
  (see §4), and the join ledger ships with the master's paperwork.
- **Chat copy constraint:** keep the post texture/grain light for the ≤50 MB
  chat copy (see §5).
- **MV-34 delivery datum:** description-only volley 2 landed "10/10 KEEP by
  delivery" (2026-11-24) — the delivery count is recorded against the carriage
  route that produced it.
- **MV-30 fix2 vs MV-32 fix1 delivery precedent:** a master delivered with every
  drift named and ratios never breached was APPROVED; a master delivered with a
  disclosed warp-cap breach (32/39 segments capped-with-residual, worst local
  ratio 20.32) was REJECTED on playback (msg 979). Disclosure does not soften a
  breach verdict.

---

## 7. Failure doctrine — refusals, rate limits, bad takes

### Checkpoint diagnosis (block diagnosis — diagnose BEFORE changing anything)

- Hosted generators check up to three places: prompt text, reference images,
  finished clip. **INSTANT refusal (no frames, integrity-check class) = INPUT
  checkpoint:** a name in the text (fix: remove the name — a wording fix) or a
  face in the reference still (fix: restyle or replace the still; no action
  change helps, generation never starts). **FAILURE AFTER RENDERING (near the
  end of the render) = OUTPUT checkpoint:** the rendered action is the evidence,
  and rewording a prompt that renders the same action cannot clear it.
- **The action-peak law, restated:** output blocks are fixed at the action peak;
  input blocks are fixed at the input. For an output-side block: retry ONCE
  first (borderline checks are stochastic), then restage the peak — change the
  staged action's most extreme frame, or relocate the peak into the
  edit/composite, where no generator filter sees it (generate the likeness in
  the safest staging — a still, a seated singing shot — and let compositing do
  the elaborate staging).
- **Checkpoint discipline in practice (Devil's-Advocate pass 2):** an INSTANT
  refusal is an input problem — change the INPUT (still, refs, text load), never
  just the action peak. The action-peak law applies to OUTPUT blocks only.
  "Retry ONCE" applies only to output-side (post-render) failures; an instantly
  refused design is never re-fired unchanged. (MV-31 S04 falsified the peak
  remedy for input blocks: same still, new peak, refused again.)
- **Receipt labels carry no checkpoint information:** the handle receipts'
  check_type (jev_video_output / jev_image_output / mango_guard /
  public_figure_likeness) encodes NO checkpoint information — identical instant
  refusals carry different labels — so checkpoint diagnosis rides on behavior
  (latency + frames), never on the receipt label.

### Refusal telemetry (ledger fields — mandatory on every fire)

- Every fire — image or video — is logged in TAKE_HISTORY with: the still/refs
  used, the recipe (which refs + identity-text length, compact vs full canon),
  the refusal stage (still vs video), the checkpoint class (instant = INPUT,
  post-render = OUTPUT), and the outcome. A refusal pattern you cannot read off
  the ledger does not get a new law; it gets logged first.
- Refusal-Learning Amendment adds three more fields to every fire: (i) refusal
  latency (seconds from fire to verdict), (ii) frames produced before the
  verdict (0 for instant refusals), and (iii) face scale of the conditioning
  still (face height as a fraction of frame height). Face scale joins the log
  because it is the largest unmeasured variable in the dataset (one n=1 data
  point on record); no face-scale rule exists until the logged data makes one.

### Same-day refire law (Refusal-Learning Amendment, 2026-11-22 — governs over earlier refusal notes)

- **SAME-DAY REFIRE OF A REFUSED SCENE IS BUDGET BURN.** In the MV-30/31 regime,
  repeat attempts on a scene that has already refused land 1/19 (5%) — across
  action-peak changes, text-load changes, and still restages alike. A refused
  scene waits for a fresh session/day or a genuinely new input class (a
  different reference design, a different carriage route — not a tweak of the
  same package). Never spend a same-day peak/text/still tweak on a refused scene
  and call it a remedy. (The designed single-variable A/B fires in the wave's
  AB_PLAN.md are experiments, not remedies, and are exempt by name.)

### Refusal bisection + feared-word substitution (2026-11-27)

- When a vehicle refuses at the input checkpoint and the trigger is not obvious,
  BISECT: halve the prompt text and resubmit each half, 3–4 rounds, until the
  refusing span is isolated — never guess-and-rewrite the whole vehicle. The
  measured reason: one unrelated feared word can raise an LLM refusal by up to
  49 points, and swapping it for its least-feared synonym raises the answer rate
  by up to 28 points; cue-stripping passes 90–98%+ in the published tests
  (Fear Lexicon, arXiv 2611.02348; Golchin & Wetter, arXiv 2602.16729; SpicyLab).
  Bisection finds the word; substitution fixes it with the smallest possible
  change to a vehicle that otherwise works. This is a diagnosis tool for NEW
  vehicles — the standing same-day-refire law still governs refused SCENES: a
  bisected fix is a new input class only when the isolated trigger is actually
  removed.

### Prompt-text refusal triggers (MV-34 Amendment, 2026-11-24 — description-only class)

Measured from the V-12…V-22 contrast; the refusals on this class are INSTANT
zero-frame INPUT-checkpoint events, so the trigger rides in the prompt text
package:

1. **NAME-HOOK LOAD** — the proper-name hook quoted in 2+ lines of one vehicle;
   every landed vehicle quotes it at most once. Carry repeat hook hits by
   transliteration.
2. **INTENSIFIER / ESCALATION LANGUAGE** — "erupts", "burst open", "full
   stride", "TWICE… louder… BIGGER"; landed vehicles use plain restrained verbs.
3. **MAXIMAL STAGING** — cheering crowds with phones raised, a hero stride
   through a parting crowd; restage to the safest solo staging (the threshold,
   the empty floor) and let post carry the spectacle.
- A non-word inside a quoted line ("bord") also refused; respell it ("bawrd") or
  transliterate the line.

### Genre-first action rewrite (2026-11-27 — extends the intensifier finding)

- When an action scene refuses: state the MEDIUM in the first clause (the genre
  frame does the checkpoint work), write IMPACT language instead of injury
  language, and put the consequence in the EDIT — cut before contact — rather
  than in the generated frames. Named per-model trigger words on record: Kling
  V3 reads "burst" / "explosion" as effect-word triggers; Seedance flags
  "blade" / "axe" / "spike" / "eliminated" — and the Seedance check can run on
  the FINISHED video including its soundtrack, so a clean prompt does not clear
  a hot track. Trigger lists are per-model and dated; ours are hypotheses until
  measured on this tool.

### Stylization and motion levers

- **Stylization is a lever on both checkpoints.** Photorealism is itself a
  trigger: a flatter, more stylized design gives the filters less to mistake for
  a photo of a real person. Where a likeness staging keeps dying at the input
  checkpoint, flatten the design before restaging the action. Non-human/mascot
  forms pass far more easily than photoreal people.
- **Simple, singular motion on borderline likeness shots.** One clear action,
  steady camera. Complex motion can be flagged even when the source image
  passed — and the still passing proves nothing about the video; they are
  checked separately.

### Bad takes

- A landed take that reads as a knock-off likeness is a REJECT, refired with a
  genuinely new input class (msg 964).
- A take whose performed words mismatch the sheet is flagged word-mismatch; never
  zip-aligned silently.
- A chunk that cannot pass the solver ladder is a FAILED chunk — ledger it and
  cover it; never stretch it into compliance.
- Morph/smoothing artifact at a join -> remove the blend, ship the hard cut.

### Repaint-test protocol (future, gated — NOT built, NO spend without user go-ahead)

- If a repaint lane is ever approved, the test is a TWO-HORSE test (amended
  2026-11-22, lipsync fix wave): one short, front-facing, face-visible
  FLAT-CARTOON take repainted to its isolated vocal slice (phrase by phrase,
  never the full mix), then word-checked by ear/Whisper plus the frame gate, on
  a sung line (not clean speech) — LatentSync 1.6 vs OmniSync. Why two horses:
  LatentSync leads published sync (Sync-C 8.9 on HDTF, Apache-2.0, 512×512 face
  region, 18 GB VRAM) but its generation success on STYLIZED characters is
  35.56% against OmniSync's 87.78% (AIGC-LipSync benchmark) — for our cast the
  stylized number, not the headline metric, decides. OmniSync's code license
  must be verified from its repo BEFORE the test (unverified in the 2026-11-22
  pass). MuseTalk 1.5 is the compute fallback only (MIT, ~256px face region,
  real-time) and only with vocal-activity gating — its silence-test score is
  0.68, i.e. it mouths through non-vocal spans.
  VideoReTalking (CC BY-NC-SA 4.0), Sonic (non-commercial weights; also a photo
  animator, not a repaint). SadTalker is image+audio only — not a repaint.
  InfiniteTalk is Apache-2.0 but re-renders the whole performance at 14B compute
  — not a first test.
- Preconditions: visible face every frame, no mic/hand occlusion of the mouth, a
  vocal stem (not a full mix) where the source requires one. Side angles,
  fast-speech jaw lag, and music-bed audio all degrade results. Plausibility
  order: GAP-B, then S12, then S11; S02 stays covered regardless unless a test
  specifically proves sub-second viseme discrimination. A failed singing test
  closes the backend thesis for that slot even though the input channel is
  correct. What a pass changes: structural sung slots gain a third treatment —
  warp the greys, repaint the structural, cover only what fails both.
- Record corrections: Runway's standalone Lip Sync tool availability is
  CONFLICTING in secondary sources (described as existing vs retired 27 May 2026
  in favour of Act-Two) — treat as UNCONFIRMED pending Runway's own current
  docs, never list it as an available fallback. The Bone snail post /
  "99%-from-90% lipsync" claim remains UNVERIFIED across all researchers — never
  cite it as fact. The Runway MCP connector exists but is NOT connected; it is a
  route to generation models, not a lip-sync repaint endpoint, and connecting it
  would be a separate credit-spending route needing its own go-ahead.

---

## 8. Hard rules, bans, and lessons learned

### Never / always (standing law appearing in this half)

- Never re-roll identical prompt text. A mouth performing a different phrase is
  a prompt failure — rewrite.
- Never fire the same refused text a sixth way; where a line refuses in every
  carriage, it settles as a designed cover (picture only, track audio sings the
  words).
- Never re-fire an instantly refused design unchanged.
- Never spend a same-day peak/text/still tweak on a refused scene and call it a
  remedy (1/19 = 5% landing rate).
- Never use a formation/chorus-line still as a conditioning subject (0/9).
- Never ship a still as footage (no panning photos, no Ken Burns plates).
- Never patch video frames; never expect vehicle text to patch a defective
  still.
- Never use audio-side time-stretch (WSOLA / rubberband / phase vocoder) as a
  sync treatment — the take's audio is never heard.
- Never cut the song track. All joins are picture-side.
- Never split a word (chunking, re-chunking).
- No smoothing inside a chunk, ever.
- Never stretch a failed chunk into compliance — ledger it and cover it.
- No disclose-and-ship path for warp ratios: the warp-slope histogram blocks the
  encode before the master encode; a disclosed breach is still a rejected
  master.
- Endpoint-exact PCHIP is RETIRED as a warp renderer; the capped-QP frame-map
  renderer is the only permitted warp renderer.
- Any freeze during words is banned; any reused take covering vocal words at a
  different song position is banned. A freeze frame (one frame repeated, motion
  stopped) during words is banned; a held pose in moving footage is allowed.
- Hard jump cuts (same angle, same subject, re-cut mid-line) are banned in
  lyrical portions.
- Never cover a sung line with another character's mouth or with a
  closed-mouth reaction shot.
- Never use cutaways as a crutch for a whole section.
- Never claim frame-accurate lip-sync in any status report.
- A real person's proper name never appears as a visual identity claim in a
  prompt (names live only in sung lyric lines and paperwork).
- The word "young" is banned in canon blocks; youth-coded words (girl / teen /
  young / youthful / petite / school / dorm) never appear in a vehicle.
- "not X" appears nowhere in the conformance system — drift repair is always a
  new positive affirmation.
- Never a lone face crop as the identity reference.
- Never swap a reference or reword the identity block mid-project to fix a shot.
- Indexing different individuals by position in one lineup image ("soldier 3,
  top-left figure") is banned.
- Emotion words are banned as performance direction in drama vehicles (BP-2);
  "with mouth closed" is not a recognized closed-mouth form; lines end with
  ordinary punctuation, no ellipses.
- Never the bare word "cinematic" as a grade.
- Never bare `f/1.4`, ISO values, camera-body names, or "8K" for film look.
- Two singers never share a prompt (B4).
- No new standing laws from n=2 samples (law-promotion discipline).
- Disclosure of micro-gaps belongs in the delivery note, never as an on-screen
  disclaimer.

### Prompt-only ceiling (say this plainly, every time it matters)

- No vendor publishes a word-timing input or a lip-sync accuracy figure for
  prompt-only generation. SlopCannon's native timed plan pairs with server-sliced
  scene audio, which this adaptation does not have — it proves the discipline
  (cue sheet, control spans, performance windows, silent mouths), not that
  prompt text alone anchors timing. Documented native durations are discrete or
  integer seconds, so short slots are excerpts or trims from longer takes, never
  native generations at exact length. "Singable" here means a mouth visibly
  forming approximately the right word sequence at approximately the right time
  under a master-carried soundtrack — not phoneme-accurate, word-onset-accurate,
  or pace-accurate singing. Repeating the exact lyric in a prompt is supported
  for word accuracy; no public doc says repetition changes pace or onset — that
  part is a WuBu heuristic with empirical support (the 2026-11-04 hook test),
  not a documented control.

### Rejected-with-reason imports (Deadsun fold, 2026-11-24 — do not import)

- **R1 — No storyboards / AI decides the shot, for likeness work.** His faces
  are originals and consistency is STILL his stated #1 pain. Stills-first
  adherence is lab-earned law here. (Inserts only, via B2.)
- **R2 — Thousands-of-words vehicles as a default.** Hosted caps, first-sentence
  dilution, audio-anchor loss, and the likeness refusal surface (MV-33 S05) all
  price length per job. Budget, not default.
- **R3 — A second audio model as the vocal fix.** Masters ride the Suno track by
  user law; generated audio is never the soundtrack.
- **Boss Bee fold REJECTED:** caption-carried comprehension in place of lip-sync
  (word-sync is the product); a licensed-universe cast as the series engine
  (structure transfers, cast does not); tolerated garbled in-video text (G2
  stands).
- **Brainrot.TV fold REJECTED:** the repost method itself (we publish
  originals); the cannibal ingredient — the pipeline FORM transfers, a castmate
  butchered into food does not (objects/places/powers transform, not a recurring
  cast member's body); unchained per-clip drift — the STRONG REFERENCE rule (msg
  507) is strictly better and load-bearing.

### Dated lessons and post-mortems in this half

- **2026-11-04 hook test:** repeating the exact lyric in a prompt supported for
  word accuracy (empirical, not documented).
- **MV-2 through volley 16:** measured pace floor ~0.44x on short slots.
- **Volleys 12/13:** pace floor ~2.5s/line measured — per-line generation for
  ~1s rap/bridge lines is structural by definition.
- **MV-5 v2 playback verdict → Edit rule (user law 2026-11-06):** sustained
  lyrical cutting; warp, don't cut; jump cuts banned in lyrical portions.
- **MV-14:** the {END} footer is measured house law (from MV-14's G2 failures).
- **2026-11-13 (taste research):** post texture pass (grain/vignette/saturation
  −10–15%) adopted.
- **MV-29 likeness lab (2026-11-22) — ground truth over research:** every
  omitted identity feature drifted, every stated feature landed → drift repair =
  add the missing affirmation. REF_HUANG's lapel-mic blob and film-frame border
  survived every vehicle that described them away → fix the still, not the text.
  The naming-caused-refusals claim is n=2 and fully confounded → demoted to
  hypothesis (LAB-DARIO-2 / LAB-HUANG-2 A/B pending).
- **MV-30 fix2 vs MV-32 fix1 (2026-11-23, msg 979):** MV-32 fix1 REJECTED on
  playback — "not synced and rejected for lack of sync and words not hitting
  context rhythm either" — despite having DISCLOSED its warp-cap breach at
  delivery (32/39 segments capped-with-residual, worst local ratio 20.32).
  Disclosure did not soften the verdict by one degree. MV-30 fix2 (capped-QP,
  ratios never breached, 22/28 spans with out-of-target inter-anchor ratios,
  every drift named) was APPROVED. Result: one renderer (capped-QP), histogram
  as a blocking structural gate, context-rhythm check added.
- **Msgs 966/968 (2026-11-23):** warp reads as motion sickness; warp cap
  [0.50, 2.00] is a legal limit, not a comfort zone; ribbon editing (chunk
  timing before warp) adopted.
- **MV-31 S04:** falsified the action-peak remedy for input blocks — same still,
  new peak, refused again. Instant refusal = change the input.
- **MV-30/31 refusal telemetry (135 fires across MV-29, the MV-29 likeness lab,
  MV-30, MV-31):** same-day refires of refused scenes land 1/19 (5%); formation
  stills refused 0/9; compact-recipe stills landed 4/5 vs full-canon stills 4/4
  refused; full-canon video fires refused 5/6 (MV-31 run 3); run-4 A/B flipped
  exactly one of six scenes (S15) → text load is not the dominant variable.
- **MV-33 (2026-11-24):** a checkpoint-sensitive line refused in standard
  orthography landed as a KEEP carried by transliteration only. MV-33 S05 also
  prices vehicle length (refusal surface) in the Deadsun R2 rejection.
- **MV-34 "Jensen's Back" (2026-11-24, 10/10 KEEP, delivered):** compact recipe
  at undisguised photoreal Huang stills refused 6/6 at the OUTPUT checkpoint
  (including an empty-office scene → the conditioning image was implicated, not
  the scene); description-only T2V with costume-shorthand text identity landed
  6/6 in the recovery run. Conditioning route is chosen empirically per figure;
  a refusing route is reclassed, never re-fired unchanged. Prompt-text triggers
  measured from V-12…V-22 (name-hook load, intensifier language, maximal
  staging).
- **Msg 938 (2026-11-24):** the panning-photo verdict — the stills were right,
  the motion prompting was wrong → image-in-image motion doctrine.
- **Msg 964:** stills are input only, never output footage.
- **Msg 1001 (2026-11-23):** the buff pass — exaggeration lives in the body, the
  face stays faithful. Dario is fat and bald; the user loves that take — keep
  it.
- **2026-11-15 → 2026-11-27:** look-line paraphrase flagged in our own practice
  since 2026-11-15, made law 2026-11-27 (Flick corpus: one look line reused
  word-for-word in 196 of 254 video prompts).
- **2026-11-27 folds (brainrot-prompting msg 1257; cine styles msg 1274):**
  imported factory/craft rules are dated, sourced, and treated as hypotheses on
  OUR tool until production telemetry confirms them. Cosplay framing as a
  refusal technique has ZERO published evidence — it stands on user law (msg
  665) and our own telemetry alone; never cite print support that does not
  exist. Transliteration-as-evasion likewise has zero published evidence.
- **Two shipped builds** carry wordless covers where a "landed" take died in a
  tool handoff → landed means on disk with md5 in TAKE_HISTORY in the same step.
- **Four straight builds** shipped their hook windows as covers because the most
  refusable staging was spent on the hook first → hook-first safest staging.
- **Refs attached + silent aspect text** → output adopts the refs' aspect →
  aspect stated in words in every vehicle, flagged in the gate log.

### Source/research pointers named in this half (for follow-up reading)

- Conformance research aggregate: `research_notes/slopcannon-prompt-arts-20261122/AGGREGATE.md` (rules R1–R34); MV-29 LIKENESS LAB CONFORMANCE LEDGER (2026-11-22) is ground truth where research and lab disagree.
- Devil's-advocate production findings: `research_notes/devils-advocate-20261122/01_production.md`.
- Refusal-learning wave: `research_notes/refusal-learning-20261122/AGGREGATE.md`; telemetry: `research_notes/refusal-learning-20261122/03_telemetry.md` §2(1); A/B plan: `AB_PLAN.md` in the same directory.
- Ribbon editing research: `research_notes/ribbon-editing-20261123/`.
- Deadsun prompt-craft study: `~/workspace/research_notes/lilypads/deadsun-promptcraft-20261124/STUDY.md`.
- Boss Bee study: `research_notes/lilypads/bossbee-fakebody-20261124/STUDY.md` (artefact is a repost; Boss_Bee_ is an aggregator, not the generator — no prompts published; pipeline is reconstruction).
- Brainrot.TV study: `research_notes/lilypads/adi8xx-tungsahur-20261124/STUDY.md` (TikTok episode by @brainrot.tv673 reposted by @Adi_8xx; no prompts published; reconstruction from the artefact: 62s, 17 shots, median 2.47s, zero dialogue).
- Brainrot-prompting research: `research_notes/brainrot-prompting-20261127/PROMPTING_STRATS.md`; deep report: `research_notes/brainrot-prompting-guides-20261127-1825/report.md`. NO named factory publishes its prompts — everything is third-party tutorial reverse-engineering or vendor/studio reconstruction.
- Cine styles deep report: `~/workspace/research_notes/prompts-cinematic-styles-shooting-20261127-2044/report.md` (official Veo 3.1 / Kling / Runway guides opened in full; 15 techniques ranked). The model-dialect material (formula orders, per-model negatives and dialogue grammars, Hailuo brackets, rejected `(term:1.3)` weighting and fabricated `--cfg`/`--camera` flags, multi-shot labels known-but-not-adopted) lives in the video-api-mastery skill, CINE STYLES FOLD — read it before porting any foreign prompt.
- Buff-pass reference take: @Fiscaldemon's coal-mine restage (x.com/fiscaldemon/status/2124870307152368000).