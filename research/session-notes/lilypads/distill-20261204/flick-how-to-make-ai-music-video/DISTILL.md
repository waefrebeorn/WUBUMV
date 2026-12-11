# Flick — "How to Make an AI Music Video, Shot by Shot"

Source: https://flick.art/blog/how-to-make-an-ai-music-video (by Zoey Z., last updated Oct 29, 2026)

## WHAT THIS IS

Flick's shot-by-shot breakdown of one real film: Catch Out, a 4:06 short by Dr. Dreams from the Summer 2026 Flick Residency, built around three songs Dr. Dreams wrote. Flick followed the film's public canvas — 29 video clips and 62 images — and reprints the actual prompt behind each step, copied word for word from the canvas. The film is a chain of short parts, each one place and one action: a rail-yard fence, a train hop, a quiet boxcar, a six-stop road montage, a campfire, a chase, an escape, credits. The guide's method, in its own summary: cast your characters once, give every place a reference image, then generate the shots in the order the song plays them and cut them to the track.

## THE USEFUL CONTENT

**Step 1 — Cast the crew once.** Before the first shot, make a turnaround sheet for every character: front and both profiles, full body, on plain white, so every video prompt can cite the same face and clothes. Dr. Dreams sheeted Casey, Patches, Gumby, the railroad officer and Thor the dog. The Casey prompt, verbatim [PUBLISHED]:

> Professional character turnaround reference sheet. Show the SAME man (Casey) in 3 panels side by side: front view, left profile, right profile. Full body, neutral A-pose, plain white seamless background, even studio lighting, orthographic framing. Identical face (lean, 23, long unkempt brown hair, light stubble, wide earnest eyes), same costume in every panel: worn blue/brown plaid flannel over black tee, ripped dirty jeans, heavy boots. Label each panel: FRONT, LEFT, RIGHT.

When a character's look changes mid-story, make a second sheet: Casey gets a buzzed-head sheet because the campfire scene cuts his hair, and 8 of the 29 video prompts call for the buzzed head [PUBLISHED].

**Step 2 — Plate every place.** Each location is written as a headed note and generated as an empty plate before any character walks into it — "Empty scene, no people or animals, framed to leave foreground room for figures." The truck-stop plate prompt names the set dressing and the light ("rows of parked semis with running lights, tall sodium lamp poles casting orange pools over wet asphalt… orange and cyan light mix") and nothing else [PUBLISHED].

**Step 3 — Build the opening frame.** Compose the first shot as a still with every character in place, then animate from it. The prompt numbers its reference images so the model knows which face belongs to whom: "Image 1-3 are Casey… Images 4-6 are Patches… Image 10 is Thor the floppy-eared hound. Place all four crouched low together in tall weeds by a chain-link fence at night…" [PUBLISHED].

**Step 4 — Time the action in beats.** A long action is written as timed beats inside one clip — [00:00], [00:04], [00:08] — each beat one camera framing and one action, so a run, a jump and a landing play as one take laid across a stretch of song. The train-hop prompt (Seedance 2.0, image-to-video, 15 seconds) repeats its critical detail until it can't be missed: the wide open SIDE sliding door is named four times and entering through the end of the car is ruled out twice, ending "They always enter through the open door on the side of the boxcar, not the back end." [PUBLISHED]

**Step 5 — Give the music a quiet shot.** After a loud passage, place a slow shot with almost no action — sit down, hang your legs over the edge, pass a bottle, smile — so the music carries the moment. Catch Out's boxcar shot sits between the train hop and the montage [PUBLISHED].

**Step 6 — Cut the montage one stop at a time.** Each stretch gets one place and one small action, so every cut on the beat lands somewhere new; six stops fill about 72 seconds [PUBLISHED].

**Step 7 — Make the props.** Any object the story turns on is generated as its own clean product shot (white background, studio light, no hands, no people) so it looks the same in every hand. The clippers prompt rules out a power cord three times in one prompt ("Cordless with NO power cord and no cable of any kind… no packaging, no cord") [PUBLISHED].

**Step 8 — Stage the turn.** The story's peak is one clip that escalates beat by beat — run, look back, second truck, blinding spotlight, freeze — and each beat ends on what the audience should feel ("hard tension, engine roar, no music"). The prompt also carries "no background music" lines, keeping the generated audio out of the song's way [PUBLISHED].

**The four consistency rules** the guide closes with: name the sheets in the prompt and ask for a match — "Keep Patches, Gumby, and Casey exactly matching their reference sheets throughout." [PUBLISHED]; plate each stop empty before anyone stands in it; plan a look change in the first note ("Long unkempt hair (later buzzed short)") so the second sheet is ready when the story reaches it; end wide with a slow camera move ("Camera booms up slowly, rising above the train as it rolls off into the distance") so the last chorus has a picture to finish over [PUBLISHED].

**The totals.** 29 video clips (26 Seedance 2.0, 3 Seedance 2.5), 62 images, 4 voice clips and 27 headed notes for a 4:06 film — about 7 clips per finished minute [PUBLISHED]. Dialogue was made with Text to Voice and synced by putting "Lip-synced to the audio" in the video prompt [PUBLISHED].

## WHAT IT MEANS FOR MAKING

The reusable pattern: a music video is held together by references, not by prompt cleverness — one sheet per character (plus one per look change), one empty plate per place, one product shot per story prop, and every video prompt citing them by name or number. Long actions survive as single clips when they are written as timecoded beats with one action each. The detail a model keeps getting wrong is not argued with — it is repeated, and its wrong version is named and banned. A quiet shot after a loud passage is a planned slot in the layout, not an accident. And the song's structure decides the shot list: one shot per place or action the song needs, counted from the track before generating anything.

## FLAGS

- Vendor page: Flick sells the canvas this film was made in, and the FAQ notes Seedance 2.0 needs its Standard plan ($20/month) [PUBLISHED]. Pricing and plan claims are Flick's marketing, not verified facts.
- All prompts and counts come from the public Catch Out canvas as read by Flick on 2026-10-29 [PUBLISHED]; archived (discarded) takes are included in the counts, and Flick itself notes a shown clip may not be the take in the final cut, and that which song plays under which part was not checked by ear.
- Catch Out is a residency film by a songwriter-director working in the tool's home environment — a best-case example, not a typical first attempt [INFERRED].
- Several reprinted prompts are visibly messy working text (missing spaces where canvas references were pasted in, a stray "gumby." line). That is how they appear on the page; they were not cleaned up here.
