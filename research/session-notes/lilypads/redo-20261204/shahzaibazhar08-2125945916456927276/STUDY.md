# Study — @ShahzaibAzhar08, status 2125945916456927276

## What this post is

A captionless AI-generated animal story video, posted by the aggregator account @ShahzaibAzhar08 ("TrendPlay") on Thu Nov 26, 2026 at 13:32:59 UTC [PUBLISHED]. The post text is empty — the tweet carries only the video [PUBLISHED]. It is the third and fourth of four videos this account posted that day; a second one followed 21 minutes later (status 2125951104274043095, studied separately).

The star is a fat orange cat in a white t-shirt and dark shorts — the same character design as the "Orange Cat Philosophy" rhino-horn video this account posted earlier the same day. His partner is a muscular white tiger in a teal shirt, orange shorts and a heavy gold chain.

## What the video shows, beat by beat

1. **The scrap pile (0–5s).** In a factory hall, the orange cat stands in front of a big pile of scrap metal pieces, holding one piece up toward the camera. [MEASURED from frames]
2. **The tiger works the machine (5–14s).** The white tiger arrives, turns a large rusty valve wheel, and a stream of molten gold pours out of a pipe onto the scrap pile, coating the metal in gold.
3. **Making the goods (14–22s).** Gold-coated pieces run through a machine and come out as chunks of gold; the cat and tiger stand over a growing pile of gold pieces, then a tray full of finished gold watches, chains and rings.
4. **The sale (25–40s).** In a bright jewelry store, a rich gorilla couple — the male in a suit, the female in a red dress — examine the jewelry at the counter. The cat hands over a box; a briefcase full of cash opens on the counter.
5. **The customer shows off (40–55s).** In a mansion garden, the gorilla in the red dress wears the new diamond necklace. Rain starts; she gets soaked through, still clutching the necklace.
6. **The arrest (55–61s).** Back on the mansion lawn: police officers stand with big sacks while the suited gorilla faces the cat and tiger down. Close-ups of the two partners.
7. **The punishment (61–70s).** The suited gorilla pours buckets of brown mud over the cat and the tiger, then sprays them gold. The last shot shows the two of them as gold statues on pedestals on the lawn — turned into the thing they were selling.

The plot is a complete little greed story with no title card and almost no dialogue: scrap becomes gold, gold becomes money, and the sellers end up as merchandise themselves.

## The file

- Duration 70.33s video / 70.40s audio; 720×1280; 30fps; H.264 + AAC [MEASURED via ffprobe]
- Highest rendition bitrate 2,176 kbps [PUBLISHED]; downloaded file md5 cc91bb2fdb3e3db11297cedd2d1c64c3 [MEASURED]

## Shots — detector wrong, corrected by frames

The shot detector reported 21 shots, ASL 3.35s, first cut at 4.3s. The first cut checks out (the opening scene runs unbroken to about 4.3s), but the total is an undercount and is **flagged as unusable**. The detector merged the middle of the video into two blocks of exactly 15.07s each (25.13–40.20s and 40.20–55.27s). Sampling frames every 2 seconds inside those blocks shows they are not single shots: the jewelry-store block contains about 6–7 distinct setups (wide store shot, group at the counter, close on the cat handing over a box, the cash briefcase from two framings), and the garden block contains about 4–5 (full shot of the gorilla in the dress, two close-ups of her face and necklace, a medium shot as the rain hits, a two-shot as the suited gorilla walks in).

Frame-based estimate: **about 30 shots (±2), ASL about 2.3s** [MEASURED from sampled frames]. The video cuts much faster than the detector claims, at a pace typical of these AI story clips.

## Speech — three short shouts in 70 seconds

ASR (Checkpoint B, distil-large-v3, vad_filter on) ran in two chunks (0–35s, 35–70.4s) in fresh processes, merged with offsets into asr_B.json. It found only three utterances:

- 1.62s — "Wow," — the cat's opening reaction over the scrap pile; it sets up that something amazing is about to happen.
- ~29.5s — "Jamite, you're selling?" — inside the store scene; the plot job is registering surprise at the sale. **Flag:** "Jamite" is very likely a mis-hearing of a name or word; the wording is kept verbatim because no cleaner reading is available.
- 35.0s — "Oh!" — a second reaction beat in the store scene.

One caution: the speech detector merged the first two utterances into a single 28-second "segment" because they sit in one long stretch of audio energy, which inflates segment-level speech time to 29.7s. Word-level timestamps give the honest figure: about 3.5 seconds of actual speech, a 5% speech share, 5 words total. The arithmetic pace (about 86 WPM over that word time) describes three exclamations, not dialogue, and should not be read as a speaking rate. The rest of the track is music and sound effects. There are no burned-in subtitles anywhere in the sampled frames [MEASURED].

## The numbers

From the FxTwitter record [PUBLISHED]:

- Views: 9,098
- Likes: 106 — 1.17% of views
- Bookmarks: 14 — 0.15% of views; 13.2% of likes
- Retweets: 9 — 0.10% of views
- Replies: 0; Quotes: 0

Solid reach for this account (12,968 followers at capture [PUBLISHED]) with a like rate a little above 1%, but nobody replied and almost nobody saved it — it played as disposable entertainment, watched and scrolled past.

## Maker or reposter?

**Reposter** [INFERRED]. The evidence: the account's bio is a general aggregator pitch ("Sports | Breaking News | Daily Memes") [PUBLISHED]; it has posted 1,100 media items [PUBLISHED]; the post has no caption, no credit and no series title; and the video is a polished episode in an existing AI cat-story format whose main character matches the "Orange Cat Philosophy" video the same account reposted hours earlier. One thing that is *not* here: unlike that earlier video, no series watermark appears in any sampled frame of this one [MEASURED on samples at 8s, 60s, and the shot grid] — so the original maker cannot be named from the frames, and the study does not guess one.

## What works, what doesn't

What works: the story is fully readable with the sound off — every turn (scrap → gold → jewelry → cash → arrest → statue) is a clear picture, and the ending pays off the opening by turning the sellers into their own product. The two long detector blocks show the middle is built from short, varied setups rather than one dragging scene.

What doesn't: there is no caption or hook text on the post itself, so the video has to sell itself from its first frame in the feed; and with almost no dialogue, everything rides on the visuals, which wobble in the usual AI ways (hands, small props) if watched closely.

## Flags kept

- Detector shot count (21) is wrong; corrected estimate ~30 from frames. Both figures are recorded; the detector's is not used.
- "Jamite" in the ASR transcript is a probable mis-hearing, kept verbatim.
- Segment-level ASR speech time (29.7s) is an artifact of a merged segment; word-level time (3.5s) is the figure used.
- No watermark found in sampled frames; absence is reported for samples, not guaranteed for every frame.
