# Study — deadsun_0, the orange peel old fashioned (status 2115249397101429220)

**What it is:** a 99-second AI music video in widescreen — a 1960s-noir night out built around one prop, an orange peel in an old fashioned. The maker says in the post itself that the opening title trick went wrong and he shipped it anyway: "It was a very bad idea to make an orange peel swirl in an old fashioned, but you get the idea. Made with the newish FastH3 workflow locally in ComfyUI" [PUBLISHED].

**Source:** https://x.com/deadsun_0/status/2115249397101429220 — posted by @deadsun_0 ("Dead Sun", 2,132 followers) on Wed Oct 28, 2026, 01:08:50 UTC [PUBLISHED].

## The numbers

- Views: 1,602 / likes: 54 (3.37% of views) / retweets: 8 (0.50%) / bookmarks: 4 (0.25%) / replies: 7 / quotes: 1 [PUBLISHED, via FxTwitter at study time]. Views are impressions, not people. The view count is about three-quarters of the account's follower count, so this one mostly reached people who already follow him — it did not travel.
- Duration: 98.89 s [MEASURED]. Size: 1920×1080 landscape, 24 fps [MEASURED]. File: 130,838,802 bytes, md5 `8184a8ea8427bb385e37b6902b470e67` [MEASURED].
- Shots: 16 detected, average shot length 6.18 s, median 6.67 s, first cut at 7.29 s [MEASURED, shot-based sampling]. Long takes for AI video — he lets each generated shot breathe instead of cutting every three seconds. The last "shot" is a 0.17 s sliver at the very end, a detector artifact, not a real shot.

## What happens

1. **The title card is the joke (0–7 s).** A record-shop window at night. The neon sign "DEAD SUN STUDIOS" buzzes on, and in the glass an orange-peel spiral swirls into being — the peel strips twist into letter shapes that never quite become readable words. This is the "very bad idea" from the post text: a logo animation that failed, kept.
2. **The woman (7–34 s).** A redhead with a tall bouffant, wearing an orange dress printed with the same swirl as the peel, stands and walks in a neon night street while the crowd streams past. She passes the Dead Sun Studios frontage. A man in a fedora and suit crosses her path.
3. **The bar (34–66 s).** She pauses at the bar window, her reflection next to her, then sits inside among the bottles and mirrors. She lifts an old fashioned — big ice cube, orange peel — and drinks.
4. **Through the glass (66–85 s).** An extreme close-up of the drink in a hand. Then the film starts layering: the couple seen through the cocktail glass, the two of them laughing at the bar with glasses raised, and the couple face to face on a subway platform ("42 St" sign behind them) still overlaid with the glass. The meeting plays as something remembered through the drink.
5. **The empty seat (85–99 s).** Back at the bar she turns away and leaves the frame. The last held shot is the man alone, and her old fashioned sitting on its napkin in front of nobody. Meet, drink, gone — told with no dialogue at all.

## How the speech works

- This is a song, not a script. Checkpoint-B ASR recovered only six lines, all in the first 52 seconds: 56 words over 31.96 s of recognised speech (≈105 words per minute over speech time; speech share 0.32) [MEASURED]. The lines: "The city falls around me like a code I didn't choose." / "Red lights and the windows and the cold in my shoes." / "I'm proud, but my heart keeps leaking colors on this busy downtown crowd." / "I trace the black and…" / "It still sings gold chain, cold against my throat, a little heavy." / "Thank you."
- The words do mood, not plot. Nothing is demanded, refused, or handed over in the lyrics; they paint cold, colour, and weight while the pictures carry the whole meeting-and-leaving story. The first person matches the woman on screen (her shoes, her throat, her crowd) [INFERRED].
- **Flags, not fixed:** the recogniser found no words after 51.7 s, but the music stays loud to the end (per-10-second loudness actually rises slightly in the back half) [MEASURED]. So the last ~47 seconds are either instrumental or singing the recogniser could not pull out of the mix — not settled here. The closing "Thank you" (51.5 s) may be a mis-hear of a sung word; it is kept as heard. The per-segment confidence numbers in asr_B.json repeat identical values across the first five segments, which is not how those numbers usually behave — they are recorded but not relied on.

## What this one does that is new or notable

- **One prop does every job.** The orange peel is the title card, the pattern on the heroine's dress, the thing in the glass, and the surface the love scene is projected through. A viewer who remembers nothing else remembers the swirl.
- **The admitted flaw is the hook.** The post text jokes about its own broken logo animation before you press play, and the video opens with exactly that failure. Shipping the flaw and naming it turned a defect into the reason to watch.
- **The story is carried by editing shapes, not words.** Street → bar → inside the glass → the same places remembered → bar again, ending on an abandoned drink. The double exposures do the emotional work that dialogue does in the soap factories.
- **Reach vs response, stated plainly:** 1,602 views is tiny, but 3.37% of those views became likes. This is a maker's piece for a small following, not a reach machine — the opposite end of the trade from the clipcraft7 soaps, and the study records it as that, not as a failure or a win.

## Maker or reposter?

The maker, on his own account [PUBLISHED + MEASURED]. The post names his tool and workflow ("Made with the newish FastH3 workflow locally in ComfyUI"), the opening title card is his own studio name, and there is no other account's watermark anywhere in the sampled frames. The spiral in the window is his logo animation, not a watermark.

## Honest limits

- The plot is read from shot-based frame sampling (one or more frames per shot) plus the partial ASR; fine action inside a long take can be missed.
- The lyric transcript is incomplete by the recogniser's own limits — about half the runtime yielded no words, and that gap is reported, not filled in.
- No burned-in captions exist in any sampled frame, so there was nothing to cross-check the lyrics against.
- View and like counts are a snapshot from study day, 2026-12-04, roughly five weeks after posting.
