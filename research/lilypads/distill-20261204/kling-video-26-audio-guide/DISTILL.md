# Kling Video 2.6 Audio User Guide — distill

Source: https://kling.ai/quickstart/klingai-video-26-audio-user-guide (Kling AI official quickstart; page stamp: published 2025-12-16). Fetched in full 2026-12-05; raw text in page.txt in this folder.

## WHAT THIS IS

Kling's official user guide for VIDEO 2.6, the first Kling model with "Native Audio": one generation produces the picture plus voiceover, dialogue, sound effects, and ambient sound together, from text or from an image. The guide is mostly worked prompt examples by use case (monologue, narration, multi-character dialogue, singing, rap, chorus, ASMR, ads), plus a prompt formula, a four-rule method for multi-character dialogue, a list of audio trigger words, and a Voice Control section for cloning and binding a specific voice to a character. [PUBLISHED]

## THE USEFUL CONTENT

**Settings and limits** [PUBLISHED]
- Duration 5s or 10s; aspect ratio 16:9, 1:1, 9:16 (text path); up to 4 videos per generation. A Native Audio toggle turns sound on/off.
- Voice output is Chinese and English only. Any other language in the prompt is auto-translated to English for the voice. For English speech, write ordinary words in lowercase and save uppercase for acronyms and proper nouns. Use the 10s setting for singing or dialogue — "more complete and stable results."
- Image-to-video quality depends heavily on input image resolution; upload high-resolution images.

**The prompt formula** (verbatim) [PUBLISHED]

> **Prompt Format** = **Scene** (Scene Description) + **Element** (Subject Description) + **Movement** (Movement Description) + **Audio** (Dialogue / Singing / Sound Effects / Pure Music) + **Other** (Style / Emotion / Camera)

Sub-formulas by audio type:
- **Dialogue**: "Sentence" + Emotion + Speech Speed + Tone + Character Label. Single character: **[Man speaking]**, "Sentence" + Deep + Fast. Multiple: **[Character A, angrily]** says, "Sentence" **[Character B, calmly]** replies, "Sentence".
- **Singing**: "Lyrics" + Singing Style (Pop, Opera, Country…) + Accompaniment Description + Emotion/technique (High-pitched, Vibrato, Gentle singing).
- **Rap**: "Sentence (Rhyming)" + Rhythm Style (Intense Boom Bap, Trap Style Beat, Fast Flow) + Emotion. The sentence itself must carry rhyme and meter.
- **Sound Effects**: Sound Source (Action/Object) + State + named effect — [Object: Wooden Door] suddenly [Action: **Slams**] + [Sound Effect: **Bang**]. Materials/states named outright: Glass Breaking, Metal Impact, Screeching Brakes.
- **Ambient Sound**: Scene + Sound Elements (Rain, Insects, Crowd Murmurs, Traffic) + Spatial Reverb (Echo in an Open Hall, Small Room Acoustics).
- **Pure Music**: Instrument Type + Music Genre + Emotion (Piano Performance + Jazz + Melancholy).
- Tip from the guide: use quotation marks to mark off sound content in the prompt.

**Multi-character dialogue: the four rules** (section 4.1, the guide's "Key Tutorial") [PUBLISHED]
- **P1. Structured Naming** — character labels must be unique and consistent: **[Character A: Black-suited Agent]** and **[Character B: Female Assistant]**. Never pronouns or synonyms — "[Agent] says... Then, he says..." fails.
- **P2. Visual Anchoring** — describe the character's action first, then the line: "The black-suited agent slams his hand on the table. **[Black-suited Agent, angrily shouting]**: 'Where is the truth?'" A bare label + line leaves the model not knowing who did the action.
- **P3. Audio Details** — give each character a unique tone/emotion label: **[Black-suited Agent, raspy, deep voice]** vs **[Female Assistant, clear, fearful voice]**. Plain **[Man]** / **[Woman]** labels are "too vague and can confuse the model."
- **P4. Temporal Control** — use linking words to sequence turns ("Immediately, [Female Assistant]: ..."), and optionally insert the strong constraint "this is when the speaker switches" between lines. Without them the model may run two lines together as one character's speech. In the worked examples, the non-speaking character is also written into the prompt each turn: "During this, [Character B] remains silent."

**Audio trigger words** [PUBLISHED] — the guide lists the vocabulary the audio side keys on, by category. Speech: speaking, asking, telling/narrating, explaining; volume: whispering, softly speaking, clearly speaking; tone: excitedly speaking, complaining, sighing, gently speaking; vocal quality: hoarse voice, deep voice; pace: fast talking, slow talking; performance: reciting, monologue, narration/voiceover; interaction: answering, arguing, shouting/yelling, discussing; vocal actions: crying/sobbing, screaming, laughing. Singing: a capella, humming, loud singing, bel canto/opera, pop vocals, vibrato, falsetto, harmony. Rap: rapping/hip-hop, flow/rhyme, fast rap, strong rhythm/heavy beat. SFX and ambience: footsteps, glass shattering, metal clanging, thunder, fire crackling, alarm/siren, braking, crowd murmur, ocean waves, bird chirping, rainforest, library silence, café background music, air conditioner hum, fireplace burning. (Full table with an example sentence per word is in page.txt.)

**Voice Control (voice cloning + binding)** [PUBLISHED]
- Create a custom voice from a 5–30s clip: single person speaking, no overlapping voices, neutral emotion, steady rate, no obvious background noise. Web accepts mp3/wav/mp4 uploads; the app accepts video only. The system extracts the voice; up to 200 voices can be stored. Clips from before VIDEO 2.6, or 2.6 clips made without Native Audio, cannot be used for extraction.
- Workflow is visual input + voice prompt + target voice. Currently Image-to-Audio & Visual only — not text-to-video.
- Bind with the @ tag placed immediately after the character name: **[Livestream Host] @Sweet Female Voice: "This top is a trending must-have!"** Each character's @Voice is independent. Recommended for two-character dialogue; "performance may degrade in scenes with three or more characters." Voice consistency is weaker in singing.
- A bound voice performs across languages with no extra setup (Chinese ↔ English bidirectional). One voice can serve narration, conversation, or speeches, adapting tone and rhythm to context.
- Failure formats the guide names explicitly: using the voice as the element (**[@Female Narrator Voice]** calmly says…); binding two characters to the same voice; putting @Voice after both characters' lines instead of right after its own character; embedding @Voice inside the quoted line; binding a voice to a visual action or a non-human sound (a siren "@my voice"); binding a voice to a character who never speaks, or one whose attributes conflict with the voice (a tall man given a high-pitched child voice).

**Pricing as printed** [PUBLISHED]: Native Audio ON 10 credits/s (Professional Mode); Voice Control +2 credits/s (free and unlimited for subscribers); Native Audio OFF 5 credits/s Professional, 3 credits/s Standard.

**FAQ points** [PUBLISHED]: Audio-only output exists in a separate Sound Effect Generation module (Text-to-Sound Effects, or Video-to-Sound Effects from an uploaded video). To improve results: keep one core theme per creation and don't stack many ambient sounds plus complex speech; make reference images match the text (an "outdoor camping" prompt with an indoor photo creates conflicting information); describe each element separately rather than piling instructions into one sentence.

## WHAT IT MEANS FOR MAKING

- This is the clearest official statement yet in the corpus that multi-speaker scenes are a labelling problem, not a luck problem: unique label + action first + per-character voice description + an explicit turn marker + the listener written in as silent. That is the same speaker discipline the Seedance guides in this study set arrived at from the other side (name the speaker and the listener; only the speaker's lips move), and Kling states the failure mode for skipping each piece.
- The formula puts Audio as a first-class prompt block alongside Scene/Element/Movement, with its own grammar per sound type. A prompt that only describes the picture and hopes for sound is missing a fifth of the form.
- Voice Control is the voice-side version of a character sheet: extract once from a clean 5–30s sample, name it, bind it by tag in every later prompt, and the same voice follows the character across clips and even across Chinese/English. The two-speaker ceiling and weaker singing consistency mark where it stops being reliable.
- The trigger-word list is a working vocabulary: these are the plain descriptive words the audio engine responds to, worth writing prompts in rather than inventing synonyms.

## FLAGS

- Everything above is Kling's own documentation for its own model [PUBLISHED]; no capability was tested here. Claims like "seamless integration" and the quality of lip sync are vendor claims.
- Voice output in 2.6 is Chinese/English only, and Voice Control is image-input only and Chinese/English only — limits the guide itself states.
- Several worked examples quote a line from an existing commercial song ("And I will try to fix you") as the singing example; the guide offers no rights guidance on singing copyrighted lyrics.
- Prices are Kling's credit prices as printed on the page; credit cost is not a dollar figure and plans change.
