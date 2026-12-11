# Study — @ShahzaibAzhar08 (TrendPlay), post 2125796901941616710

## What this post is

A bare video post with no caption at all — the post text is empty apart from the media link itself [PUBLISHED]. It was posted Thu Nov 26, 2026 at 03:40:51 UTC [PUBLISHED], nine seconds before a second, unrelated AI animal video from the same account (studied separately). The account is "TrendPlay" (@ShahzaibAzhar08), 12,955 followers, whose bio promises sports, breaking news and daily memes, and which has posted about 1,100 media items [PUBLISHED]. Nothing in the account's stated business explains this video; it is an aggregation account dropping AI animal serial content into its feed.

The video itself is a wordless, photorealistic-CGI fairy tale: a small orange cat in a white T-shirt and blue shorts plants a seed that grows into a tree tall enough to climb above the clouds — the beanstalk story, told with animals and almost no speech.

## The numbers

Counts as returned by the FxTwitter API [PUBLISHED]; rates computed from them [MEASURED]:

- Views: 17,042 (about 1.3× the account's follower count)
- Likes: 206 — 1.21% of views
- Bookmarks: 20 — 0.12% of views; 9.7% of likes
- Retweets: 19 — 0.11% of views
- Replies: 1; Quotes: 1

The like rate is the interesting figure: the companion post nine seconds later pulled 8.6× the views but a like rate about a third of this one. This post travelled less and landed better with the people who saw it.

## The artifact

video.mp4 as downloaded from X's 720×1280 variant [MEASURED]: 75.30 s, 720×1280 vertical, ~30 fps, H.264 video + AAC audio, 11,801,232 bytes, md5 `97372b743a9fcad3c07e22ddb22111fe`.

Flag: the download command ran twice during this study session and X served a different encode the second time (different size and md5). Every measurement below comes from the file now on disk, with the md5 above.

## Shots

The shot detector (shot_grid.py) reported 20 shots, average shot length 3.76 s, median 3.5 s, first cut at 9.63 s [MEASURED]. I checked this against frames instead of trusting it:

- The cut at 9.63 s is real: the frame just before it is an aerial view of the cat flying over the beach; just after it, a close view of the masked gorilla with the cat small in the sky behind.
- Every mid-shot frame on the contact grid shows a genuinely different setup — beach, hut interior, jungle floor, treetop — so the count is in the right territory.
- One detector boundary is disproven: it splits the plant-growing scene with a 0.63 s "shot" at 44.67–45.30 s, but frames at 45.0 s and 45.15 s show one continuous shot of the cat behind the growing stem. The detector fired on the fast growth motion, not a cut.

Corrected frame-based estimate: **19 shots, average shot length about 4.0 s** [MEASURED]. The opening shot is unusually long — 9.6 s of beach scene before the first cut — and the cutting settles into roughly 2.5–4 s shots after that.

## Speech

ASR was run with Checkpoint B (distil-large-v3, vad_filter on) in two chunks (0–38 s and 38 s to the end, fresh processes, merged with a +38 s offset) because full-file passes have been OOM-killed under load; the merged result is in asr_B.json in this folder.

Result [MEASURED]: exactly **one segment, three words, in the whole 75 seconds** — "You know what?" at 3.25–3.97 s, inside the opening beach shot. Speech time 0.72 s, speech share 1.0%. Everything else on the track is music and sound effects as far as the recogniser can tell. A words-per-minute figure over speech time would come out at 250, but that is arithmetic on a single three-word burst, not a speaking pace, so it should not be quoted as one. The one segment's confidence values (no_speech_prob 0.124, avg_logprob −0.986) are recorded in the JSON; with a single segment there is nothing to compare them against, and per-segment confidence from this setup is unreliable in general.

## What happens in the video

From the sampled frames, in order [MEASURED]: on a beach, a gorilla wearing a white skull mask creeps up behind a donkey while the small orange cat sits by a campfire grilling fish. The cat ends up launched into the air and flies over the ocean. He crashes through the roof of a wooden hut where a white tiger in a T-shirt and gold chain is lying in bed; the tiger picks him up, and the cat flies on out of the hut. In the jungle he finds a small golden chest, digs, and plants something in the soil. A sprout comes up and grows into an enormous tree. The cat climbs the trunk, past the canopy, and reaches a flat stump at the top above a sea of clouds. There he plants a flag — red, black, green and white, the Palestinian colours — and white angel statues appear around the stump and gather close around him for the final shot.

No emotion is read into any of this; the frames show actions and objects, and that is all that is claimed here.

## Maker or reposter

Reposter, almost certainly [INFERRED]. The evidence: the posting account is a sports/news/memes aggregator whose bio has nothing to do with this content [PUBLISHED]; it posted this video and a second, stylistically unrelated AI animal video nine seconds apart [PUBLISHED]; and the account carries about 1,100 media posts [PUBLISHED]. Unlike the companion post, this video shows no watermark in the sampled frames [MEASURED], so the original maker cannot be named from the post itself — that is an open flag, not a detail to guess at.

## Flags kept

- Download served in two different encodes during the session; measurements are from the on-disk file (md5 above).
- Detector's 20-shot count includes one disproven boundary; corrected estimate is 19 shots.
- Original maker unknown — no watermark, no credit, no caption.
- The flag in the finale is described by its visible colours only; why it is there is not stated anywhere in the post.

## What is worth stealing

The whole 75-second story runs on one spoken line and one growing object. A seed is planted at the story's lowest point — the cat has been thrown out of the sky twice — and the tree that grows out of it changes the scale of every scene after it appears: sprout, jungle giant, climb, a world above the clouds. No dialogue explains any of it; each new height is its own reward shot. A nearly wordless story can hold a full minute-plus if one visible thing keeps growing and the character keeps climbing it.
