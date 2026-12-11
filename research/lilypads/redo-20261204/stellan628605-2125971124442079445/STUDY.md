# Study — @Stellan628605, "the apology flowers - roblox animation"

Post: https://x.com/Stellan628605/status/2125971124442079445
Posted: Thu Nov 26, 2026, 15:13:09 UTC [PUBLISHED]
Redo study, 2026-12-04. Sources in this folder: fx.json (FxTwitter API record), video.mp4, shots.json + grid_shots.jpg (shot detector output), asr_B.json (merged ASR), chunks/ (per-piece ASR inputs and outputs).

## What the post is

A 147-second Roblox animation with a single first-person narrator telling a complete short story. The post text is a plain label — "the apology flowers - roblox animation" — no caption copy, no thread, no link [PUBLISHED]. It was posted about 25 hours after the same account's "You Come Back As An Animal" (companion study, stellan628605-2125591122441617460), in the same format.

## Published numbers [PUBLISHED]

- Views: 1,174,538
- Likes: 18,469 — 1.57% of views
- Bookmarks: 5,029 — 0.43% of views, 27.2% of likes
- Retweets: 734 — 0.06% of views
- Replies: 103 — 0.009% of views
- Quotes: 63 — 0.005% of views

About 9x the views of the previous day's post from the same account, at a lower like rate (1.57% vs 2.88%) — the views measure how far this one travelled, not stronger approval. Bookmarks at 0.43% of views sit right at the ~0.4% median seen across this research, while the previous day's post saved at 0.64%. Replies and quotes are still tiny next to views: people watched and saved, they did not discuss.

## The file [MEASURED]

- Duration 147.03s; 1080×1920 (9:16); ~60 fps (r_frame_rate 60/1, average ≈59.99); H.264 + AAC; 82,339,514 bytes; md5 `65db6095224db131b9a3a49186f7f78e`.
- The companion post a day earlier is 3:4 (1080×1440); this one is vertical 9:16.

## What happens, beat by beat (from ASR transcript + frames)

1. **The rule (0–37s).** In this world, every time you hurt someone, a flower grows on your skin — you can't hide what kind of person you are. Small mistakes (a stepped-on toe, a forgotten birthday) grow little daisies on your knuckles that fade in a day or two. Really breaking someone's heart grows a thick thorny rose on your neck. The only way a flower falls off is a true apology, and the person has to forgive you; if they don't, the flower stays forever. The narrator — a grocery delivery kid who goes to every house in town — has zero flowers and is extremely careful. His neighbour Mr. Gable is covered head to toe in dark purple orchids and black roses, wears long coats and scarves in summer, and the whole town avoids him; nobody knows what he did.
2. **The accident (37–74s).** One rainy Friday the kid delivers a heavy box of canned soup to Gable's porch, slips on the wet wood, and the box crashes through Gable's front window. He freezes, waiting for the tingle and a giant weed on his arm. Nothing happens — his skin stays totally clear. Gable comes out, looks at the broken glass, and quietly starts picking up the cans. The kid notices Gable's hands: dark orchids wrap his fingers like vines, but they look old and dried out. "Don't worry about it, kid."
3. **The puzzle (74–93s).** The kid runs home unable to stop thinking: he broke the window, it caused damage, "the rule never fails." Then he remembers his science teacher's point — a flower only grows if the person you hurt actually feels hurt. If they don't care, nothing happens. Gable didn't care about his house. "He didn't care about anything."
4. **The question (93–111s).** Next week's delivery: Gable is on the porch. The kid looks closely at the black roses on his face and blurts out, "Who did you hurt?" — then claps a hand over his own mouth: that was rude. A tiny daisy pops up on his wrist. Gable looks at it and smiles "a sad, tired smile." "Nobody," he says. He rolls up his sleeve: the vines aren't growing out of his skin, they're growing into it. "My wife was very sick."
5. **The reveal (111–128s).** The wife was in a lot of pain and angry at the world; she hurt everyone she talked to. The flowers on Gable's arms were never his mistakes. "If you love someone enough, you can take their apologies for them. You can carry their garden." He had taken all of her flowers so she could pass away in peace. "He wasn't a monster. He was the kindest person in town."
6. **The ending (128–147s).** The kid picks the daisy off his own wrist, touches a black rose on Gable's hand and says "I forgive you" — it wasn't his flower, he just wanted to say it. The rose shrivels and falls to the porch as dust. Gable stares at his hand, eyes wide. The kid runs back to town: Gable has a lot of apologies left, "and we had a lot of forgiving to do."

The story's engine is a visible score worn on the body: guilt is flowers on skin, readable in every frame, and the whole town reads Gable's coverage as proof he is the worst person alive. The twist re-reads the same visible evidence — the flowers grow inward, they are someone else's, carried on purpose. The mechanism that resolves it (forgiveness makes a flower fall, even from a third party) is set up in the first 18 seconds and only used in the last 10.

## Speech [MEASURED]

- ASR: Checkpoint B (distil-large-v3), run in chunks because full-file and parallel runs were OOM-killed on this box — pieces: 0–18.5, 18.5–37, 37–55.5, 55.5–74s as ~18.5s pieces, 74–111s as one 37s chunk, 111–129 and 129–147.03s as ~18s pieces, each in a fresh process, merged with offsets into asr_B.json. Chunking is noted in the file.
- Language: English, per-piece language probability 0.968–0.993.
- 51 segments, 652 words, speech time 139.2s of 147.03s = 94.7% speech share. WPM over speech time only: 281.
- The narration is near-continuous, and the burned-in captions advance word by word at the same pace (visible in grid_shots.jpg), which matches the high WPM. Treat the WPM as approximate: VAD segment spans include short pauses.
- ASR quality: clean overall and consistent with the burned-in captions. Known artifacts: many sentences are split across chunk seams (18.5s, 37s, 55.5s, 111s, 129s); inside the 55.5–74s piece one phrase is garbled — "He just, and started picking up the cans" — a word or two is lost there and has not been guessed. Two pieces (37–55.5s and 55.5–74s) each came back as one long segment, so their internal timing is coarse.
- Per-segment confidence values (avg_logprob, no_speech_prob) take only 8 distinct values across all 51 segments — they repeat heavily and are not relied on here.
- Whether the narrator voice is a person or synthetic TTS cannot be settled from the transcript and was not assessed by listening in this study. Flagged, not claimed.

## Shots [MEASURED, with verification — detector partly unusable]

- Detector (PySceneDetect AdaptiveDetector via shot_grid.py): 101 shots, average shot length 1.45s, median 1.40s, first cut at 2.03s.
- Verification against frames shows the detector overcounts on this video. In the window 44.0–45.2s it claims cuts at 44.27, 44.57 and 44.87s; the frames show one continuous shot (the delivery kid carrying a tray in the rain, camera pushing in slowly) up to a single real cut at ~44.87s to a close-up of feet on wet steps. Two of the three claimed cuts are false splits of a push-in. A second dense cluster (cut at 71.0s) did check out as a real boundary.
- Frame-based estimate: the true count is lower than 101 — roughly 85–95 shots, average shot length around 1.6s. The detector's headline numbers are flagged as unreliable for this post; the estimate is mine from spot checks, not a full recount.

## Maker vs poster

- Account: @Stellan628605, display name "Stellan", joined 2026-03-20, 36,042 followers, 812 following, empty bio, no banner [PUBLISHED].
- No watermark, handle, logo, or credit appears in any sampled frame of the video [MEASURED]. The post text itself labels the work a "roblox animation."
- Same production template as the account's post from the day before: blocky Roblox-style 3D, one first-person narrator, word-by-word burned-in captions, ~2.4-minute story, late reveal that re-reads evidence shown early. That points to one production pipeline behind both [INFERRED], and Stellan reads as the maker/channel of origin rather than a reposter.
- Flag: with no in-video credit and an empty bio, a repost cannot be ruled out from the files alone. Nothing in the video points to any other source.

## Flags kept

- Detector shot count overcounts on push-ins; use the frame-based estimate, not the raw 101.
- One garbled ASR phrase ("He just, and started picking up the cans") left as-is; the lost word was not guessed.
- ASR wording at chunk seams and inside the two long single-segment pieces is less precisely timed than the rest.
- Narrator voice origin (human vs synthetic) not assessed.
- Maker attribution is inferred from template match and posting pattern, not from any credit in the file.
