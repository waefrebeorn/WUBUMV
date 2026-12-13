# KreatorFlow — How to Make an AI Fruit Drama (the Fruit Love Island trend)

Source: https://kreatorflow.ai/guides/ai-fruit-drama-video (updated 10 November 2026)

## WHAT THIS IS

A vendor how-to guide from KreatorFlow, a hosted AI video studio, walking through how to make a "Fruit Love Island"-style AI fruit drama: a short vertical reality-show episode where fruit characters flirt, argue, and betray each other. The whole workflow runs inside KreatorFlow on Seedance 2.5 — design characters as still images, save them as reusable Characters, then generate 15-second scenes with generated audio and dialogue. The guide includes one sample prompt shown with its finished clip, three full working prompts, a step-by-step method, and the platform's credit pricing. [PUBLISHED]

## THE USEFUL CONTENT

**The workflow, in order** [PUBLISHED]

1. Design one clear picture per character in the image studio — e.g. "a strawberry diva, a banana flirt, a lemon who stirs trouble" — each with one fixed outfit or accessory. Save each picture as a Character so it gets an @handle (@strawberry, @banana). Up to 9 image references fit in one video.
2. Write a tiny script: "One scene, one twist. Three or four short lines are enough for 15 seconds. End on a reveal or a cliffhanger so people come back for the next part."
3. In the video studio on Seedance 2.5: set 9:16, turn generated audio on. "Describe the place, then the characters by @handle, then the beats with time ranges and each line in braces: {like this}."
4. Test cheap first (a 5-second version), then generate the full scene. Failed generations refund the credits; generated audio does not change the price.
5. Make 2 to 4 scenes with the same characters and the same style words, join them in the editor, add captions. A single Seedance 2.5 scene can run up to 30 seconds.

**The dialogue syntax** [PUBLISHED]

Each spoken line is written as: speaker by @handle + delivery note in parentheses + the line in braces. Verbatim from the guide's FAQ: "@banana's line (smooth): {I made you a smoothie.} Seedance 2.5 makes the voices and the lip movement in the same generation."

**The sample prompt** (shown at the top of the guide with its unedited generated clip) [PUBLISHED]

> Vertical 3D animated reality-show scene, glossy Pixar-like look. A sunny villa pool at golden hour. A strawberry character with big eyelashes and a pink sundress sits on a sun lounger. A tall banana character in sunglasses and a gold chain walks up holding two smoothies and says: "I made you a smoothie." The strawberry slowly lowers her sunglasses and says: "You made it for her first." Dramatic zoom on the banana's shocked face, reality-TV music sting.

Note this sample uses plain prose with quoted lines; the guide's three library prompts below use the stricter @handle + time-range + braces format.

**The three library prompts, verbatim** [PUBLISHED]

The smoothie betrayal (villa pool):

> Vertical 3D animated reality-show scene, glossy Pixar-like look. A sunny villa pool at golden hour. @strawberry, a strawberry character with big eyelashes and a pink sundress, sits on a sun lounger. @banana, a tall banana character in sunglasses and a gold chain, walks up holding two smoothies. 0-4s: @banana's line (smooth): {I made you a smoothie.} 4-8s: @strawberry lowers her sunglasses, her line (suspicious): {What flavour?} 8-12s: he looks at the cup, sweating; his line (nervous): {...Strawberry.} 12-15s: she gasps and the camera zooms in fast on her shocked face. Audio: the dialogue, pool water, cicadas, a dramatic sting at the end. No subtitles.

The recoupling (fire pit):

> Vertical 3D animated reality-show scene, glossy Pixar-like look, night. Fruit characters sit around a fire pit with fairy lights. @lemon, a lemon character in a yellow bikini top, stands up holding a card. 0-5s: her line (dramatic): {I've made my decision.} 5-9s: close-up of @banana smiling confidently. 9-13s: @lemon's line (sweetly): {I choose... the pineapple.} 13-15s: @banana's jaw drops, the camera whips to @strawberry laughing behind her hand. Audio: the dialogue, crackling fire, a dramatic drumroll. No subtitles.

Confession cam (one character):

> Vertical 3D animated reality-show confession booth, glossy Pixar-like look. @strawberry sits on a heart-shaped velvet chair, talking straight to the camera, fanning herself. Her line (annoyed, fast): {He said strawberry was his favourite. His FAVOURITE. And then he made a smoothie out of my cousin.} She stares into the camera in silence for a beat. Static camera, pink neon light. Audio: her voice, a soft room hum, a comedy sting at the end. No subtitles.

Prompt anatomy across all three: a fixed opening line (format + look + setting), characters introduced by @handle with outfit stated once, beats laid out as time ranges covering the full clip with no gaps, each beat holding at most one line, an explicit Audio line (dialogue + ambience + a named sting or drumroll at the end), and "No subtitles." to keep burned-in text out — captions get added later in the editor instead.

**Character consistency method** [PUBLISHED]

"The fans follow characters, so consistency matters more than polish. Save each character once and always call it by its @handle. Reuse the same style words in every prompt ("3D animated, glossy Pixar-like look") and keep each character's outfit fixed."

**Costs on this platform** [PUBLISHED — KreatorFlow's own credit table]

Seedance 2.5 with generated audio: 5s = 22 credits at 720p / 54 at 1080p; 15s = 66 / 162; 30s = 132 / 324. Video generation needs the Creator plan or above; new accounts get 110 free credits, which the guide says cover images only.

**Rights warning, stated by the guide itself** [PUBLISHED]

Fruit Love Island is "a fan-made AI parody of a reality dating show." "The show's rights holder has said it will act against unauthorised commercial use of its brand. So make your own show: your own title, your own characters, your own villa."

## WHAT IT MEANS FOR MAKING

- This is a second full worked example (after the Frutti prompt book, #551) of the fruit-drama format reduced to a repeatable recipe, and it confirms the same shape from the production side: one scene, one twist, a handful of short lines, and the last beat reserved for a reaction shot or a reveal that the next part has to answer.
- The time-ranged beat layout (0-4s / 4-8s / 8-12s / 12-15s) is the prompt-level version of the timed-beats discipline seen in the Flick corpus (#543, #544): the whole clip is accounted for in advance, one action and at most one line per beat, and the final beat is a held reaction — gasp, jaw drop, silent stare — not new information delivered flat.
- The confession-cam prompt is a useful single-character form: one character, static camera, one longer line, then a silent beat held on the face. It carries story with no second character and no camera move, which makes it the cheapest scene type in the set.
- The braces syntax {line} plus a delivery word in parentheses is KreatorFlow's Seedance 2.5 convention for separating dialogue from description — the same separation the Segmind guide (#521) describes with its own bracket system. The wording differs per front end; the principle (mark dialogue so the model voices it instead of describing it) is the same.
- The consistency method is reference-first, not description-first: the character is a saved image called by handle, the outfit never changes, and one fixed style phrase is repeated word for word in every prompt. That matches the corpus-wide pattern (Dawnwood #527, EasyVid #537, GenMagic #552) — describe the character once, in the reference, and point at it forever after.
- The guide's own rights warning is a craft point, not just a legal one: the transferable asset is the format (villa, fire pit, confession booth, recoupling ceremony), not the show's name or cast.

## FLAGS

- Vendor page: KreatorFlow sells the studio and the credits, so the workflow is written around its own Character/@handle system and its Kartoonz tool. The @handle mechanism does not exist outside KreatorFlow; the underlying method (saved reference image + fixed style words + fixed outfit) is the portable part. [INFERRED]
- All prices are KreatorFlow's own credit pricing "from the studio's own credit code" [PUBLISHED]; they say nothing about Seedance 2.5 pricing on other front ends.
- The sample prompt at the top of the guide uses quoted dialogue in prose, while the library prompts use braces and time ranges. The guide does not explain the difference or say which performs better; both are presented as working. [PUBLISHED]
- Trend background (series began on TikTok in March 2026; episodes reported in the tens of millions of views) is the guide's summary of press coverage (YPulse, C21Media, The Nation Thailand), not independently verified here. [PUBLISHED]
- Nothing in this distill was generated or tested; no prompt was run.
