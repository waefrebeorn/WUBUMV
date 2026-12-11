# AGGREGATE — Prompt-Arts + Reference-Adherence: the adopted rule set

Aggregated 2026-11-22 from five research files:

- `01_slopcannon_source.md` (Slopcannon itself: canon blocks, bundled skill, Nov-8 wiki) — cited as **PA-1**
- `02_scene_winners.md` (scene winners: anabology canon, AirBudd Dwyer house system, Dead Sun) — cited as **PA-2**
- `03_likeness_exaggeration.md` (likeness blocks, exaggeration dialects, checkpoint verdict) — cited as **PA-3**
- `reference-adherence/01_pipelines_and_sheets.md` (stills-first pipelines, sheets, harvesting) — cited as **RA-1**
- `reference-adherence/02_knobs_and_failures.md` (conditioning knobs, text×image division, rescue routes) — cited as **RA-2**

Ground truth, in force over every claim below: the MV-29 LIKENESS LAB
CONFORMANCE LEDGER (2026-11-22) and the user's standing law (msgs
851/852 conformance, 856 race/nationality, 858 exaggeration, 861
stills-first, 863 harvesting, 864 panel sheets). Each rule carries a
lab verdict: **CONFIRMS** (lab evidence supports it), **QUALIFIES**
(lab evidence narrows or conditions it), **GROUND TRUTH** (the rule
*is* lab evidence), or **NO LAB DATA** (lab silent; adopted on
research + user law alone).

---

## A. Identity text — the affirmation canon

**R1 — Every recurring character carries ONE frozen affirmation canon
block, pasted verbatim into every vehicle.** Structure, in fixed
internal order: medium/style → age + ethnicity/origin + skin →
face structure → hair shape → signature detail *and its location* →
accessory → wardrobe top-to-bottom with materials, cuts, lengths,
colours → footwear → signature prop. Inside the block: labeled
per-feature paragraphs of positive declarative statements; counts,
sides and measurements stated ("exactly two…", "her own LEFT ear",
"about 4 inches above the knee"); near-miss alternatives named
inside the affirmation ("It's not navy or sky blue"); signature
anomalies affirmed, never apologized for; the medium/look affirmed
as part of identity. The block is version-locked: never paraphrased,
never split, never dropped "because the feature is invisible in
this shot" — it rides into hand close-ups and crowd shots alike.
Sources: PA-1 §1, PA-2 §§4a/5. **Lab: CONFIRMS** — ledger finding 2
is the negative proof: every feature the terse shipped macro omitted
drifted; every feature it stated landed.

**R2 — NAMING PROHIBITION (real public figures). The proper name
never appears as a visual identity claim in a prompt.** Affirmation
blocks carry the description; the name lives only (a) inside sung
lyric lines, where the song puts it, and (b) in project paperwork.
Never open a vehicle with "a cosplay portrayal of [Name]" or any
named-likeness claim, and never use "looks like [Name]" hedges —
a name inside a hedge is still a name in the text. The generic
television-show frame ("for an amazing television show") is kept
as *staging*, not wording: it shapes what the output looks like,
it is not a filter pass and is never relied on as one. For
*original fictional* characters, a name heading on the canon block
is fine — the prohibition is about real people's names.
Sources: lab finding 1 (ground truth); PA-3 §2 R2 confirms the
mechanism independently (names trip the text checkpoint even when
the picture is fine). **Lab: GROUND TRUTH.**

**R3 — Description completeness: race/ethnicity AND nationality are
stated, verbosely, with their visible-feature decomposition.** The
frozen block states origin/ethnicity as a fact with context (e.g.
"Taiwanese-American, ethnically Taiwanese of Han Chinese heritage")
AND decomposes it into what the model can draw (skin tone, hair,
eye shape, bone structure, build). Age is a stated number/range of
a grown adult; the word **"young" is banned** per character, and
every character's canon carries its own banned-word list (words
measured to cause drift). Sources: user msg 856 (law); PA-2 §4a
(ethnicity drift repaired by prepending the descriptor; "young"
banned after teenage-face drift); RA-2 §2.3 (guides decompose
nationality into visible facts; origin word anchors the cluster,
features give the model something drawable). **Lab: QUALIFIES** —
ledger finding 4: the amendment is applied but its conformance
effect is UNTESTED; a bare nationality phrase alone showed no
differential block effect in the lab's sample of two. The rule
stands on user law; its effect is to be measured by the lab resume
recipe, not assumed.

**R4 — A Keep/Avoid affirmation layer rides on top of the canon
block.** Always/never statement pairs ("Outfit, always the same:",
"always SOLID GOLD, never black or silver", "Always photoreal,
never cartoon"); a default-expression rule with explicit exceptions
("deadpan by default; he smiles only when the scene says so");
left/right anchors stated in words (watch LEFT wrist, ring RIGHT
hand) to pre-empt mirror drift; variants declared as NAMED
alternates so a deliberate variation never becomes uncontrolled
drift. Sources: PA-1 §1.2, PA-2 §5. **Lab: NO LAB DATA** (consistent
with finding 2 — the layer is more stated fact, and stated facts
are what landed).

**R5 — Drift is repaired by ADDING the missing affirmative feature
at the head of the canon — never with a negative.** When a feature
drifts, the diagnosis is "the block is silent there"; the fix is a
new positive statement in the block. "Not X" appears nowhere in
either published conformance system. Sources: PA-2 §§4a/8.3.
**Lab: CONFIRMS** — finding 2 states the same law from the failure
side ("the macro's silence is where the drift lived").

**R6 — Identity saturates; pose and mood do not.** The canon is
identity ONLY, stated once per prompt. Pose locks and mood
adjectives pasted into every take froze the performance in the
documented FABLE case (an upright-head lock read as stiffness;
repeated "dry/knowing/deadpan" read as unhappy/menacing). Movement
and feeling are written per-shot as visible actions. Sources:
PA-2 §4b. **Lab: NO LAB DATA.** This qualifies R1: saturation
applies to identity features, not to performance states.

**R7 — Distance-scaled canon: two lengths.** Full block for
close/medium shots. A short form (~25 words) for full-length/wide
shots — the full text makes the model crop into a close-up whatever
the framing says. In a video vehicle with an image reference, the
re-assertion compresses to a 3-feature face triad ("with her black
bob, clay-orange streak and headset microphone"). Sources:
PA-2 §§4a/4b/8.4, RA-1 §2.4. **Lab: NO LAB DATA.**

**R8 — Bookend the vehicle; close likeness vehicles with a numbered
requirements list.** Full canon block up front; a compressed
re-affirmation ("the same woman — [2–3 load-bearing features] —
throughout") as the closing line; then numbered core requirements:
identity kept exactly as referenced throughout, ONE character only
(no twins/doubles), natural anatomy, and the anti-text requirement.
Sources: PA-2 §§3/4b/8.6 (Dead Sun's bookend re-aimed from camera
to identity; FABLE's Core Requirements). **Lab: NO LAB DATA.**

**R9 — Section-review every long vehicle before firing.** Read the
prompt in small sections; unreviewed sections are where failures
hide. This is the QC pair to verbose vehicles: length is the
method, so review is the discipline. Source: PA-2 §3 (Dead Sun).
**Lab: NO LAB DATA.**

---

## B. Stills-first adherence (the image stage carries the face)

**R10 — The pipeline order is law: casting test → locked sheet →
one approved first frame per shot → video animates approved stills
only → a small pilot of test clips before the main run.** Adherence
is won in the stills, never in the video; every documented pipeline
(anabology, Obie Fernandez, Slopcannon's own stills-approval flow)
shares this order. Sources: user msg 861 (law); RA-1 §§1.1/1.2/1.7
+ top rule 1. **Lab: CONFIRMS** — the lab's whole method was
stills-graded, and its decisive findings (2, 3) are still-level.

**R11 — Fix the still, not the text; fix the source, not the
frame.** A defect baked into a conditioning still (a lapel-mic blob,
a film-frame border) survives every vehicle that says otherwise —
text cannot erase it. Regenerate or edit the still before the
volley; correct a plate with an image edit, then re-make everything
downstream of it; never patch video frames. Economics from the
field: a $0.06 still edit fixed crossed eyes that three $3.20 video
takes could not. Sources: lab finding 3 (ground truth); RA-1 §3.2
states the identical rule independently. **Lab: GROUND TRUTH,
independently confirmed.**

**R12 — Modify, don't regenerate: the storyboard frame is an edit
of the approved character into the generated world.** Instruction
form: frame first, sheets after, "Keep this photograph exactly as
it is… Change only the head and face, to match her in the
references" — one change per edit round, under an explicit
KEEP/CHANGE/SCOPE list; the KEEP block is copied forward unchanged
across rounds. Close-ups are edits of their wide frame; last frames
are edits of first frames; crowds are added by edit, not generated
into the plate. If features drift after many edit rounds, restart
from the original photo, not the latest result. Sources: RA-1
§§3.1/3.3/3.4/3.5. **Lab: NO LAB DATA** (the lab graded stills; it
did not run edit chains).

**R13 — Every plate passes a pre-flight check before it feeds a
video:** signature details present and on the correct side, adult
face, natural anatomy checked at 100% (a thumbnail hides a third
arm), no text, not a near-duplicate of a plate already used.
Source: RA-1 §3.2. **Lab: NO LAB DATA.**

---

## C. Panel sheets and reference sets

**R14 — The 360 panel sheet is the master reference: ONE subject,
many angles, ONE image, ONE slot.** Build spec: one large upright
face-on main portrait (chin level, neck straight — a tilted main
view permanently tilts every take) + three-quarter L/R + profile +
back + an expression row; a face-and-body sheet serves full-length
shots. Same lighting across every panel, plain seamless
light-grey/off-white background, heads at the same scale/height,
even gutters, no overlaps, **no text or labels on the sheet** (the
prompt explains the layout), ≥2048px on the long edge, no props in
hands. Generate 3–4 sheet variations, lock one, freeze it for the
project. Sources: user msg 864 (law); RA-1 §§2.1/2.6/2.7/5.2.
**Lab: NO LAB DATA** (the lab used single stills; its finding 3 —
still quality is decisive — is the supporting premise).

**R15 — A panel sheet is always fed with its one-person
declaration.** First reference sentence of the vehicle: "The
reference image is a sheet of ONE [person] shown from several
angles; it is one person, not several." Without that sentence a
grid of views can come back as a crowd. This resolves the apparent
conflict with Slopcannon's one-individual-per-reference rule
(PA-1 §2.5): that rule bans indexing *different individuals* by
position in one lineup ("soldier 3, top-left figure") — still
banned here. One individual from many angles, declared as such,
is a different object and is the house standard. Sources: RA-1
§5.3; PA-1 §2.5. **Lab: NO LAB DATA.**

**R16 — Never feed a lone face crop as the identity reference.**
WHITEPILL's A/B: a single large face crop warped necks and
over-conditioned; the whole sheet held the face through every
shot. The sheet (or the full multi-angle set) is the reference;
a crop is not. Source: RA-1 §§2.1/5.4. **Lab: NO LAB DATA.**

**R17 — Harvest wide, vote, keep 3–5 references per person, freeze
the set.** The vote is two stacked criteria: (1) recognizability
decides the look — the version of the person a viewer names
instantly; write the identity-anchor list (face shape, hair,
marks, signature wardrobe) before selecting; (2) cleanliness
decides which file of that look — face large and inspectable, both
eyes visible, nothing covering features, relaxed expression, no
blur/filters/compression; the cleanest file beats the larger file.
Per-call working set: frontal first (sharpest, most evenly lit,
straight-on — the first slot is read as the frontal view),
three-quarter, profile, full-body; each reference carries a
distinct job; same person, same era (mixed hair eras average into
neither). The set is frozen for the whole project — never swap a
reference or reword the identity sentence to "fix" a shot; that
drift compounds. Sources: user msg 863 (law); RA-1 §4; RA-2 §1.1.
**Lab: NO LAB DATA.**

**R18 — Scope every reference inside the prompt text.** State what
each reference is FOR and what it is not: "@Image2 is [her] face
from every angle: identity only, never shown as a frame; its
layout, its white background and its several views are not used.
She is ONE person." Wardrobe-bleed is prevented the same way (a
face reference cropped to face and hair, introduced as face-only).
Sources: PA-2 §4b (FABLE), RA-1 §2.5. **Lab: NO LAB DATA.**

**R19 — Text and image are dual carriage on this stack, and they
must never disagree.** The affirmation block is written FROM the
approved stills and checked against them, so words and photos
tell the same story; where they would disagree, fix the still or
the text before firing (R11). This adopts anabology's saturation
over RefVid's Kling-Elements finding ("once you attach references,
stop describing the person") — see Conflicts §2. A short frozen
identity line also does tie-breaker duty where the reference
cannot resolve (back views, very wide shots, tiny faces).
Sources: PA-2 §4a; RA-2 §2.2; qualified against RA-1 §1.4.
**Lab: CONFIRMS text carriage** — on our stack the shipped,
accepted vehicles were description + conditioning still, and
silence in the description is exactly where drift lived
(finding 2).

---

## D. Blocks, moderation, and the restage law

**R20 — Diagnose the checkpoint by failure timing before changing
anything.** Hosted generators check up to three places: prompt
text, reference images, finished clip. **Instant refusal = input
checkpoint**: a name in the text (fix: remove the name — that IS a
wording fix, R2) or a face in the reference still (fix: restyle or
replace the still; no action change helps, generation never
starts). **Failure after rendering (near 95–100%) = output
checkpoint**: the rendered action is the evidence. Sources: PA-3
§§2 R1/4. **Lab: CONFIRMS the mechanism** — both lab refusals were
instant, pre-frame `integrity_check_failed`, and the changed
variable was the naming: an input-checkpoint block, exactly where
this rule puts it.

**R21 — The action-peak law, restated: output blocks are fixed at
the action peak; input blocks are fixed at the input.** For an
output-side block: retry ONCE first (borderline checks are
stochastic), then restage the peak — change the staged action's
most extreme frame, or relocate the peak into the edit/composite
where no generator filter sees it. Rewording a prompt that renders
the same action cannot clear an output block. Sources: PA-3 §4
(verdict: house law CONFIRMED in mechanism, refined in scope);
ReelDouble's production refusal string ("If it keeps happening,
change the scene"). **Lab: CONSISTENT** (the lab's blocks were
input-side, so the restage remedy correctly did not apply there).

**R22 — Photorealism is itself a trigger; stylization is a lever
on both checkpoints.** A flatter, more stylized design gives the
filters less to mistake for a photo of a real person; a drawn
character with realistic skin/lighting/proportions is read as one.
Where a likeness staging keeps dying at the input checkpoint,
flatten the design before restaging the action. Non-human/mascot
forms pass far more easily than photoreal people. Sources: PA-3
§§1.3/2 R3. **Lab: NO LAB DATA.**

**R23 — Keep motion simple and singular on borderline likeness
shots.** One clear action, steady camera; complex motion can be
flagged even when the source image passed, and the still passing
proves nothing about the video — they are checked separately.
The meme scene's own practice (seated singing, talking-head
staging, extremes moved to compositing) is this rule in the wild.
Sources: PA-3 §§0/2 R6. **Lab: NO LAB DATA.**

---

## E. Exaggeration physics (user msg 858 — the house exaggeration law, method)

**R24 — Show the size, don't just state it.** Bare numbers
under-render; consequence language renders: "wide round belly that
pushes the apron far forward and hangs over his waistband",
"buttocks so wide they brush both walls of the mine tunnel".
State "realistic weight distribution, not slimmed" — models
quietly normalize bodies toward the mean unless the frame and the
words forbid it. Source: PA-3 §3.1. **Lab: NO LAB DATA.**

**R25 — Anchor scale to the world, in every scene prompt.** Scale
is invisible on a plain sheet; it must be re-asserted against scene
objects (doorframes, furniture, other people — "the other miners'
helmets reach only to his hip") in every shot, not only in the
character sheet. Camera does half the work: low angle, from below,
the exaggerated form filling the frame edge to edge. Sources:
PA-3 §§3.1/3.2. **Lab: NO LAB DATA.**

**R26 — Elastic rubber gravity is written as motion behaviour, on
the beat.** Name the body parts + the beat ("hips shifting side to
side on the beat, shoulders rolling, weight moving foot to foot,
on the beat"); soft-body physics vocabulary ("realistic soft-body
physics", "jiggling and bouncing", "soft yielding"); squash goes
on soft bodies only, and where the model won't produce squash,
exaggerate through pose and cutting instead. Register: deadpan —
"completely serious, he never smiles, he never explains himself";
the joke is the contrast (size against job/outfit/skill), never
the body itself, and the character is good at what he does.
Sources: user msg 858 (law); PA-3 §§3.1/3.3; PA-1 §3.2 (squash
limits). **Lab: NO LAB DATA.**

**R27 — Anticipation and follow-through get their own timed
clauses.** Name the loose part that follows through ("her scarf
swings forward and settles after she stops"); one secondary action
max per shot; keep orbits under ~45° on front-only-referenced
characters (solid drawing breaks in rotation). Sources: PA-1
§3.2. **Lab: NO LAB DATA.**

---

## F. Scene-winner patterns (performance, coverage, review)

**R28 — Prose order outranks timestamps.** The model follows the
order of the shot prose over the numeric onset. Entrances, set
pieces, reveals and pull-backs go entirely before the first word
or after the last; if a line conflicts with a staged event, MOVE
THE LINE LATER in the prose rather than restating the timestamp
harder. Vehicle review includes the whale test: read the prose in
order and ask what the mouth would do at each sentence. Sources:
PA-1 §§2.2/3.1. **Lab: NO LAB DATA.** (Sharpens the existing
house action-ordering rule; does not replace it.)

**R29 — Closed-mouth forms are a closed set, plus the lip-close
sentence.** Silent mouths are written only in the recognized
phrasings ("mouth remains closed", "mouths stay closed",
"closed-mouth", "remains silent", "stays vocally silent" — "with
mouth closed" is not recognized). After every sung/spoken line,
write the closure: "His lips close the moment the line ends."
Lines end with ordinary punctuation, no ellipses. Off-screen
voices use the timed form ("From X to Y an off-screen voice
speaks; [NAME]'s mouth stays closed during it") or "says in an
off-screen voiceover". Sources: PA-1 §§2.1/3.1. **Lab: NO LAB
DATA.** (Our existing forms — "mouth remains closed", "mouth
stays closed and still", "remains silent" — already sit inside
the recognized set; this rule closes the set and adds the
lip-close sentence.)

**R30 — Mouth state is affirmed for every shot, on a per-second
timeline.** Sung shots: exact words quoted, delivery behaviour
written ("her jaw opening wide on the long notes", "head tilting
back slightly on the long notes"). Non-sung shots close with the
mouth affirmation ("Her mouth stays closed, face expressionless").
In the evolved form every second of the timeline states the
performance state — silence seconds written out, not skipped.
Sources: PA-2 §§4b/8.7. **Lab: NO LAB DATA.**

**R31 — Dialogue-density budgets govern coverage planning.**
Alongside the per-10s word caps: ~40 words and ~6 lines per
minute, ≥35% of runtime silent, and ~50% mouth exposure (the rest
of the spoken seconds carried by reactions and hands). Plans stop
asking models for wall-to-wall mouth time. Source: PA-1 §3.1.
**Lab: NO LAB DATA.**

**R32 — Orientation and camera traps are named law.**
"backward-tracking camera" for subjects advancing on a frontal
lens (bare "frontal tracking" dollies the camera forward and
produces moonwalk); "seen from behind, backs to camera" for
forward tracking behind advancing characters (already house);
facing and travel must agree, deliberate backward steps written
as such; round brackets for facing/motion parentheticals (square
brackets read as reference names in Slopcannon's compiler — the
bracket discipline is kept here for unambiguity); a
front-only-referenced non-human character stays in front of the
camera — no orbits, back views, or body-hiding props (they
produce tails, extra faces, duplicates). Sources: PA-1 §2.4.
**Lab: NO LAB DATA.**

**R33 — Fixed review order, and a beautiful take with the wrong
vocalist is not approvable.** Review every take in this order:
(1) correct singer + line timing (frames across the window, not a
still), (2) identity/anatomy, (3) story beat/emotional
performance, (4) continuity into adjacent scenes, (5) camera
polish/background. Add the camera-travel QC check: subject growth
or background warping is NOT camera travel. Sources: PA-1
§§2.6/4.2. **Lab: NO LAB DATA.**

**R34 — Reroll briefs take the three-part form, and reroll
decisions batch from a full-cut watch.** Form: what failed + what
must change + what must stay (same references, same light, old
take kept for comparison). Watch the whole cut before rerolling
anything — a scene weak alone often works between its neighbours;
batch the reroll list from that watch instead of only per-take QC.
Sources: PA-1 §4.3. **Lab: NO LAB DATA.** (Extends, does not
replace, the one-variable-per-reroll rule.)

---

## Conflicts — resolved explicitly

1. **Naming.** PA-1/PA-2's canon blocks are headed by character
   names and PA-3 §1.2 documents "looks like [Name]" hedges; the
   lab's two named-likeness fires were refused while every
   description-only shipped vehicle passed. **Lab wins.** Names
   out of visual prompt text for real people (R2); named blocks
   remain fine for original fictional characters.
2. **Text carriage with references attached.** RA-1 §1.4 (RefVid,
   measured on Kling Elements): stop describing the person once
   photos are attached — word/photo disagreement blends into
   drift. PA-2 §4a (anabology): the text canon rides verbatim
   everywhere, saturation is the method. **Resolved for our stack
   by the lab:** our generator's shipped vehicles carried
   description + stills and passed, and drift tracked textual
   silence (finding 2). Dual carriage adopted (R19) with RefVid's
   warning absorbed as the agreement requirement: text is written
   from the stills so the two never disagree. RefVid's rule is
   model-specific (Kling Elements) and is not imported.
3. **Panel sheet vs one-individual-per-image.** PA-1 §2.5 bans
   multi-character grid sheets as references; user msg 864 +
   RA-1 §5 mandate the panel sheet. **Both hold** (R15): the ban
   is on indexing *different individuals* by position; the panel
   sheet is one individual at many angles, always declared as
   one person in the prompt.
4. **Prohibition footer vs positive-only doctrine.** PA-1 §4.1's
   negative-prompts guide warns that a universal prohibition list
   leaves the scene unspecified. Our {END} footer is exactly such
   a list — but it is *measured* house law (MV-14: 5 of 7 REJECTs
   were G2 subtitle failures, the footer's target). **Footer
   kept**; the guide's point is adopted alongside it: every ban
   that matters is paired with the positive statement of what IS
   there (the stability block already does this), and exclusions
   beyond the footer are failure-specific, added against an
   observed failure, not stacked speculatively.
5. **Saturation vs the frozen-performance failure.** PA-2 §4a
   pastes the canon everywhere including invisible features;
   PA-2 §4b documents pose/mood locks pasted the same way freezing
   the performance. **Split by content** (R6): identity saturates,
   performance never locks.
6. **Cosplay framing.** User law frames likeness work as cosplay
   for a television show; PA-3 §1.6 found no public source
   documenting it as a filter pass, and the lab's cosplay-framed
   *named* prompts were refused while generic-framed unnamed ones
   shipped. **Kept as staging, demoted as wording** (R2): the
   frame shapes the output's look; it is never the mechanism
   relied on to pass a checkpoint.
7. **Race/nationality effect.** User msg 856 mandates the
   statements; the lab (finding 4) measured no block effect from
   a bare phrase and no conformance effect yet; RA-2 §2.3 found
   no A/B anywhere. **User law stands** (R3); the effect is an
   open measurement, assigned to the lab resume recipe, and no
   claim of measured benefit is made until it lands.

## Rejected research claims (not adopted, with reasons)

- **"Looks like [Name]" hedges and descriptive-name workarounds**
  (PA-3 §1.2) — rejected: a name in the text is a name in the
  text; lab ground truth (two refusals) plus PA-3's own R2.
- **RefVid's "stop describing once references are attached" as a
  general rule** — rejected for our stack (Conflict 2); its
  disagreement warning is adopted, its silence prescription is
  not.
- **Trained-identity reference volumes (Soul ID 20–80 photos,
  LoRA sets) as the per-call norm** — not adopted: our tool is
  per-call conditioning; the 3–5 rule matches the documented
  per-call consensus (RA-1 §4.1). (Soul ID's own terms also
  restrict uploads to self/consenting subjects.)
- **ComfyUI knob numbers (IP-Adapter/FaceID/PuLID weights, img2img
  denoise bands) as production settings** — not adopted into the
  skill: our generator exposes no such dials. The underlying
  principle (identity strength has a band — too low drifts, too
  high rigidifies and copies the reference's background/light) is
  noted here only.
- **Abolishing the universal prohibition footer** (implied by
  PA-1 §4.1) — rejected: measured house law; see Conflict 4.
- **Slopcannon's `<d>`-span / H3 timed-plan syntax as generator
  input** — not adopted: our backend is prompt-text-only and the
  skill's text-only discipline already covers the transfer (cue
  sheet as planning artifact). The phrase-list and prose-order
  findings transfer (R28, R29); the span syntax does not.
- **Face-swap post-processing as a rescue route** (RA-1 §3.5,
  RA-2 §3.5) — not adopted: no such tooling exists in the house
  pipeline; the skill's repaint-test protocol already gates that
  future path behind user approval. Rescue order here stays:
  re-select stills → re-run → re-anchor from approved frames →
  restage.
- **Engine-shopping / fallback routing** (PA-3 §2 R7) — not
  applicable: one house generator.
- **The deceased/public-domain likeness lane** (PA-3 §1.5) —
  noted, not adopted as a rule: casting is governed by user law
  per project, not by a friction ranking.
- **The "99% lip-sync" claim** — unverified in every source that
  mentions it; never cited (already house law).

## What changed in the skill

`~/workspace/custom-skills/slopcannon/SKILL.md` gains one new
section — "CONFORMANCE + ADHERENCE (2026-11-22) — affirmation
canon, stills-first likeness, panel sheets, exaggeration physics,
block diagnosis" — carrying R1–R34 in production form, plus three
pointer edits: Stage 2 (Bank) now routes likeness characters to
the new section; Stage 4 (Fire) points at the checkpoint-diagnosis
law for refused fires; the MACRO-MANAGED IDENTITY bullet records
that for likeness characters the full canon block supersedes the
compact macro. No existing rule is deleted; the two genuine
supersessions (compact macro → canon block for likeness work;
same-wording restage → checkpoint diagnosis) are stated in the
text where they land.
