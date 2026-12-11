# Study — @Khalidoykq, the deer who could bring dead animals back to life

Post: https://x.com/khalidoykq/status/2125827052062581098
Posted: Thu Nov 26, 2026, 05:40 UTC [PUBLISHED]. The post has no text at all — the video is the whole post.

## What it is

A 104-second AI-generated animal fable about a poor young deer who discovers he can bring dead animals back to life, uses the gift to get rich, and turns cruel. It is part one of a series and, at the same time, an advertisement for the tool that made it. That second job is not hidden: the tool's name is burned into the picture, spoken inside the story, and spoken again as the closing line.

## The numbers [PUBLISHED, rates computed]

- Views: 448,562
- Likes: 2,156 — 0.48% of views
- Bookmarks: 355 — 0.079% of views; 16.5% of likes
- Retweets: 93 — 0.021% of views
- Replies: 10; quotes: 0
- Account followers at fetch time: 32,786 — the post got about 13.7 views for every follower the account has

The view count says the post travelled far past the account's own audience; that is distribution, not approval. Approval, such as it is, sits in the like rate, and 0.48% is low: most people who were shown it did not tap anything. Bookmarks are a small fraction of likes (16.5%), so almost nobody saved it to use later — it is a watch-once story, not a reference. The 10 replies are notable because the film ends by asking for comments ("comment part two"), and the reply count is still tiny next to the view count.

## The file [MEASURED]

- Duration 104.28s, 720×1280 vertical, 30 fps, H.264 + AAC
- md5 `637f3ede904c5d1033618a74fedb3fcb`, 19.5 MB
- Shots: 47 detected, average shot length 2.22s, median 1.47s, first cut at 1.47s. The shot grid's 48 frames each show a distinct setup or moment, consistent with the count; neighbouring frames in the same location are separate generated clips, not one continuous take. These numbers were checked against the grid and are usable.
- Speech (Checkpoint B ASR, run in three ~35s chunks in fresh processes and merged with offsets; chunking noted because full-file passes fail under load): 238 words, 62.3s of speech, 59.8% speech share, ≈229 words per minute over speech time. The middle of the film is dense dialogue (85.6% speech share in the 35–70s chunk); the opening 22 seconds have no speech at all.

## The story, as the dialogue and pictures tell it

1. Drought. Cracked earth, a dry pit full of fish skeletons. A young deer in a torn shirt touches a skeleton; it glows gold and comes back as a live fish. Wordless — the power is shown, never explained.
2. At a tin shack, an older female deer (his mother) is sorting beans. A basket of eggs has been smashed. She rages at him — the ASR's first segment starts mid-word: "…done you have destroyed all my eggs what am i going to do with you please listen to me get out i don't want you here never come back here please" — and throws him out.
3. Hungry, he begs at a food stall run by a frog: "Sir, I'm very hungry. Can you give me something to eat?" The frog refuses: "Get out of here! I have no food for you!"
4. He finds a newspaper. The headline, in the picture and read in his reaction: "The Daily News — BRING MY PET BACK TO LIVE FOR 1 DOLLARS," with a photo of a chihuahua. His line: "What? I can do this! This is my chance! I can finally become rich!"
5. A rich white lion, in a mansion, keeps a framed photo of his dead chihuahua; a billboard behind him reads "BRING BACK MY CHIHUAHUA — BACK TO LIFE FOR A BILLION DOLLARS!" The deer offers: "Sir! I can bring your Chihuahua back to life!" The lion agrees, the dog revives on its cushion, and the lion is overjoyed: "Oh my god! My baby! My chihuahua is alive!"
6. The reward is a black Bugatti: "My friend, this is your car!" — "Sir, this car is really mine?" — "Yes, it is my gift to you." Then the deer's own summary, split across an ASR chunk boundary and reconstructed here: "Yesterday I had nothing, but today I am rich. This is just the beginning for me."
7. Ending: the deer, grown and in a brown suit, drives home — and rejects his mother. "I didn't come for you. I came for my stuff." She pleads: "Please, my son, don't leave me like this. I am your mother." A voice warns: "I gave him the power. But look at how heartless he has become. He'll lose everything." The final shot is the frog character in a headscarf, watching from behind a tree.
8. The last spoken line is not story at all: "Comment part two to see. If you want to create the same video as me, go to trendstory.io."

## Maker or reposter

- The film was generated with TrendStory.io [MEASURED]: a "Made with TrendStory.io" badge is burned into the picture through most of the film, and the closing line names the site.
- An advertisement is written into the dialogue itself [MEASURED, from ASR at 51.6–54.9s]: "I'm gonna create a video on Trendstory.I.O. to go viral and make money on TikTok monetization." It sits in the middle of the lion scene, breaks the story, and its speaker cannot be identified from the frames.
- Whether @Khalidoykq generated this film or reposted another TrendStory user's output cannot be settled from the file [INFERRED]. The account's display name ("Evelyn🇱🇷") has no visible connection to the content, and the same account's other post studied alongside this one is a proven multi-generation repost — the account reads as a distributor of AI animal stories, not a studio.

## What this one does that is new or notable

1. **The ad is inside the fiction.** The tool that generated the film advertises itself three ways at once: a burned-in badge, a line of dialogue where a character announces he will make a TrendStory video to go viral and earn TikTok money, and a spoken closing call to action. The story is the funnel.
2. **The ending is built as a comment trap.** The arc stops at its lowest moral point — rich son rejecting his mother — adds a prophecy ("He'll lose everything"), and then asks viewers to comment to unlock part two. The cliffhanger and the engagement prompt are the same beat.
3. **The plot turn arrives as an in-world object.** A newspaper headline carries the offer, the price, and the customer in one prop; the hero reads it and acts. No narrator explains anything.
4. **The first 22 seconds are wordless.** The magic power is established purely by showing a skeleton turn into a living fish. Speech only starts when the story needs conflict.

## Flags and uncertainties — kept, not fixed

- The ASR's first segment begins mid-word ("done you have destroyed…"); the line's opening is clipped, likely by the voice-activity filter. The true first word or two are not recovered.
- One line is split across the 70s chunk boundary ("Yesterday I had…" / "Nothing, but today I am rich"); it reconstructs cleanly, but it is a chunking artifact.
- Per-segment confidence values repeat identically across segments within each chunk (e.g. no_speech_prob 0.311 for nine straight segments). They read as a logging quirk, not real per-segment confidence, and were not relied on.
- The TrendStory badge is absent from the opening shots (checked at 2s: no badge) and present from roughly the eggs scene onward. Why the opening is clean is not known.
- The hero's design drifts between scenes: no antlers as a fawn, full large antlers in the newspaper scene (~41–45s), small antler nubs at the lion's palace, grown antlered adult at the end. Some of that is story aging, but the newspaper scene's antlers come before scenes where he is small again — the character was not locked across generated clips.
- The in-world prices disagree: the newspaper offers revival for "1 DOLLARS"; the lion's billboard says "A BILLION DOLLARS" for the same thing.
- Who speaks "I gave him the power" (91–97s) is not certain — the mother and the frog are both candidates; the final frog shot suggests a watcher, but the film does not settle it.
- No emotion has been read from still frames; expressions are described only where dialogue confirms them.
