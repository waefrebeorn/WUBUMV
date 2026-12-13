# Distill — 8frame: "Veo 3.1 Prompt Guide: 25 Examples That Actually Work"

Source: https://www.8frame.co/blog/veo-3-prompt-guide (published 2026-06-03; examples generated May 2026)

## WHAT THIS IS

A working prompt guide for Google Veo 3.1, published by 8frame (a multi-model canvas tool). It gives a six-element prompt formula, 25 complete tested prompts in five categories (cinematic ads, brand films, character moments, product hero shots, stylized/experimental) each with a short note on what actually came out and a variant, plus sections on dialogue, audio cues, motion blur, camera language, common failures, reference images, and an FAQ. All 25 prompts are quoted in full in page.txt; the load-bearing ones are quoted below. [PUBLISHED]

## THE USEFUL CONTENT

### The formula

"The Veo 3.1 prompt formula is: **Subject + Action + Environment + Camera + Lighting + Mood**. All six elements, every prompt." [PUBLISHED] Dropping one leaves the model filling that dimension with a default. Working length: "60 to 120 words is the working range. Shorter than 60 words leaves too many elements for the model to fill in by default. Longer than 120 words and the model starts to lose track of elements it encountered early in the prompt." [PUBLISHED]

Element notes:

- **Subject** — be specific, because "Veo doesn't have reference conditioning the way Seedance does, so your text description is doing all the work on appearance." Weak: "A man walks into a cafe." Strong: "A man in his 30s, close-cropped beard, charcoal sweater, walks into a sunlit Paris cafe." [PUBLISHED]
- **Action** — state pacing and direction: "'Walks slowly' and 'strides across' produce different energy... 'moves toward camera' vs. 'walks past camera left to right.'" [PUBLISHED]
- **Environment** — architecture, period, weather, textures. "'An industrial loft with exposed steel beams, concrete floor, afternoon light coming from north-facing windows' beats 'a modern interior.'" [PUBLISHED]
- **Camera** — lens focal length (24mm wide, 85mm portrait, 135mm telephoto), movement (static, slow push-in, tracking, handheld, crane up, aerial), depth of field (shallow, deep, rack focus), shot size. [PUBLISHED]
- **Lighting** — source, direction, quality. Film shorthand works: "'rembrandt lighting from camera left' works"; exposure can be specified in stops: "'Golden hour backlight, two stops underexposed, rim light from screen right'." [PUBLISHED]
- **Mood** — "One or two adjectives that aren't just visual. 'Tense, unsettled' vs. 'warm, nostalgic.'" It steers pacing, color temperature, and how subjects hold themselves. [PUBLISHED]

### Dialogue and audio

- "Wrap spoken lines in quotation marks and specify the speaker." Example given: "She looks at the camera and says, 'Come find us.'" Adding "'lip sync, audio included' as an instruction reduces the rate of mouth-movement drift." [PUBLISHED]
- Hit rate, stated plainly: "Dialogue prompts work on roughly 60% of first-generation attempts. Run two to three takes and use the cleanest." Budget two to three takes for any dialogue prompt. [PUBLISHED]
- Dialogue inside a full prompt, verbatim (Prompt 5): "Two friends laugh at a small restaurant table at night, warm candlelight between them, bokeh of other diners behind. Medium two-shot, static camera. One friend says "This is exactly what I needed." Lip sync on speaker. Warm, intimate, real." Result note: "Dialogue prompt worked on the second take. First take had slight mouth-movement lag, second was clean enough to use without dubbing." [PUBLISHED]
- Audio cues go in the mood section at the end of the prompt: ambient type ("rain on glass, distant traffic, no music"), score mood ("sparse piano, minor key, unresolved"), or effects ("high heels on marble, echo"). [PUBLISHED]

### Motion blur — the shutter lever

"Specify shutter equivalent to control motion blur. '1/48 shutter equivalent, 24fps' gives you classic film motion blur. '1/250 shutter equivalent' gives you crisp motion for product shots. '1/60 shutter equivalent, 60fps' gives you the hyperreal sports look. This is one of the most underused Veo levers." [PUBLISHED] In a worked prompt (olive oil pour): "Slow motion, 1/500 shutter equivalent to freeze the stream edge" — result: "The 1/500 shutter specification slowed the edge of the pour exactly as intended." [PUBLISHED] Frame rate can also be named in the prompt ("60fps", "Fast, kinetic, determined. 60fps."). [PUBLISHED]

### Camera move language

Named moves Veo 3.1 responds to: push-in / pull-out, tracking shot, crane up / crane down, Dutch angle with degrees ("15-degree Dutch angle"), rack focus ("rack focus from foreground object to subject"), whip pan with direction. [PUBLISHED] Compound moves work: "'start static, slow push-in beginning at 2 seconds, ending on extreme close-up.' Veo 3.1 will distribute the move across the clip." [PUBLISHED]

### Failure fixes (the troubleshooting list)

- **Muddy lighting** — multiple light sources with no directions. Fix: give each source a direction: "Candlelight from screen left, neon from the window behind, no fill." [PUBLISHED]
- **Flicker artifact** on reflective surfaces (glass, water, metal) — the model can't decide where its invented light source is, so it moves it. Fix: "anchor your key light to a specific source and direction. 'Hard key light from a single overhead fixture, 6 feet up, camera right.'" [PUBLISHED]
- **Physics failure (cloth, liquid, hair)** — a contradiction between described motion and environment: fast motion in still lighting, or a still subject in a "windy" environment. "Be consistent: if the subject is moving fast, the environment should reflect that. If it's still, commit to stillness." [PUBLISHED]
- **Character inconsistency mid-clip** — "If you describe your character in the first line, the model holds the description for about 3 to 4 seconds before it starts to drift. For clips longer than 5 seconds, keep the character description prominent and specific. Avoid long environment descriptions that push the character description far from the start." [PUBLISHED]
- **Killed physics** — "'perfect symmetry' or 'perfectly still' applied to natural subjects (water, cloth, hair, smoke) tends to suppress the physics engine. Drop that language and let the model handle subtle natural motion." [PUBLISHED]

### Characters and reference images

- "Two characters work well. Three is where prompt-adherence starts to degrade." For two: describe both fully at the start, specify relative positions ("one standing, one seated across from her"), attribute each action clearly. [PUBLISHED]
- Veo 3.1's single reference image conditions style only — "color temperature, contrast, and stylistic language, not for subject identity... Don't expect it to lock character appearance: for that, Seedance or Happy Horse (1 to 9 character references) are better choices." [PUBLISHED]
- Aspect: 16:9 cinematic, 9:16 social. "Avoid 1:1: the picker offers it, but the provider rejects it." (On 8frame.) [PUBLISHED]
- Veo 3 → 3.1 changes that matter for prompting: better dialogue sync, better motion blur handling, more faithful named camera moves (3 "would sometimes flatten a specified camera move into a subtle zoom"), and exposure in stops now lands. Veo 3 prompts still work in 3.1. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- The six-element order doubles as a checklist: subject specificity carries character consistency because there is no reference conditioning; camera and lighting are written in working cinematography language (lens lengths, named moves, light direction, stops), not adjectives.
- Two levers here are easy to miss elsewhere: shutter-equivalent wording for motion blur, and timed compound camera moves ("beginning at 2 seconds") that the model distributes across the clip.
- The failure list is a diagnostic order: muddy light = missing directions; flicker = unanchored key light; broken physics = motion/environment contradiction; drifting character = description buried or clip past ~4 seconds. Each failure has a prompt-side fix, no settings change.
- Dialogue is a budgeted gamble, not a guarantee: roughly 60% first-take success, two to three takes planned, quotes + named speaker + "lip sync, audio included" as the syntax.
- Word budget is a real constraint: 60–120 words. Past that, early elements get lost — which is the same reason the character description has to stay near the front.

## FLAGS

- Vendor guide: every example was generated on 8frame's own canvas, and the page ends in a pitch for it ("generation is paid from $19/month"). Platform specifics (clip lengths of 4/6/8 seconds, Veo opening on 3.1 Fast, the 1:1 rejection, no upscaler) are 8frame's, not Veo's in general. [PUBLISHED]
- Result notes are the vendor's own one-to-two-sentence observations from their generation queue (May 2026); the 60% dialogue figure is their stated rate, not an independent benchmark. [PUBLISHED]
- Title says "Veo 3 Prompt Guide"; the content is about Veo 3.1 throughout. [PUBLISHED]
- The guide's claim that Veo has no reference conditioning sits next to its own section on single-image style reference — the distinction it draws is style vs. identity, worth keeping straight when quoting it. [PUBLISHED]
