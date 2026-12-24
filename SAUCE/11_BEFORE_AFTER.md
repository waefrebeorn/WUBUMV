# 11 Prompt before/after pairs

Bad prompt first, working prompt second, then why the second one works.
Copy the shape of the working prompts. Change only the action, line,
set, and light.
## Likeness
BEFORE (fails — it describes the person in words): "a handsome man with a goatee and soul patch in a red coat sings in a palace, cinematic"
AFTER: "Use the likeness in image exactly: same man, same face, same costume as the reference images, likeness 101, do not redesign, do not beautify. [Image1] only for his face. [Image2] only for pose. [Image3] only for costume and light. Medium close-up, 85mm, window light from camera-left, right side of face in soft shadow."
Why: the person is never described in words. The images carry who he
is, and each image has one stated job: face, pose, or costume and light.
## Singing
BEFORE (fails — he will stand still and not sing): "He stands in a ballroom, happy, music playing, pointing at camera."
AFTER: "Medium close-up, face large, mouth unobstructed. From 0.0 to 3.2 seconds he sings clearly, mouth opening and closing on the words 'glue your shit smooth on', clear open mouth shapes on every syllable, visible jaw drop, no still mouth. His lips close the moment the line ends. He sings 'glue your shit smooth on' — nobody else sings. Steady camera. No text, no morphing."
Why: the exact line is quoted twice, the mouth movement is spelled
out, his lips close when the line ends, and nothing else competes with
the singing. Words that make mouths go still — whisper, mumble,
softly — are not in the prompt.
## Action
BEFORE (fails — "funny stuff" is not an action a model can do): "He does funny stuff with a wig in a palace, chaotic energy!!!"
AFTER: stick-figure direction plate (background + drawn staging, no likeness) + likeness refs: "Follow the plate staging only. Wig blows off, he catches it mid-air, presses tube to forehead, puts wig back on, ends facing camera grinning. Mouth remains closed. Calm, smug, no crash out. One visible event."
Why: the plate shows the action, the reference images carry who he is,
and he ends facing the camera, where his face matches the references
best. Plain verbs (catches, presses, puts back) work. Hype words like
"chaotic energy" get refused or ignored.
## Camera
BEFORE (fails — hype words, no camera facts): "cinematic close-up, 8K, ultra detailed"
AFTER: "85mm, medium close-up, shallow depth of field, camera at chest height 1.5m to his right, slight natural handheld shake, afternoon window light from left, warm grade, low saturation, soft contrast, same grade as every other shot. Visible pores, stray hairs, clothing creases move with him. No plastic skin."
Why: it states the seven real-camera facts — focal length (85mm), camera
position and height, where the light comes from, how the camera
moves, one color grade for every shot, and real skin detail (pores,
stray hairs, clothing creases). "8K ultra detailed" gives a plastic
face at higher resolution.
