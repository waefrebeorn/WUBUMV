# Study — @slopAMPapp, status 2118370864332705853

## What this post is

A standalone release post for slopAMP v2.9: a claim-filled text pitch with a 50-second screen recording attached, and the recording performs the first sentence of the pitch, in order, on a real desktop. The poster is the maker — this is the product's own account demoing its own software [PUBLISHED for the post and account; the demo content is read from the recording itself, below].

- Author: @slopAMPapp, display name "SlopAMP", 37 followers at capture [PUBLISHED]
- Posted: Thu Nov 05, 2026, 15:52:26 UTC [PUBLISHED]

## The numbers

| Metric | Count | Rate |
|---|---|---|
| Views | 1,916 | — |
| Likes | 7 | 0.37% of views |
| Bookmarks | 1 | 0.05% of views; 14.29% of likes |
| Retweets | 4 | 0.21% of views |
| Replies | 1 | — |
| Quotes | 2 | — |

All counts [PUBLISHED]. Small in absolute terms, but this is the strongest post of the pair studied here by a wide margin — about 83× the views of the account's screenshot pitch (status 2114236825703182380, 23 views, zero engagement) — and the only one of the two that earned any shares at all (4 retweets, 2 quotes). A moving proof outperformed a static pitch on the same account at the same size.

## The writing

The full text: "SlopAMP can stream AND download BOTH YouTube AND X videos. Play just about any local media format, download videos in multiple resolutions and formats or grab MP3 audio, then trim your MP4s and MP3s with the built-in editor. Free and open source at https://slopamp.com ⚡️v2.9" [PUBLISHED].

The caps are doing emphasis work: AND, BOTH — the stressed words mark the two claims the author thinks are unbelievable (one app handling both platforms, for streaming and for downloading). The text then widens into a general feature list and lands on the version tag, "⚡️v2.9", which frames the post as a release announcement. The video only proves the first sentence; see the flags.

## The artifact

- Duration 50.23s [MEASURED]. The downloaded file is 1340×720, H.264 at 30 fps, with AAC stereo audio at 48 kHz; md5 d030be23ec32a51af5a99296303de644 [MEASURED].
- Flag: FxTwitter's metadata lists the source video at 1918×1030, but the highest downloadable MP4 variant is 1340×720 [PUBLISHED metadata vs. MEASURED file]. All frame readings below come from the 1340×720 file.
- The MP4's handler tags read "X-Qaptuur muxer" with a Lavf encoder string [MEASURED] — the video is a desktop capture made with a screen-recording tool and re-encoded, which matches what the frames show. There is no narration track, no captions, and no added graphics: the recording is raw, one take.

## Shots: detector vs. verified

The shot detector reports 2 shots, first cut at 8.13s, average shot length 25.12s (shots.json) [MEASURED]. Verified against sampled frames, that count is a bookkeeping answer, not an edit: this is one continuous screen recording with no cuts at all. The 8.13s "cut" is the moment the app's own video panel switches to a newly added video and the desktop's appearance changes sharply — a content change inside the recording, not an edit point. Reporting an ASL for it would be meaningless, so instead the recording breaks into five beats by what the user on screen does:

1. **0–~5s — the YouTube grab is set up.** The desktop shows a browser playing "Marty Robbins – Big Iron [Sinetus Remix]" on YouTube, with slopAMP (v2.9.0) docked down the right side. Its "demo2" playlist already holds one X item: "heyopatriot – Night at the SLOPbury, full song" (2:19). The YouTube link is added and appears as item 2 (3:25).
2. **~5–13s — YouTube streams inside the app.** The remix plays in slopAMP's own VIDEO panel (a black cowboy-on-horse silhouette on red). The browser tab is switched to an X post.
3. **~13–20s — X streams inside the app.** The X video — "heyopatriot – Never saw Thriller. Never saw a salad either" (0:18) — is added as item 3 and plays in the app under an "X streaming · 720p" label: a performer in a pig-nose-and-mustache prosthetic singing into a microphone, backing singers in basketball jerseys behind him.
4. **~28–44s — the downloads run.** A progress bar along the bottom of the app tracks the Big Iron MP4 download; item 3 sits marked QUEUED, then reaches 100%.
5. **~44–50s — both are local files now.** Items 2 and 3 carry SAVED badges and play as local files (the readout source switches to FILE). A toast confirms it: "✓ Saved: heyopatriot – Never saw Thriller. Never saw a salad either…" with a "Show in folder" button.

Every state change is announced by the app's own UI — playlist badges, progress bars, the Saved toast — so the proof needs no voiceover. The demo spends its 50 seconds on exactly the stressed words of the text: stream AND download, BOTH platforms.

## Speech

There is no narration or voiceover. One ASR pass (Checkpoint B, distil-large-v3, vad_filter on) was run in two chunks in fresh processes (0–30s and 30–50.23s; chunk 2 offset by +30s and merged into asr_B.json; chunking noted here and in the JSON). It returned 7 segments, 43 words, speech time 13.16s = 26.2% of the runtime; 196 words per minute over speech time. That WPM is a sung-lyrics figure, not a speaking pace, because every segment is song audio from the content being played, not anyone talking:

- 10.06–13.20s: "To the town of our free, who rode a strange." — the Big Iron remix's opening line, garbled by ASR (the song's actual first line is about a stranger riding into Agua Fria).
- 17.03–22.91s: three fragments of the heyopatriot rap, heavily garbled ("Hey, yo, look, dog, I bought villa, state and resort, scrimler." / "How is stork killer?" / "I store.").
- 44.38–50.12s: the same heyopatriot song again ("Do the town." / "…I bought Villas State and Resort Scrella." / "How is…"), because the final beat replays it from the saved file.

The transcript is a floor and is unreliable at word level — it establishes that music plays throughout the demo and that nobody narrates, and nothing more. Per-segment confidence values repeat identically within each chunk (no_speech_prob 0.0764 / avg_logprob −0.3657 for all of chunk 1; 0.1085 / −0.3452 for all of chunk 2) — the known repeat artifact, noted and not relied on. No subtitles are burned into the recording; the only text is the apps' own UI text.

## Maker or reposter

The maker. The recording is the author's own desktop, own app, own demo playlists (tabs labelled "x demo", "demo2", "Demo 4", "Main") [MEASURED from frames]. The media used as test fodder belongs to other creators — a Sinetus remix on YouTube and two heyopatriot videos from X — and the demo's point is precisely that the app can pull in other people's links.

## What works and what does not

What works: the post is a proof, not a promise. The claim most likely to draw doubt — one free app streams and downloads from both YouTube and X — is performed start to finish in under a minute, and the app's own badges and toast notifications supply the confirmation, so the video argues without a single word of narration. The text's caps tell you what to watch for, and the video delivers it in the same order.

What does not: roughly half the text goes undemonstrated — local-format playback, MP3 grabbing, resolution choices, and the built-in trim editor are claimed but never shown (an EDIT button sits visible in the UI the whole time and is never pressed) [MEASURED from frames]. Presentation also works against it: the app occupies only the right ~23% of the frame, so on a phone the playlist text and badges — the actual evidence — are close to unreadable, and the first five seconds read as "someone watching YouTube" before the point lands. A muted scroller gets no captions to rescue any of this.

## Flags kept

- Undemonstrated claims in the text (above): editor, MP3, formats, resolutions.
- FxTwitter source dimensions (1918×1030) vs. the downloadable file (1340×720).
- The detector's 2-shot output is technically what it reports and practically wrong for a screen recording; the five-beat breakdown above is the verified structure.
- ASR transcript is garbled song lyrics; quoted only as evidence of what the audio is, not as the songs' words.

## Files in this folder

fx.json (FxTwitter record), video.mp4, shots.json + grid_shots.jpg (detector output), contact_sheet.png (1-frame-per-3s sheet made for this study), asr_B.json (merged ASR), asr_chunks/ (per-chunk ASR outputs and logs).
