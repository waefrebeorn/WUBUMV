# Study — @Mnilax, "10 github repos that turn Opus 5.5 into a full AAA game studio"

Post: https://x.com/Mnilax/status/2116205229725110621
Studied: 2026-12-04 (redo pass). Method: FxTwitter metadata, downloaded video, frame grid at 1 frame per ~5 seconds plus full-size spot frames, one ASR pass (Checkpoint B, distil-large-v3).

## The post in numbers [MEASURED]

- Views: 69,901. Likes: 856. Bookmarks: 1,334. Retweets: 75.
- Bookmarks run about 1.6× the likes. People saved this post far more than they praised it — the normal shape for a list of links people mean to use later.
- Video: 26.0 seconds, 1920×1080, 60 fps. File md5 `5ae3009ae0b4dbdf33bc66f5472bd1d9`.

## What the post is

The post text is a numbered list of ten free, open-source GitHub projects that together cover the main systems of a big-budget game: physics, character animation, pathfinding, terrain, voxels, noise, textures, particle effects, a rendering framework, and mesh compression. The attached video is a fast screen recording that pans across the ten projects' actual GitHub pages, decorated with small pixel-art monster sprites, and ends on an advert for the author's own browser game.

## The premise, and how fast it lands

The premise is stated three times, in three places, inside the first few seconds:

1. The post text opens with "it's f*cking gold" and the claim that the physics engine behind Death Stranding 2 is free on GitHub. [PUBLISHED]
2. The video's first shot is the JoltPhysics GitHub page with a big pixel-font title laid over it: "10 github repos — For AAA-level games." That title is on screen by about the 2-second mark. [MEASURED]
3. The list itself is grouped under plain section headers — "MAKE IT MOVE LIKE AAA", "BUILD HUGE WORLDS", "MAKE IT LOOK EXPENSIVE", "SHIP YOUR OWN ENGINE" — so a reader who only skims the headers still gets the whole argument. [PUBLISHED]

The price is stated just as fast, and the price is zero: every item is a free GitHub repo, and the hook is that tools used by real AAA games cost nothing. The author's own proof is one line — "i used these to build my own game with 20,000+ players" [PUBLISHED, not verified] — and the video's end card is that game.

## Beat by beat (video, 26 seconds)

- ~0–2s: The JoltPhysics repo page fills the screen. Pixel monster sprites (they read as Pokémon-style creatures) crawl over the page. The title card appears: "10 github repos / For AAA-level games."
- ~2–23s: One continuous fast sideways pan across a long strip of GitHub pages laid side by side — Jolt Physics, ozz-animation, Recast Navigation, Terrain3D, and so on through the list. Each repo gets roughly two seconds. A counter in the bottom-right corner ticks up: "3/10" is visible around the 10-second mark, "6/10" around 13 seconds, "9/10" around 20 seconds. Sprites keep wandering over the pages the whole way.
- ~23–26s: Hard cut to a plain dark end card: "PokeTide — poketide.com — play free in your browser · PC & phone", flanked by three starter-monster sprites. The list video is a funnel: the last thing on screen is the author's own game, which the post text says he built with these tools.

## What carries the count

The "N/10" counter in the corner is the score. It does three jobs at once: it proves the list really has ten items, it shows progress so a viewer knows how much is left, and it turns a screen recording into something with a finish line. Nothing else in the video is numbered — the repos are never named out loud or captioned; you read each repo's name off its real GitHub page as it slides past. The post text carries the names, links, and one-line explanations; the video carries speed, proof (these are real, popular repos — star and fork counts are visible on the pages), and the game advert.

## Speech

There is effectively no speech. The audio is music. One ASR pass (distil-large-v3) returned a single two-word segment, "Thank you.", at 0.4–1.3 seconds, and nothing else in 26 seconds. **Flag:** that fragment does not match anything on screen, there is no voiceover and there are no burned-in captions anywhere in the frames checked, so the fragment is best read as a stray sound in the music track or a recogniser error — it is not narration and nothing in this study is built on it. Speech rate: 0 real words, 0 wpm.

## Things worth copying

1. **Put a running counter on a list video.** "N/10" in the corner gives a fast scroll a score and a finish line, and promises the viewer the list is complete.
2. **Show the real thing, not a mock-up.** The video pans across the actual GitHub pages, with real star and fork counts visible. The proof is the product's own page; no claims need narrating.
3. **Group a long list under benefit headers.** Ten links is a wall. Four short headers that name what the reader gets ("make it move", "build huge worlds") make the list skimmable and make each item feel like it fills a named gap.
4. **Give every item one plain job sentence.** Each repo gets a single line saying what it does in ordinary words ("navmeshes, pathfinding and crowds that walk around each other"). No item needs a paragraph.
5. **End the free list on your own product.** The video's last card and the text's "20,000+ players" line point at the author's game. The list earns attention; the end card spends it.

## Claim classes

- [PUBLISHED] Everything in the post text: the ten repos and their one-line descriptions, the claim that Jolt Physics is "the engine behind Horizon Forbidden West and Death Stranding 2" (this matches the wording in Jolt's own GitHub About text, visible in the video's first shot — so the claim traces to the repo's self-description), the "20,000+ players" figure for the author's game, and the framing that these repos "turn Opus 5.5 into a full AAA game studio".
- [MEASURED] Post stats, video length and dimensions, the counter values at sampled times, the title and end-card wording, the ASR result.
- [INFERRED] That bookmarks-over-likes means save-for-later intent; that the end card's purpose is to funnel viewers to the author's game (it is the only product named, and the text ties the game to the list, but the author does not say "this video is an advert").

## Honest scope

- I did not open any of the ten repos, so I cannot confirm they are all still live, free, or as described; the study covers the post, not the projects.
- The "20,000+ players" figure and the Death Stranding 2 connection are the author's and the repo's own claims, repeated here as claims, not checked facts.
- The counter-to-repo mapping mid-video is approximate: the pan moves fast and pages overlap, so I can confirm the counter rises 3/10 → 6/10 → 9/10 across the middle, but not which exact second each individual repo is centred.
- The single ASR fragment ("Thank you.") is flagged above as unreliable; with one ASR pass and no captions, a very quiet voice under the music cannot be fully ruled out, but nothing in the frames suggests any narration exists.
