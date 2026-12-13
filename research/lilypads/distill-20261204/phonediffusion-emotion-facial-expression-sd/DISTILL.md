# PhoneDiffusion — "How to Prompt Emotion and Facial Expression in Stable Diffusion"

Source: https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion — published November 5, 2026, reviewed November 15, 2026 [PUBLISHED]. A guide from PhoneDiffusion (an on-device Stable Diffusion app for iPhone/iPad) that cites its primary sources at the foot of the page: the Ekman Group, the Hugging Face Diffusers docs, the AUTOMATIC1111 wiki, the Compel docs, and the Animagine XL 4.0 model card [PUBLISHED].

## WHAT THIS IS

A practical guide to getting a specific facial expression out of Stable Diffusion instead of a vague mood. Its core method: name the emotion, then describe what the face physically does — eyes, brows, mouth — place that wording early in the prompt, frame the face large enough to show it, and fix a wrong expression by inpainting only the face rather than regenerating the whole image. Unusually for a vendor guide, it separates what its own app supports from what desktop tools support, and flags where a popular belief (word order = weight) is not actually documented.

## THE USEFUL CONTENT

**The short answer, verbatim** [PUBLISHED]: "To prompt emotion and facial expression in Stable Diffusion, name the emotion and describe what the face does (eyes, brows, mouth), put it near the start of the prompt, and frame the face close enough to show it. Keep the seed fixed while you test wording, and use inpainting on the face when you only want to change the expression."

**Why a mood word alone fails** [PUBLISHED]: "A single mood word such as 'sad' is vague: the model can apply it to the lighting, colors or setting instead of the face." Worked example: "'a woman laughing, eyes squeezed half shut, wide open-mouthed smile' gives the model three visible details instead of one abstract word."

**The seven universal expressions and their face parts** (from Paul Ekman's research, as the guide summarises the Ekman Group's per-emotion pages) [PUBLISHED]: anger, contempt, disgust, enjoyment, fear, sadness, surprise. The visible details to write:

- Anger: "eyebrows down and together with glaring eyes"
- Contempt: "a one-sided expression"
- Disgust: "a wrinkled nose"
- Enjoyment (real): "a smile with crow's feet at the eyes"
- Fear: "raised but straight eyebrows, upper eyelids lifted to show the whites of the eyes, and tensed, stretched lips"
- Sadness: "inner eyebrow corners angled up"
- Surprise: "raised curved eyebrows, wide eyes and a dropped jaw"

Add intensity words as needed ("a slight smile, a tearful face, screaming in anger") plus supporting context — pose, gesture, situation [PUBLISHED]. Avoid contradictions you did not mean: "'Smiling, crying' can work for tears of joy, but 'angry, happy, calm' asks for three faces at once, and the model may blend them or favor one" [PUBLISHED]. The Diffusers prompting guide recommends the same overall structure: subject first, then style and context (action, setting, mood), written as a description rather than a keyword list [PUBLISHED].

**Placement and the 75-token fact** [PUBLISHED]: put the expression right after the subject. The guide is careful about why: "the AUTOMATIC1111 wiki does not say word order changes a word's weight. It does say Stable Diffusion usually accepts 75 tokens and that longer prompts are split into 75-token chunks, each processed separately, so an expression buried after a long list of style words can land in a different chunk from the subject it describes."

**Weighting syntax, per tool** [PUBLISHED]:

- AUTOMATIC1111: `(word)` = 1.1× attention, `((word))` = 1.21×, `[word]` = weaker, `(word:1.5)` = explicit weight.
- Diffusers does not read weights in the plain prompt string; it needs embeddings from a helper library. sd_embed reads the `(word)` and `(word:1.5)` forms.
- Compel has its own syntax: `word+` = 1.1, `word-` = 0.9, and a number after the closing parenthesis, as in `(word)1.5`.
- Start small — "for example (crying:1.2), or (crying)1.2 in Compel, and raise it only if the expression still does not show."

**Negative prompt for the expression you keep getting by accident** [PUBLISHED]: the negative prompt replaces the empty prompt the sampler normally steers away from, so "'smile' in the negative prompt helps when every portrait comes out grinning but you wanted a serious face."

**Framing** [PUBLISHED]: "An expression lives in a few small features. In a full-body or wide shot the face may cover only a few dozen pixels, which leaves little room for a convincing frown. Ask for a close-up, a portrait or a head-and-shoulders shot when the emotion matters."

**Anime checkpoints use tags, not sentences** [PUBLISHED]: the Animagine XL 4.0 model card recommends the order subject count (`1girl`, `1boy` or `1other`), character, series, rating, then everything else in any order, ending with quality tags, at CFG 4 to 7 and 25 to 28 steps. Expression words go in the "everything else" part as short tags; common examples: `smile, open mouth, closed eyes, tears, blush` (the card itself does not list them).

**Change only the expression with inpainting** [PUBLISHED]: mask the face (or just the mouth and eyes) — white mask areas are repainted from the prompt, black areas kept — describe the new expression, keep the rest of the prompt the same. Per the Diffusers inpainting guide, strength sets how much noise is added: lower values stay close to the original face, higher values allow a bigger change. Generate a few variations, keep the best, save its seed and settings.

**The guide's own checklist** [PUBLISHED]: "Write subject, emotion and two or three facial details, then style and context." / "Choose a close-up or portrait framing." / "Fix the seed and generate a first image." / "Change one word at a time, or add the unwanted expression to the negative prompt." / "If only the face is wrong, mask it and inpaint with the new expression."

## WHAT IT MEANS FOR MAKING

- "Describe the face, not just the feeling" is the transferable rule, and it matches how video prompting already works in this corpus: emotion words alone get spent on lighting and setting; muscle-level description (brows, eyelids, mouth) is what lands on the face. The seven-expression face-part list above is a ready-made vocabulary for stills and for character/expression sheets.
- For series work, the inpainting route is the cheap fix: when a take or still is right except the expression, repaint only the face at low strength instead of re-rolling the whole generation and risking identity drift everywhere else.
- Fixed seed + one word changed at a time is the testing discipline that makes expression wording learnable instead of random — each saved seed/wording pair is a reusable recipe.
- The 75-token chunk point matters beyond Stable Diffusion: an expression buried at the end of a long style-heavy prompt may be processed apart from the subject. Front-load the face.
- The negative-prompt trick (negate the default grin) applies anywhere a model has a house expression the maker keeps fighting.

## FLAGS

- Scope is Stable Diffusion stills. Transfer of the wording method to video generators is reasonable but is inference, not something the page tests [INFERRED].
- Vendor guide: PhoneDiffusion's own app does NOT parse weight syntax — "parentheses, numbers and plus signs are not a way to strengthen a word there" — and its local inpainting uses a "Replacement strength" setting instead [PUBLISHED]. The weighting sections describe desktop tools (AUTOMATIC1111, sd_embed, Compel), not the app.
- The Animagine settings (CFG 4–7, 25–28 steps) come from the model card for the desktop checkpoint; the guide itself notes PhoneDiffusion's Animagine pack is a faster 8-step build at 768×768, so "the card's step and size advice does not apply there" [PUBLISHED].
- The Ekman face descriptions are the guide's summaries of the Ekman Group's pages, quoted here as the guide gives them; the underlying per-emotion pages were not fetched separately.
- Nothing in the guide is benchmarked — no success rates for any wording. The claims rest on the cited docs, which the page lists in full.
