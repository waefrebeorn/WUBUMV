# Study — @Khalidoykq, the two monkeys and the two brooms

Post: https://x.com/khalidoykq/status/2125956200747733309
Posted: Thu Nov 26, 2026, 14:13 UTC [PUBLISHED] — about eight and a half hours after the same account's deer film (studied alongside this one). The post has no text at all.

## What it is

A 78-second, almost entirely wordless AI fable about two monkeys and two cleaning tools. A plain grey feather duster turns whatever it touches to gold. A golden broom ruins whatever it touches. The whole story — who gets which tool, what each tool does, and who uses his tool for someone else — is told through the props, with exactly one line of speech in the entire film, placed at the moment the story turns.

It is also a repost of a repost, and the chain is visible in the picture itself.

## The numbers [PUBLISHED, rates computed]

- Views: 95,347
- Likes: 535 — 0.56% of views
- Bookmarks: 118 — 0.124% of views; 22.1% of likes
- Retweets: 23 — 0.024% of views
- Replies: 1; quotes: 0
- Account followers at fetch time: 32,783 — about 2.9 views per follower

Against the same account's deer film posted the same morning (448,562 views, 0.48% likes, bookmarks 16.5% of likes), this one reached a fifth of the audience but earned slightly better rates on everything: likes 0.56%, bookmarks 22.1% of likes. Same account, same day, same genre — the difference between the two posts is distribution, not quality of response. View counts measure how far the platform carried each post; the rates say the smaller audience actually responded a little better.

## The file [MEASURED]

- Duration 78.14s, 720×1280 vertical, 30 fps, H.264 + AAC
- md5 `155ff70e3adcae5d1a27abc406349056`, 14.6 MB
- Shots: **the detector's numbers are unreliable and are not used.** It reported 7 shots, average length 11.15s, first cut at 9.43s. Interval frames taken every 4 seconds show at least 18–20 distinct setups — a rubbish dump, a hut exterior, a hut interior close-up, a fan on a table, a golden wardrobe, the hut wall cracking with golden light, a modern rich house, a blue-and-gold vase, a black lion statue, a market street, an alley, a crowd scene — which puts the true average shot length at roughly 4 seconds. The scenes are mostly still-looking generated clips with similar warm grading, and the detector merged them.
- Speech (Checkpoint B ASR, three chunks of ~27s in fresh processes, merged with offsets): one segment in the whole film — 9 words, 3.16s of speech, 4.0% speech share. No words-per-minute figure is quoted; a rate built on a single line would mean nothing.

## The story, as the pictures tell it

1. A rubbish dump. Two young monkeys — one brown, in a shirt and shorts; one white, in a school uniform and tie — fight over a golden broom laid on a sheet. A plain grey feather duster lies on the same sheet, ignored. The brown monkey ends up leaving with the grey duster; the white monkey keeps the golden broom. (The exact handover is reconstructed from sampled frames [INFERRED]; the fight and the outcome are both visible.)
2. The brown monkey takes the duster home to a mud hut. He gets an idea — the film shows a cartoon lightbulb over his head. He dusts an old electric fan: the fan and its table turn to gold. He dusts a wardrobe: gold. He touches the hut wall: it cracks with golden lightning.
3. The white monkey, in a rich modern house, works with the golden broom. He dusts a tall blue-and-gold vase and a black lion statue. The statue crumbles; piles of dirt appear on the floor where he has been working. The golden tool's touch ruins what it cleans. (The statue and the dirt piles support this reading; the vase beat on its own is ambiguous in stills — see flags.)
4. In a market street, the white monkey dusts a parked motorcycle and stands laughing beside another pile of dirt.
5. The brown monkey finds a woman sitting against a brick wall with a baby and an empty metal plate. She speaks the film's only line (56.7–59.9s): "Please, little boy, I'm so hungry. Please help me." He touches the plate with the grey duster and it fills with glowing gold coins.
6. The white monkey confronts the brown monkey in the street, in front of a crowd. The grey duster falls to the ground between them. Final shot: the brown monkey holds the duster and gives a thumbs-up to camera.

## Maker or reposter

This account did not make this film, and the file proves the chain [MEASURED marks, INFERRED chain]:

- A channel bug reading "MR Sagor Reaction," with an avatar, sits in the top-left corner of every sampled frame, and a "MrSagorReaction" text watermark appears mid-frame.
- From about halfway through, social-media buttons (LIKE and others) are baked into the right edge of the picture — the film was captured or downloaded from a platform page, interface included.
- So the chain is at least: an unknown maker generated the film → a "MR Sagor Reaction" channel posted or reacted to it → that version was ripped, interface and all → @Khalidoykq reposted the rip. The poster is at minimum two steps from the maker.

## What this one does that is new or notable

1. **The moral is carried entirely by two props.** The golden tool is the curse and the ragged tool is the treasure, and the film never says so — it just shows each tool's effect three times until the pattern is the story. A viewer who reads no English still gets the whole plot.
2. **Speech is spent once, on purpose.** Seventy-eight seconds, one line, and the line is the plea that makes the hero give his gold away. Everything before it is setup; everything after it is payoff. The scarcity is what makes the line land.
3. **The repost chain is measurable from the pixels.** Most reposts in this queue are inferred from account behaviour. This one carries two other channels' marks and a chunk of platform interface inside the frame — the distribution history is part of the artifact.

## Flags and uncertainties — kept, not fixed

- The shot detector failed on this video (7 shots claimed against 18–20 visible setups). Its shots.json stays in the folder as a record, but no number from it is used in this study.
- Who ends the dump fight holding which tool is reconstructed from frames before and after, not from one continuous shot; the fight itself is visible, the handover is not.
- The golden broom's effect is read from the crumbled statue and the dirt piles. In the vase shot the broom touches an already-decorated vase, and stills alone cannot show whether it gilded or damaged it. The "gold ruins" reading is strong but not proven for every beat.
- A small burned-in caption fragment ("boy") is visible in one grid frame around the alley scene — a leftover subtitle from the source version. The rest of any original subtitle track is not visible in sampled frames.
- The single ASR line is clear and high-confidence (no_speech_prob 0.023). Everything else in the audio — music and effects — produced no segments in any chunk; if there is speech buried under the music elsewhere, this pass did not recover it.
- The brown monkey seen from behind in the alley scene reads almost as a human child; the design of the characters is not consistent at that angle. Noted as a generation artifact, not a story fact.
- No emotion has been read from still frames; the woman's state is described only through her one spoken line.
