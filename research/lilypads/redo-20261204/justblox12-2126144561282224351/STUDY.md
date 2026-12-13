# STUDY — @justblox12, "In this town you never stop moving" (the immortal snail)

Post: https://x.com/justblox12/status/2126144561282224351
Posted: Fri Nov 27, 2026, 02:42:19 UTC [PUBLISHED, fx.json]
Post text: "In this town you never stop moving \n\n#storytime #animation" [PUBLISHED]
Account: @justblox12, 4,350 followers [PUBLISHED]

## The artifact

- video.mp4: 155.76 s, 576×1024 vertical, 30 fps, 12.1 MB
- md5: `a710487a9247f6bde1647e4f5a972f66` [MEASURED]
- Blocky Roblox-style 3D animation. One narrator voice throughout, with the narration burned into the picture as large yellow word-by-word captions [MEASURED, grid_shots.jpg]. The captions match the spoken words.

## The numbers

- Views: 123,282 — about 28× the account's follower count [PUBLISHED / computed]
- Likes: 2,505 → 2.03% of views
- Bookmarks: 744 → 0.60% of views; 29.7% of likes
- Retweets: 123 → 0.10% of views
- Replies: 11; Quotes: 3

What this means: a mid-size result. The video travelled well past the account's 4,350 followers, and the approval rates are healthy — a 2.03% like rate is roughly eight times the rate on the 13.5M-view iJeonguu post studied alongside it, and the bookmark rate is twelve times higher. People who saw this one were far more likely to approve of it or save it. The raw view count ranks these two posts in exactly the wrong order; the rates rank them correctly.

## The story

First-person narration, told by a schoolboy:

A town can never stop moving, because a giant immortal snail has been chasing it for over 100 years. Touch means death, so the whole city lives on wheels — houses are trucks, the school is a moving bus, the hospital is "basically an ambulance with 20 rooms," even the swimming pool drives down the highway. Stopping is forbidden; a special police unit arrests people for driving too slow, and cameras check each morning how close the snail is (usually about 10 miles behind).

One day the narrator's school bus breaks down. Everyone escapes to another bus while he is still grabbing his backpack. Left behind, he hides behind a broken car as the snail arrives — and the snail crawls straight past him. It was never chasing him. He steals an abandoned motorcycle, catches up with the city, and goes to the mayor. On the mayor's desk is a photograph of the mayor standing beside the same snail a hundred years ago, unaged. The mayor confesses: he made a deal — he would live forever, but an immortal snail would follow him, and if it ever touched him, he would die. He built the moving city to protect himself, and thousands of people ran for a century because of one man. The narrator grabs a microphone and tells everyone. The city stops for the first time in a hundred years. Nobody will drive the mayor away. The snail arrives, touches his hand, and he turns to dust. The snail stops moving. The next morning the town starts building real houses — "although our school bus driver still refuses to park."

The premise is the widely circulated immortal-snail hypothetical (live forever, but a snail that kills on touch follows you forever), here expanded into a full story with a villain who outsourced the running to an entire town [INFERRED — the premise long predates this post].

## Speech (Checkpoint B ASR, chunked — see flags)

- Language: English (chunk probabilities 0.96–0.99). 39 segments, 432 words.
- Speech time: 144.52 s of 155.76 s → speech share 92.8%. This is a narration film; speech is the film.
- Pace: 179.4 WPM over speech time — a fast, steady storytime delivery with almost no pauses.
- The burned-in captions carry the same words one at a time, so the story can be followed with the sound off; the narration and the text are the same track doing two jobs.

## Shots

Detector (shot_grid.py): 79 shots, average shot length 1.97 s, median 1.83 s, first cut at 2.47 s [MEASURED]. Flagged as an overcount: this is game-style footage with constant camera movement, and the detector splits continuous pans and fly-overs into separate "shots." Checking the 48-frame grid, genuinely new setups appear roughly every 3–4 seconds, which puts the real cut count nearer 40–55 [frame-based estimate]. The honest summary: the picture changes constantly, the camera almost never sits still, and most scene changes land on a new sentence of the narration.

## Structure notes

- The first 30 seconds are pure premise, delivered as a list of concrete examples (truck houses, bus school, ambulance hospital, driving pool). Every claim gets a picture the moment it is spoken.
- The middle is one clean reversal: the snail passes the narrator by. Everything before that moment is the town's belief; everything after it is the truth arriving step by step (motorcycle → mayor → photograph → confession).
- The confession is the only scene carried by a prop: the unaged photograph on the desk proves the mayor's secret before he says a word.
- The ending resolves both threads in two lines: the mayor turns to dust (the deal closes) and the bus driver still refuses to park (the town's habit outlives the reason for it) — a joke as the receipt that the world has actually changed.

## Maker or reposter?

- The post text is written for the video (it quotes the opening line) and uses format hashtags (#storytime #animation) [PUBLISHED].
- No watermark or third-party credit appears in the sampled frames [MEASURED].
- The account name and the Roblox-style presentation match each other; nothing in the artifact points to a different original source.

Verdict: consistent with the account posting its own (or its channel's) production [INFERRED]. Whether the narrator voice is a human or a synthetic voice cannot be settled from the ASR output and is not claimed here.

## What is new or notable

1. **A known one-line premise stretched to 2:36 without stalling.** The trick is the midpoint reversal — the snail ignoring the narrator — which turns a premise you already know into a mystery you do not: if it is not chasing us, who is it chasing?
2. **The villain's crime is measured in other people's behaviour.** The mayor never attacks anyone. His guilt is that a whole town organised a century of life around his secret, and the story makes that visible (slow-driving arrests, distance cameras) before it names it.
3. **Caption and narration are one system.** Word-by-word burned-in captions at 179 WPM make the video followable muted and readable at speed; the text is not decoration, it is the delivery mechanism.

## Flags and uncertainties

- ASR was run in four ~40 s chunks (0/40/80/120 s) in fresh processes and merged with offsets, because a single pass on a 155.76 s file was not safe on this box. The merged transcript is in asr_B.json; per-chunk files are in chunks/. Chunk seams are visible: segments begin exactly at 40.00, 80.00, and 120.00, and one sentence ("…because / Stopping is forbidden") is split across the 40 s seam. No words appear to be lost at the seams, but the seam placement is a processing artifact, not an edit in the film.
- In the third chunk (80–120 s) the recogniser grouped several sentences into long run-on segments and returned a high no_speech_prob (0.65) for clearly spoken narration. The words read complete and match the burned-in captions, so the transcript is used; the confidence values for that chunk are recorded and not relied on.
- The detector shot count is an overcount for the reason given above; the frame-based estimate is the safer number.
- The premise's earlier circulation is stated as background knowledge, not measured from this artifact.
