# Research Lane E — Still-Image Prompting for Brainrot / Fruit-Soap Melodrama First Frames and Storyboards

**Date:** 2026-11-27
**Lane:** E — Stills / First Frames / Storyboards
**Scope:** Composition for melodrama stills (9:16 and 16:9), exaggerated facial expression and body language, text-in-image (worn numbers, printed laws, banners, signs), fruit-soap / brainrot style tokens, negative prompts for character stills, and storyboard / panel prompting for video pre-production.
**Evidence rule applied:** Every numbered finding carries a source (URL or named publication) and one tag: [guide] · [docs] · [corpus] · [community] · [paper]. Verbatim prompts are reproduced only where published in the source. Honest negatives are listed separately at the end.

---

## Summary

Published prompting guidance converges on a small, repeatable stills discipline that maps directly onto fruit-soap first frames: (1) write composition into the prompt itself — shot size, subject position in the frame, what fills top/middle/bottom — rather than relying on an aspect-ratio parameter alone, especially in vertical 9:16 where models default to landscape composition; (2) in 9:16, use one subject per frame, face in the top third, quiet bottom third for captions, and alternating singles instead of a conventional two-shot, while in 16:9 use two-shots, over-the-shoulder (OTS) pairs, and foreground-shoulder framing to hold a confrontation in one frame; (3) do not prompt an emotion word alone — name the emotion and then describe the visible face (brows, eyes, mouth/jaw) and give hands/weight a specific job, placed early in the prompt and framed close enough to read; (4) for in-image text, all three major documented systems (Ideogram, FLUX, Midjourney) require the exact wording in double quotation marks, early in the prompt, short, with explicit placement and lettering description — Ideogram is the guide-consensus strongest for text on objects/clothing/signs, FLUX.2 adds placement + style + size + hex colour; (5) the fruit-soap look in the only genre-specific guides found is not a single magic token but a stack: glossy fruit skin + one accessory + hyper-saturated colour + soft studio lighting + Pixar-style 3D, with the cast description copied word-for-word across every frame; the generic 3D-render literature decomposes the same look into render-engine cue + lighting cue + material cue (e.g. octane render / soft studio lighting / glossy plastic); (6) negative prompts are model-specific, not universal — SDXL has a real negative field with a standard anatomy/quality/watermark list, FLUX was not designed for long negatives and FLUX.2 documentation says it does not support negative prompts (describe positively instead), and Midjourney uses `--no`; and (7) storyboards stay consistent by separating continuity rules (identity, clothing, props, light, layout — repeated verbatim / anchored by a reference image) from per-frame instructions (one beat, one framing purpose per panel), either as a single grid generation that is then split, or as shot-by-shot generations reusing the same fixed description block and reference.

The weakest evidence area is genre-specificity: there are fruit-drama production guides (CreatVid, Vmake, VidFlux, a Hollywood Record report, an Alici case study) with verbatim fruit prompts, but no published prompt guide was found that defines a tested token set named for “fruit-soap” / “brainrot” as a stills style, and no prompting guide was found that specifically addresses worn wealth/status numbers on a forehead or printed “laws” on a set as a technique — those uses must be extrapolated from the general text-on-object guidance in Finding 15–19.

---

## Numbered Findings

### A. Composition — general, vertical 9:16, and landscape 16:9

**1. A still prompt should decide seven things — subject, medium, environment, lighting, colour, mood, and composition (framing) — and be written as a short description, not a list of orders.**
- Tag: [guide]
- Source: PromptXP, “How to Write Midjourney Prompts (V8.2): Formula + Examples” — https://www.promptxp.app/guides/how-to-write-midjourney-prompts
- Note: The guide attributes the seven-part list to Midjourney's Prompt Basics page and gives the formula: `[medium] of [subject] [environment], [lighting], [colour], [mood], [composition] --parameters`
- Verbatim example: “Studio product photo of a matte black ceramic coffee mug on a walnut table, soft window light from the left, muted earth tones, calm minimal mood, close-up --ar 4:5 --no text, logo”

**2. FLUX.2's documented structure is Subject + Action + Style + Context, with word order as priority — main subject first, then key action, critical style, essential context, secondary details; 30–80 words is “usually ideal for most projects.”**
- Tag: [docs]
- Source: Black Forest Labs, “Prompting Guide — FLUX.2 [pro] & [max]” — https://docs.bfl.ml/guides/prompting_guide_flux2
- Verbatim guidance: “Word order matters - FLUX.2 pays more attention to what comes first.” / “Short (10-30 words): Quick concepts and style exploration / Medium (30-80 words): Usually ideal / Long (80+ words): Complex scenes”

**3. FLUX's unified prompting guide orders a prompt as image type/medium, subject, setting, light, then framing/detail (shot size, angle, lens, depth of field), and says to omit quality tags such as “masterpiece.”**
- Tag: [docs]
- Source: Black Forest Labs, “Building a Good Prompt” — https://docs.bfl.ml/guides/prompting_unified_building
- Verbatim example: “Ultra-wide cinematic shot of a fog-drenched coastal highway at dawn, cliffs on one side, turquoise sea on the other, a single vintage car with headlights on, soft golden rim light”

**4. Google's Gemini image best practices say: be specific, provide context/intent, use step-by-step instructions for complex scenes, describe positively rather than “no cars,” and control the camera with photographic/cinematic terms.**
- Tag: [docs]
- Source: Google Cloud, “Gemini image generation best practices” — https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-generation-best-practices
- Verbatim examples from the source: “wide-angle shot”, “macro shot”, “low-angle perspective”; positive reframing example: instead of “no cars”, “an empty, deserted street with no signs of traffic.”

**5. Google's Gemini 2.5 Flash Image guide states the core principle as narrative description over keyword lists, and gives a photorealistic template that ends with aspect-ratio / orientation.**
- Tag: [docs]
- Source: Google Developers Blog, “How to prompt Gemini 2.5 Flash Image Generation for the best results” — https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/?utm_source=www.aiweekly.com&utm_medium=newsletter&utm_campaign=the-ultimate-google-nano-banana-prompting-framework&_bhlid=d4299a1588ff3575419fb49fe587208d5af476b7
- Verbatim: “Describe the scene, don't just list keywords.” Template: “A photorealistic [shot type] of [subject], [action or expression], set in [environment]. The scene is illuminated by [lighting description], creating a [mood] atmosphere. Captured with a [camera/lens details], emphasizing [key textures and details]. The image should be in a [aspect ratio] format.”

**6. Vertical composition must be written into the prompt, not left to the aspect parameter: models default to landscape composition, so a 9:16 output without vertical directing language is “a landscape composition squeezed into a tall frame.”**
- Tag: [guide]
- Source: InVideo, “Generating Vertical Shots for AI Micro-Drama” — https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/
- Verbatim prompt fragment from the source: “vertical 9:16 frame, close-up, her face in the top third, rain-streaked window filling the lower two thirds” — contrasted in the guide with “close-up of her face”, which it says produces a landscape close-up that happens to be tall.

**7. For vertical micro-drama, the published composition rules are: face in the top third with eyeline near the top-third line, bottom third visually quiet for captions, respect UI safe zones (bottom caption band, right-edge buttons, top status bar), one subject per frame, and layer depth vertically (foreground low, subject above it, environment behind).**
- Tag: [guide]
- Source: InVideo, “Generating Vertical Shots for AI Micro-Drama” — https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/
- Verbatim: “A 9:16 frame doesn't have the width for a conventional two-shot; stage dialogue as alternating singles and let the cut carry the exchange.”

**8. For 9:16 Reels framing, a second guide independently gives the same geometry: generate in 9:16 from the start (do not crop 16:9), keep the bottom third quiet, put the eyes high, name shot size and lens in photographic terms, and leave explicit empty space for titles/subtitles.**
- Tag: [guide]
- Source: AI Creator Academy, “How to frame AI images for 9:16 Instagram reels” — https://ai-creator.academy/blog/how-to-frame-ai-images-for-9-16-reels
- Verbatim example: “Medium close-up portrait of a Latina woman in her thirties with long dark wavy hair and gold hoop earrings, wearing a rust linen shirt, eyes positioned high in the frame, plain warm beige wall behind her with empty space above her head, soft window light from the left, the lower part of the frame shows only her shirt and a plain wooden table edge, 50mm lens at eye level, natural skin texture, well-exposed, no text, no logos”
- Note in source: it borrows Meta's Reels-ad safe margins (about 35% bottom, 14% top, 6% sides free of text/key elements) and states Meta publishes no separate numbers for organic Reels.

**9. Aspect ratio changes compositional tendency, not just canvas shape: 16:9 encourages horizontal relationships, two-subject relationships, environment and negative space beside a subject; 9:16 encourages a centred figure, foreground-to-background depth, and room above/below.**
- Tag: [guide]
- Source: GeminiOmni AI, “AI Image Aspect Ratios: Choose the Right Canvas Before You Generate” — https://geminiomni-ai.com/blog/ai-image-aspect-ratio-guide
- Verbatim examples: “Vertical 9:16 composition for a phone screen.” / “Wide 16:9 website hero, compact silver camera on the right third of a dark walnut desk, soft window light from left, uncluttered dark negative space across the left half, no text or logos.”

**10. General composition vocabulary that guides say models respond to includes explicit placement language — “subject placed on the left third of the frame”, “eyes on the upper third”, “centered symmetrical composition”, “generous negative space on the right”, “close up filling the frame” / “tight crop on her face”, and foreground/middle-ground/background stacking.**
- Tag: [guide]
- Source: AyeCreate, “Composition in Photography” — https://ayecreate.ai/blog/composition-in-photography/
- Note: The same guide states vertical formats (9:16, 2:3, 3:4) give “room for full figures, height and stacked elements”, and for a social post with text: “vertical format, subject in the lower two thirds, quiet area at the top for text” — note this top-text variant conflicts with Finding 7's bottom-quiet-for-captions rule; the difference is whether the text is a title added in the still itself (top) or burned-in/platform captions over video (bottom).

**11. Shot size is named by where the frame cuts the body, and each size has a job — wide for place, medium for action/conversation, close-up for feeling/reaction; medium (waist-up) and medium close-up (chest-up) are the usual dialogue sizes, close-up is shoulders-up.**
- Tag: [guide]
- Source: Hyperdream, “Shot Sizes Explained: Wide, Medium, Close and When to Use” — https://www.hyperdream.co/blog/shot-sizes-explained
- Verbatim: “Wide for place, medium for action, close for feeling.” / “A close-up reads in 2 to 3 seconds. A wide needs 4 to 6.” (duration guidance carried over from video, included because the source states it)

**12. For a two-character confrontation in one frame, published shot-type guidance distinguishes the two-shot (both people visible, shows their physical relationship) from over-the-shoulder (OTS: past one person toward another, shows who is listening and who is speaking); for AI generation, name which person is in front, which faces camera, and which must remain sharp to reduce role swaps.**
- Tag: [guide]
- Source: VIREL, “AI Video Shot Types and Prompt Examples” — https://www.virel.cc/learn/ai-video-shot-types
- Verbatim example: “Over-the-shoulder from behind the seated woman, the standing man faces camera and stays in focus as he answers, medium framing, static camera.”
- Verbatim advice: “Name which person is in front, which faces camera, and which must remain sharp to reduce role swaps.”

**13. In storyboard terms, an OTS panel is drawn as a dark foreground mass (back of head, shoulder curve, maybe an ear) filling one lower corner, with the speaking character in the opposite third looking toward that shoulder; OTS setups come in matched reverse pairs and must not cross the 180-degree line between the characters.**
- Tag: [guide]
- Source: StoryboardArt, “What Is an Over the Shoulder Shot? (And Why Movies Use It)” — https://storyboardart.org/storyboard-tutorials/over-the-shoulder-shot-guide/ ; and ScreenWeaver, “Over-the-shoulder shot: definition, film examples and video” — https://www.screenweaver.ai/film-techniques/shot-size/over-the-shoulder
- Verbatim (ScreenWeaver shot-list line): “Medium close-up, foreground shoulder in frame / Eye level, slightly off the line between the actors / 50mm to 85mm / Keep the foreground shoulder on the same side of frame for each character across the scene and never cross the 180-degree line between them.”

**14. A published two-character close-up composition prompt for confrontation uses foreground dominance + vertical contrast: Character A foreground-left, close to camera, back/half-back turned, dominating space; Character B lower-right, leaning back, looking up, expressive face as the emotional focal point.**
- Tag: [corpus]
- Source: PromptGrabber, “Intense Two-Character Portrait Composition” — https://promptgrabber.com/prompt/60041a77-71cf-403e-91a3-aef2e6d91c72
- Verbatim: “A close-up dual-character portrait shot from a high-angle perspective. Character A is positioned in the foreground on the left, close to the camera with back or half-back turned, dominating the visual space to create depth, weight, and a sense of dominance. Character B is situated lower in the frame on the right, leaning slightly back or half-reclining, looking up towards Character A with a clear, expressive face serving as the emotional focal point. The two characters are intimately close with restrained poses and intense relational tension, capturing a quiet moment of approach, confrontation, protection, or suppression.”

### B. Exaggerated facial expressions and body language

**15. A single emotion word is unreliable because the model may apply it to lighting, colour or setting instead of the face; the published fix is: name the emotion, then describe what the face does (eyes, brows, mouth), put it near the start of the prompt, and frame the face close enough to show it.**
- Tag: [guide]
- Source: PhoneDiffusion, “How to Prompt Emotion and Facial Expression in Stable Diffusion” — https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion
- Verbatim example: “a woman laughing, eyes squeezed half shut, wide open-mouthed smile” — described in the source as giving “three visible details instead of one abstract word.”
- Verbatim field notes: “Name the emotion, then describe the eyes, brows and mouth that show it. / Put the expression right after the subject, not at the end of a long prompt. / Frame the face close enough for the expression to be visible.”

**16. The same guide gives a facial vocabulary grounded in Ekman's seven universal expressions, with a visible cue per emotion, plus intensity modifiers, and warns against contradictory emotion stacks.**
- Tag: [guide]
- Source: PhoneDiffusion (as Finding 15), citing Paul Ekman Group, “Universal Emotions” — https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion
- Verbatim cues: anger = “eyebrows down and together with glaring eyes”; contempt = “a one-sided expression”; disgust = “a wrinkled nose”; enjoyment = “a smile with crow's feet at the eyes”; fear = “raised but straight eyebrows, upper eyelids lifted to show the whites of the eyes, and tensed, stretched lips”; sadness = “inner eyebrow corners angled up”; surprise = “raised curved eyebrows, wide eyes and a dropped jaw.”
- Verbatim intensity guidance: “Add intensity words when you need them (a slight smile, a tearful face, screaming in anger)” and “‘angry, happy, calm’ asks for three faces at once, and the model may blend them or favor one.”

**17. In Stable Diffusion / AUTOMATIC1111 workflows, expression strength can be weighted — (word) = 1.1× attention, ((word)) = 1.21×, (word:1.5) = explicit weight — starting small, e.g. (crying:1.2); the unwanted expression can be put in the negative prompt (e.g. ‘smile’ in negative when every portrait grins).**
- Tag: [guide]
- Source: PhoneDiffusion (as Finding 15), citing AUTOMATIC1111 wiki and Hugging Face Diffusers prompting guidance — https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion
- Note: The source explicitly states this weighting syntax does NOT apply in plain Diffusers prompt strings or in PhoneDiffusion itself — it is workflow-specific, not a universal stills technique.

**18. A community emotion-prompting method with the same conclusion — “stop telling the AI what to feel, tell it what to DO with the face” — replaces emotion labels with physical-action descriptions for laughter, sadness and anger.**
- Tag: [community]
- Source: Arijiit Das, “STOP WRITING ‘HAPPY’ — 8 EMOTION SWAPS THAT FIX DEAD AI FACES FOREVER” (Substack) — https://arijiitdas.substack.com/p/stop-writing-happy-8-emotion-swaps
- Verbatim (laughter swap, excerpt): “caught mid-laugh with eyes squinting shut, head tilted back slightly, one hand raised near the chest as if just startled by something funny, genuine uncontrolled laughter, crow's feet visible at the corners of the eyes, mouth open naturally mid-laugh, not posed, not symmetrical”
- Verbatim (anger swap, excerpt): “jaw clenched hard with visible tension in the masseter muscle, staring through the camera not at it, nostrils slightly flared, lips pressed into a thin line, eyes narrowed and completely still, head tilted slightly downward so the gaze comes from under the brow, controlled quiet rage”

**19. For melodrama specifically, the strongest published expression technique found is a visible-behaviour table: replace abstract direction with observable facial/bodily cues per beat, choosing only 2–3 facial actions + one breathing response + one small body action per beat rather than stacking every cue.**
- Tag: [guide]
- Source: GPTProto, “Seedance 2.5 Prompt Guide for Emotional Facial Expressions” — https://gptproto.com/blog/seedance-2-5-emotional-facial-expression-prompt-guide
- Note: This is a video-model guide, included because it is the only sourced guide found that tabulates melodrama-relevant states (holding back tears, suppressed anger, fear, suppressed laughter, embarrassment) as promptable visible cues; no stills-only guide with an equivalent table was found (see Honest Negatives).
- Verbatim mappings: “She looks very sad.” → “Her inner eyebrows lift, her lower eyelids tighten, and her lips remain pressed together.” / “She is angry.” → “Her jaw tightens before her stare hardens, while one nostril widens with a controlled breath.” / Holding back tears = “Glossy lower eyelids; inner brows gradually lift and draw together / Lips press together; lower lip trembles; chin tightens / Swallows once; uneven breathing; slight shoulder tremor”

**20. Body language prompts work when they specify, in order: body orientation, weight/balance, what arms and hands are doing (give hands a task), head/gaze, facial expression, and interaction/contact — hands with no task “tend to end up vague.”**
- Tag: [guide]
- Source: DaVinci, “AI Pose Generator Prompt Guide: 18 Examples” — https://getdavinci.ai/ai-pose-generator-prompt/ ; and AIScribbles, “Poses, Gestures, and Expressions for AI Image Prompts” — https://www.aiscribbles.com/guide/poses-gestures-and-expressions/
- Verbatim (DaVinci assembled example): “Standing, weight on the left leg, right hand on hip, left arm relaxed, three-quarter view facing left, eye-level camera, full body, plain fitted T-shirt and leggings, plain light grey background.”
- Verbatim (AIScribbles formula): “[count and identity] + [body orientation] + [weight and limb position] + [hand action] + [head and gaze] + [facial expression] + [interaction/contact]” — example: “one older adult standing in left profile, weight on the rear leg, both hands gently cupping a mug at chest height, chin slightly lowered, looking at the rising steam with relaxed eyelids and a faint closed-mouth smile”

**21. Pose layering measurably changes the read: base pose alone is stiff/default, + arm/hand modifier adds attitude, + expression/context adds personality — e.g. “standing with hands on hips” reads confident, “standing with arms crossed” reads guarded/skeptical.**
- Tag: [guide]
- Source: EZ Character, “AI Character Pose Prompts: 80+ Keywords for Better Illustrations” — https://ezcharacter.com/guides/ai-character-pose-prompts
- Verbatim: “Layer 1 — Base pose only ‘girl standing’ Generic, stiff, arms at sides / Layer 2 — + Arm/hand modifier ‘girl standing with hands on hips’ Confident, personality emerging / Layer 3 — + Emotional/contextual detail ‘girl standing with hands on hips, slight head tilt, curious expression’ Full personality, production-ready” and “if you don't specify a pose, you get a character standing stiffly, arms at sides, staring at the camera.”

**22. Caricature/exaggeration prompting works by naming the specific feature to exaggerate (not “exaggerate everything”), plus style and mood; “exaggerated facial expressions” as a phrase pushes emotion rather than proportions, and a mood word such as “playful” keeps it light rather than grotesque.**
- Tag: [guide]
- Source: OpenArt, “Best AI Caricature Prompts for ChatGPT & Midjourney” — https://openart.ai/blog/midjourney-prompts-for-caricature/
- Verbatim prompts: “Caricature of a businessman, exaggerated facial expressions, cartoon style, playful” / “Caricature of a sports star, dynamic pose, exaggerated muscles, cartoon style” / “Caricature of a celebrity, big head, small body, humorous, cartoon style”
- Verbatim takeaway: “Caricature prompts work best when you name the feature to exaggerate, the art style, and the setting.” / “Mixing emotion words like ‘playful’ or ‘dramatic’ with specific props gives you the best results.”

**23. For a consistent character across expression variants, published workflow guidance separates fixed identity features from variable expression features: keep facial structure/identity, eye shape/colour, hairstyle/colour, skin tone/palette, clothing/accessories and visual style fixed; vary eyebrow position, eye openness/gaze, mouth expression, tears/blush, facial-muscle movement and emotional intensity — starting from a clear reference image + an explicit preserve/change instruction.**
- Tag: [guide]
- Source: 1min.AI, “AI Face Expression Changer to Create 9 Emotions” (FLUX.2 Max workflow) — https://1min.ai/en-GB/ai-face-expression-changer
- Verbatim workflow: “Original Image → FLUX.2 Max → Expression Prompts → 9 Emotions → Final Expression Sheet” and “The best starting point is a clear reference image combined with specific instructions about what the AI should change and what it should leave untouched.”

### C. Text-in-image — worn numbers/words, printed laws, banners, signs

**24. Ideogram's official documentation: put the exact words in quotation marks, mention the text early, say where it appears, keep it short, and keep the scene simple — anything inside quotation marks is text to render, with spelling/capitals as typed.**
- Tag: [docs]
- Source: Ideogram Docs, “Text in Images” — https://docs.ideogram.ai/prompting/text-in-images
- Verbatim: “Quote the exact words. Anything inside quotation marks is text to render. Keep spelling and capitals as you want them to appear.” / “Mention the text early. Text named near the start of the prompt comes out more reliably than text added at the end.” / “Keep it short. Each extra word raises the odds of a typo or a dropped letter.”
- Verbatim examples: “A risograph poster pasted on a sunlit brick wall with text that reads: ‘Everything you can imagine is real. – Pablo Picasso’” (quotes in source are double quotes) / “On the wall behind the artist, the phrase ‘Inspire Daily’ is painted in large brush strokes across a mural” / “A vintage poster design with the words ‘Ride Free’ curving along the bottom in retro lettering”

**25. Ideogram documents text ON an object (not just on a poster/wall) with the same technique — quoted wording + the object + the rendering method + placement on the object.**
- Tag: [docs]
- Source: Ideogram Docs, “Text in Images” — https://docs.ideogram.ai/prompting/text-in-images
- Verbatim: “A close-up detailed product photo of a vibrant and energetic baseball cap, featuring a stylish red panda embroidered emblem that exudes vitality. The cap is embroidered with the team's name, ‘Red Panda,’ displayed boldly in white bold script font below the sleek red panda design.”
- Relevance: This is the closest documented pattern for worn text (a slogan/name on clothing or an accessory). The docs' own list of placements includes “a slogan on a t-shirt, a brand name on a bottle, a title on a book cover.” No separate “worn number” syntax is documented — see Honest Negatives.

**26. For generated lettering, Ideogram says to describe the lettering by traits (weight, shape, mood — e.g. bold sans-serif, ultra-thin sans-serif, serif, formal script with flourishes, bulbous 1960s hippie-style) rather than relying on a font name; for multiple text blocks, give each block its own words, style and place in reading order (top to bottom), or use a JSON prompt (Ideogram 4.0/4.5) with per-element text / desc / color_palette / bbox.**
- Tag: [docs]
- Source: Ideogram Docs, “Text in Images” — https://docs.ideogram.ai/prompting/text-in-images
- Verbatim multi-block example: “A vintage jazz poster. At the top, the headline ‘BLUE NOTE SESSIONS’ in large gold serif capitals. Below the trumpeter, ‘Live jazz every Saturday night’ in off-white italic serif. At the bottom, ‘THE VELVET ROOM’ in small gold sans-serif capitals.”
- Verbatim limits: “Ideogram handles titles and short blocks well.” / “Text comes out most accurately in English. Non-Latin scripts and accented letters can come out wrong or not at all.” Fix order in docs: regenerate → swap long/unusual words for shorter ones → fix only the text in Studio.

**27. FLUX.2's documented text technique requires five descriptors: quotation marks, placement, style, font size, and colour (hex codes supported for brand text); a comparison of the three vendors' own documentation concludes all three require quoting, short text works best (Black Forest Labs: one to four words), and text should be front-loaded.**
- Tag: [docs]
- Source: Black Forest Labs, “Prompting Guide — FLUX.2 [pro] & [max]” — https://docs.bfl.ml/guides/prompting_guide_flux2 ; comparison: LLMs Blog, “Flux vs Midjourney vs Ideogram: Text in Images” — https://www.llms.blog/posts/flux-midjourney-ideogram-text-in-images
- Verbatim (FLUX.2): “The text ‘OPEN’ appears in red neon letters above the door” / “The logo text ‘ACME’ in color #FF5733” / style examples: “elegant serif typography”, “bold industrial lettering”, “handwritten script”; size examples: “large headline text”, “small body copy”, “medium subheading”
- Verbatim (comparison): “Every tool here treats words inside quotation marks as the text to draw.” / “Midjourney says shorter words or phrases give you a better chance of getting them right. Ideogram says each extra word raises the odds of a typo or a dropped letter. Black Forest Labs' typography rules say one to four words work best.”

**28. Midjourney's text rule is stricter on punctuation: only double quotation marks work (single quotes/apostrophes do not), keep it to a word or short phrase, and use standard Latin letters for best results.**
- Tag: [guide]
- Source: PromptXP, “How to Write Midjourney Prompts (V8.2)” (summarising Midjourney docs) — https://www.promptxp.app/guides/how-to-write-midjourney-prompts ; cross-checked in LLMs Blog comparison — https://www.llms.blog/posts/flux-midjourney-ideogram-text-in-images
- Verbatim: “Midjourney draws text you put in double quotation marks; single quotes don't work.” / “its Text Generation page says single quotes or apostrophes will not work.”

**29. For T-shirt / worn-text work specifically, a prompt corpus guide claims Ideogram renders in-image text better than Midjourney, Flux or DALL·E, and prescribes: quote the exact slogan, name font style and layout (stacked, arched, circular badge), keep to 2–3 flat colours, turn Magic Prompt off so exact words are respected, and end with an isolation/placement line.**
- Tag: [guide]
- Source: Memons, “24 Ideogram Prompts for T-Shirt Designs (2026)” — https://www.memons.ai/ideogram-prompts-t-shirt-designs
- Verbatim guidance: “Wrap the exact slogan in [quotation marks]” / “turn Magic Prompt Off so your exact words are respected, and generate with the Quality render for final text-heavy prints” / prompt ending pattern: “isolated on a plain white background, centered, T-shirt print design, no mockup”
- Verbatim number example (why it matters for worn numbers): “A vintage motorsport T-shirt design: a large weathered number […] ‘SINCE 1978’ in fine print underneath. Faded red #B23A34, off-white #EDE4D3, and charcoal #2A2A2A, three colors. Distressed vintage texture, cracked ink” — with the source's note: “A big two-digit number plus two short strings is easy type for Ideogram to spell”

**30. A design-tool comparison independently ranks Ideogram as built for readable text — including “character generation with readable text on clothing, signs, and objects” — while Recraft's distinct strength is vector/SVG and brand-consistent design, with Recraft v4 noted as improving text rendering.**
- Tag: [guide]
- Source: PicassoIA Blog, “Ideogram vs Recraft: Top AI Design Tools” — https://blog.picassoia.com/ideogram-vs-recraft-vs-picasso-ai-top-design-tools
- Verbatim: “Ideogram built its reputation on text rendering” / “when you prompt Ideogram to include readable words in an image, it actually works most of the time.” / “Character generation with readable text on clothing, signs, and objects” listed under “What Ideogram v3 does well.”

### D. Style tokens / aesthetic descriptors — fruit-soap / brainrot genre

**31. The only genre-specific fruit-drama production guide found defines the cast look as colour + shape + ONE accessory, copied word-for-word into every episode, and gives a full cast sheet as the consistency mechanism — not a style-token list.**
- Tag: [guide]
- Source: CreatVid, “How to Make AI Fruit Drama Videos (2026 Guide)” — https://creatvid.com/blog/ai-fruit-drama
- Verbatim cast sheet: “Bree (strawberry) | Glossy red strawberry, seeds like freckles, small gold hoop earrings, long lashes” / “Dex (avocado) | Dark green avocado, gray half-zip hoodie, smug half-smile” / “Lemmy (lemon) | Bright yellow lemon, pink sunglasses pushed up on top, sour expression” / “Grandma Prue (plum) | Deep purple plum, pearl necklace, reading glasses on a chain”
- Verbatim rules: “Color, shape and one accessory. That's enough for any AI model to repeat, and enough for a viewer to recognize.” / “At most three speaking characters per 30 seconds.” / “You can tell the characters apart in one frame.”

**32. A reported verbatim prompt from the creator of Fruit Paternity Court (via Hollywood Record) is the closest published fruit-soap still prompt found: it stacks anthropomorphic fruit + sassy expression + accessory + glossy skin + thin cartoon limbs + pose + hyper-saturated colour + soft studio lighting + white background + Pixar-meets-brainrot style + full body + 9:16.**
- Tag: [community]
- Source: Hollywood Record, “The Rise of AI Fruit Dramas and the Evolution of Short-Form Digital Content” — https://hollywoodrecord.com/the-rise-of-ai-fruit-dramas-and-the-evolution-of-short-form-digital-content/
- Verbatim: “Anthropomorphic strawberry character with a sassy facial expression, small jeweled crown on her leaf, glossy red skin, thin cartoon arms and legs, hands on hips. Confident pose. Hyper-saturated colors, soft studio lighting, white background. Pixar-meets-brainrot style. Full body shot, 9:16 vertical format.”
- Caveat: This is a single prompt quoted in a news/feature article, not a tested prompt guide; no A/B or corpus evidence for “Pixar-meets-brainrot” as a token is published in the article.

**33. CreatVid's shot-by-shot fruit-drama example shows how a first frame is specified in that genre guide: location/time + character holding a prop + close-up on face for the cold open, then wide, then close-up reaction, then a phone-screen reveal, then a doorway reveal, ending on a reaction shot.**
- Tag: [guide]
- Source: CreatVid, “How to Make AI Fruit Drama Videos (2026 Guide)” — https://creatvid.com/blog/ai-fruit-drama
- Verbatim shot list (abridged, exact shot descriptions): “Kitchen counter at night. Bree (strawberry) holds Dex's glowing phone, close-up on her face” / “Wide shot: Dex (avocado) frozen mid-step in the fruit bowl, Lemmy (lemon) behind him” / “Close-up on Lemmy, lowering her pink sunglasses” / “Bree turns the phone around: a heart emoji on screen” / “The fridge door swings open. Grandma Prue (plum) stands in the cold light” / “Reaction shot: Bree's jaw drops. Caption: Part 2”
- Verbatim episode shape: Cold open (0–3s) “Drop in mid-argument. No setup” / Cliffhanger (20–30s) “A new problem lands, and you cut on a reaction shot”

**34. Commercial fruit-drama / brainrot prompt blueprints published by VidFlux use a consistent formula: photorealistic fruit + big expressive human eyes + a melodrama action (shedding tears, shouting, eye-rolling) + a domestic set + cinematic shallow depth of field.**
- Tag: [corpus]
- Source: VidFlux, “AI Talking Object Video Generator | AI Fruit Drama & Brainrot Maker” — https://www.vidflux.org/ai-talking-object-video
- Verbatim: “A photorealistic fresh red apple with big expressive human eyes shedding emotional tears during a soap opera argument, kitchen table background, cinematic shallow depth of field, 4k 60fps.” / “A photorealistic fresh red apple with big expressive human eyes and a weeping mouth, dramatic tears streaming down the peel. The apple speaks with intense emotional despair, cinematic shallow depth of field, kitchen table background, 4k 60fps Seedance 2.5.” / “An Italian ceramic espresso cup shouting passionate phrases with exaggerated expressive brows and rising steam gestures, morning cafe lighting, hyper-expressive brainrot meme style.”

**35. Vmake's published fruit-video master prompts show the dialogue-in-prompt variant of the genre: hyper-realistic/Pixar fruit + human face + shocked/yelling/sassy expression + a quoted line + a second fruit character + kitchen/studio set + cinematic or bright studio lighting.**
- Tag: [corpus]
- Source: Vmake Labs, “How to Make Viral AI Fruit Videos” — https://vmake.ai/blog/ai-fruit
- Verbatim: “A hyper-realistic apple with a human face looking shocked and yelling ‘So you're telling me that peach fuzz on your collar is just from the farmers market? We are done!’, arguing with a sly-looking mango in a modern kitchen, cinematic lighting, 4k.” / “A sassy strawberry with a highly expressive human face, facing the camera and actively lip-syncing ‘I am a premium berry! I refuse to be blended into a smoothie with that cheap discount spinach!’, vibrant Pixar style, bright kitchen background.” / “A plump lemon with an angry face yelling, ‘Who squeezed all the juice out of the household budget?! I am practically a rind over here!’, Pixar style, bright studio lighting, photorealistic textures.”

**36. A case study of a viral fruit-drama Cinderella animation describes (but does not prompt-engineer) the worn-number device: every character carries a price tag on their forehead as a visual metaphor for social/financial value ($69M protagonist vs $10 friends), with Pixar/Disney-like high-end 3D, vibrant colours, and expressive designs; its recreation steps specify a character sheet + Midjourney v6 + --cref for consistency and keyframes per beat.**
- Tag: [community]
- Source: Alici, “How Was lumii.0102's Fruit Drama Cinderella AI Animation Made?” — https://alici.ai/formulas/media/lumii-0102/e0176a13-6a73-5345-afa5-e53c8e7793fe-lumii-0102-fruit-drama-cinderella-ai-animation
- Verbatim: “Each character has a price tag on their forehead, a visual metaphor for their social or financial value.” / Character sheet example: “Teal skin, long dark hair, apple stem, orange sparkly gown, price tag on forehead.” / “Use Midjourney v6 to generate consistent character images. Use --cref (character reference) to maintain consistency across frames.”
- Prompt fragment in source (truncated in the page): “3D animation style, teal woman in orange dres[s]…” — the full keyframe prompt is not published in the fetched text; see Honest Negatives.

**37. Generic 3D-render prompt literature decomposes the glossy toy-like look into three ingredients that must stack: a render-engine cue (octane render / unreal engine 5 / cinema 4d / blender 3d), a lighting cue (soft studio lighting), and a material cue (glossy plastic, matte metal, subsurface scattering) — plus a sub-style such as Pixar-style character or clay 3D.**
- Tag: [guide]
- Source: Art Prompts Generator, “3D Render AI Art Prompts” — https://artpromptsgenerator.org/3d-render-ai-art-prompts/
- Verbatim: “3D render AI art prompts earn their CGI look from three ingredients working together: a render-engine cue such as ‘octane render’, a clear lighting setup like ‘soft studio lighting’, and a material description such as ‘glossy plastic and matte metal’.”
- Verbatim examples: “stylised 3D character render of a cheerful robot barista, rounded glossy white and mint body, big expressive lens eyes, Pixar style, soft studio lighting, subsurface scattering, octane render --ar 1:1” / “3D render of a translucent gummy bear army marching, jelly subsurface scattering, glossy candy surface, bright colorful studio lighting, macro depth of field, octane render --ar 3:2” / “3D character render of a wise old wizard, detailed fabric and leather materials, subsurface scattering on skin, warm key light and cool rim light, Pixar-style proportions, high detail --ar 4:5”

**38. A published toy-like 3D prompt specification (God of Prompt, for Midjourney/Flux/Nano Banana) makes the material/lighting/shape language explicit: smooth plastic, semi-glossy toy-like finish, studio diffuse lighting with soft bounce, soft rounded shadows, gentle specular reflections, bulbous rounded shapes with exaggerated proportions, single object centred, Pixar-style stylized 3D.**
- Tag: [corpus]
- Source: God of Prompt, “Orange 3D Icon Cartoon Render Generator” — https://godofprompt.ai/prompt-library/get-orange-3d-icons
- Verbatim: “Cartoon 3D render with smooth plastic material, uniform polished texture, semi-glossy toy-like finish. Studio diffuse lighting with soft bounce, medium-bright intensity, soft rounded shadows, gentle specular reflections on curves. […] Bulbous rounded shapes with exaggerated proportions. Single object centered on plain white background, isolated with subtle drop shadow, slight playful tilt. Pixar-style stylized 3D, high resolution, clean minimal detail. --ar 1:1 --v 6 --style raw --no outlines, text, logos, backgrounds”

**39. PromptHero's FLUX Pixar-style corpus shows the recurring token cluster in real submitted prompts: Pixar/Disney 3D + rich/vibrant colours + oversized facial features + a named joyful/expressive expression + dynamic lighting / soft shadows / silky animation textures; a second corpus example adds C4D + Octane Render + plastic material + “popmart blind box, pixar trend.”**
- Tag: [corpus]
- Source: PromptHero, “FLUX Pixar Style Prompts” — https://prompthero.com/flux-pixar-style-prompts?sort=best
- Verbatim: “A digital artwork from Pixar Disney 3D of a charming cute young girl with long curly hair wearing a apple VR headset in a modern livingroom. Cute transparent Holograms of people in the room. Created using dynamic lighting, attention to character emotions, detailed textures, soft shadows, whimsical elements, engaging composition, pixar style, Rich colors, silky animation textures, oversized facial features, joyful expression. In pixar animation.” / “Two very cute Happy red marbles, sliding down the slider of a house made of blocks […] 3D Art, c4d, Octane Render, advanced ray tracing techniques, plastic material, popmart blind box, pixar trend, animation lighting, depth of field, ultra detailed, pixar disney's animation style.”

**40. A community plush-character prompt combines the same cluster for a centred first-frame portrait: vibrant saturated colours, big expressive eyes, cute proportions, Pixar-style 3D rendering, soft studio lighting + subtle rim light, glossy nose, toy-like material, centred composition, character facing camera, symmetrical pose.**
- Tag: [community]
- Source: AI Enhancer, “Ultra-Detailed 3D Plush Cartoon Character Rendering” — https://aienhancer.co/prompts/ultra-detailed-3d-plush-cartoon-character-rendering-zhe9je
- Verbatim: “Ultra-detailed 3D plush cartoon character, inspired by classic animated TV style, standing in center frame, full body visible. Character designed as a soft toy with realistic fluffy fur texture, smooth rounded shapes, vibrant saturated colors, big expressive eyes, cute proportions […] High-resolution Pixar-style 3D rendering, soft studio lighting, subtle rim light, clean gradient background […], cinematic lighting, depth of field, highly detailed fur strands, soft shadows under feet, glossy nose, toy-like material, ultra sharp 8K render. Centered composition, minimal background, character facing camera, symmetrical pose, adorable expression.”

### E. Negative prompts for character stills

**41. The canonical SD/SDXL negative list published by Easy Diffusion covers deformity/anatomy/quality in one string, and is the baseline most other lists extend.**
- Tag: [docs]
- Source: Easy Diffusion, “Writing prompts” — https://easydiffusion.github.io/getting-started/writing-prompts/
- Verbatim: “Deformed, blurry, bad anatomy, disfigured, poorly drawn face, mutation, mutated, extra limb, ugly, poorly drawn hands, missing limb, blurry, floating limbs, disconnected limbs, malformed hands, blur, out of focus, long neck, long body, mutated hands and fingers, out of frame”

**42. A 2026 universal starter negative for SD 1.5/SDXL groups the same problems into three areas — quality, anatomy, and unwanted overlays (watermark/text/logo) — in a single copy-paste string.**
- Tag: [guide]
- Source: AI Photo Generator, “Negative Prompts Explained: What They Are, How They Work, and the Best Ones to Use (2026)” — https://www.aiphotogenerator.net/blog/2026/02/negative-prompts-stable-diffusion-guide
- Verbatim: “worst quality, low quality, normal quality, lowres, blurry, jpeg artifacts, watermark, signature, text, logo, username, bad anatomy, bad hands, extra fingers, fewer fingers, missing fingers, extra limbs, fused fingers, too many fingers, mutated hands, poorly drawn hands, poorly drawn face, deformed, disfigured, mutation, ugly, duplicate, out of frame, cropped”
- Verbatim model note in source: SDXL “needs less hand-holding” than SD 1.5 — use “shorter, more targeted negative prompts” and focus on removing specific unwanted styles/objects/lighting rather than quality-fixing keywords; CFG sweet spot stated as 5–9 for SDXL.

**43. A per-model negative builder guide gives the current SDXL formula as 1–2 negative embeddings (BadDream, FastNegativeV2) + 5–10 specific failure tokens + watermark/signature tokens, with genre-specific variants — and warns that the photoreal-portrait variant must negative “plastic skin, doll-like” (the exact look fruit-soap stills want positively, so that variant must NOT be copied for this genre).**
- Tag: [guide]
- Source: AIOFM, “Negative Prompt Builder: Per-Model Tokens That Actually Work” — https://aiofm.info/en/guides/negative-prompt-builder-deep
- Verbatim SDXL template: “BadDream, FastNegativeV2, deformed hands, extra fingers, missing fingers, fused fingers, malformed face, blurry, low quality, watermark, signature, text overlay, jpeg artifacts”
- Verbatim portrait variant: “BadDream, FastNegativeV2, deformed face, extra fingers, plastic skin, doll-like, makeup overdone, watermark, signature”
- Verbatim cinematic variant: “BadDream, flat lighting, oversaturated, posed, stiff, watermark, signature” — note “oversaturated” and “flat lighting” here are negatives for a cinematic-photo goal; for saturated fruit-soap, oversaturation is the positive goal (Finding 32, 37–40), so this variant is genre-inappropriate without editing.
- Verbatim claim in source: “Well-tuned negatives reduce per-render failure rate from ~50% to ~15% on SDXL workflows.” (Guide's own claim; no paper cited in the fetched text.)

**44. Negative prompts are NOT universal across models: Flux was not designed to use them (flow-matching, CFG 1, no classifier-free-guidance mechanism to push away from a negative), FLUX.2 documentation says the model does not support negative prompts, and Flux/Nano Banana/DALL·E/Ideogram-class models should instead receive a short plain-language “no …” instruction inside the positive prompt — long negative lists (20+ tokens) actively degrade Flux output.**
- Tag: [guide]
- Source: AI Photo Generator (as Finding 42) — https://www.aiphotogenerator.net/blog/2026/02/negative-prompts-stable-diffusion-guide ; God of Prompt, “Negative Prompts: How They Work and 50 You Can Copy” — https://godofprompt.ai/blog/negative-prompts/ ; AIOFM (as Finding 43) — https://aiofm.info/en/guides/negative-prompt-builder-deep ; text-comparison in LLMs Blog — https://www.llms.blog/posts/flux-midjourney-ideogram-text-in-images
- Verbatim (God of Prompt): “Flux, Nano Banana, DALL-E, Ideogram and the newer prompt-following models mostly have no negative field. They read a plain-language instruction instead, and ‘no text, no watermark, plain background’ inside the main prompt is the negative prompt.”
- Verbatim (AIOFM, Flux): “deformed, blurry, low quality, watermark” — “Short. Long negatives often hurt Flux output rather than helping.”
- Practical implication stated across sources: for Midjourney the equivalent is `--no` (comma-separated), e.g. `--no text, logo` (PromptXP, Finding 1).

**45. God of Prompt's grouped negative lists give the genre-relevant categories verbatim: text/marks, hands/anatomy, extra people, style collisions, composition, and faces-for-consistency — including the inverse style-collision list that defines what to negative when you want 3D (negative the photo terms) vs. when you want a photo (negative the 3D terms).**
- Tag: [guide]
- Source: God of Prompt, “Negative Prompts: How They Work and 50 You Can Copy” — https://godofprompt.ai/blog/negative-prompts/
- Verbatim: Text/marks: “text, letters, words, watermark, signature, logo, caption, subtitle, frame, border” / Hands/anatomy: “extra fingers, missing fingers, fused fingers, extra limbs, extra arms, extra legs, deformed hands, long neck, cross-eyed” / Extra people: “second person, crowd, people in background, duplicate, twins, mirror, reflection, extra object” / Style collisions (wanting a photo): “cartoon, anime, illustration, painting, drawing, 3d render, cgi, doll, plastic skin, airbrushed” / Style collisions (wanting an illustration): “photo, photorealistic, realistic, camera, lens, bokeh” / Composition: “cropped, out of frame, cut off head, tilted, dutch angle, split screen, collage, grid, multiple panels” / Faces (consistency): “asymmetric eyes, different eye colours, extra teeth, open mouth, makeup” with the “say instead” positive: “neutral expression, mouth closed, looking at camera, natural makeup.”
- Relevance: For fruit-soap stills the “composition” group (split screen, collage, grid, multiple panels) and “extra people” group are the ones to keep when a clean single first frame is wanted; the photo-collision group must be inverted.

**46. An SDXL realism-negative embedding's published token list shows a genre trap: it negatives “3d render, cgi” itself — a realism negative will fight a Pixar/3D fruit-soap positive prompt if reused unedited.**
- Tag: [corpus]
- Source: Hugging Face, “imagepipeline/Realism-Negative-SDXL” — https://huggingface.co/imagepipeline/Realism-Negative-SDXL
- Verbatim list (excerpt): “weird eyes, mutated hands, ugly, drawing, illustration, low quality, watermark, tiling, mutation, poorly drawn hands, poorly drawn face, bad anatomy, missing fingers, crooked teeth, extra fingers, disfigured, error, abstract, 3d render, cgi, fused fingers”
- Verbatim paired negative_prompt example: “painting, extra fingers, mutated hands, poorly drawn hands, poorly drawn face, deformed, ugly, blurry, bad anatomy, bad proportions, extra limbs, cloned face, skinny, glitchy, double torso, extra arms, extra hands, mangled fingers, missing lips, ugly face, distorted face, extra legs, anime”

### F. Storyboard / panel prompting for video pre-production

**47. The shot-by-shot storyboard fix for drift is: a fixed character description, a style tag repeated verbatim in every shot, and reference images where the model actually accepts them — plus a review pass, “not a guarantee”; OpenAI's own guide is quoted as admitting the model “may occasionally struggle to maintain visual consistency for recurring characters or brand elements across multiple generations.”**
- Tag: [guide]
- Source: Prompt Architects, “Storyboarding with AI Images (Shot-by-Shot)” — https://prompt-architects.com/blog/562-storyboarding-with-ai-images-shot-by-shot
- Verbatim: “the character, outfit, or setting drifts from shot to shot” is “the main reason” AI storyboard prompts fail; the fix is “a fixed character description, a style tag repeated verbatim, and reference images where a model actually accepts them, plus a review pass, not a guarantee.”
- Verbatim vendor caps in source (checked 2026-09-03 in the article): Gemini 3.1 Flash Image accepts “Up to 4 images of characters to maintain character consistency”, Gemini 3 Pro Image “up to 5”, alongside separate budgets for object references; Ideogram has a named Character Reference feature; Midjourney's older --cref/--oref are superseded by an instruction-based Edit Model on current versions (see Finding 50 for version detail).

**48. A storyboard panel prompt has five slots, filled in viewer-reading order: (1) shot and angle, (2) subject and action (exactly one thing), (3) setting and time, (4) light and mood, (5) movement/transition note — for a still, only the first four are used; the fifth is saved for the video prompt.**
- Tag: [guide]
- Source: Promptuary, “Storyboard prompts: 5 slots for film, ads, animation and AI” — https://www.promptuary.studio/blog/storyboard-prompts
- Verbatim panel-as-image-prompt example: “Medium shot at eye level: a courier in a dripping yellow rain jacket stands at the glass door of a corner shop on a rainy downtown street at dusk, one hand on the steel handle, his weight on his back foot as he hesitates. Cold blue streetlight catches his shoulders and the wet pavement, while warm amber light from inside the shop falls across his face through the glass. The mood is tense and still.”
- Verbatim definition quoted in source: “A storyboard is not just illustrated script paragraphs. It is a shot plan.”

**49. The single-grid storyboard method: generate the whole sequence as ONE grid image (grid + reading order + overall aspect stated first), with named character/scene references, explicit continuity rules, one job per frame, and a closing grid-only instruction — then split the sheet with a grid crop into individual frames for video use.**
- Tag: [guide]
- Source: Astorie, “How to Create AI Storyboard Frames From One Prompt” (Nano Banana 2 test) — https://astorie.ai/how-to/create-ai-storyboard-frames
- Verbatim prompt structure: “Create one cinematic 3×2 storyboard grid with six equal frames. Overall output aspect ratio: 16:9. Read the frames from left to right, top to bottom.” / “Use @Sarah as the character reference and @store as the environment and visual-style reference. Keep Sarah's identity, hairstyle, clothing, proportions, and shoulder bag consistent throughout the sequence. Keep the store layout, lighting, color palette, and red umbrella consistent.” / Closing: “Six equal rectangular frames only. Clear grid boundaries. No overlapping panels, comic-book layouts, captions, text, or logos.”
- Verbatim framing progression: “Wide → Medium/Wide → Insert → Close-up → Medium → Wide” with the rule “Give Each Frame One Job” and “Separate Continuity Rules from Frame Instructions: References + Continuity Rules + Frame-by-Frame Actions + Grid Instructions.”
- Verbatim review checklist: character consistency (face, hair, clothing, proportions, accessories), scene consistency (layout, lighting, environment), prop consistency, frame readability, narrative progression.

**50. Midjourney character-reference parameters are version-locked, which matters for any storyboard workflow copied from older tutorials: --cref (with --cw 0–100, default 100) is V6 / Niji 6 only; --oref (with --ow 1–1000, default 100) is V7 only and reruns in V7 when invoked on V8.1/V8.2; Niji 7 supports neither — use --sref + a literal written description there.**
- Tag: [guide]
- Source: Prompt Architects, “Character Consistency in Midjourney: --cref, --oref and Niji 7” — https://www.prompt-architects.com/blog/92-midjourney-character-consistency-cref-oref ; basic --cref usage: Tom's Guide, “How to use MidJourney's new consistent character feature” — https://www.tomsguide.com/ai/ai-image-video/how-to-use-midjourneys-new-consistent-character-feature
- Verbatim (Tom's Guide usage): “/imagine a 42-year old bearded geek sitting in a library on a Zoom call --cref <your URL>” and with weight: “--cref <your URL> --cw <number>” where --cw is “a number from 1-100.”
- Note: The Alici fruit-drama recreation (Finding 36) prescribes “Midjourney v6” + --cref, which is consistent with this version-lock — it would not transfer unchanged to V7/V8 defaults.

**51. The reference-frame-first storyboard method: pick ONE reference frame that already answers who is in the scene, what they wear, where they are and what the light does (showing every character and any prop that matters); prompt a 3×3 grid naming the nine shots in order, panels edge-to-edge with no borders/numbers/text, and naming what must stay the same; then cut out the best panel and use IT as the reference frame for the next scene.**
- Tag: [guide]
- Source: Made, “How to make a storyboard with AI” — https://www.made.app/guides/storyboard-from-one-frame
- Verbatim default prompt in source: “Turn this frame into a 3x3 grid of nine camera angles of the same action, consistent characters and lighting.”
- Verbatim panel set in the worked example: “wide, medium two-shot, over-the-shoulder, a close-up of each of them, low angle, high angle, a detail of the box and the lantern, and a reverse angle” — with hair, clothing, props and streetlights reported held in every panel.
- Verbatim chaining rule: “The AI Storyboard Generator starts from the image you give it each time and keeps nothing from the run before. A series stays on model when you hand the next run a panel from the last sheet, and say again what must stay the same.”

**52. FLUX.2's own documentation treats sequential art the same way: “Create consistent comic panels with character continuity. The key is to define your character in detail and maintain that description across panels” — generating each panel separately while keeping the character description consistent (its “Diffusion Man” 4-panel example: Crisis / Transformation / Battle / Victory).**
- Tag: [docs]
- Source: Black Forest Labs, “Prompting Guide — FLUX.2 [pro] & [max]”, section “Comic Strips and Sequential Art” — https://docs.bfl.ml/guides/prompting_guide_flux2
- Relevance: This is the vendor-documented equivalent of CreatVid's word-for-word cast sheet (Finding 31) and Prompt Architects' verbatim style tag (Finding 47) — three independent sources converge on “same description, repeated” as the stills consistency mechanism when no reference-image feature is used.

**53. For vertical series, InVideo's production guidance adds a storyboard-first cost/control rule: lock high-stakes compositions as a single vertical composite still BEFORE spending video credits, approve the framing on the still (where corrections are cheap), and let the animation inherit it; subsequent shots can reference the previous shot/storyboard frame to hold space, lighting and character position.**
- Tag: [guide]
- Source: InVideo, “Generating Vertical Shots for AI Micro-Drama” — https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/
- Verbatim: “For high-stakes scenes - Storyboard first. Lay out the key frames as one vertical image. The Agent attaches it to Seedance and animates from it. Lower credits spent, higher control.” / “start every sequence with a wide establishing shot, then have each subsequent shot reference the last […] same space, same lighting, same character position.”

---

## Honest Negatives — where nothing (or only weak evidence) is published

1. **No published prompt guide defines a tested “fruit-soap” or “brainrot” style-token set for stills.** The genre evidence is: one production guide's cast-sheet method (CreatVid, Finding 31), one verbatim prompt quoted in a feature article (Hollywood Record, Finding 32), commercial generator blueprints (VidFlux, Vmake, Findings 34–35), and one case study (Alici, Finding 36). None of them A/B-tests tokens, reports a corpus frequency, or claims “Pixar-meets-brainrot” / “hyper-expressive brainrot meme style” reliably produces a distinct look versus “Pixar style” alone. Treat those phrases as untested genre labels, not as validated tokens.

2. **No prompting guide was found that specifically addresses worn wealth/status numbers on a character (e.g. “$69M” on a forehead) or printed “laws” / rules text on a set as a technique.** The Alici case study describes forehead price tags as a visual metaphor and lists “price tag on forehead” in a character sheet, but publishes no complete prompt for rendering the number legibly on skin/forehead, no placement/spelling technique, and its one keyframe prompt is truncated in the fetched text. Any technique for worn numbers or printed laws must be extrapolated from the general text-on-object guidance (Findings 24–29: quote it, keep it to 1–4 words/a short string, place it explicitly, describe the lettering, expect to regenerate/fix) — that extrapolation is inference, not a sourced finding.

3. **No stills-only guide was found with a melodrama expression table equivalent to the video guide in Finding 19.** The stills guides (Findings 15–18) cover single-face emotion prompting well, but the per-state visible-cue tables for “holding back tears”, “suppressed anger”, etc. come from a Seedance video-prompting guide. Timing/escalation parts of that guide do not transfer to a single still; only the static visible cues do.

4. **No published intensity scale for exaggeration was found.** Guides use qualitative intensity words (“slight smile”, “tearful face”, “screaming in anger” — Finding 16) or, in SD workflows only, numeric prompt weights (Finding 17). No source publishes a calibrated 1–10 exaggeration scale, or evidence that words like “extremely / wildly / hyper-” exaggerated move a render by a predictable amount in Midjourney, Flux, Imagen or Ideogram.

5. **No genre-specific negative-prompt list for fruit-soap / 3D character stills was found.** All negative lists found are generic (anatomy/quality/watermark) or for photoreal/anime/cinematic-photo goals (Findings 41–46). Several published negatives actively conflict with the genre's positive goals — “3d render, cgi”, “plastic skin, doll-like”, “oversaturated”, “cartoon” — so a fruit-soap negative list has to be assembled by subtraction from the generic lists; that assembled list itself is unpublished and untested in the sources found.

6. **No published guide was found on Recraft-specific stills prompting for melodrama, expressions, or worn text.** Recraft appears only in comparison coverage (Finding 30: vector/SVG strength, v4 text improvement). No Recraft prompting guide with verbatim melodrama/still examples was retrieved.

7. **Imagen-specific prompting guidance retrieved is thin.** Google's guidance found is for Gemini image models (Findings 4–5: specificity, context, step-by-step, positive description, camera terms, subject/context/style as a starting point). No Imagen-specific guide with verbatim melodrama, expression, or text-on-object examples was retrieved in this run.

8. **Storyboard consistency is documented as a workaround, not a guarantee, in every source that addresses it honestly.** No source found claims a text-only method holds a character perfectly across panels; the strongest documented mechanisms are reference-image features with published caps (Finding 47) and version-locked Midjourney parameters (Finding 50). Claims in tool marketing (e.g. a generator “keeps every character's look the same across shots”, CreatVid) are product claims, not independently tested findings.

---

## Sources consulted (primary)

- Ideogram Docs — Text in Images: https://docs.ideogram.ai/prompting/text-in-images
- Black Forest Labs — FLUX.2 Prompting Guide: https://docs.bfl.ml/guides/prompting_guide_flux2
- Black Forest Labs — Building a Good Prompt: https://docs.bfl.ml/guides/prompting_unified_building
- Google Cloud — Gemini image generation best practices: https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/gemini-image-generation-best-practices
- CreatVid — How to Make AI Fruit Drama Videos (2026 Guide): https://creatvid.com/blog/ai-fruit-drama
- InVideo — Generating Vertical Shots for AI Micro-Drama: https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/
- Astorie — How to Create AI Storyboard Frames From One Prompt: https://astorie.ai/how-to/create-ai-storyboard-frames
- PhoneDiffusion — How to Prompt Emotion and Facial Expression in Stable Diffusion: https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion
- Plus all guides, corpora and community sources cited inline in Findings 1–53.
