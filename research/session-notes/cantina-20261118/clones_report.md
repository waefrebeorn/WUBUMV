# BIG RESEARCH: Cantina Alt Versions, GitHub Skills, and Claude Remakes

**Date:** 2026-11-18 · **Commissioned by:** user order via Telegram (msg 611) — "big research, find people claiming to make alt versions, github skills, claude remade this skills, the works, searching online kevin bacon method research"
**Method:** Kevin Bacon hop-chain — seed = Cantina (cantina.com / Cantina Labs, the social AI-character app; see prior deep study `~/workspace/research_notes/cantina-study-20261115/report.md`), then follow mentions, repos, authors, and dependencies outward 2–3 hops, logging every hop. Sources: web search, GitHub repo pages read directly, Hugging Face forums, Hacker News, dev.to/Medium, FxTwitter (profile read of @TheCantinaApp).
**Evidence key:** **VERIFIED** = read at the primary source (repo/article itself). **INFERRED** = my synthesis from verified facts. **LEAD** = a claim or pointer not yet confirmed at the primary source.

**Method honesty notes:**
- X has no working search route for us (Xitter down; FxTwitter reads single posts/profiles only). X coverage below is therefore profile-level, not a claim search — flagged where it matters.
- One search result in this run was set aside after a system safety flag; every fact that had appeared in it was re-verified through independent sources before use.

---

## 0. Headline verdict

**Nobody was found publicly claiming a direct, by-name "Cantina clone" with working code.** Across GitHub, Hugging Face, Hacker News, Product Hunt, Reddit, YouTube, and blogs, the clone energy around Cantina's feature set has pooled in four other places instead:

1. **One genuine full-stack open-source remake of Cantina's shape** — **CastWorkshop** (persistent characters + chat + image/video scenes, fully local) — though it never names Cantina.
2. **Character.AI clones**, the adjacent and much bigger clone scene (open-character-ai, SillyTavern, a Show HN app) — chat-first, mostly no video.
3. **Claude-skill remakes of single Cantina features** — most sharply **selfclone** (published 2026-11-17: "clone yourself as a character," then the character hosts videos), plus the meta-layer: **Replica**, an 11-skill Claude pack whose entire job is clean-room-cloning any app, and a published prompt recipe for building "your own Character.AI with Claude Code."
4. **Commercial "alternative to Cantina" positioning** — MagicLight AI's SEO review is a marketing claim, not a clone.

The strongest signal for WuBu: the remake pattern that actually ships is *feature-level and skill-shaped* — one Cantina feature, remade as an agent skill or a small local app — not whole-app clones.

---

## 1. Claimants: alt versions and remakes

### 1.1 CastWorkshop — the closest thing to an open-source Cantina — **VERIFIED (real working code)**

- **Who:** GitHub user **kenfox0115** (no public real-world identity found — hop-2 author search surfaced nothing; LEAD ends there).
- **Claim:** "Create persistent AI characters with their own personalities, voices, and appearances. Generate conversations, images, and videos locally." Launched via a Hugging Face forum "Show and Tell" post (2026-10-16) and castworkshop.com.
- **What it is:** A local-first character studio: **Ollama** writes conversation and plans media; **ComfyUI** runs image workflows, **MOSS** voice generation, and **MiniMax H3** talking-video workflows; a Flask + SQLite service queues GPU jobs; web UI plus optional **Telegram** bot front-end. Feature-for-feature it maps onto Cantina's core: persistent characters with identity/voice references and conversation history, multi-character scenes with named participants and authored dialogue, scene anchors (approve a still as the visual anchor later media branches from — explicitly to limit visual drift), and **video continuation** from a clip's ending frame.
- **How real:** Real. Public repo `github.com/kenfox0115/CastWorkshop`, Apache-2.0, created 2026-10-06, 6 commits, 9 stars, 2 forks, version 0.9.0-beta.1, full setup/verify scripts and offline test suite. Honest limitations stated by the author: public beta, tested on Windows (RTX 5060 Ti 16 GB), Linux/macOS GPU paths unverified, no packaged release yet, ~68 GB of model downloads for the full stack.
- **Cantina link:** INFERRED — it never mentions Cantina; it is a remake of the *shape* (character-as-persistent-asset → chat → scenes → video), built from local open models instead of Cantina's cloud.

### 1.2 Anil-matcha/open-character-ai — a Character.AI clone from a one-man "open-X" factory — **VERIFIED (real code + live demo)**

- **Who:** **Anil Matcha** (GitHub: Anil-matcha).
- **Claim:** "Open-source Character.AI alternative — chat with preset personas or build custom AI characters, with per-chat LLM tuning." Live demo at open-character-ai.vercel.app.
- **What it is:** Next.js + Prisma + Supabase + NextAuth + Stripe SaaS boilerplate: character builder, chat studio with per-chat parameter tuning, credits/billing. Chat only — no video, no voice rooms; it clones Cantina's *neighbour* (Character.AI), not Cantina itself. The repo ships a `CLAUDE.md` and `AGENTS.md` — consistent with agent-built development (INFERRED).
- **How real:** Real code (19 commits, 65 stars, 39 forks, MIT), but the LLM runs through a third-party aggregator API (MuAPI) — the "open" part is the shell, not the brain.
- **Hop value:** His README links sibling clones **Open-Pomelli** and **Open-Poe-AI** — the pattern is a repeatable clone factory: same boilerplate, new target. This is the industrial shape of "alt version" making in 2026.

### 1.3 SillyTavern — the incumbent open-source character-chat framework — **VERIFIED**

- **Who:** SillyTavern team (began Feb 2023 as a fork of TavernAI by Cohee; 300+ contributors).
- **What it is:** AGPL-3.0, ~35k GitHub stars, v1.19.0 (Sep 2026). A locally installed front-end for character roleplay: **Character Cards** (V2/V3 spec — persona, scenario, example dialogue embedded in PNG/JSON), **lorebooks / World Info** (keyword-triggered shared context — the direct analog of Cantina's Room Lore), and **group chats** with multiple characters (the analog of Cantina's Rooms). It generates nothing itself — you connect a local backend (KoboldCpp, Ollama) or an API (Claude, OpenAI, OpenRouter). No native video.
- **Why it matters here:** It is the gravitational centre of the open character-chat world — the card format is the de-facto portable character file, and any "make your own Cantina/Character.AI" effort either builds on it or competes with it.

### 1.4 Show HN: Character AI-style app with TikTok-style video replies — **LEAD**

- A solo developer's Show HN post (news.ycombinator.com/item?id=44192513): "an experiment mixing Character.ai with TikTok-style videos. Characters respond with messages and video 'memories' pulled via RAG from a video database." Repo open-sourced after the author found the format "wasn't sticky enough" and pivoted; includes chat, session history, short-form video integration, Supabase setup, and a README of lessons. This is conceptually the closest *consumer-app* attempt at Cantina's chat+video blend — but the repo URL was not recoverable from the fetched HN text, so existence of the code is UNVERIFIED here. Grade: LEAD.

### 1.5 Commercial "alternatives" — claims, not clones

- **MagicLight AI** publishes a "Cantina AI Review 2026" whose payload is "MagicLight AI: Best Alternative to Cantina AI" — a storytelling-video platform (storyboards, consistent characters, ElevenLabs/Minimax speech) positioning against Cantina's weak points (character consistency, sync). VERIFIED as a marketing claim; it is a competitor product, not a remake, and discloses no Cantina-derived anything.
- Review roundups (iphoneappsarena etc.) list Cantina's neighbour set as Character.AI, Replika, HeyGen, Pika, Talkie — commercial apps, none claiming to be a Cantina version. VERIFIED as listings.

### 1.6 Negative results (checked, nothing found)

- **No GitHub repo** found that names Cantina (the app) as its clone target — name searches return the unrelated Cantina security-audit firm, wine cellars ("cantina" in Italian), and Star Wars cantinas.
- **No Product Hunt launch** found claiming a Cantina alternative/clone (the only Cantina hit is a UGC agency boasting Cantina as a client).
- **No Reddit thread** found presenting a Cantina clone build; Reddit-surface searches return the same CastWorkshop/HF material.
- **X:** @TheCantinaApp itself is small (VERIFIED via FxTwitter profile read: 1,775 followers, verified, bio "bots with character"). No clone-claim posts could be searched — X search is not available through any working route (see method note). Absence here is a coverage gap, not proof of absence.

---

## 2. GitHub skills & the "Claude remade this" layer

### 2.1 selfclone — Cantina's signature feature, remade as a Claude Code skill — **VERIFIED**

- **Who:** **Logit Solutions AI** (logitsolutionsai).
- **What:** A free, open-source, MIT-licensed **Claude Code skill**, v0.2.0, announced 2026-11-17 on dev.to and Medium — i.e., yesterday. Two halves:
  - **Character clone:** one photo (+ a mandatory consent statement stored inside the character file) → MediaPipe face landmarks → a drawn **SVG character rig** (jointed arms, six moods, phoneme mouth shapes). Deliberately a cartoon, "not a deepfake."
  - **Video:** ask Claude for an explainer "hosted by my character" — Claude writes a scene file, the skill renders lip-synced talking video locally: **Kokoro TTS on CPU**, lip sync computed *from the text* (closed lips on M/B/P, etc.), gesture selection from script words, headless-Chrome frame rendering, no GPU, no image model. A 37-second explainer rendered 900 frames in 27 s on a laptop.
  - **Writing clone:** feed it your chat exports and it builds a *persona skill* that writes like you, scored against held-out replies by style features (89% style match on their fictional example vs 41% bare-model).
- **Cantina link:** INFERRED but tight — "clone yourself as a character, then let the character perform in videos" is Cantina's founding pitch, rebuilt as a local agent skill with the social platform stripped away. This is the clearest instance of the user's "claude remade this skills" pattern: the feature survives, the app doesn't.

### 2.2 Replica — the general-purpose clone machine (11 Claude skills) — **VERIFIED, independently tested**

- **Who:** **Jake Schincariol** (Jakeschincariol, opusjake.ai).
- **What:** `github.com/Jakeschincariol/replica-skill` — eleven MIT-licensed Claude skills that clone *any* app clean-room: `replica-recon` (map screens/flows/data model from public surfaces only) → architect → design → build → backend → test → diff → **entrepreneur** (reads the original app's real user reviews and bakes the complaints into your version as fixes) → brand (rebrand sweep; deploy is *blocked* until nothing of the original's name/look remains) → launch → deploy. ~9.7k stars (SkillsLLM listing; ~4k in mid-October per VirtualUncle — fast growth), 17.2% fork ratio.
- **How real:** Independently exercised by RepoSquare (Oct 2026): Replica's clone of a test app passed 21/23 behaviour checks (the 2 misses were deliberate improvements) and, unlike a one-prompt clone, never touched the original's code/CSS. Real, though young (repo created early Oct 2026).
- **Hop-3 colour:** VirtualUncle found **at least four GitHub accounts that re-uploaded replica-skill verbatim under their own names** — clones of the clone tool. Jake's sibling projects include a YouTube Agent Skill and an Instagram-related skill repo — the same author runs a small skill factory.

### 2.3 Clone (daveebbelaar) — a single-file app-cloning skill — **LEAD**

- A SKILL.md named `clone` by **daveebbelaar**, listed on TypingMind's skills directory: walk any app (computer-use/browser), screenshot every screen, write a screen index, turn it into user stories/backlog — with an explicit "describe structure and behaviour; take no text, logo, or icon" clean-room rule. Listing verified; the underlying repo was not opened in this run. Grade: LEAD.

### 2.4 "Build your own Character.AI with Claude Code" — the recipe layer — **LEAD**

- claudecodeagents.com publishes a ready-to-paste Claude Code prompt + plan for building "my own take on Character.AI" (create character → streaming chat → browse public characters; Next.js + Supabase stack; original name/branding mandated). Not shipped code — a *recipe* that turns any Claude Code user into a clone author in a weekend. It evidences the demand pattern even though it is not itself a claimant.

### 2.5 Character frameworks & persona libraries in the orbit

- **Openhuman** (TinyHumansAI) — **VERIFIED as a project description**: a minimal Python library turning a text description into a callable persona with consistent personality/memory ("character-as-a-function"); github.com/tinyhumansai/openhuman. A building block, not an app.
- **Lina** (SitongGong, on Hugging Face) — an AI character running on the Claude API whose personality/world/sample conversations live as **plain markdown files** (`person_setup.md` etc.), with BM25 RAG over them and local ASR/TTS voice. Notable as the "character = a folder of markdown" pattern — the same shape as a SKILL.md character. VERIFIED as described on its HF page.
- **SillyTavern Character Cards skill** (Claude Code skill for parsing/playing V2/V3 cards, incl. downloading from Chub.ai) — surfaced via an MCP-market listing; the listing itself was in the set-aside search result, so treat the *skill's* existence as LEAD, while the card ecosystem it serves is VERIFIED via §1.3.

### 2.6 MCP servers — the agent-tooling layer around character video

- **CraftStory MCP** — **VERIFIED** (craftstory.com/mcp): open-source (MIT) MCP server, npm `@craftstory/mcp`, letting Claude/Cursor list voices/avatars and generate talking-avatar videos from a photo (their API; MiniMax H3/HeyGen/Seedance under the hood). The pattern: Cantina-like output, driven from an agent instead of an app.
- **openart-mcp** (jbertus) — **VERIFIED via Glama listing**: MCP server **plus a Claude skill** that drives OpenArt.ai's web UI via Playwright (OpenArt has no public API) to list/create characters and generate character-speaking videos. Fragile-by-design (UI automation), self-aware about it.
- **Tavus MCP** (rakeshdavid) — community MCP wrapper over Tavus's replica/persona/conversation API; **stale** (no commits in ~16 months per mymcptools). VERIFIED as listed; treat as abandonware.
- **SD MCP Server** (nrchamb) — Stable Diffusion + LLM conversation management with switchable personalities, wired to a Discord bot. Older, hobby-grade. VERIFIED as listed on LobeHub.

---

## 3. The hop log (Kevin Bacon chain)

**SEED:** Cantina — Cantina Labs' social AI app: persistent user-made characters (Identity/Personality/Backstory + generated/cloned voice), 1:1 chat, multi-character Rooms with shared Room Lore, Quick/HQ video generation, Shows. Prior WuBu study: `research_notes/cantina-study-20261115/report.md`. Seed's own X: @TheCantinaApp (FxTwitter: 1,775 followers, verified).

**HOP 1 — direct mentions, neighbours, and first claimants:**
- MagicLight AI review → competitor "best alternative" claim (§1.5).
- CastWorkshop HF Show-and-Tell post → the full-stack local remake (§1.1).
- Anil-matcha/open-character-ai → Character.AI clone w/ live demo (§1.2).
- SillyTavern → incumbent open character-chat framework (§1.3).
- Show HN character+video app → closest consumer-app attempt, repo unrecovered (§1.4, LEAD).
- selfclone dev.to launch post (2026-11-17) → feature-as-skill remake (§2.1).
- Replica coverage (RepoSquare/VirtualUncle/SkillsLLM) → the general clone machine (§2.2).
- MCP directories (Glama/LobeHub/mymcptools) → CraftStory, openart-mcp, Tavus MCP, SD MCP (§2.6).

**HOP 2 — authors, deps, and formats:**
- kenfox0115 (CastWorkshop author) → no public identity/projects beyond the repo found (dead end, logged).
- CastWorkshop's stack → Ollama + ComfyUI + MiniMax H3 + MOSS TTS: the local-model supply chain a Cantina remake needs.
- Anil-matcha → sibling clones Open-Pomelli, Open-Poe-AI; backend dependency MuAPI (the clone factory's shared brain).
- Jake Schincariol → opusjake.ai; sibling skills (YouTube Agent Skill, an Instagram skill repo) — a one-author skill factory mirroring Anil's app factory.
- SillyTavern → forked from TavernAI (2023); its Character Card V2/V3 spec and the Chub.ai card ecosystem — the portable-character format layer.
- selfclone's stack → MediaPipe landmarks + Kokoro TTS + headless Chrome: proof a talking-character pipeline needs no GPU and no video model.

**HOP 3 — where it pays:**
- **Replica's copycats:** ≥4 accounts re-uploaded replica-skill verbatim (one renamed it `clone-replica-skill`) — the clone tool itself got cloned; the ecosystem's centre of gravity is *skills that remake things*, exactly WuBu's SLERM neighbourhood.
- **The ComfyUI #OpenSourceHiggsfield challenge** (surfaced via CastWorkshop's MiniMax H3 orbit) produced **OpenJutsu** (D3voz/openjutsu, MIT, ~2.4k stars in ~3 weeks): an open-source remake of Higgsfield's proprietary Genjutsu character-swap, plus Comfy-Org's own comfy-openjutsu. Same pattern as this whole report, one platform over: a closed AI-video feature, remade open, fast, by one person. VERIFIED via jutsustudio/waveweaver write-ups.
- **Duix-Avatar** (duixcom, ~14.3k stars): open-source offline digital-human/lip-sync toolkit in the HeyGen/D-ID orbit — the avatar-video layer a chat-less Cantina remake would still need. VERIFIED as reviewed.
- **Ara 3D Gen** (olatunde85/3d-gen): free/open-source rigged-character creator with an MCP server and "describe a film to your AI assistant" project generation — the 3D end of the character pipeline. LEAD (landing page only).

---

## 4. Buildability notes — what WuBu could SLERM or adopt (one line each, no building this wave)

- **CastWorkshop:** Adopt the *architecture as a spec*, not the code — its character record + approved scene-anchor + continue-from-last-frame pattern is a one-page skill spec that maps directly onto our reference-stack/strong-reference rules; nothing here wants a C11 remake (it's orchestration).
- **selfclone:** Most directly adoptable item in the report — MIT skill whose phoneme→viseme lip-sync-from-text and JSON scene-file format could be re-specced as a WuBu skill for code-rendered character slots; its render core is HTML/Chrome, so adopt the format, not a port.
- **Replica:** Adopt as-is (MIT skills) as the standing clean-room method for future "study that app" work — it is already the disciplined version of what our creator studies do by hand; no SLERM needed, it's prompts + small Python.
- **SillyTavern Character Card V2/V3 format:** The lego piece — a small, clean **C11 card parser/extractor** (PNG tEXt chunk → character JSON) is a textbook SLERM candidate if we ever want character files portable across our own tools.
- **open-character-ai:** Nothing to SLERM — a Next.js/Supabase boilerplate whose MuAPI dependency is exactly the kind of third-party wall we route around rather than remake.
- **CraftStory / openart MCPs:** Adopt the *pattern* (thin tool surface over a character+video API, skill + MCP pairing) for our own connectors; the code is vendor-specific and not worth porting.
- **OpenJutsu pattern:** Not a build target — evidence that a ComfyUI-workflow + thin front-end remake of a paid feature can be done by one person in weeks; useful calibration for estimating our own feature remakes.

---

## 5. Bottom line for the parent

The "alt Cantina" the user went hunting for does not exist as a named clone — but the *remake of Cantina, feature by feature, as open repos and Claude skills* is real and moving fast: CastWorkshop (whole shape, local), selfclone (the signature feature, as a skill, published yesterday), Replica (the general cloning method, ~9.7k stars, itself already copycatted). If WuBu wants in on this layer, the cheapest high-value moves are adopting Replica's clean-room discipline for app studies and re-speccing selfclone's text-driven lip-sync scene format for our code-rendered character work.
