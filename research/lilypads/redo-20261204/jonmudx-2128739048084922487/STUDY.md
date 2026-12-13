# STUDY — @jonmudX, status 2128739048084922487

## Identity

- Post: https://x.com/jonmudX/status/2128739048084922487
- Author: @jonmudX, display name "jon mud" [PUBLISHED]
- Posted: Fri Dec 04 06:31:53 +0000 2026 [PUBLISHED]
- Post text: empty. The post carries no caption at all — the tweet text is just the media link placeholder, with a display range of [0,0], so nothing written is shown to viewers [PUBLISHED]. The video has to do all the work by itself.
- Media: one video, 9.04 s [MEASURED]
- Account: 1,499 followers, 307 following, 375 media posts, joined Wed Aug 20 2025 [PUBLISHED]. Bio: "🥔💞 http://jonmud.fun" [PUBLISHED] — a potato emoji, a heart, and the author's own site. This reads as a creator persona account, not a clip aggregator.

## Published numbers and rates

All counts [PUBLISHED] via FxTwitter at study time:

- Views: 534,149
- Likes: 5,927 → 1.11% of views
- Bookmarks: 1,489 → 0.28% of views; 25.12% of likes
- Retweets: 772 → 0.14% of views
- Replies: 134 → 0.03% of views
- Quotes: 227 → 0.04% of views

Views are about 356× the account's follower count, so the post travelled far outside the author's own audience. The like rate (1.11%) is ordinary; the notable figure is bookmarks at 25% of likes — one save for every four likes, a high save share for a 9-second gag clip with no text, no instruction and nothing to look up later. People appear to save it the way they save a reaction image: to have it, not to use it [INFERRED].

## The file

- video.mp4: 720×1280 (9:16 vertical), 24 fps, H.264 + AAC stereo 44.1 kHz [MEASURED]
- Duration 9.042 s (video stream) / 9.009 s (audio stream) [MEASURED]
- File size 630,993 bytes; md5 `adeda6e6c71bcd14f7ba5078bc9311c3`
- Container tags show "X-Qaptuur muxer" — that is X's own re-encode tag on served video, present on ordinary uploads; it is not evidence of a repost chain [MEASURED].

## Shots

The shot detector failed on this file: shots.json reports 0 shots and 0 frames analysed, which is a detector failure, not a measurement. That output is unusable and is not repeated as fact.

Frame-based check instead: frames sampled at 1-second intervals across the whole clip (0.5 s to 8.5 s, kept in `frames/`) all show the identical camera position, framing and lighting, with continuous motion between them. Verdict: **1 continuous shot, 9.04 s, no cuts** [MEASURED from frames]. There is no first cut.

## What the video does, beat by beat

One locked-off close shot. A smooth, shiny orange quadruped creature with an oversized bald human-like head, a long pale nose and heavy-lidded eyes lies stretched out on a floral bedspread in a bedroom lit pink-magenta, daylight coming through red curtains behind it. In front of its face, on a white paper napkin, sits a single round pancake.

- **0.0–~1.3 s:** The creature lies still, face inches from the pancake, eyes half open and looking down at it. The want is readable in the first frame: creature, pancake, nothing else in the way.
- **~1.3–3 s:** Its tongue comes out and it licks the top of the pancake, more than once (tongue extended onto the pancake in the 1.5 s and 2.5 s frames).
- **~3–4 s:** It takes a bite. By the 3.5 s frame there is a notch bitten out of the pancake's near edge and a loose crumb on the napkin — the one visible change the pancake undergoes.
- **~4–6 s:** It chews with its mouth barely moving, eyes open, gaze drifting up toward the camera (4.5 s and 5.5 s frames).
- **~6–9 s:** Its head sinks down onto the bed, eyelids lower (half closed at 6.5 s), and by 7.5 s and 8.5 s its eyes are fully shut with its face resting against the napkin next to the pancake. It has fallen asleep on the spot, mid-snack. The clip ends there, at 9.04 s.

That is the whole arc: awake and wanting → taste → one bite → asleep. The state change is carried on the body (tongue out, bite taken, eyes closing, head down), not in any text or voice. Eye states are reported here as physical states only; nothing about feeling is judged from the stills.

## Speech

**FLAG — ASR not obtained.** The Checkpoint B pass (asr_single_b.py, distil-large-v3) was attempted five times and was OOM-killed every time: the box was saturated by several other agents' concurrent ASR jobs (load average ~25, available memory repeatedly under ~1.7 GB, each neighbouring whisper process holding ~1 GB). No asr_B.json exists and no transcript is claimed. Word count, speech time, speech share and WPM are therefore **not reported** — inventing them would be worse than the gap. A re-run when the box drains would close this in under a minute of audio.

What can be said from measurement alone [MEASURED, ffmpeg volumedetect/silencedetect on the AAC track]:

- The track is very quiet overall: mean volume −49.7 dB, max volume −15.2 dB.
- At a −40 dB threshold, the track is silent from 0 to ~1.28 s, has sound from ~1.28 s to ~5.72 s, a ~0.42 s quiet gap, sound again ~6.15 s to ~6.89 s, then silent to the end.
- So there is low-level sound through the middle of the clip (the licking/biting stretch and part of the chewing stretch). Whether any of it is speech is **unknown** — it could equally be eating sounds or a soft music bed. No spoken lines are quoted in this study because none were verified.

## Maker vs poster

[PUBLISHED] The posting account is the creator persona itself: display name "jon mud", a personal site (jonmud.fun) in the bio, 375 media posts on an account created in August 2025. [INFERRED] The poster is the maker — this is an original-work account posting its own creature video, not a reposter. Supporting points: no foreign watermark or platform bug appears in any sampled frame; the only muxer tag is X's own; the creature is presented as the account's own character. Kept as inference, not proof: a single post cannot rule out that the account also reposts other work, and the character's wider history (whether this creature appears across the account's other posts) was not checked.

## Flags kept, not fixed

1. **ASR missing** — five OOM-killed attempts under box load; no transcript, no speech metrics. See Speech section.
2. **Detector failure** — shots.json says 0 shots / 0 frames; replaced by a frame-based count of 1 continuous shot, but the detector output itself stands as a failure record.
3. **grid_shots.jpg was never produced** (the detector died before writing it); the 1-second-interval frames in `frames/` are the visual evidence instead.
4. **No caption exists** — the post text is empty, so there is no written framing to analyse; any title or context the author gave the piece elsewhere is not in this post.
5. **Maker = poster is [INFERRED]**, from account shape and absence of repost marks, not from an explicit credit.
