# Item 146 — yrom.com, "Kling AI Prompt Guide 2026: Formula, Examples & Tips"

## WHAT THIS IS

A third-party how-to guide [PUBLISHED 2026-06-21] for prompting Kling AI (Kuaishou's text-to-video / image-to-video platform), built around the prompt formula from Kling's own documentation. It covers the formula, per-model prompt complexity, the text-to-video vs image-to-video split, camera language, negative prompts, the new Kling 3.0 prompting tools, 22 ready-to-use example prompts, and five common failure patterns with fixes. The page was retrieved in full on the plain-fetch route; no archive fallback was needed. Full text saved as page.txt in this folder.

## THE USEFUL CONTENT

**The five-part formula** [PUBLISHED — the guide attributes it to Kling's own documentation]:

> Subject + Subject Movement + Scene + Camera Language + Lighting and Atmosphere

- Subject — who or what appears ("A young woman in a red coat")
- Subject Movement — what the subject physically does ("turns to look over her shoulder")
- Scene — environment and key props ("on a rain-soaked train platform at dawn")
- Camera Language — shot type, angle, motion ("slow dolly-in, low angle")
- Lighting & Atmosphere — mood, color, time of day ("cold blue fog, soft overhead light")

The guide's framing of the skill: Kling's own walkthrough takes "A giant panda is reading a book in a café" and layers in the glasses, the table, the steaming coffee cup, the window, then camera and lighting — "You're not writing a caption; you're writing a shot list."

**Length discipline** [PUBLISHED]: the API caps the main prompt and the negative prompt at 2,500 characters each (~400–500 words), but "a focused 60-to-100-word prompt built on the formula above usually outperforms a prompt that fills the entire 2,500-character allowance with adjectives the model can't prioritize. Treat the limit as a ceiling, not a target."

**Match prompt complexity to the model tier** [PUBLISHED — the guide states Kling does not document these limits in the interface]:

- O1 — maximum creative control; handles dense, layered prompts well
- 2.5 Turbo Pro — fast iteration; keep to 3–4 elements max
- 2.6 — balanced; supports 5–7 elements
- 3.0 / 3.0 Omni — full scene descriptions; Omni for image/video reference work
- 1.6 Standard — simplified prompts

"If you're getting inconsistent results, the first thing to check isn't your wording — it's whether your prompt complexity matches the model tier you picked."

**Text-to-video vs image-to-video are different jobs** [PUBLISHED]: in text-to-video the prompt constructs the whole scene; in image-to-video "you should only describe the motion you want, and never redescribe what's already visible in the uploaded image. Re-describing the image confuses the model about what should change versus what should stay fixed." The contrast pair the guide gives:

- Text-to-video: "Professional female cyclist in a yellow racing jersey rides a road bike along a coastal highway, pedaling steadily uphill. A winding two-lane road curves along a clifftop with the ocean visible below, late afternoon golden hour light. Wide tracking shot following from behind and slightly above, warm side lighting, sports documentary style."
- Image-to-video: "She turns her head toward the camera and smiles slightly. Wind moves through her hair. Slow push-in."

**Camera language rules** [PUBLISHED]: for each movement specify the speed ("slow dolly," "rapid pan," "gentle tilt"), define a start and end point ("pan from left to right across the city"), and layer movements for complexity ("tracking shot with slight handheld shake"). Movement vocabulary: pan, tilt, dolly-in/out (dolly-out + zoom-in = perspective shift while subject size stays constant), tracking shot, orbit, rise/crane. Governing rule: "camera movement should always be motivated by something — showing an action, revealing new information, or emphasizing emotion — not added just because it looks more 'cinematic'."

**Negative prompt starter** [PUBLISHED] — a separate 2,500-character field; the guide's default for most shots:

> "blurry, distorted face, extra fingers, warped hands, text artifacts, watermark, low quality, flickering, unwanted camera shake"

**Kling 3.0 prompting tools** [PUBLISHED]: @image syntax to call reference images inside the prompt (@image1 for a character, @image2 for a lighting reference); Elements — a reusable character/object profile built from multiple reference angles so face, outfit, and details hold across separate generations; multi-shot scenes — up to six consistent camera angles from a single prompt, transitions automatic or per-shot framing/duration customised; OmniEdit — generative fill, relighting, object swaps, reframing on existing footage while preserving the original motion; Motion Control (transfers movement from a reference video onto a character image, image-to-video only) vs Motion Brush (painted localised motion on image regions).

**Multi-shot prompt shape** [PUBLISHED, from the example list]: "Multi-shot sequence: Shot 1 — medium wide shot of a woman in a wool coat on an empty train platform at dawn, cold fog, she looks up hesitantly. Shot 2 — close-up on her face as resolve sets in." And for dialogue coverage: "Two friends sit across a café table, mid-conversation. Shot 1 — over-the-shoulder on speaker one. Shot 2 — reaction close-up on speaker two."

**Five failure patterns and their fixes** [PUBLISHED]:

1. Overload — too many elements in one prompt. Fix: match element count to the model tier; cut anything not load-bearing.
2. Missing camera instruction — defaults to a flat static shot. Fix: always name a camera movement; "static shot" is a valid intentional choice, an unnamed one is not.
3. 99% hangs — open-ended motion with no resolution. Fix: give the action a clear endpoint ("then settles back into place").
4. Physical distortions — vague spatial words. Fix: replace "nearby" / "around it" with specific positions ("two steps to her left," "from behind and slightly above").
5. Silent filter triggers — a generation fails with no clear visual reason. Fix: swap aggressive or violent verbs for softer synonyms before assuming the model is broken.

## WHAT IT MEANS FOR MAKING

- The formula is a checklist for any Kling shot: if one of the five parts is missing, the model guesses it, and the guess is where drift and dull shots come from. It lines up with the identity-block discipline elsewhere in this corpus — the subject slot is where the pasted-verbatim character description belongs.
- The image-to-video rule is the sharpest single takeaway: with a reference frame already setting the look, the prompt is motion only. Redescribing the still spends words fighting the image.
- Complexity is a budget set by the model tier, not by the character limit — a short prompt on the right tier beats a long one on the wrong tier. The 60–100 word working range is a practical drafting target.
- The endpoint fix for hangs and the specific-position fix for distortions are both about the same thing: the model resolves whatever the prompt leaves open, so close the openings that matter.
- For multi-shot work, the Shot 1 / Shot 2 enumeration inside one prompt is the published shape — worth comparing against the bracket-timestamp multishot format in the Notion Kling 3.0 blueprint (#631); the two guides format the same feature differently.

## FLAGS

- Third-party guide, not Kling documentation itself: the five-part formula is attributed to Kling's own docs, but the per-model element counts (3–4 for 2.5 Turbo Pro, 5–7 for 2.6) are the guide's own figures, and the guide itself notes Kling does not publish them in the interface. Treat the tier table as practitioner advice, not spec.
- Model facts are dated by the page's own timeline (Kling 3.0 "launched in May 2026," guide published June 2026) and were not independently verified in this pass.
- No tests, failure rates, or before/after renders anywhere — the 22 example prompts are presented as ready-to-use but none is shown with its output.
- The "hangs at 99%" diagnosis (open-ended motion) is the guide's explanation, stated without evidence; recorded as published advice, not measured behaviour.
