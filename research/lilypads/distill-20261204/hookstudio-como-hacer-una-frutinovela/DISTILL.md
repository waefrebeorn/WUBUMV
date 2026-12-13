# Hook Studio — "How to make a frutinovela (AI fruit drama), step by step"

Source: https://www.hookstudio.ai/guides/como-hacer-una-frutinovela
By Ricardo Rivero, Hook Studio, October 29, 2026. Retrieved in full via plain fetch.
Note: despite the Spanish URL slug, the guide itself is written in English; the episode's dialogue is in Mexican Spanish, and the copyable prompts are in English with Spanish delivery directions. Spanish wording is quoted with translations where it matters.

## WHAT THIS IS

A vendor how-to from Hook Studio (an AI reel maker) that documents one real episode end to end: the cast, the copyable prompts, per-scene costs, and what went wrong. A frutinovela is a short AI telenovela whose characters are whole people with a fruit for a head. The guide's definition is strict: a human face on the fruit, and ALL of the character's skin — neck, arms, hands, legs — in the fruit's color and texture (strawberry-red arms with seeds, banana-yellow hands). A fruit with a face sitting on a table is the older "talking fruit" video, not a frutinovela [PUBLISHED]. Characters talk to each other, never to the camera, and every episode ends on a cliffhanger [PUBLISHED].

Genre background the guide cites: "frutinovelas" had no Google Mexico searches before March 2026, then 49,500 in April 2026 (DataForSEO figures quoted by the guide) [PUBLISHED]. The best-known character, Banana Negra, is from @frutystory, which the guide says reached almost a million TikTok followers in five weeks (via EFE) [PUBLISHED]. The guide also records criticism of the genre — Cenital argues violence and misogyny drive it — and states its own episode avoids both [PUBLISHED].

## THE USEFUL CONTENT

**The one line that makes it a frutinovela.** Milenio's tutorial starts from a one-liner: "Estilo Disney Pixar, una fresa con vestido de gala en una mansión, 3D" ("Disney Pixar style, a strawberry in a gala dress in a mansion, 3D"). The guide's verdict: that gives you a fruit in a gown. The line that makes it a frutinovela is the one about the fruit-colored skin [PUBLISHED].

**Copyable prompt 1 — a character (cast still):**
"A frutinovela character: a full person with a [fruit] for a head. A human face on the fruit ([eye color] eyes, long lashes, [expression]), and all of her skin (neck, arms, hands, legs) is the color and texture of the [fruit], with [seeds / skin detail]. She wears [clothes] and [accessories]. Full-body shot from the knees up, standing in a neutral bright room, 3D animated-film render, high-end quality." [PUBLISHED]

**Copyable prompt 2 — a scene (character still used as reference):**
"A frutinovela scene: a telenovela where every character is a full person with a fruit for a head, and all of their skin is the color and texture of their fruit. Wide shot, knee-up, of two characters talking to each other in [place] in the [time of day]. [Name 1]: [her look, same as the reference]. [Name 2]: [his look]. [Emotion of 1] on her side, [emotion of 2] on his. Pixar-style 3D render, high-end animated film quality." [PUBLISHED]

**Copyable prompt 3 — a talking clip with two speakers:**
"Smooth, steady camera, no shaking. [Name 1] says in Mexican Spanish, in a hurt, trembling woman's voice: "[line 1]" Then [Name 2] says, in a smooth, nervous man's voice: "[line 2]" They look at each other, not at the camera. 8 seconds." [PUBLISHED]

**Pipeline order (the discipline is the technique):**
1. Cast first: one still per character before any scene. Every scene still takes the character still as a reference, so the character is identical across scenes [PUBLISHED].
2. One still per scene, fixed before it moves. A still costs 11 credits; a clip costs hundreds. The still-stage check caught an extra table standing in a doorway and a floating hand — an 11-credit fix instead of a ruined clip [PUBLISHED].
3. One talking clip per scene, 8 seconds or less. Each line goes in quotes with who says it, the accent, and a voice description ("a smooth, smug telenovela villain's voice", "a grave, raspy old grandmother's voice"). Two characters can talk in one clip; the guide reports the model got every word right, in order, with two voices in one take [PUBLISHED].
4. Render with a series label ("Frutinovela · Part 1") and "To be continued..." on the last shot; trim the silent start of each clip [PUBLISHED].
5. Music goes on at posting time, from the platform sound library — the clips carry only voices. The genre's signature song is "Kamin" by EMIN and JONY [PUBLISHED].

**The 4-scene episode structure:**
1. The accusation — someone shows proof. Two people, one room. (Valentina shows a phone: "Who is Piñita?")
2. The denial — the accused lies and a third person walks in. (Rodrigo: "She's my accountant." Piña arrives with a suitcase.)
3. The twist — someone with authority drops the secret. (Abuela Uva: "Valentina is your sister.")
4. Silent close-up — no words. Two faces, and the text "To be continued..." [PUBLISHED]

**Failures and fixes (all from the one real session):**
- First generation was a strawberry with a face sitting on a kitchen counter — it passed the checks but is not a frutinovela. Fix was in the prompt: whole people, fruit head, fruit-colored skin [PUBLISHED].
- The default "organic" style (phone-photo look) failed the realism check on fruit characters. Frutinovelas need the cinematic "commercial" style [PUBLISHED].
- A fast phone-style camera shake smeared into motion blur. Ask for smooth, steady movement [PUBLISHED].
- "Head to toe" framing crops the feet anyway. Ask for knee-up framing [PUBLISHED].

**The real episode's numbers:** "It's your brother", Part 1 — 23.9 seconds, 4 scenes, made with Kling 3 at 1080p. Dialogue in Mexican Spanish: Scene 1, kitchen, 8s — Valentina: "Who is Piñita? And why does she send you hearts?" Rodrigo: "She's... she's my accountant." Scene 2, entrance hall, 6s — Piña: "Rodrigo, my love, did you tell her we're going to Cancún?" Scene 3, staircase, 8s — Abuela Uva: "Nobody is going anywhere. Rodrigo, Valentina is your sister." Scene 4, close-up, 5s, silent — both cover their mouths [PUBLISHED]. Cost: 6 stills at 11 credits = 66; clips 229 + 172 + 229 + 96 = 726; total about 800 credits, about $7 on the $20/month Concept plan (2,300 credits) [PUBLISHED]. A failed clip returns its credits [PUBLISHED]. The guide contrasts this with the usual 5–6 tool chain (ChatGPT/Gemini script, Nano Banana/Midjourney characters, Kling/Veo clips, ElevenLabs voices, CapCut edit) at 3–7 hours per episode, citing Spanish press tutorials [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- The genre's identity lives in one prompt sentence: fruit head plus fruit-colored skin over the whole body. Drop it and you get the older talking-fruit format. This matches the cast-sheet discipline seen elsewhere in the corpus: state the full appearance block once, in the cast still, and let references carry it [INFERRED].
- The four-scene shape (accusation → denial + entrance → authority twist → silent reaction) is a reusable serial engine: each scene is one clip of 8 seconds or less, and the last scene spends no dialogue at all — the held reaction plus "To be continued..." is the hook.
- Fixing at the still stage is the cost control: stills are roughly 1/20th the price of a speech clip, so every composition error (extra furniture, floating hands) should be caught and fixed while the scene is still a picture.
- Two speakers in one clip, with lines in quotes and a voice description per speaker, held word-perfect in this session — worth testing against the one-speaker-per-clip habit.

## FLAGS

- Vendor guide: Hook Studio sells the tool, and the workflow shown is its own one-chat pipeline. Prices (11 credits/still, ~800 credits/episode, $20 Concept plan) are the vendor's own, dated October 29, 2026 [PUBLISHED].
- The "model got every word right" claim rests on a single 4-clip episode made by the vendor; no failure rate across episodes is given [PUBLISHED].
- Search-volume and follower figures are second-hand (DataForSEO and Spanish press, as cited by the guide), not independently checked here.
- The episode's cost and timings come from one session on Kling 3 at 1080p inside Hook Studio; costs in other tools will differ.
- The guide's own framing of the genre's criticism (violence, misogyny) is noted but its claim to have avoided both is the vendor's description of its own episode [PUBLISHED].
