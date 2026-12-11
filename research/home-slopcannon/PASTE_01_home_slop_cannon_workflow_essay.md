<!-- Verbatim paste. Source: the user, main chat, 2026-12-11 — a document he
gave his other agents ("Home Slop Cannon: Nitty-Gritty Agent Workflow
Essay"). Preserved as-is as research material; WuBu's notes on it are in
STUDY_NOTES.md in this folder. -->

# Home Slop Cannon: Nitty-Gritty Agent Workflow Essay

This is the production-grade local equivalent of the SlopCannon pipeline (song + references + Producer instructions → timed, consistent, lip-synced scenes → assembly). It is written for an agent to execute or orchestrate. The goal is first-pass usability on a home machine (ComfyUI + local models + optional agent loop), not one-click magic. Expect iteration, VRAM handoffs, and selective rerolls.

The viral "sauce" is not the models. It is the discipline of reference banks, lyric-timed cuts, explicit cinematography locks, and treating the Creative Bible as a style sheet only (never a cast list). AirBuddDwyer's documented case studies (Ironic: 22 scenes / 13 stills / 0 rerolls; SexyBack: 29 scenes / 26 stills / 3 rerolls) are the practical standard. Apply the same rules locally.

## 0. Stack Assumptions and Constraints

- ComfyUI (recent) as the render farm. Preferred video backends: MiniMax H3 (ref2va / image+audio) or LTX-2.3 (Image-Audio-to-Video). Wan 2.x as fallback for non-singing body motion.
- Character/location stills: Flux, Krea2, or equivalent in ComfyUI. High-res face close-ups are mandatory.
- Audio: Finished MP3/WAV (Suno, local ACE-Step, or RVC voice-swap). Optional Demucs vocal stem for lip-sync generation.
- Timing: Whisper (large-v3) or equivalent for word-level timestamps. Cuts land in natural gaps, never mid-word.
- Assembly: FFmpeg or DaVinci Resolve. Agent can drive the whole loop via ComfyUI API / MCP if available.
- Hardware reality: 12–24 GB VRAM typical. Use int8/turbo LoRAs, context windows, and sequential scene batches. Unload models between phases. Parallelism is limited; treat it as a queue with review gates.
- Agent role: Director/Producer. Human supplies or approves the high-level idea, song, and key stills. Agent plans, prompts, queues, reviews frames, and selects takes. Never spend compute on a full batch before a risky test scene clears.

Key GitHub/workflow anchors to load or adapt:

- GeekatplayStudio/ComfyUI-Music-to-Video (song → lyrics → timeline → prompts → LTX/H3 segments)
- Tap-to-Screen MiniMax H3 timeline (manual cut marking, singing spans, up to 64 scenes)
- MiniMax H3 Contex-Loop style chains (character sheet + source track lock)
- AirBuddDwyer/slopcannon-quickstart (house rules and cinematography brief — extract the rules even if not using the hosted cannon)
- Supporting: music2video prompt extractors, Lily Cut-style bar-aligned planners, or agent-orchestrated Video Builder nodes

## 1. Audio Foundation

Load the finished track. Extract:

- Full waveform and duration.
- Word-level timestamps (Whisper).
- Optional: isolated vocal stem (Demucs) for generation audio; full master reserved for final assembly.
- BPM / beat grid if the style is cut-heavy.

Rule: Scene boundaries prefer natural lyric gaps or bar lines. One primary sung line (or clear singing span) per lip-sync clip is ideal. Mark singing vs non-singing regions explicitly so the model keeps mouths closed outside performance.

## 2. Reference Bank (Consistency Engine)

This is the single highest-leverage step. Build a project-local bank before any video generation.

Required assets per recurring character:

- Full-body or three-quarter outfit reference (neutral backdrop preferred for solo characters).
- High-resolution face close-up (sharp, unobstructed, mouth closed or relaxed, "NOT beautified" if distinctive features matter).
- Optional: group/crowd sheets and hero props on the actual set.

Locations and props:

- Empty plates (no people) for every recurring set. Lock scale, lighting, and architecture.
- Named hero props with consistent angles.

Creative Bible (style sheet only):

- Lighting, film stock, color palette, grain, camera language, overall mood.
- Explicit prohibition: never name or describe characters, weather, or cast in the bible. It is injected into every scene; naming leaks characters into shots they do not belong in.

Agent instruction: Generate or ingest stills first. Confirm thumbnails. Store named references (CHARACTER_FACE, LOCATION_PLATE, PROP_X). Subset them per scene.

## 3. Timeline and Scene Planning (Producer Phase)

Convert the song into a numbered sequence of scenes (typically 15–40 for a 3–4 minute track). Each scene carries:

- Absolute start/end (or localMs relative to scene start for sung words).
- Sung words / singing spans (who sings, exact timestamps).
- Direction: action, camera, framing, lighting, continuity locks.
- Explicit reference subset (which stills to attach).
- Prompt skeleton that includes the reference instructions and negative constraints (no grey studio, correct scale in feet, mouths closed for non-singers, etc.).

Planning rules distilled from AirBuddDwyer case studies and "Never Again" notes:

- Always include the hi-res face close-up for any character who appears.
- Stage multi-character shots in depth (one foreground, others pushed back) rather than flat line-ups to reduce grey-studio dissolve failures.
- Lock space and scale explicitly ("small cramped packed room, no empty floor, character 4 feet from camera").
- Snap cuts to waveform gaps.
- Prefer storyboard-first: full plan reviewed before any paid/compute-heavy generation.
- Test the riskiest scene first (complex crowd, distinctive real face close-up, tricky scale), never the easy establishing shot.
- Creative Bible stays style-only.

Output of this phase: a machine-readable scene list (JSON/YAML or ComfyUI chain plan) plus human-readable storyboard. Agent presents it and waits for approval or targeted edits.

## 4. Generation (Firing the Local Cannon)

Per scene (or small batch):

- Attach the correct reference subset.
- Feed generation audio (vocal stem preferred for lip-sync scenes).
- Use native audio lock / image+audio nodes so the model sings the provided track rather than inventing audio.
- Prompt includes integrated multimodal description, overall soundscape, camera/acting locks, and explicit "sings to camera" or closed-mouth instructions with timing.
- Resolution and length within model limits (H3 often 5–15 s practical; LTX-2.3 longer but quality varies). Use turbo/int8 LoRAs and context windows for continuity.
- Generate multiple takes only after the test scene clears. Queue with review gates.

Common local backends:

- MiniMax H3 ref2va / image+audio with singing spans marked.
- LTX-2.3 Image-Audio-to-Video (official templates exist).
- Hybrid: Wan or similar for non-singing action, then lip-sync pass if needed.
- Optional latent upscale pass after selection.

Review each take on identity, lip timing (full speed), scale, and artifact severity. Ask: does the artifact kill the joke or continuity? Free frame edits or prompt tweaks before full reroll.

## 5. Takes, Selection, and Rerolls

Keep take history. Select the best playable take per scene. Reroll only failures. Cap rerolls. Agent can pull frames via FFmpeg and judge pixels against the brief (identity drift, mouth ownership, scale errors).

## 6. Final Assembly

Trim each selected take to exact scene range. Place full master audio at PTS 0 (ignore generated audio). Optional timed captions (karaoke or per-beat styles). Export MP4. Agent can script the FFmpeg concat or drive Resolve.

## 7. Agent Orchestration Loop

Ideal agent flow (Claude Code, Codex, Grok, or local LLM + ComfyUI API/MCP):

1. Ingest song + high-level idea + any existing stills.
2. Build or confirm reference bank and Creative Bible.
3. Produce timed scene plan + prompts. Present for approval.
4. Queue test scene. Review frames. Iterate.
5. Batch remaining scenes with concurrent polling where VRAM allows.
6. Select takes. Assemble. Deliver.

House rules to hard-code: storyboard before generation, exact compute/credit estimate shown, no character names in bible, hi-res faces required, test riskiest first, free fixes before reroll.

## 8. Meme Fuel Integration (Optional Sauce Layer)

For Theo Von / coal-mine / "bootyhole" / "it's over" style or Budd Dwyer bag-lunch absurdity: inject the specific visual and lyrical motifs into the scene directions and reference stills (coal mine environments, exaggerated physiques, bag-lunch envelopes, press-conference framing, golden-retriever-in-suit variants). The pipeline stays identical; only the Creative Bible mood, location plates, and per-scene action change. Consistency rules still apply or the joke collapses into drift.

This workflow produces the same artifact as the hosted cannon—lyric-timed, reference-locked, lip-synced multi-scene music video—on local hardware. The difference is explicit control over every reference, cut, and take, at the cost of orchestration and review labor. Load the listed GitHub workflows as starting graphs, enforce the AirBuddDwyer-derived rules, and the agent can run the loop end-to-end.
