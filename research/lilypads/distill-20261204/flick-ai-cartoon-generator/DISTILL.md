# Flick — AI Cartoon Generator (tool page)

Source: https://flick.art/tools/ai-cartoon-generator
Fetched: 2026-12-05, first route (live page). Full text in `page.txt` in this folder.

## WHAT THIS IS

A vendor tool page for Flick's cartoon mode, but most of its length is a case-study breakdown, not a feature list. Flick says it looked at five cartoons made in its own tool — three from the Flick Filmmaker Residency (*Mila & Sasa* by Katrin Ann Orbeta, *Happy Souls Alive* by Simay Ezer Pekcan, *Duro* by Walter Mauro) and two by Flick team member Zoey Z. (*To My Grandma*, *Mouse Chef*) — and grouped their clips by style, with notes on what each film's prompts did to hold the look steady. [PUBLISHED]

## THE USEFUL CONTENT

**The core workflow is still-first, three steps** [PUBLISHED]:

1. Design the character and the style as a still image (from a prompt or a photo). Keep the winning image as the reference for every later shot, so face, outfit and proportions stay the same.
2. Send the still to a video model and describe the motion.
3. Trim the clips and chain them in order on the timeline, on the same canvas.

**Four cartoon styles, and the exact words that hold each one:**

- **Flat 2D** (*Mila & Sasa*): clean outlines, few flat colours, simple round characters. Held by giving each character its own design sheet AND expression sheet, and by keeping motion small — a slow zoom out and a breeze in the hair is all one shot needs, "which keeps a flat style from wobbling." The page also notes the two characters share one line weight and one palette so a shot reads as a single drawing, and that the prompts state how much smaller Sasa is than Mila (a written size relationship, not just pictures).
- **Painted storybook** (*Happy Souls Alive*): rich painted light, big noses, expressive faces. Every prompt opens with the same style prefix: `HAND-PAINTED 2D CINEMATIC ANIMATION`. Many shots start on an exact frame. A performance trick: the prompt gives a character "a posture and a mood, a half smirk and eyes flicking sideways," and deliberately leaves the crowd's faces "softly unresolved" — detail spent on the lead, withheld from the background. One shot is an over-the-shoulder into a mirror, with the workshop set as a separate environment reference.
- **Hand-drawn cel** (*Duro*): painted backgrounds, cel-shaded characters, a line that shifts a little each frame. The prompts ask for `animated on twos` and `line boil` so the motion steps like hand drawing, and rule out `CGI smoothness` and `motion blur` so the choppy drawn feel survives even a full action shot.
- **Soft gouache** (*To My Grandma*): muted colours, soft edges, quiet motion. The painted start frame carries the whole style, so the video prompts are often one line — e.g. `static shot.` — and locking the camera that way "keeps the painted texture from smearing."

**The five prompt rules the page draws from the films** [PUBLISHED]:

1. **Repeat one style line.** *Duro* and *Happy Souls Alive* open every video prompt with the same style words, so shots made days apart still match.
2. **One reference per character** — a design sheet plus an expression sheet each, with relative size stated in words.
3. **Say what to leave out.** *Duro* rules out `3D render`, `motion blur` and `photoreal rendering` — "the effects a video model tends to add on its own."
4. **Let the start frame carry the look.** If the still already holds the style, the animation prompt can be a single line about the motion.
5. **Ask for the cartoon energy in plain words.** For slapstick, *Mouse Chef* asked for `really exaggerated, cartoony motion` (plus comic sound effects) "and the motion came back squashy and fast."

Models named on the page: stills via GPT Image 2.5 / Pruna Draft; animation via MiniMax H3 Fast, Seedance 2.5, Seedance 2.0 (reference-to-video), with Kling and Veo 3.1 also listed. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- Style consistency is mostly a **text discipline**: one fixed style phrase repeated verbatim at the top of every prompt, plus per-character sheets. The image reference alone is not doing the work — the repeated words are.
- **Negative prompts should name the model's default drift**, not generic badness: the things ruled out (3D render, motion blur, photoreal rendering, CGI smoothness) are exactly what a video model adds when you don't forbid them.
- **Spend detail unevenly on purpose**: exact posture/mood for the lead, background faces left unresolved. That is a prompt-level version of focus.
- For flat or painted looks, **less motion is a style protection**, not a limitation — small motion and locked cameras stop the texture wobbling or smearing.
- Writing the **size relationship between characters in words** ("how much smaller Sasa is than Mila") is a cheap consistency tool that transfers to any generator.

## FLAGS

- This is Flick's own marketing page: every claim about what the tool does is a vendor claim [PUBLISHED], not independently verified. Pricing and plan details (free plan credits, Standard plan $20/month, MiniMax H3 Fast at 20 credits a clip) are vendor statements as of the fetch date and will drift.
- The case-study films are real named works, but the page shows selected clips and selected prompt fragments only; the full prompts are not published, so the "what their prompts did" account is Flick's summary of its own users' work. [INFERRED]
- No view counts, audience numbers or other analytics appear on the page; nothing here says anything about how these cartoons performed.
