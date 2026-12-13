# ElevenLabs Cheat Sheet: Audio Tags, Pauses and Break Tags — Distill

Source: https://aipromptgeneer.com/craft/cheatsheets/elevenlabs/ (fetched 2026-12-04; full text in `page.txt`)

## WHAT THIS IS

A cheat sheet from AI Prompt Geneer (aipromptgeneer.com) that condenses ElevenLabs' own text-to-speech best-practices documentation: how to control delivery, emotion and pauses in generated speech on each ElevenLabs model. Checked 1 Oct 2026; the ElevenLabs docs it quotes were re-read through 23 Nov 2026. [PUBLISHED]

## THE USEFUL CONTENT

### The core fact [PUBLISHED, from ElevenLabs' docs]

There is no prompt field. The text you submit is the performance: delivery is controlled by punctuation, capitalisation, and — on the newer models — stage directions in square brackets called audio tags. Which pause syntax works depends entirely on the model.

### Pauses, by model [PUBLISHED]

| Model | How to pause |
| --- | --- |
| Eleven v4 (`eleven_v4`, `eleven_v4_turbo`) | `[pause]` · `[short pause]` · `[long pause]` · ellipsis (…). No SSML. |
| Eleven v3 | Audio tags and punctuation, same as v4. No SSML break tags. |
| Multilingual v2 | `<break time="x.xs" />`, up to 3 seconds per pause. |
| Flash / Turbo (older) | Not stated by ElevenLabs — test it. |

- ElevenLabs, in writing: "Eleven v4 and Eleven v3 do not support SSML break tags" and "Use audio tags, punctuation (ellipses), and text structure to control pauses and pacing."
- On v4 a tag pause is not a fixed length: "The exact length of the pause fits the moment, rather than being a pre-defined, mechanical silence gap." An ellipsis also works: "Adding an ellipsis will slow down the delivery of a line."
- Break tags (v2 only): `<break time="1.5s" />` gives a 1.5-second pause, max 3 seconds. Use few: "Using too many break tags in a single generation can cause instability. The AI might speed up, or introduce additional noises or audio artifacts."

Same line, both syntaxes:

> v4/v3: `Welcome back. [pause] Today there is one question to answer… and it is harder than it sounds. [long pause] Let's start with the first clue.`
> v2: `Welcome back. <break time="1.0s" /> Today there is one question to answer, and it is harder than it sounds. <break time="2.0s" /> Let's start with the first clue.`

### Documented audio tags (v4 and v3) [PUBLISHED]

- Laughing, breathing: `[laughs]` `[laughs harder]` `[starts laughing]` `[wheezing]` `[sighs]` `[exhales]` `[snorts]`
- Delivery and mood: `[whispers]` `[sarcastic]` `[curious]` `[excited]` `[crying]` `[mischievously]`
- Pauses and small sounds: `[pause]` `[short pause]` `[long pause]` `[clears throat]` `[exhales sharply]`
- Sound effects: `[applause]` `[clapping]` `[explosion]` `[gunshot]` `[swallows]` `[gulps]`
- Experimental: `[strong X accent]`, `[sings]`, `[woo]`
- Scene sounds (v4): `[light rain]` `[phone buzzing]`

Placement: immediately before or after the words the tag changes — `[whispers] I never knew it could be this way…` or `This is hard. [sighs]`. The Enhance button in ElevenLabs' interface generates tags for a script automatically.

### Punctuation does real work [PUBLISHED]

ElevenLabs: "Punctuation significantly affects delivery in v4"; "Standard punctuation provides natural speech rhythm"; "Capitalization increases emphasis"; ellipses add pauses and weight. The sheet's formula: **script + punctuation + (tags that match your model)**. Worked example (ElevenLabs' own):

> It was a VERY long day [sigh] … nobody listens anymore.

### Match the tag to the voice [PUBLISHED]

Tags land when the delivery is already in the voice's training data. ElevenLabs: "A meditative voice shouldn't shout; a hyped voice won't whisper convincingly." v4 follows tags "more reliably" than v3, including tags the voice was not trained on, but "the result may not be optimal." Test tags on the actual voice you will ship.

### Eleven v4 specifics [PUBLISHED]

Released 28 Sep 2026; model IDs `eleven_v4` and `eleven_v4_turbo` (Turbo is the fast one, for live voice agents; ElevenLabs claims ~150ms median time to first speech). 90+ languages. Sound cues inside tags (e.g. `[light rain]`). Improved native IPA (phonetic alphabet) support for names and technical words. Professional Voice Clones supported. Not available on v4: Style and Speed sliders, and SSML. Note for v3: ElevenLabs says Professional Voice Clones are "not fully optimized for Eleven v3" and recommends trying v4 for a PVC. If you move a v3 script to v4: keep tags and punctuation, drop any break tags, and listen again — the sliders you used are gone.

### Numbers and abbreviations: write them as spoken [PUBLISHED]

Normalisation is on by default, but models still misread figures — phone numbers, currencies, dates, times and units are the usual trouble, and the small Flash v2.5 "cannot" generalise number reading the way Multilingual v2 can. Write it out before generating:

| You type | Write it as |
| --- | --- |
| `1234` | one thousand two hundred thirty-four |
| `555-555-5555` | five five five, five five five, five five five five |
| `2024-01-01` | January first, two-thousand twenty-four |
| `100%` | one hundred percent |
| `Dr.` | Doctor |

If an AI writes or cleans the script, ElevenLabs' suggested instruction: "Rewrite this script for text-to-speech. Write every number, date, time, phone number, percentage and unit out in words exactly as it should be spoken, and expand every abbreviation to its full spoken form. Change nothing else." For names and odd words: v4 reads IPA; on older models, phoneme tags work only on `eleven_flash_v2` — elsewhere use an alias or spell the word the way it sounds.

### Order of operations (the site's working order, not an ElevenLabs rule) [PUBLISHED]

Write the script with punctuation first. Generate. Add a tag only where the plain reading came out wrong. Tagging every line up front is the voice equivalent of a bloated negative prompt.

Pre-send checklist from the sheet: know which model you are on; use only that model's syntax; punctuation working before tags; pauses in the right form; numbers written out; tags tested on the actual voice.

## WHAT IT MEANS FOR MAKING

- **Voiceover and narration direction without re-casting.** Pauses, sighs, whispers and emphasis are typed into the script, so a narrator's timing can be shaped line by line — a `[long pause]` before a reveal, an ellipsis to slow a line that has to land under a cut.
- **The model check is the whole game.** The single most common failure this sheet prevents is pasting `<break>` tags into v3/v4, where they do nothing, or expecting fixed-length silences from `[pause]`, whose length the model chooses. Pick the model first, then write in its syntax only.
- **Dialogue performance for characters.** The mood/delivery tags (`[sarcastic]`, `[mischievously]`, `[crying]`) plus capitals for emphasis are the levers for making a spoken line do its job in a scene rather than read flat — but only within what the chosen voice can already do, so cast the voice for the delivery the scene needs.
- **Pre-production hygiene:** spell out every number, date and abbreviation in any script headed for TTS, and run the plain read first, tagging only the lines that came back wrong. That order keeps generations cheap and the performance natural.

## FLAGS

- This is a third-party summary; the rules are quoted from ElevenLabs' own documentation, but the copy-paste scripts and the order of operations are the site's own. [PUBLISHED]
- Undocumented gaps the sheet states plainly: whether every v3 tag behaves the same on v4, whether v3 stays available, and pause syntax on Flash/Turbo models — all unstated by ElevenLabs as of the check dates. [PUBLISHED]
- "Some experimental tags may be less consistent across different voices" (ElevenLabs, as quoted). The `[strong X accent]` and `[sings]` tags sit in that experimental group. [PUBLISHED]
- ElevenLabs' own v4 page warns audio tags are "not perfect yet," and an accent does not carry into another language by default. [PUBLISHED]
- Nothing was bench-tested for this distill: all claims [PUBLISHED], none [MEASURED]. ElevenLabs is a paid service with a free tier; this sheet does not cover pricing.
