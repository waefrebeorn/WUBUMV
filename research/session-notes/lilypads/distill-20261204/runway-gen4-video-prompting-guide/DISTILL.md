# Distill — Runway, "Gen-4 Video Prompting Guide" (official help article)

URL: https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide
Fetched 2026-12-05 (plain fetch, full text in page.txt).

## WHAT THIS IS

Runway's official prompting guide for Gen-4, its image-to-video model [PUBLISHED]. Gen-4 takes one input image plus a text prompt and makes a 5- or 10-second clip. The guide is short and prescriptive: how to build a prompt up by iteration, five best practices each with a wrong/right example pair, and a breakdown of the four prompt elements — subject motion, scene motion, camera motion, style descriptors. The example pairs are the substance; they are quoted verbatim below.

## THE USEFUL CONTENT

**The core method: start simple, add one element at a time** [PUBLISHED]. "The Gen-4 model thrives on prompt simplicity." Begin with a foundational prompt capturing only the most essential motion; once the basic motion works, add elements in this order — subject motion, camera motion, scene motion, style descriptors — one new element at a time, so you can tell which addition helped and troubleshoot the one that broke it. Their all-ingredients example, verbatim:

> "a handheld camera tracks the mechanical bull as it runs across the desert. the movement disturbs dust that trails behind the mechanical creature. cinematic live-action."

**Best practice 1 — positive phrasing only** [PUBLISHED]. "Gen-4 is designed to interpret prompts that describe what **should happen** in your video, not what should be avoided. Negative phrasing is not supported and may produce unpredictable or even opposite results."

> ❌ "No camera movement. The camera doesn't move. NO MOVEMENT"
> ✅ "Locked camera. The camera remains still."

**Best practice 2 — direct, simple, physical language** [PUBLISHED]. Abstract or conceptual phrasing forces the model to interpret intent and produces random movement; translate ideas into specific physical actions.

> ❌ "The subject embodies the essence of joyful greeting, manifesting an acknowledgment of presence in a welcoming manner that conveys inner happiness."
> ✅ "The woman smiles and waves."

**Best practice 3 — describe the motion, not the input image** [PUBLISHED]. Both text and image are part of the prompt; re-describing details already visible in the image "can lead to reduced motion or unexpected results." The input image's job is to carry subjects, composition, colours, lighting and style so the text can focus on motion.

> ❌ "The tall man with black hair wearing a blue business suit and red tie reaches out his hand for a handshake"
> ✅ "The man extends his arm to shake hands, then nods politely."

Use a high-quality input image, free of visual artifacts [PUBLISHED].

**Best practice 4 — no conversational or command-based prompts** [PUBLISHED]. Don't ask for a change; describe the element behaving as wanted.

> ❌ "can you please add my dog to the image?"
> ✅ "A dog excitedly runs into the scene from off-camera"

**Best practice 5 — one scene per generation** [PUBLISHED]. Clips are 5–10 seconds; treat each generation as a single scene. Dictating multiple scene changes, actions and style shifts per second makes the model reconcile contradictions.

> ❌ "a cat transforms into a dragon while jumping through a forest that changes seasons with each leap. The camera spins 360 degrees and zooms underwater where the dragon becomes a submarine in a neon cityscape."
> ✅ "a cat transforms into a dragon while running through a forest."

**Subject motion** [PUBLISHED]: refer to characters in general terms — "the subject", simple pronouns — e.g. "The subject turns slowly", "She raises her hand." Naming the details again makes the model reinterpret the subject instead of moving it. For multiple subjects, split the directions by position or by a simple identifier, verbatim patterns:

> "The subject **on the left** walks forward. The subject **on the right** remains still."
> "The **woman** nods. The **man** waves."

**Scene motion** [PUBLISHED]: two routes — insinuated, via an adjective ("The subject runs across the **dusty** desert"), which tends to read more natural; or described outright ("The subject runs across the desert. **Dust trails behind them** as they move"), which emphasises the element. If the insinuated version is too weak, repeat the insinuation or add the plain description.

**Camera motion** [PUBLISHED]: name the movement style (locked, handheld, dolly, pan), whether it tracks a subject or moves independently, and focus shifts. (The guide links out to a separate Camera Terms article on the Gen-4.5 help pages for the term list — not fetched here.)

**Style descriptors** [PUBLISHED]: broad motion/aesthetic words — motion speed, movement style ("live action, smooth animation, stop motion"), aesthetic style — appended to the prompt or worked into its body, typically added during refinement.

**Worked examples from the guide's table** [PUBLISHED], verbatim:

> "the woman inspects her reflection in the mirror. the surface of the mirror bubbles with large, organically-shaped translucent bubbles in varying sizes. locked camera"
> "the pile of rocks transforms into a humanoid made out of rugged volcanic rocks. the rock humanoid walks around the scene."
> "the handheld camera tracks the mouse as it scurries away."
> "The Brooklyn bridge gets on fire and collapses"

## WHAT IT MEANS FOR MAKING

- This is the same discipline the Seedance/Veo distills keep landing on, stated by the vendor itself: the still carries the look, the prompt carries the motion, one action per clip, and the prompt says what happens — never what to avoid [INFERRED from the guide's rules].
- The negative-phrasing rule is model-specific in force but worth treating as a default everywhere: "Locked camera. The camera remains still." gets the stillness that "no camera movement" cannot be trusted to get [PUBLISHED for Gen-4; INFERRED as a transferable habit].
- The iteration order is a usable workflow on any image-to-video tool: lock the essential motion first, then add camera, then scene reaction, then style — changing one thing per generation so a bad take names its own cause [PUBLISHED as Gen-4 advice; INFERRED as transferable].
- Multi-subject direction by screen position ("on the left / on the right") plus one simple identifier per subject is a concrete fix for the wrong-character-moves problem, and it costs no extra prompt length [PUBLISHED].
- Scene reaction can be bought two ways — an adjective baked into the scene noun phrase, or a separate plain sentence — and the described version is the escalation when the subtle one doesn't land [PUBLISHED].

## FLAGS

- Official vendor guidance for one model (Gen-4, image-to-video, 5/10s clips): the rules are Runway's claims about its own model, not independent tests, and the guide shows no failure data [PUBLISHED].
- The camera-term vocabulary the guide points to lives in a separate Gen-4.5 article ("Camera Terms, Prompts, & Examples") that was not fetched for this distill — the term list itself is a gap here, not summarised from elsewhere [PUBLISHED — the link is in the guide].
- Durations, the input-image requirement, and the no-negatives rule are Gen-4 specifics; which of them transfer to other models is inference, flagged as such above [INFERRED].
- The guide gives no prompt-length limits, no character-consistency method, and no dialogue/audio guidance — Gen-4 as documented here is a silent image-to-video tool [PUBLISHED, by absence in the fetched text].
