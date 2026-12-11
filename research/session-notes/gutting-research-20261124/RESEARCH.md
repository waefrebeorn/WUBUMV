# GUTTING RESEARCH WAVE — Live-Web Findings for the WuBuTV Slate Gutting

**Ordered:** user msg 1039, 2026-11-24 ("online research like crazy").
**Scope:** research only. This is the live-web half of the gutting; a parallel agent is mapping the on-disk study corpus × current bibles. Everything below is what the wider world currently knows about making ~60-second episodic formats work, translated into rules the parent can apply to the slate.
**Method note:** practitioner/trade/platform sources preferred. Where a number comes from a marketing blog or an unverifiable analytics vendor, it is flagged **[weak source]**. Publication/retrieval dates noted per front. All research retrieved 2026-11-24.

---

## FRONT 1 — SERIAL RETENTION MECHANICS
*How short-form episodic series actually retain and grow: buttons, open loops, recap economy, cadence, series vs one-off data.*

### Findings

**1.1 The "Part 2" split is a tax, not a strategy.** Blossom's library analysis (updated ~Nov 2026) found videos posted as part of a series ("Part 1", "Day 12") reached **1.28× the views their account usually gets (459 videos), while the typical video reached 2.26× (51,125 videos)** — series posts landed ~43% lower. The mechanism: a missing ending removes the reason to finish (completion rate drops), removes the reason to save/send, and Part 2 is distributed as a fresh post that opens with a recap — "a summary promises something old" — to an audience that already filtered itself on Part 1. Their rule: *"A series can still grow your account, but only when each video stands on its own."* Creators who beat the recap problem "write part two's opening as if part one were brand new to the viewer." https://www.blossai.com/blog/part-2-series-content

**1.2 The counter-data: series win on return viewers and follows, not per-post reach.** A 2025–26 statistics roundup claims multi-part series drive **2.8× higher return-viewer rates** than standalone content, series content gets **2.1× more saves and 2.3× more comments**, and 3-part series hold ~89% episode-1→3 retention vs ~72% for 5-part. **[weak source — ttsvibes.com is an analytics-content site; figures not independently verified]** https://ttsvibes.com/statistics/tiktok-series-part-videos-success-rate/ — A creator-agency analysis (Tikomate) claims series viewers follow at **4× the rate** of standalone viewers, +520% profile visits during an active series, and that **every day of delay between episodes loses 20–30% of the engaged audience** (post parts within 24–48h). **[weak source — agency marketing content]** https://tikomate.com/viral-analysis/series-format

**1.3 The architecture that reconciles 1.1 and 1.2: resolve locally, arc globally.** VidCola's serialized-content system (Oct 2026): the series is "a named, numbered, recurring format" — consistent premise (the promise), consistent delivery (the recognisable format), ongoing numbering ("Episode 12 implies eleven more worth watching"). The episode-level loop: *"each episode resolves its own micro-promise (the episode's question answered) while advancing the series-level arc (the bigger question extended)."* Cross-episode references create binge/back-catalog behaviour; audience questions and votes steering the series "convert viewers into collaborators"; every episode's best moment must function as a trailer for the series. Portfolio: 2–3 concurrent series max (flagship / experiment / seasonal limited-run). https://www.vidcola.com/blog/tiktok-series

**1.4 The five-episode arc shape.** Influencers-Time's arc template (Nov 2026): Ep 1 hook setup ending on an open loop; Ep 2 escalation; Ep 3 midpoint reveal (partial payoff — "enough to feel rewarded, not enough to end the series"); Ep 4 complication; Ep 5 resolution + strongest follow action. "The most common failure isn't weak scripting — it's inconsistent posting." **[weak source — agency content, but the arc shape matches the microdrama season math in Front 4]** https://www.influencers-time.com/tiktok-cliffhanger-series-the-five-episode-arc-that-wins/

**1.5 Cadence data (platform-wide, not series-specific).** Buffer's analysis of **11.4M TikToks from ~150K accounts** (Oct 2025): vs posting 1×/week, views per post rise **+17% at 2–5 posts/week, +29% at 6–10, +34% at 11+** — but the *median* post barely moves (489 → 459–506 views); what rises is the 90th percentile (3,722 → 14,401). Posting more buys more lottery tickets, not better tickets. Buffer (Jan 2025): accounts posting in **20+ of 26 weeks got ~5× the engagement per post** of inconsistent posters. https://buffer.com/resources/how-often-should-you-post-on-tiktok/ and summary at https://www.whattoupload.com/blog/how-often-to-post-on-instagram-and-tiktok

**1.6 The first 3 seconds are the distribution gate.** Multiple 2025–26 retention analyses converge: viewers decide stay/scroll in ~1.4–2.3s by platform; **44–62% of viewers are gone by second 3** in a small first-party TikTok Studio dataset (20 code-rendered videos, Nov 2026), after which curves flatten; frame-0 motion kept 75–88% through second 1 vs 57% for a static opening; the on-screen question must stay visible ≥3s and "the first elimination happens before second 3." https://dev.to/fast_data_asap/i-posted-20-short-data-videos-rendered-from-code-every-video-over-25-seconds-died-and-half-the-4f84 — A 47-A/B-test hook study (agency-run, **[weak source]**) found open curiosity gaps beat stated conclusions (+62% retention), unexpected visuals beat static text (+85%), mid-action starts beat setup (+47%). https://greenfroglabs.com/blog/anatomy-of-viral-hook — Platform-side: Instagram's Mosseri (Jan 2025) confirmed total watch time and replays are the #1 ranking factor; a 15s Reel watched 3× beats a 60s Reel watched once. https://monty.fast/blog/viral-reel-hook/

### WHAT THIS MEANS FOR THE GUTTING — Front 1 rules
- **ENGINE:** Named, numbered series with a one-line promise a stranger can repeat. The format itself is the recap — no "previously on" footage, ever.
- **BUTTON:** Each episode *answers its own question on screen* and ends by opening a bigger one in the final 3 seconds. Splitting one story across two posts is banned — that is the Part-2 tax (1.1).
- **HOOK:** Frame 0 is mid-action conflict; the episode's question is legible by second 3 with zero backstory.
- **CADENCE:** Slate-wide floor of 3–5 posts/week (Buffer's biggest lift band); arc episodes never more than 48h apart; regularity over months beats bursts (5× engagement effect).
- **CLARITY:** A cold viewer who lands on Episode 9 must be able to retell it in one sentence and know exactly what question the next episode answers.

---

## FRONT 2 — BREAKOUT AI-VIDEO SERIES (2025–2026)
*Named AI-generated episodic series that broke out: engines, length, hooks, asset reuse, cadence, disclosed method.*

### Findings

**2.1 FRUIT LOVE ISLAND (@ai.cinema021, TikTok) — the defining AI breakout.** Launched **13 March 2026**; **>3M followers in nine days, >300M total views, episodes averaging >10M views**; 28 episodes across 2 seasons; episodes **2–4 minutes**, vertical; daily drops. Engine: a shot-for-shot parody of ITV's *Love Island* — villa, coupling/recoupling, a multi-part "Casa Amor" special, and **audience votes via Google Forms deciding which new contestant joined the villa**. Production: "various types of generative AI, including those for visuals, voice-overs, and script generation"; the creator (anonymous) has said they never used Sora — "not a single frame." Ended 28 March 2026 after TikTok removed ~half the episodes (reported as low-quality AI content / mass reporting); the creator said it earned **nothing** despite 300M views. Season 2 Ep 1 appeared ~July 2026 (2.3M plays on Jul 9 per Faceless's library). Sources: https://en.wikipedia.org/wiki/Fruit_Love_Island ; https://knowyourmeme.com/memes/ai-fruit-love-island ; https://www.hookstudio.ai/guides/fruit-love-island ; https://smarterarticles.co.uk/fruit-love-island-and-dickens-how-serial-fiction-always-worked ; https://faceless.so/guides/tiktok-ideas

**2.2 The genre it rode: AI fruit soap opera.** Know Your Meme traces the genre to **@trombonechef (late Feb / 1 Mar 2026)**: an AI strawberry cheats on her strawberry husband with her eggplant boss; the baby is an eggplant. **>26M views by 23 March** (Daily Dot). The format became a durable genre: by 20 Oct 2026, **#fruitstory had 319,941 videos and 24.5B views; #frutinovela 101,842 videos** (Spanish-language fruit telenovelas are a full sub-industry). Standard shape: 1–2 minute parts, glossy 3D fruit people, love/betrayal/rags-to-riches, every part ending on a twist. Sources: https://knowyourmeme.com/editorials/guides/whats-with-all-the-ai-videos-of-fruits-cheating-on-each-other-tiktoks-viral-meme-trend-explained ; https://www.makeviral.ai/templates/ai-fruit-story ; practitioner guide: https://framiq.ai/blog/ai-fruit-video ("the magic is not one clip — it is a recurring cast, a cliffhanger at the end of each episode and a posting rhythm your audience can follow")

**2.3 BIGFOOTBOYZ (@bigfootboyz, TikTok/YouTube) — the persona-vlog engine.** Creator Perry Petersen; launched late May 2025 on Veo 3; **~600K TikTok followers in ~5 weeks**; most viral clip ~18–19M views; 63 TikTok posts Jun 2025–Aug 2026. Engine: one AI persona (Bigfoot) vlogging deadpan about his day — no plot arc, a running joke + catchphrase + recurring companions (Yeti, "Kevin"). Method, disclosed by the creator: concepts written by him, **ChatGPT converts ideas into Veo 3 prompts, character/scene descriptions repeated verbatim in every prompt for consistency**; each generation ~$0.20–$1, some finished videos $75–$100 in generations. Revenue: Creator Fund, one product placement, a Gumroad tutorial, merch, Cameo. Sources: https://aipopdb.com/people/bigfootboyz ; genre background: https://rapvideoai.com/ai-bigfoot

**2.4 GUAGUA'S ADVENTURES (Douyin, China) — the cute-animal serial.** A chubby frog (Guagua) and plump snake (Latiao) in chase/adventure episodes: **+1.29M followers and >400M total views across platforms within two months**; top single video >6.8M likes. Creator Guo Zixiang: no animation training, no team, **seven days self-studying tutorials**, produces in OiiOii's canvas (LLM + image + video in one workspace). The piece notes the niche's failure mode: copycat floods erode novelty fast — same personas, plots, visual styles. Source (TMTPost, via Futunn): https://q.futunn.com/en/feed/117624118708992

**2.5 The volume flood + platform capture.** March 2026: **~50,000 new AI microdramas uploaded to Douyin in one month**; DataEye counted **470 AI dramas released per day in Jan 2026** (MIT Technology Review, May 2026); ECNS (Sep 2026): **430,000 micro-dramas released in China Jan–Aug 2026, >90% AI-generated**. TikTok itself entered: **PineDrama**, a standalone free microdrama app (1-minute episodes), launched US/Brazil **Jan 2026** (TechCrunch, 16 Jan 2026), catalogue licensed from ShortMax/Dreame/Stardust, ~17.6M downloads by Q1 2026 (Sensor Tower via Vertical Observer), ads/coins testing by Sep 2026. Sources: https://www.brandcenterculturelab.com/posts/being-made-stupid-by-ai-isnt-actually-all-that-bad ; https://www.imagine.art/insights/what-is-a-micro-drama ; https://techcrunch.com/2026/01/16/tiktok-quietly-launches-a-micro-drama-app-called-pinedrama/ ; https://verticalobserver.com/companies/pinedrama/

**2.6 The mid-tier proof: numbered AI episode accounts.** Faceless's hand-checked TikTok library (Sep 2026): **@halastory08 — 5.3M followers** posting numbered AI micro-drama episodes (an Aug 30 episode at 996K plays); their format note: "Numbered episodes with the same cast and a cliffhanger. Viewers follow the account to find out what happens, which a one-off video never earns." https://faceless.so/guides/tiktok-ideas

**2.7 The monetisation warning.** Fruit Love Island: 300M views, **zero revenue** (creator's own statement), killed by platform removals in 15 days. Bigfootboyz monetised the *persona* (tutorial, merch, Cameo), not the episodes. Lesson for a free-platform slate: views are rented; the durable assets are the cast, the format name, and off-platform products.

### WHAT THIS MEANS FOR THE GUTTING — Front 2 rules
- **ENGINE:** One ripped-in proven engine per show: reality-format parody (Fruit Love Island), persona vlog (Bigfootboyz), or cute-chase serial (Guagua). No home-invented engines.
- **BUTTON:** End every episode on the format's native button — a recoupling/vote, a confession-booth line, a chase escape — never on a WuBu-invented lore beat.
- **HOOK:** The cast IS the hook: same faces, same names, same signature prop in frame 0 of every episode.
- **CADENCE:** Daily during an arc launch (Fruit Love Island's 9-day run was daily), never slower than every 48h inside an arc.
- **CLARITY:** If the audience already knows the TV format being parodied, the rules need zero explanation — the format teaches itself. Pick formats the target viewer has already seen.

---

## FRONT 3 — BRAINROT / FRUIT MELODRAMA ECONOMICS
*The Italian-brainrot and fruit/food-people phenomenon as an industry: why it travels, roster economics, output volume, monetisation.*

### Findings

**3.1 Scale.** Italian brainrot (early 2025): AI animal-object hybrids with rhyming pseudo-Italian names (Tralalero Tralala, a three-legged shark in Nikes; Bombardiro Crocodilo, a crocodile-bomber; Ballerina Cappuccina, a cappuccino-headed ballerina) narrated by synthetic Italian TTS. By mid-2025 the hashtag had **billions of views**; TikTok reported brainrot-associated audio passed **3B plays globally in 2025**. Academic paper (Ovidius University Annals, 2026) documents spillover into tourism data and commerce. Sources: https://stec.univ-ovidius.ro/html/anale/ENG/2026i1/Sections/Sectiune%203/16.pdf ; https://taptrends.substack.com/p/how-a-tiktok-meme-reshaped-culture

**3.2 The roster is the business.** The format is a **character-roster economy**: each character is one hybrid + one chantable name + one catchphrase audio. Commercialisation ran fan merch → **licensed Panini sticker albums and Skifidol cards** → **Spin Master acquired North American distribution rights (Jan 2026)**. Trading cards, 3D figurines, apparel capsules (Business of Fashion: meme-inspired apparel collabs +14% YoY). The roster format is *collectible by design*: characters have fan-written rivalries, romances, feuds — a collaborative mythology anyone can extend, because "anyone with an AI tool can invent a new character in minutes." Sources: https://stec.univ-ovidius.ro/html/anale/ENG/2026i1/Sections/Sectiune%203/16.pdf ; https://drezzed.clownfishtv.com/p/italian-brain-rot-explained-what ; https://francescomariafurno.medium.com/brain-rot-the-stupefaction-that-came-from-italy-900ed147972b

**3.3 The game proof: Steal a Brainrot (Roblox).** A tycoon game built purely on collecting/stealing the roster characters: released 16 May 2025; **the only Roblox game to pass 25M concurrent users (25.4M peak, Oct 2025)**, surpassing Fortnite's all-time CCU record; **74.2B lifetime visits**; Epic officially licensed a Fortnite Creative replica; a Bruno Mars in-game concert (Jan 2026) peaked at 12.8M CCU. The characters alone — no story — carried the biggest concurrent audience in gaming history. Source: https://en.wikipedia.org/wiki/Steal_a_Brainrot ; decay data: https://rolearn.dev/case-studies/brainrot-game-meme-culture-25m-ccu/ (peaks fell ~75% May→Oct 2026 — roster heat decays without new drops)

**3.4 Why it works on kids and general audiences (the psychology/coverage consensus).**
- **Language-free comprehension:** the Italian narration is gibberish even to Italians; viewers "don't even care to translate" — meaning is carried by image, rhythm and repetition, so it crosses every language border at zero localisation cost (AP/Fast Company). https://www.fastcompany.com/91399275/brain-rot-ai-generated-italian-teacup-teens-parents
- **Chantability:** names are onomatopoeic and rhythmic; rhythmic stimuli enhance memory encoding (basal ganglia/auditory cortex) — kids chant the names like nursery rhymes. **[weak source — Vocal Media psychology explainer, mechanisms are pop-neuroscience]** https://vocal.media/psyche/the-brainrot-phenomenon-why-nonsense-memes-stick-in-our-minds
- **In-group code:** knowing the roster is "a secret handshake" illegible to adults — cultural capital for Gen Alpha (Scary Mommy / AP coverage). https://www.Scarymommy.com/parenting/what-is-italian-brainrot-why-are-your-kids-obsessed-with-it
- **Absurdity as the joke:** "It's funny because it's nonsense… that breaks all the norms of what we would expect to see on TV" (animator Fabian Mosele, AP). Children's media researcher Emilie Owens: the appeal is partly that it is *pointless* — a brain-off switch every generation has had (comics, TV, novels drew the same panic).

**3.5 Fruit melodrama = brainrot roster + soap engine.** The fruit dramas (Front 2.2) fused the roster economics with telenovela plotting: cheating, secret babies, paternity reveals, rags-to-riches. #fruitstory's 24.5B views by Oct 2026 shows the fusion outlasted pure brainrot's decay curve — story gave the roster a reason to return daily. Source: https://www.makeviral.ai/templates/ai-fruit-story

### WHAT THIS MEANS FOR THE GUTTING — Front 3 rules
- **ENGINE:** A roster, not a plot. Each show gets a small fixed cast of invader/home characters, each = one visual hybrid + one chantable name + one signature sound/line. New character drops are events.
- **BUTTON:** End episodes on a roster event — an arrival, a steal, a reveal of who's whose — the collectible moment, not a plot lecture.
- **HOOK:** Say the name in the first 3 seconds. The chant is the retention device; a cold viewer should be able to repeat one name after one viewing.
- **CADENCE:** Roster heat decays (Steal a Brainrot peaks −75% in a year): schedule new-character drops and rivalry escalations like content seasons, not when convenient.
- **CLARITY:** Meaning must survive with the sound off and in any language: image + action + one repeated name carries the episode. If it needs a paragraph of lore to follow, it is cut.

---

## FRONT 4 — SHORT SOAP / MELODRAMA ENGINES
*Vertical micro-drama (ReelShort/DramaBox class) and telenovela mechanics compressed: cliffhanger math, status/revenge engines, paywall placement, writers'-room craft.*

### Findings

**4.1 The industry math.** Global micro-drama revenue **~$11B in 2025** (Omdia), forecast ~$14B in 2026, $3B of it outside China; China alone $9.4B (above its domestic box office) with 830M+ viewers. Short-drama app IAP: **$2.98B in 2025, +115% YoY** (Sensor Tower); Q1 2026 alone ~$750M IAP on 850M+ downloads. ReelShort and DramaBox each ~$140M IAP in Q1 2026, ~50M MAU each. Average engagement reached **25 min/day by April 2026, +85% from Jan 2025** (Sensor Tower). Sources: https://drama.so/en/blog/short-drama-statistics ; https://www.arcads.ai/blog/short-drama-industry ; https://vinc.ai/blog/vertical-dramas-by-the-numbers

**4.2 Format constants.** Episodes **60–120s** (about 90s standard); seasons **60–100 episodes** planned upfront; **first 8–12 episodes free**, paywall after; the **last free episode must carry the season's strongest reveal** (ReelShort's own blog, via SinCoSphere). Production discipline that keeps 60 episodes producible: **2–3 locations per episode, 4–6 recurring characters, no crowd scenes, no new location unless the story returns to it**. Sources: https://sincosphere.com/guides/reelshort-style-vertical-drama-with-ai/ ; https://vinc.ai/blog/vertical-dramas-by-the-numbers

**4.3 The Beat Engine (per-episode structure).** Filmustage's vertical-drama writing guide (2026) codifies the converged structure:
- **Hook (0–15s, in practice 0–3s):** "you're not easing in, you're detonating" — freeze-frame at 3 seconds: *if a stranger needs backstory to understand what they're seeing, you're not there yet.*
- **Friction (15–60s):** conflict must be *filmable* — physical or verbal, two characters in one space under pressure; one is lying, hiding something, or about to break.
- **Spike (60–90s):** the episode's biggest jolt — an evidence shift, a price hike, a POV flip.
- **Exit:** unresolved beat; "the cliffhanger isn't optional — it's the product."
- **Conflict is structural:** "built into the premise itself, not generated scene by scene" — enemies-to-lovers, forbidden proximity, a power imbalance that exists before line one. "The premise has to do the lifting before the first line of dialogue."
- **"Dialogue is action — every line moves the scene forward or reveals character under pressure. No setup, no small talk."**
https://filmustage.com/blog/how-to-write-a-vertical-drama-script/

**4.4 The duanju beat clock (Chinese writers' shared rules).** Per Scenaloom's summary of Xiaohongshu writers'-room practice (Nov 2026): **hook in 3 seconds, a peak every 30 seconds, reversal by ~25s, cliffhanger before the exit**; a 60–90s episode carries 2–3 peaks. The "Emotional Spring" theory from a widely-circulated drama-creator methodology: every scene either **compresses the spring** (suppression, misunderstanding, villain arrogance → anger/grievance/curiosity) or **releases it** (reversal, villain defeat, truth reveal); satisfaction points must land **every 1–2 episodes**; "great suppression before great explosion." Single-episode closed loop: opening hook ≤5s, mid-episode reversal at 30–45s, ending re-hook stronger than the opening. Dialogue rule: **"Information first, nonsense last"** — lines carry plot information or they are cut. Sources: https://scenaloom.com/use-cases/vertical-short-drama-hooks ; https://claudeskills.info/skills/GongLingRui/screen-creative-skills/drama-creator/

**4.5 Season architecture.** Treat 50 episodes as **five acts of ten**, each act with its own promise and payoff; midpoint reversal at eps 20–30; **every episode one turn, every act one betrayal or revelation; the lead's goal never changes — only the means and the allies**. Episodes are written *backwards* from their last five seconds (StudioBinder, via ImagineArt). Paywall-point placement (eps ~8–12) translates to free platforms as: **your strongest reveal lands where a casual viewer decides whether to follow** — i.e., at the end of the first bingeable batch. Sources: https://dawnwood.ai/guides/ ; https://www.imagine.art/insights/what-is-a-micro-drama ; https://shortdramatop.com/blog/microdrama-writing-swipe-structure-2026.html

**4.6 The telenovela inheritance.** Micro-drama is the telenovela engine compressed: hidden heirs, secret identities, revenge, forbidden romance, status reversal (Sensor Tower genre tracking, via Arcads). The compression changed only the clock: telenovela turned weekly; duanju turns every 30 seconds and resolves nothing at the exit — "resolution is the reason to swipe forward, not the reward for having watched" (ShortDramaTop, Aug 2026). One idea per episode: "There is room for one idea per episode, not three" (ScenePaper). Dialogue under ~12 words per line in working templates (Dawnwood; PlotParty's 60s formula: 8–14 lines/episode — visual slap 0–3s, escalation 4–25s, power reversal 26–45s, cliffhanger 46–60s). Sources: https://scenepaper.com/blog/how-to-write-a-vertical-micro-drama-script ; https://plotparty.ai/tools/microdrama-script-generator ; https://duanju.dev/blog/duanju

**4.7 Writers are the bottleneck — the craft is the moat.** ReelShort runs a US team of 20+ writers and still ships only ~15–20 scripts/month; DramaBox partnered with Stage 32 to recruit US writers. The scarce skill named by the industry: writers "who understand the beat structure built for the swipe." https://shortdramatop.com/blog/microdrama-writing-swipe-structure-2026.html

### WHAT THIS MEANS FOR THE GUTTING — Front 4 rules
- **ENGINE:** Status/revenge with a structural power gap (invader holds the status, home character holds the secret) — friction exists before line one of every episode; no episode manufactures its conflict from scratch.
- **BUTTON:** Cut before the consequence lands. The last 3 seconds are a named, unanswered question; the answer is the next episode's cold open — paid off in the first 10 seconds, never recapped.
- **HOOK:** Detonate at 0–3s: the episode's most shocking image or line first; apply the freeze-frame test — a stranger pausing at 3s understands the situation with zero backstory.
- **CADENCE:** Beat clock inside the episode: hook ≤3s, first reversal ~25–30s, spike before exit; satisfaction (a spring release) at least every 2 episodes; season planned as acts with one betrayal/revelation per act.
- **CLARITY:** One idea per episode, 8–14 lines, every line an action (demand, refuse, lie, reveal), dialogue short enough to subtitle in one breath. If a line only sets up, it is deleted.

---

## APPENDIX — UNVERIFIED / FLAGGED
- ttsvibes.com and tikomate.com series statistics (2.8× return viewers, 4× follow rate, 20–30%/day decay) are marketing-content figures without published methodology — directionally consistent with Blossom's and Buffer's harder data, but do not quote them as fact.
- "~50,000 AI microdramas uploaded to Douyin in March 2026" circulates via secondary commentary; the MIT TR/DataEye figure (470 AI dramas/day, Jan 2026) and ECNS volume count (430K titles Jan–Aug 2026, >90% AI) are the firmer citations.
- Fruit Love Island episode length is reported as ~1 min (BBC) and 2–4 min (Wikipedia) by different sources; Wikipedia's 2–4 min is used above.
- Brainrot psychology mechanisms (dopamine/basal ganglia) come from pop-science explainers, not peer-reviewed studies of this phenomenon; the AAP has noted no completed research on brainrot's effects.
