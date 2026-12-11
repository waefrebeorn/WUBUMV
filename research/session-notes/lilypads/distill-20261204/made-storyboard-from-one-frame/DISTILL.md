# Made — "How to make a storyboard with AI" (AI Storyboard Generator guide)

Source: https://www.made.app/guides/storyboard-from-one-frame — vendor guide [PUBLISHED], by Made, updated November 22, 2026; the worked examples are two recorded generations from that date. Retrieved in full on the plain-fetch route.

## WHAT THIS IS

A guide to Made's AI Storyboard Generator: you upload ONE reference frame and type the shots you want, and an image model (GPT Image 2.5 Flare, run as an edit of your frame) redraws that moment from the named angles and returns ONE PNG sheet — usually a 3×3 grid of nine shots — in the same shape as your image. It cannot start from text or a script; it needs a frame that already answers who is in the scene, what they wear, where they are, and what the light does. The guide is unusually honest for vendor material: it documents its own example's failures panel by panel, and says up front that every angle is imagined, not filmed.

## THE USEFUL CONTENT

**The prompt recipe, verbatim (the template the guide gives to adapt):**

> "Turn this frame into a 3x3 storyboard grid of nine camera angles of the same moment, edge to edge with no borders, numbers or text. Shots: [wide establishing, medium two-shot, over-the-shoulder, close-up of her, close-up of him, low angle, high angle, a detail of the prop, a reverse angle]. The same [two characters] in every panel, with the same [clothes, props] and [lighting]. [A detail that sits on one side] stays on the [left sleeve] only."

The structure is the lesson: (1) grid shape + edge-to-edge + no borders/numbers/text, (2) the nine shots named in order, (3) an explicit "same X in every panel" list — characters, clothes, props, lighting, (4) any one-sided detail pinned to its side. "Anything you leave out, the model decides." If the prompt box is left empty, the tool's default is: "Turn this frame into a 3x3 grid of nine camera angles of the same action, consistent characters and lighting."

**The recorded run's actual prompt, verbatim:**

> "Turn this frame into a 3x3 storyboard grid of nine camera angles of the same moment, edge to edge with no borders, numbers or text. Shots: wide establishing, medium two-shot, over-the-shoulder, close-up of her, close-up of him, low angle, high angle, detail of the box and the lantern, and a reverse angle from the road. The same two characters in every panel, with the same clothes, props and rainy night lighting."

The frame was itself generated first (two made-up adults at a rainy bus shelter: a woman in a hooded raincoat with a reflective stripe on one sleeve, folded umbrella, paper lantern; a man in flat cap, round glasses, long scarf, canvas messenger bag, a box tied with string). Result: hair, clothes, props, and the rainy streetlights held in all nine panels. Documented weak points: in the reverse angle the one-sleeve stripe became a band across the back of her jacket; the close-ups dropped the umbrella and lantern, and the medium panel cropped the lantern out; the two-shot, over-the-shoulder, and reverse placed the pair in nearly the same positions, so the nine shots differ less than a shot list would; each panel came back at only 512×341 px, so faces are soft at full size.

**Chaining scenes — the tool remembers nothing between runs.** To board the next scene: download the sheet, cut out the panel you like in any photo editor, upload that panel as the new frame, and type what happens next, repeating what must stay the same. The guide's second recorded run did exactly this — panel 2 (medium two-shot, 512×341) went in, and a 1,536×1,024 "bus arrives" frame came out: the model redraws the scene from the small panel rather than enlarging it. Its prompt, verbatim:

> "The next scene of this story, as one cinematic frame: a bus pulls up at the shelter and its doors open. The woman steps toward the bus with the lantern, and the man stays under the shelter holding the box and watching her go. The same two characters with the same clothes and props, the same rainy night, 35mm look. No text, no logos, no readable signs."

Even so, the umbrella vanished and the round paper lantern became a cage-style lantern with a grid — prop identity is the first thing chaining loses, ahead of faces and clothes.

**Review checklist and fixes (the guide's own table, condensed):**
- Prop or one-sided detail changes/moves → name the side in the prompt ("the stripe is on the left sleeve only"), check every panel, re-run.
- The nine shots look alike → name nine clearly different shots and say what the camera sees in each ("high angle looking down at both of them"); or ask for fewer panels (the Shot sequence chip's three).
- Panels small, faces soft → the sheet is for judging framing, not print: use the sheet to pick a shot, then make that shot bigger (Made's Shots tool upscales picks; the Image Upscaler takes a cut-out panel, 512×341 at 4× = 2,048×1,364).
- Angles aren't exact → they are plausible, not measured; fine for pitching/planning, use a 3D tool for measured lenses and blocking.
- One fix at a time: keep the same frame, add one correction to the same prompt, re-run — so you can see what moved.

**Operating facts [PUBLISHED]:** input is one JPG/PNG/WebP up to 20 MB; frames over 1,536 px on the long side are scaled down before the edit; the sheet takes the shape of your image; the example run took about four minutes; price is flat per run (the tool always runs GPT Image 2.5 Flare at low quality, one image, and every output size costs the same at that setting), shown before you run, and a failed run isn't charged. A sibling tool, Shots, takes one reference image (up to 10 MB) and always makes nine fixed angles on one 16:9 sheet — Classic set: Wide, Medium, Close-up, Low angle, High angle, Profile, Three-quarter, Reverse, Detail — cuts the nine apart, and upscales picks 2× or 4×; you can't name your own shots there. To animate a panel: use it as a start frame in the video generator and type what moves and what stays the same — "a video model redraws every frame, so check that the faces and props hold from the first frame to the last."

## WHAT IT MEANS FOR MAKING

- **One frame → nine angles is a planning tool, not footage.** Its real use in our pipeline: board a scene's coverage from the hero frame before spending video generations, and pick the angles worth generating. The sheet's job is choosing shots.
- **The "same X in every panel" sentence is the consistency mechanism** — the same rule the corpus's character-sheet methods use, stated as a prompt line: name the held items (faces, clothes, props, light) explicitly or the model decides them per panel.
- **One-sided details are the known drift point** (a stripe on one sleeve became a back band in the reverse angle). Pin asymmetric details to a side in words, and check the reverse angle first.
- **Chaining by cut-out panel works but taxes props.** Faces and clothes survived a panel-to-next-scene hop; a lantern changed type and an umbrella disappeared. For a series, re-state props in every hop's prompt — and expect to re-check them, not the faces.
- **Change one thing per re-run** is stated here as vendor advice and matches the corpus's one-change-per-retake rule (#591): it's what makes a fix attributable.

## FLAGS

- Vendor guide for Made's own tool; the pricing and model claims (always GPT Image 2.5 Flare at low quality, flat price per run) are the vendor's [PUBLISHED], not independently checked.
- The evidence is two recorded runs of one scene, and the guide itself says twice: "It is one run, not a measure of how often a board holds." No success rates exist here.
- Two prompt chips (Shot sequence, Sketch style) and the Shots tool and the upscaler were NOT run for this guide — their behavior is described, not demonstrated.
- No video was generated for the guide; the animation path (panel as start frame) is asserted, with the warning to check first-to-last frame hold.
- The frame-first limitation is real and stated by the vendor: no script field, no scene list, no text-only start — text-first boarding belongs to script-based tools (their own comparison names Boords and Katalist).
