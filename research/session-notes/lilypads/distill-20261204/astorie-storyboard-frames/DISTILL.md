# Distill — Astorie: Create AI Storyboard Frames From One Prompt

Source: https://astorie.ai/how-to/create-ai-storyboard-frames

## WHAT THIS IS

A worked how-to from Astorie (a node-based AI canvas tool) showing one complete storyboard workflow: save a character reference and a scene reference as reusable "Elements," write one prompt that generates a whole six-frame storyboard as a single 3×2 grid image, then split the grid into separate frames with a Grid Crop tool. The test case is a short rainy-night scene — a woman enters a convenience store, notices an abandoned red umbrella, picks it up, and walks back out into the rain — generated with the Nano Banana 2 image model. [PUBLISHED]

## THE USEFUL CONTENT

**The core move: generate the sequence as one image, not six separate images.** [PUBLISHED] Prompting for the whole board at once means the model sees all frames together, so character, set, lighting, and props stay consistent across the sequence. The workflow is:

> References → Storyboard Grid → Grid Crop → Individual Frames

**Prepare two references first, and name them.** [PUBLISHED] The character reference is saved as `@Sarah` (shoulder-length black hair, navy jacket, cream sweater, dark trousers, shoulder bag). The scene reference is saved as `@store` (glass doors on the left, checkout counter on the right, aisles in the center, cool fluorescent light with warmer light behind the counter). In the prompt you then write `@Sarah` and `@store` instead of re-describing them per frame, and spend the prompt on action and framing instead.

**Plan the beats and the framing before generating.** [PUBLISHED] Six frames, each with one job and its own shot size:

| Frame | Framing | Beat |
|---|---|---|
| 1 | Wide | Enters the store |
| 2 | Medium/Wide | Approaches the counter |
| 3 | Insert | The red umbrella is revealed |
| 4 | Close-up | She notices the umbrella |
| 5 | Medium | She picks it up |
| 6 | Wide | She walks back into the rain |

The pattern is Wide → Medium/Wide → Insert → Close-up → Medium → Wide. Framing changes only when it carries new information: wide establishes place, insert makes the prop the focus, close-up gives the reaction, final wide shows the outcome.

**The full prompt, verbatim** [PUBLISHED] — this is the reusable part:

> "Create one cinematic 3×2 storyboard grid with six equal frames. Overall output aspect ratio: 16:9. Read the frames from left to right, top to bottom.
>
> Use @Sarah as the character reference and @store as the environment and visual-style reference. Keep Sarah's identity, hairstyle, clothing, proportions, and shoulder bag consistent throughout the sequence. Keep the store layout, lighting, color palette, and red umbrella consistent.
>
> Frame 1 — Wide establishing frame: Sarah enters the convenience store through the glass entrance on the left. Show the checkout counter on the right and grocery aisles in the center. The red umbrella is visible near the counter but is not yet the visual focus.
>
> Frame 2 — Medium-wide frame: Sarah walks farther into the store toward the checkout counter. Keep the same spatial direction and store layout.
>
> Frame 3 — Insert frame: Close view of the bright red closed umbrella leaning against the end of the checkout counter. Make the umbrella the clear visual focus.
>
> Frame 4 — Close-up frame: Sarah notices the umbrella and looks toward it with a quiet, curious expression.
>
> Frame 5 — Medium frame: Sarah bends slightly and reaches down to pick up the red umbrella. Show her hand gripping the umbrella handle clearly.
>
> Frame 6 — Wide final frame: Sarah walks out through the glass entrance and into the rainy night holding the now-open red umbrella. Show her from behind as she moves away from the store.
>
> Maintain cinematic realism, cool fluorescent store lighting, subtle warm light around the checkout counter, wet blue and amber reflections, muted colors, restrained contrast, and subtle 35mm film texture.
>
> Six equal rectangular frames only. Clear grid boundaries. No overlapping panels, comic-book layouts, captions, text, or logos."

**The prompt has four layers, in this order** [PUBLISHED]:

> References + Continuity Rules + Frame-by-Frame Actions + Grid Instructions

References say who and where. Continuity rules say what must not drift. Frame instructions say what changes. Grid instructions say how the sheet is laid out. The grid layout goes first in the actual prompt text, before the story.

**One job per frame.** [PUBLISHED] Never chain actions inside one frame. The bad version: "Sarah notices the umbrella, reacts, picks it up, turns around, and leaves." The working version splits it: "Frame 4: Sarah notices the umbrella." / "Frame 5: Sarah reaches down and picks it up."

**Plant the key prop early.** [PUBLISHED] The umbrella is already visible near the counter in Frame 1, before it matters. It becomes the insert subject in Frame 3, gets picked up in Frame 5, and appears open in Frame 6. The guide's point: the prop "did not suddenly appear when the story needed it."

**Splitting the grid.** [PUBLISHED] In Astorie: connect the storyboard image to a Tool node → Image Cropping → Grid Crop → set the crop to match the grid (3×2 here) → check the frame order → select panels → Create. Each panel becomes its own image node you can refine on its own. If one frame fails, fix that one node — do not regenerate the whole board.

**The five-point review checklist** [PUBLISHED]: character consistency (face, hair, clothing, proportions, accessories); scene consistency (layout, lighting); prop consistency (color, design, role); frame readability (the action is clear at a glance); narrative progression (each frame moves the story forward).

**Troubleshooting table** [PUBLISHED]:
- Character changes between frames → defined only in loose text → add a real character reference and reuse it.
- Every frame looks the same → action changed but framing didn't → give each frame a framing purpose.
- Grid is hard to crop → panels irregular or overlapping → specify equal panels and an exact grid layout.
- Props change or vanish → prop treated as a local detail → put story-critical props in the continuity rules.

The guide's own summary of the method: "Do not solve every problem by adding more adjectives. A more structured prompt is often more useful than a longer one." [PUBLISHED]

**Frames feed video.** [PUBLISHED] Once split, individual frames can be used as visual references for an image-to-video model — the guide names Seedance 2.5 as an example.

## WHAT IT MEANS FOR MAKING

This is a pre-production method, not just an image trick. The board is where the story gets locked before any video generation happens: beats, shot sizes, prop planting, and the ending are all decided in one cheap image pass instead of being discovered across six expensive video clips.

Three parts transfer to any image model, not just Astorie:

1. **Consistency comes from generating frames together.** A single grid generation holds a character and a set together better than six separate prompts with the same description pasted in, because the model is matching its own output inside one image. The same idea applies to expression sheets and character turnarounds.
2. **The four-layer prompt is a template.** References, continuity rules, per-frame actions, grid/layout instructions — that order works for any multi-panel generation. The continuity-rules layer is the one most people skip, and it is where story-critical props belong.
3. **Shot-size planning is story planning.** The Wide → Insert → Close-up → Wide pattern is a complete mini-grammar: establish, reveal the object, show the reaction, show the result. A maker can lay out any short scene this way before writing a single video prompt, and each board frame then becomes the first-frame or reference image for its video clip.

The fix-one-frame rule also matters for cost: judge the sequence as a whole first, then spend extra generations only on the frames that fail.

## FLAGS

- This is Astorie's own guide for Astorie's own tool. The Elements system, the `@name` reference syntax, and Grid Crop are Astorie features; the workflow as written only runs end-to-end inside that product. The prompt structure transfers, the tooling does not. [PUBLISHED / INFERRED]
- "Nano Banana 2 was free to use during my test" — the free availability is time-stamped to the author's test and is a vendor/platform claim, not a standing price. [PUBLISHED]
- All quality claims rest on one test scene by the author ("better than I expected," "passed these checks without requiring a major correction"). No failure examples, no second scene, no comparison against generating frames separately. Treat the consistency result as a single favourable demo, not a measured rate. [PUBLISHED]
- The guide says the split frames can feed Seedance 2.5 image-to-video, but shows no video result — that step is asserted, not demonstrated. [PUBLISHED]
- Nothing here was independently tested for this distill; all technique claims are the page's own. [MEASURED — fetch only]
