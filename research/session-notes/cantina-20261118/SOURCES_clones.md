# Sources — Cantina clones / GitHub skills / Claude remakes (2026-11-18)

Every source consulted, with what it established. Grades as in clones_report.md.

## Seed / Cantina itself
- `~/workspace/research_notes/cantina-study-20261115/report.md` (prior WuBu study, 2026-11-15) — Cantina's feature set: characters, Rooms + Room Lore, Quick/HQ video, Shows. Grounding for what a "clone" would have to remake.
- https://api.fxtwitter.com/TheCantinaApp — VERIFIED: @TheCantinaApp profile (1,775 followers, verified, bio "bots with character", joined Feb 2022).
- https://support.cantina.com/hc/en-us/sections/15976371134995-Bot-Overview and /43657346057107-Bot-Features — Cantina's own bot/character/video feature docs (seed feature inventory).
- https://apps.apple.com/gb/app/cantina-ai-video-characters/id1018368216 — App Store listing, Cantina's own pitch ("Build expressive AI characters and turn them into shareable videos in seconds").

## Claimants
- https://discuss.huggingface.co/t/show-and-tell-castworkshop-open-source-fully-local-ai-character-and-video-creation-with-ollama-comfyui/190682 — CastWorkshop launch post (2026-10-16): persistent characters, Ollama+ComfyUI, local generation, beta status.
- https://github.com/kenfox0115/CastWorkshop — VERIFIED repo read: Apache-2.0, created 2026-10-06, 9 stars, 2 forks, 6 commits, v0.9.0-beta.1, architecture (Flask/SQLite/Ollama/ComfyUI/MOSS/MiniMax H3), scene-anchor + video-continuation features, stated limitations.
- https://github.com/Anil-matcha/open-character-ai — VERIFIED repo read: MIT, 65 stars, 39 forks, 19 commits, Next.js/Prisma/Supabase/Stripe, MuAPI backend, CLAUDE.md present, live demo link, sibling projects Open-Pomelli / Open-Poe-AI.
- https://www.promptquorum.com/local-llms/sillytavern-review ; https://www.roborhythms.com/what-is-sillytavern/ ; https://www.mrtechking.com/sillytavern-github/ — SillyTavern: AGPL-3.0, ~35k stars, TavernAI fork origin, Character Cards V2/V3, lorebooks, group chats, v1.19.0 Sep 2026. (Independently cross-checked across three sources after one search result was set aside on a safety flag.)
- https://news.ycombinator.com/item?id=44192513 — Show HN: open-sourced Character AI-style app with TikTok-style video replies (RAG video "memories"); repo URL not present in fetched text → LEAD.
- https://magiclight.ai/academy/cantina-ai-review/ — MagicLight's "Cantina AI Review" + "Best Alternative to Cantina AI" positioning (competitor claim).
- https://iphoneappsarena.com/cantina/ — review roundup naming Cantina's neighbour set (Character.AI, Replika, HeyGen, Pika, Talkie).
- https://www.producthunt.com/p/trackr-2-0/trackr-2-0 — only Product Hunt "Cantina" hit: an agency citing Cantina as a client (negative result for PH clones).

## Skills / Claude remakes
- https://dev.to/logitsolutionsai/clone-yourself-as-a-character-then-let-claude-code-make-the-explainer-videos-g1e — VERIFIED selfclone launch article (2026-11-17): logitsolutionsai/selfclone, MIT Claude Code skill, MediaPipe → SVG rig, Kokoro TTS, text-derived lip sync, writing-clone persona skill, v0.2.0.
- https://medium.com/@logitsolutionsai/clone-yourself-as-a-character-then-let-claude-code-make-the-explainer-videos-6c339c49f7eb — same launch, Medium mirror (cross-confirmation).
- https://reposquare.com/clone-an-app-with-claude-code/ — VERIFIED independent test of Replica vs one-prompt cloning (23 behaviour checks; Replica 21/23, clean-room honoured; one-prompt 23/23 but read the original's CSS).
- https://skillsllm.com/skill/replica-skill — Replica listing: github.com/Jakeschincariol/replica-skill, 9,650 stars, MIT, the eleven skills enumerated.
- https://virtualuncle.com/replica-skill-claude-skills-clone-any-app/ — Replica analysis: 3,973 stars / 685 forks at ~18 days old, 17.2% fork ratio, ≥4 verbatim copycat re-uploads, author Jake Schincariol (opusjake.ai).
- https://explainx.ai/blog/replica-skill-eleven-claude-skills-clone-any-app-recon-entrepreneur-guide-2026 and https://haristiks.vercel.app/resources/replica-skill/ and https://followagents.com/en/agents/replica-skill — further Replica coverage (skill list, install routes, sibling "YouTube Agent Skill" by same maker).
- https://www.typingmind.com/skills/daveebbelaar-clone — "Clone" SKILL.md by daveebbelaar (app walkthrough → screen index → backlog; clean-room rule) → LEAD (listing only).
- https://www.claudecodeagents.com/ideas/character-ai-clone — "Build your own Character.AI with Claude Code" prompt+plan recipe → LEAD.
- https://www.opensourceprojects.dev/post/openhuman — Openhuman (tinyhumansai/openhuman): persona-as-a-function Python library.
- https://huggingface.co/datasets/SitongGong/lina_github_20260913 — Lina: Claude-API character defined by markdown files, BM25 RAG, local voice loop.

## MCP / agent tooling
- https://craftstory.com/mcp/ — CraftStory MCP server (MIT, npm @craftstory/mcp): avatar/voice tools for Claude & other MCP clients.
- https://glama.ai/mcp/servers/jbertus/openart-mcp — openart-mcp: MCP server + Claude skill driving OpenArt character/video workflows via Playwright.
- https://www.mymcptools.com/servers/tavus-mcp — Tavus MCP (rakeshdavid): replicas/personas/conversations; flagged stale (~16 months without commits).
- https://lobehub.com/mcp/nrchamb-sd-mcp-server — SD MCP Server: Stable Diffusion + personality-switching LLM chat + Discord bot.

## Hop-3 context
- https://jutsustudio.com/blog/openjutsu/ and https://waveweaver.io/tools/openjutsu — OpenJutsu (github.com/D3voz/openjutsu, MIT, ~2,395 stars Nov 16 2026): open-source remake of Higgsfield Genjutsu from ComfyUI's #OpenSourceHiggsfield challenge; Comfy-Org/comfy-openjutsu as the sibling official app.
- https://www.nownexts.com/en/article/duix-avatar-deep-review-tools-development-open-source-digital-human-worth-it — Duix-Avatar (github.com/duixcom/Duix-Avatar, ~14,340 stars): open-source offline digital-human/lip-sync toolkit.
- https://ara3dgen.com/ — Ara 3D Gen (github.com/olatunde85/3d-gen): free open-source rigged 3D character creator with MCP server → LEAD.
- https://addrom.com/voicestudio-guide-the-open-source-fully-local-ai-voice-cloning-and-dubbing-studio/ — VoiceStudio: open-source local voice cloning/dubbing with MCP integration (peripheral; voice layer only).

## Negative / dead-end checks
- GitHub name searches for a "Cantina" app clone — returned only the unrelated Cantina security firm, wine-cellar apps (Cellarion dev.to post), and Star Wars cantinas.
- Reddit-surface searches for a Cantina clone — no claimant threads found.
- Author search for kenfox0115 beyond GitHub — no public identity found.
- X post search — not possible with available tooling (Xitter down; FxTwitter is single-post/profile read only); recorded as a coverage gap, not a negative finding.
