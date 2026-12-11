# Study — clipcraft7, the lemon and the pomegranate (easy life / hard life)

## What it is

An AI-generated cartoon fable about two fruit-headed friends at a crossroads. One sign points to "EASY LIFE," the other to "HARD LIFE." The lemon-headed friend chooses the hard road and means it; the pomegranate-headed friend chooses the easy one and gets every wish granted. The film cuts between the two lives until the rich one ends up empty and asks the worker for a job. The post has no text at all — no title, no caption — the video carries everything [PUBLISHED].

## The numbers

- Posted by @clipcraft7 ("ClipCraft AI", 182,058 followers) on Fri Nov 27 2026, 00:07:14 UTC [PUBLISHED].
- 1,425,577 views / 9,632 likes / 3,176 bookmarks / 392 retweets / 34 replies [PUBLISHED].
- Rates: likes are 0.68% of views; bookmarks are 0.22% of views; retweets 0.03% of views. The bookmark rate is high for this account — about one bookmark for every three likes — which fits a story people save to show someone or re-watch for the moral.
- Same-account comparison: this was posted 32 seconds after the same account's "Princesses dresses - Part 1" (studied alongside this one), which reached 219,311 views with lower rates (0.40% likes, 0.12% bookmarks). This post did about 6.5 times the views and roughly 1.7 times the per-view engagement. Same account, same minute, near-identical length and format: the standalone fable that finishes its story in one post far outperformed the serial Part 1 that ends mid-story [PUBLISHED counts; INFERRED reading].
- Video: 80.67 seconds, 576×1024, md5 `72a2ea1237a75cf1081661b66a3b2d12` [MEASURED].

## Shots and pacing

Shot detection found 17 shots, average shot length 4.74s, median 4.67s, first cut at 4.90s [MEASURED] — about twice the cutting rate of the princesses post from the same night. The extra cuts are the structure: the film alternates between the two friends' lives, so most cuts are also switches of viewpoint, luxury against labour.

## What happens

1. At the crossroads, the lemon says: "Bro, easy money or endless struggle. I'm not even thinking twice. I'll take the hard road. I want something I can actually be proud of."
2. The pomegranate arrives in Dream City: "Welcome to Dream City. Here, every wish can become yours." He wishes out loud: "I want a private island, a helicopter, and a pool made of chocolate." He is shown poolside at a villa, served drinks, grinning.
3. The lemon crosses a rope bridge in the rain and works in a factory: "This is brutal, but I'm not turning back now." A machine breaks down: "This machine is costing me a fortune." He fixes it himself: "There, just one loose bolt. Sometimes the answer is right in front of us."
4. The pumpkin-headed factory owner takes him on: "I need someone like you. Come learn this business. One day, you could run it."
5. Intercut: a servant announces "Your new yacht has arrived, Mr. Vento" [see flag below]. The pomegranate, in a penthouse at night, says: "I got everything I wanted. So why do I feel like I have nothing?"
6. The friends meet again at the factory. "Is that really you? Wait, you own this place?" The lemon answers: "I worked for every opportunity. Now I'm a partner, and I'm still learning every day."
7. The pomegranate admits it: "I thought having everything would make me happy. I was wrong. Can you give me a job?" The lemon hires him on the spot: "You're hired! Tomorrow, six in the morning. Don't be late." Shared laughter ends the film, the two of them in a factory office under a wall clock reading 8:00.

## How the speech works

195 words over 54.56 seconds of actual speech (speech share 0.68 of the runtime), about 214 words per minute measured over speaking time [MEASURED]. All of it is dialogue — there is no narrator. The first line states the whole choice, and after that the two friends mostly speak in alternating turns that answer each other across the cuts: the pomegranate's wishes are answered by the lemon's work reports; "I got everything I wanted — so why do I feel like I have nothing?" is answered two scenes later by "I worked for every opportunity." The moral is never announced by a narrator; each man states his own result, and the hiring scene settles it.

Process note: the full-file ASR pass was OOM-killed on this machine (other work was using the memory), so Checkpoint B ran in three ~30-second chunks merged with time offsets, exactly as the protocol allows. One sentence is split across the 30-second seam ("This machine is costing me a fortune. Nobody — / — can get it running again") and is quoted here joined. ASR confidence was high on all segments (no_speech_prob 0.03–0.14) [MEASURED].

Burned-in captions: the film carries one-word-at-a-time captions, and the wording matches the ASR at every sampled point (BRO, STRUGGLE, TWICE, HERE, CHOCOLATE, FORTUNE, BOLT, BUSINESS, SO, REALLY, LATE all check out) [MEASURED]. Two flags, not fixed: (1) at several mid-shot sample points in the middle of the film the word on screen matches speech from roughly 3–5 seconds earlier, while at the start and end the captions sit right on the speech — the caption timing appears to trail in the middle stretch, or holds words on screen longer there; the sample points are mid-shot frames, so the exact lag is not settled. (2) Names: the captions spell the rich friend's name "BENTO" (frame at ~49s); the ASR hears "Mr. Vento." One of them is wrong and the study does not settle which. The lemon's name is heard once as "Kyo?" (ASR only, ~55s) and appears in no caption sample — also unsettled.

## What this one does that is new or notable

- **The premise is a picture before it is a plot.** The crossroads sign — EASY LIFE one way, HARD LIFE the other — is readable in the first frame, and the first line of dialogue just reads it out loud. A viewer who joins late still gets the whole setup from any frame showing the two of them: white suit and served drinks versus work clothes and a clipboard.
- **Parallel lives instead of a single arc.** Neither friend gets a full story of his own; each one's scenes are short answers to the other's. The cutting does the arguing — luxury shot, labour shot, luxury shot — so the film never has to stop and explain its point.
- **The score is what each man is holding and wearing.** The pomegranate's standing shows as a villa, a yacht, a white suit, an empty face; the lemon's shows as a fixed machine, a clipboard, a supervisor's vest, a partner's title. No numbers, no counters; the ending state of each life is readable from one frame of each.
- **The winner's prize is a job offer to the loser.** The film does not end with the rich friend ruined or punished — he is hired, at six in the morning, by the friend he out-wished. The last laugh is shared, which keeps the moral warm instead of smug, and the final "Don't be late" gives the saved-for-later rewatch a button to land on.
- **Wishes are priced in one sentence each.** "A private island, a helicopter, and a pool made of chocolate" is the entire cost of the easy road, stated once, and the penthouse scene collects on it: "I got everything I wanted. So why do I feel like I have nothing?" Setup and payoff are both single lines, forty seconds apart.

## Maker or reposter

No watermark, logo, or end card appears in any sampled frame [MEASURED]. The account's bio reads "Not Filmed • Prompted • Welcome To The Future" and links a same-named YouTube channel [PUBLISHED] — it presents itself as the maker of prompted videos. That fits this being clipcraft7's own production, but the file itself carries no proof for this specific video [INFERRED].

## Honest limits

ASR is a single Checkpoint-B pass run in chunks (see above); it does not label speakers, so lines are assigned to the lemon or the pomegranate from the pictures and the sense of the exchange. Two names are unsettled (BENTO/Vento; Kyo). The caption-lag observation rests on mid-shot sample frames, not on a frame-by-frame caption track, so it is reported as an appearance, not a measurement. View and engagement counts are an API snapshot at study time and keep moving after it.
