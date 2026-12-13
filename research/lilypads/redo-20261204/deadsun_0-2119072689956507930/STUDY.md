# Study — deadsun_0, "Is YuE2 good enough to make me cancel Suno?" (status 2119072689956507930)

**What it is:** a 14.4-second video clip posted as evidence in a tool test. Dead Sun is trying YuE2, an open-source AI music generator he runs on his own machine, and asking in public whether it is good enough to replace his paid Suno subscription. The video is the "short example" he mentions: a black-and-white close-up of a woman singing straight into the camera. This is not a finished music video — it is a test render attached to a written verdict. [PUBLISHED — the post text; INFERRED — that the clip is a YuE2 output, which is his claim, not something the file can prove]

**Source:** https://x.com/deadsun_0/status/2119072689956507930 — posted by @deadsun_0 ("Dead Sun", 2,132 followers) on Sat Nov 07, 2026, 14:21:14 UTC [PUBLISHED]. His bio: "Making weird, beautiful, funny music moments with AI. Sharing tips along the way." [PUBLISHED]

## The numbers

- Views: 1,740 / likes: 55 (3.16% of views) / bookmarks: 8 (0.46%) / retweets: 1 (0.06%) / replies: 13 / quotes: 0 [PUBLISHED, via FxTwitter at study time]. The reply count is high next to the like count — 13 replies on 55 likes — which fits a post that asks the audience a direct question.
- Duration: 14.44 s [MEASURED]. Size: 1920×1080 landscape, 24 fps [MEASURED]. File: 19,432,421 bytes, md5 `953f53c0d7e8143506209fe55337e348` [MEASURED].
- Shots: shot-based sampling found 5 shots, average length 2.88 s, median 1.46 s, first cut at 1.46 s [MEASURED]. In practice the five "shots" are jump cuts inside one continuous setup — same face, same framing, slightly different head positions — plus one long middle stretch (4.17–12.33 s) that holds the performance. There is a brief double-exposure/ghosting effect on the face around 8 s [MEASURED from sampled frames].

## What happens

1. **The face is already there.** The clip opens mid-performance: a woman with smeared dark eye makeup, dark lipstick and messy dark hair fills the frame, singing at the camera. No intro, no title, no build-up — the first frame is the whole act.
2. **Three jump cuts in the first four seconds** (at ~1.5 s, ~2.7 s, ~4.2 s) step the head position and expression forward while the framing never changes. It reads as edited takes of one performance rather than a moving scene.
3. **The long middle hold (~4–12 s).** She keeps singing to camera; around 8 s her face briefly doubles in a ghost overlay, the one visual effect in the clip.
4. **Wind-down (~12.3–14.4 s).** A last short segment: her gaze drops away and the singing stops. The clip ends without a card, logo or credit.

There are no burned-in captions anywhere in the video, so there was nothing to cross-check the transcript against [MEASURED].

## How the speech works

- The audio is sung, not spoken: 33 words across 3 ASR segments, ≈166 words per minute measured over speech time only (speech fills 11.94 s of the 14.44 s, an 83% share) [MEASURED, Checkpoint-B ASR]. That is a normal singing pace; the number is a description, not a lever.
- The three lines build one small paranoid picture, in order: barricade the house ("The doors check the windows and pull the blinds"), wait and watch the clock ("I check the clock wondering why he'll pull this time"), then hide ("I have a feeling the necromancers outside and I'm just trying to stay quiet"). Each line adds a fact — a locked house, an expected visitor, a reason to stay silent. Nothing is demanded, refused or bargained; it is a song lyric doing scene-setting, and the hunted look of the performer matches the words.
- **Flags, not fixed:** this is ASR on sung vocals, the least reliable case. "The doors check the windows" is very likely a mishear of an imperative like "lock the doors, check the windows"; "why he'll pull this time" and "the necromancers outside" (grammar suggests "the necromancer's outside") are also doubtful as written. The transcript is kept exactly as the recogniser produced it. The ASR file logs the same no_speech_prob (0.066) and avg_logprob (−0.183) on all three segments, so per-line confidence cannot be separated from this output; the overall language probability was 0.97.

## What the post text does

The writing around the clip does as much work as the clip. It opens with a question a working maker would actually ask — is the free local tool good enough to cancel the paid one? Then it gives an honest mixed verdict ("Parts of some songs sound great, while others are downright horrible") and adds a warning aimed at other makers: the cover feature is cool, but covering songs that are not yours raises a copyright problem. The post is a public audition: claim, evidence, doubts, and a legal caveat in one package.

## What this one does that is new or notable

- **The video is evidence, not the product.** Most posts in this queue are finished pieces asking for attention. This one is a 14-second proof clip inside an argument about tools, and the discussion it wants is in the replies — which is where its engagement actually sits (13 replies vs 55 likes).
- **He posts the bad with the good.** Saying parts of the output are "downright horrible" in the same post as the demo costs him nothing and buys trust; the clip is short enough that a viewer can judge the claim themselves in one watch.
- **A maker warning other makers.** The copyright note about covers is the most useful sentence in the post for anyone making AI music: the cover feature tempts you to re-sing other people's songs, and he flags the risk before someone learns it the hard way.
- **One-setup performance as a test format.** A single face, one framing, jump cuts — for judging a vocal generator that is the right austerity. There is nothing on screen to hide behind, so the voice carries the whole verdict.

## Maker or reposter?

Almost certainly the maker [INFERRED]. The text is first-person and specific ("I've been testing it locally"), the account's stated purpose is making AI music and sharing tips, and there is no watermark, logo or credit on the video [MEASURED]. Whether YuE2 actually generated this audio cannot be verified from the file — that part rests on his word [PUBLISHED as his claim].

## Honest limits

- The plot/performance read comes from shot-based frame sampling plus the ASR transcript; a 14-second clip leaves little room to miss beats, but facial-expression judgements were deliberately not made from stills.
- ASR on sung vocals is unreliable in the places flagged above; the lyric wording should not be quoted as exact.
- View and like counts are a snapshot from study day, 2026-12-04, and X views are impressions, not individual people.
- Same-account comparison: his prompt-sharing reply posted the next day (SOURCES, this wave) drew 177 views and a 0.56% like rate against this post's 1,740 views and 3.16% — but that item is a reply, which structurally gets less distribution, so the gap says more about post type than quality.
