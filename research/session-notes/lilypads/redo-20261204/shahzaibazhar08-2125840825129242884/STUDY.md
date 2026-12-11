# Study — @ShahzaibAzhar08, kitten tricycle stunt (status 2125840825129242884)

## What this post is

A captionless 14-second AI video: a small tabby-and-white kitten rides a green tricycle down a dirt track in a rocky desert canyon, launches off a rock ledge, flies through the air holding a pose for the camera, and crashes into a tree. There is no post text at all — the tweet body is only the media link [PUBLISHED]. Posted by @ShahzaibAzhar08 ("TrendPlay") on Thu Nov 26, 2026, 06:35:23 UTC [PUBLISHED]. It went up about nine and a half minutes before the same account's "Orange Cat Philosophy" hedgehog-war episode (status 2125843203328819298, studied alongside this one).

## The file

- 720×1280 vertical, 24 fps, H.264 video + AAC audio [MEASURED]
- Duration 14.08 s video / 14.14 s overall; 1,894,441 bytes; md5 `d350e16f0145e5c25ed904dc6e421d5e` [MEASURED]
- The FxTwitter record lists the same duration (14.083 s) and dimensions [PUBLISHED]

## What happens, beat by beat

Frame-sampled at 1 fps across the whole clip, with 4 fps bursts at 6–8 s and 10–12 s (sheet1.jpg, burst_a.jpg, burst_b.jpg in this folder) [MEASURED]:

1. **0–2 s** — Wide shot. The kitten pedals the tricycle down a dirt track between rock walls, coming toward the camera's side of the canyon.
2. **2–6 s** — Medium tracking shot. The kitten rides up a sloping rock ramp, front wheel starting to lift.
3. **~6 s** — The tricycle leaves the ledge in a full wheelie. The kitten is airborne, hind legs stretched to the pedals.
4. **6–10 s** — Flight. The camera swings around to a front three-quarter view. Mid-flight the kitten raises one front paw and opens its mouth, holding the pose while gliding — the one beat played directly to the viewer.
5. **10–12 s** — A tree trunk slides into frame from the right. The kitten flies straight into it and ends up clinging to the bark, the tricycle tangled at the trunk.
6. **12–14 s** — The kitten slides down and finishes standing at the base of the tree, looking up. Full stop.

## Shots — detector failed; frame count says one continuous take

The shot detector returned **0 shots** for this file: shots.json holds an empty shot list and it produced no grid. That output is a failure, not a measurement, and is flagged here as unusable.

Verification by frames: the 1 fps sheet and both 4 fps bursts show unbroken motion through every suspected join — the background scrolls continuously through the launch (burst_a.jpg) and the tree grows steadily larger as the kitten approaches it (burst_b.jpg). An ffmpeg scene-change scan found no frame scoring above 0.20 anywhere in the file. Verified count: **one continuous shot, 14.08 s long** [MEASURED]. The camera move does the editing: wide, push-in during the flight, settle on the tree.

## Speech

One ASR pass (Checkpoint B, distil-large-v3, VAD on; asr_B.json in this folder):

- 1 segment, 2 words: **"Thank you."** at 0.00–0.70 s
- Speech time 0.7 s = 5.0% of the runtime. Nominal rate ≈171 wpm over that 0.7 s — arithmetic on two words, not a real pace.

**Flag, kept as a flag:** this segment is probably not dialogue. It starts at exactly 0.00 s, its word timestamps are degenerate (both words stamped as starting at 0.00), its average log-probability is low (−0.94), and it is quiet (segment RMS 0.037). The identical text, "Thank you.", also turned up at a segment start in this account's companion post studied the same day. The working reading is an ASR artifact produced by the music/effects track [INFERRED]. There is no other speech, no narration, and no subtitle or on-screen text anywhere in the frames [MEASURED]. The stunt carries the whole post.

## The numbers

From the FxTwitter record [PUBLISHED]:

- Views: **1,167**
- Likes: **19** — 1.63% of views
- Bookmarks: **4** — 0.34% of views; 21.1% of likes
- Retweets: 1 (0.09% of views); replies: 1; quotes: 2

This is a very small result next to the companion post from the same account nine minutes later (61,806 views). Same account, same morning, same captionless format — the view counts differ by a factor of about 53, which says the spread came from distribution, not from anything in the captions (there are none) [INFERRED].

## Who made it

The poster is an aggregator: the account bio is "Sports | Breaking News | Daily Memes… Your daily dose of sports, trending news & nonstop laughs" [PUBLISHED], with about 1,100 media posts and 12,968 followers at capture time [PUBLISHED]. There is **no watermark, logo, or text anywhere in the video frames** [MEASURED] — top and bottom strips were checked at full resolution (wm_top3.png, wm_bot3.png). So the maker cannot be named from this post; TrendPlay is the reposter, not the source. That the clip is AI-generated is read from the picture itself: a photoreal kitten performing an impossible stunt, with small shape shifts in the wheels and paws between frames [INFERRED].

## What works and what doesn't

Works: the whole stunt fits in 14 seconds with a clean shape — ride, launch, pose, crash. The mid-flight paw raise is the memorable beat: the kitten performs for the camera at the exact moment of maximum height, and the tree gives the flight a hard, funny ending instead of a fade. One shot with a moving camera keeps it feeling like a single real event.

Doesn't: it is one gag with nothing around it — no setup for who this kitten is, no second beat, no text hook in the post. The engagement matches that: 19 likes on 1,167 views is a decent rate (1.63%), but the post was barely distributed at all next to the account's series episode the same morning.

## Flags kept

- Shot detector output (0 shots) is a failure artifact — flagged, not used; the one-shot count comes from frame sampling and the scene scan.
- The lone ASR segment "Thank you." is flagged as a probable artifact, not treated as dialogue.
- Maker unidentifiable: no watermark or credit in frame; poster is a reposter.
- No caption: the post carries zero text, so nothing about it is searchable or quotable from the post itself.
