# God of Prompt — "Negative Prompts: How They Work and 50 You Can Copy"

Source: https://godofprompt.ai/blog/negative-prompts/ (published 2026-10-29, updated 2026-11-14) [PUBLISHED]. DO-OVER section 2, item 49 (read-and-distill).

## WHAT THIS IS

A guide to negative prompts for still-image generation [PUBLISHED]. Its main point is that there is no single thing called "the negative prompt": models handle negatives three different ways, and the same list that is essential in one model is ignored — or backfires — in another. The back half is a copy-paste library of fifty negatives grouped by the problem they solve, each with a plain-language replacement for models that have no negative field.

## THE USEFUL CONTENT

**The three mechanisms** [PUBLISHED]:

1. **Stable Diffusion and its descendants** (SDXL, community models, most local setups) have a real negative prompt field. The model is steered away from the listed concepts at every step, and the field matters as much as the positive prompt. This is where negatives came from and where they work best.
2. **Midjourney** has the `--no` parameter. It works for concrete objects and colours (`--no text, people, red`) and is weak for abstract qualities (`--no ugly` does little). Weighted negatives exist via the `::-0.5` syntax but are rarely needed.
3. **Flux, Nano Banana, DALL·E, Ideogram and the newer prompt-following models** mostly have no negative field. They take a plain-language instruction inside the main prompt instead — "no text, no watermark, plain background" *is* the negative prompt. Writing "ugly, deformed, bad anatomy" into these models does nothing, or in some cases adds the thing named.

**When negatives work** [PUBLISHED]: for things the model adds by habit — text and watermarks on anything poster-like, a second figure in a portrait, a frame or border, a hand in the foreground, one specific colour that keeps bleeding in. And for style collisions: `cartoon, illustration, anime` when you want a photograph, or `photo, realistic` when you want a flat illustration.

**When they do nothing** [PUBLISHED]:

- Quality words. `Low quality, worst quality, blurry` in the negative field is "folk tradition from early Stable Diffusion" and has little effect in current models, which have no concept of "worst quality" to avoid. Fix quality in the positive prompt instead, with a lens, a light and a render word.
- Anything the positive prompt is demanding. `no people` against `a busy street market` is a contradiction, and the positive wins.

**The fifty, by problem** — each group is written for the SD field / Midjourney `--no`; the "say instead" line is the version for plain-language models [PUBLISHED]:

- **Text and marks.** Negative: `text, letters, words, watermark, signature, logo, caption, subtitle, frame, border`. Say instead: "no text or watermark anywhere, clean edges, nothing written in the image."
- **Hands and anatomy.** Negative: `extra fingers, missing fingers, fused fingers, extra limbs, extra arms, extra legs, deformed hands, long neck, cross-eyed`. Say instead: describe a pose that makes hands simple or hidden — "hands in pockets," "holding a cup with both hands," "arms crossed."
- **Extra people and objects.** Negative: `second person, crowd, people in background, duplicate, twins, mirror, reflection, extra object`. Say instead: "one person, alone, empty background, no one else in frame."
- **Style collision, wanting a photo.** Negative: `cartoon, anime, illustration, painting, drawing, 3d render, cgi, doll, plastic skin, airbrushed`. Say instead: "photograph, 35mm, natural skin texture, candid."
- **Style collision, wanting an illustration.** Negative: `photo, photorealistic, realistic, camera, lens, bokeh`. Say instead: "flat vector illustration, two colours, clean lines, no gradients."
- **Composition.** Negative: `cropped, out of frame, cut off head, tilted, dutch angle, split screen, collage, grid, multiple panels`. Say instead: "single image, full subject in frame, straight horizon, centered."
- **Colour and tone.** Negative: `oversaturated, neon, high contrast, hdr, vignette, color cast, yellow tint, sepia`. Say instead: "natural colour, soft contrast, neutral white balance."
- **Background.** Negative: `busy background, clutter, pattern, wallpaper, trees, buildings` — name whatever keeps appearing. Say instead: "plain grey studio background, nothing behind the subject."
- **Faces, when consistency matters.** Negative: `asymmetric eyes, different eye colours, extra teeth, open mouth, makeup` (adjust to the case). Say instead: "neutral expression, mouth closed, looking at camera, natural makeup."
- **Products.** Negative: `reflection on label, fingerprints, dust, shadow on product, extra products, hand, price tag`. Say instead: "one product, label clean and readable, soft shadow beneath, nothing else in frame."

**The general-purpose SD negative the guide ships** (for a photographic portrait or product shot) [PUBLISHED]:

> text, watermark, signature, logo, frame, border, extra fingers, deformed hands, extra limbs, second person, cropped, out of frame, cartoon, anime, illustration, oversaturated, busy background

Remove the style line if you want an illustration, and add the one thing that keeps appearing in your own results. Keep it under about twenty terms — a long negative dilutes itself and starts fighting the positive prompt [PUBLISHED].

**Midjourney `--no` examples** [PUBLISHED]: `--no text, watermark` on anything poster-like; `--no people` for empty interiors and landscapes; `--no red` when a colour keeps bleeding in; `--no frame, border, vignette` for clean edges; `--no hands` when the pose makes hands optional.

**Rules for the plain-language models** [PUBLISHED]: put the negative at the END of the prompt as one short concrete sentence — "No text, no watermark, no other people, plain background" — three or four items at most. Then, if the unwanted thing still appears, describe it out with the positive prompt instead of adding more negatives: if a second person keeps appearing, write "alone in an empty room." These models follow what you want better than they avoid what you name; the positive description is the stronger tool.

## WHAT IT MEANS FOR MAKING

- **Match the negative to the model's mechanism, not to habit.** A pasted SD-style negative string does nothing in Flux/Nano Banana/Ideogram-class tools; there, the working form is one short "no X, no Y" sentence at the end of the prompt, plus a positive description that leaves the unwanted thing no room [INFERRED from the guide's three-way split].
- **The duplicate-person fix is already in the corpus** — the Dawnwood guide (SOURCES #527) uses "IN THE PICTURE: only [A] and [B]. Nobody else appears." This guide explains why that phrasing works on prompt-following models: it is a positive statement of who IS in frame, which is the stronger lever [INFERRED].
- **Pose your way out of hand problems.** On plain-language models, "hands in pockets / holding a cup with both hands / arms crossed" beats any anatomy negative — a usable rule for character sheets and stills, where bad hands are the most common visible defect [INFERRED].
- **Drop the quality-word ritual.** `worst quality, low quality, blurry` in a negative is dead weight in current models; the quality lever is positive and specific — a named lens, a light, a render word. Same family as the BFL FLUX.2 finding (SOURCES #531): named gear beats quality adjectives [INFERRED].
- **Face-consistency negatives double as series discipline.** The faces group (asymmetric eyes, different eye colours, extra teeth, open mouth) is a checklist of exactly the ways a recurring character drifts between stills; the "say instead" version (neutral expression, mouth closed, looking at camera) is a character-sheet pose spec [INFERRED].

## FLAGS

- Vendor/guide page: God of Prompt sells prompt libraries, and the article links its own paid library entries throughout; the technique claims themselves are stated plainly and match practice documented elsewhere in this corpus, but no claim was independently tested for this distill [PUBLISHED/INFERRED].
- The three-way model split is a simplification the page itself leans on: individual tools change how they parse negatives between versions, and the page gives no per-version testing. Treat the grouping as a starting rule, not a guarantee [INFERRED].
- Image-only scope: the guide says nothing about video models' negative fields (e.g. Seedance's Avoid clause, SOURCES #502/#521); the transfer to video in the section above is inference, not the page's claim [INFERRED].
