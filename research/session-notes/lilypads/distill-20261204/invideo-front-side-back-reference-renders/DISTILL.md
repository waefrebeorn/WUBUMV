# Invideo FAQ — front, side, and back reference renders for character consistency

Source: https://invideo.io/faq/how-do-you-use-front-side-and-back-reference-renders-to/ (invideo FAQ, "AI Filmmaking" section, last updated July 27, 2026 [PUBLISHED]). Fetched in full 2026-12-05; text saved as page.txt in this folder.

## WHAT THIS IS

A vendor FAQ answer on keeping one AI character the same person across scenes without LoRA fine-tuning. The method in one line [PUBLISHED]: "Build a multi-angle character sheet — front, side, back, plus a face close-up — lock it as a reference image, then feed it (alongside your style block) into every image-to-video generation. Done before any video is generated, this single asset is what holds the same person across every scene without LoRA fine-tuning." The page gives the build as six numbered steps plus a note on when LoRA is actually needed.

## THE USEFUL CONTENT

**The six steps** [PUBLISHED]:

1. **Generate a 4-angle turnaround sheet at 4K.** Front, side, back, and face close-up of the character on a single sheet. Use Nano Banana or GPT-Image-2 for the sheet itself; use Recraft for the face portrait that feeds into it — "Recraft renders pores, lines, and stubble, which is what stops AI faces from looking plastic." Remove anything held in the character's hands before generating — props in hand cause angle-to-angle drift on the turnaround.
2. **Generate 4 options of the sheet and lock one.** Don't ship the first sheet. Ask for four variations, pick the strongest, lock it as the canonical reference. One documented production locked each character in about 5 generations at roughly $9.78 per character. Locking sheets and environment references before any video generation is "the step that prevents consistency problems for the rest of the film."
3. **Add per-beat sheets when the character changes.** If the character picks up a trinket, changes costume, or evolves across the film, generate a separate sheet for each beat — "one sheet per visual state — same face, same body, updated detail."
4. **Feed the sheet into image-to-video, not text-to-video.** Attach the locked sheet (plus the style block and location reference) to every video generation. Seedance 2.0 reference-to-video accepts character references alongside location references and carries the identity across clips; Kling 3.0 and Veo similarly accept image conditioning.
5. **Use close-up panels, not just wides.** Sheets must include close-up panels — scars, accessories, small details — because video models lose those across cuts if they only ever see a wide: "The agent needs to see exactly what the character is, or it hallucinates whatever's under the cap."
6. **Trace continuity errors back to the sheet, not the shot.** When a shot drifts (wrong earring, wrong hair detail), inspect the character sheet for the mistake. In a documented case, the agent found the exact panel containing the error, corrected it, stored the updated sheet, and every downstream shot inherited the fix — "Surgical edits to the source beat slot-machine regenerations."

**The floor and the ceiling** [PUBLISHED]: the practical minimum is 3 angles (front, side, back); a 4th close-up angle materially improves identity retention; more angles past that yield diminishing returns against setup cost.

**When LoRA is and isn't needed** [PUBLISHED]: LoRA fine-tuning is the deeper path if reference uploads still drift on a specific identity — it encodes the character into model weights rather than passing it in as conditioning. But the page says it's rarely necessary at short-film scale: a documented 70-second, 2-character short ("After Her") held the same person across every scene using only character sheets and persistent agent context, no LoRA. Across documented productions, the sheet-first approach delivered finished films at $315–$750 per minute over 2–5 day timelines [PUBLISHED — vendor's figures].

**Related rule from the same FAQ set** (shown in the page's related questions): a minimum of 4 reference images per outfit — front, side, back, and a fabric close-up — plus a fifth showing the fabric worn on a person [PUBLISHED, from the linked answer's visible excerpt only].

## WHAT IT MEANS FOR MAKING

- This is the same sheet discipline the rest of this queue keeps arriving at from different vendors — GenMagic's sheet spec (#552: one character per sheet, three full-body views, neutral pose, plain background), Flick's cited-by-name sheets (#543/#544/#554), Dawnwood's reference tokens (#527) — with three additions worth keeping: **the face close-up as a fourth panel**, **close-up detail panels for scars and accessories**, and **one sheet per visual state** when a character changes across the story.
- The empty-hands rule is a small, concrete failure fix: a prop held in the turnaround becomes a different prop at every angle, so hands stay empty on the sheet and props get their own references.
- "Fix the sheet, not the shot" is the cheapest continuity rule on the page: one corrected source panel propagates to every later generation, instead of re-rolling finished shots one by one. It matches the anchor-to-a-fixed-reference lesson from the colorization papers (#507/#509).
- The 3-angle floor / 4-angle sweet spot gives a stopping rule for sheet building — past the close-up, extra angles cost more than they hold.
- Sheet-before-video ordering matters: the sheet is locked before any video is generated, and video is always image-to-video with the sheet attached. Text-to-video for a recurring character is treated as the mistake, not an option.

## FLAGS

- Vendor FAQ: the steps are written around the invideo agent holding the sheet in context and routing shots. The sheet method itself is tool-agnostic; the automatic propagation of a sheet fix to "every downstream shot" is their agent's behaviour, described in one documented case [PUBLISHED as their claim].
- All money and timeline figures ($9.78 per character lock, $315–$750 per finished minute, 2–5 day timelines, the 70-second "After Her" short) are invideo's own documented-production claims, not independently verified.
- The Recraft-for-faces recommendation (pores, lines, stubble) is the vendor's judgement, stated without a comparison test on this page; a linked FAQ on comparing image models exists but was not fetched for this distill.
- The outfit rule (4 references + 1 worn) comes from the visible excerpt of a related answer, not the full linked page.
- No sheet was generated and no claim was tested for this distill.
