# Distill: PixVerse Prompt Tips (Basic Edition)

## WHAT THIS IS

PixVerse's official beginner guide to writing prompts for its video generator, covering text-to-video, image-to-video and character-to-video. It is short and basic by design: what a prompt is, what language to write it in, and the three content ingredients it teaches — descriptive text, instruction parameters, and emotional atmosphere. Everything below is from that page [PUBLISHED]; see FLAGS for a gap between what the introduction promises and what the retrieved body contains.

## THE USEFUL CONTENT

**What a prompt contains.** The guide says a prompt generally includes four things: descriptive text, instruction parameters, emotional atmosphere, and reference style [PUBLISHED].

**Language: write in English.** "It is recommended to use English for input as PixVerse understands English best and yields the best results." Other languages are accepted — "PixVerse's model can handle input in any language" — but English is the stated best case [PUBLISHED].

**Descriptive text — the formula.** Describe the content in natural language, "as simple and detailed as possible," and avoid ambiguity, classical language, poetry, or idiomatic expressions. If you don't know how to describe the shot, the guide gives an explicit formula [PUBLISHED]:

> **subject + subject description + action + environment** — i.e., "What + where + doing what."

Its worked example [PUBLISHED]:

> "A white cruise ship sails slowly across the sea."

Subject (cruise ship) + description (white) + action (sails slowly) + environment (across the sea). One plain sentence, no ornament.

**Instruction parameters.** Prompts typically also carry technical parameters: video length, resolution, frame rate. The guide states PixVerse's defaults at the time of writing: a default length of 4 seconds and a default resolution of 1408x768, with longer videos promised in future updates. Upscaling can raise resolution to 4K, "significantly enhancing video quality but also increasing generation time" [PUBLISHED].

**Emotional atmosphere.** Add the emotional tone or atmosphere of the video; the guide says this is the lever for controlling facial expressions and the mood of the environment. Its worked example [PUBLISHED]:

> "A girl with long hair looks at the camera with a melancholy expression."

Note the pattern: the emotion is attached to a visible behaviour (looks at the camera) and a readable expression (melancholy), not left as an abstract mood word floating free of the subject.

## WHAT IT MEANS FOR MAKING

- The formula is a completeness check for any single-shot prompt: if one of the four slots (subject, description of the subject, action, environment) is missing, the model fills the gap itself — usually with something generic. Writing the four slots takes one sentence.
- Plain beats pretty. The explicit ban on poetry, classical phrasing and idioms is a real working rule: metaphor in a prompt is ambiguity the model resolves at random. Say what is literally in front of the camera.
- Atmosphere is a separate, deliberate layer added after the literal description — first say what happens, then say how it feels, and anchor the feeling to a face or a behaviour so it has something visible to act on.
- Know the defaults before you prompt around them: a 4-second, 1408x768 generation is the baseline unit this guide assumes, so anything longer or sharper is a parameter decision (or an upscale pass with a time cost), not something the prose prompt alone delivers.
- English prompts are the vendor-recommended default even for non-English-speaking makers — worth knowing when a team is prompting in another language and getting weaker results.

## FLAGS

- **Missing fourth section.** The introduction names "reference style" as a prompt component that "will be explained in detail," but the page text retrieved ends at section 3.3 (Emotional Atmosphere); no reference-style section appeared in the fetched text [MEASURED — from the retrieval itself]. This distill does not invent its contents. A direct curl of the URL returns only the JavaScript shell of the Notion-hosted page (no readable text), and the Internet Archive snapshot route was blocked during this pass, so the gap could not be closed from a second source.
- The stated defaults (4 seconds, 1408x768) read as early-product values and the page itself says longer videos were still to come; treat them as a dated snapshot of the product, not current specifications [PUBLISHED, with the dating concern noted here].
- "PixVerse understands English best and yields the best results" and the 4K-upscale quality claim are the vendor's assertions about its own product, not independently measured results [PUBLISHED].
- This is the *Basic* edition; nothing here covers negative prompts, camera-movement vocabulary, or multi-shot structure — the page simply does not go there, so don't read its silence as "PixVerse can't do those things" [INFERRED].
