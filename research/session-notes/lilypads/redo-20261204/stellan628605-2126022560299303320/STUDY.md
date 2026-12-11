# Study — @Stellan628605, "I Slapped a 10 Million Power Player 😳"

Post: https://x.com/Stellan628605/status/2126022560299303320
Studied: 2026-12-04 (redo queue). Sources: fx.json (FxTwitter API), video.mp4 as downloaded, shot_grid.py output verified against frames, ASR Checkpoint B (distil-large-v3), chunked.

## What the post is

A 153-second narrated story video in the same Roblox-style blocky 3D format as the same account's "the forbidden name" (posted about 98 minutes earlier the same day). Post text: "I Slapped a 10 Million Power Player 😳" [PUBLISHED]. A single narrator tells a first-person revenge story, captioned one word at a time in burned-in subtitles [MEASURED from frames]. The story treats a video game's power ranking ("Rice of Kingdoms") as if it were real-world law: slapping a high-power player brings police, prison sorts people by power, and the narrator grinds rice farming in a VR headset to climb from zero power past everyone — until a small kid with far more power walks in at the end.

## Published numbers [PUBLISHED, from fx.json]

- Posted Thu Nov 26, 2026, 18:37:32 UTC.
- Views: 60,884
- Likes: 1,036 — 1.70% of views
- Bookmarks: 385 — 0.63% of views, 37.2% of likes
- Retweets: 54 — 0.09% of views
- Replies: 4 — 0.007% of views
- Quotes: 2 — 0.003% of views
- Author: "Stellan" (@Stellan628605), 36,042 followers, so views are about 1.7x the follower count. Account joined Mar 20, 2026; verified (individual); bio empty; 503 media posts.

Against its same-day companion ("the forbidden name," 281,543 views): this post got about 4.6x fewer views but a higher like rate (1.70% vs 1.47%) and a much higher bookmark rate (0.63% of views vs 0.39%; 37.2% of likes vs 26.3%).

## The file [MEASURED]

- video.mp4: 153.21s, 1080x1440 (3:4 — an unusual, squarer frame than the companion's 9:16), 60fps, H.264 + AAC, 129.2 MB, md5 `3548381175814cdc65db60d9bac304d6`.

## Shots

Detector output (shots.json): 23 shots, average shot length 6.66s, median 5.2s, first cut at 14.78s. **This count is wrong — flagged, do not use it as the shot count.**

Verification: frame samples every 1.5s across the opening (0.5–15.5s) show at least eight distinct camera setups inside what the detector calls a single first shot (0–14.78s): several different living-room angles, a jump to evening light in the same room, a cut to a hallway with suited agents around 11s, and a group shot around 12.5s, before the jet exterior at ~15.5s. The detector merged all of that into one "shot," so it undercounts here, and its long mid-video segments may hide more cuts. Frame-based estimate: at least 30 shots, plausibly 30–40, which puts the true average shot length around 4–5s. That is still slower cutting than the companion video (~1.5s), but nowhere near the detector's 6.66s. The 28-frame grid supports the estimate: it shows a new setup in most sampled frames across the whole video.

## Speech (ASR Checkpoint B, chunked)

The video is longer than 45s, so ASR ran in five 35s chunks in fresh processes, merged with offsets into asr_B.json. Several chunks were OOM-killed on first attempts because other jobs were using the machine's memory; all five were recovered on retries and the merged file is complete.

- 79 segments, 672 words [MEASURED from merged ASR].
- Speech time 141.44s of 153.21s — 92.3% speech share. Narration is nearly continuous.
- Pace: 285.1 words per minute over speech time only — the same very fast, even delivery as the companion video, pointing to a synthetic or sped-up voice, and very likely the same narrator voice in both [INFERRED]. ASR language: English, probability 0.97 on the chunks inspected. Per-segment confidence fields are stored in asr_B.json and were not used as evidence.
- The transcript matches the burned-in word captions in the frames ("friend", "yelled", "courtroom", "tutorial", "limo", "general"). One weak spot: the final chunk (140–153s) came back as a single unbroken 13.18s segment with no sentence breaks — a run-on rendering of the climax. The words are usable, but treat that stretch as a floor: exact wording there (e.g. "pay the boy his twenty bucks") is ASR's best read, not a verified quote.

## The story, beat by beat (from the transcript)

1. **The slap (0–35s).** The narrator's friend slaps him and brags: "I have 10 million power in Rice of Kingdoms. I do whatever I want." The narrator slaps back — and 10 cops and 20 CIA agents storm in, throw him onto a private jet, and fly him to a courtroom in the desert. An agent explains: "You hit a man with 10 million power in Rice of Kingdoms. There are consequences." (The friend, it comes out, still owes the narrator 20 bucks for gas.)
2. **Zero power, zero rights (35–70s).** Asked his power in court, the narrator says he doesn't play. Verdict: "Zero power. Zero rights. Take him to the pit." The prison sorts inmates by power; he gets the basement. His cellmate is a billionaire who refused to wear the headset for 12 years. The narrator trades his pudding cup for a VR headset smuggled in a laundry cart, puts it on, and lands in a muddy field under a sign: "Tutorial: plant rice." He farms all night. Each power milestone changes the real world: at 50,000 the guard calls him "sir"; at 300,000 the warden walks him out the front gate — "Sorry for the mix-up, Governor."
3. **The climb (70–105s).** His rice field becomes a village, then a walled town. At 1 million a limo waits and strangers bow. The friend texts a taunting selfie — note the "6-7" sticker on his headset — but his number is stuck at 10 million flat: "too busy flexing to play." The friend pulls rank instead: the city renames the narrator's street after him, the army parks a tank in his driveway, his mom's minivan is drafted into the Navy. By 5 million the narrator sends the tank back with a fruit basket and the Air Force escorts his Uber. The President calls at 9.5 million begging not to be passed ("It makes cabinet meetings awkward"). The narrator passes him; the President sends flowers. Then the friend's army storms his kingdom.
4. **The reversal (105–140s).** The friend's power collapses — his 800,000-strong position is "gone overnight" and his banner falls. At 3 a.m. the narrator farms one last rice field, which turns gold: 10,000,001 power. He walks into his friend's living room with 50 CIA agents behind him — "My agents now." The friend drops his chips. The narrator raises his hand to slap… and every agent turns to the door, terrified.
5. **The kid (140–153s).** The front door flies off its hinges. An eight-year-old in a "six-seven" T-shirt walks in, with the President, every general in the army, and a marching band behind him. Every agent drops to one knee. The kid reveals the friend had been slapping people using the kid's farm account — the kid's main account has two billion power. The kid slaps the friend, makes him pay the narrator his 20 bucks, then points at the narrator: "Nice rice. You're my farm now." End.

The structure is a ladder: every beat is a bigger number buying a bigger real-world reaction, and the ending knocks the whole ladder over with a bigger number still — the friend's borrowed power and the narrator's week of grinding both end up owned by an eight-year-old.

## Maker vs poster

Same reading as the companion study [INFERRED]: the poster is the maker. Same account, same format, same voice and caption system, posted the same day; no watermark, no other channel's bug, and no credits in any sampled frame. Flag: absence of a watermark does not prove authorship, but nothing in the file points to a different maker.

## Flags and uncertainties

- The detector's shot count (23) and average shot length (6.66s) are disproven by frame sampling and should not be quoted; use the frame-based estimate (30–40 shots, ~4–5s average) with its uncertainty.
- The final ASR chunk is one run-on segment; climax wording is a floor, not verified quotes.
- The voice being synthetic, and the same in both videos, is an inference from pace and evenness.
- "Rice of Kingdoms" and the "6-7" motif are taken as they appear in the narration, captions, and props; whether they reference a specific real game or meme outside this video was not checked.
- Counts are as of study time (Dec 4, 2026), about 8 days after posting.
