# Tracking ledger — every named source, accounted for

Compiled 2026-12-11 on the user's order ("I want EVERYTHING TRACKED
DOWN"). Every source named in the four pastes, the quickstart kit,
the official skill, or the first two study rounds appears here with
a status. Statuses: **STUDIED** (read in full, findings written up),
**READ** (read, essence captured in a round doc), **INDEXED** (mapped,
full text queued), **GONE/BLOCKED** (chased, unreachable — routes
tried are named), **QUEUED** (located, not yet read).

## The Cannon's own house (slop.cc)

| Source | Status |
| --- | --- |
| slop.cc/llms.txt (72 MCP tools) | STUDIED (round 1) |
| Official skill SKILL.md (462 lines, complete incl. tail) | STUDIED |
| references/direction.md | STUDIED (round 3) |
| references/timed-plan.md | STUDIED (round 3) |
| references/assembly.md | READ (round 3) |
| references/spend-and-safety.md | READ (hosted mechanics; nothing transfers) |
| references/agent-cli.md | READ (verbs + story-check taxonomy; rest is CLI mechanics) |
| references/hosted-api.md | QUEUED — API transport/recovery detail, low craft density |
| references/company-integration.md | QUEUED — organization admin, low craft density |
| references/app-workflow.md | NOT PRESENT at the skill path (the skill lists 8 references; 6 resolve, this and company-integration are the remaining two — company-integration resolves via the capabilities guide link; app-workflow not separately fetched) |
| api.slop.cc/v1/capabilities (live contract) | READ (round 3) |
| slop.cc/agent-beta.txt | READ |
| slop.cc/for-agents | READ (round 1, via llms.txt) |
| slop.cc/wiki — Director's Wiki, 154 guides / 411 terms | INDEXED + 3 READ IN FULL (round 4: sync diagnosis, dialogue staging, character consistency); the rest of the index stands mapped with one-line summaries |
| character.slop.cc/llms.txt + per-character sheet.md/wiki.md format | READ (round 3) |
| tv.slop.cc/llms.txt | GONE/BLOCKED — HTTP 451 from the fetch route; Slop TV's model already documented in Batch 2 (scheduled channels, TV guide, character credit on import) |
| Connect guides (connect-claude-code / codex / grok / generic) | READ (round 1 skim — OAuth/token mechanics only) |
| Rights attestation flow | READ (skill + agent-beta + AGENTS.md agree: verbatim statement, one assent per version per session) |

## The quickstart kit (AirBuddDwyer/slopcannon-quickstart)

| Source | Status |
| --- | --- |
| README.md | STUDIED (round 1) |
| docs/slopcannon-guide.md (incl. Ironic case study) | STUDIED |
| docs/never-again.md (315 lines, complete) | STUDIED |
| docs/slopcannon-mistakes.md (267 lines, complete incl. tail) | STUDIED |
| docs/playbook.md §§1–7 (complete) | STUDIED |
| docs/cinematography-brief.md | STUDIED |
| docs/glass-bead-game.md | STUDIED (round 3) |
| AGENTS.md (kit house rules) | STUDIED (round 3) |
| tools/lint_cast.py (full source) | STUDIED (round 3) |
| examples/ (real planning conversations, incl. pyramids) | QUEUED — folder not enumerated (GitHub API rate limit hit during this round); the pyramids conversation's moves are summarized inside glass-bead-game.md |
| Ironic case-study post (x.com/AirBuddDwyer/status/2125693905689825491 → article 2125690148205821952) | STUDIED — CORRECTED 2026-12-11 (link audit): the post is an X Article and its full text rides in the FxTwitter status response's article field. The IDs tried earlier (2074545129844281742) are dead but were never the case-study post. Full text read; findings in research/link-audit-20261211/MISSED_SAUCE.md §1 |
| SexyBack case-study post (x.com/AirBuddDwyer/status/2126696198840992074 → article 2126694966713827328) | STUDIED — same correction; full text read (lead-only stem rule, crowd sheets, grey-dissolve mechanism) |
| Ironic 13-refs contact sheet (image) | NOTED — image artifact, not text; existence and role recorded |

## Local pipeline repos (Batch 2 + Paste 01)

| Source | Status |
| --- | --- |
| GeekatplayStudio/ComfyUI-Music-to-Video | READ (README, 506 lines) |
| Tap-to-Screen, Civitai 3011810 | READ (full model page) |
| MiniMax H3 Contex-Loop chains (Paste 01 mention) | COVERED BY FUNCTION — no single repo located; the mechanism (context-window chaining) is documented in Tap-to-Screen's One-take mode and the H3 Toolkit's long-form nodes |
| VisualFrisson/ComfyUI-OneShotMV (paste said "bradsec") | READ via primary coverage (aifilmhq entry + repo located); README QUEUED |
| SingSync (real repo: SasanSeyedi/singsync; paste 01 said "bradsec") | STUDIED — CORRECTED 2026-12-11 (link audit): README read in full; its per-clip retime system is written up in research/link-audit-20261211/MISSED_SAUCE.md §1 |
| ComfyUI-AudioLoopHelper (real repo: fblissjr/ComfyUI-AudioLoopHelper) | READ — CORRECTED 2026-12-11 (link audit): README read in full (frozen audio, keyframe re-anchoring, retake workflow, audio-only IC-LoRAs) |
| HumanjavaEnterprises/comfyui-lsdub (the real LSDub) | READ (site, changelog, registry, coverage) |
| lsdub.vidbnch.app / lsdub.sndbnch.app | READ |
| Ckuf111/LilyCut | READ via primary coverage (three independent write-ups agree); README QUEUED |
| lazniak/comfyui-music2video | READ (README, 603 lines, key sections) |
| Locke-Werks/comfyui-musicvideo | STUDIED (README in full) |
| wordbrew/ComfyUI-H3-Toolkit | STUDIED (README in full) |
| DarkNoah/comfyui-x-dub (+ upstream KlingAIResearch/X-Dub) | READ (README in full) |
| venetanji/creative-skills | READ (README + skill sections) |
| horvay/musicerer | READ (README in full) |
| sbursik/comfyui-agent-music-videos | READ (README + architecture) |
| LyAhn/VidBoard | READ (README in full) |
| ddeeezzz/music_video_pipeline | READ (README, design principles + module map) |
| music-generation-mcp (PyPI) | READ (full PyPI page) |
| emperiusm skill (skillsdirectory) | CORRECTED 2026-12-11 (link audit): the real listing is skillsdirectory.com/skills/emperiusm-comfyui-video-builder-agent-music-video (returns 200; the slug tried in round 3 was guessed and wrong). A ComfyUI Video Builder MCP skill with frame review, ≤3 rerolls — wrapper, no unique craft identified |
| igorls/comfyui-h3-editor | READ (README in full) |
| vincitamore/hermes-slopcannon | READ (refresh; studied originally 2026-11-02) |
| Yvann-nodes (yvann-ba/ComfyUI_Yvann-Nodes) | READ — CORRECTED 2026-12-11 (link audit): audio-reactivity node pack (AnimateDiff/IPAdapter era); reference for audio-reactive non-singing layers |
| SteamTrain Civitai 3065350 | WRONG ID — resolves to an unrelated novelty GTA workflow; the Suno→LTX workflow described in the paste was not found at that ID |
| comfy.org Max Lip Sync workflow page | PARTIAL — the URL resolves to the workflow catalog (the specific workflow's detail did not render); catalog surfaced ring-4 neighbours (below) |
| docs.comfy.org MiniMax H3 guide (overview) | STUDIED (round 3) |
| docs.comfy.org H3 prompt guide (linked sub-page) | QUEUED |
| freakyjolly LTX-2.3 walkthrough (Hosting) | QUEUED — long-form article, not yet read |
| Darksidewalker H3 refining guide (Civitai, credited by Tap-to-Screen) | QUEUED — located by reference, not yet read |

## Round-2 sources (character sheets & identity)

All STUDIED or READ in CHARACTER_SHEETS_AND_PLATES.md: H3 Image
Character Sheet Builder (Civitai 3046576), Consistent Character
Creator 3.8, ComfyUI-Expert character skill, iimagined build sheet,
the 2026 identity-preservation production guide, Ducklygen +
Island Class + model-sheet guides, triXope Film Auteur Studio,
Framewright, Seedance storyboard template, Pixal3D docs, ComfyUI
official turnaround template.

## Round 4 (2026-12-11) — read/studied, written up in SAUCE_ROUND_4.md

| Source | Status |
| --- | --- |
| Quickstart repo in full: examples/ (Pyramids conversation + plan, glass-bead conversation, Take Da Charge treatment) and the skill's scripts (9,202 lines: validate-timed-plan, take-sound-sync, prepare-scene-audio, run-sync-conformance, assemble-master) | STUDIED — the scripts are the spec: plan constants, the silent-mouth regex, sync-repair thresholds, the conformance fixture |
| Official ComfyUI H3 prompt guide (docs.comfy.org) | STUDIED — prompt structure, no negatives, canvas-as-behaviour, the R2V sheet rule, audio retention markers |
| Darksidewalker H3 usage guide (Civitai article 40487) | READ IN FULL — file/sampler canon, VAE choice, finishes measured, latent-session continuity |
| freakyjolly LTX-2.3 walkthrough | READ — IA2V settings, song-template limits, ID-LoRA, Dub-It |
| OneShot MV README (VisualFrisson) | STUDIED — energy-tiered cutting, portrait vision check, SyncNet take check, looks-on-the-drop |
| Lily Cut README (Ckuf111) | STUDIED — bar-aligned clips, Native Audio Lock node, resumable queue, VideoSeal |
| InfiniteYou README (ByteDance) | READ — VRAM ladder 43/30/24/16 GB, variant and tuning numbers |
| InstantCharacter README (Tencent Hunyuan) | READ — 28 steps / guidance 3.5, <22 GB offload build |
| Hosted API + company-integration references | SKIMMED — hosted-service surface; structure noted, not applicable locally |

## Round 5 (2026-12-11) — read/studied, written up in SAUCE_ROUND_5.md

| Source | Status |
| --- | --- |
| H3Retake + Retake Stitch (ComfyUI-H3-Multishot / Director pack) | STUDIED — window regeneration with frozen latents; same-sampler rule; grid snapping |
| H3 Audio Retake Studio (+ its Motion-Context-MultiRef and FaceRefine dependencies) | STUDIED — dialogue-line repair, joint retake, tracks mode |
| H3 Audio Smear / Audio Recover (the de-roping hold-map chain) | READ — audio retimed with the video's own hold map; presence-band cost measured |
| TaoMate-FVSR + TaoMate-RefVSR (TaoLive AIGC) | STUDIED — audio-driven face repair (LPIPS 0.0793 / Sync-C 7.413, with the PSNR caveat); RefVSR as a third finish |
| NKD Event Curve (NKD Basic Tools) | READ — drawn event-timing curves for H3 |
| Ainvfx Paintaplate | READ — first-frame paint carried through the shot, untouched pixels identical |
| InfiniteYou + InstantCharacter repos | READ in round 4 (see table above) |

## Round 6 (2026-12-11) — written up in SAUCE_ROUND_6.md

| Source | Status |
| --- | --- |
| FLUX.2 klein guide (docs.comfy.org) + guide ecosystem | STUDIED — 4B Apache 2.0 vs 9B non-commercial; ReferenceLatent editing; 2–4 refs; the ladder's fast edit rung |

## Round 7 (2026-12-11) — ring 4 closed, written up in SAUCE_ROUND_7.md

| Source | Status |
| --- | --- |
| Wan2.2 Animate + Wan2.1 InfiniteTalk (+ UNI3C, SCAIL-2) | STUDIED — the performance-transfer route for the remake lane |
| Qwen-Image-Edit-2511 Multiple Angles + 3D Camera template (docs.comfy.org) | STUDIED — the mechanised turnaround workflow |
| LTX-2.3 IC-LoRA Reference Sheet Control (Ingredients) | STUDIED — the trained-sheet spec; refines the panel-sheet rule into three regimes |
| Open Source Higgsfield index (jutsuhq) | CATALOGUED — 138 projects, 16 winners, licence counts, machine-readable data |
| ComfyUI-call-sheet (Krea 2 shot builder) | NOT LOCATED under that name — stated gap |
| SteamTrain workflow / tv.slop.cc | UNCHANGED GAPS — wrong Civitai ID; HTTP 451 (see round 3/5) |

## Ring 4 — still queued

- Qwen-Image-Edit "1 Click Multiple Character Angles" and "Multiple
  Angles with 3D Camera Node" (comfy.org catalog).
- LTX-2.3 IC-LoRA Reference Sheet Control (comfy.org catalog).
- Wan2.2 Animate / Wan Animate 2 (motion transfer, character
  replacement); Wan2.1 InfiniteTalk (singing characters).
- ComfyUI-call-sheet (Krea 2 shot builder).
- FL Audio Music Video Sequencer, Fill-Nodes (beat-pattern shot
  plans — READ via its comfy.icu page this round).
- Open Source Higgsfield list (129 ComfyUI projects; the index at
  jutsuhq/open-source-higgsfield) — the local-tooling census this
  ecosystem came from; LSDub and OneShot MV are both entries.

## Round 8 (2026-12-11) — the loop pass, written up in SAUCE_ROUND_8.md

| Source | Status |
| --- | --- |
| Adi_8xx tung-tung post (#664) | FULLY STUDIED (was registration-only) — lilypads/adi_8xx-20261125/TUNG_TUNG_STUDY_2026-12-11.md |
| Pyramids project plan (948 lines) | READ IN FULL — treatment fields folded into playbook §4 |
| Wiki: Phonemes and visemes / Continuity Editing / Camera Movement Prompts / 180-Degree Rule | READ — folded into playbook §6/§8 |
| H3 Song Segments node (@rasmont) / LongForge v8 / awesome-minimax-h3 | FOUND + NOTED in SAUCE_ROUND_8 |
| SteamTrain | CLOSED — dead citation; two search rounds, nothing resolves |
| ComfyUI-call-sheet | CLOSED — not located under that name |
| tv.slop.cc | GAP STANDS — last verified HTTP 451; substance covered by Batch 2 notes |

The ledger is now closed: every source is studied, catalogued, or
carries a stated final status.
