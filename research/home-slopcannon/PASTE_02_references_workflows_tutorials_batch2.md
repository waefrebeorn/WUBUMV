<!-- Verbatim paste. Source: the user, main chat, 2026-12-11 — "Additional
Home Slop Cannon References, Workflows, and Tutorials (Batch 2)", a
document he gave his other agents. Preserved as-is; the annotated link
registry is in LINKS.md and WuBu's notes in STUDY_NOTES.md. -->

# Additional Home Slop Cannon References, Workflows, and Tutorials (Batch 2)

Fresh material for the agent. These expand the local ComfyUI + agent orchestration stack beyond the previous skillet. Prioritize reference-locking, lyric/beat-timed cuts, native audio lock for lip-sync, and review gates.

## Core Local Music Video Pipelines & Nodes

- **Tap-to-Screen (MiniMax H3 multi-scene timeline):** Civitai model 3011810 (v1.4.10). Drop song + pictures on an in-ComfyUI timeline, press C to cut and S to mark singing spans. Up to 64 scenes (1–15 s). H3 sings only inside marked spans, lips closed elsewhere. Supports continue-from-last-frame, one-take context windows, group consistency (up to 4 people), audio lock. Requires recent ComfyUI + MiniMax H3 nodes (ref2va pruned int8, turbo LoRA, Qwen3VL TE). Custom node folder: ComfyUI-H3Timeline.
  Link: https://civitai.com/models/3011810
- **ComfyUI-OneShotMV (VisualFrisson):** Song + one line about the world → invents cast, plans energy-based shots, renders lip-synced MV with LTX-2.3 (every clip). Analyzes beats/bars/sections/loudness/stems, builds World (characters, wardrobe, locations, light, camera), cuts to music with audio-reactive FX, finished MP4. Local open-weights only. Studio app + ComfyUI nodes.
  Link: https://github.com/VisualFrisson/ComfyUI-OneShotMV
- **SingSync (SasanSeyedi):** Song in, singing MV out. Character image + place image + idea sentence → director (Qwen3-VL), songwriter (ACE-Step 1.5), vocal-driven Seedance-style clips, measured lip-sync retime, karaoke captions. Open weights.
  Link: https://github.com/SasanSeyedi/singsync
- **ComfyUI-AudioLoopHelper (fblissjr):** Full-length LTX 2.3 music video. Freezes audio via noise_mask=0, drives loop timing from integer latent counts, pre-encodes prompts outside loop, overlapping windows so video tracks the full song. Example workflows for latent keyframe anchoring. Experimental but strong for continuous long renders.
  Link: https://github.com/fblissjr/ComfyUI-AudioLoopHelper
- **LSDub (HumanjavaEnterprises):** Open-weights lip-sync for music videos. Warps the singer's own mouth (teeth/tongue from the face) instead of regenerating the shot. Scores every shot. Project node for caching, shot split, cast, triage, align, dub. Also has Performance node (character image + song → full performance) and Song node (BYO or ACE-Step generate). Built around LTX-2.5.
  Links: https://github.com/HumanjavaEnterprises/comfyui-lsdub | https://lsdub.vidbnch.app/
- **Lily Cut (open-source MiniMax H3 pipeline):** Bar-aligned clips (2–5 bars, snapped to valid H3 lengths), 55 shot templates, vocal-stem activity → per-clip singing prompts, Native Audio Lock, multi-take resumable queue, frame-accurate stitching on original song. Optional Demucs stem. Reddit thread + tool.
  (Search "Lily Cut MiniMax H3" for the full post and repo pointers.)
- **comfyui-music2video (lazniak):** Turns audio into ready-to-use generation prompts (no rendering itself). Whisper + librosa DSP → BPM/beats/sections → shot planner (cuts on beats, 5–15 s) → LLM for treatment/art direction/subject bible → I2VA/Ref2VA skeletons, image prompts, per-shot audio slices. Wire into any H3/LTX node.
  Link: https://github.com/lazniak/comfyui-music2video
- **Locke-Werks/comfyui-musicvideo:** Analyze song, cut on bar lines, expand master prompt into per-shot prompts, render and assemble inside ComfyUI. No extra Python deps.
  Link: https://github.com/Locke-Werks/comfyui-musicvideo
- **ComfyUI-H3-Toolkit (wordbrew):** Prompt construction, masked region replacement, subject crop/uncrop, long-form chaining for MiniMax H3.
  Link: https://github.com/wordbrew/ComfyUI-H3-Toolkit
- **comfyui-x-dub (DarkNoah):** Nodes for Kling X-Dub single-person audio-driven lip sync (Wan 2.2 based).
  Link: https://github.com/DarkNoah/comfyui-x-dub

## Agent Orchestration & End-to-End Systems

- **venetanji/creative-skills:** Three composable AgentSkills. YAML song description → finished MV. ComfyUI (Flux2 + LTX-2.3) + suno-mcp + music-video orchestrator. Scripts for plan / generate / assemble.
  Link: https://github.com/venetanji/creative-skills
- **horvay/musicerer:** Project-local Pi-agent workspace. Multi-agent (director, clip-maker, critic) for stills then video. ComfyUI + FFmpeg. Background job server.
  Link: https://github.com/horvay/musicerer
- **sbursik/comfyui-agent-music-videos:** Research + implementation guide for multi-agent system that analyzes tracks, orchestrates ComfyUI via API, specialized agents. Fully local.
  Link: https://github.com/sbursik/comfyui-agent-music-videos
- **LyAhn/VidBoard:** Local-first storyboarder. Ollama (Qwen3) + ComfyUI + FLUX.2 Klein. Builds Visual Bible, scene breaks, start/end frame pairs for later video gen.
  Link: https://github.com/LyAhn/VidBoard
- **ddeeezzz/music_video_pipeline:** LLM-orchestrated pipeline: audio structure → visual script → image gen → video synthesis → beat-aligned assembly. State management across stages.
  Link: https://github.com/ddeeezzz/music_video_pipeline
- **music-generation-mcp (PyPI):** Local MCP server for ACE-Step songs + BGM via ComfyUI. Returns FLAC + MP3 + beat grid for video cuts.
  Link: https://pypi.org/project/music-generation-mcp/
- **ComfyUI Video Builder Agent Music Video (Skills Directory / emperiusm):** Claude skill that drives ComfyUI Video Builder via MCP. One prompt → refs, lyrics, song, story, scene prompts, overnight render, frame review, up to 3 rerolls.
  Link: https://www.skillsdirectory.com/skills/emperiusm-comfyui-video-builder-agent-music-video
- **igorls/comfyui-h3-editor:** Timeline video editor for MiniMax H3 inside ComfyUI. Agent-drivable via HTTP scripts. Shot list → drafts → review → extensions/bridges → export.
  Link: https://github.com/igorls/comfyui-h3-editor

## Official / High-Quality Guides & Low-VRAM Options

- Official ComfyUI MiniMax H3 docs: https://docs.comfy.org/tutorials/video/minimax/minimax-h3 and prompt guide (timed shots, camera, audio, reference labels).
  Also: https://docs.comfy.org/tutorials/partner-nodes/minimax/minimax-h3/workflow
- LTX-2.3 Image Audio to Video template (official, no custom nodes for basic talking/singing): https://freakyjolly.com/ltx-2-audio-to-video-comfyui/ (detailed setup, VRAM notes, ID-LoRA / Dub-It).
- MiniMax H3 SteamTrain (Civitai): 5-step audio+video workflow tuned for 8 GB VRAM (tested RTX 5050). Native ComfyUI, turbo, FPS sync + RTX upscale.
  Link: https://civitai.com/models/3065350
- MiniMax H3 Max Lip Sync official Comfy workflow: https://comfy.org/hub/workflows/lip-sync-minimax-h3-max/
- H3 Motion Context MultiRef Update 6: Long-form music video and AV extension chains (checkpoint-free direct-latent, streaming output).
  (ComfyUI-H3-Motion-Context-MultiRef repo)
- Darksidewalker's MiniMax H3 usage guide (Civitai article): Checkpoint choice (pruned int8), VAE, resolution/length limits (≈1 MP, 5–15 s), prompting.

## AirBuddDwyer Practical Case Studies (still the best production notes)

- Ironic case study (22 scenes, 13 stills, 0 rerolls): https://x.com/AirBuddDwyer/status/2125693905689825491 (and linked article)
- SexyBack ensemble case study (29 scenes, 26 stills, depth staging, grey-studio failure modes): https://x.com/AirBuddDwyer/status/2126696198840992074
- "Never Again" credit-burn traps (Creative Bible leaks, space/scale, face close-ups, test riskiest scene first): search AirBuddDwyer "never again" or the linked long posts.
- Quickstart repo (already noted earlier): https://github.com/AirBuddDwyer/slopcannon-quickstart — extract the cinematography brief and house rules even for pure local use.

## Additional Useful Pieces

- Yvann-ba ComfyUI_Yvann-Nodes: classic audio-reactivity nodes (still useful for non-lip-sync reactive layers).
  Link: https://github.com/yvann-ba/ComfyUI_Yvann-Nodes
- GeekatplayStudio/ComfyUI-Music-to-Video (already in prior batch but remains a strong all-in-one starting graph for LTX/H3).

---

Copy this block as-is into the other agent. It now has the previous skillet + these concrete repos, Civitai workflows, official docs, low-VRAM options, and agent orchestration systems. Ready for the next batch whenever you ask.
