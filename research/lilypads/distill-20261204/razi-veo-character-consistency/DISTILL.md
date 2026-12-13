# DISTILL — Veo 3.1 Character Consistency: What Broke Across 3:20 of Finished Film (razi.pro)

## WHAT THIS IS

A production post-mortem from a real finished film: a 3:20 animated short ("Star Patrol") made in Google Flow with Veo 3.1 — twenty shots, two children turned into superheroes. The author pulls out only the character-consistency problem and what actually fixed it, shot by shot. Published 2026-09-07 [PUBLISHED]. This is a first-person failure log from one production, not a vendor feature list — the numbers are one film's experience, not benchmarks [INFERRED].

The core claim, in the author's words: "Ingredients bias the look; they do not lock it. A reference image shifts the distribution — it does not constrain it."

## THE USEFUL CONTENT

### The four ways a character drifts

1. **Silence in the prompt gets filled from the scene.** Where the prompt text does not describe the character, the model infers from context. A boy "flying under a night sky" came back in a spacesuit and helmet — the reference image was attached and the costume was in it, but "dark sky, glowing, flying" pulled toward astronaut.
2. **Scale collapses when two characters share a frame.** Two solo character sheets, each framed head-to-toe filling its frame, contain no height information at all. Veo drew the older sister and the smaller brother the same size across eleven two-character shots; in some renders the younger one came out taller.
3. **Costume and prop detail regenerates differently** every time it is not pinned by words.
4. **Style drifts from the prompt text itself.** Retyping the style block instead of pasting it produced visible tonal shifts — lighting warmth and colour saturation are sensitive to very small wording changes. "Paste it. Never retype it."

### The fix for silence is redundancy

Describe the character inline on every shot they appear in, even with the ingredient image attached. The author's verbatim character lines:

> @Comet — a girl in bright orange pajamas with a gold star on the chest and a flowing golden-yellow cape, bare head, dark hair in a small ponytail

> @Boing — a much smaller little boy in royal-blue pajamas with a sky-blue cape worn backwards over his chest, bare head with thick dark hair, and blue boots with coil springs

Plus an explicit negative on every shot containing a child:

> Both children have bare heads with visible hair. No helmets, no space suits, no antennae, no goggles, no masks.

The principle: "Naming the specific failure mode beats a generic 'no costume changes'. The model needs the token. A vague negative gives it nothing to push against."

### The line-up image (the biggest single fix)

Generate the whole cast in ONE sheet first, then crop the solo references out of it. The joint generation fixed two things at once:

- **Scale** — relative heights are baked into the shared frame, so every solo cropped from it inherits the correct scale.
- **Style** — characters rendered in the same pass cannot diverge in eye size, skin shading, etc. "A single joint generation eliminates that by construction rather than by prompting."

Two rules that follow:

- **Never attach the two solos and the line-up at once.** Three references of the same two characters dilute each other. Use the solos, or use the line-up.
- **The line-up buys you a slot.** Flow allows a maximum of three ingredients per prompt; one image covering both kids leaves room for other ingredients (a vehicle, in their case).

### The blocks that must never vary

Every shot prompt was four stacked blocks; only the scene block changes. The rest are pasted verbatim:

- **Style block** (pasted first, identical every time):
  > Modern 3D animated family film, Pixar-quality rendering, soft warm cinematic lighting, shallow depth of field, rich saturated colors, cozy storybook mood, 16:9. No subtitles, no on-screen text, no captions.
- **The scene** — the only block that changes.
- **The scale line**, on every shot with both children:
  > Comet is noticeably taller than Boing — he is about a head shorter, rounder and chubbier, with shorter limbs.
- **The voice block**, per speaking character, copied verbatim and never reworded:
  > COMET speaks with a bright, clear little girl's voice, around five years old — warm, confident and cheerful, mid-high pitch, with an excited upward lilt.

Voice note: Veo invents a fresh voice on every generation; there is no voice-lock at any Flow tier. A verbatim repeated voice description is the only lever, and distinctive voices hold best.

Free continuity trick: **chain the shots** — feed the final frame of a shot you like as the start image of the next. Costs nothing, improves the match across a cut.

### Refusals: what actually tripped them

The film's emotional low point was refused twice. The prompt described "a small three-year-old boy… lower lip wobbling, right on the edge of tears". The classifier was objecting to the conjunction of an **explicit child age with distress vocabulary**, not to the shot itself. Four fixes, in descending order of effectiveness:

1. **Remove every age word.** "The smaller character", "the taller character" — the height relationship is already carried by the scale line and the line-up image. This alone cleared most refusals.
2. **Soften distress vocabulary.** "Glum", "deflated" — a deflated child and a tearful one look the same on screen.
3. **Soften physical contact.** "An encouraging pat on the shoulder" rather than "puts an arm around him".
4. **Open with fiction context** — "Two animated cartoon characters…" — so the classifier knows it is animation before it reaches the action.

The author's own caution: these are techniques for describing an innocuous scene in language a classifier can recognise as innocuous — not a method for getting something past a filter that is right to stop you.

### Cost / re-roll economics

| Model | Credits per 8 s clip | All 20 shots |
| --- | --- | --- |
| Veo 3.1 Lite | 10 | 200 |
| Veo 3.1 Fast | 20 | 400 |
| Veo 3.1 Quality | 100 | 2,000 |

On a 1,000-credit monthly allowance, twenty Lite shots cost 200 and leave 800 for re-rolls — eighty of them. The author's point: a Quality render of a shot where the model misunderstood the action is worth nothing; a Lite render on the fourth attempt, where it finally got the timing right, is worth everything. Also: check the model dropdown before the first generation (it defaulted to a non-Veo model outside the video credits), set confirmation-before-generating to always, and variants to one, so the allowance cannot evaporate by accident.

### Deliberately not tried (author's own ledger)

- **LoRA per face** — refused on purpose: a LoRA is a portable, redistributable model of a real child's face, a categorically different artefact from stylised PNGs.
- **Local image models with face conditioning** — cheaper, nothing leaves the machine, but expect the sibling-scale problem to get worse.
- **First-frame AND last-frame conditioning** — chaining pins the seam going forward only; pinning both ends would likely have removed most continuity re-rolls.
- Standing rule, never broken: the original photographs never went into the video pipeline; likeness was routed through a stylised render first — right on privacy grounds and the smoother technical path, since real faces attract extra scrutiny.

## WHAT IT MEANS FOR MAKING

- Treat reference images as a bias, not a lock. Every fact that must survive — costume, bare head, relative height — also has to exist as words in the prompt, on every shot.
- Cast sheets should be generated as one joint line-up, then cropped into solos. That single move buys correct relative scale and a shared style for free, and it saves an ingredient slot.
- Prompt hygiene is copy-paste discipline: style block, scale line, and voice block are pasted verbatim, never retyped or reworded. Only the scene block is written fresh.
- Negatives should name the specific failure already seen (helmets, space suits, antennae), not a generic "no costume changes".
- Budget for re-rolls at the cheap tier: consistency work is re-roll budget, and a correct cheap render beats a beautiful wrong one.
- When a children's scene gets refused, check for the age-word + distress-word combination first; describe characters by relative size instead of age.

## FLAGS

- Single production, single tool (Flow / Veo 3.1), animated stylised characters — transfer to other models or photoreal work is [INFERRED], not tested here.
- All figures (credit costs, "eleven broken shots", three-ingredient Flow limit) are the author's report of one project [PUBLISHED], not independently verified.
- The refusal fixes are presented by the author for innocuous children's-film content; the page itself warns they are not a way around a filter that is right to stop you.
- Companion pieces exist (full production log "Star Patrol", a MusicGen scoring post, a pipeline overview) but were not fetched for this distill.
