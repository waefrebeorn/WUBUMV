# Study — @nu_vogue_art (Dan'S), "Relax" — a three-minute ambient AI music video

Post: https://x.com/nu_vogue_art/status/2115784817078120812 — posted Thu Oct 29, 2026, 12:36 UTC.
Redo study, 2026-12-04. Sources: FxTwitter API record (fx.json), the video file itself, shot-grid sampling plus a 10-second interval frame sheet, one Checkpoint-B ASR pass (run in four 45s chunks, merged with offsets).

## What this is

A 178-second ambient music video: a slow chain of dreamlike AI-generated landscape scenes — a dolphin leaping over mirror-flat water at sunset, a red-rock canyon with a ring portal, a man reading under a giant moon, flower fields, a figure in a flowing red cloak, a winged figure flying over water, a castle on a mountain lake, red-leaf trees, an orange sunset lake — ending on the maker's own production card. The post text is a plain invitation: "Relax – music video. A slow, meditative floating journey. Calm ambient vibes and aesthetic pleasure… share the Luv," with hashtags including **#SunoAI**, which says where the music came from [PUBLISHED].

There is no story and no character arc. The film is a sequence of calm spectacles held together by one look (sunset light, still water, reflections) and one recurring figure (a man in a white shirt and suspenders who appears in several scenes, always from behind or at a distance).

## The numbers [PUBLISHED]

- Views: 1,219 — Likes: 29 — Bookmarks: 5 — Retweets: 6 — Replies: 4 — Quotes: 2
- Account: @nu_vogue_art ("Dan'S"), 6,460 followers. Bio: "3yrs crafting AI generative art. Creating Immersive, visually surreal high-energy music videos. Commissions open, DM." — a working maker's bio.
- Likes/views: **2.38%**. Bookmarks/views: **0.41%**; bookmarks are **17.2% of likes**. Retweets/views: **0.49%**. Replies/views: 0.33%.
- The striking figure is views versus followers: **1,219 views on a 6,460-follower account — the post reached about a fifth of the follower count.** X barely distributed it. Among the few who did see it, the response rates are respectable: a 2.38% like rate and a bookmark rate of 0.41% of views are both solid for ambient content, and bookmarks at 17% of likes fit the use case — a relax video is something people save to put on later, not something they argue about. Read plainly: the rates say the video worked on its small audience; the view count says the platform never gave it one. Views measure distribution, not approval — this post is a clean example.

## The artifact [MEASURED]

- Duration 178.45s, 1280×720 landscape, 30 fps, H.264 + AAC. File size 45.8 MB.
- md5: `a5bfcd3a2c282ac071334f784ea6f794`
- Landscape 16:9 — unusual in this queue, which is mostly vertical phone-format video. This is made like a YouTube/ambient-screen piece that was also posted to X.

## Shots — detector numbers flagged unreliable

The shot detector reported **10 shots, average 17.84s, median 1.89s, first cut at 44.5s. These numbers are wrong and are not used.** Checking against a frame every 10 seconds shows roughly **16–18 distinct scenes**, joined mostly by slow dissolves, which the detector cannot see:

- It merged whole scenes into single "shots": the opening "shot" (0–44.5s) actually contains the dolphin scene, the canyon-ring scene, and the man reading under the moon. The 90-second "shot" (47.7–138s) contains at least five different scenes.
- It also fired inside single scenes: the cluster of tiny "shots" at 138–147s is one red-leaf-tree scene with a moving camera, and the two 1.4–1.8s "shots" at 44.5–47.7s are one flower-field scene.
- Frame-based estimate: **≈16–18 scenes over 178s, average scene length ≈10–11s, first scene change (a dissolve) at roughly 10–15s.** Even corrected, this is very slow cutting — about three times slower than the typical short in this queue — and the slowness is the point of the piece.

## Speech / lyrics [MEASURED]

- ASR (Checkpoint B, distil-large-v3, vad_filter on): **54 words in 8 segments, detected singing time 45.0s of 178.5s — 25.2% speech share, ≈72 words per minute over the time singing is actually present.** The last chunk (135–178s) returned no segments at all: instrumental outro, or vocals too soft for the detector.
- The lyrics are ambient poetry about water and breath: "The surface holds its breath. / A single ripple answers." and a long line at 90–107s, "listen their shadows fold like letters left unsealed, each breath you lend the water takes in and gives it back already."
- Confidence is much lower than on a spoken track (avg_logprob −0.18 to −0.51): the vocal is soft, breathy, and low in the mix. Some lines are clearly misheard and are kept verbatim as artifacts, not fixed: "Fill the thread, no destination." and "When mons settles to the floor, / wins the shapes evermore, / forgets its name before the rain, / does nothing claim." The real sung words are not recoverable from this pass, and no cleaner reading is claimed.
- The words that did survive match the pictures (surface, ripple, water, breath) — the song and the scenes are about the same thing, which is the whole design: nothing in the audio asks for attention the visuals are not already giving.

## Maker or reposter

Maker = poster, on strong evidence — the opposite of a repost:

- Every scene carries the maker's own watermark in the corner: "RELAX @nu_vogue_art" [MEASURED, in-frame].
- The video ends on his own production card: "NVA production" in gold honey letters with bees (NVA = Nu Vogue Art) [MEASURED, in-frame].
- The post text discloses the music tool (#SunoAI) and the account bio is a working AI video maker's bio offering commissions [PUBLISHED].
- Nothing in the file points to anyone else.

## What this one does that is new or notable

1. **It refuses feed pacing on purpose.** Three minutes, landscape, dissolve transitions, ~11-second scenes, no hook beat, no text on screen except the watermark. Everything the short-form feed rewards is absent, and the post's numbers show the cost: the platform gave it a fifth of the maker's own follower count. It is a useful control case — proof that "post good work" and "get distributed" are separate events.
2. **One look holds 17 scenes together.** Sunset light, still water, and reflections repeat in nearly every scene, so scenes with nothing else in common (a dolphin, a castle, a biplane-like winged figure) read as one continuous dream. The recurring man in suspenders, always seen from behind, is the only continuity device — a figure to follow without a story to follow.
3. **The branding is built into the object.** Watermark on every scene and a production-card ending mean the video carries its maker's name wherever it travels — the exact thing the reposted animal story elsewhere in this queue lost. If this file is ever reposted by someone else, the credit survives the trip.
4. **Bookmarks fit the use.** At 17% of likes, saves are high relative to applause — people bookmarking a three-minute calm loop are saving a tool for later, which is the response this kind of video is actually for.

## Flags and uncertainties

- Detector shot statistics for this post are unreliable in both directions (missed dissolves, false cuts inside scenes) and are flagged as such above; the scene count is a frame-based estimate, not an exact count. Some adjacent "scenes" in the estimate could be one long generated clip with a moving camera (the red-leaf trees at ~138–150s are the doubtful case).
- Sung lyrics are only partly recoverable; garbled lines are quoted as the recogniser produced them and marked as artifacts. The true lyric sheet is not available.
- The final 43 seconds returned no ASR segments; whether the vocal stops or merely drops below detection is not settled.
- Whether the scenes were generated as one long render or as separate clips joined by dissolves cannot be proven from the file; the visible dissolves say "joined," and that is as far as it goes.
