# Study — @realharderonke, "Part 5: Xiao Kaeson's counterattack is about to begin!"

Post: https://x.com/realharderonke/status/2125067223324611044
Posted: Tue Nov 24 03:21:22 +0000 2026 [PUBLISHED]
Author: ADERONKE (@realharderonke), 70,031 followers [PUBLISHED]

## What this post is

A 3-minute-10-second episode of an AI-generated prison drama in which every character is a woman with a bread product for a head — a croissant, a round bun, a baguette, a sesame bun, a pretzel. This is "Part 5" of a numbered serial. The post text is only a part number and a teaser: "Part 5 / Xiao Kaeson's counterattack is about to begin!" [PUBLISHED]. The story itself is carried entirely by the video's dubbed dialogue and its burned-in captions.

The plot, as far as the dialogue and frames support it: a new girl with a croissant head arrives at the prison and is humiliated by Round Bun, the established bully, who spills her food and orders her to eat off the floor — "New girls eat what's on the floor. House rules." A tall baguette-headed prisoner befriends her and feeds her information: Round Bun takes credit for the baguette's work with Bagel, the prisoner who runs the place, and Round Bun has been calling the baguette untrustworthy behind her back. The new girl uses that information. There is a room search, a hidden item is found, and the new girl talks her way out of the frame-up; a long confrontation then lays out what she has actually been doing — "I watched you all week playing the victim, planting little seeds… you turned them against each other" — and she owns it: "This place has rules. I'm just learning to play by them." Someone is then killed: the frames show the new girl holding a bloodied knife, a bun-headed prisoner dead on the floor, and a slice being cut from the dead character's face and eaten. Pretzel-headed police arrive and ask where the missing prisoner is, and the episode ends on another prisoner informing: "I saw the new girl. She went to Round Bun's room earlier." Speaker attributions in this summary are [INFERRED] from the sampled frames; the lines themselves are [MEASURED] from the ASR transcript below.

## The artifact

- video.mp4: 189.96 s, 720×720 (square), 30 fps, H.264 [MEASURED]
- File md5: `8d67f8d08194861890d78450bad90005` [MEASURED]
- Burned-in captions run through the whole video, one line at a time, with the current word highlighted — the captions are part of the video file, not an X feature [MEASURED from frames]
- A CapCut watermark sits in the bottom-left corner of many frames [MEASURED from frames]

## Shots

The shot detector reports 60 shots, average shot length 3.16 s, median 2.65 s, first cut at 3.13 s [MEASURED]. I checked this against the sampled mid-shot frames: the grid shows more than 40 distinct setups — cafeteria, prison yard, laundry room, cell, bunk, corridor, a dark room, a police lineup — and each sampled frame is a genuinely different setup, so the count is in the right range and I am reporting it. Two sampled frames around 57–61 s are nearly black; that is a dark transition inside the search sequence, and the detector's boundaries either side of it should be read with mild caution. The cutting pattern the frames show is plain: conversations are cut shot/reverse-shot on each line, and the camera rarely stays anywhere longer than about four seconds.

## Speech

One ASR pass, Checkpoint B (distil-large-v3, vad_filter on), run in five ~40-second chunks in fresh processes and merged with offsets (chunking noted because a single full-file pass was not used). Results [MEASURED]:

- 42 segments, 406 words
- Speech time 126.5 s of 190.0 s — speech share 66.6%
- Pace: 193 words per minute over speech time only

Almost every line is a plot move — a threat, a lie, a piece of gossip traded for advantage, an accusation, a bargain. Representative lines, verbatim from the transcript: "New girls eat what's on the floor. House rules." / "Go on, eat it, like the little dog you are." / "I just happen to overhear Round Bun telling Bagel you're a fence sitter that you can't be trusted." / "She said that? About me?" / "You got the guts to let us search your room?" / "This place has rules. I'm just learning to play by them." / "You are a devil!" / "What a ruthless little girl. I like it." / "One of you is missing, Round Bun. Tell me where she is. Now!"

ASR errors are kept, not fixed. The transcript opens "Oops. Climsy me." where the burned-in caption reads "OOPS CLUMSY ME". At 48.1 s the transcript gives "I distal going Balsett down." — and the burned-in caption at the same moment is itself garbled (it reads approximately "I DISTILL GOING BELSTA…"), so the underlying line cannot be recovered from either source; both are flagged here rather than guessed. Three long segments in the middle (roughly 80–115 s) run several speakers together with no punctuation — that is the ASR merging fast, overlapping argument dialogue into single segments, and the wording there is less reliable than the clean one-line segments. Per-segment confidence values repeat identically across many segments (the same no_speech_prob and avg_logprob pair ten segments in a row) and are not reliable; nothing in this study rests on them.

There is a stretch with no transcribed speech from about 150 s to 166 s, which is where the killing happens in the frames — the murder is played without dialogue, then the police sequence closes the episode.

## The numbers

From the FxTwitter record [PUBLISHED], rates computed by me [MEASURED]:

- Views: 341,349 — about 4.87× the account's 70,031 followers
- Likes: 2,668 — 0.782% of views
- Bookmarks: 1,721 — 0.504% of views, and 64.5% of likes
- Retweets: 149 — 0.044% of views
- Replies: 34; quotes: 12

The like rate is ordinary. The bookmark rate is the story: nearly two bookmarks for every three likes is a save-to-keep-up-with-the-serial pattern, not an applause pattern. Viewers are marking the episode so they can find the series again and follow the parts in order.

## Who made it

The poster is a reposter, not the maker [INFERRED]. The evidence: the account is a Nigerian hospitality influencer and brand-promotion account ("DM for AD & PR" in the bio) with 7,202 media posts; the heroine's name in the post text, "Xiao Kaeson", points to a Chinese-origin production; the video is a finished, dubbed, captioned episode of a running serial; and a CapCut editor watermark is burned into the frames. Nothing in the post presents the account as the producer. The account's job in the chain is distribution — posting numbered parts of a factory serial to its own audience, at least two parts on this same day (Part 7 followed about 17 hours later).

## Flags kept

- CapCut watermark burned into the frames — the edit passed through a consumer editor before posting.
- At least one burned-in caption line is garbled English in the video itself (see Speech), which means the captions were machine-made and not proofread before the episode went out.
- The heroine is written and voiced as a child — the dialogue calls her "a scared little kid" and "a little girl", and she says "I'm just a child" — and this child-presenting character plots a frame-up and is shown holding a bloodied knife over a killing, after which the dead character's face is cut and eaten. That is what is in the video; it is flagged here because a child-presenting character is the one doing the violence.
- Square 720×720 at low bitrate: the file is a feed copy, several generations of re-encoding away from whatever the original render was.
- The detector's two boundaries around the dark transition at ~57–61 s are the least certain numbers in the shot count.

## What this post does that is worth stealing

The middle of the episode is two conversations, and the weapon in both is information. The new girl never wins a fight; she repeats gossip to the right person ("She said that about me?"), lets the listener draw the conclusion, and the balance of power moves. Every line either threatens, lies, informs, accuses, or bargains — there is no small talk in 406 words.

The second thing: in a world of bread people, the score is kept on bodies, and death is literal. The loser is not just killed, she is eaten — one shot of a slice being cut from the dead character's face says "this world eats its losers" more plainly than any speech could. The premise of the characters (food) is also the stakes of the story (being eaten), and the episode cashes that in exactly once, at the climax.

The serial mechanics are also doing real work: a numbered part, a teaser line in the post text that promises a turn ("counterattack is about to begin"), and an ending that stops on an accusation rather than a resolution — and the bookmark numbers (64.5% of likes) show the audience treating the post exactly the way that design asks them to.
