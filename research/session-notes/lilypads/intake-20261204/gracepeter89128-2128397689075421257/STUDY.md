# Study — "The Burglar Who Only Moved Furniture" (@GracePeter89128)

Post: https://x.com/gracepeter89128/status/2128397689075421257

## The facts

- Author: Grace Peterson, @GracePeter89128, 3,139 followers. [PUBLISHED — FxTwitter API]
- Post text: "The Burglar Who Only Moved Furniture" — the title is the whole caption; there is no extra text, no hashtags. [PUBLISHED]
- Posted 2026-12-03 07:55 UTC, three minutes after the companion post studied alongside this one (the ancient jar story, status 2128396856321519827). [PUBLISHED]
- Numbers at fetch time: 144,442 views, 826 likes, 214 bookmarks, 47 retweets, 1 reply, 2 quotes. Bookmarks are about a quarter of likes — a high save rate for a one-minute cartoon. [PUBLISHED]
- Video: 58.42 seconds, 1080×1920 vertical, H.264 + AAC. [MEASURED — ffprobe]
- Artifact md5: `2311621de9945c9bed73d96db596a612`. [MEASURED]
- Speech: one narrator, 240 words in 58.4 seconds = about 246 words per minute, wall to wall with almost no pauses. 18 ASR segments, no gaps longer than a breath. [MEASURED — Checkpoint-B ASR, distil-large-v3, single pass]

## What the video is

A 2D cartoon with round-headed stick-figure characters and flat coloured backgrounds. One narrator tells the whole story in the past tense. There is no acted dialogue; the two lines other characters "say" (the police officer's question) are spoken by the narrator as quotes. Big word-by-word captions are burned into the picture, one or two words at a time, in sync with the narration.

## The premise, and how fast it is priced

The first sentence is the whole premise, stated in the first five seconds: "A man snuck into a family's house every night and moved every single thing one inch to the left." No law is announced and no magic is involved — the strangeness is the smallness of the crime. The price is not named until the end, and it turns out the whole story was a negotiation: the family sells the house for half what they paid, the buyer is the burglar, and he had sold them that house a year earlier and kept one key. "All it took was a month of sliding furniture to buy it back at half the price." So the premise is stated at second 5 and priced at second 51 — the price is the twist, and it re-reads everything before it: he was never haunting them, he was wearing them down on purpose.

## Beat by beat

1. **0–5s — the crime, complete.** The burglar (black outfit, keys in hand) is shown at the window at night. The premise is fully stated before anything else happens.
2. **5–14s — nobody believes it.** First night: no one notices, "because who measures their couch?" By the end of the week the fridge is blocking the back door and the dad thinks he is losing his mind.
3. **14–23s — help refuses to help.** They call the police. The officer looks at the couch and laughs: "So someone broke in to move your furniture an inch?" He laughs all the way back to his car. This beat matters: the obvious rescue is removed early, so the family has to live with it.
4. **23–31s — locks fail.** They lock every door and window; every morning things have still crept further, until the bed is pressed against the wall.
5. **31–39s — the witness and the stakeout.** The daughter hears something sliding across the floor at 3 a.m. The dad camps on the couch with a baseball bat.
6. **39–43s — the best single gag.** He wakes up and the couch has moved one inch to the left — with him still on it. The guard was carried by the thing he was guarding.
7. **43–51s — surrender.** By the end of the month the couch is halfway across the living room. The family sells the house for half what they paid. The buyer is him.
8. **51–58s — the re-read.** He sold them the house a year earlier and kept a key. A month of sliding furniture bought it back at half price. The story ends on the arithmetic.

## What carries the score

There is no number on screen and no counter. The score is the furniture's position in the room, and it only moves one way. The couch is the main marker: normal place → one inch left → halfway across the living room. The fridge blocking the back door and the bed pressed against the wall are the same score read on other objects. Time is the second scale, spoken in plain words: first night, end of the week, end of the month. A viewer can tell how bad things are from any single frame — a couch in the middle of a room needs no explanation. The money score arrives once, at the end: half price.

## Things worth copying

1. **Make the crime absurdly small and let time do the damage.** One inch a night is nothing; thirty nights is a ruined life. A tiny repeated harm, shown compounding, is scarier and funnier than one big attack.
2. **Remove the rescue early.** The police officer laughs and leaves at the quarter mark. Once the audience knows no authority will fix it, every later beat has weight.
3. **Hide the motive until the last seconds, then price it.** The burglar's reason is never hinted at. When it lands — he wanted the house back, cheap — every earlier scene changes meaning at once, and the price (half) is a single plain number.
4. **Let the set carry the score.** No counters, no captions with numbers. The room itself shows progress: if the furniture has moved, things have got worse. Any frame tells you where you are in the story.
5. **One narrator, no acted scenes.** At ~246 wpm a single voice can carry a full plot with a twist in under a minute, as long as every sentence moves something — here, literally.

## Caption check and flags

- The burned-in captions match the ASR transcript at every sampled frame (checked against the frame grid: "and goes," at ~16s, "still on" at ~41s, "a year" at ~52s, "half" at ~56s all line up with the transcript). [MEASURED]
- Flag, not fixed: the transcript ends with a two-word segment "Thank you." squeezed into 0.08 seconds at 58.32s. That is too fast to be real speech at that length; it is most likely an ASR hallucination over the outro music or a cut-off sound. The story's real last line is "…to buy it back at half the price." [MEASURED]
- Flag: the officer's line as transcribed — "So someone broke in to move your furniture an inch?" — is the narrator quoting him; there is no second voice in the audio. [MEASURED]

## Honest scope note

Everything above comes from the FxTwitter metadata, one ffprobe pass, one Checkpoint-B ASR pass, and a frame grid at one frame per five seconds. I did not verify who made the cartoon, whether the account posts original work or reposts, or whether the story is based on a real event — nothing in the post says. Fine visual detail between grid frames (exact furniture positions in every shot) was not checked frame by frame. The claim that the two posts form a batch is based only on their posting times, three minutes apart, and their shared format. [INFERRED]
