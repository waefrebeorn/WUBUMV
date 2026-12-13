# Castaly blog — Consistent characters in AI video with reference images

Source: https://castaly.modelflare.dev/blog/consistent-characters-with-references/ (post dated 2026-11-20; fetched 2026-12-05)

## WHAT THIS IS

A guide from Castaly, a hosted studio that sells access to several video models, on the three ways to keep the same character across separately generated AI video clips: repeat a written description, start each clip from a still of the character, or feed the model reference images. [PUBLISHED] It includes worked examples with real prompts, a table of which models accept references and how many, and Castaly's prices as of 3 November 2026. [PUBLISHED]

The starting problem, stated plainly: a video model starts from nothing on every run, so without something to hold on to, the woman in the first clip is a different woman in the second. The three methods give increasingly tight control. [PUBLISHED]

## THE USEFUL CONTENT

**Method 1 — repeat the description (weakest).** Reuse the exact same character description at the head of every prompt. The guide's example, used word-for-word to open two Kling 3.0 clips:

> A woman in her late twenties with a short dark bob, a small scar above her left eyebrow and a worn olive field jacket … [PUBLISHED]

Result: the bob and the jacket carried over; the scar moved — in the second clip it sits on her cheek instead of above her eyebrow. [PUBLISHED] The lesson the guide draws: repeated words keep only the broad look, which is fine for a background character or a quick test. If you use this method, give the character one or two strong visual handles — a colour or a material — and copy them word for word every time. [PUBLISHED]

**Method 2 — start from a still.** Generate one good image of the character and use it as the first frame of the clip. The opening matches exactly because it is your picture; the cost is that composition and setting are fixed too, so every new scene needs a new still. [PUBLISHED]

**Method 3 — reference images (strongest).** A reference image gives the model a subject to keep while it composes a new shot in a new place. The guide's worked example: a still made on Wan 2.7 Image, then fed as a reference to HappyHorse 1.1 R2V with this prompt, verbatim:

> One continuous take, no cuts. Keep the woman in the crimson satin coat and the peeling carpet ribbons from the reference and move the event outdoors: she walks out of a revolving door onto a wet plaza and the patterned ribbons keep tearing up behind her, now lifting off the paving stones and streaming out across the square in a long coloured wake. [PUBLISHED]

The coat and the carpet pattern carried into a new outdoor location. [PUBLISHED] Note the prompt keeps a distinctive prop/effect (the peeling carpet ribbons), not just the person — references can carry a signature visual device across scenes, not only a face. [INFERRED from the example]

**How to word a reference prompt — the four rules:**

1. Say what to keep, right after the shot type. Both of the guide's reference prompts do this: "Keep the woman in the crimson satin coat…", "Keep the glass flowers from the reference exactly as they are…" [PUBLISHED]
2. Say what changes: describe the new place and action as you would in a plain text prompt. [PUBLISHED]
3. Do NOT re-describe the character in detail. The image already carries the look, and contradicting words can only confuse the model. [PUBLISHED]
4. Make a clean reference: one subject, well lit, clearly visible, no text in the image. [PUBLISHED]

**Reference limits by model** (the limits Castaly's studio enforces; prices are Castaly's for a 5 s 1080p clip): [PUBLISHED]

- Seedance 2.5 — up to 30 reference images, up to 10 reference videos — $3.54
- Seedance 2.0 — up to 9 images, up to 3 videos — $2.33
- Wan 3.0 Video — up to 10 images, up to 5 videos — $0.99
- HappyHorse 1.1 R2V — up to 9 images (a reference is required), no reference video — $0.64
- Wan 2.7 R2V — up to 5 total, images and videos combined — $0.56; also the one exception that allows a first frame alongside references
- Kling 3.0 Omni / Kling O1 — up to 7 images "with elements", 1 reference video — $0.51

Reference images add nothing to the price on any of these models; reference videos can raise it (Kling Omni/O1 move to a higher rate; Seedance adds the reference video's length to its token count). [PUBLISHED] For several characters or props in one shot, pick a high-limit model — Kling Omni/O1 for up to seven, Seedance 2.5 for up to thirty. [PUBLISHED]

**Movement can be referenced too.** Kling 3.0 and Kling 2.6 support motion control: one reference image of the character plus one reference video of the movement; on Kling 3.0 the rate does not change. [PUBLISHED]

**The series workflow the guide recommends:**

1. Design the character on a cheap image model; try several versions (stills run about $0.0212 on Wan 2.7 Image, $0.0332 on Seedream 5.0 Lite; Seedream's group mode can return up to 15 related images from one prompt). [PUBLISHED]
2. Save the best still and reuse it as the reference for everything.
3. Test the first scene at low resolution and check the look holds before paying for finals.
4. Reuse the same reference and the same "keep" sentence for every scene; change only the place and the action. [PUBLISHED]

**Honest limit:** exact small details such as a scar do not stay in place reliably even with this workflow — the guide advises testing a short clip before committing to a long one. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- This is the practical version of the character-bank finding from the AutoMV distill earlier in this series: a fixed character asset re-injected into every shot is what holds a series together. Here the asset is one clean still plus one fixed "keep" sentence, pasted unchanged into every prompt.
- The prompt discipline is the transferable part, whatever model or studio is used: keep-sentence first, then the new place and action, and never re-describe the character — a second description fights the reference instead of helping it.
- For a recurring cast, budget the design step separately and cheaply: many stills at image prices, one winner, then video. And where several characters share a frame, the reference limit is the deciding spec — it, not headline quality, picks the model.
- A signature prop or effect can be part of what the reference carries (the carpet ribbons), so a character's recurring device should be in the reference still, not only in the prompt text.

## FLAGS

- Castaly is a vendor selling studio access; all prices, and the claim that reference images never change the price, are Castaly's own prices and terms as of 3 November 2026 — they describe buying through Castaly, not the model makers' direct pricing. [PUBLISHED as vendor-stated; not independently verified]
- Reference limits are stated as "the ones the Studio enforces today," so they may be Castaly's caps rather than the models' native limits. [PUBLISHED]
- The consistency results rest on the guide's own two worked examples (the wandering scar; the coat that carried over). They are demonstrations chosen by the vendor, not a measured test across many generations. [INFERRED]
- The HappyHorse example output carries a visible "Happy Horse" mark in the corner — the guide notes it in passing; a watermark on paid output is a real production consideration it does not discuss further. [PUBLISHED]
