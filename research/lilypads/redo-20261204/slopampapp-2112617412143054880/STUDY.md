# STUDY — @slopAMPapp, slopAMP 1.2 launch announcement (photo post)

- **Post:** https://x.com/slopAMPapp/status/2112617412143054880
- **Author:** @slopAMPapp, display name "SlopAMP" [PUBLISHED]
- **Posted:** Tue Oct 20, 2026, 18:50:16 UTC [PUBLISHED]
- **Format:** Text + 2 photos. There is no video in this post, so the shot-detector and ASR steps of the protocol do not apply; this study covers the writing and the two images as posted.
- **Account size at fetch time:** 37 followers, following 22 [PUBLISHED]. Bio: "Winamp + VLC, smashed together. Free, open source media player for Windows. Plays & downloads YouTube/X links. 1,700+ visualizer presets. http://slopamp.com 👽⚡" [PUBLISHED]
- **Posted via:** Twitter for Android [PUBLISHED]

## The text

Full text as published [PUBLISHED]:

> Heyo, World ⚡ slopAMP 1.2 is up ⚡ https://slopamp.com ⚡ download now ⚡
> SlopAMP is Winamp + VLC smashed together. Free, open source media player for Windows. Plays & downloads YouTube links. 1,700+ visualizer presets. https://slopamp.com

How the writing is built:

- Line 1 is the announcement. "Heyo, World" is a play on "Hello, World," the traditional first-program message — this reads as the project's public debut post as well as a version announcement [INFERRED]. The news ("1.2 is up"), the link, and the call to action ("download now") are separated by ⚡ emoji used as punctuation/dividers, three times in one line.
- Line 2 is the one-paragraph pitch: what it is (Winamp + VLC smashed together), what it costs (free, open source), what platform (Windows), and the two headline features (plays & downloads YouTube links; 1,700+ visualizer presets). It is nearly word-for-word the account's own bio, minus the bio's "YouTube/X links" wording — the post says YouTube only [PUBLISHED].
- The slopamp.com URL appears twice inside the text itself (the raw text carries the same shortened link in both spots) [PUBLISHED]. One link would do; the second adds nothing except length.

## The photos

Both images are screenshots of the slopAMP player window itself, saved here as photo1.jpg (420×900, md5 9b721b24…) and photo2.jpg (420×900, md5 9e3c1ff3…) [MEASURED]. They are tall portrait crops of a desktop app window, so the UI text is small at feed size.

**Photo 1 — the visualizer shot.** The player is mid-playback at 00:25 of a 2:41 track. The scrolling title reads "…AFT 400 (2:41) *** 1. LUCA TES…" and the playlist at the bottom names the item "Luca Testa - Topic - Kernkraft 400," tagged YT / MP3 — i.e. a YouTube-sourced download of the Kernkraft 400 track, demonstrating the app's YouTube-download feature on a real commercial song [MEASURED from image text]. Readouts show 281 kbps, 48 kHz, stereo. The window shows, top to bottom: the green LED time display with spectrum bars, DOWNLOAD and FULLSCREEN buttons, EQ/VIS/VID/PL toggles, transport controls with SHUFFLE and REPEAT, a 10-band EQUALIZER section (PRE, 31, 62, 125, 250, 500, 1K, 2K, 4K, 8K, 16K) with PRESETS and RESET, and the VISUALIZER section running a Butterchurn preset named "shifter - tadpole evolution (static mix)" — a white-and-ice-blue kaleidoscope pattern. Below that sits a video-style progress bar (00:25 / 02:41, CC, 1× speed, loop, volume 100%) and the playlist with tabs "Main 1 / music 0 / watch later 10" and footer buttons +FILE +DIR +URL REM CLR SAVE LOAD, DOWNLOAD ALL, MANAGE LIBRARY, QUICK SAVE [MEASURED from image].

**Photo 2 — the video playback shot.** Same window, now paused at 00:02 on a local file: title "NON - SLOPCANNON MASTER (1:52…)", shown at 5689 kbps, 44 kHz [MEASURED from image]. The visualizer pane is instead showing a video frame: a pig-faced man holding a pint of beer in a pub, with more pig-faced figures behind him — a still from a Slopcannon video [MEASURED from image; the Slopcannon connection is stated by the filename itself]. The playlist now has 2 items: the same Kernkraft 400 download, and the highlighted "SLOPCANNON - SLOPCANNON MASTER" (1:52); tabs read "Main 2 / watch later 12," total "2 items · 4:34" [MEASURED from image].

So the two screenshots are chosen to prove the two halves of the pitch: photo 1 = music + visualizer presets, photo 2 = video playback. Both show the app doing real work on real files, not a mockup.

## The numbers

All counts [PUBLISHED] from the FxTwitter payload (fx.json in this folder), fetched 2026-12-05:

- Views: 504
- Likes: 41 → **8.13% of views**
- Bookmarks: 1 → **0.20% of views**, **2.44% of likes**
- Retweets: 0
- Replies: 38 → 7.54% of views
- Quotes: 1

The like rate is high, but the audience is tiny — 504 views against 37 followers means the post travelled somewhat beyond the follower list while staying inside a small community [INFERRED]. Nobody retweeted it, so it spread by replies and quote, not by repost. Almost nobody bookmarked it (1), which fits a launch post: people either download now or move on; there is nothing to save for later.

## Maker or reposter

Maker. This is the product's own account announcing its own release, linking its own site, with screenshots of its own app taken from its own machine (the playlist contents — a Slopcannon master file, a watch-later tab with 12 items — are personal working state, not stock imagery) [INFERRED from image contents]. No watermarks or third-party branding appear; the app UI is the content.

## What works and what doesn't

Works: the post leads with news and a direct order ("download now"), the pitch paragraph is complete in four short sentences, and the screenshots carry the real persuasion — a dense, Winamp-style interface full of buttons is itself the nostalgia hook, and both shots show it playing recognisable content. The Slopcannon file in photo 2 also quietly signals which community this tool is built for.

Doesn't work: the link is pasted twice; the portrait-cropped screenshots make the UI hard to read at normal feed size, which is where a visual product needs to land; and with 0 retweets the post had no distribution mechanism beyond the author's own small following and whoever the replies pulled in.

## Flags (kept, not fixed)

- **Replies ≈ likes.** 38 replies against 41 likes (and 0 retweets) is an unusual ratio. The FxTwitter payload does not include reply text, so what those 38 replies actually are — real conversation, community members, or spam — could not be verified in this study and is left open.
- The announcement for a Windows desktop app was posted via Twitter for Android [PUBLISHED]. Not a problem, just an oddity of the record.
- Bitrates, track titles, and UI labels above are read from the screenshots as displayed by the app; they describe what the app shows, not independently verified file properties.
