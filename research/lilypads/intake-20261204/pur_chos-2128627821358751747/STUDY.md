# Study — Pur_chos, the donut girl who squeezed herself dry (no post text)

Post: https://x.com/pur_chos/status/2128627821358751747
Studied 2026-12-04 from the downloaded video, a frame grid (1 frame every ~5 s), and one Checkpoint-B ASR pass (distil-large-v3, in this folder as asr_B.json).

## The post as published [PUBLISHED]

- Author: @Pur_chos. The post has **no text at all** — the video is posted bare, with no title, no summary, no hashtags.
- Numbers at fetch time: 161,848 views, 1,518 likes, 560 bookmarks, 56 retweets. Posted 2026-12-03 23:09 UTC.
- Video: 121.35 s, 720×1280 (vertical), 30 fps, H.264 + AAC [MEASURED via ffprobe]. Artifact md5 `542818f520a85d89892808a9cddfd5f1`.

## What the video is

A melodrama played by people with baked goods for heads, in a glossy 3D cartoon style. Jill is a jelly donut: her head is a ring donut with purple jam in the middle. Her boyfriend (a plain bagel head; the ASR renders his name inconsistently — see flags) is poor with her in a cold little trailer. The secret the film opens on: the jam in his breakfast oatmeal is hers. She squeezes filling out of her own head into his food, and he must never know. He leaves for the city promising to come back for her, gets rich and famous, and marries a glamorous rival, Glenda. Jill crashes the wedding, collapses, and wakes in hospital as a wrinkled, emptied husk — she has quite literally given herself away. A doctor tells her empty can be refilled: thirty days to a whole new her. The film ends on her turning that promise into a threat.

An earlier film from this same account studied in this intake (the mother who gave her eyes, #291 in the parent ledger) used the same engine — a woman gives parts of her own body to someone she loves — but there the gift was a single act. Here the giving is daily, hidden, and it visibly uses her up.

## How it is built, beat by beat

1. **The secret, stated first (~0–10 s).** Voice-over, before anything else: "He can never know what's in his oatmeal. Never." We see her holding her own head over a pot, jam pouring out. The premise and its price are on screen inside ten seconds: her body is the food budget.
2. **Poverty and the lie (~10–20 s).** "We're flat broke. We can't even pay the heat." He asks where the food came from. "Neighbor. Don't sweat it." The lie is small and kind, and the audience already knows the truth.
3. **The promise (~20–29 s).** "Tomorrow I'm hitting the city. When I make it big, I'm coming back for you. I swear."
4. **Six months of silence, then the phone (~29–49 s).** "Six months. Not one call." She sees his post on her phone: a crowned, gold-chained version of him announcing "Marrying Glenda Saturday," with a "Smash that like and share it" caption — he is an influencer now. Someone tells her "Don't show." She answers: "Watch me."
5. **The wedding crash (~50–79 s).** Security lets "the day old donut" in. The reveal is staged as his realisation, not hers: "Jill? You put yourself in my oatmeal?" Glenda: "Babe, you ate her?" Jill claims him ("Get your sticky hands off my husband"); Glenda orders the guests to film the scene for posting; Jill reminds him — "You promised" — and he answers, "Never seen her." The couple leaves ("Let's bounce, babe"). Her last line of the act: "I gave you everything."
6. **Collapse and the mirror (~80–99 s).** "She's running on crumbs." Hospital. She is shown a mirror: "It's not me. That can't be me." Her head is now grey, wrinkled, and caved in. Then the plain summary: "I squeezed myself dry for him. And he married Glenda."
7. **The doctor's offer (~99–115 s).** The cracker-headed doctor: "You're not broken. You're empty. And empty can be refilled. Thirty days. A whole new you. Save this. You'll need it." Then a planted secret: he is also Glenda's doctor — "Trust me, that glaze is hiding plenty."
8. **The button (~117–121 s).** Jill, still in the hospital bed, holding the doctor's book: "Thirty days? Then they're going to choke on me." Last spoken words: "Follow me."

## Premise, price, and the count

- The premise is stated in the first line and priced in the first picture: the jam is her. Every later beat spends from that same account.
- There are two numbers, and they do opposite jobs. **Six months** measures the betrayal (the length of his silence). **Thirty days** measures the comeback (the length of her repair), and it is said three times — by the doctor as a prescription, then by her as a countdown. The sequel is promised as a date, not a plot.
- The visible score is her body. Full, glossy, jam-heavy donut at the start; a deflated grey husk in the hospital mirror. No counter is needed — the audience has been watching the balance drop every time she feeds him.

## Speech

- 221 words in 121.35 s ≈ **109 words per minute** across the full runtime [MEASURED from asr_B.json] — slow for this intake, because the lines are short and separated by held reaction shots. All of it is acted dialogue plus the two-line voice-over at the open; there is no narrator carrying the story.
- Almost every line is a move: a lie ("Neighbor. Don't sweat it."), a promise ("I'm coming back for you. I swear."), a denial ("Never seen her."), a claim ("Get your sticky hands off my husband"), a threat ("Then they're going to choke on me").

## Caption cross-check — flags, not fixes

The video has burned-in captions throughout. Most sampled captions match the ASR wording ("Come in, babe.", "Jam, Jill, we're flat broke.", "Not one call.", "Smash that like and share it", "She's running on crumbs.", "I squeezed myself dry for him.", "Thirty days. A whole new you."). The mismatches below are recorded, not corrected:

- The phone announcement: the on-screen post reads "Marrying Glenda Saturday." ASR heard "Big Jill, Mary and Glenda Saturday" — garbled; the screen text is the reliable version.
- The mirror line: caption reads "That's not me." ASR heard "It's not me." / "That can't be me."
- The doctor's first line: caption reads "You're not broken." ASR split it into "You're not bad." plus a stray fragment "broken." The caption is right; the ASR is wrong here.
- The boyfriend's name: ASR renders it as "Phil" once (~3 s) and "Bryce" twice later ("Six months, Bryce", "Bryce, you promised"). One of these is a mis-hearing; the frames sampled do not settle which, so the study does not pick one.
- "That oatmeal you scarfed" (caption) vs ASR "That oatmeal you scarf down every…" — ASR trails off mid-line; the caption wording differs slightly.

## Things worth copying

1. **Open on the secret, not the situation.** The first line tells the audience the one thing the hero must never learn. Every ordinary scene after that (breakfast, a neighbour story) plays as suspense because the audience knows what he is eating.
2. **Make the sacrifice a repeated daily act, not one big gesture.** She does not give once; she feeds him every morning. That is why the ending body works — the audience has watched the cost accumulate without a single number.
3. **Deliver the betrayal through the character's own feed.** He does not write or call; she finds the wedding announcement as a public post, complete with an engagement-bait caption. The fame that replaced her is shown in the same shot as the news.
4. **Let the villain's side turn the confrontation into content.** Glenda's response to the crash is "film this, post it" — the cruelty is priced in her own values, no speech needed.
5. **End on a number the heroine repeats back as a threat.** The doctor's "thirty days" is care; her "Thirty days? Then they're going to choke on me" is a promise. Same words, new owner — and a spoken "Follow me" to close the funnel.

## Honest scope

- I studied the video file, the 5-second frame grid, and one ASR pass. Captions were cross-checked at the sampled frames only; the name inconsistency above is left open on purpose.
- The doctor's hint about Glenda ("that glaze is hiding plenty") points at a later episode; whether a part 2 exists, and whether the thirty-day return is ever shown, I did not verify.
- Character naming beyond Jill and Glenda rests on the ASR, which proved unreliable on names in this video.
