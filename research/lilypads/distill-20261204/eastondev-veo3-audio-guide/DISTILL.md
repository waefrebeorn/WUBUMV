# Easton guide: Veo 3 audio generation — dialogue, music, and sound effects

Source: https://eastondev.com/blog/en/posts/ai/20251207-veo3-audio-generation-guide/ (blog post by "Easton", published 2025-12-07) [PUBLISHED]

## WHAT THIS IS

A hands-on guide to making Google's Veo 3 (and Veo 3.1) generate sound — dialogue, sound effects, and background music/ambience — instead of silent clips. The author's central claim is that Veo 3 never adds audio on its own: if the prompt does not spell out the sound, the model assumes a silent video. The guide gives prompt formulas for each sound type, layering rules, and fixes for five common failures [PUBLISHED].

## THE USEFUL CONTENT

**The two gates before any prompt wording matters.**

- Audio must be explicitly specified. Prompts need markers like `Audio:`, the word "says", or quoted dialogue; without them the clip comes out silent [PUBLISHED].
- In Google's Flow tool, the quality mode must be set to "Highest Quality." The default Preview mode does not generate audio at all [PUBLISHED].
- Audio instructions buried at the end of a long visual prompt get ignored — put them in the first half of the prompt [PUBLISHED].

**Dialogue syntax.** The formula is: character description + action + quoted dialogue.

- Right: "The woman smiles and says, 'Welcome to Veo 3.'" Wrong: "A woman says hello" (nothing quoted for the model to speak).
- Tone goes in as an adverb before the quote: "The man leans forward and says angrily, 'Where is my coffee?'" The guide lists angrily, nervously, softly, excitedly.
- Keep each line short: one line, under 8 seconds; the troubleshooting section tightens this to under 5 seconds per line for reliable lip sync.
- Emotion plus action beats a bare line: "He bursts into wild laughter, head thrown back. Mid-laugh, he stops, eyes widening in terror, then whispers softly: 'Did you hear that?'"
- Character consistency: repeat the exact same character description in every segment ("a woman in a red coat with short black hair") or the model generates a different person with a different voice.
- Add "No subtitles." — Veo 3 sometimes burns subtitles over the scene, covering the speaker's mouth.
- Voice quality comes from describing the voice: characteristics (deep, raspy, sharp, clear), the space's reverb (indoor reverb, outdoor open space, echoing space), and for English, accent and pace. Example: "A man with a deep, raspy voice speaks slowly in an indoor space: 'Welcome home.'"

**Multiple speakers.** Do not write a script with "Man:" / "Woman:" speaker labels — the guide says this fails, with one voice missing or mouths mismatched. Two working approaches [PUBLISHED]:

- Write scene flow instead of lines: describe the situation and let the model decide who speaks when. Example: "Inside a cluttered garage, two teenage friends argue over a broken time machine. One leans over the table, frustrated and loud. The other avoids eye contact, mumbling and fiddling with wires."
- Or state the turn-taking in plain words: "The woman speaks first, then pauses. The man nods and replies."
- The author's firm recommendation: one speaker per segment, then stitch the segments together in post.

**Sound effects.** Name the sound itself, not just the object: "the sound of a phone ringing," "water splashing in the background." Bind each effect to its visual cause in the same sentence using "as," "when," "while," or "making": "As the door creaks open, a gust of wind rushes in." "She walks across the wooden floor, her heels clicking sharply with each step."

**Ambience and layering.** Describe sound in three layers with clear priority — foreground (the core action sound), midground (supporting environment), background (music/atmosphere) — and never more than 3–4 audio layers per segment. Two marking systems [PUBLISHED]:

- An `Audio:` line with parenthesised layer labels: "Audio: espresso machine hissing (foreground), soft jazz music (background), customers chatting quietly (midground). The barista says: 'One cappuccino coming right up!'"
- Volume words: loud = foreground, soft = background, faint = distant, dominating = the core sound. Example: "Loud thunder crashes (dominating). Rain patters softly on the roof (background). A car engine starts faintly in the distance."

**Spatial words** for distance and placement: "in the distance," "cuts through," "somewhere above," "faintly," "echoing." The guide's worked example stacks all of it: rain on pavement (foreground), a thunderclap "echoing faintly between tall buildings" (midground), a car passing faintly and one dog bark (accents), "a soft, tense melody plays from an old radio somewhere above" (atmosphere).

**Music.** Name a genre (jazz, classical, electronic, ambient, upbeat), an emotional modifier (tense, upbeat, melancholic, mysterious), and tempo — slow for sad or reflective scenes, fast for action. If dialogue matters, mark the music down ("Soft background music plays quietly. The woman's voice cuts through clearly: 'Hello.'") or leave music out of that segment entirely.

**Language.** The author reports English dialogue works far better than Chinese (see Flags for the numbers). The workaround: write scene descriptions in Chinese but the spoken lines in English; the FAQ also suggests adding pinyin after Chinese dialogue.

**Veo 3.1 notes.** The guide says 3.1 (released 2025-10-14) fixed most lip-sync drift, supports two characters taking turns, and added audio to ingredients-to-video and frame extension; its Extend function continues audio, so generating 8 seconds and extending beats generating a long clip directly [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- A Veo prompt is not finished until the sound is written into it: who speaks, the exact quoted words, what the scene sounds like in layers, and which layer wins.
- One speaker per short segment, stitched in post, is the reliable shape for dialogue scenes — multi-speaker generations are the known weak point.
- The reusable habits transfer beyond Veo: quote the exact line, bind each sound effect to its visible cause with "as/when," cap the number of simultaneous sound layers, and mark volume priority in words.

## FLAGS

- Single-author blog post. The success rates it quotes — single-speaker lip sync about 80%, multi-speaker below 40%, Chinese dialogue about 30%, English 70%+ — are the author's own informal tests ("I tested about twenty Chinese dialogue prompts"), stated as his results [PUBLISHED], not independently measured or verified here.
- The price figure ($0.75 per second, $6 per 8-second clip) is the author's claim about Veo 3 pricing [PUBLISHED], not checked against Google's current pricing.
- The claim that Veo 3.1 audio reaches "92% of real human recordings" for naturalness is attributed only to "community feedback" — treat as an unverified claim.
- Page metadata lists an update date of 2026-07-14, after its December 2025 publication; model behaviour and Flow's interface may have changed since the tests described.
