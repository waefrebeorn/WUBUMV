# VIREL — "AI Video Shot Types and Prompt Examples" (distill)

Source: https://www.virel.cc/learn/ai-video-shot-types
Published 2026-11-03, updated 2026-11-08 [PUBLISHED].

## WHAT THIS IS

A short reference page covering the standard shot types for AI video — what each framing shows, when to use it, what it does to character consistency — with one prompt example per shot type, and a method for covering one moment with five separate generated shots. The core claim: "Shot type controls framing, not angle or movement," and each generated clip should carry exactly one clear shot type [PUBLISHED].

## THE USEFUL CONTENT

**The shot types, with the page's framing definitions and prompt examples (verbatim):**

- **Extreme wide / wide** — environment matters more than the person; establishes a world, shows scale, or puts a small subject inside a large landscape. A wide shot keeps the full body plus surroundings. Prompt: "Extreme wide shot of a lone traveler standing on a snowy ridge, subject small in frame, sunrise behind distant peaks, slow push forward." For recurring characters, use strong clothing and silhouette references, because the face may be too small to carry identity [PUBLISHED].
- **Full / medium wide / medium** — full shot: whole body, less empty space than a wide. Medium wide ("cowboy shot"): knees or thighs up. Medium: near the waist, balancing body action, face, clothing, and background. Prompt: "Medium shot, waist up, the baker places a finished loaf on the counter and looks toward the door, eye-level camera, warm window light." Medium framing is the recommended default because the model has enough face and outfit detail to hold the character [PUBLISHED].
- **Medium close-up / close-up / extreme close-up** — MCU: chest up, good for speech and quiet reactions. Close-up: face or object fills most of the frame. ECU: one detail (eyes, fingers, a button, part of a product). Prompt: "Close-up on the conductor's face, head and shoulders, she reads the final line and slowly looks up, locked camera, soft side light." Use ECUs for one short beat only — repeated cropped details make character and scene continuity harder to read [PUBLISHED].
- **Over-the-shoulder / two-shot** — OTS looks past one person toward another, showing who is listening and who is speaking; a two-shot puts two people in one frame and shows their physical relationship. Prompt: "Over-the-shoulder from behind the seated woman, the standing man faces camera and stays in focus as he answers, medium framing, static camera." The instruction that matters: name which person is in front, which faces camera, and which must remain sharp, to reduce role swaps [PUBLISHED].
- **Point-of-view / reaction** — POV shows what a character sees; hands or an object at the frame edge are fine, but complex first-person contact may need a strong reference. Prompt: "Point-of-view from the cyclist, gloved hands steady on the handlebars as the empty road curves left, real-time motion, no head turn." Follow a POV with a close reaction shot when the character notices something — the reaction shot is what gives the previous action its meaning [PUBLISHED].
- **Insert / cutaway / establishing** — insert: close view of an important object or action (a key turning, a label being placed). Cutaway: something briefly outside the main action (a clock, a watching crowd). Establishing: the place before closer coverage. Prompt: "Insert close-up of a brass key sliding across the wooden table, red coat sleeve at frame edge, locked camera, warm lamp reflection." Inserts can hide a difficult edit and avoid face drift while still carrying story information [PUBLISHED].

**The five-shot coverage set.** Cover one simple moment with five framings, each generated as its own clip rather than asking one take to change shot size several times [PUBLISHED]:

1. Wide shot — place
2. Medium shot — action
3. Close-up — reaction
4. Over-the-shoulder — exchange
5. Insert — the key object

Order of work: approve the close and medium frames first when character identity matters, then make the wide, conversation, and object shots. On the timeline, put them in story order, trim repeated action, and check screen direction, eyelines, light, clothing, props, and sound across every cut [PUBLISHED].

**The page's own takeaway list, verbatim:**

- "Shot type controls framing, not angle or movement."
- "Use one clear shot type per generated clip."
- "Medium and close shots usually give character references more detail."
- "Build scenes from coverage and edit the separate shots together." [PUBLISHED]

## WHAT IT MEANS FOR MAKING

- Shot size is a consistency control, not just a style choice: the tighter the framing, the more face and outfit detail the model has to hold the character; wide shots should carry identity through clothing and silhouette, not the face [PUBLISHED].
- Conversation shots fail by role swap, and the fix is naming, not luck: in an OTS prompt, state who is in front, who faces camera, and who stays in focus [PUBLISHED].
- Inserts are an escape hatch: when a cut is hard or a face keeps drifting, an insert of the key object can bridge the edit and still move the story [PUBLISHED].
- Coverage is generated shot by shot and assembled in the edit. Asking a single generation to change shot sizes mid-take is the thing to avoid [PUBLISHED].
- The approval order matters for cost and consistency: lock the identity-critical frames (close, medium) before spending on wides and inserts [INFERRED from the page's stated order of work].

## FLAGS

- This is a vendor learning page (VIREL); it is short and general — definitions and one example per shot type, no tests, no failure rates, no model-specific settings [PUBLISHED].
- Claims like "medium framing is a useful default" and the ECU continuity warning are stated as guidance without evidence or examples of failures [PUBLISHED].
- The page does not cover camera angle or camera movement as separate prompt elements beyond noting that shot type does not control them; angle/movement wording in the examples ("eye-level camera," "slow push forward," "locked camera") is present but not explained [PUBLISHED].
- Nothing was measured in this pass; the prompt examples were not run [INFERRED].
