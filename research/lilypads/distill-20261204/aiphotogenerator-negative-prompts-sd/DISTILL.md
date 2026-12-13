# AI Photo Generator — "Negative Prompts Explained: What They Are, How They Work, and the Best Ones to Use (2026)"

Source: https://www.aiphotogenerator.net/blog/2026/02/negative-prompts-stable-diffusion-guide
Retrieved in full on the plain-fetch route, 2026-12-05. Raw text: `page.txt` in this folder.

## WHAT THIS IS

A how-to guide [PUBLISHED February 2026, per the URL] on negative prompts for Stable Diffusion-family image models, published on a commercial AI photo generator's blog. Its one strong idea, stated up front: "they treat negative prompts as universal. They're not. Each model handles them differently, and using the wrong approach can actually hurt your results." Most of the guide is organised around that — per-model behaviour first, then copy-paste lists, then technique. It overlaps the God of Prompt negative-prompt distill at SOURCES #559; what is new here is the per-model split (especially SD 3.5 and Flux), the weighting numbers, the named negative embeddings, and the term-count budgets.

## THE USEFUL CONTENT

**How it works, in the guide's own plain account** [PUBLISHED]: diffusion models use Classifier-Free Guidance. The model makes one prediction from the positive prompt and a second from the negative prompt (or no prompt), then pushes the result away from the negative and toward the positive. CFG scale is how hard it pushes: too high, "images get oversaturated and crispy"; too low, "your prompts barely matter." A practical consequence from the FAQ: a negative prompt costs almost nothing in speed, because the model computes both predictions anyway — the negative just replaces the unconditional one.

**Per-model behaviour — the core of the guide** [all PUBLISHED]:

- **SD 1.5** — negatives are "essential"; the model is "famously prone to generating extra fingers, melting faces, and anatomical nightmares." Long, stacked negative lists are fine. CFG sweet spot **7–12**.
- **SDXL** — needs less hand-holding; base model already handles anatomy "reasonably well on its own." Use shorter, targeted negatives aimed at specific unwanted elements (styles, objects, lighting) rather than quality-fixing keywords. CFG **5–9**.
- **SD 3 / 3.5** — new architecture (MMDiT, triple text encoder), "not originally trained with negative prompts." Negatives work in 3.5 but as "a refinement tool," for colors, specific elements, style — "not to fix basic quality issues." Keep them short. "Sometimes, removing negative prompts actually improves SD 3.5 output, particularly for complex scenes." CFG **3.5–5**.
- **Flux** — "was not designed to use negative prompts at all." It uses flow matching and runs at CFG 1, so there is no guidance mechanism to push away from a negative. Workaround: a ComfyUI extension called **Dynamic Thresholding** lets CFG go above 1 and negatives in, "though results are hit-or-miss." The recommended approach instead: "write extremely detailed positive prompts," including framing the unwanted thing positively — the guide's example: `"perfect hands with five fingers"` instead of a negative for "extra fingers."

**The universal starter negative** (for SD 1.5 and SDXL), verbatim [PUBLISHED]:

```
worst quality, low quality, normal quality, lowres, blurry, jpeg artifacts, watermark, signature, text, logo, username, bad anatomy, bad hands, extra fingers, fewer fingers, missing fingers, extra limbs, fused fingers, too many fingers, mutated hands, poorly drawn hands, poorly drawn face, deformed, disfigured, mutation, ugly, duplicate, out of frame, cropped
```

Note attached to it: "worst quality" and "low quality" are "especially effective with models fine-tuned on datasets that used quality tags (like NovelAI-based models and many SDXL fine-tunes). For vanilla SD 1.5, they're less impactful, but they rarely hurt."

**Category lists, verbatim** [PUBLISHED]:

Portrait/people:
```
bad anatomy, bad proportions, bad hands, extra fingers, fewer fingers, missing fingers, fused fingers, too many fingers, mutated hands, poorly drawn hands, poorly drawn face, extra arms, extra legs, missing arms, missing legs, fused limbs, long neck, cross-eyed, deformed iris, deformed pupils, cloned face, disfigured, gross proportions, malformed limbs, missing limbs
```

Landscape/nature (keeps people and modern objects out, and blocks the over-processed look):
```
people, humans, figures, person, crowd, buildings, cars, roads, modern structures, power lines, signs, text, watermark, oversaturated, HDR, overprocessed, cartoon, illustration, painting, drawing, frame, border
```

Anime/illustration:
```
realistic, photo, photograph, 3d render, bad anatomy, bad proportions, extra limbs, extra fingers, poorly drawn hands, poorly drawn face, mutation, deformed, ugly, blurry, low quality, worst quality, text, watermark, signature, username, jpeg artifacts, lowres
```
Plus, for style drift: add `western cartoon, Disney style, Pixar` if the model keeps sliding toward the wrong art style.

Product/commercial:
```
blurry, out of focus, low quality, grainy, noise, watermark, text, logo, busy background, cluttered, messy, distorted, warped, shadow artifacts, color fringing, chromatic aberration, overexposed, underexposed, washed out
```

Architecture/interiors:
```
distorted perspective, warped lines, bent walls, crooked, uneven surfaces, floating objects, impossible geometry, bad perspective, people, humans, low quality, blurry, cluttered, messy, construction equipment, damage, cracks, stains
```

Text inside images:
```
misspelled text, garbled text, extra letters, missing letters, blurry text, distorted text, overlapping text, unreadable text, wrong font, inconsistent text size
```
With the guide's own reality check: "Even with these negatives, AI-generated text is unreliable. For anything where text accuracy matters, plan to fix it in post-processing."

**Weighting** [PUBLISHED]: parentheses with a number, in Automatic1111/ComfyUI style — `(blurry:1.3), (extra fingers:1.5), (watermark:0.8)`. "Higher numbers = stronger avoidance. A value of 1.0 is default. Going above 1.5 can cause artifacts, so bump things up gradually." Use it when a listed problem keeps appearing anyway: "Bumping its weight by 0.2-0.3 often fixes persistent issues."

**Negative embeddings** (local SD only, via Automatic1111/ComfyUI) [PUBLISHED]: textual-inversion embeddings dropped into the negative prompt as a single token — **EasyNegative** ("covers quality, anatomy, and common artifacts in one token"), **bad_prompt_version2** (deformed anatomy and faces), **BadDream + UnrealisticDream** (a pair "designed for realistic image generation," good at suppressing "the 'AI look'"). Hard limit: "An embedding trained for SD 1.5 won't work with SDXL, and vice versa."

**How many terms** [PUBLISHED]: SD 1.5 — 15–30 terms common; SDXL — 5–15; SD 3.5 — under 10. "Quality over quantity — every term should address a specific issue you've actually observed in your output." The reason, from the "Less Is More" section: "Every term in your negative prompt competes for the model's attention. If you list 50 things to avoid, the model spreads its 'avoidance energy' thin across all of them." Keep a core set of 10–15 terms and add situational ones.

**The build workflow — iterative refinement** [PUBLISHED, numbered as on the page]:
1. "Generate with a minimal negative prompt (just quality terms like 'worst quality, low quality, blurry')."
2. "Look at what's wrong with the output. Extra fingers? Add anatomy terms. Unwanted objects? Add those specifically."
3. "Regenerate and compare. Did the negative prompt fix the issue without creating new ones?"
4. "Adjust weights if a problem persists despite being listed."
5. "Remove terms that aren't doing anything. If your image doesn't have watermarks without mentioning 'watermark,' drop it."

**Mistakes that matter** [PUBLISHED]:
- Writing sentences instead of concepts: wrong — `not a beautiful sunset`; right — `sunset, orange sky, warm lighting`. "The model processes concepts, not natural language. Writing 'not a beautiful sunset' can actually make the model more likely to generate a sunset, because the concept of 'sunset' is now in the model's attention."
- Contradicting your own positive prompt (positive says "a woman in a red dress," negative includes "red" → "muddy, confused output").
- Copy-pasting a 200-term list into every generation — the bloat "dilutes the terms that actually matter."
- Using SD 1.5 negatives verbatim in SDXL, SD 3.5, or Flux.
- Never updating: "The 'perfect negative prompt' from 2023 isn't necessarily optimal for models released in 2025-2026."
- One positive-side tip worth keeping: for portraits, specifying what the hands are doing in the positive prompt — "hands clasped in lap," "hand resting on table" — "works better than just telling it to avoid bad hands."

Negatives also work in img2img and inpainting, "particularly useful in inpainting, where you can prevent the model from introducing unwanted elements into the repainted region" [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- The per-model split is the part to keep. Any workflow still generating stills or reference sheets on SD-family tools should not carry one house negative list across models: long and stacked for SD 1.5, short and specific for SDXL, near-minimal for SD 3.5, and none at all for Flux — on Flux the same intent has to be written as positive description ("perfect hands with five fingers"). This matches and sharpens #559's finding that "the negative prompt" is several different mechanisms wearing one name.
- The term budgets (15–30 / 5–15 / under 10) and the 10–15-term core set give a concrete size for a house negative block instead of an ever-growing paste. The iterative workflow is the discipline: a term earns its place by fixing a seen failure, and gets dropped when it stops doing anything.
- Weighting is the escalation step before rewriting a prompt: a failure that survives being listed usually needs +0.2–0.3 on that one term, not a longer list — and 1.5 is the ceiling before the weighting itself starts causing artifacts.
- The concept-not-sentence rule transfers beyond stills: any tool with a negative or avoid field should get bare keywords, never "not X" phrasing, because the named concept is what the model attends to. Same reason the positive prompt should state the pose ("hands clasped in lap") instead of leaving hands unspecified and hoping the negative field saves them.
- For anything with lettering in it, the guide agrees with the rest of the corpus: negatives reduce garbled text but do not fix it — plan to set the text in post.

## FLAGS

- Vendor blog: the page sells the site's own AI Photo Generator and links to it inside the advice (including the portrait tip). The craft content is separable from the pitch, but the page is marketing as well as instruction [PUBLISHED — the links and product mentions are on the page].
- Nothing is measured. CFG ranges, term counts, and the weighting ceiling are stated as practice ("sweet spot," "often fixes"), with no tests, sample counts, or before/after evidence shown. Treat the numbers as a starting point to verify on your own generations, not as results.
- Scope is stills only, and only the SD/Flux family. Nothing here is about video models; any transfer to video negative fields (e.g. Seedance's Avoid clause, #502) is by analogy [INFERRED].
- The Flux workaround (Dynamic Thresholding) is described as community practice with "hit-or-miss" results by the guide itself; it is a ComfyUI extension, not a Flux feature.
- The embeddings named (EasyNegative, bad_prompt_version2, BadDream, UnrealisticDream) are community files for local installs; the guide gives no source links or version information, and stresses model-version compatibility as the failure mode.
