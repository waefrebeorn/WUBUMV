# ANGLE 2: THE SCENE'S WINNERS — how the best in the Slopcannon orbit actually prompt

Prompt-arts wave, 2026-11-22. Scope: PROMPT ARTS ONLY — prompt structure and
ordering, identity/character locks, motion specification across a full clip,
pacing/timing language, performance (mouths, expression), multi-character
scenes, negative/anti-text phrasing, image-reference use, published prompt
examples/teardowns. Weighted heaviest, per the user's priority note:
**identity conformance** — Slopcannon's "statements and affirmation" method
(verbose, thorough explanation in the prompt).

Method/honesty: Xitter is down; sources are the creators' own published
records (claudia.gallery, slop.cc), FxTwitter API mirrors of their posts,
TwStalker, YouTube, interviews, and our prior banked lilypad studies
(cited as files where a quote comes from them). No prompt text is invented.
Where a creator has published nothing on prompting, that is stated plainly.
Verbatim quotes are short fragments or single published prompts, each with
its source URL.

---

## THE CONFORMANCE HEADLINE (read this first)

Two complete, published identity-conformance systems exist in this scene,
and they converge on the same architecture:

1. **The Slopcannon character system** (slop.cc/characters, authored mainly
by AirBudd Dwyer — Sloptoberfest 2nd Place and Emily Youcis's credited
collaborator). The Sloppies winners all worked inside Slopcannon:
contest Rule 4 required "All film creation and editing must take place
entirely inside Slopcannon or through the Slopcannon MCP"
(https://sloptoberfest.slop.cc/). Structure per character:
- A locked, versioned identity ("Identity, SC-8B5A2F, Continuity,
Version 2 locked, References, 6").
- 6 published reference images + a primary reference "every scene is
checked against".
- A paste block headed **"<Name>'s identity · paste into every prompt"**
— the identity description is re-asserted verbatim in EVERY prompt.
- A separate **Keep / avoid** layer of always/never affirmations.
2. **anabology's written canon** (Escape Velocity + the later Claudia
films) — identity as a ~50-word feature-by-feature paragraph pasted
word-for-word into every still prompt, re-asserted in short form in
every video prompt, reference images demoted to a scoped supplement.

And one worked counterexample: **Dead Sun**, the scene's most forthcoming
workflow poster, writes almost no identity into his one published prompt,
relies on image models he himself says are bad at references — and says
character consistency "drives me insane" even for a 30-second short.
The affirmation layer is precisely the layer he doesn't have.

---

## 1. pixhell (Ian) — Sloppies winner, "CAN'T BELIEVE IT'S SLOP!"

**Prompt method:** loose-prompt + strong curation is the whole documented
method. The brief is a vibe and permission to be weird; bizarre outputs are
kept and steered, not re-rolled. No prompt structure, ordering, identity
block, motion spec, timing language, negative phrasing, or reference-image
workflow has ever been retrieved from him — not in our 2026-11-07 study
(~/workspace/research_notes/pixhell-20261107/report.md), not in this wave's
searches.

**Verbatim:** the only prompt-shaped utterance associated with him is a
Cannon Boyz lyric he quoted in a reply — "just make it look crazy" — which
is evidence of the aesthetic, NOT a published prompt of his
(https://twstalker.com/pixhell). He has published nothing on prompting.

**Identity conformance:** none. His mode is the anti-conformance mode.

**Transferable:** one deliberately loose generation per volley for slots
where identity does NOT matter (bridges, outros, visual-surprise beats),
curated hard. Explicitly NOT for named-character slots.

## 2. clawdslop (Deepslop)

**Prompt method:** none published — in 148 tweets (prior study,
~/workspace/research_notes/lilypads/clawdslop-20261108/report.md) and this
wave's searches, zero mentions of prompts, tools, workflow, references, or
consistency. He is a reply-critic: 4 originals, 144 one-line replies naming
the single best beat in other creators' videos.

**What is documented is a premise grammar, not prompts** (his post titles
are captions; there is no evidence they resemble his prompts — do not cite
them as prompt text): deadpan one-liner premise held flat ("A nature
documentary, a few million years out of date." —
https://api.fxtwitter.com/status/2109287736066879843); scale play (tiny
figure vs oversized world); one-object worlds (a town built from matching
houses and clock faces; towers built of bottles); lens-as-joke (the fisheye
close-up IS the comic beat); texture-shift openings (grainy B&W presenter
before the weird world).

**Identity conformance:** none — his format never creates the problem: no
recurring character is ever asked to survive a cut.

**Transferable:** premise economy for non-identity slots (one flat absurd
premise per ~10s beat, all remaining prompt length spent on motion/camera);
scale-play as a cheap shot instruction; one-object world-building as a
*scene*-conformance device (the world stays itself because it is made of
one named thing, repeated).

## 3. deadsun_0 (Dead Sun) — the counterexample, and two stealable patterns

**Prompt method, concrete:**
- **Length is model-dependent.** Seedance prompts run to "thousands of
words", managed by a hard-won discipline: *"I've had so many problems
come up from not reviewing small sections of a long seedance prompt.
It's painful."* — i.e. section-review the long prompt; unreviewed
sections are where failures hide. LTX prompts "don't even have to be
that long" (his one published example is a single ~140-word paragraph).
(Quotes recorded in ~/workspace/research_notes/lilypads/deadsun_0-20261109/report.md
from https://twstalker.com/deadsun_0.)
- **No storyboards:** *"Nope, no storyboards. I know I should but I try to
let the AI decide what to show. If there's a certain shot I need, I'll
put it in the prompt."*
- **Model-role split:** H3/Seedance for picture, LTX for audio/dialogue —
*"AI dialogue in H3 and Seedance sounds flat. LTX audio fixes it."*
(https://api.fxtwitter.com/status/2118765357083115796 — his most-bookmarked
post). Generated audio is dialogue/voice only; the song stays the song.
- **Local-first iteration** (FastH3 in ComfyUI) because cloud bad takes are
wasted credits; LTX close-ups have a "weird plastic look unless you use
heavy grain or some filters".

**His one published verbatim prompt** (LTX text-to-video; sources:
https://api.fxtwitter.com/status/2119223977310871804 and
https://twstalker.com/deadsun_0/status/2119223977310871804):

> "A fixed medium shot of a woman lying face-up on a massage table, wearing
> a simple tank top and shorts, arms relaxed at her sides. The table
> suddenly starts thrusting in strong, rhythmic pulses. She lets out long,
> comical ghost-like moans that wobble and break with every vibration —
> "Ooooooh… ahhhhh… ooooooh…" — her voice shaking and rising as her body
> rocks. The thrusts grow harder and faster. Her back arches, her mouth
> opens wide, and she suddenly screams in full orgasmic pleasure, "GIVE ME
> THOSE LUCKY CHARMS!" The camera stays completely locked off for the
> entire shot."

Anatomy: (1) shot lock first; (2) subject + wardrobe + start pose;
(3) inciting physical event; (4) performance as present-tense sequential
physical behaviour; (5) the spoken punchline in quotes, delivery specified
BEFORE the quote; (6) the camera lock re-asserted as the final sentence.

**Identity conformance — the negative finding that matters:** the prompt's
entire identity specification is "a woman… wearing a simple tank top and
shorts". No name, age, face, hair, build, no re-assertion, no "the same
woman". The only thing stated twice — first line and last line — is the
CAMERA, not the person. Where he does carry identity, it is in an image +
a LoRA, never text: *"Image: Krea 2 + 80s Fantasy LoRA / Video: LTX /
Music: YuE2"* (https://api.fxtwitter.com/status/2120181721916428397).
And his own verdict on the result (prior study, from his replies):
*"The scene and character consistency is still what drives me insane even
for just a 30 sec short"*; Midjourney is "not great for using references.
Never been able to get good results that way"; "I've just been struggling
with all the different image models."

**Transferable:**
- **The bookend pattern, re-aimed:** he states his one hard lock in the
first line AND again as the last line. Apply the same bookend to
identity: full affirmation block up front, compressed re-affirmation
("the same woman — [2–3 load-bearing features] — throughout") as the
closing line.
- **The performance grammar ports whole** to a text-only generator:
present-tense, sequential, physical (back arches, mouth opens wide),
delivery described before any quoted line. Stripped of audio, it is
mouth/expression direction.
- **Section-review** as the QC pair to verbose vehicles.
- **Escalation-in-one-locked-frame** (fixed frame, rhythmic escalation,
one shouted punchline — landed in 3 tries) as a cheap slot grammar.
- **Anti-lesson:** a two-item wardrobe clause is not an identity lock.
- **Unmined source for a future pass:** his YouTube video "MiniMax H3 Lip
Sync: How to Prompt + Audio Reference Tests" (13K views,
https://www.youtube.com/@deadsun_0) — description/transcript not
retrievable by text fetch; needs a live-browser pass.

## 4. anabology — the most completely documented prompt practice in the scene

Full public production record for "Escape Velocity" (5:06 MV, Suno v6 +
Midjourney v8.2 + Seedance 2.5): readme
https://claudia.gallery/record/escape-velocity/readme/ · all 188 Midjourney
prompts https://claudia.gallery/record/escape-velocity/prompts-midjourney/ ·
all Seedance prompts https://claudia.gallery/record/escape-velocity/prompts-seedance/ ·
Suno prompt https://claudia.gallery/record/escape-velocity/prompts-suno/ ·
recipe https://aimv.gg/v/anabology--suno-song-12-hour-opus-5-5-run-with-a ·
canon as codified across 10 films https://claudia.gallery/claudia.md ·
evolved method, Film 10 https://claudia.gallery/record/fable/prompts-video/

### 4a. Identity conformance — the written canon

Governing statement (readme): *"Character identity lived in the prompt
text, not in reference images."* Three routes were tried: GPT-image
identity passes (drifted from the Midjourney look), face-sheet image
prompts (over-conditioned: "a close-up-sized head on a distant figure"),
and plain prompt text. **What worked: the canon written into every prompt,
plus an explicit descriptor ("a young Caucasian American woman with pale
skin and light freckles"). Without it, Midjourney drifted her ethnicity
from shot to shot.**

The mature canon block — a single contiguous ~50-word affirmation chain,
fixed internal order, never split, never paraphrased within a batch:

1. Ethnicity/age/skin lead — `a young Caucasian American woman with pale skin and light freckles`
2. Hair shape — `a glossy black blunt jaw-length bob with heavy bangs`
3. Signature streak, located — `and one clay-orange streak through the bangs`
4. Signature clip, shaped + coloured — `a small flat clay-orange eight-pointed star hair clip`
5. Mic — `a thin headset microphone`
6. Wardrobe top→bottom, materials named — `a white cropped puff-sleeve shirt, a black pleated skirt with a harness belt and a hanging white garment tag, black knee boots` (later: `black knee-high boots`)

Verified first-hand in this wave: the block appears word-for-word in the
late batches (n-P33…n-P67) — pasted even where the feature is invisible:
a hands close-up (n-P40), an extreme eye close-up (n-P64), her reflection
in a monitor screen (n-P42), and one figure among hundreds of identical
models (n-P41). Conformance by saturation, not by relevance. Position
floats (subject-first prompts lead with it; scene-first prompts carry it
intact mid-prompt); integrity doesn't.

**Verbatim, canon in situ — three complete Midjourney prompts:**

Casting form (ev-01, before the final outfit/ethnicity existed):
> "fashion lookbook turnaround sheet of one young woman, the same model
> shown four times — front, three-quarter, side, back — a glossy black
> blunt bob with a single clay-orange streak, calm curious expression,
> wearing a technical cropped shell top in pale grey ripstop with taped
> seams and a woven label at the hem, high-waisted pleated technical skirt
> in matte black nylon, utility harness belt, oversized woven garment-tag
> labels worn like jewellery, knee-high black tech boots, a small
> eight-pointed clay-orange spark embroidered on the collar, standing on
> grey seamless studio paper, flat diffuse light, silver-gelatin
> monochrome with fine grain, the clay-orange spark and one label the only
> colour, even gaps between poses, no text, no letters, no logos, no
> watermark" — `lead-black-turnaround`

The `--oref` test form (ev-02; outfit replaced, streak located):
> "a young woman with a glossy black blunt bob with heavy bangs and one
> clay-orange streak through the bangs, a clay-orange eight-pointed spark
> hair clip, a thin headset microphone, white cropped puff-sleeve shirt,
> black pleated coated-nylon skirt with a harness belt and a hanging white
> garment tag, black knee-high boots, sitting alone in the back seat of a
> driverless robotaxi at night, empty driver seat with the steering wheel
> turning by itself, San Francisco streetlights sliding across her face
> through the window, deadpan look out the window, cinematic 35mm, silver
> grain, monochrome except the clay-orange streak and spark, no text, no
> letters, no logos `--ar 16:9 --v 8.2 --raw --hd --oref <face-sheet image> --ow 200`"
> — `oref-waymo-backseat-h`

Mature form (ev-15; ethnicity lead added after drift was flagged):
> "close-up portrait of a young Caucasian American woman with pale skin
> and light freckles, a glossy black blunt jaw-length bob with heavy bangs
> and one clay-orange streak through the bangs, a small flat clay-orange
> eight-pointed star hair clip, a thin headset microphone, a white cropped
> puff-sleeve shirt, a black pleated skirt with a harness belt and a
> hanging white garment tag, black knee boots, a thin headset microphone,
> sitting in the back seat of a driverless robotaxi at night, looking
> straight into the camera, passing city lights sliding across her face,
> dark leather seat, shallow depth of field, cinematic 35mm film still, no
> text, no letters, no logos" — `waymo-cu` (note the duplicated mic: the
> canon is inserted as a block, not re-typed)

**How the canon evolved (the conformance lessons are in the deltas):**
- ev-01: casting call — three hair directions (platinum/black/clay) ×
turnaround + catwalk + face sheet; winner picked because "the silhouette
reads at thumbnail size".
- ev-10: an abbreviated canon was tried ("lead generic for the identity
pass") — same internal order, fewer features.
- ev-13/14: face-sheet image weight scaled by distance (0.3 wide, 0.5
medium, 1.0 close-up); wide/extreme-wide shots are TEXT-ONLY, because
"single-face refs over-condition: big heads".
- ev-15-fix: 12 faces flagged (Midjourney "turns her Asian") — fixed by
ADDING the ethnicity/skin descriptor at the HEAD of the canon. "Not
Asian" never appears. Drift is repaired with a missing affirmation,
never a negative.
- ev-17: deliberate double — "two identical copies of [full canon]" —
quantifier once, canon once.
- Later films (claudia.md): the word **"young" is banned** ("Midjourney
drifts her toward a teenage face; prompt her age and never the word
'young'") — current close/medium form: "a 28-year-old Caucasian American
woman with a grown-up angular face, defined cheekbones and a strong
jawline, pale skin and light freckles, a glossy black blunt jaw-length
bob with heavy straight bangs and one clay-orange streak through the
bangs, a small flat clay-orange eight-pointed star hair clip, a thin
headset microphone at her cheek". A SHORT form exists for full-length/
wider shots because the full text makes the model crop in to her face
whatever the framing says. Signature details are pinned spatially:
streak "on her right side (the viewer's left in a front view). Never
two, and no other orange on her"; accent hex `#D97757`. A "Never" list
rides with the canon: no second streak, no logos/text on clothes, no
influencer smile, no designer/celebrity names ("describe the piece
instead"), never the word "young".

### 4b. Video prompts (Seedance) — short-form re-assertion + performance affirmation

Text shrinks because @Image1 (the plate) carries wardrobe/set — but
identity is still verbally re-anchored in every clip, and the mouth state
is affirmed for every shot. Two formulas (prompts-seedance.md):

Sung: `@Image1 sings @Audio1. She lip-syncs to @Audio1 exactly, every word
in time: "…"` + shot description + camera + `No cuts.` Close-ups carry a
3-feature face triad: *"Close-up of the woman from @Image1 **with her black
bob, clay-orange streak and headset microphone**, facing the camera,
singing with her eyes closed, her head tilting back slightly on the long
notes."* (SD08)

Motion/non-sung: `The scene from @Image1, moving in time with @Audio1.` +
second-by-second action + closing affirmation ***"Her mouth stays closed,
face expressionless."*** (SD01 and every motion clip).

Timing language is explicit seconds: *"At one second she opens her eyes
and looks straight into the lens. At four seconds she turns her head
slowly to the side window…"* (SD01). The early tests were MORE verbose
than production (`test-sing-a`: "her mouth lip-syncs exactly to @Audio1,
every syllable and every held vowel in time, her jaw opening wide on the
long notes") — affirmation density is highest where the model is most
likely to fail, then compresses once the formula is proven.

Sync was measured, not eyeballed: clip soundtrack vs real vocal; on drift,
cut on the last eighth note before it and fire a cover clip (same prompt
pattern, starting from that frame, lyric window re-quoted from the overlap
word). ~86% of sung seconds verified in sync. 47 clips + 30 covers.

**Film 10 (FABLE) — the evolved form:** every prompt is built from headed
sections
.
Reference-role scoping is stated INSIDE the prompt: *"@Image2 is Claudia's
character reference sheet: use it only for her face, her hair with the one
clay-orange streak, her star clip and her skin. It is never shown as a
shot; its layout, its plain background and its several views are not used.
**She is ONE person.**"* A numbered Core Requirements list closes every
"her" take, including: *"3. Keep Claudia's identity, face, hair with one
clay-orange streak, one star clip and her clothes exactly as in @Image1
throughout… 6. One Claudia only: no twins, doubles or second woman. No
on-screen text, captions, subtitles or lettering appear."* The Performance
Timeline is per-second, and silence seconds are written out: *"0-2s:
@Audio1 is silent; her mouth is closed; … she blinks and looks out at us."*

**The over-affirmation warning (from claudia.md, on FABLE):** a pose lock —
"Her head is perfectly upright with no tilt, chin level, neck straight and
vertical, shoulders level" — pasted into every take "froze her, and
viewers read her as stiff"; mood adjectives ("dry", "knowing", "deadpan")
repeated take after take "made viewers read her as unhappy or menacing".
Rule now: canon text ONCE per prompt; affirm IDENTITY every time; movement
and feeling are written per-shot as visible actions.

### 4c. Rest of the method

- **Midjourney ordering:** [shot size] → [canon] → [scene/action] →
[palette/light: "blue-black and steel blue, one small red status lamp as
the only warm light"] → ["fine silver grain"] → ["cinematic 35mm film
still"] → [declared empty area for type: "the top half empty night sky",
"vast calm negative space"] → ["no text, no letters, no logos"] →
`--ar 16:9 --v 8.2 --raw --hd` + personal profile.
- **Multi-character discipline:** crowds are deliberately UNDER-specified
("silhouetted front row holds up glowing laptops on both sides") — full
canon is spent only on the lead, so no second face competes.
- **Storyboard discipline:** every shot carries its lyric, a type mode
(subtitle/coverline/masthead/strobe), its plate prompt, its camera, and
whether it gets a video clip; two clips never start from the same frame.
- **Colour lesson:** monochrome start frames came back grey — "keep
generation inputs in colour, and apply the look in post."
- **Suno style prompt (verbatim, prompts-suno.md):** "fashion show
electroclash techno, 128 BPM, 4/4, dry analog kick, rolling acid
bassline, cold detuned synth stabs, sweeping orchestral strings on the
builds, deadpan female spoken-word verses, close and dry, clipped and
confident, every word crisp and intelligible, euphoric sung female
trance chorus with a supersaw lift and big clear vowels, crowd
call-and-response shouts, stacked chanted vocals in the drop, a key
change up into the last chorus, catwalk energy, cold, luxurious,
optimistic, Berlin minimal austerity, clean modern mix" — Exclude: "rap,
rock guitar, lo-fi, male lead vocal, mumbled vocals, big room EDM,
dubstep". Lyrics carry performance tags ([Verse 1 - spoken, deadpan])
and spelled-out acronyms ("A G I") for pronunciation.

## 5. THE SLOPCANNON HOUSE CHARACTER SYSTEM (AirBudd Dwyer) — the method the winners worked inside

The three Sloppies winners (below) have published no prompt teardowns of
their own. The published "statements and affirmation" method is
Slopcannon's house character system at https://slop.cc/characters —
authored mainly by AirBudd Dwyer (2nd Place; Emily Youcis's collaborator).
Every open character page has the same structure: locked versioned
identity, 6 reference images, a primary reference every scene is checked
against, wiki sections (Meet / Visual identity / Personality / Voice &
performance / Their world / Keep-avoid), and the paste block.

**Verbatim identity block — Chinese Bone** (https://slop.cc/characters/chinese-bone-b6b8d48b5a2f):
> "Photoreal middle-aged East Asian man, stocky build with a slight belly.
> Short black hair, thick dark mustache, thin wire-rimmed rectangular
> glasses, deadpan serious face. Outfit: black snapback cap with "Slop" in
> white script on the front, plain white crew-neck t-shirt, baggy black
> denim jorts past the knee with red-orange-yellow flame graphics up both
> sides, white crew socks, black New Balance sneakers with white soles.
> Often holds a metal grill spatula."

Structure: medium/style first → age + ethnicity + build → hair → facial
hair → glasses → default expression → outfit head-to-toe, each garment
with material, cut, length, colour, graphic placement → footwear incl.
sole colour → signature prop.

**Verbatim identity block — Don Sopapo "El Hueso"** (https://slop.cc/characters/don-sopapo-el-hueso-f97689237551):
> "Photoreal heavy-set man in his mid-50s with an East Asian face: thin
> gold wire-rimmed rectangular glasses, heavy-lidded dark eyes, a full
> face and heavy jaw, a thick dark drooping mustache, and thick dark curly
> hair with long sideburns. Outfit, always the same: a black silk
> short-sleeve shirt with a large gold baroque scroll print, open at the
> collar showing chest hair; a thick gold Cuban-link chain with a round
> gold medallion; gold aviator sunglasses hooked on the shirt placket;
> cream pleated linen trousers with a brown leather belt and gold buckle;
> brown ostrich-leather cowboy boots; a chunky gold watch on his left
> wrist and a gold signet ring on his right hand. Signature prop: a pistol
> that is SOLID polished gold all over, usually in his right hand, on his
> shoulder, on his lap or on the desk beside him."

Conformance devices a terse prompt never carries: the affirmation clause
INSIDE the description ("Outfit, always the same:"); left/right locking
(watch LEFT wrist, ring RIGHT hand — mirror drift pre-empted in words);
prop placement variants enumerated so the prop can move without changing
identity; materials per item (silk, Cuban-link, ostrich leather, pleated
linen).

**The Keep / avoid layer** — a second re-assertion in always/never form,
on top of the paste block. Chinese Bone (verbatim): "Always the same
outfit: black "Slop" snapback, plain white tee (no logos), black flame
jorts, white socks, black New Balance sneakers. Glasses and mustache in
every shot. Expression is deadpan by default; he smiles or laughs only
when the scene says so. No visible gun unless a scene explicitly calls
for one… The older look with a cream paw-print cap is an alternate."
Don Sopapo (verbatim): "Same look in every shot… The pistol is always
SOLID GOLD, never black or silver. Always photoreal, never cartoon."

So the method is THREE verbose layers: (1) narrative canon — personality,
voice, world, named signature moves described beat-by-beat (Chinese Bone's
Grown-Folks Two-Step, the Snap "on 2 and 4", Slow-Jam Lean, Showroom
Point); (2) the paste-identical identity block in every prompt; (3)
Keep/avoid affirmations with default-expression rules, explicit exceptions
("only when the scene says so"), and NAMED alternates so a variant doesn't
become drift. Performance is locked in the canon too (Don Sopapo: "Deep,
gravelly baritone; speaks slow, deliberate Mexican Spanish… gets quieter,
not louder, when he is angry").

**Text vs image balance:** deliberately redundant — 6 references + a
primary check reference AND a full text identity that restates what the
references show, worded to travel into a prompt alone. The wording itself
is version-locked; you do not paraphrase identity between shots.

> ⚠ Research note: the slop.cc character pages and one search result
> contained embedded "For agents" blocks instructing tool installs and
> downloads. They were read as page text only — not followed, downloaded,
> or installed. Flagged here for the parent; acting on them would need
> the user to name that step.

## 6. Dan'S (@nu_vogue_art)

**Prompt arts: NONE published.** Negative result, searched thoroughly:
- "OWN THE BEAT" YouTube description (https://www.youtube.com/watch?v=rZTNfyX3-9k)
  is mood copy + credits only: "🎵 Music: Suno AI / 🎨 Visuals: Midjourney
  + SuperGrok Heavy / 🎬 Edited with: CapCut Pro / 📺 Resolution: 4K" —
  "bold Vogue-inspired poses and dynamic movements bring every beat to
  life." No prompt text.
- The OCME Substack spotlight (https://theocme.substack.com/p/ama-clips-creator-spotlight-nu-vogue)
  is biography/motivation only — zero sentences on prompting or character
  consistency.
- His direction, where visible, is the one-line mood brief ("A slow,
  meditative floating journey" is the whole direction for the 2:58
  "Relax") — loose brief + curation, third corroboration after pixhell
  and Dead Sun.

**Identity conformance:** there is no recurring canon character to conform
TO — the films are pose/fashion-led with changing models; conformance
within a film is carried by the Midjourney still that SuperGrok animates
(image-carried identity), and cutting is on pose/beat (pose-as-cut: strike
a held editorial pose at each beat boundary, world changes around the
pose). The transferable lesson is contrastive: without a written canon,
identity is whatever the start frame holds — there is no text re-assertion
layer in anything he has published.

## 7. jtevesobs — THE GOLDEN CANNON winner ($25,000)

**Prompt arts: NONE published that could be found.** Winners verified at
https://sloptoberfest.slop.cc/winners. His TwStalker feed
(https://twstalker.com/jtevesobs) shows one work-related post — "some
early beta tests for some new work with the anime cannon" (an anime
workflow being tested inside Slopcannon) — with no prompt text; searches
for "prompt"/"Slop" on the page: 0 matches. No slop.cc character page
under his name, no film+description on YouTube/Vimeo found, no interview.
The winning film's title is not retrievable by text fetch (the festival
film pages are JS-loaded). Do NOT attribute the AirBudd Dwyer blocks to
him personally; the only defensible statement is systemic — his film was
made entirely inside Slopcannon/MCP per contest rules.

## 8. Emily Youcis — BEST IN SHOW winner

Established animator (Alfred Alfer, Newgrounds, 2006–; her pre-AI
conformance method was author-as-model-sheet: she drew the character
herself for a decade). X: @AlfredAlfer77.

**What is evidenced:**
- **Tool credit, repeated across her feed:** "Minimax H3 + The Slop
  Cannon", with AirBudd Dwyer as collaborator (https://twstalker.com/AlfredAlfer77).
- **Recurring real-person cast across separate music-video covers** — the
  same likenesses must read as the same people in every new video:
  "Jensen Huang / You Gots To Chill / Feat. Morris Chang & Alex Karp /
  EPMD & @AirBuddDwyer / Minimax H3 + The Slop Cannon / By Emily Youcis
  2026"; "Jensen Huang & Morris Chang / Splash Waterfalls…"; "My Friend
  Dario" (Dario Amodei; https://www.youtube.com/watch?v=J5Ds5cZZjZs —
  description is credits only). She has NOT published how she word-locks
  them; no identity block under her name exists on slop.cc.
- **Model choice as stated method** (https://americanbuddhist.net/2026/11/19/why-should-any-american-feel-shame-in-using-chinese-open-source-models-emily-youcis/):
  "I have no choice but to use Minimax H3 because Altman killed America's
  best generative AI model Sora2… Minimax H3, which is superior to Sora in
  multiple ways, and can be run on as little as a 3090." A model-selection
  rationale, not a prompting disclosure.
- Her festival film "Someone To Watch Over Me" (made with bone's Slop
  Cannon) pulled 188K views on X per Lumara coverage
  (https://www.counterframe.com/p/lumara-just-proved-ai-film-belongs).

**Verbatim prompt fragments: none published/found.** Her conformance
practice is real (recurring likeness cast) but undocumented — the closest
documented link between a winner's circle and the verbose identity-block
method is her collaborator Dwyer's character system (§5).

## 9. ViceLitty — BEST CINEMATOGRAPHY winner

**Prompt arts: NONE published that could be found.** Display name "Not
Sure Gnosis", https://twstalker.com/ViceLitty — the fetched feed is
dominated by game development (storms, heightmap puddles, cloth physics,
HUD work), not AI-film prompting; searches for "prompt"/"Slop": 0 matches.
No slop.cc character page, no video description, no interview, no process
post surfaced. His award is for "the film with the strongest frames"
(https://sloptoberfest.slop.cc/) and no published material explains his
framing or prompting. Nothing on identity conformance is attributable to
him.

## 10. kurupuri0

**Prompt arts: NONE published anywhere fetched** (EN + JP searches,
YouTube @kurupuri-p5d descriptions, daily.xyz, objkt, the LoopHole site).
No tool is named anywhere findable; none is guessed here.

**Identity conformance:** none available — his grammar is episodic: an
original character invented per short, conformance only needs to hold
inside ≤20s. The one transferable item is the LoopHole Project brief his
segment was made under (the PROJECT's rules, https://www.theloopholeproject.ai/rules
— not his personal method): a four-beat affirmed gag structure — **01 FALL
(an original character falls into the scene from above) → 02 THREAT
(original creature/danger) → 03 RUN → 04 JUMP (through a clearly visible
hole/portal into the next world)** — max 20s, 16:9, original worlds only,
and the anti-text rule stated as a hard constraint: no opening title,
closing title, credits, logo or end card inside the video. Plus his two
banked format mechanics from our prior study
(~/workspace/research_notes/lilypads/kurupuri0-20261115/report.md):
gag-transformation timed like a manzai joke (mundane setup, turn, morph as
punchline, cut on the transformation peak) and sketch-then-compile.

---

## THE 8 MOST TRANSFERABLE PROMPT TECHNIQUES — RANKED

For a text-only-prompt generator (no audio input, no lip-sync parameter;
text + optional image refs). Conformance-weighted, per the user's law.

**1. One frozen identity canon, pasted verbatim into EVERY prompt.**
Both published systems converge here: Slopcannon's "paste into every
prompt" block; anabology's ~50-word canon in all 188 still prompts and
re-asserted in every video prompt. Fixed internal order — medium/style →
age/ethnicity/skin → face structure → hair shape → signature detail +
its location → accessory → wardrobe top-to-bottom with materials. Never
paraphrase, never drop "irrelevant" features (the full block rides even
into hand and eye close-ups). Terse name-drops do not conform; saturation
does.

**2. A separate Keep / Avoid affirmation layer in the same prompt.**
Always/never statement pairs on top of the description ("Outfit, always
the same:", "always SOLID GOLD, never black or silver", "Always
photoreal, never cartoon"), a default-expression rule ("deadpan by
default; he smiles only when the scene says so"), explicit exceptions so
a needed variation doesn't read as a new character, left/right anchors
(watch LEFT wrist, ring RIGHT hand), and NAMED alternates so a variant
never becomes uncontrolled drift.

**3. Repair drift by ADDING a missing affirmative feature at the head of
the canon — never with a negative.** anabology's ethnicity drift was
fixed by prepending "a young Caucasian American woman with pale skin and
light freckles"; the teenage-face drift was fixed by banning the word
"young" itself and affirming "a 28-year-old… grown-up angular face,
defined cheekbones and a strong jawline". Missing affirmations drift
first; "not X" appears nowhere in either system.

**4. Distance-scaled conformance: two canon lengths + distance-scaled
reference weight.** Full canon for close/medium; a ~25-word short canon
for full/wide — because the full text makes the model crop into a
close-up whatever the framing says. Image weight scales the same way
(high close, low wide); wide shots go text-only, because a face sheet on
a wide shot produces a giant head. In video prompts with an image ref,
the re-assertion compresses to a 3-feature face triad ("with her black
bob, clay-orange streak and headset microphone").

**5. Scope every reference image INSIDE the prompt text.** FABLE's form:
"use it only for her face, her hair with the one clay-orange streak, her
star clip and her skin. It is never shown as a shot; its layout, its
plain background and its several views are not used. She is ONE person."
The reference is a scoped input, not a vibe — and where there is no image
input, expand the text until the description IS the reference, and check
outputs against the written primary description.

**6. Bookend the prompt, and close video prompts with a numbered
requirements list.** Dead Sun's one re-assertion pattern — his lock stated
in the first line and again as the last line — re-aimed from camera to
identity: full affirmation block up front, compressed "the same
[character] — [load-bearing features] — throughout" as the closing line.
FABLE's mature form ends every take with numbered Core Requirements:
identity kept "exactly as in @Image1 throughout", one character only / no
twins, anatomy (five fingers, no fused fingers), posture, and the
anti-text line as a requirement.

**7. Affirm the mouth/performance state for every shot, and write
per-second timelines.** Sung shots: the exact words quoted in the prompt
with delivery behaviour ("her jaw opening wide on the long notes", "head
tilting back slightly on the long notes"); non-sung shots close with
"Her mouth stays closed, face expressionless." Motion is specified in
explicit seconds ("At one second she opens her eyes… At four seconds she
turns her head…"), and in the evolved form every second of the timeline
states the performance state — including silence seconds, written out
("her mouth is closed; she blinks and looks out at us"). In a text-only
generator this is mouth/expression direction, and it survives the loss of
audio intact.

**8. Affirm identity every time; affirm action per shot — and spend
specificity asymmetrically.** The documented failure mode of the
affirmation method itself: pose/mood locks pasted into every take froze
the performance (FABLE's upright-head lock; repeated mood adjectives read
as "unhappy or menacing"). Canon = identity only, once per prompt;
movement and feeling are written per-shot as visible actions. Spend the
full canon on the lead only — everyone else stays deliberately vague,
silhouetted, or out of focus, so no second face competes (for a deliberate
double: "two identical copies of [canon]" — quantifier once, canon once).
And pair every verbose vehicle with Dead Sun's section-review: read the
long prompt in small sections before firing — unreviewed sections are
where the failures hide.

*Standing anti-text formula across the scene (rides with #6): stills end
"no text, no letters, no logos"; video requirements state "No on-screen
text, captions, subtitles or lettering appear." — with a declared empty
area composed into the frame when type will be added in post.*
