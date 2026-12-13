> **CANONICAL FOLDER: ~/workspace/research_notes/lilypads/boss_bee_-20261127/** (DA4 F6, 2026-11-27) — this folder is a split record for the same creator; the canonical study folder is the one named. Pointer only — nothing here was moved or deleted.

# STUDY — @Boss_Bee_'s "The fake body", and the prompt craft behind it

User order (Telegram, 2026-11-24 ~02:50 EST): the user shared
https://x.com/boss_bee_/status/2125111540689043846 with *"gotta learn
these bruh these prompts"* — study the prompts/craft behind this video
and bank what WuBu can steal and beat.

Artefact: @Boss_Bee_ ("Boss Baby 🌚🌝", 89,393 followers at fetch),
tweet text **"The fake body"**, posted 2026-11-24 06:17:28 UTC.
27,980 views / 193 likes / 83 bookmarks / 20 RT at study fetch.
Video: `video.mp4` in this directory — md5
`261168cf8755320b0dc8db16f72ba274`, 720×1280 vertical, 30 fps,
2,736 frames, 91.23 s, AAC audio.

Prior context read before writing: the Slopcannon skill's vehicle
template discipline, CONFORMANCE + ADHERENCE, and the DEADSUN
PROMPT-CRAFT FOLD; the deadsun prompt-craft study's §5 gap-analysis
format, which §F below follows.

---

## A. RETRIEVAL HONESTY BOX

**Retrieved:**
- The full tweet object via the FxTwitter API
  (`api.fxtwitter.com/status/2125111540689043846`): text, author
  block, metrics, and all four video variants. The video itself was
  downloaded in full from the direct twimg MP4 URL and read
  frame-by-frame (46-frame 2-second grid + full-res frames at every
  detected cut boundary + scene-detection passes at three
  thresholds).
- His profile via TwStalker (`twstalker.com/Boss_Bee_`, crawled
  2026-11-24 07:55 UTC): bio, and a timeline slice. The slice is
  dominated by retweets of Nigerian political/comedy accounts. His
  own recent original posts visible in the slice are a small series
  of AI cartoon videos with one-line titles: **"The Weak Dragon 🐉"**,
  **"The Weak Dragon 🐉 Part 2"**, and **"The fake body"** — i.e. he
  posts *serialised* AI cartoon episodes, in parts.
- His bio, verbatim: *"| Social Media Manager | Content Creator &
  Digital Storyteller ✨| DM for collabs/business only | Canva
  Designer | KOL"*. Location: "Somewhere beautiful 💥". **No website,
  no link-in-bio, no prompt pack, no store, no tool mention anywhere
  in the bio.**

**Not retrieved / does not exist in the reachable record:**
- Replies under the tweet: the FxTwitter thread/reply endpoint 404s
  (same limitation as the deadsun studies). The tweet shows 2 replies
  and 1 quote; their content could not be read.
- The FxTwitter user endpoint (`api.fxtwitter.com/Boss_Bee_`) returns
  404 "User not found" — profile data above is from the tweet's
  author block + TwStalker only.
- **No prompt text, no making-of, no tool/workflow disclosure by him
  was found anywhere reachable** — not in the bio, not in the visible
  timeline slice, not attached to the video posts. His video posts
  carry one-line titles and nothing else.
- **Attribution caveat (important):** the video itself carries a
  TikTok-style "+ Follow" button with a cursor hand burned into the
  bottom-right corner of every frame — the tell of a TikTok capture
  re-uploaded to X. And this account is already known to the
  research programme: WuBu studied @Boss_Bee_ on 2026-11-18 as
  node 1 of the "roach network" (report:
  ~/workspace/research_notes/lilypads/bossbee-20261118/report.md) and
  found a batched text-post engagement operation (~263 posts/day)
  that is **not a video, visual or AI creator — the few videos on
  the account are reposted clips**. The strong conclusion, labelled
  as inference from both studies: **"The fake body" is a reposted
  TikTok AI video, not his generation.** Everything in §C is
  therefore a reconstruction of the prompts behind the *video*, not
  a claim about his personal workflow. §D states this plainly.

---

## B. THE VIDEO READ

### B.1 What "the fake body" is

A 91-second episode of a 3D-cartoon college soap opera set in a
humanised SpongeBob universe — glossy Pixar-style 3D render,
vertical 9:16. The cast is the Bikini Bottom ensemble re-cast as
college students: a female sponge lead (yellow sponge skin with
pores, black 1950s pin-up hair, tattoo sleeves, white tank top,
black gym shorts, striped socks, white sneakers), a pink starfish
jock (Patrick-type, tank top, ripped jeans, chain), a small male
sponge student, a squirrel girl (Sandy-type) rebuilt as a
hyper-muscular gym rival with long braids, a shark girl, a muscular
red crab (Krabs-type), and background fish students.

**The concept:** the lead's body is *fake* — in the cold open she
holds up a pair of beige **padded butt-lifter shorts** and pulls them
on over her shorts, instantly gaining an exaggerated hourglass
silhouette. She rides the fake body through the school day —
strutting the hallway, collecting male attention — until the
squirrel rival, whose body is *real* (impossibly muscular), calls
her out. The climax is a gym reckoning: challenged to actually lift,
the lead strains at a loaded barbell in tears while it doesn't move.
The fake body gets her looked at; it cannot lift. The episode ends
mid-humiliation on a burned-in cliffhanger card: **"WANT PART
2...CUH?"**

**The centre effect** is not a transformation *within* a shot — the
"fake body" is a **costume/prop state**: padded shorts as a wearable
object, shown explicitly in the first shot (held up to camera, then
pulled on), after which the enhanced silhouette simply *persists* as
her character design for the rest of the episode. One recurring
effect gag supports it: at moments of panic her midsection flashes
**translucent pink X-ray**, showing cartoon intestines/sponge
innards — a visual "there's nothing real in there" punchline that
fires at ~68–72 s and again at the fountain beat.

### B.2 Shot list (scene detection at thresholds 0.35/0.18/0.08,
hand-verified against the frame grid)

| # | Time | Dur | Setup | What happens |
|---|---|---|---|---|
| 1 | 0.0–4.3 | 4.3s | Dorm room, full shot, window light | Lead holds the padded shorts up to camera (caption MY), pulls them on over her black shorts (PADDED) |
| 2 | 4.3–12.1 | 7.8s | Dorm, mirror two-shot (her back + reflection) | She admires the new silhouette in the mirror, hands on hips (ON, PEEP) |
| 3 | 12.1–15.4 | 3.3s | Dorm, face close-up | Direct-to-camera grin, hands raised — the "every dude" boast beat (EVERY, DUDE) |
| 4 | 15.4–~53 | ~38s | School hallway, multiple same-set setups (detector-blind cuts; verified on grid) | Strut past the boys (NEW); squirrel + shark gossip at lockers (THINK, THAT'S); starfish chats her up at the lockers (HEY, TO, AHEAD); squirrel steps in and confronts her face-to-face (HERE, TO); starfish tries to mediate; squirrel flexes both arms (GONNA) |
| 5 | ~53–62.5 | ~10s | Hallway, tighter three-shot | Squirrel pokes her nose, lecturing (A, BE); challenge issued: a squat battle to settle who's strongest |
| 6 | ~62.7–72.4 | ~10s | Gym, water fountain close-up | Lead sweating, panicking in internal monologue (COOKED); midsection flashes pink X-ray as she admits "my whole cake is literally foam padding" (GOD, SUPPOSED) |
| 7 | ~72.4–76 | ~4s | Gym wide, squat rack | **Wordless:** squirrel squats a barbell loaded with plates *plus the crab and a fish sitting on the plates*; crowd watches — the feat is performed in silence, dialogue resumes only to hand her the turn (NEXT) |
| 8 | ~80–85 | ~5s | Gym group shot | Squirrel poses with the crew; lead claps nervously at the edge |
| 9 | ~85–91.2 | ~6s | Gym, deadlift platform | Lead grips the loaded barbell, crying, straining — it doesn't move (GOD, SO); end card burns in: "WANT PART 2...CUH?" (MAMA) |

**Pacing math:** 9 editorial shots over 91.2 s → mean ≈ 10.1 s,
median ≈ 6 s. But the *experienced* cut rate is much faster than
the shot list suggests: setups change every ~4–8 s inside the long
hallway block, and the word-captions change every ~1–2 s. Effective
visual-change rate ≈ one change per 2–4 s; cuts per 30 s ≈ 3 hard
cuts, ~10+ setup/caption changes. This is **soap pacing, not
montage pacing**: long dialogue scenes carried by performance and
captions, the opposite pole from Dead Sun's 0.875 s median sermon.

### B.3 The caption/dialogue layer

Every frame carries **one word at a time** of the dialogue as a
bold white caption with black outline, bottom-centre — karaoke-style
word-at-a-time subtitling of the spoken track (the words observed,
in order: MY, PADDED, ON, PEEP, EVERY, DUDE, NEW, THINK, THAT'S,
HEY, TO, AHEAD, HERE, TO, A, GONNA, BE, COOKED, GOD, SUPPOSED, NEXT,
GOD, SO, MAMA). The caption text is *added in post* (crisp vector
edges, identical font throughout, sits over the Follow-button UI
layer inconsistently) — it is not generated in-video. The only
in-frame generated text is signage dressing (UCLA pennants, "Study
Hard" poster — short, common words, partially garbled at the edges:
classic model text). The end card "WANT PART 2...CUH?" is likewise
a post overlay in a different, heavier font.

### B.4 Audio

AAC track, dense performed dialogue: **43 lines in 91 s** (dual-
checkpoint ASR, §B.5), cast in distinct AI voices — female lead,
male starfish, female squirrel, background boys — all speaking the
same street-slang register ("kuh/cuh", "deadass", "on God", "no
cap"). The voices are generated (TTS/AI-voice class): perfectly
consistent casting across cuts, no room tone, no performance
bleed between speakers. The word captions (§B.3) track this track
word-for-word — they are the dialogue, subtitled in post, not a
narration layer. One stretch is deliberately wordless: the
squirrel's squat feat (~72–76 s) plays in silence before the
dialogue hands the lead her turn — the episode's biggest visual
gets no commentary at all.

### B.5 ASR transcript (Checkpoint A, large-v3; Checkpoint B
distil-large-v3 agrees near-verbatim — divergences are only the
slang spellings "kuh/cah" and "En garde/On God")

- [0.0] "Today is officially my first day on campus, kuh."
- [2.6] "Once I slide these padded lifter shorts on,"
- [4.9] "ain't nobody out here gonna say I got no cake."
- [8.2] "Ooh, peep how crazy thick I'm looking right now." / "Dead ass."
- [12.1] "Today, every single dude on the block gonna have his eyes glued on me, kuh."
- [17.1] (boys) "Damn, bro, kuh. Who the hell is that right there?" — "That's the new shorty, kuh. Transferred in today."
- [22.9] (squirrel + shark) "Who the hell does this stuck-up chick think she is, kuh? Why is every dude in this hallway only staring at her?" — "That's the new girl, kuh. Looks like she just walked in and stole the whole campus spotlight, no cap."
- [33.0] (starfish) "Ayo, what's good, gorgeous cuh? Run me your number real quick. I'm trying to get to know you way better, deadass."
- [38.8] (lead) "My number, cuh? Bet, cutie. Go ahead and lock it in right now, on God."
- [42.7] (squirrel) "Hold up, newbie cuh. You deadass out here flirting with my man right in my face on my mama?"
- [47.0] (lead) "Whoa, chill out, girl cuh. He literally walked up to me first, deadass."
- [50.1] (squirrel) "Oh, so you think you really all that, huh, cuh? Bet, let's see what you bout in a squat challenge."
- [55.5] "Today, the whole school gonna find out who's really the strongest, deadass."
- [59.1] (starfish) "Hey, yo, this showdown finna be straight cinema, kuh, no cap."
- [62.7] (lead, internal) "Oh, hell nah, I'm straight cooked, kuh. My whole cake is literally foam padding, on God. How the hell am I supposed to win a heavy squat battle like this, deadass?"
- [76.0] (squirrel) "Your turn up next, big booty newbie. Let's see what you really got, deadass."
- [80.9] (starfish) "Go ahead, shorty, kuh. With a body like yours, you finna clear this easy, on God."
- [85.1] (lead) "Of course, straight light work, kuh, no cap."
- [87.0] (lead, straining) "Wait a second, why the hell is this bar so damn heavy, kuh? I'm finished on my mama."

The writing itself is a prompt-craft datum: every line is short,
single-clause, and *does* something (boast, challenge, accuse,
deflect, dare) — dialogue written to be generatable and captionable
one word at a time.

### B.6 Model tells (visible in frames)

- **Look:** uniform glossy 3D "AI Pixar" render — soft subsurface
  skin, plastic hair with painted curl definition, shallow depth of
  field, warm window light. Consistent with the current
  image-to-video cartoon class (Kling/Veo/Seedance-tier i2v from
  generated stills), *not* with a hand-modelled 3D pipeline: surface
  detail (tattoo sleeves, sponge pores) re-renders slightly between
  setups while faces/outfits hold — the signature of per-shot
  generation from shared character reference stills.
- **Consistency pattern:** the lead's design (hair shape, tattoos,
  outfit, sock stripes) holds across 9 setups and 2 locations —
  too stable for text-only prompting; this is reference-conditioned
  generation (character stills or a character sheet fed per shot).
  Background characters vary more freely — they were prompted per
  shot, not referenced.
- **Mirror shot (shot 2)** renders a *correct, character-consistent
  reflection* — a known hard case; either a strong model or a
  curated best-of-many take.
- **Hands/props:** the padded shorts in shot 1 are held with a clean
  two-hand grip and readable foam-pad geometry — again suggesting
  the prop was designed in the *still* first and animated, not
  invented by the video prompt.
- **The X-ray flash** is a brief full-replacement of the midsection
  render (pink translucent anatomy) — most plausibly a separately
  generated effect still/clip or a prompted in-shot effect; its
  65–69 s detector flicker cluster shows it pulses rather than
  cross-fading.
- **No lip-sync precision demand:** mouths move in cartoon
  approximation; the word captions carry comprehension, not the
  mouths. Dialogue is almost certainly generated-voice or TTS laid
  over in post — nothing in the frames requires native audio
  generation.

---

## C. PROMPT RECONSTRUCTION — the prompts behind the video

**Everything in this section is RECONSTRUCTION, labelled as such.**
No prompt text by the creator is public (§A). What follows is the
most plausible prompt for each distinct shot/effect, inferred from
the frames, the consistency pattern, and the known grammar of the
current image-to-video cartoon class. The production shape the
evidence supports:

1. **Character stills first.** Each principal (lead, starfish,
   squirrel, shark, crab) was designed as a generated still (or a
   small sheet) in a text-to-image model, in a fixed style block —
   "3D Pixar-style render" class language — and that still (or a
   scene still composed from them) became the first frame /
   reference for each video shot.
2. **One generated clip per setup**, image-to-video, with a short
   motion/performance prompt — the video prompts are *behaviour*
   prompts riding on stills that already carry identity, wardrobe
   and staging.
3. **Voices + word captions + end card added in post** (CapCut-class
   edit): generated/TTS voices, auto word-by-word captions, series
   title card.

The style block that must sit inside every still prompt (reconstructed
from the uniform look):

> **[STYLE BLOCK — RECONSTRUCTION]** "3D animated movie render,
> Pixar style, glossy subsurface skin, soft cinematic window light,
> shallow depth of field, vertical 9:16"

### C.1 The lead's character-design prompt (the still that carries the series)

> **[RECONSTRUCTION]** "Full-body character design of a young adult
> female sea sponge college student, bright yellow sponge skin with
> visible round pores, black 1950s pin-up hair in glossy sculpted
> curls with a swirl fringe, big teal eyes with long lashes, red
> lips, full tattoo sleeves on both arms, white ribbed tank top,
> black gym shorts with white trim, white crew socks with two navy
> stripes, chunky white sneakers, standing pose, dorm room
> background — [STYLE BLOCK]"

Why this shape: her design is *feature-enumerated* (pores, tattoo
sleeves, sock stripes, swirl fringe) and every feature survives
every shot — that only happens when the features were enumerated
once, in the still, and then carried by reference. The video prompts
never re-describe her (see B.6: surface detail re-renders, features
don't drift).

### C.2 Shot 1 — the product reveal (0–4.3 s)

> **[RECONSTRUCTION — i2v motion prompt over a composed scene
> still]** "She holds up a pair of beige padded butt-lifter shorts
> to the camera, showing the thick foam pads, then pulls the padded
> shorts on over her black shorts and smooths them down; her
> silhouette instantly becomes an exaggerated hourglass. She poses,
> pleased with herself. Camera static, medium full shot."

Evidence: the prop is geometrically readable (two foam pads, waistband)
and the grip is clean — the still was composed *with* the prop in
hand; the video prompt only had to sequence hold-up → pull-on → pose.
The gag is staged as a **product demo**: object to camera first, then
worn, then the result pose. The caption MY (from "my padded…") lands
on the hold-up.

### C.3 Shot 2 — the mirror check (4.3–12.1 s)

> **[RECONSTRUCTION]** "Back view: she stands before a tall mirror
> admiring her new padded butt, hands on hips, turning slightly side
> to side; her reflection in the mirror smiles back at her, matching
> her pose. Warm dorm room, morning light."

Evidence: reflection is character-consistent and pose-matched — the
prompt explicitly assigns the reflection its own behaviour ("smiles
back, matching her pose") rather than hoping the model mirrors
correctly; or the take is a curated survivor. Either way the *shot
design* — character's back to camera, face carried by the mirror —
gets two readable faces' worth of performance out of one setup.

### C.4 Shot 3 — the boast close-up (12.1–15.4 s)

> **[RECONSTRUCTION]** "Close-up on her face: she grins wide with
> excitement, talking fast and proud to camera, hands gesturing up,
> eyes bright — [STYLE BLOCK]"

Evidence: direct-address performance beat; the caption pair EVERY /
DUDE marks it as the thesis line of the episode ("every dude…").
Prompted as pure affect + gesture, no staging content.

### C.5 The hallway block (15.4–~65 s) — one set, five prompt beats

The hallway is one location still-set re-used across beats; each
beat is its own clip from a composed still. Reconstructed beats:

> **Strut:** "She walks down a crowded school hallway with a
> confident swaying strut, chin up; students turn to stare as she
> passes; two guys walk behind her, stunned."
>
> **Gossip:** "Two girls by the lockers — a squirrel girl with long
> braids and a shark girl — watch her pass with jealous disgust,
> whispering to each other, arms crossed."
>
> **The chat-up:** "Leaning against the lockers, she giggles with
> her hands pressed to her cheeks, flirting; the tall starfish guy
> talks to her, gesturing, smug and pleased."
>
> **The confrontation:** "The muscular squirrel girl steps in close,
> angry, jabbing a finger, getting in her face; the sponge girl
> shrinks back against the lockers, nervous; the starfish guy steps
> between them with both hands raised, trying to calm it down."
>
> **The flex:** "The squirrel girl flexes both biceps hard, snarling
> proudly; the starfish guy laughs and points, impressed; the sponge
> girl watches, deflated."

Evidence: blocking is *relational* in every beat (who shrinks, who
mediates, who watches) — the prompts direct a small scene, not a
pose. Character entrances/exits are handled by cutting between
composed stills, never by asking one clip to do two beats.

### C.6 The X-ray flash (inside shots 6 and the fountain beat)

> **[RECONSTRUCTION — effect still + short clip]** "Her stomach
> turns translucent glowing pink like an X-ray, showing cartoon
> intestines and sponge insides inside her belly, while she clutches
> her head in panic, sweating — comedic anatomy gag."

Evidence: the effect replaces the whole midsection render and
*pulses* (detector flicker 65–69 s) — a dedicated effect generation
cut in over the base shot, or a prompted transformation the model
held only briefly. As a *prompt move* it is a named visual metaphor:
the body literally shown to be hollow/fake at the exact moment the
lie stops working.

### C.7 The gym reckoning (shots 7–9)

> **The real body:** "The muscular squirrel girl squats an enormous
> barbell loaded with weight plates, a red crab man and an orange
> fish guy sitting on top of the plates as extra weight; a crowd of
> students watches in awe; she stands up with it, straining then
> triumphant."
>
> **The fake body:** "The sponge girl grips a heavy loaded barbell
> on a deadlift platform, face crumpling, tears streaming, whole
> body shaking with effort — the barbell does not move at all; the
> starfish guy watches behind her, disappointed."

Evidence: the climax is a **matched pair of prompts** — same gym,
same apparatus, opposite outcomes. The joke is written as a contrast
in the prompt pair (sits-on-plates excess vs zero movement), not as
one long scene. "The barbell does not move at all" is the load-bearing
negative-space instruction: the performance is *failure*, held.

### C.8 What the reconstruction says about the pipeline

- **Text load lives in the stills; video prompts stay short and
  behavioural.** No video prompt above needs to exceed ~50 words,
  because identity, wardrobe, set and prop were all paid for in the
  image stage.
- **No lip-sync prompting at all.** Dialogue comprehension is
  outsourced to post captions; mouths are cartoon-approximate. The
  pipeline never spends prompt budget on phonemes.
- **Text-in-video is avoided, not solved.** The only in-frame words
  are short signage generics (UCLA, Study Hard) baked into the
  *still* stage where garbling is tolerable; every load-bearing word
  (captions, end card) is post.
- **The series is the prompt asset.** Character stills + style block
  + set stills are built once and amortised across episodes and
  parts ("The Weak Dragon", "Part 2", "The fake body" — same
  factory, different story seed).

---

## D. HIS METHOD — what is actually discoverable

**Plainly: nothing about tools, prompts or process is published by
him in the reachable record.** No prompt text, no workflow post, no
tool mention, no making-of, no sales page (§A). The only verbatim
words of his attached to this work are the one-line titles —
"The fake body", "The Weak Dragon 🐉", "The Weak Dragon 🐉 Part 2"
(TwStalker timeline, 2026-11-24) — and a bio that sells *social
media management*, not prompts: *"| Social Media Manager | Content
Creator & Digital Storyteller ✨| DM for collabs/business only |
Canva Designer | KOL"* (FxTwitter author block).

Two method facts *can* be stated from evidence, labelled as
inference:

1. **He runs (or curates for) a serialised episode factory**
   (inference from his own post pattern): numbered/parted cartoon
   episodes with cliffhanger end cards, posted as a series — the
   "WANT PART 2...CUH?" card inside this video is the retention
   mechanism, and his timeline shows the same pattern across titles.
2. **The X post is a re-upload of a TikTok artefact, and he is
   the aggregator, not the generator** (evidence: the burned-in
   TikTok Follow button + cursor in every frame; plus the
   2026-11-18 roach-network study of this same account —
   a text-post engagement operation whose few videos are reposted
   clips, with no attributable presence on TikTok itself). For
   WuBu's purposes the distinction doesn't change the work: the
   *prompts behind the video* (§C) are the study object the user
   ordered, and they are reconstructable from the artefact
   regardless of whose account pressed generate. What the
   distinction *does* change: there is no "his method" to interview
   or follow — the factory that made this is an anonymous TikTok
   pipeline, and its only publications are the episodes themselves.

---

## E. FORMS BANKED

1. **THE PROP CONFESSION** — the episode's lie is introduced as a
   physical product held up to camera in shot 1 (padded shorts,
   shown, then worn). The audience is never told the premise; they
   are *shown the merchandise*. Why it works: the prop is the plot —
   every later beat is just the prop meeting the world. WuBu use:
   shows (any episode built on a cheat/object opens with the object
   demo'd, not explained) and MV cold opens (the device/ritual
   object presented before the first sung line).
2. **THE REAL VS FAKE LIFT** — the climax is a matched prompt pair:
   the genuine article performs the feat with absurd excess (people
   sitting on the barbell plates), the fake attempts the same feat
   and produces *zero movement*, held in tears. Why it works: the
   verdict is delivered by physics, not dialogue — one success at
   150%, one failure at 0%. WuBu use: MV climax structure (hero line
   performed twice — the world doing it easily, the pretender
   failing it) and show endings (proof-by-attempt instead of
   proof-by-argument).
3. **THE X-RAY CONFESSION** — at the moment the lie stops working,
   the body flashes translucent and shows the hollow/fake inside.
   Why it works: it is the theme rendered as a one-frame visual
   metaphor, reusable as a running gag and a tell. WuBu use: the
   gentrification lore (msg 583) — invader characters flashing their
   "real" rendered inside for one beat; bumper sting (a character's
   X-ray flash as the 10-second button).
4. **THE MIRROR CHECK** — after any transformation, one beat of the
   character admiring themselves in a mirror, back to camera, face
   carried by the reflection. Why it works: vanity is performed, not
   narrated, and the shot doubles the character's screen presence
   in a single setup. WuBu use: MV transformation/restage beats
   (the BUFF PASS mirror check — the buff body admired before it is
   tested) and show vanity beats.
5. **THE PART-2 CARD** — the episode ends mid-humiliation, not on
   resolution, with a burned-in vernacular demand: "WANT PART
   2...CUH?" Why it works: the cliffhanger is phrased as the
   *audience's* sentence, in their slang — the comment section is
   pre-written. WuBu use: show episode endings (freeze + the
   audience's demand as the card, replacing neutral "to be
   continued") — pairs with HOLD ON's street-vote freeze: the vote
   question and the Part-2 card are the same mechanism in two
   registers.
6. **THE GOSSIP CUTAWAY** — the hallway strut is intercut with the
   two rivals at the lockers reacting in disgust. Why it works: the
   protagonist's triumph is *priced* by enemy reaction shots before
   the confrontation — status is established by witnesses, not by
   the hero. WuBu use: MV coverage (reaction witnesses for a sung
   boast) and shows (the room's verdict shown before the accused
   speaks).

---

## F. GAP ANALYSIS — his prompt moves vs WuBu's current practice

WuBu's current practice (from the skill): identity carried by a
frozen affirmation canon + stills-first adherence for likeness;
compact ≤60-word recipe as the likeness default; sung takes prompted
with timed performance windows, quoted lyric, transliteration, and
the DEADSUN fold (physical tells, spelled non-lexical sound,
frame-0 performance state); word-sync is the whole game — mouths
must actually perform the song; masters ride the Suno track; every
load-bearing word is burned-in karaoke; refusal telemetry per fire.

His pipeline (§C) is built for a different job — original cartoon
characters, no likeness checkpoint, no song to sync, dialogue
comprehension outsourced to captions — so most deltas are about
*where the prompt budget is spent*, not about copying his text.

### ADOPT (his practice beats ours; take it as-is)

| # | Delta | His evidence | WuBu weakness |
|---|---|---|---|
| A1 | **The PROP CONFESSION opening for story episodes** — the premise object is held to camera and used in shot 1, never explained in dialogue | Shot 1 (§C.2): the padded shorts *are* the episode; every later beat is the prop meeting the world | WuBu show episodes still sometimes open on situation/dialogue; the FIRST-3 block names a first line as plot action but has no named *object-demo* opening |
| A2 | **Matched prompt pairs for verdicts** — write the climax as two prompts, same set/apparatus, opposite outcomes (excess success vs held zero-movement failure) | §C.7: plates-plus-passengers squat vs the barbell that "does not move at all" | WuBu writes climaxes as single scenes; contrast is left to editing. A prompted contrast pair makes the verdict physical and survives any cut |
| A3 | **Series asset amortisation as a named plan line** — character stills + style block + set stills are built once and costed across the whole series, not per episode | §C.8: same factory across "The Weak Dragon", its Part 2, and this episode; consistency holds across 9 setups/2 locations | WuBu rebuilds panels per episode room (HOLD ON does keep panels, but the *set stills* and style block are re-derived per build); no ledger treats stills as amortised series capital |

### ADAPT (his idea, WuBu's constraints)

| # | Delta | Adaptation | WuBu weakness |
|---|---|---|---|
| B1 | **Short behavioural video prompts over designed stills** → extend the compact recipe's logic one stage later: for NON-sung, non-likeness story clips, the scene still carries staging/wardrobe/set and the video prompt shrinks to behaviour + one camera state (≤~50 words) | His i2v prompts (§C.5) never re-describe what the still shows (Dead Sun fold B3 already rules this for performance takes); apply it to dialogue-scene coverage too — but sung takes keep the full timed-window vehicle, because his pipeline pays no word-sync cost and ours pays all of it | Coverage/dialogue clips that re-describe the still dilute the motion instruction (W3 in the deadsun analysis) |
| B2 | **The X-RAY CONFESSION as a prompted effect beat** → a one-beat "inside reveal" for invader/lore material: the character flashes their true rendered inside at the moment the performance cracks | His effect (§C.6) is a dedicated effect generation cut over a base shot — WuBu does it as its own fire with the base take's last frame as reference, never as a hope inside a long prompt | WuBu's lore (msg 583: characters know they're inside the generation) is currently shown only by behaviour/pleading; there is no named *visual* tell for it |
| B3 | **The PART-2 CARD** → show endings keep the freeze + open question (HOLD ON law) but phrase the card as the audience's demand in the show's register, not as neutral information | His card is vernacular and first-person-plural ("WANT PART 2...CUH?"); WuBu's freeze questions are already the mechanism — this is a *wording/register* upgrade, tested on one episode before it becomes law | Freeze cards that read as production labels instead of audience sentences |

### REJECT-WITH-REASON (ours is load-bearing)

| # | His practice | Why WuBu does not take it |
|---|---|---|
| R1 | **No lip-sync prompting; captions carry comprehension** | WuBu's product is the sung performance itself (WORD-SYNC: the whole game). His mouths can be cartoon-approximate because a caption track retells the scene; an MV whose mouths approximate the lyric is the exact failure the user keeps rejecting. His caption layer is *post* — and WuBu already burns word-timed karaoke into every master, from the take's own performed audio, which his pipeline never measures |
| R2 | **Licensed-universe cast as the series engine** (SpongeBob ensemble re-cast) | His reach rides a borrowed universe. WuBu's network law is original home characters + invaders shown as occupation (msg 583), with likeness carried by the conformance machinery — importing a full licensed cast as *our* engine would invert the lore and the rights posture. The *structure* (ensemble soap, recurring cast, parted episodes) transfers; the cast does not |
| R3 | **Text-in-video left to the still stage's luck** (garbled signage tolerated) | WuBu's G2 law: generated clips carry no load-bearing text, ever; his garbled-edge posters are fine for a repost pipeline but WuBu ships masters where a misspelled wordmark is a hard QC fail (the "~ WuBu ~" hoodie rule). His tolerance is a function of his distribution, not a craft upgrade |

### AND BE BETTER — upgrades neither pipeline currently runs

1. **THE VERDICT PAIR, TIMED.** His matched pair (A2) is cut at
   soap pace. WuBu can run the same pair on the song's grid: the
   success performance lands on the hook's strong beat, the failure
   is held across the exact span the lyric brags about — the
   contrast becomes rhythmic, not just narrative. No caption track
   can do that; only a word-sync pipeline can.
2. **PROP CONFESSION, SUNG.** His prop demo is silent product
   theatre under a caption. WuBu's version: the premise object is
   presented *by the first sung line itself* — the singer holds it
   up on the word that names it (lyric-described detail as look
   spec, already house law for stills — extend it to the episode/
   MV cold open as a timed beat in the plan).
3. **AMORTISATION LEDGER.** His factory amortises stills silently.
   WuBu should ledger it: every series still (character, set, prop)
   gets a cost line and a use count across episodes, so the
   stills-first method's real price per finished minute is measured
   — the same telemetry discipline that settled compact-vs-canon,
   applied to the asset layer.
