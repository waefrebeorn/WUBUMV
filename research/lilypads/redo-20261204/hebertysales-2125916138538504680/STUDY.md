# Study — @HebertySales, "They stole the gold tung tung!" (2125916138538504680)

## What this is

A 62.5-second wordless AI "brainrot" crime story. Two thieves — an orange cylinder-headed man and a green broccoli-headed man — smash a museum case and steal a golden statue of Tung Tung Tung Sahur, the wooden-log brainrot character. The rest of the video is the fallout: one thief gets rich, the other goes to prison, trains, escapes, and takes revenge. There is no dialogue and no narration; the whole plot is carried by pictures, in-world text, and music. [MEASURED][INFERRED]

- Post text: "They stole the gold tung tung!" [PUBLISHED]
- Posted: Thu Nov 26, 2026, 11:34:39 UTC, by @HebertySales (65,197 followers) [PUBLISHED]
- Video: 62.55 s, 576×1010, 30 fps, H.264 + AAC, md5 `5b98a0e09f3fff29468cb8197ccf546c` [MEASURED]

## The numbers

- Views: 424,537 [PUBLISHED]
- Likes: 1,728 — 0.407% of views [PUBLISHED][MEASURED]
- Bookmarks: 513 — 0.121% of views; 29.7% of likes [PUBLISHED][MEASURED]
- Retweets: 95 (0.022% of views); replies: 7; quotes: 4 [PUBLISHED][MEASURED]

For scale: this post was published 38 seconds before its pair post (the Tung Tung builder video, 2125916296529223995) and pulled 48.4× that post's views (424,537 vs 8,767). Its like rate is actually lower (0.407% vs 0.787%), so the crime story won on raw reach, not on how much each viewer liked it. The bookmark-to-like ratio (29.7%) is the stronger of the pair, which fits a plot video people save to rewatch or show someone. [MEASURED][INFERRED]

## The story, beat by beat

Timings are from 1-second frame sampling; treat them as approximate to about a second. [MEASURED]

1. **~0–3 s — the smash.** A grand museum hall, red banners, blue arched ceiling. The orange thief raises a sledgehammer over a glass case; the broccoli thief stands beside him rubbing his hands. Inside the case is a golden statue on a marble plinth. The plaque reads "Gold Tung Tung Sahur." They break the glass.
2. **~3–10 s — the grab and the chase.** The pair run through the hall carrying the statue while green police officers chase them. The orange thief ends up on the floor with officers standing over him; the broccoli thief gets away with the statue.
3. **~11–14 s — the fence.** The broccoli thief sells the statue to a human man behind a wood-and-glass counter in a trophy-lined office. A black money bag changes hands.
4. **~14–17 s — the payoff.** The broccoli thief, now in a fur-trimmed royal robe and gold chains, lounges on a couch buried in stacks of cash, drinking and celebrating.
5. **~17–23 s — prison training.** Cross-cut to the orange thief in an orange jumpsuit in a cell, doing push-ups, sit-ups, and dumbbell curls, growing muscles and tattoos. A wanted poster on the cell wall reads "WANTED — DEAD OR ALIVE — EVIL BROCCOLI — REWARD $300,000." He punches through the cell wall and escapes.
6. **~24–31 s — the car.** The robed broccoli thief walks into a dealership signed "Brainrot.TV — LUXURY CARS," pays an orange-headed salesman, and drives off in a yellow Lamborghini, laughing behind the wheel.
7. **~31–39 s — the roadblock.** The escaped prisoner chops down a tree beside a forest road; it falls across the lanes. The yellow Lamborghini arrives and stops at the log.
8. **~40–49 s — the confrontation.** The broccoli thief gets out, at one point kneeling by the log while the prisoner watches. A fight follows; the broccoli thief ends up face-down on the asphalt, and the prisoner drives away in the Lamborghini.
9. **~50–57 s — the law arrives.** Police cars with flashing lights pull up around the broccoli thief's body on the road; officers stand over him.
10. **~58–62 s — the cell ending.** Behind jail bars sit the broccoli thief (now in an orange jumpsuit), a purple ape-like character, and others, while a banana-headed guard stands outside. The video fades to black over the last ~0.8 s.

The structure is a complete crime-and-punishment arc in one minute: theft, split fates, training montage, revenge, arrest. Each half mirrors the other — the free thief's luxury scenes (robe, cash, Lamborghini) are answered by the prisoner's cell, wanted poster, and roadblock. [INFERRED]

## How it is made

- **Cutting.** The shot detector (PySceneDetect via shot_grid.py) reported only 8 shots, ASL 7.81 s — that count is wrong against the frames and should not be trusted. The detector merged whole scenes together (it put the pawnshop and the car showroom inside single "shots"). From the 1-second sampling, the video has roughly 16–20 distinct setups, an ASL around 3.1–3.9 s, with a new location or camera setup every few seconds. Flag: shot statistics here are estimates from frame sampling, not detector output. [MEASURED]
- **Transitions** include motion-blur wipes (around ~10 s and ~27 s) and at least one near-black frame (~21 s) between the money scene and the prison scene. [MEASURED]
- **Speech: effectively none.** One Checkpoint-B ASR pass (distil-large-v3, VAD on) found zero segments. A gain-boosted re-check (+18 dB) found exactly one word — an "Oh!" exclamation at 8.14 s, during the chase — 0.46 s of speech in 62.5 s (0.7% share). WPM is therefore not a meaningful number for this video; it is a music-and-sound-effects piece (audio mean volume −17.0 dB, max −0.5 dB). [MEASURED]
- **No burned-in captions** anywhere — there is nothing to cross-check ASR against. The readable text is all in-world: the statue plaque, the wanted poster, and the "Brainrot.TV" dealership signage. The plot points that matter most (what was stolen, who is wanted, the $300,000 reward) are delivered by that in-world text, not by any voice. [MEASURED]
- **Characters** are established brainrot figures rendered in a glossy 3D style: Tung Tung Tung Sahur appears only as the golden statue; the broccoli and orange-cylinder thieves are recurring-style brainrot characters. Consistency of the two leads holds across all scenes — same faces, same black thief outfits, then costume changes (robe, jumpsuit) that mark the story's time jumps. [MEASURED][INFERRED]

## Maker or reposter?

Unsettled, leaning aggregator. [INFERRED]

- No watermark or channel bug appears in any sampled frame. The only brand on screen, "Brainrot.TV," is a fictional business inside the story (the car dealership), not an overlay credit. [MEASURED]
- The account's bio — "Behavioral sales for high-level designers" — has nothing to do with brainrot videos, which is a mismatch consistent with an account posting bought or aggregated content outside its stated niche. It is not proof either way. [PUBLISHED][INFERRED]
- This post and its pair were published 38 seconds apart, which looks like batch uploading of finished pieces rather than one-at-a-time original posting. [PUBLISHED][INFERRED]
- The glossy, character-consistent, multi-scene output is factory-grade brainrot production; whether HebertySales runs that factory or reposts its output cannot be settled from the post alone. [INFERRED]

## What is new or notable here

- **A full revenge plot with zero words.** Most wordless brainrot clips are single gags. This one runs a two-track story — winner and loser cross-cut against each other — and lands a beginning, middle, and end in 62 seconds. The wanted poster inside the prison cell does double duty: it tells the prisoner (and the viewer) exactly what the revenge is worth, in dollars, mid-video. [MEASURED][INFERRED]
- **In-world text as the narration.** The three facts the plot turns on — the statue's identity, the reward, the dealership — are all read off props and signs inside the scenes. A viewer who never hears a word still gets the whole story. [MEASURED]
- **The pair-posting pattern.** This heist video and the gentle Tung Tung building video posted 38 seconds later are a matched set about the same character — one violent and plot-heavy, one calm and process-only. The plot video took 48× the views. Posted together, they read as a small programming block testing both registers of the same character at once. [PUBLISHED][INFERRED]
- **Bookmark share (29.7% of likes)** is high for a wordless comedy clip and fits the "complete story" shape: people save finished stories more than fragments. [MEASURED][INFERRED]

## Flags kept, not fixed

- The shot detector's output for this video (8 shots, ASL 7.81 s) is unreliable; scene counts above are estimates from 1-second frame sampling. [MEASURED]
- ASR's standard pass found no speech; only the boosted check found the single "Oh!" — there may be other buried shouts or effects under the music that neither pass could separate. The finding is "no dialogue," not "no vocal sound at all." [MEASURED]
- The purple ape-like character in the final cell is not identified; nothing in the video names it. [MEASURED]
- Maker vs reposter cannot be settled from this post (see above). [INFERRED]
