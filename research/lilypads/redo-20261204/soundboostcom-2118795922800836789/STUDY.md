# Study — @soundboostcom, 2026-11-06: "jokesss. features are coming!" (iOS app update teaser video)

Redo-queue study, redone to the current standard 2026-12-04. Source post:
https://x.com/soundboostcom/status/2118795922800836789 — data from the FxTwitter API
(fx.json in this folder) and from the downloaded video file itself.

## Identity of the post

[PUBLISHED] Posted by @soundboostcom ("SoundBoost") on Fri Nov 06 20:01:27 +0000 2026,
via Twitter Web App. It is a long-form post (the API flags it as a note tweet) with one
video attached. The account's bio reads: "The smartest tools for musicians. Audio
mastering, music videos & stem separation. Try our new music video generator ↓"
Account: 804 followers, 362 following, joined Dec 20 2023 [PUBLISHED].

The full post text:

> jokesss. features are coming!
>
> our mastering and stem splitter mobile apps are getting their biggest upgrades ever.
>
> here's a sneak peek. live this week.
>
> what's inside?
>
> - iphone duo support
> - an all-new glass design
> - an almost entirely reworked ux
> - voice cleaning is now in the app
> - the tuner is now in the app
> - vocal reverb removal and lead/backing vocal separation are now in the app.
> - performance updates make both mastering and stem splitting up to 70% faster
> - every page now scales properly on ipad, even when you zoom in or out
> - we redesigned that confusing export/download window in the stem splitter
> - stem splitter pro now gives you one free download per day in the app, up from zero
> - much faster. much faster. much faster
> - you can now upload videos for both stem splitting and mastering in the app

The writing is a plain feature list in lowercase, one line per feature, no links in the
post body. The video is the "sneak peek" the text promises.

## Published numbers

[PUBLISHED] Views 3,901 · likes 17 · bookmarks 0 · retweets 5 · replies 3 · quotes 1.

Computed rates:

- Likes/views: 17 / 3,901 = 0.44%
- Bookmarks/views: 0.00%; bookmarks as a share of likes: 0%
- Retweets/views: 0.13%
- Replies/views: 0.08%
- Quotes/views: 0.03%
- Views against the account's 804 followers: about 4.85× the follower count

So the post travelled well past the account's own follower base, but almost nobody
saved it: zero bookmarks on a post whose whole content is a feature list for two apps
the reader may own. The engagement that did happen was weighted toward distribution
(5 retweets, 1 quote) rather than approval or saving.

## The file

[MEASURED] video.mp4: 40.60 seconds, 1920×1080, 60 fps, H.264 (High profile) video at
about 2.67 Mbps in the delivered file, AAC-LC stereo audio at 48 kHz / 128 kbps.
File size 14,251,677 bytes. MD5: 0d0fe55e9dabdcf4c8270f9cfccc3f88. The container
handler tag reads "X-Qaptuur muxer", which is X's own re-encode of the uploaded file,
so the delivered file is not the maker's original export. The API lists the source
duration as 40.6s, matching the measured file.

## Shots

Detector output (shots.json in this folder): 14 shots, average shot length 2.9s,
median 3.15s, first cut at 1.33s.

Frame verification against grid_shots.jpg plus nine extra frames pulled at the
questionable boundaries gives three corrections:

1. The detector's last "shot" (40.55–40.60s, 0.05s) is a tail artifact, not a shot.
2. The detector's last long segment (34.75–40.55s) actually holds two visual units
   joined by a fade: a dimming EQ-style screen, then a fade through near-black
   (frame at 38.0s is almost black, showing only the two app icons) into a separate
   end card reading "Soon. / Days away." (fully formed by 39.6s). The detector
   merged them because the join is a fade, not a cut.
3. Inside the detector's second segment (1.33–6.32s), the picture changes from a
   full-bleed phone stem screen to a composed layout with the text "Your song, stem
   by stem." beside a smaller phone (frame at 6.0s). This may be one continuous
   pull-back or a cut the detector missed; the frames alone do not settle it.
   Flagged, not resolved.

Net frame-based estimate: about 14 real visual units (14 claimed, minus the tail
artifact, plus the end card), average length about 2.9s — the same headline numbers
as the detector, but with a different composition. The rapid splits at 6.32s, 7.12s
and 7.9s check out against frames: they are three quick successive cards
("My Tracks", "Library", then the "Liquid Glass." title card), each under a second
or just over, with a glass-pane wipe animation running through them.

## What the video does, beat by beat

The video is an Apple-keynote-style product teaser: dark background, phones and an
iPad floating in space, one feature per card, all information carried by on-screen
text. No people appear. In order:

1. Title card: two app icons over "New on iOS."; the subtitle "SoundBoost and Stem
   Splitter Pro" fades in (0–1.33s).
2. A phone fills the frame showing the stem splitter playing a track — stacked
   waveforms labelled Other / Drums / Bass / Guitar, playhead moving — resolving
   into the composed layout "Your song, stem by stem. / Mute, solo and mix every
   part." (1.33–6.32s; see flag 3 above).
3. "My Tracks" card: a phone showing the SoundBoost track list (6.32–7.12s).
4. "Library" card: a phone showing the Stem Splitter Pro library (7.12–7.9s).
5. "Liquid Glass. / Every screen, rebuilt." — the app's bottom tab bar (Home /
   Upload / My Tracks / Account) animates in under an "After" label (7.9–10.87s).
6. Three phones fan out: "Now it unfolds." (10.87–12.63s).
7. A wide desktop-style SoundBoost screen: "Made for iPhone Duo." (12.63–18.95s).
8. "Lead and back vocals, apart." — one tap splits a vocal into Lead Vocals and
   Backing Vocals waveform lanes (18.95–22.12s).
9. "Reverb, removed." — Dry Lead and Lead Reverb shown as separate lanes
   (22.12–25.27s).
10. "A tuner, built in." — tuner screen reading A4, "Guitar, bass, ukulele,
    chromatic." (25.27–28.43s).
11. "Voice Clean, now in the app." — a phone showing a voice recording titled
    "Studio Interview" (28.43–31.58s).
12. "Bigger on iPad." — an iPad showing the full stem studio on one screen
    (31.58–34.75s).
13. A dimming blue EQ-style screen, fading out (about 34.75–37.6s).
14. End card after a fade through black: "Soon. / Days away." with small print
    "SoundBoost and Stem Splitter Pro for iPhone, iPhone Duo and iPad"
    (about 37.6–40.6s).

The video's cards track the post text's feature list closely: glass design, iPhone
Duo, lead/backing separation, reverb removal, tuner, voice clean, iPad scaling. Two
text claims have no card: the "up to 70% faster" performance claim and the stem
splitter's one-free-download-per-day change.

## Speech and sound

ASR (Checkpoint B, distil-large-v3, single pass, vad_filter on; asr_B.json in this
folder): 0 segments, 0 words, speech_time_s = 0, speech share 0.0%. The soundtrack
carries no speech at all — it is a music bed under the cards, and every piece of
information is delivered as on-screen text. WPM is not applicable. The model's
language guess (English, probability 0.857) is a guess made on music, not evidence
of speech. There are no per-segment confidence values to report because there are
no segments.

## Who made it, who posted it

[INFERRED] Maker and poster are the same party: SoundBoost itself. The video
promotes SoundBoost's own two apps, is built entirely from those apps' own screens
and branding, carries no third-party watermark or bug, and was posted from the
company's own account, whose bio sells the same products. Nothing in the file or
the post suggests a repost.

## Flags and uncertainties

- "Up to 70% faster" is a text-only claim. Nothing in the video demonstrates or
  measures processing speed, and this study cannot verify it.
- The internal transition inside the 1.33–6.32s segment (pull-back vs missed cut)
  is unresolved; see Shots, item 3.
- The boundary between the dimming EQ screen (beat 13) and the end card is a fade;
  the exact frame where one becomes the other is not readable, so the beat timings
  at the tail are approximate.
- The post opens with "jokesss." The API shows the post is not a reply to anything
  (replying_to is null), and nothing in the post explains the word; why it opens
  that way is not recoverable from the post itself.
- Zero bookmarks is what the API reports at capture time (2026-12-04); counts are
  a snapshot, not a final total.
