# STUDY — @deadsun_0's PROMPT CRAFT, and the delta for WuBu's Slopcannon

User order (Telegram, 2026-11-24 ~02:05 EST): *"learn how to prompt to make
ours more like theres and be better."*

Scope: his prompting method specifically — what his prompt text looks like,
how sung performance is prompted (by him and by the wider scene), where
prompt length pays and where it hurts, and a concrete ADOPT / ADAPT /
REJECT-WITH-REASON delta against WuBu's current vehicle practice as written
in `~/workspace/custom-skills/slopcannon/SKILL.md`.

Prior studies read in full before any new research:
- `~/workspace/research_notes/lilypads/deadsun_0-20261109/report.md`
- `~/workspace/research_notes/lilypads/deadsun-algo-20261124/STUDY.md`

## Retrieval honesty box

- **Retrieved:** the full text of the one prompt he has published verbatim
  (via the FxTwitter API, status 2119223977310871804); the text of his
  method posts (2118765357083115796, 2115249397101429220, the sermon post
  2125061682099900809); his current profile page via TwStalker (a fresh
  reply on MV length/retention was visible there); the LTX official
  prompting guide; two LTX-2.5 prompt guides; the Atlas Cloud
  Seedream+Seedance MV workflow guide; the ClipDance Seedance 2.0 MV
  guide; Seedance 2.5 prompt guides (eroq, OyeFilmy, ClipDance); the
  Suno.bi Seedance 2.0 Fast guide summarising ByteDance's official 2.0
  grammar; PixVerse's tested prompt-length findings; a Wan adherence
  guide.
- **Not retrieved:** replies/threads under his posts (the FxTwitter thread
  endpoint 404s, as in the 2026-11-24 sermon study); his YouTube video
  list (the channel page fetch returned metadata only — no making-of
  content could be confirmed or read); any Discord/Patreon/blog — none is
  linked from his profiles; his Seedance prompts themselves — he has
  described their length and his review discipline but has **never
  published a full Seedance prompt** in anything reachable. Every claim
  about his Seedance prompt *contents* below is therefore inference from
  his stated method + his outputs, and is labelled as such.
- **Said vs inferred discipline:** §1 is what he SAID (verbatim quotes,
  sourced). §2 is what his outputs SHOW (inference, labelled). Nothing in
  §1 is paraphrase dressed as quote.

---

## §1. What he SAID — his prompt text and his stated method

### 1.1 The one prompt he published in full (LTX, text-to-video)

Posted as a reply, 2026-11-08, with the framing: *"It was LTX text to
video but it might work with a different model."* The 2026-11-09 study
recorded that it *"only took 3 tries."* The clip is a crude gag; the
prompt's *craft* is what matters here, so the framing sentence, the
vocalisation spelling, and the camera sentence are quoted verbatim and
the escalation beats are characterised structurally. Full text lives at
the source.

Source: https://x.com/deadsun_0/status/2119223977310871804
(via https://api.fxtwitter.com/status/2119223977310871804)

Verbatim, the opening framing sentence (~25 words):

> "A fixed medium shot of a woman lying face-up on a massage table,
> wearing a simple tank top and shorts, arms relaxed at her sides."

Verbatim, the vocalisation — the sound itself, spelled phonetically,
inside quotation marks, mid-sentence:

> "She lets out long, comical ghost-like moans that wobble and break
> with every vibration — "Ooooooh… ahhhhh… ooooooh…" — her voice
> shaking and rising as her body rocks."

Verbatim, the closing sentence — the only camera instruction in the
prompt, placed LAST:

> "The camera stays completely locked off for the entire shot."

Structural read of the whole (~120 words, one paragraph):
1. **Framing + subject + wardrobe + pose** in sentence one. No style
   adjectives, no lens, no lighting block.
2. **Escalation written as prose beats in order**: a sudden start, a
   rhythmic action that "grow[s] harder and faster," a physical peak
   (back arches, mouth opens wide), one shouted quoted punchline.
3. **The non-lexical sound is spelled** ("Ooooooh… ahhhhh… ooooooh…")
   and its *behaviour* is described ("wobble and break," "shaking and
   rising") — the prompt directs the voice, not just the words.
4. **Camera is one sentence, at the end, stated as a state** ("stays
   completely locked off"), not a move list.
5. No negative list, no footer, no identity block — because the
   character is invented inside the same paragraph that animates her.

This is the only complete prompt text of his in the public record found
by this study. Note what it is NOT: it is not thousands of words.

### 1.2 His stated method (from his posts and replies)

Verbatim, his most-saved post (100 likes, 86 bookmarks at fetch):

> "AI dialogue in H3 and Seedance sounds flat. LTX audio fixes it."
> — https://x.com/deadsun_0/status/2118765357083115796

Verbatim, on his local stack:

> "Made with the newish FastH3 workflow locally in ComfyUI"
> — https://x.com/deadsun_0/status/2115249397101429220 ("The Swirl in
> the Glass")

From his replies, as recorded in the 2026-11-09 study (TwStalker read;
quotes are his words as captured there):

- On Seedance prompt length and review: prompts run to **"thousands of
  words"**; **"I've had so many problems come up from not reviewing
  small sections of a long seedance prompt. It's painful."**
- On LTX prompt length, the opposite pole: LTX prompts **"don't even
  have to be that long."**
- On storyboards: **"Nope, no storyboards. I know I should but I try to
  let the AI decide what to show. If there's a certain shot I need,
  I'll put it in the prompt."**
- On his open pain: **"The scene and character consistency is still
  what drives me insane even for just a 30 sec short."**
- On LTX close-ups: a **"weird plastic look unless you use heavy grain
  or some filters."**
- On audio roles: **"For music videos, you just use the audio clip for
  the music. This is strictly for dialogue/voices"** (of generated
  audio) — the song stays the song; generated audio is a voice/foley
  tool only. Same law as WuBu's.
- On local economics: **"It drives me mad. That's why switched to doing
  mostly local. Lots of bad generations are wasted credits."**

New this study — a reply visible on his TwStalker profile page
(2026-11-24 read), his retention economics, verbatim:

> "Yeah it's all good if you have an original song and want to complete
> the video for it...that totally makes sense. I'm more about
> experimenting with different ideas and mixing it up. But it would
> take me a few days to make a 4 minute video and for something like
> this, it would get boring and repetitive pretty quick. Average watch
> time only 12 sec and 11.5% completion rate."
> — via https://twstalker.com/deadsun_0 (reply in profile timeline)

That number — **12-second average watch** — is the economic fact under
his whole form: 30-second pieces, frame-1 intensity, no slow build. His
prompting serves a retention curve, not a song-length obligation. WuBu
ships full songs; the transfer is about *where intensity lives inside a
take*, not about duration.

### 1.3 What he has NOT published

No Seedance prompt text, no ComfyUI workflow file/screenshot, no
prompt for the sermon video, and no statement of which model generated
the sermon. Anyone claiming to quote "his Seedance prompt" is inventing
it. What follows in §2 is reconstruction from the artefact, labelled as
such.

---

## §2. What his outputs SHOW (inference, labelled)

### 2.1 The sermon video as a prompt artefact

The sermon study established the shape: one locked-off extreme-CU
preacher setup, congregation cutaways on a metronome grid, a ~6.5 s
held melisma on one word, a spent collapse button. Read as prompting
evidence (INFERENCE — the generating prompt is not public, and the
generating model is not stated):

- **The performance was prompted as behaviour, not as plot.** Sweat and
  a forehead blood trickle are present from frame 1 — a *state*, the
  kind of physical-evidence detail the LTX/Seedance guides say to
  write ("eyes glossy, jaw tight, a breath held" — §3.2). A prompt
  that said "an emotional preacher" does not produce a man already
  bleeding at frame 1; a prompt that describes what the performance is
  *doing to his body* plausibly does.
- **Call-and-response was almost certainly generated as separate
  performances and married in the edit** (the 2026-11-24 study's
  read: lead and choir "feel separately produced"). That matches his
  stated model-role split and matches WuBu's one-singer-per-prompt
  law — the response is its own take, not a speaker switch inside one
  generation.
- **The melisma is a prompted shape, not an edit trick.** One word
  held ~6.5 s while cutting alternates around it. In prompt terms
  that is the §1.1 vocalisation move at lyric scale: the held sound
  is the content of the window, and the prompt's job is to describe
  its behaviour (rising, breaking, wailing) rather than more words.

### 2.2 The pattern across both artefacts

His two readable artefacts (the LTX gag prompt; the sermon) share one
grammar: **a single performance, described as an escalating sequence
of physical beats in prose order, with the sound spelled, and the
camera reduced to one held state.** Everything else in his stated
method (thousands of words, section review) is about *managing* that
grammar at Seedance scale — the grammar itself is compact.

---

## §3. Performance prompting — the wider scene

### 3.1 LTX's official prompting doctrine (his audio model's own guide)

Source: https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide
and https://staging.ltx.io/blog/ltx-2-5-prompt-guide

- Six elements: establish the shot → set the scene → describe the
  action → define the character(s) → camera movement → **describe the
  audio** (ambience, music, speech, singing; dialogue in quotation
  marks; language/accent named).
- Single-shot form: **one flowing paragraph, present tense, ~4–8
  descriptive sentences.** Dialogue-heavy scenes may go screenplay
  style, same fundamentals.
- **"Express emotion through physical cues, not abstract labels"**
  (LTX-2.5 guide, verbatim). Action is "the single most important
  element" and belongs at the front; a bare noun phrase "returns a
  near-static clip" (deAPI LTX-2.5 guide,
  https://deapi.ai/blog/ltx-2-5-prompting-guide-multi-shot-scenes-native-audio-and-prompts-that-actually-cut).
- Audio is generated jointly with picture, so the audio sentence is a
  real instruction: name concrete sources; **"Never ask for a sound
  with no visible cause."**
- LTX-2.5's duration predictor "sizes the clip to the action you
  describe and times it as written" — prose pacing IS timing on his
  stack. (WuBu's tool has no such contract; WuBu times in assembly.
  The transferable part is the habit: write beats in the order and
  proportion you want them performed.)

### 3.2 Seedance emotion/performance cues (workflow literature)

Source: https://www.atlascloud.ai/blog/tips/seedream-seedance-mv-workflow

- The image-to-video motion prompt "decides whether the clip performs
  or just moves."
- **"Write the emotion as physical evidence, not a label: 'eyes
  glossy, jaw tight, a breath held' animates later, while 'sad'
  flattens into a stock expression."**
- Visible emotion = **physical tells with timing**: "her eyes close
  on the sustained note, a single tear at the outer corner" — the tell
  is pinned to the musical event, not floated as mood.
- Lip-sync reads when the prompt names **language + vocal style**
  ("she sings a slow ballad in Mandarin, soft breathy voice") —
  phoneme-level sync needs to know what is being sung and how.
- Character block discipline from the same guide: one sentence,
  **40–60 words, reused verbatim** in every keyframe prompt for the
  project; "Change a word and you risk casting a stranger." (Compare
  WuBu's canon: same instinct, far larger block, likeness-grade.)
- One camera move per clip: "Stacked camera moves fight each other
  inside 15 seconds."

### 3.3 Seedance MV production guides (beat/lip-sync practice)

Source: https://clipdance.ai/blog/seedance-2-music-video-guide

- Lip-sync narrative template, verbatim skeleton: `A [character
  description] sings the lyric "[lyric text]" with [emotion]. [Scene
  + environment]. [Camera move]. Lip-synced singing, [language]
  vocals.`
- Measured caveats: lip-sync quality **drops on extreme close-ups**
  (the model must commit to readable phoneme shapes) and on
  rapid-fire rap (consonant attacks get smoothed); moderate-tempo
  singer-style vocals work best. Pull back to medium/three-quarter
  for hard lines.
- The i2v warning, verbatim in substance: a top failure is "using
  image-to-video first-frame mode and your prompt re-describing
  what's in the image… in i2v mode, only describe the *motion*, never
  the subject."
- On length with an audio anchor: **"Don't write Seedance 2.0 music
  video prompts in 5 paragraphs. Front-load the hook idea, name the
  audio reference explicitly, then describe motion. Long prompts
  cause the model to ignore the audio anchor."**

Source: https://suno.bi/en/blog/seedance-fast-prompt-guide (summarising
ByteDance's official Seedance 2.0 prompt grammar)

- 2.0 responds to **Shot 1 / Shot 2 / Shot 3** sequencing; precise
  second timestamps are officially **unstable** on 2.0 ("does not
  respond to timestamps and only responds to shot numbers"); assets
  are bound by type and number (@Image1…); the only officially
  endorsed negatives are for subtitles and audio (`No subtitles`,
  `No BGM`).

### 3.4 Seedance 2.5 long-take guides (where his length lives)

Sources: https://eroq.ai/blog/seedance-2-5-prompt-guide,
https://oyefilmy.com/blog/seedance-2-5-prompt-guide/,
https://clipdance.ai/blog/seedance-2-prompts-guide

- Long takes are written as **beats in order**, joined by *then / as /
  a moment later / by the end* — "one frozen description stretched
  over twenty seconds is what makes a long render drift."
- Pacing rule of thumb: **one beat every 4–6 seconds**.
- **End every shot on a visible state**; "a shot with no end tends to
  drift or cut early" (OyeFilmy).
- Platform prompt caps are real: ~**2,200 characters on Seedance
  2.0 routes, ~4,000 on 2.5** (OyeFilmy/ClipDance tooling). "Thousands
  of words" therefore lives on local/composer surfaces, not hosted
  routes — length is partly a *local-stack affordance*, not a
  universal virtue.
- 2.5 skeleton ends with a **consistency block** (identity, count,
  clothing, prop ownership, direction, audio, exclusions) — the same
  bookend instinct as WuBu's closing re-affirmation + {END} footer,
  arrived at independently.

### 3.5 Prompt-length evidence (cross-model)

- PixVerse's tested fixes (same-setup A/B generations across current
  models): **"Longer Prompts Produce Worse Output, Not Better"** —
  "The first sentence carries the most control, while later details
  can become weak suggestions that compete with each other."
  https://pixverse.ai/en/blog/ai-video-prompt-guide-7-tested-fixes
- A Wan-focused adherence guide reports 15–25-word prompts adhering
  best for simple single-action T2V shots, with >40 words introducing
  misread elements — a narrow test on simple shots, useful as a
  dilution data point, NOT as a music-video rule.
  https://wanvideogenerator.com/blog/why-ai-video-doesnt-follow-prompt-guide
- Cliprise's length tests: past "useful signal," extra tokens become
  "token noise" — drift up, adherence down, especially across
  multi-model stacks.
  https://www.cliprise.app/learn/guides/best-practices/prompt-length-optimization-short-vs-long-prompts

---

## §4. THE LENGTH MAP — where length pays, where it hurts

His practice only looks contradictory ("thousands of words" vs a
~120-word published prompt) until it is sorted by **model and job**:

| Where length LIVES in his work | What the length is spent on | Evidence |
|---|---|---|
| Seedance, text-to-video, original faces | Performance beats in prose order, world detail, audio direction — the prompt must invent AND animate everything | His stated thousands of words + section-review pain (§1.2) |
| LTX, text-to-video | One paragraph: framing, escalation beats, spelled sound, one camera state | His published prompt (§1.1); his "don't even have to be that long" |
| Any model, image-to-video | Motion/performance only — the still already spent the identity words | ClipDance i2v warning (§3.3); Atlas: the motion prompt "decides whether the clip performs" |

**Length PAYS when:**
1. The prompt is the only carrier — T2V with no conditioning still:
   every unstated element is a dice roll he must either accept
   (loose mode) or pay words to fix.
2. It is spent on **performance beats in order** (what happens, then
   what happens) — beats are the one category every guide agrees the
   model follows (LTX: action first; 2.5: beats joined by *then*).
3. It is spent on **sound**: spelled vocalisation, named vocal style
   + language, foley with a visible cause. Audio is jointly
   generated on his stack; undescribed audio is invented audio.
4. The writer **section-reviews** it. His own testimony: unreviewed
   sections are where his failures hid. Length without review is how
   he describes his *pain*, not his success.

**Length HURTS when:**
1. It re-describes what a reference already shows (i2v dilution —
   ClipDance §3.3) or restates identity past the point of saturation:
   cross-model tests show later details *compete* rather than
   reinforce (PixVerse §3.5).
2. It buries the one instruction that matters — first-sentence weight
   is the most replicated finding in the length literature.
3. It fights an audio anchor (Seedance beat-sync: long prose → the
   model drops the audio, ClipDance §3.3).
4. It exceeds platform caps (~2,200 chars on hosted Seedance 2.0) —
   truncation is the crudest dilution of all.
5. **It enlarges refusal surface on likeness work** — WuBu's own
   telemetry, which he never faces because his faces are originals:
   MV-33 S05's doublet line refused across every input class while
   the same scene without it landed (checkpoint record); MV-30/31-era
   panel-sheet fires landed 17/46 vs the description-only era's
   31/35. WuBu's refusal-learning amendment also found text load is
   *not* the dominant variable (the run-4 A/B flipped exactly one of
   six) — so length is a real but second-order cost on WuBu's stack,
   to be budgeted, not feared.

**The honest asymmetry:** his length is safe because (a) his faces
are original characters — no likeness checkpoint reads his text,
(b) he generates locally with no per-fire budget wall, and (c) he
section-reviews. WuBu's likeness fires satisfy only (c). Therefore:
*his length transfers as a budgeting discipline, not as a word
count.*

---

## §5. GAP ANALYSIS — his practice vs WuBu's current vehicles

WuBu's current practice (from the skill): fixed-order singing prompts
with timed performance windows and quoted lyric twice; articulation
clause (jaw/lips mechanics); mood adjectives managed by ban-list;
identity carried by a frozen affirmation canon restated in full for
likeness (compact ≤60-word recipe as the current default after the
MV-31 A/B); stills-first adherence; per-second mouth-state timeline;
section-review of long vehicles; refusal telemetry per fire.

Named WuBu weaknesses the deltas address:
- **W1 — Flat performed affect.** WuBu's performance language is
  articulation mechanics + banned mood words. The skill itself warns
  that repeated mood words froze performance in a documented case
  ("IDENTITY SATURATES; POSE AND MOOD DO NOT"). Takes pass G7 on
  words while reading stiff — there is no house vocabulary for
  *emotion as physical evidence*.
- **W2 — Non-lexical sound is unprompted.** Transliteration covers
  lyric words only. Held notes, melisma, chants and wails are left to
  model invention at fire time and to warp math at assembly (the
  silent-span/held-note failure family in WORD-SYNC).
- **W3 — Identity text rides where the still already carries it.**
  Canon restated in full in every likeness vehicle is house law, but
  the i2v literature says re-description dilutes the motion
  instruction; WuBu's own A/B says text load is second-order — the
  open question is *allocation*, and it is currently unmeasured per
  fire (grammar fields are not in the telemetry set).
- **W4 — No sanctioned answer-take grammar.** House law: one primary
  singer per prompt, never switch speakers mid-clip (correct). But
  call-and-response material is planned as ordinary next scenes;
  there is no named pattern for the *response* as a designed
  performance (matched frame/light, the call heard off-screen, the
  answer performed) — the sermon's entire engine.
- **W5 — Section-review is identity-focused.** The canon section's
  review pass checks drift-prone detail; nobody reads the
  *performance sentences* alone pre-fire. His stated #1 prompt pain
  (unreviewed sections) maps to WuBu's least-reviewed section.
- **W6 — Frame-0 performance state is implicit.** FRAME 0 IS THE PEAK
  IMAGE covers composition; the preacher is mid-testimony, bleeding,
  at frame 1 — performance *state*, not just image. WuBu's BLAM law
  is visual; sung takes can still open at resting affect and warm up
  inside the window the audience judges first.

### ADOPT (his practice beats ours; take it as-is)

| # | Delta | His evidence | WuBu weakness |
|---|---|---|---|
| A1 | **Spell non-lexical vocalisation phonetically in quotes** inside the performance window — held notes, melisma, wails, chants get spelled sound + behaviour ("wobble and break," "shaking and rising"), exactly as lyrics get transliteration | His published prompt (§1.1); the sermon's 6.5 s one-word melisma (§2.1) | W2 |
| A2 | **Emotion as physical tells with timing** — replace mood adjectives AND pure jaw-mechanics in the performance sentence with 1–3 body tells pinned to musical events ("eyes close on the held note," "jaw tight, a breath held before the line") | His frame-1 sweat/blood state (§2.1); corroborated independently: LTX guide "physical cues, not abstract labels" (§3.1), Atlas tell table (§3.2) | W1 |
| A3 | **Performance-section review as a named pre-fire pass** — read the vehicle's performance sentences alone, in order, before firing; a section nobody read does not fire | His "problems come up from not reviewing small sections… It's painful" (§1.2); WuBu already section-reviews identity — extend the same discipline to the performance block | W5 |
| A4 | **Frame-0 performance state** — the first frame of a sung take is mid-performance (mouth open on the first word, tell already on the face), stated in the vehicle as a performed state, not only a peak composition | Sermon frame 1 (§2.1); his 12 s average-watch economics (§1.2) | W6 |

### ADAPT (his idea, WuBu's constraints)

| # | Delta | Adaptation | WuBu weakness |
|---|---|---|---|
| B1 | **Long-form beat prose → a budgeted PERFORMANCE PARAGRAPH.** His thousands of words become: one continuous present-tense prose paragraph of beats (joined by *then/as*), one visible end state, used only for performance-escalation scenes (testimony, climax, sermon-shaped slots) — budgeted separately from identity text, and never pasted into likeness carriage, where the compact recipe stays default | Length follows the job (§4); end-state habit from §3.4; WuBu's per-second timeline stays the timing authority, the paragraph carries *behaviour* | W1, W2 |
| B2 | **"Let the AI decide the shot" → constraint-only camera for insert/motion kinds.** For non-likeness inserts, drop the LOOK BLOCK camera sentence to a single constraint (locked-off, or one named move) and let framing float, curate hard after. Never for lips or likeness kinds | His loose mode (§1.2) + WuBu's existing loose-mode candidate for visual slots; his own consistency pain (§1.2) marks the boundary | Coverage slots that read over-directed/static |
| B3 | **Model-role split → role split inside the vehicle.** His picture/audio model split becomes WuBu's allocation rule: still carries identity, prose carries performance, assembly carries timing — so in i2v performance takes, prose stops re-carrying identity beyond the existing short-form triad re-affirmation, and the saved words move to tells/beats | ClipDance i2v rule (§3.3) + WuBu's distance-scaled canon (already half-does this); his split (§1.2) is the principle, WuBu's single tool is the constraint | W3 |
| B4 | **Call-and-response → the ANSWER-TAKE pattern.** Response scenes are designed as their own vehicles: matched light/framing declared, the call quoted as off-screen audio using WuBu's existing timed off-screen form ("From X to Y an off-screen voice calls…; [NAME]'s mouth stays closed during it"), then the answer performed with its own tells. Two singers never share a prompt | Sermon structure (§2.1); his separately-produced response (§2.1 inference); WuBu's off-screen timed form already exists in the skill's mouth-state rules | W4 |

### REJECT-WITH-REASON (ours is load-bearing)

| # | His practice | Why WuBu does not take it |
|---|---|---|
| R1 | **No storyboards; the AI decides the shot** — for likeness work | His faces are originals, and even so his own stated #1 pain is character consistency "even for just a 30 sec short" (§1.2). WuBu's stills-first adherence (msg 861) is lab-earned law: drift lives where description is silent, and a defect baked into a still survives every vehicle. Importing his weakest axis to fix our strongest one is backwards. (Adapted for inserts only, B2.) |
| R2 | **Thousands-of-words vehicles as a default** | Hosted-route caps (~2,200 chars), first-sentence dilution (PixVerse tests), audio-anchor loss (ClipDance), and WuBu's refusal surface on likeness text (MV-33 S05) all price length per job. His length is underwritten by original faces + local generation + review; two of three don't hold here. Length becomes a budget with a named job (§4), not a default. |
| R3 | **LTX audio as the vocal-performance fix** (literal route) | WuBu masters on the Suno track by user law; generated clip audio is never the soundtrack. The *principle* — separate the vocal-performance job from the picture job — already lives in WuBu law (take audio is the alignment authority, msg 968) and is strengthened via B3/A1, not via a second audio model WuBu's tool doesn't expose. |

---

## §6. AND BE BETTER — upgrades neither he nor WuBu currently runs

1. **THE PERFORMANCE SCORE (planned intensity curve, QC'd).** At plan
   time, every sung scene gets a 3-point performed-intensity curve —
   entry state, peak word, exit state — plotted from the song's
   measured energy (WuBu already runs tempo/energy analysis at
   intake). At QC, the take's own audio envelope + a frame read are
   graded against the *curve*, not just the words. His sermon's curve
   (testimony → lament → remedy → response → melisma → collapse) is
   currently an intuition; WuBu measures words, warps and refusals
   but never whether the performed intensity shape matches the plan.
   This names W1 as a measurable gate instead of a taste argument.
2. **A NON-LEXICAL VOCAL MAP at intake.** Alongside LYRIC_TIMELINE,
   produce a per-song map of every held note, melisma, chant, wail
   and ad-lib with durations (from ASR + energy), each assigned a
   spelled vocalisation (A1) and a planned visual treatment. His
   climax is a non-lexical event; WuBu's timeline tracks only words,
   so WuBu discovers its hardest timing material late, in assembly,
   as silent-span flags and held-note warp problems.
3. **PROMPT-GRAMMAR TELEMETRY.** Extend TAKE_HISTORY's refusal
   telemetry with grammar fields per fire: prose-beats vs
   windowed-seconds form, tell count, vocalisation spelled (y/n),
   identity-text words vs performance-text words. His method is
   folklore transmitted in replies; WuBu's ledger discipline can turn
   prompt craft into the same kind of dataset that already settled
   the compact-vs-canon question — including finally measuring W3's
   allocation question instead of re-arguing it.
4. **RESPONSE-FIRST PLANNING for call-and-response hooks.** Plan the
   answer/cutaway takes *before* the call takes for hook sections:
   his edit lands the sleeping man exactly ON the word "morning" —
   the reaction is the retention beat, and the singer's take is the
   one that can flex in assembly. WuBu plans singer-first always and
   covers reactions opportunistically; inverting the order for
   response-shaped hooks makes the cut's joke/answer land by
   construction.
5. **A PROMPT LINT (automated section-review).** A pre-fire script
   over every vehicle: flag mood adjectives with no physical tell,
   more than one camera move, quoted-line count over the scene's
   budget, missing end state, identity/performance word ratio over
   the scene kind's budget. He reviews by eye and calls it "painful";
   WuBu has the tooling culture to make the checklist part a gate
   that runs in seconds, leaving human review for the sections that
   actually need eyes (A3).

---

## Sources consulted

His words / artefacts:
- https://x.com/deadsun_0/status/2119223977310871804 (full LTX prompt;
  via api.fxtwitter.com)
- https://x.com/deadsun_0/status/2118765357083115796 ("LTX audio fixes
  it"; via api.fxtwitter.com)
- https://x.com/deadsun_0/status/2115249397101429220 (FastH3 post; via
  api.fxtwitter.com)
- https://x.com/deadsun_0/status/2125061682099900809 (the sermon post;
  via api.fxtwitter.com)
- https://twstalker.com/deadsun_0 (profile + fresh replies, 2026-11-24)
- Prior studies: research_notes/lilypads/deadsun_0-20261109/report.md;
  research_notes/lilypads/deadsun-algo-20261124/STUDY.md

Scene / vendor guidance:
- https://docs.ltx.io/api-documentation/implementation-guides/prompting-guide
- https://staging.ltx.io/blog/ltx-2-5-prompt-guide
- https://deapi.ai/blog/ltx-2-5-prompting-guide-multi-shot-scenes-native-audio-and-prompts-that-actually-cut
- https://www.atlascloud.ai/blog/tips/seedream-seedance-mv-workflow
- https://clipdance.ai/blog/seedance-2-music-video-guide
- https://suno.bi/en/blog/seedance-fast-prompt-guide
- https://eroq.ai/blog/seedance-2-5-prompt-guide
- https://oyefilmy.com/blog/seedance-2-5-prompt-guide/
- https://clipdance.ai/blog/seedance-2-prompts-guide
- https://pixverse.ai/en/blog/ai-video-prompt-guide-7-tested-fixes
- https://wanvideogenerator.com/blog/why-ai-video-doesnt-follow-prompt-guide
- https://www.cliprise.app/learn/guides/best-practices/prompt-length-optimization-short-vs-long-prompts

WuBu practice read for the gap analysis:
- ~/workspace/custom-skills/slopcannon/SKILL.md (text-only sung-timing
  discipline; vehicle template + LOOK BLOCK; CONFORMANCE + ADHERENCE
  canon; checkpoint/compact-recipe sections; REFUSAL-LEARNING
  AMENDMENT)
