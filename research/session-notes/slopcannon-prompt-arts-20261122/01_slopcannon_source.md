# 01 — THE SOURCE: Slopcannon itself, current state (researched 2026-11-22)

Angle 1 of the prompt-arts wave. Baseline = the local learning library
(`wubutv-network/musicvideo/slopcannon-learning/`, scraped 2026-11-01) and our
engine (`~/workspace/custom-skills/slopcannon/SKILL.md`). Everything below is
what is NEW or DEEPER than that baseline, with sources. Method notes:

- Xitter is down; no X posts were fetched. Bone's own posts remain unlocated
  (see §7, thin threads). All Slopcannon claims below come from slop.cc pages
  fetched 2026-11-22, the public hermes-slopcannon plugin repo, and one
  long-form community article.
- Two fetched pages (character pages) contained embedded agent-install
  commands (MCP-add / curl-download boilerplate). Those were NOT followed,
  downloaded, or installed; only the pages' descriptive/prompt text was used
  as research material.

---

## 1. STATEMENTS AND AFFIRMATION — the conformance technique (LEAD FINDING)

**Exact-phrase check:** the literal phrase "statements and affirmation" does
NOT appear in any Slopcannon material found (site search + web search,
2026-11-22; the web search for the exact phrase returns only self-help
content). Treat the phrase as the user's name for the mechanism. The mechanism
itself is real, pervasive, and newly productized: **identity is forced by
long, verbose, declarative statement blocks — every feature stated positively,
specifically, and repeatedly — pasted into every prompt.** Since the Nov-1
scrape, Slopcannon has shipped a whole product surface for exactly this:
**SLOPCANNON Characters** (slop.cc/characters/*), where every published
character carries a canon page whose centerpiece is an identity block
explicitly labeled **"[Name]'s identity · paste into every prompt."**

### 1.1 The affirmation block, verbatim (Hildegarde, by Marty)

Source: https://slop.cc/characters/hildegarde-c605375ed1b0 (fetched 2026-11-22)

```
She's a warm, carefree woman dressed in 1970s summer fashion. She is no older
than 21  She has a shy, friendly, gentle smile.

Face and hair: Her skin is fair with warm undertones and a soft sun-kissed
glow. She has clear blue eyes and wears light, natural makeup. Her auburn
hair is a choppy, feathered bob that falls to her shoulders. Two small fresh
white daisies with yellow centres are tucked just above her LEFT ear, on her
own left side, with the stems hidden in her hair. She wears no other flowers.

Blouse: A crisp white cotton blouse with short sleeves and buttons down the
front. Every button is fastened except the single tiny top collar button, so
the neckline closes high and neat. The collar points lie flat and there is no
open V. It's loosely tucked in.

Skirt and belt: A lightweight A-line cotton skirt in vivid, saturated royal
blue. It's not navy or sky blue. The hem sits about 4 inches above the knee.
At the waist is a thin tan leather belt with a simple rectangular brass-toned
buckle.

Socks and shoes: White ribbed crew socks with red and dark stripes near the
top. Cream-white canvas high-top sneakers.

Jewellery: Small gold stud earrings only.

Overall feel: Photorealistic, warm golden 1970s light with gentle film grain.
She looks sweet, playful and a little dreamy, like someone who dances alone
in her living room every night.
```

### 1.2 The mechanics — how the affirmation is built

Reading across Hildegarde, Chinese Bone, Six Fingers Phil, Peptide Pete,
DJ Fentanyl, Becky, and NB (Nikita Boar), the block has a stable grammar:

1. **Labeled feature paragraphs.** The identity is decomposed into headed
   sections — Face and hair / Blouse / Skirt and belt / Socks and shoes /
   Jewellery / Overall feel — each a run of plain declarative present-tense
   statements. Nothing is left as a bare adjective list; every trait is a
   full sentence about what IS there.
2. **Counts, sides, and measurements are stated, not implied.** "exactly two
   small fresh white daisies," "above her own LEFT ear only," "the hem sits
   about 4 inches above the knee," "every button fastened except the single
   tiny top collar button." Conformance failures the model typically commits
   (wrong count, wrong side, wrong shade) are pre-answered in the statement.
3. **Positive statement with an embedded contrast, not a prohibition list.**
   "A lightweight A-line cotton skirt in vivid, saturated royal blue. It's
   not navy or sky blue." The near-miss alternatives are named inside the
   affirmation so the model can steer away from the specific wrong answer —
   different from a generic negative prompt (and the wiki's negative-prompts
   guide, §5.1, explicitly prefers positive targets over prohibitions).
4. **A paired KEEP / AVOID canon section sits above the block.** Hildegarde's
   page states the same identity a second time as KEEP statements ("KEEP
   exactly two small fresh white daisies with yellow centers tucked above her
   own LEFT ear only, stems hidden; no other flowers. KEEP her signature
   outfit across all angles: …") and AVOID statements ("AVOID navy, sky-blue,
   or muted blue skirts; avoid extra jewelry, hats, glasses, additional
   flowers… AVOID changing her hair length, auburn color, blue eyes, left-side
   daisy placement, facial proportions, or the 1970s photorealistic visual
   medium."). NB's page runs the same pattern as a long bulleted KEEP/AVOID
   list ("Preserve NB's exact facial identity, eyes, snout, ears, hair, skin
   or fur texture, body proportions… No generic pig or boar substitutions
   that lose NB's individual identity."). Source:
   https://slop.cc/characters/nb-nikita-boar-30b6815a548c
5. **The same identity is stated three times on one page** — once as the
   KEEP/AVOID canon, once as the paste-in identity block, and once again as
   the character wiki's "Visual identity" section (identical text). Then the
   block is pasted into EVERY prompt ("paste into every prompt" is the
   product's own instruction). Repetition is layered: within the block
   (feature stated, then restated with its near-miss excluded), across the
   page (3×), and across the production (every scene).
6. **Signature anomalies are affirmed, never apologized for.** Six Fingers
   Phil's block: "Both hands have SIX fingers each, always held up proudly,"
   with KEEP "Always SIX fingers on each hand, clearly visible… Photoreal,
   never cartoon." A trait a model would normally "correct" is stated as a
   positive, repeated fact. Source:
   https://slop.cc/characters/six-fingers-phil-36cf87de6265
7. **Medium and world are affirmed as part of identity.** "Photorealistic
   live-action imagery with warm golden 1970s summer light and gentle film
   grain" is a KEEP line, and the block closes with an "Overall feel"
   paragraph — the look is identity, not a separate style note. Chinese
   Bone's block ends the outfit inventory with a habitual prop: "Often holds
   a metal grill spatula." Source:
   https://slop.cc/characters/chinese-bone-b6b8d48b5a2f
8. **The canon is version-locked.** Each character carries an ID and version
   (e.g. "Identity, SC-5ED1B0, Continuity, Version 1 locked, References, 4"),
   a designated primary reference ("The reference every scene is checked
   against"), and a lookbook of 4–6 published references. "Opening Cannon
   pins this published identity and reference set."

### 1.3 The same doctrine inside the official agent skill

The bundled skill (§2) states the affirmation rules as production law:

- "Re-establish the exact cast and identity locks inside each independently
  generated scene." / "Keep `project.treatment` … to visual world, style,
  character identity locks, and story arc only: it is compiled into every
  scene's video prompt."
- Positive-description rule for bodies: 'Describe the body positively ("one
  smooth seamless egg-shaped body with only two arms and two legs");
  writing "no tail" makes tails more likely.' The 12-principles guide says
  the same: 'describe bodies positively ("two short arms and two short
  legs"), since naming an absent part tends to add it.'
- Ensembles: "For ensembles without a reference, describe variation rules so
  the provider does not clone the lead." (direction.md: "describe variation
  rules so the provider does not clone the lead" — affirm the differences or
  the model duplicates the hero.)

### 1.4 Community proof at scale: the Claudia spec

Claudia (anabology's open character, the face of slopcore) is kept
recognizable across ~50 strangers' films by a strict written spec, reported
in the Nov-20 Substack teardown: "glossy black blunt bob to the jaw, heavy
bangs, one clay-orange streak (`#D97757`), a small flat eight-pointed star
clip, a thin headset mic in most looks, light freckles, blue-grey eyes.
Always 'a grown woman in her late twenties,' with the word 'young' banned.
The rule fits in ten words: 'Her clothes change with every world; her head
never does.'" Note the same grammar as §1.2: exact color as a hex value, one
banned word named explicitly, and a single invariant (the head) affirmed
while everything else is licensed to vary.
Source: https://limitededitionjonathan.substack.com/p/the-most-honest-art-in-ai-right-now

### 1.5 How this beats / extends our skill

Our engine already restates identity locks in every prompt (learned the same
lesson), but our locks are compact macro expansions. The Slopcannon canon
form is LONGER and differently shaped:

- Ours: identity macro, stated once per vehicle, plus a prohibition footer.
  Theirs: labeled per-feature paragraphs, counts/sides/measurements stated,
  near-miss alternatives named inside the affirmation ("not navy or sky
  blue"), a separate KEEP/AVOID canon list, and the medium itself affirmed
  as identity.
- Our {END} footer is pure prohibition ("No text, letters or logos…"). Their
  doctrine (and their negative-prompts guide) says prohibitions alone leave
  the scene unspecified — pair every ban with the positive statement of what
  IS there.
- We have no equivalent of "the word 'young' is banned" — a named lexical
  exclusion for a single drift-causing word per character.
- We do check takes against references, but we do not designate one PRIMARY
  reference as "the reference every scene is checked against" in the canon
  text itself.

---

## 2. THE PUBLISHED AGENT SKILL — FOUND (closes the Nov-1 open item)

The Nov-1 library left an open item: "fetch the published Slopcannon agent
skill / direction.md." It is now publicly readable, verbatim, inside
vincitamore's hermes-slopcannon plugin (created 2026-11-02, 59 commits, MIT):
the plugin bundles `skills/slopcannon-music-video/`, and its SOURCE file
reads: `source: bonejohnson8/slopcannon@ec8cc53f7bcfbb12d561e56ab57a4b86add7e5d0
skills/slopcannon-music-video (verbatim; regenerate, never hand-edit)`.
(Bone's own repo, github.com/bonejohnson8/slopcannon, is not public — the URL
404s; the plugin's verbatim copy is the accessible artifact.)
Sources: https://github.com/vincitamore/hermes-slopcannon and
…/blob/main/skills/slopcannon-music-video/SKILL.md (+ references/direction.md,
references/timed-plan.md).

### 2.1 The real scene-text format (H3 control spans)

A finished scene's `beat` is self-contained prose with timed dialogue spans:

```
[Shot 1] LEAD (toward camera; static) and FRIEND (3/4 left, facing LEAD;
static) stand in a hallway. At 00:00.000, LEAD (S1) sings,
<d>[English]We carry the morning home.</d> FRIEND listens and FRIEND's mouth
remains closed for the full line. At 00:04.200, track toward the doorway.
```

- Local timestamps only (`localMs = absoluteWordOnsetMs − scene.startMs`),
  millisecond-exact (`At 00:02.180, LEAD (S1) sings, <d>[English]Exact lawful
  lyric.</d>`); spoken lines use `says` instead of `sings`.
- The underlying video model is named in the skill description: "MiniMax
  Hailuo 3/H3 video" — the `<d>` spans are H3 dialogue annotations.
- A validator (`validate-timed-plan.mjs --require-h3-vocals`) REFUSES any
  visible sing/rap/whisper/lip-sync verb in a scene with no `<d>` span —
  "including background action such as 'guests whisper'." Off-screen speakers
  get NO span; instead: "From 00:01.620 to 00:05.120 an off-screen voice
  speaks; KAYLEIGH's mouth stays closed during it."
- The silent-mouth rule must use validator-recognized phrasings: "mouth
  remains closed", "mouths stay closed", "closed-mouth", "remains silent",
  "stays vocally silent" — "with mouth closed" is NOT recognized. (A
  machine-checked phrase list for the closed-mouth rule — we use the
  phrasing but never lint it.)
- Plan constraints: scenes 5,000–15,000 ms; ≤9 cast names/scene; ≤4,000
  chars/beat (2,000 in workspace); ≤512 scenes; boundaries never through an
  intelligible word or sustained syllable; rapid 1–3 s edit ideas live as
  internal `[Shot N]` shots inside a valid scene, never as scenes.
- Lyrics are never paraphrased for a visible performer: "Do not paraphrase a
  line that the visible performer must mouth." (Slopbot's Nov-1 answers said
  the compiler supplies timed words and lyrics are never copied into the
  prompt; the skill refines this — the exact line lives in the `<d>` span.)

### 2.2 Prose order beats timestamps (measured, new emphasis)

direction.md, Vocal control: "The model follows the order of the shot prose
over the onset: a shot written 'the whale breaches, then LEAD sings' with the
line at 00:00.300 plays the line over the whale and the mouth over silence.
Put entrances, set pieces, time-lapses, reveals and camera pull-backs before
the first word or after the last, and move the line later in the scene rather
than stacking an event on it. Name the order in the shot: 'LEAD speaks to
camera. After the last word, the camera pulls back.'"

Our skill already orders action before/after the window; the new, sharper
claim is that prose order OUTRANKS the numeric onset when they conflict, and
the fix is to MOVE THE LINE LATER in the prose — not to restate the timestamp
harder.

### 2.3 The model lip-syncs to the whole scene chunk — loudness steals the mouth, twice over

direction.md: "The model lip-syncs to the whole scene chunk, not to an
isolated vocal… A splash mixed louder than the line under its first words
drove the mouth from the splash, and it was the only scene of six that lost
sync once the picture was fixed." And the described-event twin: "the model
generates audio for described events, even behind a singer who stays in
close-up (a phone bursting out of a lake), and the mouth then follows that
generated sound rather than the vocal; in the measured take it stayed closed
through the two words where the model's own sound replaced the line."

Our skill bans loud described events on the window as staging hygiene (file
08 downgraded Slopcannon's claim to hygiene because our tool takes no audio).
The skill text confirms the mechanism is measured on their side, and — for
our prompt-only tool — the described-event half transfers fully: a loud event
DESCRIBED in the prompt generates competing sound/mouth behavior even with
the singer held in close-up.

### 2.4 Orientation/motion vectors — exact syntax rules

- Round brackets after the name, always: `LEAD (profile, facing frame-left;
  walks right to left, easy pace)`. "Use round brackets. Square brackets in
  scene text are read as reference names and fail cast resolution."
- Facing and travel must agree ("Movement goes forward in the direction
  faced"); a deliberate backward step is written as one ("backs away from
  the door, still facing it").
- Camera-relative traps named verbatim: for subjects advancing on a frontal
  lens write `"backward-tracking camera"`; writing `"frontal tracking"`
  without "backward" "makes the camera dolly forward while characters face
  the lens, creating a backward-walking / moonwalk effect." For forward
  tracking behind advancing characters: `"seen from behind, backs to
  camera"` (else front-facing portraits walk backward).
- Default gaze: subjects "look at each other or their path rather than the
  lens unless the shot calls for a look to camera" — a vocal performance
  window IS that call.
- Mascot/plush rule: keep the camera in front of a front-only-referenced
  non-human character; orbits, back views, and props hiding the body
  "produce tails, extra faces and duplicates."

Our skill has the facing+motion parenthesis and the backs-to-camera line;
it does NOT have the backward-tracking/frontal-tracking trap pair, the
square-bracket warning, or the mascot front-camera rule as named law.

### 2.5 One individual per reference image — hard rule

"Each `character_reference` image must depict one recurring individual.
Never upload a multi-character lineup or grid sheet and index individuals by
position ('soldier 3', 'top-left figure'): the video model binds each
reference slot as a single subject and will spawn extra figures mid-shot or
morph proportions when another character enters." Also new: `kind:
"product"` references (food/products/places) "may be cut, sliced, held,
plated or seen from any angle while keeping its ingredients, colours,
textures and style. The character check judges it on identity, not shape."

Our bank rules say one or two clear photos per person; we do not state the
one-individual-per-image / no-grid-sheet rule or its failure mode.

### 2.6 First-scene gate, storyboard vs chain, and machine take-checking

- Spend flow: quote → approve exact figure → "Submit one scene first. Ask
  the user to review identity, motion, vocal ownership, and audio-driven
  mouth timing on that delivered take before submitting any further scene."
  (Our chorus-hook test is the same instinct aimed at the hook scene; theirs
  is scene 1, reviewed for vocal ownership + mouth timing specifically, and
  the CLI binds the review to the first artifact's SHA-256.)
- Hermes plugin adds two continuity modes we should note: **Storyboard**
  (default — one approved keyframe per scene, all scenes render in parallel
  with their keyframe as "set picture") and **Chain** (`"continuity":
  "chain"` — scenes render one at a time, each starting from the last frame
  of the scene before, each gated on keep/reroll). Our last-frame chaining
  matches Chain; Storyboard mode is the parallel alternative when exact
  hand-offs are not needed.
- Take QC is partly mechanized on their side: `video check --scene <id>`
  (MCP `slopcannon_check_take`) "has a vision model watch the take next to
  the cast's reference pictures and names defects with the second they
  appear at: an extra tail, face or limb, a duplicate, a changed shape, or a
  mouth moving in a voice-over shot… Use it on every take, then look yourself
  at any back or side view; a failing check is shown to the user, never
  rerolled without approval."
- Review ORDER is fixed (direction.md): 1) correct singer + line timing
  (frames across the window, not a still), 2) identity/anatomy, 3) story
  beat/emotional performance, 4) continuity into adjacent scenes, 5) camera
  polish/background. "Do not approve a beautiful take with the wrong
  vocalist unless the user explicitly chooses visual quality over lyric
  accuracy."
- Retry discipline: a confirmed failed member is retried under its original
  film identity with its predecessor retained; "a changed cast or pictures is
  a new revision" (not a retry). Idempotency keys are preserved across
  interruptions; accepted jobs are resumed, never resubmitted.
- Mouth sync vs soundtrack sync are separate gates, and global frame-grid
  quantization: "Arbitrary millisecond boundaries are quantized once onto
  the global output frame grid, within half a frame; never round each scene
  independently and accumulate the error." (Our frame-exact segment rule
  learned this per-project on MV-2 v5; theirs states it as a general law.)

---

## 3. NEW WIKI — the November 8, 2026 additions

The wiki grew from 134 guides / 391 terms (2026-11-01) to **154 guides / 411
terms** (2026-11-22). Most core guides are unchanged (FAQ verified identical
in substance; character-consistency and prompting guides still dated
2026-09-30). The prompt-relevant additions are dated **November 8, 2026**:

### 3.1 "Staging dialogue for AI lip-sync in animation" (NEW)

Source: https://slop.cc/wiki/dialogue-lip-sync-for-animation

- "Give each generated shot one line by default, at most two lines from two
  speakers… A line's window runs from its first word to its last; for that
  window the speaker faces the camera or turns three-quarter, at medium
  close-up or closer, mouth unobstructed."
- **A working budget we do not have:** "aim for at most about 40 words and 6
  lines a minute, with at least 35 percent of the runtime silent. Never let
  a line describe what the picture shows."
- **Mouth-exposure ratio:** "Show the speaker's moving mouth for about half
  the spoken seconds and give the rest to reactions and hands." (TV anime
  hides mouths behind hands/turned heads; Liz and the Blue Bird lets the
  listener's body carry conversations.)
- After each line, write the closure: "'His lips close the moment the line
  ends.'" End each line "with ordinary punctuation and no ellipses."
- Off-screen marking in prose: '"says in an off-screen voiceover" marks that
  voice'; the reply can play over the listener as an L-cut with the
  listener's mouth closed; for two speakers "make a single of each over the
  same window and cut between them."
- "In our own takes, the model followed the order of the prose more closely
  than the timestamps" — the wiki states §2.2's finding in its own voice.
- Worked example (Gen/Mako noodle-cart) shows the full form: per-shot
  singles, `(S1)`/`(S2)` tags, voice descriptions ("a gruff older male
  voice"), `<d>` spans, lip-close sentences, and the loud event (pot boil-
  over hiss) placed at 00:07.500, after the last word.
- Its sources cite the MiniMax H3 prompt guide — public confirmation of the
  H3 backend.

Diff vs ours: our spoken-load caps (16–20 words/10 s, Camp B) govern episode
dialogue; for MV singing vehicles we have no words-per-minute budget, no
≥35%-silent rule, and no ~50% mouth-exposure target for coverage planning.

### 3.2 "The 12 principles of animation, and how to prompt them" (NEW, Nov 8)

Source: https://slop.cc/wiki/twelve-principles-of-animation

- One prompt line per principle, each a visible event: anticipation —
  "crouches low and pulls her fist back for one second"; follow-through —
  "her scarf swings forward and settles after she stops"; squash — "his soft
  body flattens wide for an instant, then springs back"; timing —
  timestamps ("at 00:02.400 she lands").
- What models skip unasked: "Anticipation, follow-through, secondary action
  and timing appear when written and are often skipped when not. Give the
  anticipation its own clause and time, name the loose part that follows
  through, and allow one secondary action per shot."
- Hard limits: "Solid drawing breaks in rotation, so keep orbits under about
  45 degrees"; squash/stretch rarely produced — "put squash on soft bodies
  and exaggerate through pose and cutting"; "'on twos'" does not change
  frame rate. Worked example gives every beat its own clause AND time, and
  ends on a held pose ("plants both hands on the hips and holds completely
  still while the puddle ripples").

Diff vs ours: our vehicles name exit motion and one motivated move, but we
do not write anticipation/follow-through clauses with their own time
budgets, nor cap orbits at ~45° for front-only references.

### 3.3 Also new on the shelves (inventoried, not read in full)

An anime cluster (anime fight choreography, e-konte storyboards, ma/holds,
pillow shots, shot language in anime, style shifts, sports anime), plus
Inside-the-Cannon additions: **The Anime Cannon** (typed idea → voiced,
scored, lip-synced anime episode, staged approvals), **The Ad Cannon**
(audio-first ads/PSAs: cast voices, timed cut list becomes scenes), and the
Characters system (§1). SlopTV (tv.slop.cc) runs community films 24/7.

---

## 4. PREVIOUSLY INDEX-ONLY GUIDES, NOW READ IN FULL (all dated 2026-09-30)

### 4.1 Negative prompts — https://slop.cc/wiki/negative-prompts

- "Start by describing the desired image positively, then use supported
  exclusion controls for a specific observed problem." Replacement examples:
  not "no camera shake" but "a fixed viewpoint with a level horizon"; not
  "no busy background" but "a plain studio wall."
- "A negative field in one image workflow does not imply support in its
  video workflow. Writing a heading called negative prompt inside an
  ordinary text box does not necessarily create a separate control."
- Exclusions are tested against a baseline with everything else held
  constant; "a longer list is [not] stronger." "Negative prompts are not
  repairs for every failure. If hands merge during a complex exchange,
  simplify the handoff or split it across shots."

Diff vs ours: our stability block is already positive-phrased, but our {END}
footer is a standing universal prohibition list — exactly the "universal
list of defects" this guide warns against; theirs is failure-specific.

### 4.2 Camera movement prompts — https://slop.cc/wiki/camera-movement-prompts

- "Useful direction combines a familiar movement term with observable
  behavior… Name what should become visible. Movement that has an endpoint
  is easier to judge."
- Distinguish camera travel from subject movement explicitly ("state whether
  the camera travels beside the rider, follows behind, or waits as the rider
  passes. Specify what should stay stable in the frame").
- Worked example: "The camera trucks slowly right past the near edge of a
  wooden cabinet, revealing a small green radio on the workbench behind it…
  End with the radio clearly visible near the center." Common mistake:
  "Mistaking subject growth or background warping for successful camera
  travel" — a named QC check we do not run.

### 4.3 Takes and rerolls — https://slop.cc/wiki/takes-and-rerolls

- Reroll prompt form, verbatim example: "Scene 7 missed: the singer turns
  away from the camera. Reshoot it with her facing the lens through the
  whole line, keep the same references and light, and keep the old take so I
  can compare." Structure: what failed + what must change + what must stay.
- "Watch the whole cut before rerolling anything. A scene that looks weak
  alone often works between its neighbours… reshoot those scenes together so
  you can compare the new takes side by side." (Batch the reroll list from a
  full-cut watch — our loop rerolls per-volley from per-take QC.)
- New operational fact: unchosen takes are deleted 7 days after another take
  is chosen; takes of a finished project 28 days after last activity (90
  days with no film), after notice. (Product-side; does not transfer to our
  keep-everything archive, but explains their "choose promptly" pressure.)
- Moderation refusals: "its direction can be cleaned up and rerolled while
  keeping the scene's creative intent" — sanitize-and-reroll is the
  sanctioned path (matches our restage law's spirit).

### 4.4 The Producer — https://slop.cc/wiki/the-producer

- The Producer is project-aware (song, timing, references, treatment, plan,
  takes) and works in set language: "'Make the second chorus feel colder' or
  'give the drummer more of close-ups' are useful instructions."
- "The Producer works best in short turns" — one enormous prompt is a named
  common mistake; plans/edits/references arrive as proposals, and nothing
  spends until the exact total is reviewed.
- The Producer's model is per-project selectable and every reply names the
  model that wrote it (backup model answers if the chosen one cannot).

---

## 5. PRODUCT / ECOSYSTEM STATE (Nov 2026)

- **Homepage/FAQ:** FAQ content verified 2026-11-22 — same 19 questions, same
  credit math (8 credits/finished second at Quality 2K, ~$13.33/min). Credit
  packs on the homepage: 360 credits $10 (~45 s), 1,080 credits $30.
  Sources: https://slop.cc/ , https://slop.cc/faq
- **Sloptoberfest / The Sloppies:** first contest closed Nov 1; winners
  announced live Nov 9; $51,896.80 total value ($39,100 USDC on Solana +
  960 Slopcannon minutes); Golden Cannon $25,000 funded by Marc Andreessen;
  judged by "Slopcannon's founder and the Bone Zone Slop Council." Contest
  rule with prompt-arts relevance: "All film creation and editing must take
  place entirely inside Slopcannon or through the Slopcannon MCP" — the
  winning films are pure-cannon artifacts, so their craft is cannon craft.
  (Winner names are in our people index already: Golden Cannon jtevesobs,
  Best in Show Emily Youcis, Best Cinematography ViceLitty, CAN'T BELIEVE
  IT'S SLOP! pixhell.) Source: https://sloptoberfest.slop.cc/
- **Storage economics (new in the skill):** 35 GiB project storage per
  account; at the limit, quotes/renders/uploads are refused
  (413 STORAGE_LIMIT_EXCEEDED); agents must never delete to make room.
  Product-only; does not transfer.

---

## 6. COMMUNITY PRACTICE — how winning films actually prompt

- **Telosapien's Claudia film (4:30):** "I provided the song, a single image
  of Claudia, and each scene was generated from a prompt in Slopcannon (35
  of them)." One reference image + 35 scene prompts for a full film — the
  reference-count minimalism matches §2.5's one-individual rule.
- **Anabology's reject ratios (slopcore side, Seedance — adjacent, not
  cannon):** Escape Velocity: 636 Midjourney images from 188 prompts, 130
  used; 91 video submissions. The Cake Is Not a Lie: 1,064 images, 249
  takes, 74 kept — and a published 33-second reel of seven rejected takes,
  "each labeled with what broke and what replaced it." Practice volume
  dwarfs what ships; rejects are labeled by failure, not just discarded.
- **Anabology's lip-sync verification script:** each clip gets the still
  frame + the exact vocal slice; a script "compares the soundtrack that
  comes back against the real vocal, finds where the mouth drifts off-beat,
  and cuts the edit right there. About 86% of sung seconds were verified in
  sync." Cutting AT measured drift points — an edit-side discipline our
  swing method approximates with take-side transcription.
- **Sloppywood Studios (community studio):** "Approved stills became shots
  with AI video models, and the singing was checked against the vocal" —
  stills-first approval, then motion, then vocal check. Sources:
  https://sloppywoodstudios.com/films/zeroday/ ,
  https://limitededitionjonathan.substack.com/p/the-most-honest-art-in-ai-right-now

---

## 7. THIN THREADS — marked thin, do not cite as fact

- **Bone's own posts:** still not located. Two web searches (2026-11-01 and
  2026-11-22) found no primary Bone post — no snail post, no prompt
  teardowns in his own words. Everything attributed to Bone above comes from
  slop.cc pages and the verbatim skill copy, not from his posts.
- **The "99% lip-sync" claim:** still unverified. No Slopcannon source states
  a lip-sync accuracy percentage. The only percentage in the wild is
  anabology's ~86% of sung seconds verified in sync (a different, edit-side
  measure, on Seedance).
- **bonejohnson8/slopcannon** (the skill's source repo) is not publicly
  readable (404 on 2026-11-22); the hermes plugin's verbatim copy is the
  evidence chain.
- **docs.slopcannon.dev is a DIFFERENT product** (an AI-slop code-review
  tool for GitHub PRs) — a name collision, not Bone's workstation. Ignore.
- The varg-music-video agent skill and the Reddit "Louder Than Alarms"
  production prompt are slopcore-adjacent (they cite the same scene), not
  Slopcannon sources; not used for the findings above.

---

## 8. RANKED UPGRADES — top 8 to adopt

1. **AFFIRMATION CANON BLOCKS for identity (the user's named technique).**
   Rebuild each recurring character's identity lock in the Characters-canon
   form: labeled per-feature paragraphs of positive declarative statements;
   counts, sides, and measurements stated ("exactly two…", "her own LEFT
   ear"); near-miss alternatives named inside the affirmation ("It's not
   navy or sky blue"); a paired KEEP/AVOID canon list; the medium/look
   affirmed as part of identity; one designated PRIMARY reference named as
   "the reference every scene is checked against"; and a per-character
   banned-word list (Claudia's banned "young"). Pasted in full into every
   vehicle, on top of our existing macro system. (§1)
2. **Prose-order discipline + move-the-line fix.** When a vocal onset
   conflicts with a staged event, prose order wins: rewrite the vehicle so
   the event's prose sits entirely before/after the line, and if the line
   must move, move the LINE later in the prose rather than restating the
   timestamp. Add the direction.md whale test to vehicle review: read the
   prose in order and ask what the mouth would do at each sentence. (§2.2)
3. **Closed-mouth phrase lint + off-screen voice form.** Adopt the
   validator's recognized silent-mouth phrasings as our only allowed forms
   ("mouth remains closed", "mouths stay closed", "remains silent"), add
   the explicit lip-close sentence after every line ("His lips close the
   moment the line ends"), end lines with ordinary punctuation and no
   ellipses, and use the timed off-screen form ("From X to Y an off-screen
   voice speaks; [NAME]'s mouth stays closed during it") / "says in an
   off-screen voiceover" for VO coverage. (§2.1, §3.1)
4. **One-individual-per-reference rule + product-kind references.** Ban
   multi-character lineup/grid sheets as identity refs (state the failure
   mode in the bank rules: the model binds the sheet as one subject and
   spawns/morphs figures); one clear image per individual per scene; treat
   props/places as identity-not-shape references judged on their own
   features. (§2.5)
5. **Orientation/camera trap phrases.** Add to the vehicle template:
   "backward-tracking camera" for frontal-advance shots (never bare
   "frontal tracking" — moonwalk), "seen from behind, backs to camera" for
   forward tracking away, round brackets only for facing/motion (square
   brackets read as reference names in their compiler — for us, keep the
   bracket discipline anyway to avoid ambiguity), facing/travel agreement
   check, and the mascot rule (front-only-referenced non-humans stay in
   front of the camera; no orbits/back views). (§2.4)
6. **Dialogue-density budgets for sung coverage.** For dialogue-style and
   dense sung passages, plan against ~40 words / 6 lines per minute, ≥35%
   of runtime silent, and ~50% mouth-exposure (the rest reactions/hands) —
   as coverage-planning targets alongside our per-10s word caps, so plans
   stop asking models for wall-to-wall mouth time. (§3.1)
7. **Anticipation / follow-through clauses with their own time, orbit cap.**
   In motion/insert vehicles, write anticipation and follow-through as
   separate timed clauses naming the loose part ("her scarf swings forward
   and settles after she stops"), one secondary action max per shot, squash
   only on soft bodies, and keep orbits under ~45° on front-only
   references. (§3.2)
8. **Reroll + review forms.** (a) Reroll briefs in the wiki's three-part
   form — what failed / what must change / what must stay (references,
   light, old take kept for comparison) — and batch reroll decisions from
   a full-cut watch, not only per-take QC. (b) Adopt the fixed review
   order (singer+timing → identity/anatomy → story beat → continuity →
   polish) and the rule that a beautiful take with the wrong vocalist is
   not approvable by default. (c) Add the camera-travel QC check: subject
   growth or background warping is not camera travel. (§4.3, §2.6, §4.2)

*Runner-up (noted, not ranked): global frame-grid quantization as a stated
assembly law (§2.6); Storyboard mode (approved keyframe per scene, parallel
fire) as an alternative to chain mode when exact hand-offs are unneeded
(§2.6); failure-specific exclusions instead of a universal prohibition
footer (§4.1).*
