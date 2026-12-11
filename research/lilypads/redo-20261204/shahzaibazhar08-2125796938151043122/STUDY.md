# Study — @ShahzaibAzhar08 (TrendPlay), post 2125796938151043122

## What this post is

A bare video post with no caption — the post text is empty apart from the media link itself [PUBLISHED]. Posted Thu Nov 26, 2026 at 03:41:00 UTC [PUBLISHED], nine seconds after a companion AI animal video from the same account (studied separately). The account is "TrendPlay" (@ShahzaibAzhar08), 12,955 followers, a sports/breaking-news/memes aggregator with about 1,100 media posts [PUBLISHED].

The video is a 3D-cartoon crime story about a fat orange tabby cat in floral shorts who steals a rhinoceros's horn, sells it to a gorilla, and then points the victim at the buyer. A watermark reading "Orange Cat Philosophy" sits in the frames throughout [MEASURED], and some frames carry a small "AI生成" ("AI-generated") mark in the top corner [MEASURED] — the video comes from a named series made elsewhere, not from this account.

## The numbers

Counts as returned by the FxTwitter API [PUBLISHED]; rates computed from them [MEASURED]:

- Views: 146,604 (about 11.3× the account's follower count)
- Likes: 477 — 0.33% of views
- Bookmarks: 63 — 0.04% of views; 13.2% of likes
- Retweets: 15 — 0.01% of views
- Replies: 0; Quotes: 1

Against the companion post nine seconds earlier: this one got 8.6× the views but a like rate about a third as high (0.33% vs 1.21%), and a bookmark rate about a third as high too. It spread much further and pleased a smaller share of the people it reached.

## The artifact

video.mp4 as downloaded from X's 720×1280 variant [MEASURED]: 74.72 s, 720×1280 vertical, 25 fps, H.264 video + AAC audio, 15,142,462 bytes, md5 `cc8f143a5dcea44eb72162196db46def`.

Flag: the download command ran twice during this study session and X served a different encode the second time (the first copy was 30 fps and a different size). Every measurement below comes from the file now on disk, with the md5 above.

## Shots — detector failed; frame-based estimate used

The shot detector (shot_grid.py) reported **2 shots** for this video, with the first cut at 65.64 s [MEASURED]. That is flatly disproven by the frames: the detector's own contact grid already shows at least five different setups inside the stretch it calls one shot. Sampling the video every 2.5 s (19 frames, sheet saved in this folder) shows about 18 distinct setups, including: the cat sawing the horn off the sleeping rhino; the cat rowing a boat wearing the horn as a hat; the cat on a ladder welding the horn onto the gorilla's head; the two standing in a driveway; a briefcase changing hands; the hornless rhino waking; the rhino charging; the cat watching through binoculars; the cat running; the rhino being pointed at the gorilla; the cat handing the rhino a banana; the rhino smashing into a house; an indoor confrontation; the pair watching a big screen; a leopard police officer at a desk and then on the phone; and a final standoff with several leopard officers aiming guns.

Frame-based estimate [MEASURED]: **roughly 18 shots over 74.7 s, average shot length about 4 s**, with the first clear cut only a few seconds in (the horn-sawing opening gives way to the boat scene early). The detector's 2-shot figure is recorded here only as a failure: it missed nearly every cut, probably because the scenes share the same bright jungle palette and character designs. Do not use the shots.json numbers for this post.

## Speech — ASR mostly failed; the subtitles are the evidence

ASR was run with Checkpoint B (distil-large-v3, vad_filter on) in two chunks (0–38 s and 38 s to the end, fresh processes, merged with a +38 s offset); the merged result is in asr_B.json in this folder.

What ASR returned [MEASURED]: three segments, nine words total.

- 12.60–13.68 s: "Wabi-wobble." — kept verbatim; this reads as the recogniser failing on a sound or a voice it could not parse, not as real words.
- 13.86–15.58 s: "Thank you very much." — this one matches the burned-in subtitle on screen at the same moment, so it is genuine dialogue.
- 38.00–65.33 s: "Shishish, shh, shh, sh-h-h-h-h-h-h-h-h-h-h-bby-waw-wop." — a single 27.3 s segment of transcribed hushing and music noise. It is an ASR artifact, not speech, but it inflates the raw speech-time figure to 30.13 s (40.3% share). Genuine detected speech is only about 2.8 s (about 3.7%).

Worse, at least four lines that are visibly printed as subtitles in the frames were not detected at all: "Who touched my rhinoceros horn?" (about 20 s), "The gorilla took your rhinoceros horn." (about 33 s), "Why did you take my rhinoceros horn?" (about 50 s), and "Don't be afraid, I'm here!" (about 65 s) [MEASURED from frames]. So the real dialogue is a series of short English lines, one per story beat, and the ASR word count of nine is a floor, not a measure. No words-per-minute figure is worth computing from this. Confidence note: the two chunk-1 segments carry identical no_speech_prob (0.1176) and avg_logprob (−0.481) values — the known repeat artifact of this setup; the values are recorded in the JSON and not relied on.

## What happens in the video

From the sampled frames and the visible subtitles, in order [MEASURED]: the cat saws the horn off a sleeping white rhino with a large knife. He rows away in a boat wearing the horn strapped to his head like a hat. On a ladder, he welds the horn onto a gorilla's head — the gorilla wears a white jacket, gold chain and pink shorts — and receives a briefcase from him ("Thank you very much"). The rhino wakes without his horn ("Who touched my rhinoceros horn?") and charges around looking for the thief. The cat watches through binoculars, runs, and then tells the rhino: "The gorilla took your rhinoceros horn." The cat hands the rhino a banana; the rhino storms a large house and smashes through the front. Inside, the horned gorilla faces him ("Why did you take my rhinoceros horn?"). The pair end up watching a big screen showing the cat together with the gorilla. A leopard police officer takes a phone call ("Don't be afraid, I'm here!"). In the final frames, leopard officers with guns surround the cat, who stands with his knife raised over the seated rhino.

No emotion is read into any of this; the frames show actions, objects and printed lines, and that is all that is claimed here.

## Maker or reposter

Reposter [INFERRED, on direct evidence]. The "Orange Cat Philosophy" watermark in the frames names the series the video belongs to [MEASURED]; the "AI生成" mark points to a Chinese AI-video platform as an earlier home [MEASURED]; and the posting account is a sports-and-memes aggregator whose bio has nothing to do with the content [PUBLISHED]. The maker is the "Orange Cat Philosophy" production, whatever channel that is — the post itself gives no link or credit beyond the watermark.

## Flags kept

- Shot detector failed completely (2 shots claimed, about 18 actual); its numbers for this post are unusable.
- ASR under-detected the dialogue badly: four subtitled lines missed, one 27 s noise segment counted as speech. ASR figures here are a floor only.
- Download served in two different encodes during the session; measurements are from the on-disk file (md5 above).
- The two identical confidence values across chunk-1 segments are the known repeat artifact.
- "Wabi-wobble." is kept verbatim as an ASR artifact, not corrected into a guess.

## What is worth stealing

The plot is a clean frame-up that a child could follow, and every story beat is exactly one short subtitled line: the theft is shown, not explained; the sale is one "Thank you very much"; the lie that moves the plot — "The gorilla took your rhinoceros horn" — is a single sentence spoken by the real thief to the victim, and everything after it is consequences. The cat never fights anyone himself; he moves the horn, takes the money, and aims the rhino like a weapon. One prop, one lie, one line per beat — that economy is the craft move.
