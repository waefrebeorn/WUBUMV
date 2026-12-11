# Item 121 — "KLING 3.0 Production Blueprint" (public Notion page)

Source: https://www.notion.so/KLING-3-0-30f48e03bf498060831ffb34dee96c7a
Retrieved in full on the plain-fetch route, 2026-12-05.

## WHAT THIS IS

A single public Notion page titled "KLING 3.0 PRODUCTION BLUEPRINT: The Zero-BS Guide to Cinematic AI Multishots" [PUBLISHED]. It is a prompt-framework guide for Kling 3.0's multishot mode: five numbered sections (character anchor, shot grammar, an emotion library written in muscle terms, a timed 3-beat multishot format, a negative prompt block) plus a fill-in master template. It ends with an upsell for a paid community ("AI Video Creators Community", 4,500+ creators, $9 to join, per the page) [PUBLISHED]. No author name, no date, and no test results are shown on the page [PUBLISHED].

## THE USEFUL CONTENT

**1. Character DNA block, pasted first in every prompt.** The core consistency move: write one rigid identity block and paste it at the very beginning of every prompt for that character [PUBLISHED]. The page's example, verbatim:

> [DNA: 35-year-old Scandinavian male, distinct sharp jawline, salt-and-pepper stubble, deep-set hazel eyes, small scar on the left eyebrow, wearing a textured charcoal turtleneck]

The point is specificity — age, jaw, eyes, one small distinguishing mark, one named garment — instead of a generic description like "a guy" [PUBLISHED].

**2. A small framing dictionary with a job for each shot size** [PUBLISHED]:
- Extreme Close-Up (ECU): eyes and bridge of nose fill the frame — tears, intense anger, micro-reactions.
- Tight Cinematic Close-Up (CU): face and collarbone — standard emotional delivery and dialogue.
- Medium Shot (MS): waist up — body language and environment.
- Strict Profile View: 90-degree side angle — tension, realization, isolation.

**3. Camera moves tied to intent** [PUBLISHED]: tension = slow creeping dolly-in toward the face; isolation = slow dolly-out; micro-expressions = locked-off tripod, zero camera movement (the page's reasoning: a still camera "forces the AI to spend all its rendering power on the face, not the background"). Unspecified camera = random shake, in the page's framing.

**4. Emotions written as muscle movements, never as feeling words.** The page's rule: never use words like "sad" or "happy"; describe the biological response [PUBLISHED]. Its library, verbatim:

- Controlled Anger: "masseter jaw muscle visibly clenching, corrugator supercilii tightening (eyebrows pulled down and together), intense unblinking stare, heavy breathing."
- Profound Sadness: "mentalis muscle quiver (trembling chin), downward pull of lip corners, glassy defocused eyes, slow blinking, slight tear pooling at the lower eyelid."
- Sudden Realization / Shock: "rapid pupil dilation, sharp intake of breath, chest rising, eyes snapping wide open, slight parting of lips."
- Determination: "fixed forward gaze, flared nostrils, tightened orbicularis oris (pressed lips), harsh directional rim light hitting the jawline."

**5. Timed 3-beat multishot format.** Each scene gets a time window and a labeled shot/camera/emotion. The page warns against jumping from a wide landscape straight to an eyeball macro — the model loses identity; move in gradually [PUBLISHED]. The format:

- [SCENE 1 - 0:00-0:02]: The Setup (Medium Shot, static).
- [SCENE 2 - 0:02-0:04]: The Shift (Dolly-in, transition of emotion).
- [SCENE 3 - 0:04-0:05]: The Climax (Extreme Close-Up, micro-expression peaks).

**6. The master template**, verbatim structure [PUBLISHED]:

> [CHARACTER DNA]: {Insert specific facial features, age, clothing}
> [ENVIRONMENT & LIGHTING]: {Location, time of day}, cinematic lighting, {Harsh/Soft/Rembrandt} light, f/2.8 depth of field.
> [SCENE 1 - 0:00-0:02]: [SHOT: Medium Shot], [CAMERA: Locked-off tripod]. Character is looking down. [EMOTION: neutral, relaxed facial muscles].
> [SCENE 2 - 0:02-0:04]: [SHOT: Sudden shift to Tight Close-Up], [CAMERA: Slow creeping dolly-in]. [EMOTION: Sudden realization - rapid pupil dilation, sharp intake of breath, eyes snapping wide open].
> [SCENE 3 - 0:04-0:05]: [SHOT: Extreme Close-Up on eyes], [CAMERA: Static]. [EMOTION: Determination - corrugator muscles tighten, unblinking intense stare].
> [TECHNICAL SPECS]: 8k, photorealistic, cinematic color grading, visible skin pores, subtle micro-expressions, 24fps.
> [NEGATIVE PROMPT]: morphing, flickering, character drift, plastic skin, uncanny valley, distorted facial features, extra limbs, blurry eyes, double iris, CGI, rapid camera jerks.

**7. The full negative block** (the standalone section-5 version is longer than the one inside the template) [PUBLISHED]:

> morphing, flickering, character drift, plastic skin, uncanny valley, exaggerated grimace, cartoonish crying, wide open mouth, distorted teeth, extra limbs, floating hair, blurry eyes, double iris, inconsistent lighting, overexposed highlights, CGI, 3D render, rapid camera jerks, mouth distortion.

## WHAT IT MEANS FOR MAKING

- This is the same cast-lock pattern the rest of the corpus keeps arriving at — one fixed identity block pasted word-for-word into every prompt — here given a name (DNA) and a position rule (always first). It matches the fixed look-line discipline from the Castaly, Flick, and Elser distills (#519, #543–546, #613).
- The muscle-level emotion wording is the strongest portable piece: it agrees with the corpus's standing rule that emotion labels fail and visible body mechanics work (compare the AI Scribbles build order, #603, and ReelStack's "smile without smiling" suppressed-instruction finding, #582). Naming the actual muscles (masseter, corrugator, mentalis, orbicularis oris) is a vocabulary worth keeping next to the simpler visible-detail versions.
- The gradual shot-size ramp (medium → close-up → extreme close-up inside one multishot) is a concrete staging pattern for a reveal or a turn: identity is established wide, then the camera closes in as the emotion peaks, instead of cutting straight to the face.
- The locked-off-tripod-for-faces rule is a cheap, testable claim: when the face carries the moment, remove camera motion so nothing competes with it.

## FLAGS

- Vendor/community content: the page is a lead-in to a paid community; the framework is presented as proven ("production-grade", "perfect identity consistency") but the page shows no tests, no failure rates, and no example outputs [PUBLISHED — absence noted, not filled in].
- The claim that a locked-off camera makes the model "spend all its rendering power on the face" is the page's own explanation of why the trick works; the trick itself is plausible practice, the mechanism is [INFERRED] by the author, not documented Kling behavior.
- Nothing here is verified against Kling's own documentation in this pass; the template's bracket syntax ([DNA], [SCENE], [EMOTION]) is this page's convention, and whether Kling 3.0 parses those labels specially is not stated on the page.
- The negative block inside the master template is shorter than the standalone section-5 block — the page is internally inconsistent about which is "the" block; both are recorded above as published.
