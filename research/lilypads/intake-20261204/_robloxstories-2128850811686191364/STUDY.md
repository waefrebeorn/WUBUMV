# Study — _RobloxStories, "We Sleep On Ten Thousand Mattresses 🛏️🫛" (status 2128850811686191364)

**What it is:** a two-minute Roblox-style animated story, told entirely in first-person narration, that takes the Princess and the Pea fairy tale and turns it upside down and scales it up: instead of one sensitive princess feeling one pea under a pile of mattresses, a whole town has not slept properly in 300 years because a pea is hidden somewhere under the 10,000 mattresses their town stands on. The post text is the title: "We Sleep On Ten Thousand Mattresses 🛏️🫛" [PUBLISHED].

**Source:** https://x.com/_robloxstories/status/2128850811686191364 — posted by @_RobloxStories ("Roblox Stories", 4,886 followers) on Fri Dec 04, 2026, 13:56:00 UTC [PUBLISHED].

## The numbers

- Views: 55,143 / likes: 943 / bookmarks: 294 / retweets: 42 / replies: 1 / quotes: 2 [PUBLISHED, via FxTwitter at study time]. The post was only about two and a half hours old when these were read, so treat them as an early snapshot. Likes run at about 1.7% of views.
- Duration: 120.51 s [MEASURED]. Size: 576×1024 vertical [MEASURED]. File: 17,620,909 bytes, md5 `3b7f77439b00d1d96043630f0347cea7` [MEASURED].

## What happens

1. **The setup, in two lines.** "In this town, we sleep on 10,000 mattresses, because somewhere under them, there's a pea. And nobody has slept well in 300 years." The narrator, a kid named Eli, introduces the town: the bus driver is asleep at the wheel, the whole town (houses, shops, a school) stands on top of the mattress stack and wobbles.
2. **The price.** The mayor is so tired he has promised his whole fortune to whoever finds the pea. He fell asleep during that speech — standing up (the film shows him asleep on his feet, Z's floating, at the exact moment the caption says "standing").
3. **The method, explained as a routine.** "You pull out a mattress, you look under it, no pea. You push it back in. Slowly. There's a town on top." The rich live at the very top and say they feel the pea the most, and are proud of it. Eli lives at the bottom, on mattress number one, with the whole town on top of him.
4. **The cast of sleepers.** Eli's neighbour feels nothing and sleeps ten hours a night, and everybody hates him for it. Grandma says in her day there were only 9,000 mattresses and nobody complained. Eli has a frog, Bartholomew the Third, who sleeps with his eyes open, so nobody can tell.
5. **The big search.** Last winter the town pulled the mattresses out all at once — the tower leaned, the school slid into the bakery, nobody woke up. They checked 9,999 mattresses: nothing. Under the last one, Eli's own: nothing. "No pea. Just my socks."
6. **The twist.** Eli goes outside and lies down on the hill behind his house — the hill the whole tower stands on. "It was hard and smooth and round and green. It wasn't under a mattress. It was under all of them." The pea had been growing for 300 years and the town was built on top of it.
7. **The payoffs.** The mayor kept his promise (he was asleep when he signed), so Eli is now the richest kid in town. "And the pea? We made soup. It took four years." Now everybody sleeps like a baby — except the neighbour, who says something is missing. The film ends on that last word, zooming into the mattress stack.

## How the speech works

- 388 words in 58 segments, about 193 words per minute [MEASURED, Checkpoint-B ASR]. All of it is one narrator's voice — Eli telling his own story. No character dialogue at all; the pictures act out whatever the narration says.
- The narration barely pauses: speech runs from 0 s to about 119 s of the 120.5 s file, in short plain sentences, most of them under ten words. Almost every sentence is also a picture change.
- Burned-in captions are one word at a time, in yellow, low on the frame. Cross-checked against ASR word timings at seven sampled points ("thousand" ~2 s, "bus" ~10 s, "standing" ~27 s, "they" ~37 s, "house" ~92 s, "made" ~112 s, "missing" ~120 s) — every one matches the spoken word at about that moment, so a muted viewer gets the whole story.
- **Flags, not fixed:** the recogniser writes "pee" where the story plainly means "pea" through most of the film, then switches to "pea" near the end ("That pea had been growing for 300 years", "And the pea?"). It is one spoken word throughout — the post text's 🫛 emoji and the ending settle which one — but the transcript in asr_B.json keeps both spellings as they came out. Two sentence breaks in the transcript fall exactly at the seams where the audio was cut into pieces for the recogniser (at ~40 s and ~80 s); the frog's name spans one of those seams ("Bartholomew the..." / "Third, he sleeps with his eyes open") and reads as Bartholomew the Third. The ASR itself had to be run in five chunks (one 40 s piece, then four 20 s pieces) because full-file runs were killed for memory on this machine; the merged asr_B.json carries the chunk offsets.

## What this one does that is new or notable

- **A famous fairy tale, inverted and scaled.** The original story is about one person sensitive enough to feel a pea through twenty mattresses. Here a whole town is kept awake by one pea under ten thousand, and the twist grows out of the original's own logic: a pea left under a town for 300 years would not stay pea-sized. The ending re-reads the first picture — the green hill the tower stands on was in the opening shot all along.
- **The premise and the price land in the first three lines.** Ten thousand mattresses, a pea somewhere under them, 300 years of bad sleep, and a mayor's fortune for whoever finds it. Everything after that is the search.
- **The score is a count running down.** 10,000 mattresses, 9,999 checked, one left. The count is never shown as a graphic — it is carried by the narration and by the tower itself, which is in frame constantly as a striped stack you can read at a glance.
- **Class is drawn as height, and the plot follows the stack order.** The rich at the top claim to feel the pea most and are proud of it; the narrator sleeps at the very bottom under everyone. The person who solves it is the one at the bottom, and he solves it by leaving the stack entirely and lying on the ground.
- **The good sleeper is the villain-shaped character.** The neighbour who feels nothing and sleeps ten hours is hated by the whole town for it — and he gets the last line ("He says something is missing"), so the film ends by reopening its own joke instead of closing warm. The problem being removed leaves a hole shaped like the problem.
- **The maker sells the method in the middle of the story.** At about 40 seconds, right after a "By the way...", the narrator says: "If you want to make videos like this, check my profile." A recruitment line for the channel, planted as an aside inside the fiction, a third of the way in rather than at the end.
- **Deadpan numbers as jokes.** 300 years, 9,000 mattresses in grandma's day, ten hours of sleep, soup that took four years to make. The numbers are the punchlines, delivered flat.

## Maker or reposter?

No watermark, logo, channel name, or end card appears in any sampled frame, and the film ends on its last narration word with no credits [MEASURED from the frame grid and check frames]. The mid-story line sending viewers to "my profile" for how to make videos like this is the voice of the maker, not a reposter. Honest answer: the posting account is most likely the maker [INFERRED]; nothing in the file proves it either way.

## Honest limits

- The plot above is read from the frame grid (one frame every 5 s) plus the ASR transcript; short visual gags between sampled frames can be missed.
- View and engagement counts are a snapshot from about two and a half hours after posting, 2026-12-04 — this post was still new, so the numbers say little about its final reach.
- Whether this story is one episode of a running series on the account was not checked in this study.
