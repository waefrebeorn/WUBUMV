# Kling VIDEO 3.0 Model Guide — distill

Source: https://kling.ai/quickstart/klingai-video-3-model-user-guide (Kling AI official quickstart; page stamp: published 2026-02-06). Fetched in full 2026-12-05; raw text in page.txt in this folder.

## WHAT THIS IS

Kling's official guide for the VIDEO 3.0 model series (VIDEO 3.0, and VIDEO 3.0 Omni as the upgrade of the O1 model). It builds on 2.6's Native Audio and adds four things 2.6 did not have: multi-shot generation inside one output, Element reference for locking a character's look and voice, reliable dialogue assignment for three or more characters, and five-language dialogue with dialects and accents. Output runs 3–15 seconds. Most of the guide is worked prompt examples for each feature. [PUBLISHED]

## THE USEFUL CONTENT

**What changed vs 2.6** (the guide's own comparison table) [PUBLISHED]: Multi-Shot ❌→✅; Start Frame + Element Reference ❌→✅; Multi-Character Coreference (3+) ❌→✅; Multilingual (Chinese, English, Japanese, Korean, Spanish) ❌→✅; Dialects and Accents ❌→✅; 15s output and flexible duration ❌→✅. Text-to-video, image-to-video, start & end frames, and Native Audio carry over.

**Multi-Shot** [PUBLISHED]
- Two modes. "Multi-Shot" switch on: the model plans shot transitions, framing, and camera angles from the prompt itself — shot-reverse-shot dialogue, cross-cutting, and voice-over are named as patterns it understands. If the described scene suits a single shot, it may still stay in one shot. "Custom Multi-Shot" (requires the Multi-Shot switch): you set the number of shots and each shot's duration, and "the model will strictly follow the prompts."
- Custom Multi-Shot prompt form is a numbered shot list, each entry carrying shot size + camera + subject, e.g.: "Shot 1, profile shot of black man driving a truck, cinematic handheld. Shot 2, frontal macro shot of black man driving a truck, cinematic handheld. Shot 3, macro shot of hands on the steering wheel…" The second worked example runs six shots (low-angle rear wide → wheel close-up → rider POV → frontal medium → side tracking → high-angle wide) in one generation.
- In plain Multi-Shot mode, a single prose prompt with the dialogue written in already gets cut into coverage: the terrace example alternates a two-shot, a close-up for the man's line, and a turn-back for the woman's reply, all from one paragraph of prompt.

**Element reference (character locking)** [PUBLISHED]
- An Element is a reusable subject built once and bound into later generations via "Bind Subject to Enhance Consistency." The subject stays stable "regardless of camera movements and scene development."
- Two ways to create one: (1) upload or record a character video — the system extracts the character's appearance **and native voice tone**, with options to keep the original voice or replace it with a custom tone; (2) upload 2–4 reference images, and for character elements optionally add audio or specify a voice tone.
- Binding locks **both** look and voice: "Binding a subject ensures both visual and audio consistency." Practical rule from the guide: if the chosen subject already has a bound voice tone, do not set the tone again in the prompt.
- Start Frame + Element is shown side by side against Start Frame alone; the element version is the one that holds the character.

**Multi-character dialogue (coreference)** [PUBLISHED]
- "By clearly specifying dialogue for each character in your prompt, VIDEO 3.0 will automatically match each character with their corresponding lines." The worked format pairs name + delivery note + line, in sequence:

> Mom (softly, in a surprised tone): Wow, I didn't expect this plot at all. Dad (in a low voice, agreeing, in a calm tone): Yeah, it's totally unexpected. … Boy (in an excited tone): It's the best twist ever! Girl (nodding along, in an enthusiastic tone): I can't believe they did that!

- The guide explicitly contrasts this with 2.6: 3.0 "excels at managing referencing three or more characters" — the case where 2.6's Voice Control degraded.

**Languages, code-switching, dialects** [PUBLISHED]
- Dialogue in Chinese, English, Japanese, Korean, Spanish; characters can switch languages inside one scene (the Madrid example has a tourist asking in accented Spanish and the clerk answering in Spanish; the station example is Japanese throughout). Dialogue entered in any other language is translated into English.
- Accent is a performance direction in the prompt: "He speaks in English with an Indian accent and says: …"
- Dialect support named: Chinese dialects Northeastern, Beijing, Taiwanese, Cantonese, Sichuanese; English accents American, British, Indian. "Simply tag the desired dialect or accent for the speech content."

**Native text** [PUBLISHED]: the model reads text in an uploaded image (signs, captions, logos) and keeps it consistent instead of displacing or blurring it, and renders new text content in "clear lettering in well-structured layouts" — aimed at e-commerce advertising. The worked example keeps the word "KLING" legible on a perfume bottle through pans, orbits, and a pull-back.

**Writing a 15-second long take** [PUBLISHED]: the worked example writes the single continuous shot as timed beats inside the prose — what happens at the 4th second, the 8th second, the 12th second, and "in the final 3 seconds." Duration is flexible from 3 to 15 seconds.

**Pricing as printed** [PUBLISHED]: per second — Native Audio 12 credits/s at 1080p, 9 at 720p; No Native Audio 8 credits/s at 1080p, 6 at 720p; Voice Control adds 2 credits/s. Worked examples: 5s Native Audio 1080p = 60 credits; with voice control = 70.

## WHAT IT MEANS FOR MAKING

- The unit of generation moves from one shot to one scene: a numbered shot list with sizes and camera notes, plus the dialogue, goes in as a single prompt and comes back cut. That changes planning — the shot list is now written for the model in the prompt, not assembled afterwards in the edit.
- The Element is the character-sheet idea carried into the model itself, and it binds the voice with the face. Build the character once (video or 2–4 images, plus a voice), then reference it — the same lock-the-reference discipline the sheet guides in this study set teach, except the platform now stores the lock.
- Speaker assignment for 3+ characters is stated as solved by format, not by luck: name + tone note + line, per character, in order. Combined with the 2.6 rules (unique labels, action before line, listener written silent), the corpus now has a complete multi-speaker method across both Kling generations.
- Accent and dialect are prompt-level directions, and code-switching is allowed inside a scene — useful for stories where who sounds like what carries the plot.
- Timed beats ("at the 4th second…") are the way to direct a long take: the prompt becomes a schedule, not just a description.

## FLAGS

- Everything above is Kling's own documentation [PUBLISHED]; no feature was tested here. "World's First" (image-to-video + element consistency) is the vendor's claim.
- The guide points to a separate "Kling 3.0 Element Library User Guide" for element creation details (app.klingai.com); that document was not fetched, so element limits, storage, and pricing beyond the per-second table are not covered here.
- Multilingual support is exactly five languages; anything else silently becomes English — a real constraint for dialogue-first work in other languages.
- Prices are Kling's credit prices as printed on the page, not dollar figures, and can change.
- The 2.6 guide's four dialogue rules (P1–P4) are not restated in this guide; whether every 2.6 constraint still applies on 3.0 is not stated on this page.
