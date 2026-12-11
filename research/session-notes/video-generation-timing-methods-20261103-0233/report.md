# Controlling TIMING in AI Video Generation — for a music-video pipeline
## Research date: 2026-11-03 | Status: index + one text-fetch (repo README). No sign-in, no live generation run.

## Summary — answer first

**There is no shipping text-to-video tool that lets you timetable a sung/spoken line word-by-word inside a clip.**
What tools actually expose is much coarser, in this order of strength:

1. **Total clip length** — a discrete `duration` parameter (e.g. Veo 4/6/8s, Runway/Kling/Hailuo 5 or 10s, Seedance up to 30s, MiniMax H3 4–15s). This is the *only* timing control that is exact and guaranteed.
2. **Per-segment length** — only where keyframes are a first-class API: Pika Pikaframes (`transition_durations_s`, 1–10s per transition) and, in web UIs, Luma multi-keyframe / Google Flow Scenebuilder chaining. This timetables *visual beats*, not syllables.
3. **First-frame / last-frame interpolation** — pins *where* a shot starts and ends; the model still chooses *when* in between it moves.
4. **Audio-driven timing** — the only mechanism that can actually put a mouth on a 1.5s / 3.2s / 12.7s line: an audio file drives lip-sync (HeyGen, Runway Lip Sync, Kling 3.0 lip-sync, MiniMax H3 reference audio, open-source LatentSync/Wav2Lip). **None of this is available under the current text-to-video-only constraint.**
5. **Prompt wording about pace** — real as a *nudge* (slow motion, time-lapse, brisk, lingering), unproven as a *clock*. No vendor documents that "in about 2 seconds" or "the line takes 3 seconds" moves an action to second 2.

**Consequence for the three example slots (arithmetic, not a vendor claim):**

| Example line | Implied pace | Verdict under 10s T2V takes |
|---|---|---|
| 4 words in ~1.5s | 160 wpm / 2.67 wps — fast speech, plausible rapid singing | Fits inside a 10s take, but the line will almost certainly *not* occupy only 1.5s of it unless you cut/trim in the edit. |
| 7 words in ~3.2s | 131 wpm / 2.19 wps — near normal speech (~150 wpm = 2.5 wps) | Same: fits, but placement inside the take is uncontrolled. |
| 18 words in ~12.7s | 85 wpm / 1.42 wps — slow, held-note singing | **Does not fit a single 10s take at natural pace.** Must be split across two takes (e.g. at a phrase/breath boundary), or the take must be retimed in post — which breaks lip-sync unless the mouth is re-driven from audio. |

Word count alone is also the wrong unit for singing: held vowels, melisma, pauses and breaths dominate. A timing plan must start from **word-level timestamps measured from the actual vocal track**, not from word counts (see §6 and the contrast with the word-timed pipeline in §5).

**The exact-fit mechanism in any professional pipeline is the edit, not the generator:** the song audio is the master clock; generated video is cut, trimmed, frozen, or speed-ramped *to* it. Generation only has to deliver a usable *performance window* (mouth moving, singer facing camera, roughly the right energy) that covers the slot, with handles on both sides. Expect to generate many takes and select by watching, not by prompting a timestamp and trusting it.

---

## 1. Timetabling methods

### 1.1 Explicit duration parameters — DOCUMENTED, exact for total length only
Every major API exposes duration as a small set of allowed values, never an arbitrary float:

- **Google Veo 3.1:** 4, 6 or 8s; reference-image mode forces 8s; 1080p/4K only at 8s; 24 fps; 16:9 or 9:16. Extend is supported (see §1.6).
- **Runway Gen-4 / Gen-4 Turbo:** 5 or 10s, 720p, 24 fps. **Gen-4.5:** 2–10s (web/app reports vary; API examples use 5/10), 720p, 24/25 fps; T2V is 16:9 only, I2V adds 9:16, 1:1, 4:3, 3:4, 21:9.
- **Kling:** older tiers 5 or 10s; Kling 3.0 3–15s; Kling 4.0 3–30s. Longer = more keyframes allowed (see §1.3).
- **Hailuo/MiniMax:** Hailuo-02 6 or 10s at 768p, 6s only at 1080p; MiniMax H3 4–15s (any integer in that range on the official API — the most flexible duration dial found).
- **Luma Ray:** T2V 5 or 10s, I2V 5s (Ray3 FAQ); Ray3.2 generation 5/10s, Modify Video up to 20s.
- **Seedance:** 2.0 4–15s; 2.5 4–30s (but 2.5 drops 1080p on some surfaces — verify per endpoint).
- **Pika (own models):** 5 or 10s; Pikaframes is the exception (below).
- **Sora 2 (historical):** API `seconds` was 4, 8 or 12 — **now irrelevant: shut down 2026-09-24, see §2.**

Implication: a 1.5s or 3.2s slot cannot be *generated as* a 1.5s/3.2s clip on most tools. You generate the nearest allowed length (or a 10s take) and **cut it in the edit**. A 12.7s slot cannot be one take on any 10s-capped tool.

### 1.2 Per-shot / timestamped / beat-by-beat prompting — LARGELY FOLKLORE, with two real exceptions
- **No tool documents a timestamp syntax** such as `[0:00–0:02] … [0:02–0:05] …` that is honoured as a timeline. Prompts are a single block of prose; models distribute action across the clip as they see fit.
- **Real exception 1 — Pika Pikaframes (API-documented):** ordered keyframe images, each consecutive pair is a transition, with `transition_duration_s` (1–10s, default 5) and `transition_durations_s` (per-transition array, incl. closing edge when `loop=true`). Constraint: a transition >5s allows exactly 2 keyframes. Total ≈ sum of durations (up to ~25s on some hosted surfaces). This is the closest thing found to a beat sheet with seconds attached — but it times *image-to-image transitions*, not words.
- **Real exception 2 — Kling multi-shot:** Kling 3.0's "AI Director" generates up to ~6 shots in one clip from a multi-shot prompt (`multi_prompt` / `multi_shot` flag on some surfaces). No published per-shot second allocation was found — treat "shot 1 = 2s, shot 2 = 3s" as **unverified folklore** until tested against a specific endpoint.
- **Web-UI storyboard/director features** (not API timelines): Google Flow Storyboard Studio / Scenebuilder, Sora's (retired) Storyboard, Luma keyframes — these plan *shots in sequence*, not seconds within a shot. Flow's Scenebuilder lets you extend a clip, jump to the next clip from the previous ending, trim handles, and rearrange clips in a sequence. That is sequence-level timetabling: the edit timeline, not the generation timeline.

### 1.3 Keyframe and first-frame / last-frame control — DOCUMENTED, pins endpoints not timing
Supported, with different depth, on essentially every current tool:

| Tool | Keyframe support |
|---|---|
| Veo 3.1 (Gemini/Vertex API + Flow "Frames to Video") | First frame, or first + last frame; reference images ("Ingredients", up to 3) as guides, not frames |
| Runway Gen-4/4.5 | First frame only in I2V (image = first frame); API sources differ on an end frame — Runway's own "Keyframes" app (Animate Frames) is the web route for multi-keyframe work; do not assume API end-frame support |
| Kling 2.x/3.0/4.0 | Start frame; Pro/3.0/4.0 add end frame; Kling 4.0 up to 10 images (start + end + up to 9 in-between keyframes), duration-dependent |
| Luma Ray 3.2 | Start + end frame; multi-keyframe up to 16 keyframes per clip (marketing/product pages); video_edit ("Modify") guide images up to 64 pinned to frame indexes per one secondary API analysis — **conflict flagged, verify in Luma's own API docs before relying on 64** |
| Seedance 2.0/2.5 | 1 image = first frame; 2 = first + last; 3+ (or reference video/audio) switches to reference-to-video mode |
| MiniMax H3 / Hailuo-02 | First frame; optional last frame; H3 also reference images/video/audio (up to 9 images, 3 videos, 3 audio, 12 total) |
| Pika Pikaframes | 1–5 ordered keyframes (see §1.2) |

What keyframes buy for timing: you can force a *pose at the cut* (e.g. mouth closed at the end of a line, mouth open mid-line) and force the *order* of visual states. They do not buy "this pose at second 2.1". Keep keyframe pairs visually close (same framing/lighting) or the interpolation morphs.

### 1.4 Motion-speed and camera-speed controls — PROMPT-ONLY, except dedicated UI controls
- **No API exposes a numeric motion-speed or camera-speed parameter** in the surveyed docs. Speed is expressed in prose ("slow dolly", "fast pan") or, on some web UIs, by picking a named camera move (Flow has a camera-move chip so you need not describe it in prose; Runway web has dedicated camera controls; Kling has `[commands]` camera syntax on Hailuo-02 per MiniMax docs).
- **Motion Brush / region control (web UI, not API):** Runway Motion Brush and Kling Motion Brush paint regions and give them direction vectors. They control *what moves where*, not *when*. Runway API documentation summaries explicitly note Motion Brush is not an API option.
- **Seed / determinism:** Veo, Runway, Kling, Pika, Seedance expose `seed` on some endpoints. A fixed seed helps A/B-test *one* prompt variable (e.g. tempo word) — it does not lock timing, and the same seed + different duration/prompt is not a timing guarantee.

### 1.5 Slow-motion / time-lapse / speed-ramp language — DOCUMENTED AS STYLE, NOT AS CLOCK
- "Slow motion", "time-lapse", "hyperlapse", "speed ramp" are well-evidenced *style* cues: they change the *look* (stretched action, compressed change) and are the standard advice in prompt guides (name one moving subject, lock/slow the camera, don't mix fast and slow cues in one prompt). Secondary guides stress: slow motion comes from the words, not from an fps setting, and results vary by model.
- **Speed ramps *within* a generated clip are not a generation control.** A ramp (normal → slow → normal) is a post-production time-remap. In an editor you can do it exactly; in a prompt you can only ask for a *feeling* of acceleration/deceleration, e.g. "begins still, then quickens".
- Post-production is exact where generation is not: FFmpeg `setpts` (video PTS multiplier is the *inverse* of speed: `0.5*PTS` = 2× faster, `2*PTS` = half speed) with matching `atempo` for audio, plus `minterpolate` to synthesise in-between frames when slowing down (plain `setpts` slowing just holds frames longer and looks choppy). **Caveat for lip-sync:** retiming the *video* without retiming the *vocal* breaks sync; retiming both changes the song. So speed-ramping is useful for B-roll, gestures and camera, not for fitting a sung line.

### 1.6 Segmenting a long line across multiple clips — THE WORKHORSE METHOD, DOCUMENTED AS "EXTEND"
Every tool's answer to "longer than one clip" is chaining, not a longer clip:
- **Veo/Flow:** Extend (reported 7s increments, up to ~20 chained extensions / ~148s in secondary reporting), plus manual Frames-to-Video chaining: save the last frame as an asset, use it as the next clip's first frame, repeat a continuity block in every prompt.
- **Runway:** Extend, up to 4 extensions per video per help docs (each +5–10s).
- **Kling:** chain ~4–5s blocks toward a ~3-minute ceiling on paid plans (secondary reporting).
- **Luma:** Extend to ~30s (SDR).
- **Seedance:** video-extend endpoint continues from the input's last frame, optional target last frame, 4–15s per extension.
- **Generic (works on any tool with I2V):** export clip N's last frame → feed as clip N+1's first frame, with an ENTRY/EXIT state line repeated in every prompt (this is the "clip planner" pattern in secondary tooling: split a scene into beats, one beat per clip, shared continuity header).

For the 12.7s line this means: split at a linguistic boundary (phrase end, breath, held note), generate two takes whose *combined* usable windows cover the two sub-slots, and cut on the boundary. Do not split mid-word and expect the two mouths to join seamlessly — that join is exactly where drift and voice change show.

### 1.7 "Timeline / storyboard / director mode" features — SUMMARY
- **Google Flow:** Storyboard Studio (script → storyboard panels), Scenebuilder (multi-clip sequences, extend, jump-to, trim, rearrange), Frames-to-Video, Ingredients-to-Video, camera-move chips. Closest to a director mode; still no per-second timeline inside a clip.
- **Runway:** Gen-4/4.5 generation, Act-Two, Lip Sync, Aleph (in-context video editing: add/remove/replace, relight, new angles), Edit Studio. No timeline parameter in the API.
- **Luma:** Boards/projects, keyframe editor, Modify Video, Reframe. Multi-keyframe is its director-mode claim.
- **Kling:** Multi-shot / AI Director, Motion Control, Elements/Omni references, Lip Sync. Director-like, but per-shot durations are not published.
- **Sora (retired):** Storyboard, Remix, Re-cut, Loop, Blend, Cameo. Historical only.

---

## 2. Tool APIs and MCP

### 2.1 API table — timing-relevant parameters only

| Tool / API | Duration | Aspect ratio | Image input | Audio input? | Timing NOT controllable via API |
|---|---|---|---|---|---|
| **Google Veo 3.1** (Gemini API + Vertex AI) | 4/6/8s; ref mode 8s only | 16:9, 9:16 | First frame, last frame, up to 3 reference images; extend supported | **No.** Audio is *generated* with the video (dialogue/SFX/ambience written in the prompt); you cannot upload a vocal track | Within-clip timing; per-word timing; fps (fixed 24) |
| **Runway Dev API** (gen4_turbo, gen4.5) | Gen-4/Turbo 5/10s; Gen-4.5 2–10s (verify per endpoint) | T2V 16:9; I2V 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 | `promptImage` = first frame; T2V also available on 4.5 | **No** native audio via API (web app has separate Lip Sync / Generative Audio tools) | Within-clip timing; Motion Brush; camera sliders (prompt prose only) |
| **Kling** (official + hosted) | 5/10s (2.x); 3–15s (3.0); 3–30s (4.0) | 16:9, 9:16, 1:1 (+21:9 on 4.0) | Start, end, keyframes (4.0), Elements/Omni refs | Native generated audio (`generate_audio`); **Motion Control + lip-sync routes accept a reference video and, on 3.0, an audio track for lip-sync** — a separate endpoint family, not the plain T2V/I2V call | Within-clip timing on plain calls; multi-shot per-shot seconds (unpublished) |
| **OpenAI Sora** | Was 4/8/12s (`seconds`), sizes 1280×720 / 720×1280, `input_reference` image | — | Was image ref | Was native audio | **DEAD — API shut down 2026-09-24, app 2026-04-26, no replacement named. Do not plan around it.** Any site still selling "Sora" is not running OpenAI's Sora. |
| **Luma API** (Ray 3.2) | T2V/I2V 5/10s; Modify up to 20s; extend to ~30s | 21:9–9:16 incl. 16:9, 4:3, 1:1, 3:4 | Start/end keyframes, multi-keyframe, character ref in Modify workflow | **No native audio on generation** (Modify/Reframe preserve source audio) | Within-clip timing; audio input |
| **Pika API** (pika.dev, multi-model) | Own: 5/10s; Pikaframes: per-transition 1–10s; hosted Kling 3.0: 3–15s; Seedance 2.0: 4–15s; MiniMax H3: 4–15s | Model-dependent | First frame; last frame (Kling/Seedance); 1–5 keyframes (Pikaframes); refs (H3: ≤9 images, ≤3 videos, ≤3 audio) | H3/Seedance/Kling routes: `generate_audio` / `audio_urls` (reference audio, not a vocal-track lip-sync guarantee on plain calls) | Within-clip timing except Pikaframes transitions |
| **Hailuo / MiniMax official API** | Hailuo-02 FLF: 6/10s @768p, 6s @1080p; H3: 4–15s; H3-Max 5–15s | H3: 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 or adaptive (I2V follows image) | First, last, reference images/video/audio (H3 `content[]` with `type` + `role`) | **Yes, as reference input on H3** (`audio_url` in `content[]`) — the strongest "audio affects generation" API field found, short of a dedicated lip-sync endpoint | Within-clip timing; camera `[commands]` syntax exists for Hailuo-02 but no timestamp syntax |
| **Seedance (ByteDance/ModelArk + hosted)** | 4–15s (2.0); 4–30s (2.5) | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, adaptive | Start/end; up to 30 images, 10 videos, 10 audio (2.5) | **Yes — reference audio clips** (`@Audio 1…` in prompt); 2.5 is the only version documented as accepting audio-only input | Within-clip timing |
| **Others via aggregators (fal, Replicate, WaveSpeed, Kie, etc.)** | Mirror the underlying model (usually 5/10s) | Mirror model | Mirror model | Mirror model | Aggregators add no timing control; they add polling/webhooks and sometimes extra modes (extend, lip-sync) as separate endpoints |

Notes: (a) Veo 3.1 *preview* model IDs in the Gemini API were scheduled to shut down 2026-10-22, replaced by `veo-3.1-generate-001` family / Gemini Omni Flash — pin the exact model ID at build time, don't copy a preview ID from a blog post. (b) Prices/credits change monthly and are deliberately omitted here except where they affect a timing choice (e.g. 1080p forcing 8s on Veo).

### 2.2 MCP servers for video generation
MCP adds **no new timing parameters** — it wraps the same APIs/prompts. What it changes is *who* calls them (an agent, from chat/IDE). Verified picture as of late Oct 2026:

- **Runway MCP — OFFICIAL, hosted:** `https://mcp.runwayml.com/mcp` (consumer account, Runway credits, models incl. Gen-4.5, Seedance 2.5, Kling 3.0, Veo 3.1 per its page) and a second server, Runway Dev `https://dev.runwayml.com/mcp` (developer-portal account, tasks/docs). Sign-in, no API key on the consumer one. **The older local Runway API MCP (`runwayml/runway-api-mcp-server`) was archived 2026-09-30** — old tutorials pointing at it are stale.
- **Google Genmedia MCP — OFFICIAL, open source (under `experiments/`):** local stdio server giving Veo + Imagen through your Google Cloud project. Parameters = the underlying Veo parameters (§2.1). Community wrappers (e.g. `gemini-media-mcp`, `media-mcp` on PyPI, Veo2 MCP servers) do the same via Gemini/Vertex; several still advertise Veo 2-era parameters — check the model ID they actually call.
- **Luma MCP — COMMUNITY:** e.g. `bobtista/luma-ai-mcp-server` (Dream Machine API v1) with text/image/keyframe/extend/interpolate tools, but its documented durations ("5s" and "9s") are from the older Dream Machine API and do not match current Ray 3.2 (5/10s) — **stale, do not trust its duration list**.
- **Kling MCP:** no official Kling MCP was confirmed; Kling is reachable via third-party MCP hosts (e.g. the useapi.net Kling API + hosted MCP) and via multi-model aggregator MCPs. Treat any "official Kling MCP" claim as unverified.
- **Sora MCP:** none — the API is gone (§2.1). Any listing still advertising Sora generation is stale.
- **Multi-model / aggregator MCPs:** fal.ai, Higgsfield, HeyGen HyperFrames, Vidofy/Createya/OpenArt-style servers expose many models behind one connector (917-model claims on aggregators are catalogue counts, not timing features). Useful for switching models without re-wiring; they inherit each model's timing limits.
- **Adjacent (not generation):** ElevenLabs hosted MCP (speech/voice), DaVinci Resolve community MCP (edit/grade/render), ScreenWeaver (script breakdown/shot list), PenShot/story-shot-agent (script → Sora/Veo/Runway-ready shot prompts with duration estimates — a *planning* MCP, it does not generate video). These matter for §6: the timing plan can live in a planning tool even if generation cannot honour it.

**Bottom line on MCP:** if a timing control doesn't exist in the vendor API, an MCP server cannot invent it. Evaluate MCPs on auth, cost passthrough, and model freshness, not on timing.

---

## 3. Modalities — real/shipping vs announced/demo-only

| Modality | Status | Does it affect timing? |
|---|---|---|
| **Text-to-video** | Real, shipping everywhere | Only via total duration + prompt nudges. **This is the current pipeline's constraint, and it is the weakest timing modality.** |
| **Image-to-video, first frame** | Real, shipping everywhere | Pins the opening pose/framing. Helps continuity across chained clips. Does not time the interior. |
| **First + last frame / keyframes** | Real, shipping (Veo, Kling, Luma, Seedance, MiniMax, Pika Pikaframes) | Pins endpoints and, on Pikaframes, per-transition lengths. Closest to a timetable without audio. |
| **Reference image / character reference** (Ingredients, Elements, Omni, character ref) | Real, shipping | Affects *who* is on screen across shots, not *when* they move. Indirect timing benefit: fewer re-rolls, more consistent takes to choose from. |
| **Audio-driven lip-sync** (upload vocal → mouth follows it) | **Real, shipping, but as separate tools, not inside plain T2V/I2V:** HeyGen Audio-to-Video (length *follows the audio*, up to 30 min — the only tool found where duration is literally defined by the audio); Runway Lip Sync (uploaded audio onto existing video, up to 45s, multi-face); Kling 3.0 lip-sync (native, 5 languages); MiniMax H3 reference audio; VEED Lipsync V2 (video + replacement audio, output follows audio); Hedra/D-ID avatar tools | **Yes — this is the modality that actually solves the stated problem.** Output length = audio length; mouth timing = audio timing. |
| **Music-driven motion** (movement follows a track's rhythm/beat) | Partly real, partly demo: Seedance reference-audio mode and Kling/Omni reference-audio inputs accept audio as a *reference*; secondary guides describe audio-reference pacing as a "nudge" to motion, explicitly *not* frame-perfect sync. No vendor publishes a beat-to-frame guarantee. | Weak/approximate. Do not plan a 1.5s line on it. |
| **Voice-driven talking heads / avatars** (script or audio → presenter) | Real, shipping: HeyGen (script or audio, 175+ languages), D-ID, Hedra, Runway Characters (Mar 2026, photoreal conversational avatars from one image, real-time per secondary reports) | Yes for spoken lines (length follows script/audio). **Caveat for this pipeline:** these are presenter/avatar products, not flat-cartoon singers; style transfer to a flat cartoon look is not their pitch, and singing (vs speaking) is weaker than speech in most avatar tools — verify with a sung test, not a spoken test. |
| **Video-to-video / edit / extend / interpolate** | Real, shipping: Runway Aleph, Luma Modify Video, Flow Scenebuilder edits, Seedance video-extend, Pika/Kling extend via aggregators, plus frame interpolation (RIFE-style) in local pipelines | Extend/interpolate changes *total* length and joins; Modify preserves the source's *performance timing* while changing its look — that preservation is valuable: shoot/animate the timing once (even crudely), then restyle. Interpolation smooths slow-motion; it does not create lip-sync. |
| **Performance capture** (act it, map it onto the character) | Real, shipping: Runway Act-Two (driving video → face+body+hands on a character image/video), Kling Motion Control (reference video → character image, 3–30s ref, audio lip-sync on 3.0) | **Yes, and it is the best non-audio timing lever:** the driving performance *is* the timing. Film yourself singing the line to camera at the right tempo, transfer it. Flat-cartoon transfer quality is the open question (secondary reports: results vary with 2D/non-human figures). |
| **Open-source lip-sync** (Wav2Lip, LatentSync, MuseTalk, SadTalker/LivePortrait) | Real, open-source, self-hosted; LatentSync 1.5 (Mar 2025) is ByteDance's diffusion lip-sync, 256px native in its demo form, needs upscaling for delivery | Yes — audio drives mouth on existing video. This is the fallback if no vendor tool fits the cartoon style: generate a *silent* singer take, then re-drive its mouth from the isolated vocal. Quality on stylised/cartoon faces must be tested; these models are trained mostly on realistic faces. |

**Demo-only / announced items to not plan around:** any "timeline editor inside the generator" that is really a storyboard planner; Sora features (retired); "AI Director" per-shot durations (unpublished); music-to-motion beat sync guarantees.

---

## 4. Prompt engineering for timescale

### 4.1 What is documented or widely evidenced (prompt guides + vendor docs)
- **Official Veo structure (Google):** Cinematography + Subject + Action + Context + Style & Ambiance, in that order; **one camera move per prompt**; be specific about speed ("slow dolly", not "dramatic"); one scene per short clip, not several chained events. Audio is written in the prompt: dialogue after a speaker attribution, SFX/ambience as separate sentences. **Dialogue syntax is itself inconsistent across Google's own docs:** Gemini API guide uses quotes (`"…" he murmured`); Vertex best practices says avoid quotes and use a colon (`A woman says: …`) to avoid burnt-in text. Test both on your tool; do not treat either as gospel.
- **Tempo words that move pacing (evidenced as tendencies, not guarantees):** slow-motion family — "slow motion", "ultra slow, each droplet visible", "gentle, unhurried movement", "lingering", "held"; fast family — "rapid", "brisk", "quick", "rapid-fire", "time-lapse", "fast motion". Guides consistently advise: **one tempo family per prompt, put the tempo cue early, name one moving subject, lock or slow the camera** (a fast camera fights a slow-motion feel). Mixing fast + slow cues confuses the model.
- **Ordering:** prompts written in time order ("first she looks up, then she sings, then she holds") are the standard advice and are more coherent than unordered lists — but there is no evidence the model honours the *proportions* (e.g. that "first" = first third). Ordering affects *sequence*, not *seconds*.
- **Action before/after the vocal:** the practical form is a three-beat prompt — *settle → perform → hold* — e.g. "she faces camera, still; then sings the line, mouth moving clearly; then holds a still smile". Secondary Veo dialogue guidance makes the same point: leave a beat of the character existing before the first syllable and after the last, or the clip feels clipped even when sync is fine. This is about *usable handles for the edit*, not about hitting a timestamp.
- **One-action-per-shot discipline:** the most repeated, best-evidenced rule in the guides. One subject action + one camera move per clip; additional actions dilute timing and coherence. For a singer: one line, one gesture at most, static or slow camera.
- **Negative prompts:** supported as a parameter on Veo (via some surfaces), Kling, Pika, MiniMax (`negative_prompt`). Sensible negatives for timing: "fast motion, jitter, warping, rushed speech, frozen face, still image, multiple cuts, camera shake" — but negatives *suppress* artefacts; no evidence they *delay* or *advance* an action to a chosen second. "No subtitles" / "no on-screen text" is a documented Veo dialogue hygiene item, not a timing item.
- **Word-count budgeting for dialogue:** secondary Veo guides advise ≤20 words per 8s clip, i.e. the model rushes longer lines to fit. That is consistent with the arithmetic in the Summary (150 wpm ≈ 20 words / 8s). For the pipeline: if a generated take must *contain* a line, keep the generated line short; the full song line lives in the real audio track, not in the generated audio.

### 4.2 Folklore — flagged, do not rely on
| Claim | Status |
|---|---|
| "in about 2 seconds", "the line takes 3 seconds", "after 1.5 seconds she starts" | **Folklore / unproven.** No vendor documents second-count prompt syntax as honoured. It may correlate loosely (models sometimes front-load or back-load action) but it is not a control. Test it as one variable (§6) — expect failure. |
| Timestamped prompt blocks `[00:01] … [00:03] …` | **Folklore for generation.** Real in *planning* tools and in video-edit timelines, not in T2V prompts. |
| "brisk / clipped / held / lingering" will stretch or compress a *specific word* | **Unproven at word level.** These words shift overall energy/pace; they do not time individual words. "Held" is the most useful of the set (it buys a still pose you can cut on), not a clock. |
| Repeating the line, capitalising, or adding "exactly" / "precisely 1.5 seconds" | **Folklore.** Emphasis words do not create a timing parameter. |
| Seed = same timing | **False in general.** Seed aids reproducibility of a *given* prompt/duration; it does not lock mouth timing across prompts. |
| Prompting a duration that the API doesn't offer ("make it 3.2 seconds") | **Ignored or rounded** by the duration parameter. Duration is a parameter, not prose — set it in the parameter. |

### 4.3 Where prompt wording is known NOT to move timing reliably
- Inside-clip *onset* and *offset* of speech/mouth movement in native-audio models (Veo, Kling): the model decides when the character starts speaking within the clip; prompt order and tempo words shift it only statistically. Multiple takes of the *same* prompt will start the line at different points.
- Camera speed vs subject speed are coupled in prose: asking for a fast camera + slow subject (or vice versa) frequently yields one dominating the other.
- Long, multi-event prompts ("she sings line A, then dances, then line B") degrade *all* timing: the model compresses, drops, or reorders beats. This is why the 18-word line must be split *before* generation, not described as one prompt.

---

## 5. Hermes-Slopcannon repo study — own-words summary
**Source read:** README via text fetch on 2026-11-03. Repository: public, created 2026-11-02, 14 commits, 1 star at time of reading — very new and small. MIT licence covers the plugin code, not the hosted service (which has its own terms). **Limitation:** the README was fully retrieved, but the contents of the `skills/`, `scripts/`, `dashboard/` and `desktop/` subdirectories were not retrievable in this session, so no claim below goes beyond what the README itself states. Anything about the internal scene-planning or lip-sync implementation beyond the README is **not verified here** and should be checked directly in the repo's skill files before adapting it.

What the README describes, in paraphrase:
- **Purpose:** a plugin that lets an agent-based assistant (Hermes) produce whole music videos through a hosted video service: you ask for a film from a song (and optionally a photo as the lead), and the plugin drives the service's production flow, with a human approval step before any spending.
- **Workflow, in order:** (1) the service cuts the song's audio into scene-sized pieces on its server; (2) the agent writes a timed scene plan (scenes with durations, direction, camera, framing, lip-sync flags); (3) a cost quote is shown and approved; (4) a first scene is rendered for human review; (5) the remaining scenes render in parallel; (6) character-consistency checks run; (7) scenes are assembled into a finished film. The run is resumable and does not pay twice for a scene already bought.
- **Timing-relevant methods described:** the plan is *timed at scene level* (each scene has a duration in seconds, set before rendering) and the audio is cut to match scenes *before* generation — i.e. timing is imposed by **planning + cutting**, not by asking the generator for second-accurate performance inside a scene. Word-level lyric timing is listed as something the local agent can do (as a local-only capability alongside uploading from disk, waiting for renders, and bringing video home), but the README does not describe a word-level generation control.
- **Control surface:** a desktop studio view showing credits, each production's phase, each scene with its clip, and the decision waiting on the user; per-take keep / check / re-roll buttons. Spending controls include a per-action ceiling and an unattended allowance; approvals are enforced by the assistant, not by the plugin's own files.
- **Adaptable ideas (not the repo's implementation):** (a) *scene plan first, render second* — commit durations per scene in a written plan and let that plan, not the prompt, be the timing contract; (b) *audio cut first* — slice the vocal track into scene slots before generating, so every generation request is already framed by a known slot length; (c) *first-scene gate* — approve one scene's look/timing before spending on the rest; (d) *resumable, deduplicated scene runs* — never re-buy a scene, re-roll only failed scenes; (e) *per-scene keep/re-roll* rather than re-rolling a whole film. None of these requires this repo or its service; all five map directly onto the test plan in §6.
- **What it does NOT show (from the README alone):** no evidence of a per-word or per-second generation parameter, no described lip-sync algorithm, and no claim that generated mouths land on specific words. Do not cite this repo as evidence that second-accurate lip-sync is solved — its timing story is scene-level planning plus human review.
- **Contrast (different repo, for orientation only):** a separate public pipeline (slopcore) is built explicitly around a beat grid plus a timestamp for every sung word, one shot per lyric line, and lyrics drawn in code on the beat — i.e. it solves timing in the *edit/overlay* layer, not in generation. That contrast sharpens the point: word timing belongs in the timeline, not in the prompt.

---

## 6. Practical test plan

### Design principles (so one variable changes at a time)
1. **Fix the audio first.** Extract word-level timestamps for each test line from the real vocal (by ear + waveform, or a forced aligner). The slot (1.5s / 3.2s / 12.7s) is the *audio* slot; video is judged against it.
2. **Fix everything else.** Same singer description, same framing (flat cartoon, facing camera), same camera (locked), same seed where the tool allows, same duration parameter. Change exactly one thing per batch.
3. **Score objectively.** For each take, record: (a) does the mouth visibly move at all? (b) estimated onset/offset of mouth movement vs the slot (watch at 0.25×, note to ±0.3s); (c) does the take cover the whole slot with usable frames? (d) does it survive a cut at the slot boundaries? Generate ≥4 takes per cell — a single take proves nothing about a stochastic model.
4. **The pass criterion is edit-usability, not prompt obedience:** a take passes if you can cut it into the slot without the mouth visibly starting/stopping mid-word at the cut.

### Set A — works under text-to-video-only, 10-second takes (test in this order)
| # | Technique (one variable) | How to run it | What "works" looks like |
|---|---|---|---|
| A1 | **Duration = slot, cut in edit** | Generate 10s takes (or the tool's nearest allowed length ≥ slot). In the edit, cut the best 1.5s / 3.2s window. | Baseline hit-rate: how often does *any* 1.5s/3.2s window look like a sung line? If <50%, generation is not your timing tool — the edit is. |
| A2 | **One line, one action, locked camera** | Prompt: single line, singer facing camera, locked camera, no gesture, no camera move. Vary nothing else. | Mouth-movement onset variance across takes narrows vs a busy prompt. |
| A3 | **Settle → perform → hold** | Same as A2 + an explicit still beat before and after ("still, facing camera; then sings; then holds still"). | Takes gain clean handles at both ends, so cuts don't land mid-mouth-shape. |
| A4 | **Tempo word, single family** | A2 + one tempo cue only: "brisk, clipped delivery" vs "slow, lingering, held notes" (separate batches). | Overall pace/energy shifts in the expected direction across the batch (judge blind if possible). No claim about seconds. |
| A5 | **Explicit second counts (folklore test)** | A2 + "the line takes about 3 seconds" / "she starts after about a second". Same seed, same duration. | Expectation: **no reliable shift** in onset/offset. If it fails, retire this wording permanently — that negative result is valuable. |
| A6 | **Split the long line** | 18-word / 12.7s line → split at the strongest phrase/breath boundary into two sub-slots (e.g. ~6s + ~6.7s); generate one 10s take per sub-slot; cut each to its sub-slot. | The join is the test: does the cut read as a continuous performance, or as two different singers? If it fails, the fallback is a visual cutaway (see A8). |
| A7 | **Negative prompts** | A2 + negatives: rushed speech, frozen face, still image, multiple cuts, jitter. | Fewer degenerate takes (frozen singer, jump cuts), not better timestamps. |
| A8 | **Cutaway / B-roll cover for the join** | Where A6's join fails, cover the boundary with a 0.5–1s non-lip shot (hands, background, profile) while the audio runs continuous. | The standard music-video solution: the audience forgives a cutaway, not a mouth that teleports. |
| A9 | **Speed-ramp only the non-lip material** | Gesture/camera-only sections retimed in the edit (setpts) to fill a slot; lip sections never retimed. | Slot filled without breaking sync. Confirms the boundary of what retiming can do. |
| A10 | **Take selection, not prompt iteration** | For the hardest slot, generate 8–12 takes of the *same* A2 prompt and pick the best by the §6 scoring rubric, instead of rewriting the prompt 8 times. | Usually the highest-yield change: selection beats prompting for stochastic timing. |

### Set B — only unlocks with image-reference or audio-input modalities (test only after Set A)
| # | Technique | Modality needed | Why it can beat Set A |
|---|---|---|---|
| B1 | **First-frame chaining** | I2V first frame (any tool) | Clip N's last frame = clip N+1's first frame → visual continuity at the 12.7s split; the *cut* disappears even if the mouth doesn't join perfectly. |
| B2 | **First + last frame bookends** | FLF (Veo, Kling Pro/3.0/4.0, MiniMax H3, Seedance) | Pin the mouth/pose at both ends of a sub-slot (e.g. closed mouth at slot end) so the cut lands on a neutral pose. |
| B3 | **Per-transition timetable** | Pika Pikaframes (`transition_durations_s`) or Luma multi-keyframe | The only tested way to assign *seconds to visual beats*: e.g. keyframe at mouth-open → keyframe at mouth-closed with a 3s transition. Still not word timing, but beat timing. |
| B4 | **Audio-driven lip-sync (the actual solution)** | HeyGen Audio-to-Video, Runway Lip Sync, Kling 3.0 lip-sync, MiniMax H3 reference audio, or VEED/LatentSync post-pass | Generate a silent singer take (or a still), then drive its mouth from the isolated vocal. Output length follows the audio (HeyGen: up to 30 min; Runway Lip Sync: up to 45s) — the 1.5s / 3.2s / 12.7s slots become exact by construction. Test sung (not spoken) audio first: singing is the hard case for avatar tools. |
| B5 | **Performance capture** | Runway Act-Two (driving video) or Kling Motion Control (reference video) | Film the line yourself at the right tempo, facing camera; transfer face+body to the cartoon singer. Timing = your performance. Test flat-cartoon transfer explicitly — it is the risk. |
| B6 | **Reference-audio pacing** | Seedance / MiniMax H3 reference audio | Feed the song excerpt as a reference and check whether motion energy follows the track better than T2V. Expect a nudge, not sync; score it as A1's baseline vs B6. |
| B7 | **Character reference for take consistency** | Ingredients / Elements / Omni / character ref | Same singer across all sub-slots, so Set A selection (A10) has more usable takes and the A6 join looks like one singer. Timing benefit is indirect but large. |
| B8 | **Modify / restyle a timed performance** | Luma Modify Video, Runway Aleph, or any V2V | Get timing right once (even with a crude/realistic take or a driving video), then restyle to flat cartoon while preserving motion. Decouples "timing" from "look". |

### Recommended order
Run A1→A5 on the 3.2s line first (cheapest signal). If A5 fails (expected), stop spending on timestamp wording. Then A6+A8 on the 12.7s line — that is the pipeline's real bottleneck. Only then spend on B4 (audio lip-sync) as the structural fix, with B1/B2 as its companions for visual continuity. B5 is the fallback if B4 fails on the cartoon style.

---

## Tools vs timing controls — summary table

| Tool | Total duration (param) | Per-segment timing | First/last frame | Audio input | Lip-sync | Extend/chain |
|---|---|---|---|---|---|---|
| Veo 3.1 | 4/6/8s | No | Yes | No (audio generated) | Native generated dialogue only | Yes |
| Runway Gen-4.5 | 2–10s | No | First only (API) | No (API) | Separate Lip Sync tool, ≤45s | Yes (≤4 ext.) |
| Kling 3.0/4.0 | 3–15s / 3–30s | Multi-shot, seconds unpublished | Yes, +keyframes (4.0) | Ref video/audio (Motion Control, lip-sync) | Native (3.0, 5 langs) | Yes |
| Sora 2 | Was 4/8/12s | — | Was image ref | Was native | Was native | Was storyboard |
| Luma Ray 3.2 | 5/10s | Multi-keyframe (poses, not seconds) | Yes | No (Modify preserves source audio) | No | Yes (to ~30s) |
| Pika Pikaframes | Per-transition 1–10s | **Yes — the standout** | 1–5 keyframes | Via hosted models only | Via hosted models | Via keyframes |
| Hailuo / MiniMax H3 | 6/10s (02) / 4–15s (H3) | No | Yes | H3 reference audio | H3 reference-audio driven | Via FLF chaining |
| Seedance 2.5 | 4–30s | No | Yes | Reference audio | Via reference audio (approx.) | Video-extend |
| HeyGen | Follows audio (≤30 min) | N/A (audio is the timeline) | Image/avatar | **Yes — audio_url** | **Yes — core product** | N/A |

## Documented vs folklore — quick reference
- **Documented (vendor docs / API reference):** discrete duration values; first/last frame; Pikaframes per-transition durations; Flow Scenebuilder chaining; HeyGen length-follows-audio; Runway Lip Sync ≤45s; Veo one-camera-move + one-scene guidance; seed parameters; negative-prompt parameters.
- **Evidenced tendencies (guides, multi-source, not vendor-guaranteed):** tempo words shift overall pace; one-action-per-shot improves coherence; settle→perform→hold gives editable handles; ≤20 words per 8s Veo clip avoids rushing; keyframe pairs must be visually close.
- **Folklore (no vendor documentation, treat as unproven until your own A/B test says otherwise):** second counts and timestamps in prompts; per-word tempo adjectives; per-shot second allocations for Kling multi-shot; seed-locked mouth timing; "exactly/precisely" emphasis; duration-in-prose overriding the duration parameter.
- **Conflicts / stale claims found:** Luma keyframe count (16 per clip vs 64 guide images on video_edit — different surfaces, verify); Runway Gen-4.5 duration (2–10s web vs 5/10s API examples); Luma MCP duration list (5s/9s, stale); Veo dialogue syntax (quotes vs colon across Google docs); Sora in any current shortlist (dead); Veo preview model IDs (shut down 2026-10-22).

## Could not verify / open questions
- The Hermes-Slopcannon skill/script contents beyond the README (timing or lip-sync implementation details) — the repo's subdirectories were listed but their file contents were not retrievable in this session.
- Whether Kling multi-shot accepts per-shot durations on any specific endpoint (no published field found).
- Whether Runway's API (vs web app) accepts an end frame on Gen-4.5 (sources disagree; web Keyframes app is the confirmed route).
- Whether any avatar/lip-sync tool holds up on *sung* (not spoken) flat-cartoon faces — this needs the B4/B5 tests, not documentation.
- Current pricing/credit costs (change frequently; omitted deliberately) and the exact current model IDs for Veo post-preview-shutdown (pin at build time).
- No generation was run in this research (signed-out browsing only); all "works/doesn't work" judgements about prompt wording are from documentation and secondary guides, except where flagged as folklore to be tested.

## Sources
Full URLs, verbatim, with read date 2026-11-03 (index search results unless noted as text-fetch):
- https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/generate-videos-from-first-and-last-frames
- https://docs.cloud.google.com — Veo 3.1 model page (Gemini Enterprise), via search result
- https://docs.dev.runwayml.com/guides/using-the-api/
- https://magichour.ai/blog/guide-to-runway-gen-4
- https://dev.pika.art/models/pika/pikaframes/image-to-video
- https://dev.pika.art/models/kling/kling-3.0/image-to-video
- https://dev.pika.art/models/minimax/h3/reference-to-video
- https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- https://platform.minimax.io/docs/api-reference/video-generation-fl2v
- https://useapi.net/docs/api-kling-v1/post-kling-videos-image2video-frames
- https://apiframe.ai/guides/kling-3-0-guide
- https://www.atlascloud.ai/blog/tips/kling-ai-motion-control
- https://LUMALABS.AI/learning-hub/ray3-faqs
- https://www.atlascloud.ai/blog/tips/luma-modify-video
- https://developer.civitai.com/orchestration/recipes/seedance
- https://argolink.io/en/blog/how-to-use-seedance-2-5-api
- https://developers.openai.com/api/docs/guides/video-generation
- https://o11.ai/blog/sora-api-migration-video-agents
- https://json2video.com/claude-video/video-mcp-servers/
- https://www.screenweaver.ai/blog/mcp-servers-for-video-production
- https://glama.ai/mcp/servers/bobtista/luma-ai-mcp-server
- https://yourstory.com/ai-story/google-veo-31-flow-ai-editing-tool
- https://my.infocaptor.com/hub/summaries/google/creating-in-flow-%7C-how-to-use-google-s-new-ai-filmmaking-tool-9nVEfjmDlVk
- https://www.bottlerocketcontent.com/runway-features-you-probably-arent-using/
- https://www.dreamdrive.ai/learn/runway/runway-act-two-performance-capture/
- https://developers.heygen.com/audio-to-video
- https://www.screenweaver.ai/blog/prompting-veo-guide
- https://prompt-architects.com/blog/101-veo-dialogue-prompts
- https://jesiwicks.com/veo3/
- https://www.thevoicerealm.com/blog/voice-over-words-per-minute-script-timing/
- https://techearl.com/ffmpeg-change-video-speed
- https://ffmpeg-cookbook.com/en/articles/change-video-speed/
- https://github.com/vincitamore/hermes-slopcannon — README read via text fetch 2026-11-03 (repo created 2026-11-02, 14 commits)
- https://github.com/obie/slopcore — contrast pipeline only, not the requested repo
- https://www.screenweaver.ai/tools/scene-to-clip-splitter — beat-splitting / chaining pattern
- https://hackernoon.com/how-to-extend-an-ai-generated-video-clip-past-its-length-limit-without-the-drift
- Per-source notes: notes/sources.md
