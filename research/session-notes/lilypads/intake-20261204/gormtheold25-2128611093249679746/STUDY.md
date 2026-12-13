# Study: GORMTHEOLD25 — "Trump in the Backrooms (A.I. Video)"

Post: https://x.com/gormtheold25/status/2128611093249679746
Folder: gormtheold25-2128611093249679746

## The post and the artifact

- Author: @GORMTHEOLD25 ("Gorm the Old"); the same name is watermarked in the top-right corner of every sampled frame [PUBLISHED / MEASURED]
- Post text is only the title: "Trump in the Backrooms (A.I. Video)" [PUBLISHED]
- Views: 481,776 · Likes: 10,801 · Bookmarks: 4,207 [PUBLISHED, FxTwitter API, 2026-12-04]
- Video file: 88.96 s, 1344×768 (landscape), H.264 + AAC [MEASURED, ffprobe]
- Artifact md5: `471fff79af78c941d0a18816cb236577` [MEASURED]
- Speech: 170 words, ≈115 words per minute across the whole runtime (Checkpoint-B / distil-large-v3, asr_B.json) [MEASURED]. The pace is slow because the lines are short, separated by silent wandering shots; inside each line the delivery is brisk.

## What the video is

A famous political figure with a very recognisable way of speaking is dropped into the Backrooms — the endless yellow office rooms from internet horror lore — and narrates his own trapping as a grievance speech. The whole video is one voice: a Trump-style monologue ("I have been treated so bad. The Democrats put me in these rooms... they are the worst rooms you've ever seen. They're in the back. They're in the very far back"). The comedy is that the speech style never changes even though the speaker is lost in a monster-filled maze: he reviews the Backrooms like a bad property deal.

The premise is stated and priced in the first 7 seconds [MEASURED]: the title names it before the video starts, and by 0:07 the narrator has said who trapped him (the Democrats) and what it cost him (he has been "treated so bad"). There is no separate setup scene.

## Beat by beat

Timings from the ASR segments and the 5-second frame grid [MEASURED]:

- 0–17 s — The yellow rooms. Close-up of the narrator complaining to camera, then shots of him walking the yellow maze. He does not know where the exit is. Premise, blame, and problem all land here.
- 17–26 s — The rooms change. An orange-red room, a tiled corridor, then the pool area (white tiles, a red spiral slide). "I was sure I saw an exit by the pool, but every time I go back there, it's different somehow." The place breaking its own rules is the only "plot mechanic," and it is stated in one line.
- 30–52 s — A second character. "JD is here, but something's very wrong with him." JD is seen sitting alone in a waiting room, then near small hurdles in a carpeted room. He runs away whenever seen and is heard yelling in the distance — "things like 2005 and Nintendo DS." The narrator, deadpan: "Why would he yell that?" This is the longest single stretch and the main running joke: the sidekick is present but broken, and his nonsense yells are period jokes (2005, Nintendo DS).
- 53–75 s — The creature. In a long white corridor the narrator introduces "this creature I see now and then. Gavin Slender Man." A suited man is seen through a small window in a wall, standing in a sunny field outside; he crouches and climbs in through the window. Then a very tall, thin suited figure stalks a wood-panelled hallway, bent over, arms hanging. "He's very thin, but that's just about the only thing he has going for [him]." The monster is a second political caricature drawn as a horror creature, and the insult stays in the same speech style as everything else.
- 75–89 s — The escape, told not shown. The scene jumps to the Windows XP meadow: green hill, blue sky, even desktop icons floating in the sky. Both characters stand in the field. "We defeated Gavin Slenderman and found our way out. I don't know what this place is, but I feel safe here." The defeat of the monster is never shown — it is announced in past tense over the happy ending.
- End card — "Thanks for watching! Use my custom tools! Studio.gormtheold.net — Learn my process! University.gormtheold.net." The video is also an advert for the maker's own tools and teaching site [MEASURED, frame at ~85 s].

## What carries the score

There is no counter or number [MEASURED]. Progress is carried by the rooms: each new area (yellow maze → orange room → pool → waiting room → conference room → white corridor → panelled hallway → open meadow) is one step deeper in, and the last one is the way out. A viewer always knows roughly "how far in" the story is by how strange the current room is. The cast also grows one at a time — narrator alone, then JD, then the creature — so the story's size is readable from who is on screen.

## Captions vs. speech — cross-check

Burned-in captions run along the bottom of nearly every frame and match the Checkpoint-B transcript closely at every sampled point [MEASURED]. Three small mismatches, flagged, not fixed:

1. ASR merges one late line as "found our way to / out" — the caption reads "found our way out." The caption is right; the recogniser split the phrase oddly.
2. ASR's segment ending at 74.16 s drops the last word: "the only thing he has going for." The caption in the frame reads "...the only thing he has going for him-". One word lost by ASR.
3. Around 45 s one caption is styled like a chat message — "JD: 2005!!!" — presenting JD's distant yelling as a quoted message rather than narration. Same words as ASR, different presentation.

No other garbles found. The captions appear in short phrases, so any single frame shows only part of a sentence; that is a caption style, not an error.

## Things worth copying

1. Put a voice the audience already knows into a place it does not belong, and never let the voice change. The whole joke is the collision: a rally speech delivered about a haunted maze, in the same words he would use about a building.
2. State the premise, the villain, and the grievance inside the first ten seconds, in character. There is no neutral introduction.
3. Add one character at a time and give each a single running trait: JD only runs away and yells nonsense from far off; the creature is only thin and stalking. Each can be understood from one shot.
4. Let the setting do the plotting. A new room every 10–15 seconds is the episode structure; the narrator just reacts to each one.
5. Skip the climax and report it afterwards. "We defeated Gavin Slenderman" is funnier and cheaper than staging the fight, and it keeps the deadpan tone unbroken.
6. End with the ask. The end card converts a comedy clip into traffic for the maker's tools and course site, and the watermark keeps his name on every frame if the clip is reposted.

## Claim classes

- [PUBLISHED] Title, author, and view/like/bookmark counts, from the post via the FxTwitter API.
- [MEASURED] File duration, dimensions, md5, word count and rate, segment timings, caption comparisons, watermark and end-card text, all from the downloaded file, frame grid, and asr_B.json.
- [INFERRED] That the voice is an AI imitation of a real person's voice and the figures are AI-generated caricatures — the post labels the video "(A.I. Video)" but does not say which parts were made how; the identification of the two caricatures rests on the captions naming "JD" and "Gavin Slender Man" and on the narrator's speech style.

## Scope note — what I could not verify

- I cannot verify how the video was made (which tools, whether the voice is AI-generated or an impersonator). The post only says "A.I. Video."
- The end card advertises the maker's own studio and university sites; I did not visit them or check any claims made there.
- Frame sampling was one frame every 5 seconds; short shots between samples (under ~5 s) may be missing from the beat list.
- The caption cross-check covers the frames in the grid, not every caption line in the video.
