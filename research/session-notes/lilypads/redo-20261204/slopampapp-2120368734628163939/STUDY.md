# Study — @slopAMPapp, 2026-11-11: "The Edit button in SlopAMP packs some handy tricks" (72s screen-recorded demo)

Redo-queue study, written 2026-12-04. Post: https://x.com/slopAMPapp/status/2120368734628163939

## What the post is

A feature post for the maker's own app, SlopAMP, with a 72-second screen recording attached. The full post text [PUBLISHED]:

> The Edit button in SlopAMP packs some handy tricks: trim, crop to 9:16, square or 4:5, even out loud audio, slow-mo or 2× speed, burned-in captions, and joining clips. It all runs on the FFmpeg and yt-dlp already built in, nothing extra to install. https://slopAMP.com ⚡️

The copy is a compact feature list written in plain words — each item is a thing a person making short clips actually wants (vertical crop, loudness fixed, captions burned in) — and it closes with the practical selling point: the heavy tools (FFmpeg, yt-dlp) are already inside, nothing extra to install. The video is meant to be the proof.

## The artifact

- Duration 72.00s, 1020×720, 30fps, H.264 video + AAC stereo audio at 48kHz [MEASURED by ffprobe]
- File size 4,435,499 bytes; md5 2ae3228d799b6aea51e4cae5b143e416 [MEASURED]
- The recording is a Windows desktop capture. The app window in it shows version v2.9.7 [MEASURED from frames] — two days after this same account announced v2.9.3 with a bare link (see the companion study, status 2119587954913910830), so the demo was recorded on a newer build than the last announced release.

## What the video shows, beat by beat

The screen shows SlopAMP with its CLIP editor open on a real piece of community footage: a clip titled "heyopatriot - I didn't win tonight at the sloppies, but you know what they say…" in which a performer in a park (a Union Square Park sign is visible behind him) performs to camera wearing headphones. The maker is editing actual Sloppies-scene material, not a sterile sample file.

- **0–~7s:** The clip plays in the editor. A 5-second section is marked (In 0:02.3, Out 0:07.3 on a clip shown at 0:25 total). The Join tab is open; the playlist at right already holds three earlier exports named "bithces dont know", "(2)" and "(3)".
- **~7–25s:** The Title Card dialog opens and the first card is typed letter by letter (visible mid-typing as "bit…" at ~14s). Card length is set to 3s.
- **~25–45s:** A second Title Card dialog: the text typed is "slopAMP", then edited into the card that will read "slopAMP edit demo". The join list now shows three pieces in order: title card (3s), the 5s clip section, title card (3s) — 0:11.0 total, output size 1278×720, "Letterbox" fit.
- **~45–58s:** The output name field is filled in: "bithces dont know - slopAMP dot com demo". The JOIN line confirms 3 pieces → 1 MP4, re-encode, about 5.1 MB. The save runs (a "Saving" state is visible at ~56s).
- **~59–65s:** The finished file lands in the playlist as item 5 and opens in a pop-out player window over the editor, playing from the top: first card, then the park clip section.
- **64.93–66.37s:** The recording cuts to the pop-out player full-frame: the performer mid-line, close up.
- **66.37–69.20s:** The second title card plays full-frame: "slopAMP edit demo" / "slopAMP.com" in white text over a cloudy-sky photo background.
- **69.20–72.00s:** Cut back to the desktop. The joined file is looping in the app's own player; its video pane shows the first title card, which renders as "bithces dont konw" with the word "demo" under it — the typos are in the app's own output as recorded, and are reported here as they appear.

## Shots

The shot detector reports 4 shots, first cut at 64.93s, average shot length 18.0s, median 2.81s [MEASURED, shots.json]. Checked against sampled frames, the count is **verified: 4 hard cuts is right**. But the shape needs saying plainly: shot 1 (0–64.93s) is not a filmed shot at all, it is one unbroken screen recording in which everything that changes is a mouse click, a dialog, or text being typed. The three short shots after it are the exported demo playing back full-frame (clip section, title card) and the cut back to the desktop. So the detector's numbers are accurate here and still easy to misread: this video has no camera editing in its first 65 seconds because it is a capture of a desktop, and its last 7 seconds are a different recording layer (the output file) shown inside the first.

## Speech

One ASR pass (Checkpoint B, distil-large-v3, vad_filter on), run in two 36s chunks in fresh processes and merged with offsets — chunking noted here and in asr_B.json. Total detected speech: 6.58s of 72.00s, a 9.1% share [MEASURED].

All of it is the source clip's performer, and all of it is the same 21-word passage heard twice — once while the clip plays in the editor at the start (1.65–6.55s), and again when the exported join plays back near the end (61.23–65.89s):

> "I just don't know." / "I just don't know my style." / "You just don't know my style." / "Where you been, man?" / "Yeah."

The passage is performed — sung or rapped to camera — not spoken narration, and the demo has no voiceover of any kind: the maker never explains anything aloud. 42 words over 6.58s of detected speech works out to roughly 383 wpm, but that arithmetic describes a fast performed excerpt looping twice, not a speaking pace, and it is flagged here as not a meaningful rate. The repeated "just don't know" line is also plainly where the output file names come from ("bithces dont know"). Per-segment confidence values repeat identically across every segment in each chunk (no_speech_prob 0.0623 / avg_logprob −0.145 in chunk 1; 0.0418 / −0.1622 in chunk 2) — the known repeat artifact; noted, not relied on. There are no burned-in subtitles in the demo itself for ASR to miss; the transcript above is the whole audible content.

## The numbers

- Posted Wed Nov 11 04:11:15 +0000 2026 [PUBLISHED]
- Author: @slopAMPapp, display name "SlopAMP", 37 followers [PUBLISHED]
- Views: 246 [PUBLISHED]
- Likes: 4 — 1.63% of views
- Bookmarks: 0 — 0.00% of views; 0% of likes
- Retweets: 1 — 0.41% of views
- Replies: 2 — 0.81% of views
- Quotes: 0

Small in absolute terms, but against the companion post from the same 37-follower account two days earlier (16 views, zero on every counter), this is roughly 15× the views and the pair's only likes, retweet, and replies. The replies are worth noting: at this scale, 2 replies on 246 views is the highest-effort engagement the account recorded in the pair — somebody asked or said something.

## Maker or reposter

The maker, posting his own product. The recording is the maker's own desktop (his file names, his download folders, his earlier exports in the playlist), the app is his, and the footage being edited is a community clip he is cutting for real use. Nothing in the video is reposted content; the only third-party material is the heyopatriot clip, used as the demo's working material [INFERRED from the on-screen file and folder names].

## What works / what doesn't

What works: the post does the two things the bare-link release post didn't — it says what the feature does in words a non-programmer can repeat, and it shows the feature working end to end on a real clip, finishing with the proof shot: the joined video playing, with the maker's own web address on a title card inside it. The demo is honest about process, dialogs and all; a viewer watches the actual clicks, including typing the cards letter by letter. For a 37-follower tool account, this is the right shape of post.

What doesn't: the video only demonstrates one of the seven tricks the copy lists. Trim is used implicitly (the marked section), and joining plus title cards get the full treatment — but the crop to 9:16, the square and 4:5 shapes, loudness evening, slow-mo / 2× speed, and burned-in captions are never shown. A viewer who came for the vertical crop sees none of it. The demo also runs 65 seconds of desktop before the payoff; the finished 11-second join only appears in the last stretch, and nothing at the start tells a viewer it is coming. And the demo's own output carries typos ("bithces dont konw" on the card, "bithces dont know" in the file names) straight into the proof shot — charming as a sign of a real person working fast, but it is what a careful viewer sees at the exact moment meant to prove quality.

## Flags

- The detector's 4-shot / ASL-18.0s line is verified as a cut count but flagged as misleading if read as film grammar: shot 1 is a continuous screen capture, not a shot.
- The exact moment the pop-out player opens (~59–63s) is a window appearing over the editor, not a hard cut in the recording; the 64.93s boundary is where the recording cuts to that player full-frame. Frame-checked at 56s (no pop-out, save in progress), 62s (pop-out open, playing), 65s (full-frame).
- ASR confidence values repeat identically per chunk (noted above); the WPM figure is reported only to be flagged as not meaningful for performed audio.
- App version in the recording (v2.9.7) is newer than the version this account announced two days earlier (v2.9.3); which build the Edit features shown shipped in is not stated by either post, and is not claimed here.
