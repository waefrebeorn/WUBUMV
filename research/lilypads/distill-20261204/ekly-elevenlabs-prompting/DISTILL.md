# Ekly — "The Complete Guide to ElevenLabs Voice & Audio"

Source: https://www.ekly.ai/guides/elevenlabs-prompting — fetched in full, plain-fetch route, 2026-12-05.

## WHAT THIS IS

A third-party guide (Ekly, an AI video platform) that restates ElevenLabs' official documentation and blog posts on voice generation [PUBLISHED]: voice settings, the Eleven v3 stability modes and inline audio-tag system, model selection, multi-speaker dialogue, sound effects, and Eleven Music. Its stated core rule, quoted from the v3 guidance: "the voice you choose must be similar enough to the delivery you want — tags amplify a voice, they don't transform it." [PUBLISHED]

## THE USEFUL CONTENT

**Three dials, in order of impact** [PUBLISHED]: 1) the voice itself, 2) stability/style settings, 3) audio tags and text formatting. Reach for them in that order.

**Voice settings** [PUBLISHED]:
- Stability — lower = broader emotional range; higher = more monotone.
- Similarity — how closely output adheres to the original voice.
- Style — amplifies the original speaker's style; costs latency, slightly less stable; default 0.
- Speaker Boost — boosts similarity; NOT available on Eleven v3.
- Documented starting point: stability ≈ 50, similarity ≈ 75, style = 0, then adjust minimally.

**v3 stability is three modes, not a slider** [PUBLISHED]: Creative (most expressive, most hallucination-prone), Natural (closest to the original recording), Robust (most stable, but resists directional prompts). Audio tags work best in Natural or Creative — using Robust and expecting tag response is "a common mistake." Speed is adjustable 0.7–1.2, default 1.0.

**Audio tags (v3)** [PUBLISHED]: square-bracket words the model reads as natural-language performance directions, not a fixed list. Verbatim examples from the page:
- Emotion: `[excited] [nervous] [frustrated] [sorrowful] [calm] [curious] [crying]`
- Non-verbal: `[laughs] [laughs harder] [sighs] [clears throat] [gulps] [gasps] [whispers]`
- Delivery: `[shouts] [dramatic] [sarcastically] [deadpan] [cheerfully] [quietly]`
- Accent/character: `[British accent] [French accent] [pirate voice] [fantasy narrator] [sci-fi AI voice]`
Tags are voice-dependent: an over-the-top tag on a calm voice may do nothing — test per voice.

**Formatting & pronunciation** [PUBLISHED]:
- Ellipses add pauses and weight; CAPITALISATION increases emphasis; descriptive narration ("she said excitedly") also colours tone.
- Pauses: v2 supports SSML `<break time="1.5s" />` up to 3s; **v3 does NOT support SSML breaks** — pace with ellipses, dashes, punctuation, tags.
- Pronunciation fixes, cheapest first: (1) respell the word phonetically simpler, or embed it in a fuller phrase — works on any model; (2) IPA in slashes on v3, e.g. `/ˌbaɪoʊˈkemɪstri/` (~80–90% consistency, test per voice); (3) v2 phoneme tag `<phoneme alphabet="cmu-arpabet" ph="M AE1 D IH0 S AH0 N">Madison</phoneme>`; (4) `<alias>Cloffton</alias>` phonetic spelling for names.
- Expand tricky text before generating: write "twenty-five dollars" rather than "$25" — models stumble on numbers, dates, currency, URLs.
- Multilingual caveat: an English-trained voice can carry English pronunciation habits into another language even with the correct language setting; pick a voice recorded natively in the target language [PUBLISHED].

**Model choice** [PUBLISHED]: Eleven v3 (alpha) for expressive dialogue/character work — audio tags and Text-to-Dialogue are v3-only, 70+ languages. Multilingual v2 for stable long-form (29 languages). Flash v2.5 for real-time (~75 ms latency, ~50% lower cost per character, may trade pronunciation accuracy). Turbo v2.5/v2 are deprecated — use Flash.

**Multi-speaker dialogue** [PUBLISHED]: Text to Dialogue (v3 only) gives each turn its own text and voice, no cap on participants; tags work inside dialogue, including events like `[applause]`. Show an interruption with a dangling dash: `[cautiously] Hello, is this seat-`. Use the seed for more repeatable results. Keep to ~2,000 characters per request; split and concatenate longer text.

**Sound effects** [PUBLISHED]: write prompts in narrative, script-like style. Controls: duration 0.1–30s or auto; prompt influence (high = literal, low = creative); looping. Examples verbatim: "Glass shattering on concrete"; sequential: "Footsteps on gravel, then a metallic door opens". For dense multi-sound moments, generate effects separately and combine in an editor rather than cramming one prompt. Useful vocabulary: impact, whoosh, ambience, one-shot, braam, glitch, drone.

**Music** [PUBLISHED]: for Eleven Music, more words isn't better — concise, evocative prompts often win. Prefix "solo" for a single instrument ("solo piano in C minor"); prefix "a cappella" for vocals; state tempo and key ("130 BPM", "in A minor"); state structure ("60 seconds", "instrumental only", "lyrics begin at 15 seconds"). Composition Plans give precise control over section structure and lyric placement.

**Worked examples quoted from ElevenLabs' blog** [PUBLISHED]:
- `[tired] I've been working for 14 hours straight. [sigh] I can't even feel my hands anymore. [nervously] You sure this is going to work? [gulps] Okay… let's go.`
- `[dramatic][French accent] You do not understand... zis was never about revenge. It was about destiny.`

## WHAT IT MEANS FOR MAKING

- Voice casting is the main lever for any spoken line in a video: pick a voice already near the target delivery, then set stability ≈ 50 / similarity ≈ 75 / style 0 as the baseline before touching tags.
- For character dialogue, v3 + Natural or Creative mode + inline tags is the documented route; Robust will fight the tags. Pauses on v3 come from punctuation and ellipses, never `<break>` tags.
- The mispronunciation ladder (respell → embed in phrase → IPA → phoneme tag) is a cheap fix order worth applying before regenerating a whole take.
- For multi-character scenes, Text to Dialogue's per-turn voices plus the dangling-dash interruption trick gives a concrete way to write overlaps and cut-offs.
- Numbers and money in scripts should be written out as words in the generation text, not symbols.

## FLAGS

- This is a vendor guide page (Ekly sells a platform that includes ElevenLabs voices) summarising ElevenLabs' own docs — the settings, tag behaviour, and model claims are ElevenLabs' published statements relayed second-hand, not independently tested here [PUBLISHED/INFERRED].
- The ~80–90% IPA consistency figure and the ~75 ms Flash latency are stated on the page without a test method [PUBLISHED].
- v3 is labelled "alpha" on the page; feature availability (e.g. Speaker Boost absent on v3) can change — check current ElevenLabs docs before relying on a specific control [INFERRED].
- Compare with the corpus's earlier ElevenLabs material: the MasterAI guide (#577) reported punctuation-only control and never mentioned bracketed tags, while the cheat sheet (#503) documented `[pause]`/ellipses and SSML `<break>` — this guide resolves part of that conflict: tags and no-SSML are v3 behaviour; `<break>` is v2-only [INFERRED].
