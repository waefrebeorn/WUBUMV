# Negative Prompts: Copy-Paste Lists for Every AI Model — Distill

Source: https://aipromptgeneer.com/blog/negative-prompts-every-ai-model/ (fetched 2026-12-04; full text in `page.txt`)

## WHAT THIS IS

A reference post from AI Prompt Geneer (aipromptgeneer.com), which documents AI prompting against vendor sources with check dates: copy-paste negative-prompt lists per model, plus which models actually read one. Checked 25 Aug 2026; vendor docs cited read Sep–Nov 2026. [PUBLISHED]

## THE USEFUL CONTENT

### Does the model even take one? [PUBLISHED, vendor-sourced]

- **SD / SDXL** — yes, a real field, only with guidance (CFG) on; Diffusers: "Ignored when not using guidance (guidance_scale < 1)." SDXL Turbo runs guidance 0: negatives do nothing.
- **Midjourney v8.2** — yes: one `--no` at the end, comma-separated.
- **Veo 3.1** — yes, only on Google Cloud as a `negativePrompt` string; Gemini API/Flow have no such parameter.
- **Kling 3.0** — field only on the legacy API; Kling recommends "negative sentences within positive prompts." Its 4.0 guide: negatives "can increase the likelihood of errors"; only two are truly necessary — no subtitles, no background music.
- **Seedance 2.5** — no field; exclusions live inside the prompt (formula below).
- **FLUX.2** — no. Black Forest Labs: "FLUX.2 does not support negative prompts. Focus on describing what you want, not what you don't want."
- **Runway Gen-4/4.5** — no, and Runway warns: "Including a negative prompt may result in the opposite happening."
- **ChatGPT Images / Nano Banana / Imagen** — no usable field (Imagen dropped it from imagen-3.0-generate-002 onward). ChatGPT: append an "Avoid: …" line. Nano Banana: Google's "semantic negative prompts" — describe the scene including what is absent ("an empty, deserted street with no signs of traffic," not "no cars").

### Copy-paste lists (the site's own, not vendor lists) [PUBLISHED]

Short starter list, for models that take one:

> low quality, blurry, watermark, signature, text, logo, bad anatomy, extra fingers, deformed hands

SD starters — line 1 first; add a line only when you see that problem:

> low quality, worst quality, blurry, jpeg artifacts, watermark, signature, text
> bad anatomy, extra fingers, missing fingers, fused fingers, extra limbs, deformed hands *(people)*
> cartoon, anime, illustration, painting, 3D render, CGI, plastic skin *(want a photo)*

Midjourney portrait: `--no plastic skin, airbrushed, beauty filter, watermark, text, extra fingers, deformed hands, malformed anatomy, blurry, oversaturated, flat lighting, stock photo, clone faces`

Veo 3.1, into the Google Cloud `negativePrompt` field:

> subtitles, captions, on-screen text, watermark, logo, extra people, duplicate subject, distorted hands, face changing between shots, flicker, hard cut

Veo without the field: append "one continuous take, the same person throughout, no other people, no captions, text or logos on screen."

AI video, human motion (models with a field, e.g. Kling legacy API):

> morphing face, identity drift, changing appearance between frames, flickering, temporal artifacts, jerky unnatural movement, cloned person, duplicate subjects, disembodied limbs, unphysical motion, watermark, text overlay, scene cuts (unless specified), freeze frames, black frames, distorted anatomy during movement

### Seedance 2.5: the Preserve / Avoid formula [PUBLISHED, ByteDance's own guide]

No field exists, so exclusions compete with the positive prompt for the same attention. ByteDance's template, both clauses together at the end:

> Preserve [identity, wardrobe, logo, object geometry]. Avoid [unwanted cuts, camera behavior, artifacts, extra objects, text].

Keep Avoid short and concrete — the page's line: `no subtitles or on-screen text, no duplicate subject, no hard cut, no new people entering frame, no logo or product shape change`. State everything else positively: "identity held constant across every frame, same face and clothing throughout, single continuous take, stable camera at a fixed height" — not "no chaotic camera" but "camera locked at waist height, restrained movement." Fix what broke, not what might: a generic blacklist contradicts your own prompt (exclude "blur" while asking for shallow depth of field), and resolving that contradiction is what looks like the model "doing the opposite."

### No-field models: what to do instead [PUBLISHED]

FLUX.2 (BFL guide): prompt as Subject + Action + Style + Context; word order carries weight, most attention to what comes first; 30–80 words for most work. Rewrite exclusions as visible qualities placed early: not "no plastic skin" but "visible pores, subsurface scattering, uneven natural skin tone." Runway: start with only the most essential motion, add one element at a time, use full sentences, state things present: not "a man with no hair" but "a bald man."

### SD mechanics, briefly [PUBLISHED]

A1111 has a built-in negative field; ComfyUI wires a second CLIP Text Encode node to the KSampler's negative input; Diffusers takes `negative_prompt` (plus `negative_prompt_2` on SDXL). Negative embeddings pack many "don't want" concepts into one trigger word (Diffusers calls EasyNegative "a widely used negative embedding"), each valid only for its own model family. A negative only cancels what the model was already starting to draw — repeating keywords does not push harder. LLMs have no field either; the site's copy-writing bans ("transform, elevate, curate, journey, seamless, robust, leverage, synergy"; no intro announcement; no closing summary) go in the prompt or system prompt.

## WHAT IT MEANS FOR MAKING

- **Match the tool before pasting.** Seedance, Runway, FLUX, Nano Banana and ChatGPT Images have no negative field; a pasted block wastes tokens there, and on Runway can summon the banned artifact.
- **The classic AI-video failures are named here:** burned-in subtitles, watermarks, duplicate subjects, hard cuts, identity drift — targeted by the Veo list, Kling's "no subtitles, no background music" pair, and the Seedance short Avoid line. For multi-shot work where a character must stay the same person, the reusable shape is Seedance's: Preserve identity/wardrobe first, short Avoid second, everything else stated positively.
- **For keyframes and character references:** SD/SDXL start from the one-line quality list plus the anatomy line for people; Midjourney gets one `--no`; FLUX/Nano Banana get the words spent on the positive description, early. Exclude only failures already seen in your own output, one at a time.

## FLAGS

- The lists are the site's own, not vendor-endorsed (it says so); vendor-sourced parts are the support matrix and quoted guidance. [PUBLISHED]
- Fast version churn; the page documents its own retractions (it once claimed a strong negative helps "every single time"). Treat version numbers as dated. Per Google deprecation pages it cites, Veo 3.1 previews on the Gemini API shut down 22 Oct 2026 — the `negativePrompt` route is Google Cloud only. [PUBLISHED via cited sources; not independently re-verified here]
- Nothing was bench-tested for this distill: all claims [PUBLISHED], none [MEASURED].
