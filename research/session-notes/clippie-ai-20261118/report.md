# Tool Study — Clippie AI: AI Fruit Video Generator

*Study date: 2026-11-18 · User order via Telegram msg 607 ("the sauce" for learning to make fruit videos) · Public pages only — no sign-up, no login, nothing submitted · Evidence grades: **VERIFIED** = primary source read directly · **INFERRED** = strong circumstantial / absence across sources · **LEAD** = exists but not readable without an account or not yet checked*

*Benchmark: the @clipcraft7 frutinovela study completed the same day (`~/workspace/research_notes/lilypads/clipcraft7-20261118/report.md`, §2–§4) — the genre's actual hit product. Clippie is judged against that throughout.*

---

## 0. Bottom line up front

Clippie is a **hosted, end-to-end template app** — not a model and not a general editor. Its fruit product is one template ("Fruit videos") inside a broader faceless-video platform ("AI Story") that also does stickman stories, cartoons, Reddit stories and quizzes. The fruit workflow is genuinely well-designed as a *method*: a pre-cast, pre-voiced fruit ensemble; scripts in "Name: line" form where **one line = one scene = one talking clip**; a forced review of picture + voice line before any animation spend; selective animation of only the reveal and the final beat; styled captions; 9:16 export.

But measured against the genre product that actually wins (clipcraft7: painterly still-first scenes, 1.5–4.5-minute serialized parts, quote-chained, compiled into 30–45-minute FULL STORY vaults), Clippie is the **commodified on-ramp, not the factory**: capped at ~2-minute talking-head exchanges, no timeline editing, no compilation tooling, no lifespan/countdown device. Its constraints explain its output class.

**Verdict for WuBu: learn the method (it is published free, in unusual detail), do not adopt the app.** The learnables are real and several map directly onto failures we have already paid for (line density, hear-before-you-generate gating, character-bible discipline). The app itself conflicts with our production law on format (9:16 talking heads vs. our 16:9 montage-first canon), is a closed paid wrapper over third-party models, and its API cannot even do the per-character talking mode that is the fruit format's whole point. Details and the priced facts for a possible user-level experiment are in §6.

---

## 1. What it is, exactly

**VERIFIED** (fruit generator page, blog guide, homepage, Terms §3):

- **Operator**: CLIPPIE AI LTD, company no. 15829898 (England and Wales), London. Payments processed by Whop (charges appear as WHOP*CLIPPIE AI). Support via email + Discord.
- **Product shape**: a template app / model wrapper. Clippie owns the workflow layer — script writer, character system, scene pictures, voice assignment, lip-sync timing, captions, export — and rents the models underneath: the Fruit look is "built on the Seedream 5.0 Lite image model" (their blog), and its AI Studio exposes third-party video/image models (Seedance, Veo, Flux named by third-party reviews of its own pages). Terms §3.2 states plainly that the service "relies on AI models and infrastructure run by other companies" and no model is promised to stay available.
- **Access surfaces**: dashboard, **API**, or **MCP** (homepage claim). Important limitation, from their own brainrot page FAQ: *"The AI Story API accepts a prompt, script or uploaded narration and creates scene images, a voice track, captions and an optional MP4 render. Use the dashboard for character-by-character talking mode; the current story API uses a single narration voice."* — i.e. the fruit format's defining feature (per-character talking) is **dashboard-only**.

### What goes in

Two input modes (**VERIFIED**, generator page + blog):

1. **Idea mode ("Write it for me")**: type an idea (e.g. "Apple finds out her best friend Orange has been dating her ex"), pick a length — about 30 seconds, 1 minute or 2 minutes — and the AI writer drafts the script: 6, 11 or 20 lines respectively, "with a hook first and a payoff last." Script/storyboard/voice drafting is not what credits are charged on (see §5); generation is.
2. **Script mode**: paste a script in **"Name: line"** form — *"Strawberry: I can't believe you did this."* Each line becomes one scene. Extensions: **"Name (where they are): line"** adds a scene note; **[acting tags]** — [whispers], [laughs], [gasps], [sighs], [nervous], [long pause] — are *performed, not read aloud*. Scripts written in ChatGPT are explicitly supported ("Can I paste a script from ChatGPT? — Yes"). A "Voice acting" button can auto-insert tags without changing words.

**Cast**: the template ships with **Strawberry, Banana, Cherry and Broccoli**, already drawn and voiced, plus a nine-line starter story (a very late birthday dinner). The character library adds Apple, Orange, Grape, Avocado "drawn and voiced"; custom characters are made by writing a **"Looks like"** description ("a pineapple head with sunglasses and a gold chain, Hawaiian shirt") and drawing them in the Fruit people look. **Up to 8 characters per story**; characters are saved to a personal library and reused across episodes. A **"Keep off screen"** flag exists for characters who are discussed but never shown. In scripts, characters are bound to scenes with **@mentions**.

### What comes out

**VERIFIED** (generator page FAQ):

- **9:16 vertical, exported at 1080p.** Talking clips are generated at 480p or 720p (1080p available on the Talking page), priced by length × quality.
- **Length**: writer drafts ~30s / 1min / 2min; a talking story can have **up to 40 scenes**; each scene runs "as long as its line plus a short beat, usually four to seven seconds."
- **Voices**: one locked voice per character — pick from **125 hand-picked voices** in the picker "or search thousands more" (generator page); the blog cites a **16,000+ voice library** plus per-character styles (Dramatic, Warm, Energetic, Eerie). The character "keeps it in every line" and across episodes if the assignment is kept.
- **Lip-sync method** (their FAQ, unusually candid): the character is animated saying the line, then Clippie **transcribes both the animation and your voice line and stretches the voice onto the mouth movements, word by word**. If a clip can't be lined up it retries; a clip that fails is refunded.
- **Captions**: generated from the synced speech, styled by the user, "for viewers watching with the sound off." Optional music. Captions in 102 languages are included on every plan (pricing page).
- **Not a timeline editor**: their own blog lists this as the first shortfall — "frame-precise cuts or custom transitions need a separate editor."

---

## 2. The workflow it embodies, step by step

**VERIFIED** — reconstructed from the generator page's 4-step summary, the blog's 7-step build, and the learn guides; the three sources agree.

1. **Open the Fruit videos template** in AI Story → starter cast (4 fruit, drawn + voiced) + starter story loaded, already in "Characters talk" mode.
2. **Cast**: keep the starter cast, add from the library, or define new characters (name + "Looks like" + picture). Define each character **once**; the saved entry carries look + voice into every scene and every later episode.
3. **Write the drama**: idea + length, or paste "Name: line" script. Scene instructions per scene (up to 2,000 characters) set locations and action ("a fridge shelf").
4. **Generate pictures + voice lines first — "Hear it before it moves."** Every line gets a still of the speaker and its performed voice line. This review state is the product's centre of gravity: swap a speaker, fix a line, redraw a picture ("Redo pictures" regenerates visuals while keeping words, voiceover and timing) — *before* spending credits on talking clips.
5. **Make them talk**: each approved scene becomes a lip-synced talking clip, priced per clip with the cost shown before it starts. Their guidance: **animate only the reveal and the cliffhanger** — animation is the credit-expensive layer, stills + voice carry the rest.
6. **Caption and export**: pick a caption style, add music, export 9:16 1080p. Export consumes plan export minutes.
7. **Series loop**: save the cast to the library; next episode reuses appearance notes + voices verbatim.

### Published doctrine around the workflow (all VERIFIED, from their guides)

- **Consistency mechanics** (learn guide): separate *permanent traits* (in the "Looks like" note) from *temporary state* (in the scene note) — "a red scarf belongs in the character description; a wet scarf belongs in a scene note." Reference-image support **depends on the look**: model-based looks use character pictures when their image model supports references; other styles carry the character through the written description only. Their own FAQ concedes: a reference image does **not** guarantee an identical character; review is still required.
- **A named drift taxonomy** with a fix per class: *identity drift* (check cast/name/reference), *wardrobe drift* (shorten the appearance note to defining colours and shapes), *prop drift* (state the owner and position), *motion drift* (simplify the action; check start and end frames; "motion does not repair an inconsistent starting image").
- **Continuity review order**: approve stills as a *sequence* (silhouette, clothing, props, relative size, who holds what) **before** adding motion; then watch transitions between neighbouring scenes.
- **Cost discipline**: price shown before every generation; a typed line is charged on a generous estimate and the difference returned once the voice is made; failed generations are automatically refunded (also Terms §4.8).

---

## 3. Fruit-video specifics — against the genre's signature elements

| Genre element (from the clipcraft7 study) | How Clippie handles it | Grade |
|---|---|---|
| Fruit characters | Fixed house style, the **"Fruit people look"**: glossy fruit/vegetable head, big cartoon eyes, small human body in everyday clothes, "lit like a 3D animated film." One look for the whole template — vs. clipcraft7's painterly, hyper-detailed, per-series art direction. | VERIFIED |
| Melodrama beats | Codified as writing rules (§4 below): conflict in line 1, reveal at ~⅔, closing line that lands. Starter story is a birthday-dinner betrayal; homepage demo: "A strawberry has a blue baby. The banana has questions." | VERIFIED |
| One-line-per-clip structure | **The atomic unit of the whole product.** Each clip is one character saying one line to camera; a story is a chain of these exchanges. This *is* the genre's TikTok-native form — but note clipcraft7's parts are multi-scene melodrama sequences, not only talking-head exchanges. | VERIFIED |
| Serialization | Cast library reuse + a published series method: one **repeatable situation** (shared fridge, market stall, apartment kitchen) that explains why the cast keeps meeting; plan **three episodes ahead**, each with a *different joke mechanism* (misunderstood instruction / hidden object / audience-knows-first); each episode **answers its own opening question**. Their blog elsewhere says episodes "usually end on a cliffhanger" — the series guide explicitly softens this: connection via cast and situation, payoff not withheld. No quote-chaining, no compilation/vault tooling, nothing above the single-episode export. | VERIFIED |
| Lifespan / countdown devices | **Absent as a mechanic.** No worn clock, no countdown rendering, nothing in the template, guides or FAQ. The *concept* appears only as raw material: "expiry date" is listed as a possible recurring-conflict engine, and episode idea #6 "Expiry Date" (Banana spots his first brown speck and starts a bucket list). The genre's signature device (clipcraft7's LED lifespan headbands; the number-on-head empire) has no product support here — a user would have to fake it in scene instructions and stills, unreliably. | VERIFIED (as an absence across all fruit pages read) |
| Captions | Auto-generated from the synced speech, styled; their QA doctrine: "Check captions against the words actually spoken, especially fruit names and puns." | VERIFIED |
| Voices | Per-character locked voices + acting tags; voice styles per character; the series guide insists a familiar silhouette with a different voice "can feel like a new character" — voice is treated as identity. | VERIFIED |
| Episode shape | 45–90 seconds recommended for early episodes ("short early episodes help new viewers commit"), one twist each; the famous dating parody's 2–4 min episodes cited as a *later* stage. Hard product ceiling: 40 scenes. | VERIFIED |

**The gap in one sentence**: clipcraft7 monetizes the *same scenes three times* (serialized parts → funnel shorts → 30–45-min FULL STORY vault) at near-daily cadence; Clippie produces one vertical episode per project and stops — everything above the episode (chaining, compilation, vault) is on the creator, in other tools.

---

## 4. The published writing grammar (their "what makes a fruit video go viral")

**VERIFIED**, generator page + blog, restated here as method (this is the most directly liftable material in the study):

1. **Open on the conflict.** The first line is already a problem: their example opener is the starter story's first line, a strawberry arriving forty minutes late to her own birthday dinner — again.
2. **One line per clip, 8–14 words.** Short lines keep clips at 4–6 seconds and pace high.
3. **A reveal around two-thirds in.** "The other reservation, the second girlfriend, the mask coming off. Everything before it sets it up."
4. **End on a line that lands.** A comeback, a twist, or a cake in the face — "people replay the last line and share it."
5. **Puns are free.** Fruit names do half the jokes.
6. **Writer's brief shape** (prompts guide): a usable writing prompt gives the writer **a cast, one conflict, one location and a specific ending**; keep the first attempt to two characters and a single location; change at least the setup, evidence and final consequence between episodes — never just swap fruit names in the same dialogue.
7. **Read the draft aloud**; cut lines that repeat the accusation, reveal the joke too soon, or need explanation after the ending.
8. **Series bible**: cast of 4–6 built as lead (wants something specific) / rival (blocks, with a believable reason) / wildcard (reveals secrets at the worst moment) / comic relief ("a vegetable among fruit works well here"); per character: look, voice, speech habits, **one secret**; two or three recurring conflict engines (rivalry, hidden identity, expiry date, competition).
9. **Originality as survival**: their monetization section warns that YouTube's "inauthentic content" policy flags templated, mass-produced series — allowed: recurring series where each episode has its own storyline; risky: same plot with swapped names. Rotate conflicts or read as a template farm.

---

## 5. Commercial facts

All from primary sources unless noted. **No sign-up was performed; the editor itself is account-walled, so in-app behaviour beyond the published docs is LEAD-level.**

### Plans (Terms of Service v2.3, §25, effective 6 November 2026 — VERIFIED, authoritative)

| Plan | Monthly | Quarterly | Yearly | Monthly allowance |
|---|---|---|---|---|
| Lite | $19.99 | $47.99 | $179 | 3 h export · 1 h AI voice · 1 custom voice · 2,400 AI credits |
| Creator | $34.99 | $78.99 | $294 | 10 h export · 4 h AI voice · 10 custom voices · 4,500 AI credits |
| Pro | $69.99 | $146.99 | $499 | 16 h export · 8 h 20 m AI voice · 30 custom voices · 9,000 AI credits |

One-time packs (**VERIFIED**, same section): AI credits $5/500 · $27/3,000 · $80/10,000; minute packs (export + voiceover each) $5/12 min · $14/30 min · $30/2 h.

**Metering** (**VERIFIED**): three-plus balances that must not be conflated — export minutes, AI voice minutes, AI Studio credits (animation/generation), plus custom-voice slots; captions are free *while a subscription is active* but a pack balance alone does not include captions (Terms §4.2). Scene pictures are included in the plan; **only animation burns credits** — their stickman guide prices the default animation model (Seedance 1.0 Pro Fast, 480p) at **7 credits per 5 seconds**, so a fully-animated 1-minute story ≈ 84 credits, a 30-second one ≈ 42. Talking clips are priced by length × quality with the price shown before generation.

**⚠ Pricing-doc discrepancy — confirmed live in this study**: third-party snapshots from October 2026 (Crayo's comparison, checked 8 Oct; media.io's review) list Lite at 30 export minutes / 300 Studio credits — roughly 6–8× less than the current Terms. media.io explicitly warns that Clippie's public documents disagree with each other. The November Terms are the current truth; anyone pricing this must re-check the live checkout, exactly as media.io advises.

### Free tier / watermark / account

- **No free plan.** Terms §4.1: "There is no free plan. To generate or export you need an active subscription with allowance remaining, or a pack balance." The blog repeats it. Per a Trustpilot reviewer (and consistent with the docs): you can write, voice and preview without paying, but **exporting/downloading requires a plan** — the paywall sits at the export, not the drafting table.
- **Watermark**: the word appears **nowhere** in the Terms, pricing page, generator page or FAQ, and no review complains of one. Paid exports are therefore watermark-free as far as any public evidence shows — **INFERRED**; strictly, output-level verification requires an account (LEAD-level gap, recorded honestly).
- **Account**: required for everything (Terms §2.2 — sign in with Google or an email one-time code; disposable email addresses refused). 18+, or 13+ with a guardian who accepts the terms. **One account per person; account is personal — no sharing, selling, or letting others use it** (§2.3, §13.2a). Allowances reset monthly and **do not roll over** (§4.4); when a subscription ends the plan allowance is removed (§4.5); pack balances persist (§4.6).
- **Refunds**: all sales final (§8.1) except billing errors / legal requirement; failed *generations* auto-refund credits (§4.8) — that refund-of-credits is the stated remedy. Cancellation keeps access until the end of the paid period (§7.2).

### Rights and terms that matter to a publisher

- **Ownership (Terms §12.2, VERIFIED)**: "You keep all rights you have in your content… you own the output generated for you and may use it for any lawful purpose, **including commercially**, subject to these Terms and to the rules of the AI model provider and of any platform you publish it on."
- **No uniqueness promise (§12.3)**: AI can produce the same or similar output for different people; copyright in output is not promised. Their templates, stock media and system voices remain Clippie's IP, licensed **only as part of videos made with the service** (§15.2).
- **Public-feed trap (§12.5)**: images and videos generated in **AI Studio** are shown **by default in Clippie's public Discover feed, together with the prompt, the model and settings used, and any reference images**. Opt-out is by email to support and applies prospectively. (Whether AI Story projects get the same treatment is not stated — LEAD. Either way: prompts and references are not private by default in Studio.)
- **Files are link-public (§12.4)**: stored files "are stored on a content delivery network and can be opened by anyone who has the file's link."
- **Automation (§13.2b)**: no accessing the service "by automated means," scraping, or reverse engineering, except as the law allows — the sanctioned automation route is their API/MCP, with the talking-mode limitation noted in §1.
- Pricing page FAQ adds: "You can publish videos you create with Clippie, but earnings and monetization eligibility depend on the platform's rules… no tool can guarantee views, income or copyright clearance."

---

## 6. Verdict for WuBu

### What is learnable — restated as our own methods (adapt, never copy)

1. **THE LINE ECONOMY.** One speaker, one line, one scene; **8–14 words per line**; a scene lasts its line plus one beat (≈4–7 s). This is a hard, testable dialogue-unit spec. We have paid for violating its spirit: our ON AIR E2 repair saga was six generation attempts failing on a 38-word, 4-speaker, 10-second unit whose last line kept starving. Clippie's whole architecture simply refuses that unit size. For any future dialogue-driven build of ours, the line-economy cap is a design rule we can adopt verbatim as *method* (it is a published craft rule, not their IP).
2. **THE BEAT MAP.** Conflict in line 1 → build → **reveal at ~⅔** → final line lands (comeback / twist / cake in the face). A placement grammar for short dialogue episodes that slots directly into our existing hook/payoff doctrine and gives the reveal a fixed address instead of a vibe.
3. **HEAR BEFORE IT MOVES.** Generate and *review* picture + performed voice line for every scene before spending on motion; animate only the reveal and the final beat. As pipeline ordering this is a cost-and-QA gate: stills and voice are cheap and checkable; motion is expensive and inherits every still's errors ("motion does not repair an inconsistent starting image"). Our generation calls are our credits — the same discipline applies, and their "redo the picture, keep words/voice/timing" separation is the right granularity for fixes.
4. **THE CAST SHEET AS DATA.** Per character: stable name, a short "looks like" note containing **permanent traits only** (temporary state goes in the scene note), one locked voice, one secret. Bind scenes to cast entries by name-mention; keep an explicit *off-screen* flag for discussed-but-unseen characters. This is the same insight as our anchor-panel system, expressed as text discipline — and their four-class drift taxonomy (identity / wardrobe / prop / motion, each with a named first fix) is a ready-made QC checklist for our joint/continuity reviews.
5. **ACTING TAGS IN THE SCRIPT TEXT.** Bracketed performance directions — [whispers], [gasps], [long pause] — written into the line, performed not read. A script-format convention we can mirror wherever our own voice direction happens, keeping delivery instructions inside the dialogue file instead of in staging prose (which our ear-test era taught us leaks into speech when it lives in the wrong place).
6. **THE REPEATABLE SITUATION.** A series premise that explains why the same cast keeps meeting (one shared place), three episodes planned ahead, the *mechanism* rotated each time (misunderstanding / hidden object / audience-knows-first), each episode answering its own opening question. Plus their platform-survival corollary, which matches our own subject-repetition calibration from the other direction: rotate conflicts or be read — by viewers and by YouTube's inauthentic-content policy — as a template.
7. **CAPTION-VS-VOICE QA.** Check captions against the words actually spoken, names and puns first — a small, specific check that belongs next to our ear-test: captions are where a garbled line hides in plain sight.

None of this requires the app. All of it is published on free pages, and all of it is restated above in our terms.

### Could the app itself fit our pipeline? — Recommendation: **no**

- **Format collision.** Clippie's fruit output is 9:16, one talking head to camera per clip, concatenated. Our canon is 16:9, montage-first, cuts on in-motion frames, singing/dialogue living in the world rather than at the lens — and the lone talking-head test in our own archive sits in quarantine. Adopting Clippie output means adopting the exact form our production law exists to prevent.
- **It's a wrapper over models, metered three ways.** Seedream stills, Seedance-class animation, a voice library — rented back to us with export minutes, voice minutes and credits as separate balances that reset monthly and vanish when a subscription ends. Our cadence (near-daily parts plus compilations) would live at Creator/Pro tier while still needing our own editor for everything above concatenation, because Clippie is explicitly not a timeline editor.
- **The automation route can't do the format.** The API/MCP path — the only ToS-sanctioned automation — currently uses a **single narration voice**; per-character talking mode is dashboard-only, i.e. manual, in a personal non-shareable account, operated by a human at a screen. That is the opposite of our coordinator pipeline.
- **The genre ceiling.** No lifespan/countdown device, no compilation/vault, 40-scene cap, house look only. The thing clipcraft7 proves the audience rewards — serialized multi-scene melodrama parts feeding a FULL STORY vault — is outside the product's shape. Clippie would cap us below the genre's demonstrated product.
- **Privacy default.** AI Studio generations publish to a public feed *with prompts and reference images* unless you email an opt-out. Our prompt craft is an asset; a tool that exhibits it by default is a liability.

**If the user ever wants a literal fruit-soap vertical experiment** (e.g. a one-off test of the talking-fruit form as-is), the priced facts are: Lite at $19.99/mo is enough to test (3 h export, 2,400 credits ≈ dozens of fully-animated 1-minute episodes), output is commercially usable per Terms §12.2, no free tier exists, and the account must be the user's own (personal, non-shareable). That purchase is a user-level call; this study makes no adoption.

**One-line summary**: Clippie is the genre's method, productized and miniaturized — read its guides like a textbook (done, banked above), keep our own tools for the making.

---

## 7. Cross-checks — what actual users and third parties say

- **Trustpilot (nz.trustpilot.com/review/clippie.ai): 3.2 / 5** — polarized. *Positive*: a stickman-story creator who tested several platforms (Mootion named) rates Clippie's results best for story niches, notes **script/storyboard/character/voiceover drafting costs nothing — credits are spent only at video creation**, and praises Discord support where "devs are active most of the day" with content-strategy help; a faceless-channel user credits it for a channel "closing in on 35k subscribers"; another cites free credits issued when issues occur. *Negative*: "complete scam" accusations; "you need to log in to do anything and still you need a subscription just to download your video"; a detailed complaint of constant breakage — "the video glitches, the voice doesn't work properly, the subtitles aren't synchronized, or the images look terrible… way too expensive"; and a cancellation complaint claiming access was cut immediately on cancelling — **which contradicts current Terms §7.2** (access until period end). Unresolved conflict: the complaint may predate Terms v2.3 or reflect a payment-processor edge case; flagged, not resolved.
- **media.io review** (independent, detailed): its central warning is the one this study confirmed first-hand — **the three balances interact confusingly and Clippie's own public documents list different allowances for the same plan names**; confirm the live entitlement screen before subscribing. Also documents the API surface (stories, Reddit, Recast, subtitles, model generation; dryRun cost estimation).
- **Crayo comparison page** (a competitor — interested source, treat accordingly): useful as a dated snapshot proving the October allowance figures were real, hence that allowances were raised ~6–8× in the November terms.
- **beyondaitools directory**: 4.7 from only 8 ratings, generic pros/cons — low evidentiary weight.
- **YouTube tutorial culture**: the visible fruit-drama tutorials teach the **multi-tool route**, not Clippie — e.g. a complete French tutorial (Joel Business, ~19 days old) builds fruit drama free from ChatGPT + Gemini + Google Flow/Veo 3. Clippie's own channel hosts walkthroughs linked from its guides (existence VERIFIED; content not watched — LEAD). No substantial Reddit or X discussion of Clippie *fruit* output quality surfaced in search — recorded as a negative: the fruit template specifically has little public user testimony; most testimony concerns stickman/story content generally.
- **Clippie's own marketing claims** (homepage: "Trusted by 1,000,000+ creators," "200+ Million views," testimonial wall) are unverifiable from public data — recorded as claims, not facts.

---

## 8. Honest negatives / limits of this study

- The editor itself is account-walled; every workflow statement rests on Clippie's published pages (generator page, blog guide of 2026-11-05/09, four learn guides, Terms v2.3) plus third-party reviews — internally consistent across all of them, but not observed in-app.
- Watermark status is INFERRED from total absence across terms/pricing/FAQ/reviews; output-level proof needs an account.
- Whether AI Story (non-Studio) projects also feed the public Discover feed is not stated in the Terms — LEAD.
- The plan table's rendered pricing page is JS-driven and did not expose figures to the text fetch; the Terms §25 table (effective 2026-11-06) is used as the authoritative source, corroborated by Clippie's own comparison pages.
