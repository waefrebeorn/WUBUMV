# GenMagic — Seedance Character Sheet guide

## WHAT THIS IS

A guide on GenMagic's blog (published 2026-11-11, updated 2026-12-03) on making a character sheet that Seedance 2.0 / 2.0 Mini / 2.0 Fast / 2.5 will follow across clips, so one character stays consistent through a series. GenMagic is a paid studio that resells access to these models, so the guide doubles as a sales page for its own balance and prices. It reports a test run in GenMagic's studio on October 29, 2026, where one sheet was passed as a reference to four video models and Seedance 2.0 Mini stayed closest to it [PUBLISHED — vendor's own test].

## THE USEFUL CONTENT

### The sheet spec (exact)

A video-model sheet is deliberately NOT an artist's model sheet. Expression grids, props, and colour swatches are left out — "twenty small panels… read as one cluttered picture with twenty tiny faces." The spec [PUBLISHED]:

- **One character per sheet.** Two people on one sheet get merged.
- **Three views, full body:** front, side, and back (or front, three-quarter, side), in a neutral standing pose.
- **Plain light background, even light** — nothing in the sheet competes with the character.
- **The outfit of the series.** A costume change in an episode means a second sheet for that outfit.
- **Drawn, painted, anime, or 3D only** — Seedance refuses photos of real people.

### The sheet-generation prompt (verbatim)

> "Character sheet of [describe your character: age, hair, clothes and one detail people remember]. Full body, shown from the front, the side and the back, standing in a neutral pose, on a plain light grey background with even light. Animated film style."

The character description inside the bracket is: age, hair, clothes, and one memorable detail. The closing style phrase sets the look of the whole series — swap "Animated film style" for "stylized 3D animation, soft family-film lighting" or "anime, cel shading, clean line art." Describe the look rather than naming a studio, which Seedance turns down [PUBLISHED]. Their test sheet was made with Nano Banana 2.1. Workflow: generate a few sheets, pick one, and keep that exact file — never regenerate the sheet between episodes, because a regenerated sheet is a slightly different character [PUBLISHED].

### How to use the sheet in a Seedance prompt

Attach the sheet as a **reference image, never as the first/opening frame** — as a first frame, the clip opens on the sheet itself instead of the scene [PUBLISHED]. Then write the prompt in this fixed order:

1. **Say what each picture is.** "Image 1 is Mia's character sheet." One line per picture ("Image 2 is the workshop.").
2. **Say what to take from it.** "Keep Mia's face, curly red hair, round green glasses and yellow raincoat exactly as in Image 1."
3. **The shot:** who does what, where, and how the camera moves, in one or two sentences.
4. **The style,** in the same words at the end of every clip of the series.

Worked example (verbatim):
> "Image 1 is Mia's character sheet. Keep Mia's face, curly red hair, round green glasses and yellow raincoat exactly as in Image 1. Mia walks into a cozy wooden workshop, picks up a small brass gear from the workbench and holds it up to the camera with a big smile. Slow push-in. Animated film style, warm light."

### Several characters in one scene

Seedance 2.0 accepts multiple reference images at once (ByteDance's technical paper describes up to 9) [PUBLISHED]. Each character gets their own sheet, and a set can be a reference too. Verbatim example:

> "Image 1 is Mia's character sheet. Image 2 is Theo's character sheet. Image 3 is the workshop. Keep Mia and Theo exactly as in their sheets. Mia hands Theo the brass gear; he turns it over, then laughs. Medium shot, the workshop from Image 3 behind them. Animated film style, warm light."

In practice two or three characters per shot hold best [PUBLISHED].

### What breaks it

- Re-describing the character differently from the sheet ("a blonde girl" against a red-haired sheet). Describe what must stay, not a new look.
- Long, busy shots — keep each clip to one action; the character drifts more over long takes with many things happening.
- A new sheet every time (see above).

### Series workflow and costs

Same sheet file in every clip, same style words ending every prompt. Draft on Seedance 2.0 Mini or Fast; finish keepers on 2.0 or 2.5 (2.5 does takes up to 30 seconds). Continue a shot from its last frame when the next clip must pick up exactly where the last ended [PUBLISHED]. GenMagic's stated prices for a 60-second episode of twelve 5-second silent shots: Mini $3.03 at 480p / $6.80 at 720p; 2.5 $9.25 / $20.80 [PUBLISHED — vendor pricing].

In their October 29 test (5s, 720p, no sound, sheet as reference), Seedance 2.0 Mini was "closest to the sheet, the most cinematic camera" at $0.50 a clip, against Wan 3.0 "faithful, simpler staging" at $0.55 [PUBLISHED — vendor's own test].

## WHAT IT MEANS FOR MAKING

- The sheet is a reference contract, not artwork: three big views, one character, plain background. Anything extra on the sheet (expressions, props, swatches) actively hurts.
- The prompt pattern "name the image → say what to keep → the shot → the fixed style line" is the reusable piece. The "keep" sentence names concrete features (face, hair, glasses, coat) rather than saying "same character."
- Consistency is mostly file discipline: one sheet file, reused unchanged, plus identical style words in every prompt. Cost control comes from drafting on the cheap models and only finishing on the expensive ones.
- Real-person photos are a hard refusal in Seedance, so any live-action-look character has to be drawn or 3D-rendered first (the guide points to Wan 3.0 or Kling 3.0 as models that accept real photos).

## FLAGS

- GenMagic sells the models it recommends. The model ranking ("Seedance 2.0 Mini stayed closest"), the four-model test, and all prices are the vendor's own claims from its own studio [PUBLISHED], not independent measurements. Prices are stated as of the page's December 2026 update and will drift.
- The "up to 9 reference images" figure is attributed to ByteDance's technical paper [PUBLISHED]; the practical two-to-three-characters guidance is GenMagic's own experience claim.
- The claim that Seedance refuses real-person photos is stated flatly by the vendor and repeated in its FAQ [PUBLISHED]; not independently verified here.
- The page also promotes GenMagic's n8n automation template and API; those sections are marketing, not technique.
