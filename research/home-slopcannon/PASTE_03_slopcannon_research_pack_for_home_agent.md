<!-- Verbatim paste. Source: the user, main chat, 2026-12-11 — "SlopCannon
Research Pack for Home Agent (Compiled Dec 10, 2026)". Preserved as-is;
WuBu's notes and live verification of its claims are in STUDY_NOTES.md. -->

# SlopCannon Research Pack for Home Agent

(Compiled Dec 10, 2026 — focused on architecture, agent/MCP, and practical sauce from AirBuddDwyer + official sources)

## What SlopCannon Actually Is

Hosted AI music-video workstation at slop.cc (built by @boneGPT / @slopcannontv).
Core promise: song + named reference stills + creative treatment → timed, rerollable, finished music video with consistent characters and lip-sync.
It is not a single video model. It is a production harness around video models (primarily MiniMax H3-style joint AV generation) that maintains project state: reference bank, scene timeline, takes, Producer chat, credit ledger, and final assembly.

Official wiki: https://slop.cc/wiki
Agent entry: https://slop.cc/for-agents
API docs: https://api.slop.cc/docs
llms.txt: https://slop.cc/llms.txt

## Core Pipeline (Hosted)

1. **Inputs** — Song (MP3/WAV) + named character/location/prop reference stills + concept.
2. **Producer** — Project-aware chat that reads the song analysis, references, and current plan. Brainstorms, plans scenes against lyrics/timing, revises ranges, proposes reference variants.
3. **Reference Bank** — One pool per project. Each scene gets a subset of named references (character, set, prop). This is how identity holds across the whole video.
4. **Scene Timeline** — Numbered scenes with start/end ms, lyrics, direction, assigned references, and take history. Cuts scored against word timings so they land in natural pauses.
5. **Fire / Generate** — Parallel volley of ready scenes. Exact credit cost shown first. Each scene keeps its take history.
6. **Review / Reroll** — Keep good takes, reroll only failures. Free edits to prompts/direction.
7. **Assemble** — Server stitches selected takes + original song into final MP4 (no separate assembly charge).

Key supporting features:

- Character Lab (character.slop.cc) for versioned, portable character identities with galleries + MCP.
- Anime Cannon / Ad Cannon variants.
- Source-video remix mode (restyle existing footage while keeping cuts).

## Agent / MCP System

SlopCannon is designed as an agent harness.

Connection methods:

- MCP server: https://api.slop.cc/mcp (Streamable HTTP, ~72 tools). Browser OAuth for Claude/Claude Code/Desktop, or Bearer token.
- Published skill: https://slop.cc/.well-known/skills/slopcannon-music-video/SKILL.md
- HTTP API: https://api.slop.cc/v1
- CLI client + agent-beta.txt bootstrap.

What the agent is allowed to do:

- Inspect projects, plan cuts, direct scenes, quote, submit generations, recover jobs, select takes, assemble.
- Write every scene direction and keep references correctly assigned.
- Reroll failures.

What stays human:

- Rights confirmation on uploaded media.
- Explicit approval of any credit spend (exact amount).
- Taste decisions.

Production loop the official skill teaches:

1. New project (never reuse old treatments).
2. Gather brief + rights sign-off.
3. Song analysis + immutable singer-to-speaker-ID map (e.g. LEAD = S1).
4. Production bible (visual language only).
5. Timed plan JSON with exact ms timestamps and local vocal timing (localMs = absoluteOnset - scene.start).
6. Per-scene direction with H3-style dialogue spans.
7. Quote → first-scene review → parallel generate → take selection → server assembly.

## Best Local Sauce (AirBuddDwyer / Community Lessons)

AirBuddDwyer's repo is the highest-signal practical source:
https://github.com/AirBuddDwyer/slopcannon-quickstart
It contains the official skill pre-wired, house rules (AGENTS.md etc.), spend guards, and hard-won lessons from 75+ videos.

Critical rules that transfer directly to a home ComfyUI agent:

1. **Creative Bible = style only.** Lighting, film stock, color palette, grain. Zero character names or descriptions. Naming a character in the shared bible causes silent cast leaks into scenes they don't belong in.
2. **Hi-res face close-up is non-negotiable.** Pair every full-body/outfit reference with a dedicated sharp face close-up. Full-body alone drifts faces (especially on singing close-ups). Face-only loses body proportions.
3. **Space & scale locks.** Explicitly lock room size, distances in feet, and geometry. "Gym" becomes a cavernous empty arena. Inspect location plates before firing (backwards basketball hoops inherited across 27 scenes is a real failure mode).
4. **Grey-studio dissolve.** Putting 2–3+ plain-grey character refs into one wide shot can make the scene dissolve mid-take into a mugshot lineup. Fixes: stage characters in depth (foreground waist-up, others far back), put crowd refs on the actual location plate, and add "NO GREY STUDIO" language.
5. **Cast limit per scene.** Explicitly state "the only named character in this scene is X; no lookalikes; everyone else is nobody."
6. **Test riskiest scene first.** Generate the hardest singing close-up or multi-character shot before committing the whole batch.
7. **Word-level timing.** Cut scenes on natural vocal pauses. Use lead-only / vocal stem for lip-sync conditioning.
8. **Never-again checklist (from their docs).** Inspect every location plate. Lock scale. No character names in bible. Hi-res face + full-body. Stage groups in depth. Watch the end of every take, not just frame 1.

## Other Related Repos

- vincitamore/hermes-slopcannon — Full Hermes Agent integration with desktop studio UI and human spend approval.
- Various "slop cannon" GitHubs exist but most are unrelated (coding agents, games, etc.).

## Mapping to a Home ComfyUI Agent

The hosted system's "sauce" that is most worth replicating locally:

| Hosted Feature | Local Equivalent |
|---|---|
| Reference Bank | Named image folders + IP-Adapter / style locking + Creative Bible (style-only) |
| Producer | Agent that writes a timed storyboard JSON first |
| Scene timeline + word timing | Whisper timestamps + explicit singing spans |
| Parallel fire + takes | Queue multiple seeds/takes per scene, keep history |
| Audio lock / lip-sync | H3 Native Audio Lock / mask=0 technique + vocal stem |
| Assembly | FFmpeg stitch with original song |
| Spend control | Agent must present plan and wait for human "go" before generating |

Recommended agent loop for home version:

1. Ingest song → extract vocal stem + word timings.
2. Load reference bank (face close-ups mandatory).
3. Write style-only Creative Bible.
4. Produce numbered scene plan with start/end ms, singing spans, reference subset, and explicit space locks.
5. Generate riskiest scene first.
6. Review → select takes → assemble.

This is the current practical state of SlopCannon's architecture and the highest-signal lessons for building a local version. The AirBuddDwyer quickstart + the official skill at slop.cc/.well-known/skills/... are the two documents worth feeding your agent almost verbatim.
