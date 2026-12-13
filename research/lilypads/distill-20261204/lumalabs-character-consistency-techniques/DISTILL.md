# Luma — "Character Consistency Techniques": one Master Reference pack, one angle per image, and always re-anchor to the master

Source: https://lumalabs.ai/learning-center/articles/character-consistency-techniques

## WHAT THIS IS

A Luma Learning Center article by Davicho Barona, dated March 9, 2026 [PUBLISHED], giving Luma's own consistency method for its Agent-driven image/video workflow. The core claim, in the article's words: "If your character or product keeps subtly changing, it's usually because Luma doesn't know what must stay the same." The fix is a **Master Reference Asset** — "your single source of truth" — plus a small pack of clean reference images, a written list of locked features, and a habit of correcting drift against the master instead of against the latest output. The whole method is five steps, each with a copy-paste prompt template (all quoted verbatim below).

## THE USEFUL CONTENT

**1. The reference pack: many angles, one angle per image.** Instead of a single portrait, build a Master Reference Assets Pack with one image per angle [PUBLISHED]:

- Front view
- Rear view
- Top view (overhead shot)
- 3/4 view (L/R)
- Side view (L/R)
- Full-body (if relevant)
- T-pose

Each reference should: "Be on a clean or white background", "Show only one angle per image", "Be clearly labeled so Agent can reference easily". The reason given for the pack: "If you only give Luma one image — for example, a front-facing portrait — and then ask for a side angle or a full-body shot, it has to invent what it cannot see. That's when drift happens."

The rule that cuts against the sheet-based methods elsewhere in this corpus: **"Do not combine multiple angles into one sheet, this has the potential to cause hallucinations and artifacts that then leak over into new generations. One angle per image works better."** Tip from the article: shot types you know you will need (a close-up, a high-angle shot) can be developed at this stage and added to the pack as references.

**2. Turn the images into a written blueprint.** Ask the Agent to describe each asset and save the description as a text doc that travels with the pack. Template, verbatim [PUBLISHED]:

> "Please describe this image carefully so you can keep this character/object consistent in future generations and create a text doc that I can use later.
> Focus on:
> Shape and proportions
> Colors
> Materials
> Key defining features"

"This converts the image into a structured blueprint text doc that you can use later and reference in order for the Agent to anchor any future variant or version with approved information."

**3. Write the locked-features list.** Template, verbatim [PUBLISHED]:

> "Create a text doc with a list of the features that must always stay the same in future versions. These should not change. Make sure you ask me if there are any features missing from your list that you must include."

"Now you've defined your immovable identity." Note the built-in check-back: the template makes the Agent ask the human whether anything is missing from the lock list before it is treated as final.

**4. Vary one thing at a time.** Template, verbatim [PUBLISHED]:

> "Create [4] new versions that keep all locked features identical to the Master Reference Assets, but change only the camera angle and pose."

"This allows exploration without identity drift" — the variation request names exactly one allowed change class (angle and pose); everything else is held by the lock list.

**5. Correct drift early, against the master by name.** Template, verbatim [PUBLISHED]:

> "This feature has changed too much:
> [describe it]
> Please correct it to match [insert asset name/ID/file name/frame name] exactly while keeping everything else the same."

"Small corrections prevent major inconsistency later."

**6. The standing rule: re-anchor to the master, never to the latest variant.** "When you iterate, don't only reference the most recent version. Always re-anchor to your Master Reference Assets. The latest variant is not your source of truth, your Master Reference Assets are." The article's closing summary: consistency comes from "Multiple clean reference angles / Clear descriptions / Locked identity features / Gentle corrections / Always linking back to your Master Reference Assets". And the payoff line: "If you define what must stay the same, Luma can safely change everything else."

## WHAT IT MEANS FOR MAKING

- **The lock list is the portable part.** The pack-and-blueprint method matches what the rest of the corpus keeps arriving at from other tools (a fixed look line repeated word for word, a keep sentence, a character sheet): identity holds when the unchanging features are written down once and re-stated, not re-invented per prompt. Luma's version adds two habits worth stealing for any tool: make the model itself draft the description doc from the approved image (so the words describe the picture that actually exists, not the one in your head), and make the lock-list step end with the model asking what it missed.
- **Re-anchoring is the anti-drift rule that costs nothing.** Chaining from the last accepted output compounds small errors generation over generation; pointing every new generation back at the original master caps the drift at one generation's worth. This is the same anchor-to-a-fixed-reference lesson the colorization papers state for frames (#507, #509), applied to characters.
- **The one-angle-per-image rule conflicts with the combined-sheet methods in this corpus** (GenMagic's Seedance sheet, #552; InVideo's four-angle sheet, #566/#564) — and the conflict is probably tool-specific rather than one side being wrong [INFERRED]: Luma's Agent reads separate labeled files, while Seedance/InVideo workflows attach one sheet image. The transferable rule is the one underneath both: cover the angles the character will actually be seen from, on a plain background, before the first scene — never let the model invent an unseen side mid-series.

## FLAGS

- Vendor documentation for Luma's own Agent workflow [PUBLISHED]; the describe-it and lock-it steps assume an agent that can write and re-read text docs across a session — the templates are written for that loop, not for a bare one-shot generator.
- No tests, counts, or failure rates anywhere in the article; every claim is the vendor's stated practice, none independently checked.
- The anti-sheet rule ("one angle per image works better") is asserted without evidence and contradicts sheet-based guidance from other vendors in this corpus; treat it as Luma-route guidance, not a general law [INFERRED].
- The method is framed for characters and products in stills-first workflows; it says nothing about motion, dialogue, or video-specific drift.
