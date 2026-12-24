> NOTE (2026-12-23, superseded-by-SAUCE-02): 'Cinematic palace light', lyric quoted once, mixed singing/action scenes, and no-crash-out anti-list contradict SAUCE/02 + STORYBOARD4 (named light source, lyric twice, mouth states, WigPig may crash out). Build from LOCKED.md/WORKFLOW.md. Historical text below is unchanged; do not build prompts from it.

# MV-38 prompts — likeness in image, never described
Rule: the person is NEVER described in text. Identity comes from the bound
reference images only. Prompt text carries action, camera, set, light — nothing
about who he is or what he looks like. "Likeness in image" + "likeness 101":
same man as reference, exact face, exact costume, do not redesign.

## Master prefix (every scene)
"Use the likeness in image exactly: the same man, same face, same costume as
the reference images, likeness 101, do not redesign, do not beautify, do not
change age. Photorealistic, cinematic palace light."

## Scenes (action + camera only)
1. Intro: "Wide shot, gilded palace hall. Courtiers gesture toward the door.
   He calmly produces a small tube from his coat like a duelling pistol.
   Slow push-in. He sings: 'The coal mines are calling, good sir.'"
2. Verse 1: "Profile close shot. A decree is read off-screen. He presses the
   tube to his forehead, serene, smug nod. Static camera."
3. Chorus 1: "Match the reference composition: tube pressed to forehead,
   looking up at it, pleased. Slow push-in on 'apply it directly to the
   forehead.' Ends with heart-hands gesture to camera."
4. Verse 2: "Silver tray with fries presented in palace. He tastes one,
   applies tube to forehead, stays seated. Medium shot."
5. Chorus 2: "Ballroom waltz. Whole court applies tubes to foreheads in
   unison, deadpan. Tracking shot through dancers."
6. Breakdown: "Oil portrait on palace wall comes alive; painted version
   applies tube; frame cracks. Push-in."
7. Final chorus: "Coal mine entrance at dawn, lantern in hand, full dress.
   Applies tube, walks in like he owns it. Low angle."
8. Outro: "Tube resting on palace mantel like a crown jewel. Wide hold."

Anti-list every scene: no crash out, no screaming, no text, no watermark,
no extra people in close shots, face unchanged from reference.

## Cite-with-purpose binds (prompt-craft §2)
Every reference gets one named job; the model inherits what the prompt assigns.
- [Image1] turnaround sheet: face identity only, all angles.
- [Image2] pose/expression sheet: body language and expression range only.
- [Image3] palace close-up: costume detail and palace light only.
- [Image4] SMOOTHON panel: chorus composition only, ignore its text.
Assignment line: "[Image1] only for his face. [Image2] only for pose.
[Image3] only for costume and light. [Image4] only for composition.
Preserve identity throughout. Likeness in image, likeness 101."
Sheets as references, plates as first frames: chorus shots use the panel
as first-frame plate; verse shots use sheets as reference.
