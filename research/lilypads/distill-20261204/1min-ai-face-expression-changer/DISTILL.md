# 1min.AI "AI Face Expression Changer" guide — distill

## WHAT THIS IS

A how-to guide on 1min.AI's own site: use the FLUX.2 Max image model (by Black Forest Labs) inside 1min.AI's Image Generator to produce nine facial expressions of one character from a single reference image, keeping the character recognisable. A vendor guide — the method is real and portable, and it also exists to sell 1min.AI [PUBLISHED].

## THE USEFUL CONTENT

**Core method: separate what stays fixed from what changes** [PUBLISHED]:

- Keep consistent: facial structure/identity, eye shape and colour, hairstyle and hair colour, skin tone / colour palette, clothing and accessories, original visual style.
- Change per emotion: eyebrow position, eye openness and gaze, mouth expression, tears and blush, facial muscle movements, emotional intensity.

**Workflow (5 steps):**

1. Pick one clear reference image — face fully visible, front-facing or slightly angled head-and-shoulders, clear lighting, no blur, nothing covering the face — and save it as the "Master Character Reference". Every expression is generated from this original, never from a modified version.
2. Open an image model with reference-image input (the guide uses FLUX.2 Max on 1min.AI) and upload the reference.
3. Generate with a fixed prompt template, changing only the emotion slot; test one expression against the reference first.
4. Generate the nine expressions one at a time, always from the same original reference.
5. Review the set as a set, regenerate failures individually, arrange keepers into a 3×3 sheet.

**The reusable prompt template** (the page's "Master Expression Prompt", verbatim) [PUBLISHED]:

> "Use the uploaded image as the primary visual reference. Preserve the subject's recognizable identity, facial structure, eye shape, hairstyle, skin tone or character colors, clothing, accessories, and original visual style. Change the facial expression to [EMOTION], with [SPECIFIC FACIAL DETAILS]. Keep the same camera angle, facial proportions, framing, background, and lighting. The result should clearly represent the same person or character with a different emotional expression. Avoid changing identity, redesigning the face, adding accessories, altering the outfit, or introducing exaggerated facial distortion."

**Describe muscles, not emotion words** — "happy" alone is too broad. The page's nine detail phrases [PUBLISHED]:

- Happy — "a warm natural smile, gently raised cheeks, and relaxed smiling eyes"
- Sad — "slightly lowered eyebrows, softened eyes, and gently downturned lips"
- Angry — "lowered eyebrows, slightly narrowed eyes, and a tense mouth"
- Surprised — "raised eyebrows, widened eyes, and a slightly open mouth"
- Confused — "one slightly raised eyebrow, subtly narrowed eyes, and a questioning mouth"
- Excited — "bright eyes, raised cheeks, and a broad enthusiastic smile"
- Sleepy — "heavy eyelids, relaxed eyebrows, and a gently softened mouth"
- In Love — "soft eyes, a gentle smile, and a subtle emotional glow"
- Crying — "watery eyes, visible tears, slightly furrowed eyebrows, and a trembling mouth"

For cartoon/robot characters, translate the details into that design's language (page's example: a robot shows happiness with "curved glowing eyes"). Photorealistic faces: keep expressions subtle; exaggeration is for stylised characters.

**Correction prompt** for a result that drifted (verbatim) [PUBLISHED]:

> "Preserve the exact identity and facial proportions from the uploaded reference image. Keep the hairstyle, clothing, lighting, and framing unchanged. Modify only the facial muscles necessary to express [EMOTION]."

**Review criteria:** (1) facial identity — face shape, eye placement, nose, lips; (2) hair/appearance — no changed hairstyle, clothing, colours; (3) expression accuracy — sad must not read as confused; (4) visual consistency — same framing, angle, lighting, background; (5) natural results — skin texture, eyes, teeth. Regenerate only the failing expression.

**Other rules:** start from a neutral expression (converting from an extreme one is harder); change one variable at a time — no new outfit, pose, or background in the same generation; save prompts that work, reuse them across characters; no LoRA training needed, per the FAQ [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- **Build the emotion library before the video.** A recurring AI-video character usually fails in the face: one flat expression everywhere, or a different person in every shot. A 3×3 expression sheet made in stills first gives approved, on-model faces for each story beat, usable as reference images or first frames for the shots.
- **A planning tool for emotional arcs.** The page's own example: one character moving "from confusion to curiosity, surprise, and excitement during a short story", each still the reference for that beat — lay the sheet next to the script and every beat has a face before video is generated.
- **The prompt structure ports to any model.** The fixed-identity-block / swapped-emotion-slot template works in any image tool with reference input; only step 2's tool name is 1min.AI-specific [INFERRED]. Single expressions also become stickers, reaction images, thumbnails.

## FLAGS

- Marketing content for 1min.AI. Claims that FLUX.2 Max preserves identity well are the vendor's [PUBLISHED], not tested here — no generation was run for this distill. The page also states no price or credit cost; cost and free-tier limits are unstated.
- The page's own FAQ hedges: models "attempt to preserve" identity and "some variations may still require refinement" [PUBLISHED]. Consistency is not guaranteed; the review-and-regenerate loop is part of the method.
- The page warns that consistent stills do not guarantee consistent facial animation — "Video outputs need separate review" [PUBLISHED]. The sheet is a reference, not a finished performance.
- Using a real person's likeness needs that person's permission [PUBLISHED].
