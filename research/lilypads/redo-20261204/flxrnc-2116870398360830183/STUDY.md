# Study — @flxrnc, "Your AI can't make good videos? Give Opus 5.5 these 12 repos" (2116870398360830183)

Redo study, 2026-12-04. Post: https://x.com/flxrnc/status/2116870398360830183

## What the post is

A long text post with a 30-second video on top and a quote-tweet of the author's own earlier article underneath [PUBLISHED]. The text is a giveaway list: twelve free, open-source repos an AI agent (Claude Opus 5.5) can use to make videos — HyperFrames, Blender MCP, Remotion, Remotion Skills, GSAP, Three.js, Blender, ComfyUI, faster-whisper, Hallmark, Impeccable, FFmpeg — each with a one-line plain description and a GitHub link [PUBLISHED]. The pitch line is "Studio quote: $5,000. My cost: $0" [PUBLISHED]. The last line points down: "check the article below, it's my full Opus 5.5 motion design playbook" [PUBLISHED]. The quoted post is her own article post from 2026-09-30, "Opus 5.5 Motion Lab: Make Claude Animate Like a Studio" [PUBLISHED]. So the structure is a funnel: video hooks, list delivers the goods, article takes the deep readers.

The author is Florence (@flxrnc), 6,411 followers [PUBLISHED].

## The numbers

- Views 80,961; likes 975 (1.20% of views); bookmarks 1,865 (2.30% of views); retweets 122 (0.15%); replies 24; quotes 6 [PUBLISHED].
- Bookmarks are 191% of likes — nearly two saves for every like. That is the signature of a reference post: people file it to use later instead of applauding it [INFERRED].
- For scale, the quoted article post did 1,686,244 views and 8,902 bookmarks (0.53% of views) [PUBLISHED]. This video post reached about 1/21 of that audience but at over four times the bookmark rate — a smaller, more intent-heavy crowd [MEASURED from the two published counts].

## The video, beat by beat

30.06 s, 1920×1080, 60 fps, h264 + AAC, md5 `1bfe4e4ad6f9c37d985f714109a8ca0f` [MEASURED]. One locked scene throughout: a dark stage with a wood floor, light rays from above, and a small pink rounded mascot standing center-bottom. Nothing about the set ever changes; only the card in the middle changes [MEASURED from the shot grid].

- 0–5.5 s: a gold title card, "OPUS 5.5 MOTION STUDIO — SET 01," spotlit like a prize. The mascot looks up at it [MEASURED].
- ~2.5 s onward: collectible cards start flipping in, one at a time, each styled like a trading card with a rarity label, a star count, the repo name, and a one-line description that matches the post text ("Captions from any voiceover" for faster-whisper, "Encode, inspect, ship the MP4" for FFmpeg) [MEASURED from frames].
- The pulls run in an escalating rarity order: RARE (remotion-dev/skills, blender/blender), then a run of EPIC cards (faster-whisper, GSAP, mcp-for-blender, hallmark, FFmpeg, remotion) at roughly 1.5 s each, then LEGENDARY (impeccable, ComfyUI) [MEASURED from frames].
- ~20.9–30.0 s: the last and longest-held card is the gold MYTHIC pull — heygen-com/hyperframes, "Write HTML, render video. Built for agents." The mascot's face ends in a crying-laughing expression under it. The card counter visible on the cards runs to 12/12, so the twelfth repo is the jackpot [MEASURED from frames].
- The mascot's face is the only performance: mouth open in surprise on the early pulls, smiling mid-run, starry-eyed at ComfyUI, overwhelmed at the final pull. Its reactions get bigger as the rarity climbs [MEASURED from frames across the grid; expressions read across sequences, not single stills].

## Shot numbers — read with a flag

The detector reports 11 shots, average shot length 2.73 s, median 1.57 s, first cut 5.5 s [MEASURED]. Those "shots" are not camera cuts. The camera never moves and the scene never changes; the detector fired on the card flips, because the center of the frame changes abruptly each time. Treat the count as a count of card-reveal events (title card + pulls + the held final card), not of edited shots [MEASURED — verified against the grid, where set, mascot position, and lighting are constant in every frame].

## Sound

One ASR pass (Checkpoint B, distil-large-v3, VAD on) found exactly one utterance: "Thank you." at 2.22–2.88 s — 2 words, 0.66 s of speech, 2.2% speech share, language English at 0.91 probability [MEASURED]. There is no narration and no other speech; the rest of the track is continuous music (mean volume −17.4 dB) [MEASURED]. The lone "Thank you" is flagged, not explained: it is most likely a sampled voice inside the music track, but that is not proven [INFERRED]. A words-per-minute figure would be meaningless for two words, so none is quoted. There are no burned-in captions; the cards themselves carry all the text, and their wording agrees with the post text's descriptions [MEASURED].

## Maker or reposter

Maker [INFERRED, strongly supported]. The video is the demo for the exact stack the post lists — the post says "The exact stack behind this video, all from code" [PUBLISHED] — and the post funnels to her own long-form article with the full process. The card art, mascot, and "SET 01" branding match her established code-rendered motion work. Nothing in the post is credited to anyone else, and the repos are credited by name on every card [MEASURED].

## What this one does that is new or notable

- It turns a link list — the most save-bait format on the platform — into a gacha pack-opening. Each repo is a card pull, and the rarity ladder does the ranking work a listicle would do with numbers or bold text: the author's real #1 pick (HyperFrames, listed first in the text) is held back in the video and revealed last as the gold MYTHIC card, held on screen for the final 9 seconds.
- The video and the text disagree on order on purpose [INFERRED]: the text gives the goods immediately (the list is the value), while the video runs the same twelve items as suspense. A viewer who only watches still learns the stack exists; a reader who only reads still gets every link.
- The mascot is a stand-in for the viewer. Its escalating reactions tell you how impressed to be at each tier, so the ranking is performed, not stated.
- The whole post is a trailer for a text article, and the numbers show the division of labor: the article is the save magnet at scale (8,902 bookmarks), this post is the higher-rate save (2.30% of views) in front of a smaller crowd.
