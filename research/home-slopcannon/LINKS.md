# Home Slop Cannon — link registry

Every link named in the four pastes in this folder, annotated. Two were
verified live by WuBu on 2026-12-11 (marked VERIFIED); the rest are
catalogued from the pastes and not yet fetched — they are the reading
queue for the next research round.

## SlopCannon official (hosted)

- https://slop.cc/wiki — the wiki: Inside the Cannon, Producer, Reference
  Bank, Scene Timeline, "Make films with an agent".
- https://slop.cc/for-agents — agent entry point.
- https://slop.cc/agent-beta.txt — public task bootstrap for agents.
- https://slop.cc/llms.txt — **VERIFIED 2026-12-11.** Live and current.
  Confirms: canonical API is api.slop.cc; 72 MCP tools exactly; routes for
  projects, references, scene-audio, song analyses, quotes, generations,
  assemblies; scopes list; Character Lab and Slop TV have their own
  llms.txt + MCP. Also surfaced two routes the pastes did not name:
  `GET /v1/capabilities` and the OpenAPI spec at
  https://api.slop.cc/openapi.json.
- https://slop.cc/.well-known/skills/slopcannon-music-video/SKILL.md —
  the published production skill (the hosted loop's own playbook).
- https://slop.cc/.well-known/skills/index.json — skill discovery index.
- https://api.slop.cc/docs — API reference.
- https://api.slop.cc/mcp — Streamable HTTP MCP server (~72 tools;
  browser OAuth or Bearer token).
- https://api.slop.cc/v1 — HTTP API root.
- https://character.slop.cc — Character Lab: versioned, portable
  character identities with galleries + MCP
  (its llms.txt: https://character.slop.cc/llms.txt).
- https://tv.slop.cc/llms.txt — Slop TV platform + MCP (found via
  llms.txt; not in the pastes).
- https://chat.slop.cc — the in-browser cannon (named in the quickstart
  README).

## AirBuddDwyer (community, highest signal)

- https://github.com/AirBuddDwyer/slopcannon-quickstart — **VERIFIED
  2026-12-11 (README).** The quickstart kit: official skill pre-wired for
  Claude Code / Codex / Gemini, house rules (AGENTS.md/CLAUDE.md/
  GEMINI.md), a Claude Code spend-guard hook, and the docs set:
  - `docs/slopcannon-guide.md` — start here; 3-component breakdown +
    Gilbert Gottfried *Ironic* case study; `docs/ironic-13-refs.jpg` is
    the contact sheet of all 13 reference stills.
  - `docs/slopcannon-mistakes.md` — war stories (Space Jam, Teen Spirit,
    Moonlight, grey-studio dissolves); `docs/grey-studio-dissolve.jpg`.
  - `docs/cinematography-brief.md` — standing camera/framing/acting
    rules; source credited to ViceLitty (a creator already in this
    project's people records as a Sloppies Best Cinematography winner).
  - `docs/never-again.md` — one-line-per-mistake pre-flight checklist.
  - `docs/playbook.md` — pitch, plan, fire, free-fix, finish.
  - `docs/glass-bead-game.md` + `examples/` — mash-up concept development.
  - `tools/lint_cast.py` — a linter that catches character cast leaks
    before quoting (the bible-leak rule, enforced in code).
  - README says "lessons from 80+ finished videos" (the pastes said 75+;
    the repo's own number is the newer one).
- https://x.com/AirBuddDwyer/status/2125693905689825491 — *Ironic* case
  study (22 scenes, 13 stills, 0 rerolls).
- https://x.com/AirBuddDwyer/status/2126696198840992074 — *SexyBack*
  ensemble case study (29 scenes, 26 stills, depth staging, grey-studio
  failure modes).

## Local pipelines, nodes, and workflows (Batch 2)

- https://civitai.com/models/3011810 — Tap-to-Screen, MiniMax H3
  multi-scene timeline in ComfyUI (C = cut, S = singing span; up to 64
  scenes; continue-from-last-frame; group consistency to 4 people).
- https://github.com/VisualFrisson/ComfyUI-OneShotMV — song + one line
  about the world → invented cast, energy-based shot plan, LTX-2.3
  lip-synced MV, finished MP4. Open weights only.
- https://github.com/SasanSeyedi/singsync — character image + place image
  + idea sentence → Qwen3-VL director, ACE-Step 1.5 songwriter,
  vocal-driven clips, measured lip-sync retime, karaoke captions.
- https://github.com/fblissjr/ComfyUI-AudioLoopHelper — full-length
  LTX-2.3 MVs; audio frozen via noise_mask=0, loop timing from integer
  latent counts, overlapping windows.
- https://github.com/HumanjavaEnterprises/comfyui-lsdub — LSDub:
  open-weights lip-sync that warps the singer's own mouth instead of
  regenerating the shot; scores every shot; built around LTX-2.5.
  Site: https://lsdub.vidbnch.app/
- Lily Cut — open-source MiniMax H3 pipeline: bar-aligned clips (2–5
  bars snapped to valid H3 lengths), 55 shot templates, vocal-stem
  activity → per-clip singing prompts, Native Audio Lock, resumable
  multi-take queue, frame-accurate stitching. (No URL in the paste —
  Reddit thread; search "Lily Cut MiniMax H3".)
- https://github.com/lazniak/comfyui-music2video — audio → generation
  prompts (no rendering): Whisper + librosa → beats/sections → shot
  planner → LLM treatment/subject bible → I2VA/Ref2VA skeletons.
- https://github.com/Locke-Werks/comfyui-musicvideo — analyze, cut on
  bar lines, expand master prompt per shot, render + assemble in
  ComfyUI; no extra Python deps.
- https://github.com/wordbrew/ComfyUI-H3-Toolkit — H3 prompt
  construction, masked region replacement, subject crop/uncrop,
  long-form chaining.
- https://github.com/DarkNoah/comfyui-x-dub — Kling X-Dub single-person
  audio-driven lip sync nodes (Wan 2.2 based).
- https://github.com/yvann-ba/ComfyUI_Yvann-Nodes — classic
  audio-reactivity nodes for non-lip-sync reactive layers.
- GeekatplayStudio/ComfyUI-Music-to-Video — all-in-one starting graph,
  song → lyrics → timeline → prompts → LTX/H3 segments (named in Paste
  01 and 02; no URL given).

## Agent orchestration systems (Batch 2)

- https://github.com/venetanji/creative-skills — three composable
  AgentSkills; YAML song description → finished MV (Flux2 + LTX-2.3 +
  suno-mcp).
- https://github.com/horvay/musicerer — Pi-agent workspace; director /
  clip-maker / critic multi-agent loop over ComfyUI + FFmpeg.
- https://github.com/sbursik/comfyui-agent-music-videos — research +
  implementation guide for a fully local multi-agent MV system.
- https://github.com/LyAhn/VidBoard — local-first storyboarder (Ollama
  Qwen3 + ComfyUI + FLUX.2 Klein); builds a Visual Bible and start/end
  frame pairs.
- https://github.com/ddeeezzz/music_video_pipeline — LLM-orchestrated:
  audio structure → visual script → image gen → video → beat-aligned
  assembly, with state management across stages.
- https://pypi.org/project/music-generation-mcp/ — local MCP server for
  ACE-Step songs + BGM via ComfyUI; returns FLAC + MP3 + beat grid.
- https://www.skillsdirectory.com/skills/emperiusm-comfyui-video-builder-agent-music-video
  — Claude skill driving ComfyUI Video Builder via MCP; frame review,
  up to 3 rerolls.
- https://github.com/igorls/comfyui-h3-editor — timeline video editor
  for MiniMax H3 inside ComfyUI; agent-drivable via HTTP scripts.

## Guides and low-VRAM options (Batch 2)

- https://docs.comfy.org/tutorials/video/minimax/minimax-h3 — official
  ComfyUI MiniMax H3 docs + prompt guide (timed shots, camera, audio,
  reference labels).
- https://docs.comfy.org/tutorials/partner-nodes/minimax/minimax-h3/workflow
  — partner-node workflow version.
- https://freakyjolly.com/ltx-2-audio-to-video-comfyui/ — LTX-2.3
  Image-Audio-to-Video template walkthrough (setup, VRAM notes,
  ID-LoRA / Dub-It).
- https://civitai.com/models/3065350 — MiniMax H3 SteamTrain: 5-step
  audio+video workflow tuned for 8 GB VRAM (tested RTX 5050).
- https://comfy.org/hub/workflows/lip-sync-minimax-h3-max/ — official
  Max Lip Sync workflow for H3.
- ComfyUI-H3-Motion-Context-MultiRef — long-form MV and AV extension
  chains (checkpoint-free direct-latent, streaming output). (Repo named,
  no URL in the paste.)
- Darksidewalker's MiniMax H3 usage guide (Civitai article) — checkpoint
  choice (pruned int8), VAE, resolution/length limits (≈1 MP, 5–15 s),
  prompting. (Named, no URL in the paste.)

## Related

- vincitamore/hermes-slopcannon — Hermes Agent integration with desktop
  studio UI and human spend approval. (Already known to this project:
  vincitamore is in the people records as the hermes-slopcannon author
  whose timing methods were studied 2026-11-02.)
