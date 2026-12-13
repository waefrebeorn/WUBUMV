# Distill — Runway, "Image to Video Prompting Guide"

Source: https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide — fetched in full 2026-12-05, text saved as page.txt in this folder.

## WHAT THIS IS

Runway's official help-centre guide to prompting its Image to Video mode, "currently optimized for the newest Gen-4.5 model" [PUBLISHED]. The split it teaches is the whole method: the input image carries composition, subject, lighting, and style; the text prompt's only job is to describe **what should happen** — motion, camera work, and how events unfold in time — "using clear, direct language" [PUBLISHED].

## THE USEFUL CONTENT

**Prompt motion only; never re-describe the picture.** "Effective image to video prompts focus almost exclusively on motion. Rather than describing elements present in the image, use your prompt to describe the motion of the scene" [PUBLISHED]. The five motion components it names: subject action, environmental motion, camera motion, motion style & timing, direction & speed [PUBLISHED]. To single out one element, refer to it "with general language" — the guide's own examples say "the person," "the man," "the subject," not a re-description [PUBLISHED].

**Describe the visual side only in four cases** [PUBLISHED]: introducing an element not present in the image; a dramatic change from the starting image; specifying transformation details; specifying an interaction between two or more elements.

**Start minimal, add one component at a time.** You do not need every component; "omitting certain components grants the model creative freedom." Runway's recommended loop: "starting with a simple prompt that focuses on the most critical motion components and then adding more detail to refine as-needed," because that is how you learn what each addition does [PUBLISHED].

**The one suggested sentence shape** (offered as a starting organisation, explicitly not a strict formula — "structure and order are far less important than clearly conveying an idea and reducing ambiguity") [PUBLISHED]:

> `The camera [motion description] as the subject [action]. [Additional descriptions]`

Worked examples from the guide, verbatim [PUBLISHED]:

- "The camera slowly pushes in as the person scales the giant soda."
- "Handheld camera: The man stands still as the crowd moves around him. He starts yelling as the camera slowly zooms out. Natural camera shake."
- "Whip pan to painting of a fox. Whip pan back to the woman with a curious expression. Whip pan back to the fox painting, the fox is moving."
- The guide's opening example, for a complex camera move: "The camera executes an aggressive, sweeping horizontal arc around the subject, followed by an extremely rapid, aggressive crash zoom that concludes with a sharp focus on the subject's eyes."

**Sequential prompting — order events in words or in timestamps** [PUBLISHED]:

- Natural language: `X occurs, then Y occurs. Finally, Z occurs.`
- Timestamps: `[00:01] X occurs. [00:03] Y occurs. [00:04] Z occurs.`

Match the sequence to the chosen duration; pick a longer duration for a more complex sequence [PUBLISHED]. This is the same timestamp device the Veo 3.1 guide teaches (SOURCES #525) — two vendors, same grammar [INFERRED].

**Chain clips by last frame.** Extract the last frame of a finished generation (scrub to the end → Use → Use current frame) and feed it as the next clip's image input; join the clips in an editor and remove the shared frame [PUBLISHED].

**Fix the still before blaming the prompt.** The input image is the first frame, and its flaws get worse in motion: "Visual artifacts, such as blurry hands or faces, may be intensified once your image is transformed into a video" — use a high-quality, artifact-free image [PUBLISHED]. The guide's FAQ adds the subtler version: images carry **implied motion** — motion blur, mid-action poses, directional lines, dust clouds. A prompt that contradicts those cues fights the picture (their worked example: a car still with dust clouds and blur refused to sit "parked and completely motionless" until the cues were edited out of the image; the same prompt then worked) [PUBLISHED]. If motion keeps coming out wrong after several tries, remove the cues from the image first [PUBLISHED].

**Two named repairs** [PUBLISHED]:

- Unwanted cut inside a clip: raise the duration first; then strip any phrasing that sounds like a cut and add `Continuous, seamless shot`.
- Too much camera drift: the model is built to move, so name the small motion you do want, then reinforce with one of these lines, verbatim: `The locked-off camera remains perfectly still.` / `The camera must start and end on the exact same frame to create a perfect loop.` / `Minimal subject motion only.` Stabilise in the editor afterwards; or use Runway's Animate Frames app with the same image as both inputs.

## WHAT IT MEANS FOR MAKING

- This is the vendor-stated version of a rule the corpus keeps proving from the other side: in image-to-video, the still is the look and the prompt is the behaviour. Every word spent re-describing what the frame already shows is a word not spent on motion — and worse, a re-description can fight the frame. It lines up with the Flick method (SOURCES #543–#546: the start frame carries the look; state what each reference controls) and with GenMagic's "point at the sheet, never re-describe" (SOURCES #552).
- Implied motion is a casting decision for stills: a keyframe with blur, dust, or a mid-action pose is already a motion instruction. Choose or clean the still with the intended movement in mind, instead of writing a stronger prompt against it.
- The stillness lines and `Continuous, seamless shot` are copy-paste tools for locked-off shots and loops — the exact shots the drama method depends on (locked camera so one movement carries the scene, SOURCES #546).
- Timestamped beats inside one generation (`[00:01] … [00:03] …`) are the same device as the timecoded prompt beats in the Flick films — worth treating as a general grammar, not a Runway-only trick [INFERRED].

## FLAGS

- Official vendor documentation for Runway's own models, written for Gen-4.5 [PUBLISHED]. The motion-only discipline and the sentence shape transfer as method; nothing on the page proves they transfer unchanged to other generators — the agreement with Veo/Flick practice is noted as inference, not as a Runway claim.
- The guide links out for its depth: the Camera Terms article holds the fuller prompt/example library, and the Introduction to Prompting guide holds the base method. Neither was fetched for this distill; the worked examples above are the ones printed on this page itself.
- No settings, prices, durations, or limits are stated on the page beyond "choose a longer duration for complex sequences" — none are invented here.
