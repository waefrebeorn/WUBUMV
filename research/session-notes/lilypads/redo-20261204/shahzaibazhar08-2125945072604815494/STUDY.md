# Study — @ShahzaibAzhar08, captionless cat-and-tiger vs. wolf cartoon (status 2125945072604815494)

## What the post is

A captionless repost of a 30-second AI-generated cartoon: a fat orange cat and his tiger friend are attacked by a wolf, fight it off, and end up playing in the river with it. The post has no text at all — the tweet body is only the media link [PUBLISHED]. Posted Thu Nov 26, 2026, 13:29:38 UTC [PUBLISHED], 2 minutes 55 seconds after the companion post studied alongside it (status 2125944341919371354).

- Author: @ShahzaibAzhar08, display name "TrendPlay", 12,968 followers at capture [PUBLISHED] — an aggregator account (sports/news/memes bio), not the maker.
- Numbers [PUBLISHED]: 3,789 views; 28 likes; 6 bookmarks; 3 retweets; 0 replies; 0 quotes.
- Rates [MEASURED from the counts]: likes/views 0.74%; bookmarks/views 0.158%; bookmarks are 21.4% of likes; retweets/views 0.079%.
- Posted three minutes after its companion, it got about one-ninth of the companion's views (3,789 vs. 32,144) — and both posts sit far below the account's follower count in engagement quality: a slightly better like rate than the companion (0.74% vs. 0.56%) on a much smaller audience. Zero replies and zero quotes again: no conversation.

## The artifact

- video.mp4: 30.51 s, **716×1274** vertical, 30 fps, H.264 + AAC, 7,911,971 bytes, md5 `4c1fb319deecc82ae3f7850a8c8c0f0f` [MEASURED].
- The odd frame size is worth flagging: 716×1274 is not a standard export size (the companion post is a clean 720×1280), which suggests this file was slightly cropped or re-encoded somewhere along the repost chain [INFERRED].
- No creator watermark was found in the sampled frames (checked full frames at 3 s, 12.5 s, 21 s, 29.5 s) [MEASURED]. The companion post carries an "@audontqahgo" watermark; its absence here is a flag, not proof of anything — it may sit in frames not sampled, or this episode of the series may simply be unmarked.

## What happens in the video, beat by beat

Glossy 3D cartoon style, same design family as the companion post [INFERRED — same series]: a very fat orange tabby cat, here wearing a floral bucket hat, with plaster/bandage marks on his body, and a fat tiger in blue floral swim shorts. A grey wolf is the third character.

1. **The nap (0–5.1 s).** Tiger and cat sleep leaning against a big tree by a forest lake. A wolf creeps up behind the tree; the tiger wakes and knocks the wolf flat (dust burst, wolf on the ground).
2. **The chase (5.1–10.1 s).** The tiger runs with the cat riding on his head while the wolf chases them along the shore. They stop; the tiger sits down and the cat clambers up to stand behind his shoulders.
3. **The dandelion (10.1–15.2 s).** Face to face with the wolf, the cat — riding on the tiger — holds a fluffy white dandelion head up to the wolf's nose. The wolf's cheeks puff out. A scuffle follows in close-up (the wolf lunges, gets flipped through the air) and the wolf ends up lying knocked out on the ground while the tiger walks away in the background.
4. **Into the river (15.2–20.3 s).** The pair run along the shore and leap — a long dive through the air — into the river with a big splash. They surface in the water, the cat giving a thumbs-up.
5. **Everyone in the water (20.3–30.5 s).** The tiger lifts the cat overhead in the water while the wolf swims up and joins them — the fight is simply over. A crocodile surfaces behind the group and lunges up out of the water, played as a scare gag. Brief cutaway: a squirrel climbs a tree and floats down on a leaf parachute. Final shot: the cat and tiger hug and wave in the water, the crocodile calm in the background.

The whole plot is: threat appears → chase → one silly weapon (a dandelion) settles it → everybody swims. The wolf is never punished beyond the scuffle; it joins the swim, which is the joke's payoff.

## Shots — detector numbers are not usable as-is

- Detector (shot_grid.py): 7 shots, average shot length 4.35 s, first cut at 5.07 s, with suspiciously uniform boundaries at 5.07 / 10.13 / 15.20 / 20.27 / 25.33 s [MEASURED].
- Verification against sampled frames and an independent ffmpeg scene-score pass: the first cut (5.07 s) is real, and several of the detector's boundaries land near real cuts, but it **missed at least four real cuts** — at ~6.9 s (chase angle change), ~14.0 s (confrontation → wolf thrown), ~18.1 s (the river splash), and ~26.9 s (the squirrel cutaway, which the detector folded into the crocodile shot). Its final "shot" (30.33–30.47 s, 0.13 s) is a tail artifact, not a shot.
- **Verified count: 11 shots**, average shot length ≈ 2.8 s — roughly twice the cutting pace the detector reported. The uniform 5.07 s spacing was the giveaway: the tool caught only the strongest boundaries and spaced the rest evenly.

## Speech

One ASR pass (asr_B.json, written directly into this folder). There is **no intelligible speech** in the video [MEASURED]: the single returned segment (7.76–18.40 s) is a string of hyphenated letters ("CH-C-C-C-T-C-R-N-I-C-T-C-R-N-N-I-…") — the model trying to transcribe a repeating sound in the music track, not words. The tool logs speech_time_s 10.64 s (34.9% share) for that segment, but it is a sound loop, so no word count and no words-per-minute figure apply. No burned-in subtitles appear in any sampled frame. The story is told entirely in pictures, over music and effects.

## Why it works / doesn't

- It works because the plot is three clear beats anyone can follow with the sound off: nap interrupted, chase, silly weapon, swim together. The dandelion is a good gag choice — the weakest possible weapon beats the wolf, and the wolf joining the swim lands the turn from fight to friendship without a word of dialogue.
- The recurring designs (fat cat in a hat, tiger in swim shorts, bandage marks on the cat) carry the series identity; a viewer who has seen one episode recognises the cast instantly [INFERRED].
- It doesn't build anything new: no prop is reused cleverly, the crocodile and squirrel are one-off garnish, and the ending is the standard "everyone friends in the water" tableau. Compared with its companion post it is simpler, shorter — and reached far fewer people, though its like rate was a little higher.

## Flags kept

- Detector shot count (7) is wrong; verified count is 11. The ~6.9 s and ~14.0 s boundaries rest on scene-score spikes plus framing changes and are the least certain of the eleven.
- No watermark found in sampled frames, unlike the companion post; unresolved whether the full frame set is unmarked.
- Non-standard 716×1274 frame size suggests cropping/re-encoding in the repost chain.
- Poster is an aggregator; the maker is not identified anywhere in this post.
