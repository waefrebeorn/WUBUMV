# TRIPLE DEVIL'S ADVOCATE REDO — Slopcannon (slop.cc) & Song-to-Video Tools
**Research date: 2026-11-01. Status flags used throughout: `verified live` = read in the research browser on 2026-11-01; `index` = search-index / text-fetch summary, not live-verified; `hype` = vendor, secondary-aggregator or single-post claim; `unknown` = not found publicly. No sign-in, no personal data, no purchase was made.**

## Summary — answer first
- **What Slopcannon actually is, on its own public pages:** an AI music-video *workstation* at slop.cc, not a one-prompt clip generator. Song + reference images + idea in; a project-aware "Producer" plans a timed, numbered scene sequence; scenes are fired as one volley with the exact credit total shown first; weak scenes are rerolled individually while earlier takes are kept; final assembly cuts the chosen takes to the *original* song and downloads an MP4. `verified live` — https://slop.cc/ , https://slop.cc/wiki/features , https://slop.cc/wiki/cannon-credits
- **Who Bone / boneGPT is:** publicly, only the X handle @boneGPT, described by Sloptoberfest as Slopcannon's founder (personally funding $9,000 of prizes) and head of the "Bone Zone Slop Council" that judges the contest. **No real name, company, location, prior work, or launch date was found in any public source searched.** That is an `unknown`, not a gap to fill by guessing. `index` — https://sloptoberfest.slop.cc/
- **The one verifiable breakout:** thoughtcrime (@thoughtcrime___) posted a Slopcannon + Muse video on 15 Oct 2026 as a claimed Sloptoberfest entry; Starbelo reports 253,111 X views / 866 likes / 395 bookmarks by 17 Oct 2026 and a Wang quote-post ("dopamine release … was insane", 245,380 views / 1,843 likes). RuntimeWire's contemporaneous check is the essential corrective: a tag is not a partnership, and an X post alone was not a valid entry — the form was required. `index` — https://starbelo.com/use-case/ai-music-video-slopcannon-alexandr-wang/ ; https://runtimewire.com/article/slopcannon-creator-credits-muse-in-insane-ai-video-posted-for-sloptoberfest
- **No functional clone/recreation of slop.cc itself was found.** Searches for a GitHub/open clone returned only the original, name collisions, and adjacent tools. The real competition is whole-song tools (Freebeat, Neural Frames, Atlabs, One More Shot AI) and clip engines (Veo, Kling, Runway, Seedance) that you must assemble yourself. The "knockoffs" that do exist are mostly *name* knockoffs: meme tokens, a fan game pack, and an unrelated code tool — not working rivals.
- **Verdict in one line:** the *workflow* (audio-first timing grid + reference bank + per-scene reroll with take history + master-audio assembly) survives all three devil's-advocate rounds; the *hype* around any single tool, view count, or "AI does it all" claim does not. The build spec in §(d) therefore steals the workflow and rebuilds it from scratch, copying no branding, text, plot, character, or UI from slop.cc.

---

## 1. Origin: Bone / boneGPT & Slopcannon

### 1.1 Chronology — what can actually be dated
| When | Event | Evidence / flag |
|---|---|---|
| Before Sep 2026 | slop.cc exists as a video workstation; no public launch post found | `unknown` — do not back-date |
| 24 Sep 2026 | "Make films from Claude and other agents" — MCP connection publicised on slop.cc homepage news | `verified live` — https://slop.cc/ |
| 27 Sep 2026 | "Start from your own footage" — upload a video, restyle scene-by-scene, keep source cuts/timing | `verified live` — https://slop.cc/ |
| 29 Sep 2026 | "Inside the Cannon: a guide to every feature" published | `verified live` — https://slop.cc/ |
| 30 Sep 2026 | Cannon Credits guide updated (8 credits/finished second at Quality 2K) | `verified live` — https://slop.cc/wiki/cannon-credits |
| Oct 2026 | Sloptoberfest, 1st edition, 19 awards, $50,000+ | `verified live` (page read 2026-11-01) — https://sloptoberfest.slop.cc/ |
| 15 Oct 2026, 21:29 CT | thoughtcrime posts claimed Sloptoberfest video, credits Slopcannon + Muse, tags @boneGPT + @alexandr_wang | `index` — RuntimeWire, 15–16 Oct 2026 |
| 17 Oct 2026 | Starbelo snapshot: 253,111 views / 866 likes / 395 bookmarks | `index` — Starbelo, updated 2026-11-01 |
| ~mid-Oct 2026 | SLOPTV Vol. 2: 1.5 hours of community Slopcannon films, every film credited | `index` — https://www.youtube.com/watch?v=yZfTk7mDV2U |
| 29 Oct 2026 (in SLOPTV description) → 1 Nov 2026 04:00 EST (live page) | Sloptoberfest deadline — **moved or inconsistently stated** | Disagreement reported, not resolved — see §2 |
| 7 Nov 2026 | Winners announced (per live contest page) | `verified live` — https://sloptoberfest.slop.cc/ |

No blog, thread, interview, or demo by Bone predating September 2026 was found in web search. Any "origin story" beyond the table above would be invention. The product's own public voice is its wiki, not a founder narrative.

### 1.2 End-to-end slop.cc workflow — exact detail from its own pages (`verified live`)
Homepage pitch, verbatim in substance: *"SLOPCANNON turns a song, reference images, and an idea into a timed, editable music video. Brainstorm with a project-aware Producer. Fire every scene. Reroll the misses. Keep the hits. Assemble the final cut with the original song."* — https://slop.cc/

**Step 1 — Load it.** Inputs: the song, "the people or visual references", and your idea. A later mode also accepts an uploaded *video* as the source, restyled scene-by-scene while keeping the source's cuts and timing as the film's structure.

**Step 2 — Direct it (the Producer).** Chat with the project-aware Producer until "the timed story and scene references feel right". The wiki's 12 "Inside the Cannon" guides are: The Producer; The reference bank; The scene timeline; Firing the Cannon; Takes and rerolls; Final assembly; Chat and Studio mode; Start from your own footage; Make films with an agent; Cannon Credits; Video captions; Caption styles. — https://slop.cc/wiki/features

**Step 3 — Planning (scene timeline).** The song becomes "an editable sequence of numbered scenes, each with its own timing, words, direction, references and take history". The secondary, community template that Starbelo publishes for this step is: paste *lyrics with timestamps*, give characters as `[name: one-line look]` references, ask for a plot in **8 scenes following the song's sections**, one shot description per scene (camera, setting, action, which character appears). That template is `hype`/community practice, not slop.cc's own documentation — but it is exactly the move worth stealing in rebuilt form (see §4). — https://starbelo.com/use-case/ai-music-video-slopcannon-alexandr-wang/

**Step 4 — Reference bank.** "One reference pool per project, with a different subset in every scene" for people, looks, props, locations. This is the anti-drift mechanism: identity is not re-prompted from text each scene, it is *selected* from a locked pool.

**Step 5 — Fire it (volley).** "The Cannon launches every ready scene as one coordinated volley, shows the exact credit total first, and attaches finished clips to the timeline." Only ready scenes fire; the total is known before spend.

**Step 6 — Takes and rerolls.** "Every scene keeps its take history. Reroll only the scenes that missed, choose the take the cut uses, and download any single clip." Earlier takes stay available — rerolling is non-destructive.

**Step 7 — QC / captions (as documented).** Captions are "timed to every sung word, drawn in the look you choose and burned into the finished MP4", with 12 styles (karaoke sweep to one big word per beat, tunable colour/size/place) and a correction path. No public slop.cc QC checklist for character consistency, unwanted text, or licensed material was found — that absence is itself a finding, and §(d) supplies the gates.

**Step 8 — Final assembly & export.** "Assembly cuts the chosen takes into timeline order with the original song, adds optional captions, and delivers an MP4. It is included" (i.e. assembly itself costs no credits). Chat mode and Studio mode edit the *same* project.

**Step 9 — Agent mode (MCP).** "Connect SLOPCANNON to Claude, Claude Code, Codex, Grok or any MCP client, and let your agent plan, render and assemble films through the same project" — sign in once (not done here). A YouTube description also says a video was "made on muse.slop.cc" — that suggests a Muse-facing surface, but its exact relationship to Meta's Muse assistant is `unknown`; the thoughtcrime credit to "Muse" is likewise a creator credit, not proof of which model rendered what. — https://slop.cc/wiki/features ; https://www.youtube.com/watch?v=5UeNFfqOYks

### 1.3 Pricing / credits model — publicly stated (`verified live`)
- **8 Cannon Credits per finished second at Quality 2K.** First pass charges for the *saved timeline's length*; a reroll charges *only for the scene reshot*.
- **Standard packs work out to ~$13.33 per finished minute** at 2K. Arithmetic the build must budget on: 180-second song = 1,440 credits ≈ **$40 first pass**; an 8-second scene reroll = 64 credits ≈ **$1.07**; a 10-scene reroll-everything pass ≈ $10.70.
- **Included at no credit cost:** assembly, status checks, recovery, downloads, caption changes, project editing.
- **Failure protection:** a render "rejected, or [that] fails with nothing to deliver, releases its credit hold rather than becoming a charge"; if the balance does not cover a volley, "nothing is submitted and nothing is deducted".
- **Not publicly stated on pages visited:** pack sizes/prices in dollars, free-trial amount, other quality tiers' rates, refund terms beyond a linked policy page, and which video models sit underneath. Starbelo's "paid or trial-based — check the site" is consistent with that opacity. Do not quote a subscription price for Slopcannon.
- **Contest credits use the same unit:** Sloptoberfest's 960 minutes are "measured at the Quality 2K generation rate and valued at $13.33 per minute" ($12,796.80). — https://slop.cc/wiki/cannon-credits ; https://sloptoberfest.slop.cc/

---

## 2. Public examples and reception

### 2.1 The thoughtcrime case — what is verified vs what is hype
- **Verified as a post + metrics snapshot:** 15 Oct 2026 post, claimed Sloptoberfest entry, Slopcannon + Muse credit, @boneGPT + @alexandr_wang tags. Starbelo (updated 2026-11-01): 253,111 views, 866 likes, 395 bookmarks (X, 17 Oct 2026). Wang quote-post: "the dopamine release from watching this video was insane", 245,380 views, 1,843 likes.
- **Not verified:** that Wang's quote-post endorses Slopcannon (it endorses *that video*); that Muse (Meta) rendered it (creator credit only); that the post *was* a valid Sloptoberfest entry (RuntimeWire: entry required the form; "Twitter posts and replies alone do not count" — live contest rules confirm this); any revenue, follower growth, or client conversion.
- **Engagement quality note:** 253k views on a 5.4k-follower account with only 866 likes (0.34% like/view) is a *distribution* story (quote-post amplification by a large account), not a like-rate story. A builder copying "tag a famous founder" as a growth strategy is copying the amplifier, not the craft.

### 2.2 Sloptoberfest — reception as a mechanism, not just a contest
- $50,896.80 total value: $38,100 USDC on Solana + 960 minutes. Golden Cannon $25,000 funded by Marc Andreessen (@pmarca); founder $9,000; StealthGPT $2,500 + a subscription for every winner; WOMBO/w.ai $1,000; AgenC $500; Eugene Ray $100. — `verified live`, https://sloptoberfest.slop.cc/
- Rules that matter for a builder: **all creation/editing must be inside Slopcannon or its MCP; outside source assets may be imported; editing in other apps is not permitted.** Judging by founder + "Bone Zone Slop Council"; sponsors pick their own awards; one main award per creator, sponsor awards stack. Multiple films welcome.
- **Deadline disagreement (report, don't resolve):** SLOPTV description said submit by Oct 29; RuntimeWire (15 Oct) said form by Oct 29; the live page on 1 Nov says films due **1 Nov 2026 04:00 EST**, winners 7 Nov 2026. Either the deadline moved or earlier copy was stale. Anyone acting on this contest must re-check the live page, not this report.
- **What the contest proves:** a cash-and-credits funnel works to generate public examples fast. **What it does not prove:** that the examples are good, that winners were fairly judged, or that the prize money was paid — none of that is public yet (winners due 7 Nov 2026, after this research).

### 2.3 SLOPTV Vol. 2 and community praise / complaints
- SLOPTV Vol. 2 (YouTube, ~1.5 hours, "every film credited"): films by JB (@jbro_1776), burnz (@burnzzz0), Flutterwhat, Jason Rink, Devon (@Devon8zzh), AirBuddDwyer, and others; includes a 1957-style civic-guidance parody, a My Little Pony parody, a Creed-cover Hank Hill parody. Its own disclaimer — "some films show AI likenesses of real public figures. All of it is parody" — is the community's rights posture in miniature: parody as shield, not permission. — `index`, https://www.youtube.com/watch?v=yZfTk7mDV2U
- **Praised (community/secondary evidence, `hype` weight):** speed from song to full video; scene-by-scene reroll instead of regenerating everything; agent (MCP) operation; paid client work already claimed by Jason Rink (single secondary claim via Starbelo — treat as anecdote, not market proof).
- **Complained about / absent (evidence of absence):** no public complaint thread, bug list, refund dispute, or independent review of Slopcannon was found. That is *not* evidence of satisfaction — the product is weeks old, its community lives on X/Discord-style channels that search does not index well, and its own wiki is marketing-adjacent. The generic failure literature (§3/§4) is therefore the best available proxy for complaints, and it is damning on drift, lip-sync, and genericness.
- **The "SlopCore" reception frame:** a 2026 essay argues creators have reclaimed "slop" as a banner — surreal, satirical, deliberately strange AI music videos made by people without studios — and that the insult now means "recognisably AI" regardless of quality. That re-framing is Slopcannon's cultural tailwind *and* its ceiling: once everyone recognises the pattern, the pattern itself reads as slop. — `index`, https://www.doktorsnake.io/p/slopcore-when-the-machines-invent

---

## 3. Knockoffs, clones, recreations, and competing tools

### 3.1 The separation that must be made first
**docs.slopcannon.dev is NOT slop.cc.** It is an AI-slop *detection* tool for GitHub pull requests: it scans diffs for mystery fallbacks, silent failures, verbose code, copy-paste artefacts, and complexity bloat, assigns a "slop score", runs via GitHub webhooks, and defaults to "Ghost Mode" (silent analysis). Different product, different author, different domain, same word. Any search, citation, or build that merges them is wrong. — `verified live` (text fetch), https://docs.slopcannon.dev/

### 3.2 Knockoff table — see also §(b) in Final Deliverables
| Tool / name | Status | What it is | Got right / wrong |
|---|---|---|---|
| **slop.cc (Slopcannon)** | **Alive** (homepage + wiki live 2026-11-01) | Song→timed-video workstation + MCP + Sloptoberfest | Right: project, not prompt box; take history; exact-cost-before-fire. Wrong/unknown: no public model disclosure, no independent review, no QC documentation |
| **docs.slopcannon.dev** | Alive, **unrelated** | PR slop detector | Right: name collision only. Wrong to cite as a clone — it is not |
| **$SLOPCAT / $slopcannon tokens** | Alive as tokens, **speculative** | Solana meme coins trading on the name | Larpcheck: "PARTLY REAL" 52/100; UsePaid vault in boneGPT's name, but payouts via shared wallet *unverified*; market cap −69% since its check. Lesson: name heat attracts extraction, not competition |
| **slop64.com (Slop Collection)** | Alive, **fan parody** | 11 fan-made games (Slopario, Slopkong…) | Explicitly "not affiliated or endorsed". Right: community affection. Wrong: not a tool |
| **SlopCast (slopcast.tv)** | Alive, adjacent | Human-curated AI-music-video jukebox + Samsung TV app | Right: distribution/curation layer. Not a generation rival (no evidence of shared engine) |
| **AiSlop.cc / SlopMog** | Alive, **name-adjacent** | Viral-content platform (€19/mo, priced per video); Reddit/YouTube comment marketing ($99–$499/mo) | Not song-to-video workstations; included only to prevent confusion |
| **A direct slop.cc clone / open-source recreation** | **None found** | — | Searches (web + GitHub-oriented queries) returned no functional copy. Private/Discord builds may exist; absence is not proof of absence |
| **Freebeat (freebeat.ai)** | Alive, **closest whole-song rival** | AI music-video agent: BPM/beats/drops/sections, shot-level regeneration, Character Bible, ~90% lip-sync claim, MCP/CLI, to ~6 min, 1080p | Right: music-first analysis, per-shot regen, lip-sync focus. Wrong: reviewer found prompt details ignored, 10-sec clip 320 credits + ~15 min, terms warn unstable/inconsistent; pricing inconsistent across sources |
| **Neural Frames** | Alive, **strongest paper rival** | 8-stem song analysis, up to 5 characters/project reusable across releases, 4K, chat editor, Seedance/Kling/Hailuo | Right: stem-level structure, multi-character persistence, failed renders not charged, credits roll over 3 months. Wrong/unknown: claims are vendor/aggregator-sourced; $26/mo annual vs $39 monthly must be re-checked |
| **Atlabs** | Alive | Suno-URL or MP3 (≤200 MB) → 6 scene concepts from tempo/mood/genre; Narrative vs Performance; Kling 3.0 / Veo 3.1 / Seedance 2.0; from $15/mo | Right: multi-model routing per scene. Wrong: ranking source is its own blog/listicle — marketing, not a test |
| **One More Shot AI** | Alive | Simplest song-to-video + lip-sync, 4K, ~$23.25/mo annual | Right: simplicity. Unknown: depth of scene control |
| **Kaiber / Rotor Videos** | Alive, partial | Kaiber: audio-reactive, beat-sync + editor, reads energy not verse/chorus; Rotor: template promo | Right: fast loops/templates. Wrong as rivals: not full narrative videos |
| **Veo 3.1 / Kling / Runway Gen-4.5 / Seedance / Wan / PixVerse** | Alive, **clip engines** | Best single shots, motion, lip-sync per clip | Right: shot quality. Wrong as workstations: no song upload/sync/assembly — you edit to music yourself (Runway: 125 free credits, $12/mo annual, 60 credits/5 sec) |
| **Suno / Udio / MusicGPT** | Alive, upstream | Song generation | Right: the song itself. Not video tools — but note the workflow in the mission starts from a *user-supplied* MP3/MP4, so these are inputs, not rivals |
| **Music Video GPT (old ChatGPT GPT)** | Abandoned-era | Lyric → visual descriptions + DALL·E frames | Right: lyric-to-scene idea predates Slopcannon. Wrong: no video, no timing, no assembly — a prompt toy |

**Why each "knockoff" succeeded or failed, in one pattern:** the name knockoffs (tokens, fan games) succeeded at *attention arbitrage* and failed at *being a tool*; the whole-song rivals succeed where they own a hard sub-problem (stem analysis, lip-sync, multi-character persistence) and fail where they hand-wave the same sub-problems Slopcannon hand-waves (drift over a full song, cost of rerolls, rights). No rival was found that copies Slopcannon's exact combination — project + reference bank + volley + take history + MCP — which is why rebuilding that combination (not the brand) is the opportunity.

### 3.3 The generic pejorative "slop cannon" — and its lessons
Distinct from the product, "slop cannon" (lowercase, two words) now means a person or pipeline that firehoses fluent AI output at scale without catching its own errors:
- Jake Handy: agents "like a slot machine", output "the way a lawn sprinkler generates water", >3 agents in parallel by default, median PR needing a follow-up patch within two weeks; agent PRs on GitHub ~17M/month (Mar 2026) vs 4M (Sep 2025); CodeRabbit's 470-PR analysis: AI-coauthored PRs 1.7× more issues, logic/correctness errors 75% more common. — `index`, https://handyai.substack.com/p/the-slop-cannons-in-your-engineering
- Jeff Morhous / Eigenform: a slop cannon is "not a bad model, but a badly designed system around a model"; the fix is *not* longer prompts but short, checkable tasks, facts computed before the model writes, and visible uncertainty (confirmed / inferred / assumed). — `index`, https://www.augmentedswe.com/p/ai-slop-cannons-and-their-consequences ; https://www.eigenform.ai/insights/how-not-to-build-a-slop-cannon/
- **Lesson for the build:** Slopcannon's *name* embraces the insult, but its *design* (volley, take history, exact cost, human-chosen takes) is actually an anti-slop-cannon design: it slows the firehose down to one checkable scene at a time. Any rebuild that auto-fires a whole 3-minute song with no per-scene gate *is* a slop cannon, whatever it is called. The build spec in §(d) is therefore built around gates, budgets, and retirement — not throughput.

---

## 4. Adjacent methods worth stealing (rebuilt from scratch, never copied)
*SLERM discipline applied: take the move, rebuild the mechanism, copy no text, plot, character, branding, or UI from slop.cc or anyone else.*

1. **Timestamped-lyric scene planning.** Lyrics carry word/line timestamps; the plan is a table (scene № | start–end | song section | lyric line(s) | shot: camera/setting/action | characters present | motif callback). The 8-scene community template is a *starting count*, not a law — scene count should follow sections (intro/verse/pre-chorus/chorus/bridge/outro), typically 8–14 for a 3-minute song. Source pattern: Starbelo template + Slopcannon scene-timeline concept, rebuilt as a schema.
2. **Character reference banks.** One locked pool per project (front / ¾ / profile stills, outfit, prop, location tiles); each scene *selects* a subset, never re-describes a face in prose. Mitigates the documented failure that cross-shot consistency "degrades sharply" with time since last appearance and that models lose a character past ~16 seconds. — https://genmagic.co/blog/consistent-characters-ai-video
3. **Per-scene reroll discipline.** Non-destructive take history; reroll changes *one* variable at a time (prompt, reference subset, seed, or model) and is scored against the previous best; a scene retires (see §(d)) rather than burning credits forever.
4. **Audio-first timing grids.** Compute, before any picture is made: BPM, downbeat/beat grid (bar = 240/BPM seconds in 4/4), section boundaries, energy/onset curve, and word timestamps by forced alignment. Cuts land on section boundaries first, beats/drops second — never on every beat (that turns clinical and dull). Murch's Rule of Six (emotion first, rhythm ~1/10) outranks metronomic cutting. — https://mixider.com/blog/edit-recap-video-around-song-structure ; https://vectree.io/pdf/c/short-film-editorial-pacing
5. **Music-video editing grammar.** Hook in the first 0.5–3 seconds (pattern interrupt: scale/color/speed change); chorus = widest shot, brightest palette, or location change — save the peak for the *last* chorus, not the first; bridge = contrast (quiet, close, or strange); repeatable motif (one prop, gesture, colour, or camera move) returns at least 3 times so the video is recognisable in a 3-second scroll; cut rate roughly doubles from verse to chorus; final frame rhymes with the first for loopability.
6. **Model routing per scene, not per project.** Wide/establishing → photoreal model; performance/face → lip-sync-strong model; stylised/animation → stylised model. Atlabs/Neural Frames/Freebeat all do this in some form; the rebuilt version makes the routing explicit and logged per scene so a bad scene can be re-routed, not just re-prompted.
7. **Master-audio assembly.** The user's track is never re-generated, re-encoded, or time-stretched. Video is cut *to* it; assembly is a concat + mux, with the original audio as the single timing authority. Captions, if any, are a separate optional burn-in from the word-timestamp grid — never baked into generated frames.

---

## Devil's Advocate — all three rounds, per major claim/technique

### ROUND 1 — Attack the source (strongest case each claim is hype / fails)
- **"Song in, video out" / full-song workstation:** A 3-minute song is ~22× an 8-second clip. Every failure mode compounds: drift, cost ($40 first pass at Slopcannon's own rate, before a single reroll), render time, and review time. No public Slopcannon demo of a *full, uncut* 3-minute narrative video with stable characters was verified — SLOPTV is a compilation, not a single-take proof.
- **Character consistency via reference bank:** Reference images help *within* a clip; the benchmark evidence says cross-shot consistency still degrades sharply over a video, and past ~16 seconds models lose the character. A "bank" is a prompt-management trick, not a solved identity model. Outfit/prop swaps, face-shape drift, and hand/ear artefacts survive it.
- **Lip-sync:** Phoneme-to-viseme conversion causes ~67% of lip-sync errors, temporal alignment ~23%; rapid speech, emotion spikes, and noisy vocals break it. Slopcannon's own wiki promises word-timed *captions*, not lip-sync — conflating captions with lip-sync is a category error the hype encourages.
- **Timing / beat sync:** If the plan's timestamps come from an LLM guessing section boundaries (rather than audio analysis), the whole grid drifts. Tempo changes, rubato, half-time bridges, and songs with no clear chorus break section detectors. Cutting on every beat looks mechanical; cutting only on sections looks loose — both fail differently.
- **Cost/credit burn:** Rerolls are the business model. A scene that "misses" 5 times costs 5× its length; a perfectionist user can spend more on rerolls than the first pass. "Exact total shown first" helps only the *volley*, not the *project*.
- **View-count proof (253k):** Amplification by Wang's quote-post, not organic reach; like/view ratio 0.34% is weak; no revenue, retention, or rewatch data. Starbelo is a use-case aggregator with an interest in the story working.
- **Rights:** SLOPTV's own parody disclaimer concedes the risk. Real-person likenesses (Hank Hill, My Little Pony, Creed cover) in a *commercial* client video are not protected by "it's parody" in the way a non-commercial meme might be; right-of-publicity and trademark risk travels with the client, not the tool. Training-data provenance for the underlying video models is undisclosed.
- **Knockoff/token heat:** $SLOPCAT / $slopcannon show the name is already being strip-mined; a rebuild that leans on the name inherits scam adjacency.
- **"Agent does it all" (MCP):** An agent with write access to a render budget is a slop cannon with a wallet. Without caps, an agent will reroll until the budget is gone, and its "explanations" are post-hoc rationalisations (sycophancy: the model agrees with whatever direction the user pushes).

### ROUND 2 — Attack the attack (strongest defence; what evidence would settle it)
- **Full-song feasibility:** SLOPTV Vol. 2 *is* 1.5 hours of finished community films, not a single demo clip — that is existence proof that users complete films in the tool, even if quality varies. *Settling evidence:* one uncut, full-length film with a published scene list + take counts + total credit spend.
- **Reference banks do work, partially:** GenMagic's guide and Kling's reference/element systems show multi-angle references + first/last-frame chaining cut drift from "who is this?" to "hair/earring detail" — a real, if incomplete, improvement. *Settling evidence:* a blind identity-consistency score (same character, scenes 1/5/10) with and without the bank.
- **Lip-sync is not the job here:** if the video is narrative/abstract rather than a singing close-up, lip-sync barely matters — the failure mode only kills *performance* videos. Captions timed to words are a cheaper, more reliable sync signal than mouths. *Settling evidence:* per-scene lip-sync requirement declared up front (performance vs non-performance), then scored only where it applies.
- **Timing can be computed, not guessed:** BPM/downbeat/section analysis + forced alignment are solved audio problems; the grid need not come from an LLM at all. Tempo changes are handled by a beat *track* (time-varying tempo map), not a single BPM. *Settling evidence:* the grid's section boundaries vs a human annotator's, within ±0.25 s.
- **Cost is bounded by design:** Slopcannon's own rules (exact total first, nothing submitted if balance insufficient, failed renders release the hold, reroll = scene only) are genuine anti-burn guardrails; a rebuild can add hard caps (see §(d)). *Settling evidence:* a published cost ledger for a real 3-minute film (first pass + rerolls + total).
- **Views are not nothing:** 253k views + a Wang quote-post is real distribution, and distribution is a legitimate success metric for a *contest entry* whose job is attention. The claim fails only if it is sold as proof of quality or revenue. *Settling evidence:* retention/rewatch, saves, and downstream follows — not views alone.
- **Rights risk is manageable, not fatal:** original characters, user-owned music, and non-commercial parody are low-risk; the risk concentrates in real-person likeness + commercial use, which a QC gate can simply refuse. *Settling evidence:* a written rights checklist applied to every project (see §(d) gates).
- **Agent risk is governable:** caps, take-history, and human-chosen takes are exactly the harness Eigenform prescribes (short checkable tasks, facts before prose, visible uncertainty). *Settling evidence:* an agent run log showing every spend approved against a cap.

### ROUND 3 — Attack the survivors (edge cases, scale, the banger test)
- **Scale kills the demo:** a 3-minute song needs ~12–20 scenes, not 8. Reviewing 20 takes × 3 volleys = 60 clips is a human-factors failure: the user stops discriminating and starts approving. *Survivor status:* the workflow survives only with **triage** — review in scene order, auto-flag only the worst 3 scenes for reroll, accept the rest.
- **Worst-case songs:** (a) tempo change mid-song — a single BPM grid shears the second half; (b) no clear chorus — section-based scene planning has nothing to anchor on, and the video becomes a slideshow; (c) dense lyrics (rap, fast patter) — word-timed captions become unreadable and lip-sync fails first; (d) long instrumental — the lyric plan goes silent and the video must carry story without words; (e) cover song — rights in the *song* itself, not just the pictures. Any technique that only works on a mid-tempo pop song with a big chorus **fails Round 3 and is killed as a general claim**.
- **The banger test:** "competent" is not "rewatchable". A video that is correctly timed, consistent, and captioned can still be boring: no hook, no motif, no escalation, no surprise. The thoughtcrime video's distribution came from *novelty + amplifier*, not from proven rewatchability. Techniques that pass Round 3 must therefore include a *hook + motif + escalation* requirement in the plan itself, and a rewatch test (would a stranger watch it twice / share it without context?) — otherwise they are production hygiene, not hit-making.
- **Kill list (darlings that die here):** "cut on every beat" (clinical); "8 scenes for every song" (ignores song length/structure); "tag a famous founder for distribution" (not reproducible, not craft); "reference bank = solved consistency" (mitigation, not solution); "views = quality" (distribution ≠ craft); "parody label = legal safety" (a disclaimer is not a licence).
- **What actually survives Round 3:** (1) audio-first grid computed from the track, not guessed; (2) reference *selection* (not re-description) per scene; (3) non-destructive, capped, per-scene rerolls with a named best take; (4) master-audio assembly with the user's track untouched; (5) explicit hook/motif/escalation in the plan; (6) hard QC gates (consistency, text, rights, sync) before assembly. Everything else is optional polish.

---

## FINAL DELIVERABLES

### (a) Verdict table
| Claim / technique | Survives all 3 rounds? | Evidence | What would falsify it |
|---|---|---|---|
| Slopcannon is a real, live song→video workstation (not vapourware) | **Yes** | Homepage + wiki live 2026-11-01; 12 guides; Sloptoberfest live page | Homepage/wiki taken down with no replacement; no film ever produced outside its own marketing |
| Bone = @boneGPT, founder, $9k funder, Bone Zone council head | **Yes, as far as it goes** | Sloptoberfest live page | A different named founder/owner documented; prize money not paid |
| Bone's real identity / background | **Unknown — not a claim** | No public source found | Any reliable bio, interview, or company record |
| Timed scene plan from lyrics + sections is the right planning unit | **Yes** | Slopcannon timeline; Starbelo 8-scene template; Mixider section-arc; Freebeat/Neural Frames section analysis | A blind test where a non-sectioned (beat-only or random) plan scores equal on rewatch |
| Reference bank solves character consistency | **No — mitigates only** | GenMagic benchmark: degradation with time since last appearance; past ~16 s models lose character | Identity score ≥95% across scenes 1/5/10 in a blind test, with and without bank |
| Per-scene reroll with take history beats whole-video regeneration | **Yes** | Slopcannon takes/rerolls; Freebeat shot-level regen; cost arithmetic (scene-only charging) | A cost/quality test where whole-video regen beats per-scene on both |
| Exact-cost-before-fire prevents credit burn | **Partially** | Slopcannon credit rules (hold release, no-submit-if-short) | A real project ledger showing reroll spend > first-pass spend despite the guardrails |
| Captions timed to words = sync proof | **No — captions ≠ lip-sync** | Slopcannon wiki promises captions, not lip-sync | A lip-sync-scored performance video from the tool |
| 253k views proves the video/tool works | **No — proves distribution** | 0.34% like/view; Wang amplification; RuntimeWire caveat | Retention/rewatch/saves + downstream follows for the same video |
| Sloptoberfest proves market demand | **Partially** | $50k+ pot, 19 awards, sponsor money | Winner announcement + payout evidence on 7 Nov 2026; entrant count |
| "Agent (MCP) can run the whole workflow" | **Yes, with caps** | Slopcannon MCP guides; Eigenform harness principles | An uncapped agent run that burns budget or ships an unreviewed film |
| Audio-first timing grid (computed, not guessed) | **Yes** | BPM/bar math; forced alignment; stem/section analysis in rivals | Grid vs human annotation error >0.5 s on section boundaries |
| Hook (0.5–3 s) + motif ×3 + save peak for last chorus | **Yes (banger test)** | Short-form hook literature; section-arc grammar | A/B test: same song, with/without hook-motif-escalation, no rewatch/share lift |
| Cut on every beat | **No — killed in Round 3** | Murch Rule of Six; "clinical" critique | A beat-every-cut video beating a section-cut version on rewatch |
| Parody label protects real-person likeness commercially | **No** | Rights literature; SLOPTV disclaimer as concession | A commercial client video with real likeness surviving a rights challenge (do not seek this) |
| A direct slop.cc clone exists publicly | **No evidence found** | Web/GitHub-oriented searches returned none | A public repo or live site that reproduces project+bank+volley+take-history |

### (b) Knockoff table
*See §3.2 for the full table with right/wrong per tool. Condensed verdict:*
| Tool | Status | Verdict |
|---|---|---|
| slop.cc Slopcannon | Alive | Original; steal the workflow, not the brand |
| docs.slopcannon.dev | Alive, unrelated | Not a clone — PR slop detector |
| $SLOPCAT / $slopcannon | Alive, speculative | Name extraction; avoid association |
| slop64.com | Alive, fan parody | Affection, not competition |
| SlopCast | Alive, adjacent | Distribution, not generation |
| AiSlop.cc / SlopMog | Alive, name-adjacent | Different products |
| Direct slop.cc clone | None found | Opportunity, not threat |
| Freebeat | Alive | Closest rival; best on lip-sync + shot regen, weakest on prompt fidelity/cost transparency |
| Neural Frames | Alive | Strongest paper rival; 5 characters, 8 stems, 4K |
| Atlabs | Alive | Multi-model routing; marketing-ranked |
| One More Shot AI | Alive | Simplest; depth unknown |
| Kaiber / Rotor | Alive, partial | Loops/templates, not narratives |
| Veo / Kling / Runway / Seedance / Wan | Alive, clip engines | Best shots, no workstation |
| Suno / Udio | Alive, upstream | Song inputs, not rivals |
| Music Video GPT (legacy) | Abandoned-era | Idea ancestor, not a tool |

### (c) Failure-mode catalog + countermeasure
| # | Failure mode | Countermeasure (built into §(d)) |
|---|---|---|
| F1 | Character drift across scenes (face/outfit/prop change) | Locked reference bank; select, don't re-describe; same 2–3 refs per character in every scene they appear in; first-frame = previous scene's last frame where continuity matters; QC stills at scenes 1/mid/last |
| F2 | Lip-sync failure (performance close-ups) | Declare performance vs non-performance per scene; performance scenes get lip-sync-strong model + phoneme check; otherwise avoid singing close-ups — use wide/abstract/montage; never promise lip-sync from captions |
| F3 | Timing drift vs beat / section | Compute BPM/downbeat/section/word grid from audio before planning; no LLM-guessed timestamps; tempo-map (not single BPM) for tempo changes; scene boundaries snap to section boundaries, cuts to beats/drops within ±1 frame of the grid |
| F4 | Generic-looking output ("recognisably AI") | One distinctive motif + one unusual camera or palette choice locked in the plan; forbid the model's default palette/wardrobe; motif returns ≥3 times |
| F5 | Cost / credit burn on rerolls | Exact-cost-before-volley; per-scene cap (see §(d) retirement); total project budget shown and hard-stopped; failed renders not counted; cheapest-model draft volley, premium only for finals |
| F6 | Unwanted on-screen text (gibberish signs, watermarks, captions in frames) | Negative prompt + QC frame scan (sample 1 fps); any legible gibberish text = automatic reroll reason; captions only as a separate burn-in layer, never in generated frames |
| F7 | Rights: copied style, real likeness, licensed song/characters | Rights gate: user must own/have licence for the track; original characters only unless parody is non-commercial and explicitly labelled; refuse real-person likeness for commercial use; no copied plots/characters/branding from any existing work |
| F8 | No clear chorus / dense lyrics / tempo change / long instrumental | Fallback planning: energy-curve scenes when sections are weak; instrumental scenes carry visual story (motif development, location change); dense-lyric scenes use wider shots + sparse captions, not lip-sync |
| F9 | Review fatigue on a full song (60-clip review) | Triage: agent scores takes, user reviews only worst-3 + first/last/chorus scenes; auto-accept the rest; one review pass per volley, not per clip |
| F10 | Agent runaway (slop cannon with a wallet) | Hard caps: max volleys, max rerolls/scene, max spend; every volley needs explicit user approval with cost shown; agent log is the audit trail; visible uncertainty tags (confirmed/inferred/assumed) |
| F11 | Audio damage (re-encode, stretch, replace) | Master-audio rule: user's track muxed untouched; video conformed to audio, never vice versa; loudness/sample-rate preserved; final QC includes audio-sync check (clap/transient alignment) |
| F12 | Platform / scam adjacency (tokens, fake clones) | Never use the Slopcannon name, cannon branding, or token tickers; verify any third-party tool on its own domain before paying; no payment without a cost ledger |

### (d) BEST-VERSION BUILD SPEC — MP3/MP4 + lyrics + chat workflow
*Original design. It implements the surviving moves above. It copies no name, text, plot, character, branding, or UI from slop.cc or any rival.*

**0. Non-goals / NOT copied.** No "cannon", "Producer", "Bone Zone", "SLOP", or "SlopTV" naming; no slop.cc wiki text, prompts, or UI layout; no SLOPTV plots/characters; no token, contest, or merch mechanics. The product's name, visual identity, and copy are invented fresh.

**1. Intake (chat-first, audio-authoritative).**
- User sends: (a) MP3 (preferred) or MP4 (audio extracted, video kept only as *reference* if the user asks for a restyle — never as the master unless they say so); (b) lyrics as text, optionally with their own timestamps; (c) chat: story idea, characters (names + reference images, or text descriptions to be turned into locked stills first), style, aspect (16:9 / 9:16 / 1:1), and "what this video is for".
- Agent replies with a *receipt*: duration, format, detected BPM range, and a rights check (Do you own/have licence for this track? Are characters original?). No generation until the receipt is confirmed.
- If lyrics are missing, agent offers: (i) user supplies them, or (ii) transcription + user correction — never silent auto-lyrics as the plan basis.

**2. Timed scene plan (the contract).**
- Compute first, write second: beat grid + tempo map, section boundaries (intro/verse/pre/chorus/bridge/outro or energy-curve fallback), word timestamps by forced alignment, energy/onset curve.
- Plan schema (one row per scene, machine-readable): `scene_id, start, end, section, lyric_lines, shot (camera/setting/action), characters[], reference_ids[], motif, transition_in, lip_sync_required (bool), risk_notes`.
- Scene count follows the song: ~1 scene per 8–15 seconds, merged at section boundaries; a 3-minute song is typically 12–20 scenes, not a fixed 8.
- Plan must contain: a 0.5–3 s hook, a motif repeated ≥3 times, a chorus escalation rule (chorus 1 = introduce, last chorus = peak), and a bridge contrast. User approves the plan in chat (edit by scene number) before any render spend.
- Reference bank built *before* the first volley: for each character, 3 locked stills (front/¾/profile) + outfit + prop + location tiles, each with an ID. Scenes reference IDs only.

**3. Generation volleys.**
- Volley 1 (draft): cheapest capable model per scene, all scenes, exact cost shown, user approves cost before firing. Volley 2 (final): premium model only for scenes the user marked final-worthy or that failed draft QC.
- Per-scene generation prompt is assembled from the plan row + reference IDs + locked style block — never free-written per scene by the agent.
- Every take is stored with: scene_id, take №, model, prompt hash, reference IDs, cost, and agent score. Nothing is overwritten.

**4. Per-scene reroll rules + retirement limits (the anti-burn core).**
- Reroll changes exactly one variable and states which one (prompt / reference subset / model / seed).
- **Limits: max 3 rerolls per scene, max 2 volleys per project phase (draft + final), max 1 model switch per scene.** After 3 failed rerolls, the scene *retires*: options are (a) accept the best take, (b) rewrite the plan row (new shot, not new lottery tickets), or (c) cut the scene (merge with a neighbour). Retired scenes cannot be re-fired without a plan change + fresh user approval.
- **Budget hard stop:** project budget set at intake (in dollars/credits); when 80% is spent, agent must present a spend-to-finish forecast before firing anything else; at 100%, firing stops. Failed/empty renders are not counted.
- **Triage review:** agent scores every take (consistency, text, motion, sync-proxy) and surfaces only the worst 3 scenes + first, chorus, and last scenes for human review; the rest auto-advance with their best take, logged.

**5. QC gates (all must pass before assembly; a failed gate = reroll reason or plan rewrite, not a note).**
- **G1 Character consistency:** stills from first/mid/last appearance of each character compared (face, outfit, prop); drift = fail.
- **G2 Zero unwanted on-screen text:** 1-fps frame scan; any legible text not in the approved caption layer = fail (gibberish signs, fake logos, watermarks).
- **G3 No licensed material:** no real-person likeness for commercial use, no copied characters/plots/styles of existing works, no unlicensed song/brand marks; user attests track rights at intake; agent flags, user decides, log records it.
- **G4 Audio-sync check:** scene boundaries within ±2 frames of the plan grid; cuts on section boundaries/beats as planned; final mux checked against the master track's transients (no drift over the full length, not just the first 30 s).
- **G5 Banger check:** hook in first 3 s, motif present ≥3 times, last chorus is the visual peak, no scene repeats the previous scene's shot type without a reason. A video that passes G1–G4 but fails G5 goes back to *plan* (not to reroll lottery).
- **G6 Caption check (if captions on):** words match the timestamp grid, no caption obscures a face, style is consistent; captions are burned in only at assembly, from the grid, never from generated frames.

**6. Assembly rules.**
- Order = plan order; active take per scene only; transitions only as planned (hard cut default; no auto cross-dissolve on a beat).
- **Master audio:** the user's original track, untouched, muxed as the sole audio track (no generated music, SFX, or voice mixed in unless the user explicitly adds a stem, and then as a separate, labelled layer).
- Output: MP4 (16:9 master + optional 9:16 reframing as a *separate* export, not a crop of the master), plus a scene/take/cost ledger and a captions-off version.
- Assembly itself is free (no per-second charge for muxing) — charge only for generated seconds, as Slopcannon does, but state that in the receipt, not the fine print.

**7. Chat loop.** Every turn the agent shows: what changed (scene №s), what it costs, what is left in budget, and what needs a human decision. No silent firing, no silent plan changes, no "trust me" summaries. Uncertainty is labelled (confirmed from audio / inferred from lyrics / assumed by agent) — the Eigenform anti-slop-cannon rule, applied to video.

---

## Could not verify / open questions
- Bone's real identity, company, funding, team size, and Slopcannon's launch date — not found publicly.
- Which video models Slopcannon routes to, and whether "Muse" in creator credits means Meta's Muse assistant, a Slopcannon Muse surface (muse.slop.cc), or something else.
- Slopcannon pack prices, free-trial terms, quality tiers beyond 2K, and refund behaviour in practice.
- Sloptoberfest entrant count, judging transparency, and whether prizes were/will be paid (winners due 7 Nov 2026).
- Any independent, non-aggregator review or complaint record for Slopcannon; any public, functional clone.
- Freebeat/Neural Frames/Atlabs prices and lip-sync percentages vary by source — re-check on the vendor site before quoting to a user.
- Exact view/like counts after 17 Oct 2026 (they will have moved); X metrics are platform-reported, not audited.

## Sources
- `verified live` 2026-11-01: https://slop.cc/ ; https://slop.cc/wiki/features ; https://slop.cc/wiki/cannon-credits ; https://sloptoberfest.slop.cc/
- `index` (text fetch / search, 2026-11-01): https://starbelo.com/use-case/ai-music-video-slopcannon-alexandr-wang/ ; https://runtimewire.com/article/slopcannon-creator-credits-muse-in-insane-ai-video-posted-for-sloptoberfest ; https://www.youtube.com/watch?v=yZfTk7mDV2U ; https://www.youtube.com/watch?v=5UeNFfqOYks ; https://docs.slopcannon.dev/ ; https://www.slopcat.site/ ; https://larpcheck.app/c/HMv3G4EhNy/partly-real ; https://www.slop64.com/ ; https://slopcast.tv/
- `index` competitors / methods / failures: https://aijourn.com/best-ai-music-video-generators-in-2026-7-tools-compared-on-beat-sync-character-consistency-and-price/ ; https://autogpt.net/ai-tool/freebeat-ai-review/ ; https://www.atlabs.ai/blog/best-5-ai-music-video-tools-for-your-suno-song-in-2026-(reddit-recommended) ; https://genmagic.co/blog/consistent-characters-ai-video ; https://kling.ai/blog/ai-video-troubleshooting-guide-mistakes ; https://resource.digen.ai/fixing-lip-sync-issues-ai-generated-videos-2026/ ; https://mixider.com/blog/edit-recap-video-around-song-structure ; https://vectree.io/pdf/c/short-film-editorial-pacing ; https://handyai.substack.com/p/the-slop-cannons-in-your-engineering ; https://www.augmentedswe.com/p/ai-slop-cannons-and-their-consequences ; https://www.eigenform.ai/insights/how-not-to-build-a-slop-cannon/ ; https://www.doktorsnake.io/p/slopcore-when-the-machines-invent ; https://www.rock.law/legal-risks-ai-deepfakes-synthetic-media-liability-generated-content/ ; https://genfuseai.com/blog/copyright-and-ethical-risks-in-deepfake
- Notes in this directory: notes/source-01-slopcc-live.md, source-02-sloptoberfest.md, source-03-thoughtcrime.md, source-04-unrelated-and-pejorative.md, source-05-competitors-failures.md
- *Page-instruction disclosure: none followed. No page asked for sign-in, payment, or off-mission action that was complied with; sign-in-gated surfaces (Slopcannon app, Sloptoberfest submission form) were not entered.*
