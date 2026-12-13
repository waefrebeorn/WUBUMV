# Study — @Stellan628605, "You Come Back As An Animal 🦋"

Post: https://x.com/Stellan628605/status/2125591122441617460
Posted: Wed Nov 25, 2026, 14:03:09 UTC [PUBLISHED]
Redo study, 2026-12-04. Sources in this folder: fx.json (FxTwitter API record), video.mp4, shots.json + grid_shots.jpg (shot detector output), asr_B.json (merged ASR), chunks/ (per-piece ASR inputs and outputs).

## What the post is

A 143-second Roblox-style 3D animation with a single first-person narrator telling a complete short story. The post text is only the title: "You Come Back As An Animal 🦋". There is no caption copy, no thread, no link — the video carries everything [PUBLISHED].

## Published numbers [PUBLISHED]

- Views: 131,253
- Likes: 3,786 — 2.88% of views
- Bookmarks: 840 — 0.64% of views, 22.2% of likes
- Retweets: 184 — 0.14% of views
- Replies: 4 — 0.003% of views
- Quotes: 9 — 0.007% of views

Almost nobody replied (4 replies on 131K views), but the bookmark rate is well above the ~0.4%-of-views median seen across this research: people saved it rather than talked about it. It was posted one day before the same account's "apology flowers" video (SOURCES companion study, stellan628605-2125971124442079445), which reached about 9x the views at a lower like rate — same account, same format, so the difference is the story, not the channel.

## The file [MEASURED]

- Duration 143.43s; 1080×1440 (3:4); 60 fps; H.264 + AAC; 60,505,653 bytes; md5 `286ff49641bc9616cce30646cb824905`.
- Note the 3:4 frame — the companion post a day later is 9:16. The account changed aspect ratio between the two posts.

## What happens, beat by beat (from ASR transcript + frames)

1. **The rule (0–22s).** In this town, when you die you wake in a white room with a thousand doors, each with an animal on it, and you come back as the animal you pick. Examples: Mr. Lopez, scared of heights, picked an eagle; Mrs. Patel picked a tortoise to live another hundred years; the mayor picked a cat and still sleeps through meetings. The catch: you keep your memories, you cannot talk to people, and every year you forget a little more.
2. **The narrator's death (22–36s).** He died three years ago, in a car on the drive home from the beach — coconut sunscreen, dad's cherry air freshener, then two headlights. In the white room he remembered his dad's advice ("if you ever get lost, think like a dog — follow your nose home") and picked a dog.
3. **The pound (36–59s).** Caught by the dog catcher on his first day. In the pound he meets three dogs: a big gray one who stands in front of him when the gate opens, a brown one who pushes him the bigger half of her food, and a tiny white one who scratches every door three times. They cannot tell each other who they were; he can tell they are also looking for someone.
4. **Forgetting (59–72s).** Year by year he loses the name of his school, the color of his bedroom, his mom's voice. All he has left is a smell: coconut and cherry. A sign goes up: "Closing Friday, all animals must go." The workers call the van ride "going on the van"; nobody comes back from the van.
5. **The escape (72–90s).** Friday morning the van backs up to the cage. The big gray dog steps in front, barks until the worker drops the leash, and all four run — out the gate, across the road, past the gas station. The wind changes: coconut and cherry. He follows the smell down a street he doesn't remember.
6. **The house (90–108s).** A blue fence with a crooked rocket he painted when he was six. His house, empty: furniture under sheets, grass up to his nose, a beach photo on the fridge — mom, dad, little sister, and him — and under it an old newspaper: "Family of four killed on Highway 9." Four, not one.
7. **The reveal (108–143s).** Behind him: scratch, scratch, scratch — the tiny white dog at the back door, the way his sister knocked on his bedroom door. The brown dog brings a stolen sandwich and pushes him the bigger half, the way mom did. The big gray dog stands in the doorway between them and the street, the way dad stood in front of the family when it rained. All four of them had picked the same door. For three years he sniffed every stranger looking for his family, "and they were sleeping next to me the whole time."

The whole plot runs on three planted details — the gray dog standing in front, the brown dog sharing food, the white dog scratching three times — each shown as ordinary dog behaviour first and re-read as a family member's habit at the end. The one piece of evidence is a physical object in the world: the newspaper headline gives the death count ("Family of four") as a readable prop, not a narration claim.

## Speech [MEASURED]

- ASR: Checkpoint B (distil-large-v3), run in chunks because full-file and parallel runs were OOM-killed on this box — pieces: 0–36s, 36–72s as single chunks, then 72–90, 90–108, 108–126, 126–143.43s as ~18s pieces, each in a fresh process, merged with offsets into asr_B.json. Chunking is noted in the file.
- Language: English, per-piece language probability 0.994–0.996.
- 43 segments, 596 words, speech time 135.88s of 143.43s = 94.7% speech share. WPM over speech time only: 263.
- The narration is near-continuous; the 263 WPM figure is fast, but it is consistent with the burned-in captions, which advance word by word at the same pace (visible in grid_shots.jpg). Treat the WPM as approximate: VAD segment spans include short pauses.
- ASR quality: the transcript is clean and matches the burned-in captions where both are visible. Known artifacts: several sentences are split across chunk seams (e.g. "going on / the van" at 72s); at the 108s seam the text reads "an old new… / Newspaper" — the sense (an old newspaper) is clear but the exact wording at the seam is unreliable. One piece (72–90s) came back as a single 17.7s segment because the VAD merged continuous narration; its internal timing is coarse.
- Per-segment confidence values (avg_logprob, no_speech_prob) take only 8 distinct values across all 43 segments — they repeat heavily and are not relied on here.
- Whether the narrator voice is a person or synthetic TTS cannot be settled from the transcript and was not assessed by listening in this study. Flagged, not claimed.

## Shots [MEASURED, with verification]

- Detector (PySceneDetect AdaptiveDetector via shot_grid.py): 125 shots, average shot length 1.15s, median 1.03s, first cut at 1.28s.
- Verification: I spot-checked the densest claimed cluster (cuts at 73.30, 73.57, 73.98s) against extracted frames — all three are real cuts (van exterior → dog body → dog face close-up). The cutting really is about one cut per second.
- But the detector is not exact in either direction. Inside its single "shot" at 59.62–60.60s there is a white-flash frame (~60.4s) and a fast push-in; the frame difference inside that segment measured higher than across several of its claimed cuts, so some cuts at flash transitions are likely missed and some continuous moves may be split. Treat 125 as the right order of magnitude (± roughly 10%), not a frame-exact count.

## Maker vs poster

- Account: @Stellan628605, display name "Stellan", joined 2026-03-20, 36,042 followers, 812 following, empty bio, no banner [PUBLISHED].
- No watermark, handle, logo, or credit appears in any sampled frame of the video [MEASURED].
- The companion post from the same account one day later uses the identical production template — blocky Roblox-style 3D, one narrator, word-by-word burned-in captions, ~2.4-minute story with a late reveal — which points to one production pipeline behind both [INFERRED]. On that evidence Stellan reads as the maker/channel of origin, not a reposter.
- Flag: with no in-video credit and an empty bio, a repost cannot be ruled out from the files alone. Nothing in the video points to any other source.

## Flags kept

- Detector shot count is approximate (see above).
- ASR wording at chunk seams is unreliable in the spots named above; one garbled seam ("an old new…") was not repaired.
- Narrator voice origin (human vs synthetic) not assessed.
- Maker attribution is inferred from template match and posting pattern, not from any credit in the file.
