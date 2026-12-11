# Distill — Atlas Cloud: "AI Fruit Drama in 2026: Make a Series That Keeps Its Cast"

URL: https://www.atlascloud.ai/blog/tips/ai-fruit-drama — DO-OVER section 2, item 97 (read-and-distill). Retrieved in full on the plain-fetch route 2026-12-05; page.txt saved alongside.

## WHAT THIS IS

A vendor how-to from Atlas Cloud (a hosted Seedance 2.5 reseller) that does two things: it documents how the AI fruit drama format changed in November 2026, and it walks through shooting a three-episode wedding-revenge series ("The Bride He Underestimated") from one set of character reference images. The craft value is the full worked prompt and the continuity rules; the trend history and the five plot seeds are also usable. [PUBLISHED]

Format history as the article tells it: NBC News reported (March 24, 2026) that one TikTok account began posting a strawberry's affair with her eggplant boss in February 2026. Fruit Love Island (AI.Cinema021, a Love Island parody, lead banana "Bananito") then drew 3.3M+ followers in 10 days with daily episodes. In November 2026 the plots shifted from dating shows to family sagas and rags-to-riches revenge — one November 8 episode put a price tag on every character's forehead ($12 for a broke banana, $1,000,000 for a rich boss); a Spanish-language series ran the same poor-to-mansion arc November 15. The biggest clip they found that month (15.5M plays) wasn't fruit at all — its leads were a lipstick and a nail polish bottle. [PUBLISHED]

On templates: CapCut's most-used fruit template ("Ai fruit story", up April 11, 2026, 30,397 uses by Nov 17) is one fixed 28.5-second clip. None of the November hits carried a template link — recurring characters, new sets each episode, minute-long plots. The hits are cast-and-generate, not template fills. [PUBLISHED]

## THE USEFUL CONTENT

**Cast first, once, as reference images.** Before writing any episode: one character per image, full body, plain gray backdrop; the model copies the outfit, so dress them for the whole series, shoes included. Use one character (here the strawberry bride) as the style reference for the whole cast so everyone shares one 3D look. Give every lead a different color — their first groom was a banana and next to a golden pear "the two read as the same guy"; a deep purple plum fixed it. Make the set an image too: the venue reference holds the arch, chairs and sunset constant across episodes. [PUBLISHED]

**The episode prompt structure (Seedance 2.5, verbatim in page.txt).** A cast paragraph naming each character by @Image tag with the outfit repeated in parentheses — "the strawberry bride from @Image1 (white satin mermaid wedding gown, long veil, long red hair)" — plus who is allowed on screen ("Seated guests are only soft, blurred fruit people in the background; nobody else comes forward. The officiant is never shown, only heard."). Then five timed beats with hard cuts: [0-3s] wide establishing, [3-5s] close two-shot, [5-9s] the reveal line, [9-12s] reaction + prop event (bouquet falls), [12-15s] extreme close-up held to the last frame. Dialogue sits in quotes inside the beat: `She says: "Stop! I'm pregnant… with his baby."` A closing props/music paragraph pins continuity: "the bride's bouquet falls only once and stays on the ground; the bridesmaid's peonies stay in her other hand; no readable text anywhere. Dramatic soft string music under the dialogue, a sharp sting when the bouquet falls." [PUBLISHED]

**The two habits the authors credit most:** "Every shot line repeats the outfit next to the name, which keeps faces from drifting between cuts. Each beat gets its own time range and a hard cut, so 15 seconds play as five shots. Lines in quotes come out word for word." [PUBLISHED]

**Settings that matter:** 9:16, duration fixed at 15 with Auto OFF (on Auto the model picks the length and the timed shots break), Audio ON so lines are spoken with the mouth movements. Generate silent (Audio off / generate_audio false) only when you plan to caption or voice over in the editor. [PUBLISHED]

**Cross-episode continuity rules:**
- Same images, same order every episode — @Image1 is always the bride, so her face never resets.
- New characters join at the END of the reference list (the pear man enters as @Image5 from episode 2), so they can't leak into earlier episodes.
- Open each later prompt with "continuing directly from the previous scene" and restate where everyone stands.
- Write a reaction for every bystander ("gasps, one hand flying up to cover her mouth") or they just stand there.
- Give small props their own shot: the ring gets a ground-level close-up bouncing on petals, no hands in frame.
- End every episode on an open question / held hook shot in the final three seconds, and write the next episode's first shot as its answer. Their chain: ep 1 ends on the bride's cold smile → ep 2 opens with the slap that explains it, ends on a stranger rising from the back row → ep 3 opens with him walking down the aisle. [PUBLISHED]

**Five plot seeds (opening beat → ending hook), verbatim from the article's table:**
- Rags to riches: "A broke banana gets laughed out of a glass office tower" → "The receptionist sees his name on the building and drops her tablet"
- Mother-in-law test: "A coconut mother slides a check across a café table: 'Leave my son.'" → "The waitress tears it up as the son walks in"
- Switched at birth: "Two apple sisters, one in a mansion, one on a farm, share a birthmark" → "An old hospital photo falls out of a drawer"
- Love triangle: "A cherry catches her boyfriend texting her best friend" → "The best friend's phone lights up on the table"
- Wedding revenge: "A bridesmaid announces a pregnancy at the altar" → "The bride smiles instead of crying" [PUBLISHED]

**Episode length reality:** the November hits ran 100–151 seconds per episode; one Seedance 2.5 run caps at 30 seconds, so a full episode is several runs from the same cast images cut together. Three 15-second episodes are enough to test whether cliffhangers land. Neighbouring genres use the same cast-first workflow: animal dramas (realistic animals, ~2.5–6 min, cast with photoreal images not cartoons) and photoreal love stories (2–3 min, needs a fuller character bible). [PUBLISHED]

**Costs (vendor's own page, dated):** as of Nov 18, 2026 a 15s 9:16 Seedance 2.5 episode with audio costs $8.90 at 1080p / $4.52 at 720p with the 20% discount shown (list $11.12 / $5.65); a fifth reference image didn't change the price; character images ~$0.04 each in Seedream v5.5 Edit. Their working rule: "Test new prompts at 720p, then rerun the keepers at 1080p." [PUBLISHED]

**Posting note:** TikTok requires an AI label on realistic AI content; talking fruit isn't realistic but the voices are synthetic, so the article advises switching the AI-generated label on anyway. [PUBLISHED]

## WHAT IT MEANS FOR MAKING

This is the cleanest published statement yet of the cast-lock method the corpus keeps circling: one reference image per character, uploaded in the same order every time, outfit repeated next to the name in every single shot line, and the set itself treated as a cast member. The "new characters append at the end of the list" rule is a small, concrete guard against the model leaking a late character into early episodes. The episode-handoff design (end on a held hook shot, next episode's first shot is its answer) matches the serial engine found elsewhere in the corpus — each episode changes the state and the next one pays it off — and here it is written as a prompt-level instruction, not an editing trick. The plot table is also a usable menu: every seed is one withheld fact plus one object that reveals it (name on the building, torn check, hospital photo, lit phone). Note the November shift the article documents — dating-show parody gave way to family saga and rags-to-riches with the price written on the body (forehead price tags) — which lines up with the corpus pattern that the score lives on a body or an object in the frame.

## FLAGS

- Vendor content: Atlas Cloud sells the exact pipeline described (its generator, its API, its prices). The workflow steps are concrete and checkable, but every capability claim about Seedance 2.5 (up to 30 reference images, quoted lines "come out word for word") is the vendor's own statement, not independently tested here. [PUBLISHED claims, unverified]
- Play counts (9.8M, 5.4M, 15.5M, 617K, 5.1M) are the article's own November 2026 checks of linked TikTok episodes; background context only, not re-verified.
- The trend history leans on one NBC News report for the February 2026 origin; the article itself notes Fruit Love Island was not the first fruit drama.
- Prices are dated Nov 18, 2026 and include a page discount; treat as a snapshot, not a rate card.
- The article's own series is a 15-second test format; the 100–151s hit length is assembled from multiple runs, and the article does not show a full-length episode prompt — the timed-beat structure at 15s is demonstrated, at 100s+ it is asserted.
