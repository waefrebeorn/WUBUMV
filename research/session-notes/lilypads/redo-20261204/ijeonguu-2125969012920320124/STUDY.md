# STUDY — @iJeonguu, "😭😭" (broccoli character compilation)

Post: https://x.com/ijeonguu/status/2125969012920320124
Posted: Thu Nov 26, 2026, 15:04:45 UTC [PUBLISHED, fx.json]
Post text: "😭😭" — two crying-laughing emojis, nothing else [PUBLISHED]
Account: @iJeonguu, 13,659 followers [PUBLISHED]

## The artifact

- video.mp4: 82.66 s, 720×1280 vertical, ~31 fps average (container rate 45/1), 13.7 MB
- md5: `a4d0d0544fbf61381613dd25b3af887b` [MEASURED]
- Polished 3D AI animation. Two recurring characters: a skinny green broccoli-headed skeleton figure in torn jeans, and a short round orange-headed figure. No watermark visible in any sampled frame [MEASURED, grid_shots.jpg].

## The numbers

- Views: 13,468,456 — about 986× the account's follower count [PUBLISHED / computed]
- Likes: 33,041 → 0.245% of views
- Bookmarks: 6,839 → 0.051% of views; 20.7% of likes
- Retweets: 834 → 0.006% of views
- Replies: 68; Quotes: 69

What this means: the video travelled enormously far past the account's own audience, but the approval rates are very thin — a quarter of one percent of viewers liked it, and almost nobody passed it on (834 retweets on 13.5M views). This is the pattern of a clip the distribution system pushed hard, not a clip an audience rallied behind. The views measure how far the repost travelled, not how much people valued it. Compare the like rate here (0.245%) with the justblox12 post studied alongside it (2.03%): the smaller post earned roughly eight times the approval per view.

## What the video is

It plays as several short episodes of a broccoli-character series stitched into one 83-second run [INFERRED from the structure below]:

1. **Chili gag (0–~8 s).** A living room. The broccoli character pours chili powder from a jar labelled "CHILI" toward the orange character, who ends up with a chili-covered mouth and watering red eyes in close-up. Wordless.
2. **Fishing/swimming (~8–28 s).** The pair run through a house, then outdoors: broccoli with a baseball bat, the orange character in a pond with a huge fish, underwater shots of the orange character swimming alongside the fish, broccoli pulling something orange out of the fish's mouth on the grass. Wordless.
3. **The money arc (~28–58 s).** A rooster-headed man in a suit, sitting in a wheelchair, flanked by bodyguards holding briefcases of cash. Broccoli receives a briefcase, shows it at a hotel entrance, then dances in a nightclub while banknotes rain down. He leaves with two women in evening dresses, visibly worn out, and the arc ends with him alone at night, digging through a trash can.
4. **The golden cats arc (~58–82.7 s).** On a city street, broccoli aims a gold-spraying device at a stray cat and coats it in gold. A young girl hugs the golden cat. Broccoli and the girl load golden cats into a truck and deliver them to a gold shop full of golden cat statues, run by a big bald muscular man. The final shots: broccoli's cracked skull lying on wet pavement, then the girl hugging her ordinary orange cat in the rain.

The story is carried by bodies, props, and situations — cash briefcases, raining banknotes, a trash can, gold cats. There are no burned-in captions. The only words are short spoken lines in the second half.

## Speech (Checkpoint B ASR, single pass)

- Language: English (p=0.97). 12 short dialogue lines, 55 words total.
- Speech time: 11.28 s of 82.66 s → speech share 13.6%. The first line lands at 29.97 s; the entire first half is wordless.
- Lines include: "Give Broccoli some money." / "Money first." / "Tonight's party is on me." / "$200 for the ride." / "Broccoli, give us the money." / "I have no money!" / "I have to become rich again!" / "Here is the gold." / "Please give me the money." / "Let me check."
- A rate over speech time computes to ~293 WPM, but that number is misleading and is not quoted as a pace: these are isolated one-line bursts separated by long silent stretches, not continuous speech. The honest description is 55 spoken words in an 83-second film.
- Every line is a move in the plot — demands, refusals, a confession of being broke. Nobody narrates; the dialogue is characters doing things to each other.

## Shots

Detector (shot_grid.py): 36 shots, average shot length 2.29 s, median 1.33 s, first cut at 5.6 s [MEASURED]. Spot-checked against grid_shots.jpg: the grid's 41 frames show a new setup at roughly the detected pace, including a burst of sub-second shots around 40 s (the nightclub money sequence). The detector numbers are accepted for this post.

## Maker or reposter?

- The post is a **quote-tweet of an unrelated text post** by @sanjeevxrn about hot mat pilates (in Indonesian) [PUBLISHED, fx.json]. The quoted post has nothing to do with the video; it reads as engagement decoration.
- The poster added no title, no description, and no credit — just two emojis [PUBLISHED].
- The video itself stitches what look like multiple episodes/arcs of an existing character series into one file [INFERRED].
- No watermark or maker credit appears in the frames [MEASURED].

Verdict: the evidence points to @iJeonguu acting as a reposter/aggregator for this post, not the maker [INFERRED]. The original maker is not identified anywhere in the post.

## What is new or notable

1. **A whole rise-and-fall story with almost no words.** Rich → broke → gold scheme → ruined, told entirely through props and situations, with 55 words of dialogue total. The plot stays followable because every state change is a visible object: briefcase full, briefcase gone, trash can, gold cat, cracked skull.
2. **The ending pays off in the right order.** The last two images are the villain-side receipt (broccoli's cracked skull) and then the emotional receipt (the girl with her real cat back). The gold version of the cat was the scheme; the ordinary cat is the point.
3. **The distribution lesson.** 13.5M views with a 0.245% like rate and 0.006% retweet rate is the clearest case in this batch that a view count is a measure of how far a repost travelled. Approval has to be read from the rates, and here the rates are weak.

## Flags and uncertainties

- The ASR confidence values are uniform across all 12 segments (no_speech_prob 0.30, avg_logprob −0.10 on every line). Uniform values carry no information; they are recorded here and were not used to judge any line.
- Two lines may be garbled, either by the film's own AI dialogue or by ASR: "My legs are for you." (29.97 s) and "Finally, I can stand on my own feet." (32.31 s), spoken around the wheelchair-using rooster character. Kept verbatim, not fixed. Notably, the broccoli character appears to wear one orange leg in later scenes, so the lines may be literal in the film's logic [INFERRED].
- Whether the video is a fan edit of several episodes or a single long episode made by the original creator cannot be settled from the artifact alone.
- No emotion is judged from still frames in this study; expressions are described only as visible features (red eyes, chili on the mouth).
