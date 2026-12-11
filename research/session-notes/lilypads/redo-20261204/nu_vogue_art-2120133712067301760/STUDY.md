# Study — @nu_vogue_art (Dan'S), "Tuesday fun" video post

- **Post:** https://x.com/nu_vogue_art/status/2120133712067301760
- **Posted:** Tue Nov 10, 2026, 12:37 UTC [PUBLISHED]
- **Post text:** "Tuesday fun" plus three hashtags (#tuesdayvibe, #tuesdaymotivations, #TuesdayFeeling) [PUBLISHED]
- **Author:** Dan'S (@nu_vogue_art), Australia; bio: "3yrs crafting AI generative art. Creating Immersive, visually surreal high-energy music videos. Commissions open" [PUBLISHED]. 6,460 followers, 6,668 media posts [PUBLISHED] — a high-volume maker account.
- **Artifact:** video.mp4, 10.04 s, 1280×720, 24 fps, H.264 + AAC audio, md5 `0ae419d05c845a6b49aa3defde33e9e8` [MEASURED]

## The numbers

| Metric | Count | Rate |
|---|---|---|
| Views | 475 | — |
| Likes | 15 | 3.16% of views |
| Bookmarks | 0 | 0% of views, 0% of likes |
| Retweets | 2 | 0.42% of views |
| Replies | 2 | — |
| Quotes | 1 | — |

[PUBLISHED counts, rates computed.]

The first thing the numbers say: this post barely travelled. 475 views against 6,460 followers means it reached roughly 7% of the account's own follower count — most followers never saw it, and it picked up almost nobody outside them. Views here measure distribution, and distribution was tiny. Among the few who did see it, the response was ordinary: about 1 in 32 viewers liked it, nobody saved it, and only 2 passed it on. Zero bookmarks is the clearest signal — this is watch-once material, not something anyone filed away to reuse. That fits what the post is: a daily-presence drop with a throwaway weekday caption, not a launch the account pushed.

## What the film is

A 10-second wordless music-video fragment built around one character in one room. The character is a gaunt, pale figure with white hair and sunken eyes, wearing a torn, dirty beige coat over black clothes. The room is a messy bedroom/streamer den: an unmade bed, a desk with three monitors, walls papered with posters (a KMFDM poster is legible; the monitors show what looks like a chat or social feed, too small to read) [MEASURED from frames].

The action, in order:

1. **0.0–0.6 s** — The figure stands facing the camera in the middle of the room.
2. **0.6–2.0 s** — It turns and walks to the desk; a brief RGB-split glitch effect fringes the picture as it moves.
3. **2.0–3.3 s** — Bent over the desk, typing at the keyboard in front of the three monitors.
4. **3.3–5.5 s** — A closer angle: still at the desk, it picks up a colourful energy-drink can.
5. **5.5–6.5 s** — On the bed, lying back, looking at a phone; the empty can sits on the floor.
6. **6.5–10.0 s** — Standing again under a spotlight in rolling fog, dancing; the last second bursts into a radial explosion of white particles around the outstretched figure, like a transformation or disintegration effect, and the clip ends on it.

So the whole arc is: slumped at the screen → energy drink → flat on the bed with the phone → suddenly dancing in fog and bursting into light. The can is the only prop that does anything, and it carries the turn. Nothing is explained; the caption ("Tuesday fun") refuses to explain it either.

## Shots

Detector (shot_grid.py): **6 shots, average shot length 1.67 s, median 1.35 s, first cut at 0.62 s** [MEASURED]. I checked the boundaries against sampled frames (0.3 / 1.0 / 7.0 / 8.0 / 9.5 s plus the shot grid). The scene changes at ~2.0, ~3.3, ~5.5 and ~6.5 s are all real. Two flags:

- The 0.62 s "cut" lands exactly on the RGB-glitch effect as the figure starts moving. The framing either side is the same wide setup, so this boundary may be the effect tripping the detector rather than a true edit. If it is not a cut, the real count is 5 shots and the average is ~2.0 s.
- The final 3.5 s segment (dance → particle burst) plays as one continuous escalating shot; the burst reads as an in-shot effect, not a cut. I found no missed cut inside it.

## Sound

One ASR pass, Checkpoint B (distil-large-v3), vad_filter on, single pass over the full 10 s: **0 segments, 0 words, speech time 0.0 s, speech share 0%** [MEASURED]. There is no intelligible speech and no WPM to quote. The audio track is present and loud (mean −18.9 dB, max −2.8 dB) [MEASURED], so the soundtrack is a music bed with no vocals the recogniser could pick out — consistent with the account's music-video format. No ASR artifacts to flag because the recogniser returned nothing at all.

## Maker or reposter?

Maker, with the tool named in the picture. A small **"Grok" watermark sits in the bottom-right corner of the frames** [MEASURED], which marks the video as output from xAI's Grok image/video generator. The account's own bio says he makes AI music videos and takes commissions [PUBLISHED], and the post is on his own account with his usual weekday-hashtag caption. The reasonable reading is that Dan'S generated this himself in Grok and posted it as-is, watermark and all [INFERRED]. There is no sign of anyone else's credit, handle, or repost marker.

## What is new or notable

1. **A complete mood arc in 10 seconds with zero words and one prop.** Screen-slump, drink, bed, dance, burst — the state of the character is readable from his body and position in every shot, and the only object that changes hands is the can.
2. **The watermark is left in.** He posts the generator's raw output, Grok logo included, under a filler caption. The post is there to keep the daily feed alive, not to present a finished piece — and the numbers (475 views, 0 saves) show the feed treated it that way.
3. **The ending effect does the work of a chorus.** The particle burst is the single most expensive-looking moment and it lands in the last second, so the clip's peak is also its exit — a loop-friendly shape even though nothing here says it was designed as a loop [INFERRED].

## Flags and uncertainties

- The 0.62 s detector boundary may be a glitch-effect artifact, not a cut (see Shots).
- The monitor text and the drink-can brand are too small to read; I have not guessed at either.
- Whether the burst ending is a transformation, an explosion, or a transition effect is a reading of one second of footage; the study describes it, it does not settle it.
- All engagement counts are as published by the API on 2026-12-04; they can move after that date.
