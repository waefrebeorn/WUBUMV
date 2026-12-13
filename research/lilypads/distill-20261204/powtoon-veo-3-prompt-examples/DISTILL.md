# Powtoon — "Veo 3 Video Prompt Examples and Best Practices"

Source: https://www.powtoon.com/blog/veo-3-video-prompt-examples/ (Powtoon Blog; author bio: Hanna Abitbul)
Retrieval: plain fetch, full text saved as page.txt.

## WHAT THIS IS

A vendor blog post [PUBLISHED] teaching Veo 3 prompt structure: an 8-part framework, three worked example prompts quoted in full, lighting and camera phrase lists, audio rules, and two fill-in templates. It is aimed at marketing/training video makers, and its examples are a brand storyteller, a product showcase, and a social-media gag — no narrative drama. Veo 3 facts as stated on the page: native audio (dialogue, effects, music in one pass), available through Flow on the AI Ultra plan at $250/month, 150 credits per generation out of 12,500/month — about 83 generations a month, so the page pushes planning and testing on Veo 3 Fast.

## THE USEFUL CONTENT

**The 8-part framework, in the page's order:**

1. Scene – one clear sentence describing the overall action and vibe
2. Visual style – cinematic, realistic, animated, surreal
3. Camera movement – static, slow pan, tracking, aerial
4. Main subject – who or what the camera focuses on
5. Background – setting and era if relevant
6. Lighting and mood – emotional tone through lighting choices
7. Audio cue – music, ambience, or sound effects
8. Color palette – the overall color scheme

**Worked example 1 (character storytelling), verbatim:**

> A weathered sea captain with a thick grey beard and blue knitted hat stands at a ship's railing, gesturing toward stormy ocean waves. Cinematic close-up with slow dolly-in on his weathered face. Golden hour lighting with dramatic shadows. He says: "The ocean teaches you respect, one wave at a time." Audio: ocean waves crashing, wind, no background music. Color palette: deep blues, warm amber, weathered browns. (no subtitles)

Note the shape: subject with fixed appearance details first, camera move, lighting, the spoken line, an Audio: line that also bans music, palette, and the "(no subtitles)" closer.

**Example 2 (product showcase), verbatim:**

> Premium smartwatch rotates elegantly on a glass surface in a minimalist studio. 360-degree camera movement revealing all angles. Clean, bright lighting with subtle reflections. Professional female voice-over highlights key features. Audio: soft corporate music, clear narration. Color palette: pristine whites, metallic silver, accent blue. Modern tech aesthetic.

**Example 3 (social), verbatim (condensed only for the framing sentence):** a golden retriever in sunglasses at a café table "typing" on a laptop; handheld camera; passersby react; "Audio: café ambience, keyboard clicking sounds, cheerful indie music. Color palette: warm café browns, golden fur tones, vibrant street colors."

**Dialogue and audio rules:**

- Format speech as: Character says: [exact words] — the page advises this "rather than using quotes," and always add "(no subtitles)" to keep text overlays off. (Its own Example 1 uses quotes inside the says: line — see Flags.)
- Define background audio explicitly or the model adds its own; write "No background music" when you want pure ambience.
- Environmental audio is a named list: "Audio: birds chirping, leaves rustling, distant water flowing"; effects likewise: "Sound effects: footsteps on gravel, door creaking, phone ringing."

**Lighting phrases worth copying:** "Golden hour sunlight streaming through tall windows"; "Soft overcast daylight with even shadows"; "Warm tungsten spotlighting from camera left, creating Rembrandt lighting"; "Chiaroscuro lighting with deep blacks and bright highlights"; color temperature stated numerically — "Warm 3200K lighting for intimate scenes," "Cool 5600K daylight for professional content." Troubleshooting adds: name "soft rim light," "studio key lighting," "dramatic shadows" — vague terms like "well-lit" give dull results.

**Camera phrases:** "Slow dolly-in building intimacy"; "Dolly-out revealing context"; "Smooth tracking shot following character"; "Overhead tracking revealing relationships"; "Locked-off medium shot emphasizing performance"; "Wide establishing shot."

**Genre tone recipes:** Cinematic drama = "cinematic lighting" + "shallow depth of field" + warm palette + slow deliberate moves. Corporate = "clean lighting," "professional aesthetic," neutral palette, stable camera. Social/viral = "handheld style," "natural lighting," "vibrant colors," dynamic movement, upbeat audio. Documentary = "realistic lighting," "handheld camera," "natural environments." Style can also be named directly: "In the style of a Wes Anderson film with symmetrical framing."

**Character consistency (the page's method):** Veo 3 has no built-in consistency feature, so reuse one exact description everywhere. Its template, verbatim:

> "Sarah, a woman in her early 30s with shoulder-length auburn hair, wearing a navy blue business suit and silver-rimmed glasses, with a confident but approachable expression"

**Positive phrasing rule:** don't say what you don't want — instead of "no walls," say "open desert landscape" or "infinite white background."

**Two fill-in templates.** Product demo: "[Product name] showcase video. [Product] positioned on [surface]. [Camera movement] revealing [key features]. Professional lighting with [lighting style]. Voice-over explains [benefits]. Audio: [music style] with clear narration. Color palette: [brand colors]." Interview: "[Character description] sits in [setting]. Medium shot with [camera behavior]. [Character] looks into camera and says: [dialogue]. Warm, professional lighting. Audio: clear speech, subtle [background sound]. No subtitles."

**Credit discipline:** plan the concept fully before prompting, test on Veo 3 Fast, reserve full Veo 3 for final shots, and keep a prompt library of what worked.

## WHAT IT MEANS FOR MAKING

The transferable core is the fixed slot order — scene, style, camera, subject, background, lighting, audio, palette — which is the same discipline as the other prompt grammars in this corpus, in a simpler eight-slot form a maker can memorize. Two details are worth carrying: the Audio: line does double duty (it names wanted sounds AND bans music in the same breath), and lighting is specified with named setups and Kelvin numbers instead of mood adjectives. The character method here is the weakest form in the corpus — one prose description pasted across prompts, no reference images — which the PixMind guide (item 125) shows holding identity on only 9 of 30 shots; treat this page's consistency advice as the floor, not the method.

## FLAGS

- Vendor content: Powtoon sells the editor the post keeps recommending for finishing Veo clips; the craft sections stand apart from the pitch. [PUBLISHED]
- Internal contradiction on dialogue syntax: the best-practice text says format speech as Character says: [exact words] "rather than using quotes," but its own Example 1 writes He says: "The ocean teaches you respect…" with quotation marks. The distill records both; the corpus's other Veo guides disagree with each other on this too (#518 vs #525), so the point stays unsettled. [PUBLISHED]
- No tests or success rates anywhere — "tested by creators and consistently produce professional-quality results" is asserted, not shown. [PUBLISHED]
- Pricing and credit figures ($250/month Ultra, 150 credits/generation, 12,500/month) are the page's own undated claims. [PUBLISHED]
- Scope is marketing/training/social clips; nothing on multi-character scenes, series continuity, or failure rates. [INFERRED from the page's contents]
