# Link-set study — @xiaoying_eth thread + @shinshin86 post (2026-11-17)

**User ask:** Telegram msg 559 (2026-11-17 ~01:36 EST) sent three X posts by @xiaoying_eth with the note "links in these posts"; msg 561 (~01:43 EST) added a fourth post by @shinshin86, "another link set post"; msg 568 (~02:01 EST) added a fifth post by @gittrend0x, "put this one on the list too, not the x but the skills" (Post 5, below). Task: extract and expand every outbound link, follow each destination, absorb what matters for WuBu.

**Method:** Xitter is down (standing user correction 2026-11-15), so all four posts were retrieved via the FxTwitter API (`api.fxtwitter.com/status/<id>` and `/user` endpoints), which returns full post JSON with t.co links already expanded. Repo facts come from the GitHub API (8 of 15 xiaoying repos before the unauthenticated rate limit) and from GitHub repo-page scrapes + raw README reads for the rest. Everything below is **EVIDENCED** (actually retrieved 2026-11-17) unless marked **LEAD-LEVEL**. Raw JSON/HTML/README captures are in `raw/` beside this report.

**Headline:** The three @xiaoying_eth posts are one self-reply thread (posted 2026-11-16 07:42 UTC) listing **15 GitHub repos** — a complete "give this list to Claude and recreate any video" stack for code-driven video/VFX. The @shinshin86 post lists **4 of his own repos** — a one-illustration → animated 2D avatar → AI VTuber toolchain. 19 destinations total, all live, all GitHub. Post 5 (@gittrend0x) adds 5 more Agent-Skills repos — 24 destinations in all.

---

## The authors (one line each)

- **@xiaoying_eth** — 小樱💞｜实用工具分享 ("Xiaoying · practical tool sharing"), ~142.8K followers, joined 2023-01-27; a Chinese-language AI-tool curation account ("share cutting-edge AI know-how, break information barriers, practical tool recommender"). Bio carries no outbound link beyond her own X profile. *(EVIDENCED — FxTwitter profile read.)*
- **@shinshin86** — Japanese developer (~12.1K followers, on X since 2010), creator of the AITuber OnAir toolkit, building OSS for animating a single illustration into AI characters (his character is "Miko"). Bio links: github.com/shinshin86/aituber-onair and aituberonair.com. *(EVIDENCED — FxTwitter profile read.)*

---

## Post 1 — @xiaoying_eth, 2122233771764449497

Posted 2026-11-16 07:42:15 UTC · 4,189 views · 42 likes · 112 bookmarks (bookmark-heavy = a save-this-list post).

Full text (links shown expanded; t.co originals in `raw/fx_2122233771764449497.json`):

> Rea-Video：拆解任意视频，再照着原样做出来 — "Deconstruct any video, then remake it exactly as it was"
> https://github.com/JuneYaooo/rea-video
>
> Lemo-Opuscar：99 种电影风格，全部用代码拍 — "99 film styles, all shot in code"
> https://github.com/lemomo-ai/lemo-opuscar
>
> EffectCraft：不用付费软件，也能做动态图形和 VFX — "Motion graphics and VFX without paid software"
> https://github.com/storytold/effectcraft
>
> PixelFX：244 种复古像素特效，可以直接嵌进项目 — "244 retro pixel effects, embeddable straight into a project"
> https://github.com/patch-gg/pixelfx
>
> Awesome Opus 5.5 Videos：703 条爆款 AI 视频提示词 — "703 viral AI-video prompts"
> https://github.com/yihui-dev/awesome-opus5-5-videos

## Post 2 — @xiaoying_eth, 2122233774251618732 (self-reply to Post 1)

Posted 2026-11-16 07:42:15 UTC · 3,856 views · 10 likes · 26 bookmarks.

> HyperFrames：Agent 写出的 HTML，直接当视频播放 — "HTML an agent writes plays directly as video"
> https://github.com/heygen-com/hyperframes
>
> Remotion：用写网页的同一套代码做视频 — "Make video with the same code you'd write a web page in"
> https://github.com/remotion-dev/remotion
>
> Remotion Skills：官方出的视频方法论，Agent 能照着执行 — "The official video methodology, in a form agents can execute"
> https://github.com/remotion-dev/skills
>
> Blender MCP：Agent 下指令，Blender 跟着动 — "The agent gives orders, Blender moves"
> https://github.com/ahujasid/mcp-for-blender
>
> Three.js：在任何设备上跑真正的 3D — "Real 3D on any device"
> https://github.com/mrdoob/three.js

## Post 3 — @xiaoying_eth, 2122233776361410684 (self-reply, thread closer)

Posted 2026-11-16 07:42:16 UTC · 2,912 views · 7 likes · 23 bookmarks.

> GSAP：让文字飞、跳、滑 — "Make text fly, jump, slide"
> https://github.com/greensock/GSAP
>
> ComfyUI：细节可控的 AI 影像 — "AI imagery with controllable detail"
> https://github.com/Comfy-Org/ComfyUI
>
> Unslop：把一股 AI 味的设计改成像是人做的 — "Turn that AI-smell design into something that looks human-made"
> https://github.com/heydamir/unslop
>
> Impeccable：把设计打磨到专业水准 — "Polish design to a professional standard"
> https://github.com/pbakaus/impeccable
>
> Anthropic Skills：Claude 官方的设计与代码技能 — "Claude's official design and code skills"
> https://github.com/anthropics/skills
>
> 原本要价 3000 美元的 VFX 美术，现在成本是 0。— "VFX art that used to cost $3,000 now costs 0."
> 整份清单丢给 Claude，想复刻什么视频就复刻什么。— "Hand the whole list to Claude; whatever video you want to recreate, recreate it."

## Post 4 — @shinshin86, 2122281474301030886

Posted 2026-11-16 10:51:48 UTC · 22,314 views · 446 likes · 683 bookmarks — by far the most-engaged of the four.

> 1枚の絵を動かすために作ってきたOSSを、まとめて置いておきます — "Collecting the OSS I've built for making a single illustration move"
>
> ・Mesh Avatar Studio — 1枚の絵から、まばたきや口パク、髪の揺れまでする2Dアバターを作れます — "From one illustration, build a 2D avatar that blinks, lip-syncs, and sways its hair"
> https://github.com/shinshin86/mesh-avatar-studio
>
> ・Still2Rig PSD — 1枚の静止画を、パーツごとに分けたPSDにします — "Turns one still image into a PSD separated into parts"
> https://github.com/shinshin86/still2rig-psd
>
> ・Live2Dモーション追加ツール (Live2D motion-adding tool) — Cubism Editorを使わずに、Live2Dモデルへ新しいモーションを足せます — "Add new motions to a Live2D model without Cubism Editor"
> https://github.com/shinshin86/live2d-add-motion-sample-web-ui
>
> ・AITuber OnAir — 作ったアバターでAIキャラと会話したり、AITuber配信をしたりできます — "Chat with an AI character through your avatar, or stream as an AITuber." アバターを制作するツールではないですが、アバターに思考や声を与えて動かせます — "Not an avatar-authoring tool itself, but it gives an avatar thought and a voice and moves it."
> https://github.com/shinshin86/aituber-onair
>
> どれもClaude CodeやCodexに頼みながら使えるようにしているので、作りたい用途に合わせて選んでみてください😊 — "All of them are built to be driven with Claude Code or Codex helping; pick whichever fits what you want to make."

---

## Post 5 — @gittrend0x, 2122291239454212200

Added by user Telegram msg 568 (2026-11-17 ~02:01 EST): "put this one on the list too, not the x but the skills." @GitTrend0x (GitTrend, ~27.6K followers) is a Chinese-language AI-tool/trend curation account, same shelf as @xiaoying_eth. Posted 2026-11-16 11:30:36 UTC · 1,536 views · 28 likes · 42 bookmarks. A standalone post (not a reply, no quote; its link card points at the first repo). It carries 1 reply whose content the FxTwitter API does not expose — **LEAD-LEVEL caveat:** a follow-up link could exist in that reply; unverified. The five repos below are listed in the post body with the URLs printed in full (no t.co expansion needed). Star counts in the post (207/194/179/150/126) are already stale — live counts retrieved 2026-11-17 are higher on all five (see destination entries 20–24). *(Post text EVIDENCED — FxTwitter API; raw capture `raw/fx_2122291239454212200.json`.)*

Full text:

> AI Agent Skills 又燃爆了 🔥 — "AI Agent Skills are blowing up again"
>
> codepawl 的 2D/3D 全能工作室、nishuzumi 的「先画给你看」原型术、JuneYaooo 的短剧拆解机、LemonFace0309 的界面去 AI 味套装、erkamyaman 的百万评论 UI 医生……全网玩家把 Agent Skills 玩成了下一代「游戏动画工作室 + 需求可视化白板 + 爆款短剧教练 + 设计打磨师 + App 体检医生」— "…players across the net have turned Agent Skills into the next-gen 'game-animation studio + requirements-visualisation whiteboard + viral-short-drama coach + design polisher + app checkup doctor':"
>
> 1️⃣ codepawl/creator-generalist — 装一次，让你的 Agent 像 2D/3D 全能设计师加小型游戏工作室一样干活：做 YouTube、TikTok、Instagram、X 的短视频和内容，用 Blender、Three.js 做 3D 短片、剖面动画和角色；开工前先问几个关键问题再出低成本预览，三个主技能 /3dg、/2dg、/gameg；207 星。"一句话，一部 3D 短片"！— "Install once and your agent works like a 2D/3D all-round designer plus a small game studio: short videos and content for YouTube, TikTok, Instagram, X; 3D shorts, cutaway animations and characters with Blender and Three.js; asks a few key questions first, then makes a cheap preview; three main skills /3dg, /2dg, /gameg. 'One sentence, one 3D short film!'"
> https://github.com/codepawl/creator-generalist
>
> 2️⃣ nishuzumi/show-me-you-want-skill — 让编码 Agent 写代码之前先把「要改什么」画给你看：读完代码生成一个单文件 HTML 原型，黄框修改、绿框新增、红框删除，还能像 Figma 一样点着演示；你直接在图上拖组件、写批注，一键复制反馈发回给 Agent；194 星。"先对齐想法，再动代码"！— "Makes a coding agent draw 'what will change' before writing code: reads the code, generates a single-file HTML prototype — yellow boxes = modify, green = add, red = delete — clickable like Figma; drag components, annotate on the picture, one click copies the feedback back to the agent. 'Align the idea first, then touch the code!'"
> https://github.com/nishuzumi/show-me-you-want-skill
>
> 3️⃣ JuneYaooo/rea-toon — 用 AI 拆解任何短剧（漫剧、真人剧、AI 剧）：为什么火、剧本怎么写、每一镜怎么拍；在 Claude Code 或 Codex 里一句话安装并开拆，Agent 会看每一个镜头，拆解结果用你说的语言写，还输出成 Agent 能逐层读取的 VIDEO 格式；179 星。"爆款短剧，一帧一帧拆给你看"！— "Break down any short drama (comic drama, live-action, AI drama) with AI: why it went viral, how the script is written, how every shot is filmed; one sentence installs it in Claude Code or Codex and starts the teardown; results written in your language, also output in the layered VIDEO format agents read. 'Viral short dramas, taken apart frame by frame!'"
> https://github.com/JuneYaooo/rea-toon
>
> 4️⃣ LemonFace0309/charles-skills — 一套给界面去「AI 味」的技能：把一看就是 AI 生成的 UI 改成有真想法的设计、逐帧检查动效细节、20 条 UX 与动画原则、冲击设计大奖级的着陆页和应用商店截图套图；Claude Code、Codex 都能用；150 星。"AI 做的界面，也能有设计师的手感"！— "A skill set for taking the 'AI smell' out of interfaces: turn obviously-AI-generated UI into designed screens with a point of view, frame-by-frame motion checks, 20 UX and animation principles, award-tier landing pages and app-store screenshot sets; works in Claude Code and Codex. 'AI-made interfaces can have a designer's hand too!'"
> https://github.com/LemonFace0309/charles-skills
>
> 5️⃣ erkamyaman/unslopovich — 作者读了 1,162 个 App 的 1,201,466 条应用商店评论，发现没人抱怨紫色渐变，大家骂的是坏掉的功能和返回键；于是做成 31 条检测规则的技能，一行 npx 安装后让 Agent 给你的手机 App、网页和网站做体检；支持 Claude Code、Codex、Cursor、OpenCode、Gemini CLI、Copilot；126 星。"用户不恨你的配色，恨的是你的返回键"！— "The author read 1,201,466 app-store reviews across 1,162 apps and found nobody complains about purple gradients — they curse broken features and the back button; so he built a 31-detector-rule skill: one npx line installs it and the agent gives your mobile app, web app and website a checkup; supports Claude Code, Codex, Cursor, OpenCode, Gemini CLI, Copilot. 'Users don't hate your colours, they hate your back button!'"
> https://github.com/erkamyaman/unslopovich

---

# Destinations — what each one is and what it's worth to WuBu

Star counts retrieved 2026-11-17 (GitHub API where noted, repo-page scrape otherwise). All repos active (updated within days).

## From Post 1

### 1. JuneYaooo/rea-video — ★9,848 · Apache-2.0 (page) · Python
**What:** An agent-native video reverse-engineering tool. Point it at any video and it produces a shot-by-shot breakdown — for each shot, whether it was filmed, AI-generated, or coded, and how to remake it. Outputs a human report (HTML/PDF) plus a **VIDEO.md** file, an open layered format designed for agents to read token-efficiently. Runs inside Claude Code / Codex; needs only ffmpeg + Python 3.10+; optionally hooks a video-capable model (Gemini/Doubao) for per-shot reverse-engineered prompts. *(README read in full — EVIDENCED.)*
**WuBu verdict:** This is a creator-study machine. Our lilypad workflow deconstructs reference videos by hand; rea-video automates exactly that and emits an agent-readable remake recipe. Directly serves the msg-475/508-style format studies and MV form research. **STUDY — top pick of the whole set.**

### 2. lemomo-ai/lemo-opuscar — ★17,390 · split licence (below)
**What:** "99 film styles for your coding agent." Each style ships a demo film made entirely in code plus a `STYLE.md` the agent follows; 15 categories (documentary, painting, sketch, cartoons, games, film & tape, light & lines, 3D miniature, data & maps…) with a bilingual gallery site; gallery explicitly indexes styles for **music videos**. Installs as a Claude plugin/skill. Built with Claude (Fable/Opus/Sonnet at high effort recommended). *(README read — EVIDENCED.)*
**Licence (EVIDENCED, from its LICENSE summary):** code MIT; the style docs/prompts are CC BY-NC 4.0 **but** with an explicit grant to use/adapt them to make your own films, commercial films included — films you make are yours, no credit needed. Redistribution/commercial resale of the style library itself needs a commercial licence.
**WuBu verdict:** A style-prompt library for code-rendered film — the same shelf as our visual-mv-forms work, pre-built at 99 styles. The licence permits making (even commercial) films with it; we just can't repackage the style docs. **STUDY/BANK — mine the style index for MV and show-graphics forms.**

### 3. storytold/effectcraft — ★8,893 · MIT OR Apache-2.0 · Rust
**What:** EffectCraft (ArtCraft project): a free open-source motion-graphics/VFX compositor — compositions, layers, keyframes, **308 effects**, layer styles, expressions, 3D cameras/lights, render queue; native on macOS/Windows/Linux and in browser. Self-described "young, moving fast, already usable." *(README read — EVIDENCED.)*
**WuBu verdict:** An After-Effects-class GUI compositor. Powerful, but it's a human-driven desktop app, not an agent-native pipeline piece; our graphics layer is code/post-driven. **BANK/watch — revisit if a GUI compositing need appears.**

### 4. patch-gg/pixelfx — ★7,821 · MIT · JavaScript (API)
**What:** "244 pixel art effects, every one a small piece of code. Plus a Claude Code skill to make your own." Embeddable retro pixel-effect library.
**WuBu verdict:** Cheap, permissively-licensed texture/effects layer for the maximalist graphics stack — pixel transitions and retro treatments are exactly the kind of cram-layer the MV doctrine likes. **BANK.**

### 5. yihui-dev/awesome-opus5-5-videos — ★15,614 · MIT (API)
**What:** A curated corpus of **703 prompts** behind viral videos made with Claude Opus 5.5 — every video was made by having the model write the animation as code (HTML/Canvas/SVG/Three.js). 418 entries have live side-by-side remakes on Skillry; each entry links the creator's original post. *(README read — EVIDENCED.)*
**WuBu verdict:** A prompt corpus for code-rendered video forms — pairs with rea-video (deconstruct a reference → find/write the prompt → remake). Raw material for the visual-forms bank. **BANK + mine for forms.**

## From Post 2

### 6. heygen-com/hyperframes — ★85,391 · Apache-2.0 · TypeScript (API)
**What:** HeyGen's "Write HTML. Render video. Built for agents." — the agent-native HTML→video renderer.
**WuBu verdict:** Already in hand: the user gifted this repo directly earlier today (msgs 551/552) and a full evaluation (install, proof render, determinism + speed tests) is already running in `research_notes/hyperframes-eval-20261117/`. This thread independently corroborates it as the centrepiece of the code-video stack. **ADOPT-track — evaluation already in flight; no duplicate work.**

### 7. remotion-dev/remotion — ★73,751 · custom source-available licence (API: NOASSERTION) · TypeScript
**What:** The incumbent programmatic-video framework: make videos with React, render via headless Chrome/ffmpeg.
**WuBu verdict:** The reference implementation of code-video — but its licence is source-available with paid company licensing at organisation scale, where HyperFrames is Apache-2.0. For an agent-run one-operator network, HyperFrames is the cleaner adopt; Remotion remains the ecosystem benchmark. **BANK (reference).**

### 8. remotion-dev/skills — ★7,374 · TypeScript (API)
**What:** Remotion's official Agent Skills: `/remotion-best-practices`, `-create`, `-markup`, `-render`, `-captions`, `-maps`, `-saas`, etc. — the vendor's methodology packaged for Claude Code/Codex/Cursor. *(README read — EVIDENCED.)*
**WuBu verdict:** Even if we never render with Remotion, this is a worked example of how a video vendor teaches agents its craft — a pattern reference for our own skill-writing. **BANK (methodology reference).**

### 9. ahujasid/mcp-for-blender — ★34,706 · MIT (page)
**What:** BlenderMCP: an MCP server that lets an agent drive Blender directly — create/modify scenes, materials, and renders from agent commands.
**WuBu verdict:** We already run Blender 4.5.15 locally (Cycles CPU works; EEVEE blocked on this VM) and use it for short 3D accents/stills. An MCP control layer turns that from hand-work into agent-work. **STUDY — candidate to wire into the existing Blender lane.**

### 10. mrdoob/three.js — ★118,690 · MIT · JavaScript (API)
**What:** The standard JavaScript 3D library — the 3D layer inside most HTML-video compositions (HyperFrames/Remotion both lean on it).
**WuBu verdict:** Infrastructure, not a product decision: banked as the known 3D substrate for any HTML-rendered graphics work. **BANK.**

## From Post 3

### 11. greensock/GSAP — ★30,795 (page scrape; licence badge not surfaced in scrape — LEAD-LEVEL: GSAP core is distributed free under GreenSock's own licence, verify before commercial reliance)
**What:** The web animation engine — timelines, easing, text splitting/motion. The "make text fly, jump, slide" layer of the HTML-video stack; kinetic typography runs on this.
**WuBu verdict:** Kinetic type is a standing MV visual form for us; GSAP is its engine inside HTML compositions. **BANK.**

### 12. Comfy-Org/ComfyUI — ★147,238 · GPL-3.0 (page)
**What:** The node-graph platform for controllable AI image/video generation (local models, workflows).
**WuBu verdict:** A known quantity and a heavyweight local-GPU commitment; our generation lanes already run through other routes, and nothing in this list changes that calculus. **IGNORE for now (revisit only if a local-generation lane is ever stood up).**

### 13. heydamir/unslop — ★17,371 · CC-BY-4.0 · JavaScript (API)
**What:** A Claude skill that "turns vibecoded, AI-looking UI into a designed interface" — hunts purple gradients/glows/emoji labels, then redlines a UI pass by pass like a designer. *(README read — EVIDENCED.)*
**WuBu verdict:** A UI-design tool, not a video tool. Tangential at best (could polish web Spaces/widgets). **IGNORE for the video pipeline.**

### 14. pbakaus/impeccable — ★111,554 · Apache-2.0 (page)
**What:** "The design vocabulary for your coding agent" — steer web design with commands like `polish`/`bolder`, review with `critique`/`audit`; works across most agent harnesses. *(README read — EVIDENCED.)*
**WuBu verdict:** Same shelf as unslop: excellent at what it is, but what it is is web-page design. **IGNORE for the video pipeline** (note only, for future web-surface work).

### 15. anthropics/skills — ★196,227 · Python (API; no single repo licence reported)
**What:** Anthropic's public Agent Skills repository — the canonical skill-format reference.
**WuBu verdict:** We write custom skills constantly; this is the upstream format reference. **BANK (reference).**

## From Post 4 (@shinshin86's own toolchain)

### 16. shinshin86/mesh-avatar-studio — ★2,398 · MIT (page)
**What:** "Turn one illustration into an animated 2D mesh avatar with a coding agent and a local editor" — the avatar blinks, lip-syncs (口パク), turns its head, breathes, sways its hair. Agent prepares the avatar from a single image; human fine-tunes in a local editor (Node 22+); a browser Player can drive it with your own face/voice. *(README read — EVIDENCED.)*
**WuBu verdict:** The strongest of the four for us — *if* a 2D-avatar character format is ever wanted: one generated character panel → a reusable animated performer is a real capability gap-filler. Caution flags: the network has a standing talking-head ban (a talking-head bumper sits in quarantine) and lip-sync mouths are a known QC minefield — so this is a **format candidate for a user decision, not an adoption**. **STUDY (niche) / bank as form candidate.**

### 17. shinshin86/still2rig-psd — ★171 · MIT (page)
**What:** Turns one static anime character image into a structured, QA-checked, part-separated PSD (the rigging front-end for Live2D-style work), using the See-through layering model on Google Colab or a local GPU; agent-driven (Codex/Claude Code), with a motion-preview WebUI. *(README read — EVIDENCED.)*
**WuBu verdict:** Only useful as step one of the avatar route, and it carries a GPU/Colab dependency. **BANK (niche — avatar-route dependency).**

### 18. shinshin86/live2d-add-motion-sample-web-ui — ★298 · MIT (page)
**What:** Adds new motions to an existing Live2D model by editing `.motion3.json` keyframe curves only — no Cubism Editor; browser WebUI + agent-friendly docs; ships 7 sample motions (happy, wink, nod, thinking, surprised, shy, head-shake) on the official Hiyori sample model. *(README read — EVIDENCED.)*
**WuBu verdict:** Neat proof that Live2D motion is agent-editable JSON, but we hold no Live2D models. **BANK (niche — only if the avatar route opens).**

### 19. shinshin86/aituber-onair — ★340 · MIT (page)
**What:** AITuber OnAir: an open-source TypeScript toolkit for Neuro-sama-style AI VTubers — characters that chat, speak (TTS), remember, and react to live viewers, with PNG/VRM/Live2D/mesh avatars; hosted web app + self-host scaffolds; the browser demo runs his character Miko with in-browser chat (Gemini Nano) and voice. *(README read — EVIDENCED.)*
**WuBu verdict:** A live AI-character *streaming* stack. It rhymes with the shows' growing-self-awareness doctrine (characters who talk to viewers), but it's a live-stream format, not our produced-episode pipeline. **BANK — revisit if a live/AI-host format is ever greenlit.**

## From Post 5 (@gittrend0x)

### 20. codepawl/creator-generalist — ★221 (page; post said 207) · MIT (code/skills; bundled 3D models/scans CC BY)
**What:** An agent-skills pack that turns a coding agent into a 2D/3D generalist + small game studio: three main skills (`/3dg`, `/2dg`, `/gameg`) covering short-form content for YouTube/TikTok/Instagram/X, Blender + Three.js 3D shorts, cutaway animations and characters, 2D motion/maps, and small games. Workflow discipline built in: the agent asks a few short questions (purpose, platform, format, look) with suggested answers *before* building, then shows a cheap preview. Ships as a Claude Code plugin; also works with Codex, Cursor, Gemini CLI, OpenCode. *(README read in full — EVIDENCED.)*
**WuBu verdict:** The closest thing on any of the five lists to our own shape: agent skills whose whole job is making short-form content, with a questions-first + cheap-preview gate that mirrors our panel/anchor approval discipline. The 3D-cutaway and character work overlaps our Blender lane (entry 9). **STUDY.**

### 21. nishuzumi/show-me-you-want-skill — ★201 (page; post said 194) · MIT
**What:** "smyw" — a skill that makes a coding agent *draw the change before coding it*: the agent reads the codebase, writes a structured spec, and generates a zero-dependency single-file HTML prototype of the real UI with numbered change boxes (yellow = modify, green = add, red = delete), clickable Figma-style demos, and on-canvas dragging/annotation; one click copies the human's feedback back to the agent, which regenerates the spec; code is written only after the human confirms the plan. Node ≥18 to build the preview. *(README read in full — EVIDENCED.)*
**WuBu verdict:** Not a video tool — a *collaboration-protocol* tool. But the pattern (show the change as a picture → human annotates the picture → feedback returns as data → build only after confirmation) is exactly the shape of our anchor-panel/joint-gate approvals, generalised. Worth banking as a methodology reference for our own skill and review design. **BANK (methodology reference).**

### 22. JuneYaooo/rea-toon — ★232 (API; post said 179) · **PolyForm Noncommercial 1.0.0** · Python
**What:** rea-video's sibling (same author, "Built on rea-video" badge), specialised for **short dramas** — animated-comic, live-action and AI-generated: why a drama went viral, how its script is written, how every shot is filmed. Agent watches every shot; the breakdown is written in the user's own language and also emitted as VIDEO.md (the same layered, agent-readable VIDEO format as entry 1). Created 2026-11-14 — three days old and growing fast. Python ≥3.10, runs in Claude Code / Codex. *(README + LICENSE read — EVIDENCED.)*
**WuBu verdict:** Our shows *are* short dramas, so this is the rea- method aimed at exactly our format — script + per-shot analysis is creator-study material for the episode pipeline, not just MVs. **Licence flag:** PolyForm *Noncommercial* — fine to study and learn from, but it cannot be relied on for commercial production the way Apache-2.0 rea-video (entry 1) can. **STUDY (method) — licence-flagged; rea-video stays the adoptable sibling.**

### 23. LemonFace0309/charles-skills — ★175 (page; post said 150) · no single repo licence surfaced (components carry their own: charles-unslop adapted from heydamir/unslop under CC BY 4.0; bundled fonts SIL OFL)
**What:** A 13-skill pack for Claude Code / Codex. The post sells the UI half (charles-unslop, charles-polish, charles-ux-animation with 20 UX/animation principles, charles-unreasonable-craft, hero mockups, store screenshots) — same shelf as entries 18/19. But the pack also carries a video-adjacent tail the post doesn't mention: **charles-claude-editing** (talking-head footage → Reels/TikToks), **charles-arcade-assets** (pixel-art motion graphics timed to a voiceover), **charles-explainers-assets** (the visual that teaches each line of a reel, timed to the words), **charles-3d-explainers** (3D explainer reels from a voiceover, 3D cutaways for talking-head videos), and **charles-reel-plans** (plan a reel before filming: script, real assets, caption, music, mockup page). *(README read in full — EVIDENCED.)*
**WuBu verdict:** Split the pack: the UI-design half is **IGNORE (video)** like its cousins, but the five reel/explainer skills are short-form craft references in our exact formats (voiceover-timed visuals is our tempo-gospel assembly in another dialect; note the talking-head editing skill runs against our standing talking-head ban as a *format*, though its cutting craft still reads). **BANK (partial — mine the reel/explainer skills only).**

### 24. erkamyaman/unslopovich — ★180 (page; post said 126) · MIT
**What:** "Dr. Unslopovich" — an evidence-based app/web UX audit skill. The author mined app-store reviews at scale (post: 1,201,466 reviews across 1,162 apps; README now claims 5,008,684 reviews read) and found users curse broken features and back buttons, not purple gradients; that became 31 detector rules that audit a mobile app, web app or website. Zero dependencies, one-line `npx unslopovich` install, works across Claude Code, Codex, Cursor, OpenCode, Gemini CLI and Copilot; the underlying review-mining study is published in the repo. *(README read — EVIDENCED.)*
**WuBu verdict:** An app/website checkup tool, not a video tool — same shelf as unslop/impeccable for our purposes. Its one transferable idea is methodological: build detectors from what audiences actually complain about, not from aesthetic vibes — which is how our playback-verdict-driven gates already evolve. **IGNORE (video)** — note only, for any future app/web surface.

---

# Closing ranking — by usefulness to WuBu

| # | Destination | Action | Why |
|---|---|---|---|
| 1 | **rea-video** | **STUDY** | Automates our creator-study move: any reference video → shot-by-shot filmed/AI/coded verdict + remake recipe in an agent-readable format. ffmpeg+Python only. |
| 2 | **HyperFrames** | **ADOPT-track** | The agent-native HTML→video renderer; evaluation already running from the user's direct gift today. This thread corroborates it. |
| 3 | **awesome-opus5-5-videos** | **BANK + mine** | 703 prompts behind proven viral code-made videos — raw form material for MV/show graphics; pairs with rea-video. |
| 4 | **lemo-opuscar** | **STUDY/BANK** | 99 ready STYLE.md film styles (incl. music-video styles) for coding agents; licence allows making films, incl. commercial. |
| 5 | **creator-generalist** | **STUDY** | Agent-skills pack for 2D/3D/game short-form content (Blender + Three.js) with a questions-first + cheap-preview gate — the closest match to our own operating shape on any list. MIT. |
| 6 | **rea-toon** | **STUDY (method, licence-flagged)** | rea-video's sibling aimed at short dramas — our shows' exact format: virality, script, every shot, VIDEO.md out. PolyForm Noncommercial bars production reliance; study the method. |
| 7 | **mcp-for-blender** | **STUDY** | Agent control of our existing local Blender — turns 3D accents from hand-work into agent-work. |
| 8 | **Mesh Avatar Studio** | **STUDY (niche)** | One illustration → animated lip-sync avatar. Real capability, but talking-head/lip-sync history makes it a user format decision. |
| 9 | **pixelfx** | **BANK** | 244 MIT pixel effects + skill; cheap maximalist texture layer. |
| 10 | **remotion-dev/skills** | **BANK** | Vendor methodology-as-skills; pattern reference for our own skill-writing. |
| 11 | **show-me-you-want-skill** | **BANK (methodology)** | Draw-the-change → annotate-the-picture → confirm-then-build protocol for coding agents; generalises our panel/joint approval discipline. MIT. |
| 12 | **remotion** | **BANK (reference)** | Code-video incumbent; licence (source-available, paid at scale) loses to HyperFrames' Apache-2.0 for us. |
| 13 | **GSAP** | **BANK** | Kinetic-type engine inside the HTML-video route. |
| 14 | **three.js** | **BANK** | 3D substrate for HTML compositions. MIT. |
| 15 | **anthropics/skills** | **BANK (reference)** | Canonical Agent Skills format reference. |
| 16 | **charles-skills** | **BANK (partial)** | UI half ignored; five reel/explainer skills (voiceover-timed visuals, 3D explainer reels, reel planning) are short-form craft references in our formats. |
| 17 | **AITuber OnAir** | **BANK** | AI-VTuber streaming toolkit; only if a live AI-host format is ever greenlit. |
| 18 | **still2rig-psd** | **BANK (niche)** | Avatar-route front-end; GPU/Colab dependency. |
| 19 | **live2d-add-motion** | **BANK (niche)** | JSON-only Live2D motions; we hold no Live2D models. |
| 20 | **effectcraft** | **BANK/watch** | Rust AE-class compositor (308 effects); GUI-driven, young — watch, don't adopt. |
| 21 | **ComfyUI** | **IGNORE (for now)** | Known quantity; heavy local-GPU platform our generation lanes don't need. |
| 22 | **unslop** | **IGNORE (video)** | UI-design skill; not a video tool. |
| 23 | **impeccable** | **IGNORE (video)** | Web-design vocabulary skill; not a video tool. |
| 24 | **unslopovich** | **IGNORE (video)** | Evidence-based app/web UX audit (31 detectors from millions of store reviews); not a video tool — method note only. |

**The thread's own thesis, absorbed:** the @xiaoying_eth list is one stack, not 15 separate tips — deconstruct (rea-video) → style (lemo-opuscar / opus5-5 prompts) → render (HyperFrames/Remotion + GSAP/Three.js) → extend (Blender MCP, PixelFX, EffectCraft). The shinshin86 set is a second, separate stack: still → rig (Still2Rig, Live2D motions, Mesh Avatar Studio) → perform (AITuber OnAir). Both stacks are built to be driven by Claude Code/Codex-class agents, which is precisely our operating shape. The @gittrend0x list (Post 5) is not a stack but a skills-pack sampler that plugs into the same shape at three points: creator-generalist feeds the render lane (2D/3D content skills), rea-toon extends the deconstruct step from arbitrary video to short drama specifically (with a noncommercial licence rea-video doesn't carry), and show-me-you-want-skill generalises the approval gate (picture first, annotate, confirm, then build); its remaining two entries (charles-skills' UI half, unslopovich) belong to the web-design shelf, with charles-skills' reel/explainer tail banked as short-form craft reference.
