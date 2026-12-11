# STUDY — @pur_chos post 2128403298403381365: "The 150-Kilo Test" (fat-suit fiancé melodrama)

Lean lilypad study, user-sent 2026-12-04. Claim classes: **[PUBLISHED]** post/account data, **[MEASURED]** from the artefact on disk, **[INFERRED]** reading, stated as such.

## Who / the work in numbers

- **@Pur_chos** ("Ai TrendPlay", 10,394 followers at fetch) **[PUBLISHED]**. New account to us. The post carries **no caption text at all** — the video is the whole post **[PUBLISHED]**.
- Posted 2026-12-03 08:17:44 UTC; at fetch (~25 h later): **93,000 views / 334 likes / 127 bookmarks** — bookmark:like 0.38, save-heavy for a melodrama **[PUBLISHED]**.
- Artefact `video.mp4`: md5 `97aa55a465cdfaa7a955daec7ecdea35`, 8,753,140 B, **720×1280, 24 fps, 73.77 s**, AAC audio, integrated loudness ≈ −14.6 LUFS **[MEASURED]**.
- Authorship: in-frame watermarks read **"FruitStories_1"** and **"Made with TrendStory.io"** throughout — an app-generated story video (same tool class as the Cantina and TrendStory pieces studied before); @Pur_chos is the carrying account **[MEASURED]**, the "FruitStories" line is the maker brand **[INFERRED]**.
- Speech: single-checkpoint ASR (distil-large-v3, `asr_one.json`), 27 segments, ~200 words ≈ **160 wpm of acted dialogue**, cross-checked against the burned-in word-by-word captions visible in the frame grid **[MEASURED]**. No narration voice — all dialogue, all in scene.

## What happens (beat by beat, from ASR + grid)

1. **0–5 s — the premise is a test, stated by the tester.** Elena, a model in a fat suit, to camera/friend: *"I'm a model, but my fiancé believes I weigh 150 KG. Tonight, I'll find out if he truly loves me."* The red puffer suit she wears in frame 1 IS the disguise — the premise is worn on the body.
2. **9–18 s — public defence #1 (the friend).** On the street, the fiancé Adrian's friend points and laughs: *"Bro, is that your fiancé? Did you lose a bet or something?"* Adrian: *"Leave her alone."*
3. **15–33 s — public defence #2 (the mother, at dinner).** The mother-in-law, at a loaded dinner table: *"Adrian, aren't you ashamed of yourself? Are you going to finish all the plates too?"* Adrian stands up for her: *"Mom, you're talking to my future wife. Show her some respect."* The mother delivers the status line: *"My son deserves a woman he can show off. Not someone like that."* Elena answers it herself: *"Your son loves me, just the way I am, ma'am."*
4. **33–40 s — the verdict, then the ad.** Elena, privately: *"He defended me in front of his mother… He truly loves me."* — and the piece then breaks frame for a ~4 s in-story pitch for the tool that made it (*"I'm making AI Stories with Trendstory.io to go viral…"*), then resumes. The ad is a structural fixture of this factory, not an interruption of it.
5. **41–46 s — the friend advises ending it.** *"Then stop this test. Show him the real Elena."*
6. **46–57 s — the promise at the dress shop.** A saleswoman: *"We don't have anything in your size, ma'am."* Elena, holding the wedding dress: *"Don't worry. It will fit me perfectly on the big day. Tonight, I'll take everything off. The test is over. He'll finally meet the real Elena."*
7. **59–66 s — THE TWIST, overheard.** Adrian on the phone, to a third party: *"Don't worry, Karim. Her father has millions. Once we're married, I'll leave her."* His two public defences were mercenary — he was never defending her, he was defending the inheritance.
8. **66–74 s — the re-arm + end card.** Elena, having heard: *"The test isn't over yet."* Final frames restage the opening composition (Elena in the red suit) under the tool's end card: *"If you want to make videos like this, go to Trendstory."* The reveal the episode promised is withheld into the next instalment.

**Joints:** therefore/but throughout — she tests him *therefore* every scene is evidence; he passes every public test *but* the private phone call reverses all of it.

## Craft mechanics worth stealing

- **The premise is a scorable test.** The audience isn't told a theme; they're given a question with a pass/fail instrument, and every scene is a scored event. Two defences, escalating venue (street → family dinner), so the "pass" feels earned before it's reversed.
- **The villain confesses to a third party, never to camera.** The twist is an overheard phone call — the heroine (and the audience) learn it as eavesdroppers, which makes the information feel stolen rather than announced.
- **The status insult is spoken by the status-holder.** "A woman he can show off" comes from the mother — the person whose approval is the currency — not from a narrator.
- **The mid-roll self-ad is load-bearing format.** At the emotional peak's release (~36 s), the piece sells its own tool for four seconds and the story survives it, because the verdict beat has just landed and the next question (will she reveal?) is already open.
- **Loop outro:** the last frame restages frame 1's composition, so the cliffhanger replays into the hook.

## Transplants (rules for our slate)

1. **THE SCORABLE TEST:** build an episode's premise as a test with a visible pass/fail instrument, and stage the test at least twice in escalating venues before any verdict — a single trial proves nothing to an audience.
2. **THE OVERHEARD CONFESSION:** a villain's real motive is delivered in a call/aside to a third party that the hero (and viewer) overhear — never as a speech to the hero or to camera.
3. **THE FITTING-ROOM PROMISE:** before a finale reveal, have the hero state the reveal as a dated promise ("on the big day", "tonight") — the finale then owes a payment the audience can check.
4. **THE RE-ARMED CLIFFHANGER:** end by re-arming the premise, not resolving it — the tester's "the test isn't over yet" converts a finished verdict into next episode's question.
5. **STATUS INSULTS COME FROM THE STATUS-HOLDER:** the line that prices a character's worth is spoken by whoever's approval is the local currency (mother, judge, keeper) — in scene, to their face.

## Honest scope

Transcript of record = single ASR checkpoint (distil-large-v3): the dual-checkpoint run was OOM-killed under VM memory contention (a known failure on this box) and the protocol fallback — one checkpoint cross-validated against the burned-in word captions at every grid point — was used instead. Two ASR uncertainties flagged, not resolved: the friend's name ("Inece" in ASR; captions at grid resolution don't settle it) and "Karim" (clear in ASR, unverified in captions). Speaker attribution follows the grid's staging. No prompt layer exists in the artefact; none is claimed. Frame evidence = 15-frame grid at 5 s intervals plus per-5 s stills in `frames/`.
