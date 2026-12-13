# Missed sauce — what the link audit found

Written 2026-12-11. Three kinds of miss, kept separate because they
mean different things: things the earlier rounds **wrongly reported
as gone** (§1), user-sent posts **never registered** (§2–3), and
relevant repos **cited but never banked** (§4).

## 1. Wrongly reported gone — recovered in full

Round 3 of the Home Slop Cannon study marked four sources gone or
not located. All four were wrong, and the correct links were
sitting in this project's own LINKS.md the whole time. The round-3
ledger has been corrected.

### The Ironic and SexyBack case studies — ALIVE, read in full

The posts are X **Articles**, and their full text rides inside the
FxTwitter status response (an `article` field with content blocks)
— the route round 3 tried (treating them as ordinary/deleted
posts) missed it. Correct IDs, from LINKS.md: Ironic post
2125693905689825491 → article 2125690148205821952, "How to Make a
SlopCannon Music Video" (2026-11-25); SexyBack post
2126696198840992074 → article 2126694966713827328, "How to Scale a
SlopCannon Video to an Ensemble Cast" (2026-11-28). (The IDs round
3 tried — 2074545129844281742 / 2083744915277226406 — came from
elsewhere in the kit and are indeed dead; they were never the
case-study posts.)

What the full texts add beyond the guide's summaries:

**Ironic** (3:50, 22 scenes, 13 stills, 0 rerolls, 1,845 credits):
- The 13-still pack was built from **just 3 source photos** by an
  image generator: 6 character stills + 7 people-free location
  stills. The face closeup (GILBERT_FACE) was attached to 11 scenes
  beside the costume ref.
- **Five empty seat-angle plates of the same car** (one per seat +
  a windshield POV) are called out as the cheat code: the video
  model never has to invent car geography.
- Honest counterweight, in their words: location plates are
  *optional continuity polish* — without them the car would have
  looked different per shot but "the video itself would have been
  largely the same, and just as funny."
- Every scene's prompt carries **four locks**: Cast Limit, Space
  Lock & Locked Sides (screen geography so seats/windows never
  flip), Camera Block, Lighting Block.
- The beat script is physical acting in sub-second segments (the
  Scene 5 example times a head-throw, a headrest belt and a
  headbang to 0:37.9–0:44.0). "That level of physical specificity
  is what makes an AI video feel directed instead of generic."
- The scaling ladder, with numbers: tight single-set (Break Stuff
  23 scenes/12 stills; Ironic 22/13), mid-scale gag playground
  (Brooklyn Zoo 31/27), full remake (Frogue 36/48).
- Quick rules: hi-res face closeup always; funny beats polished
  (ask "does it actually kill the joke?" before paying for a
  reroll); remake a famous video; test the riskiest scene first;
  keep the credit balance lean; the human's job is taste, comedy,
  stills and storyboard sign-off.

**SexyBack** (4:02, 29 scenes, 26 stills, 26/29 on Take 1, 3
rerolls, 2,148 credits settled):
- **Lead-only vocal stem for generation, full mix for the master.**
  The track is full of ad-libs and call-and-response; fed the full
  mix, every non-singer on screen starts mouthing the ad-libs.
  Generation audio was `Vocals_lead_only.wav`; the full mixed song
  was swapped back at assembly. (New rule; added to the playbook.)
- The 26-still pack adds two ref classes our record didn't name:
  **crowd sheets** (poker players, casino guests, guards, dancers
  — photoreal extras attached so crowds match the wardrobe without
  stealing character slots) and **hero prop refs** (the car, the
  steel-rimmed bowler, the gold chip).
- A flat 2D cartoon villain held the same eyepatch across all 29
  scenes while sharing frames with photoreal humans and sets —
  cartoon/photoreal mixing held fine.
- Per-character face locks say **"NOT beautified"** on real people
  with distinctive features.
- The grey-studio dissolve, mechanism and fix, in full: in the
  three failed scenes, **six plain-grey portrait refs (3 full-body
  + 3 face closeups) outvoted the one location plate**; the takes
  started in the real set and dissolved at 0:04–0:06 into a grey
  mugshot lineup. Fix: stage the three characters **in depth**
  (one foreground waist-up, the others 15–60 feet back in the set),
  add the explicit lock "NO GREY STUDIO: the location fills every
  frame; no fade, no dissolve, no line-up facing camera", and
  **watch the end of every take** — all three failures looked fine
  at 0:01. All three rerolls landed on Take 2.
- The gun-barrel opening: planned as a local post composite; the
  model generated the rings and red wash itself from the prompt on
  Take 1.

### SingSync — FOUND and studied (SasanSeyedi/singsync, MIT)

Paste 01 attributed it to a "bradsec" repo that 404s; LINKS.md had
the real owner all along. Character image + place image + one
sentence → a 30-second singing MV, all open weights (Qwen3-VL
director, ACE-Step 1.5 songwriter, H3/Seedance renders). Its
lip-sync correction system is the most directly useful thing in
this audit for our own assembly work:

- **Per-clip offset, measured not assumed.** Each rendered clip is
  transcribed; its words are matched against the vocal slice it was
  fed; `offset = median(clip_t − slice_t)`. If the error drifts
  inside one clip, the anchors become a piecewise-linear map.
  Repeated lines get splice-retiming from anchor clusters. The
  dry-run estimator test: mean |error| 0.013 s, worst 0.016 s.
- **Measured model behaviour:** Seedance 2 sang +0.64 / +3.28 /
  +1.68 s late across three cuts (one clip repeated a line); hosted
  H3 reference-to-video followed the fed vocal at +0.02 / +0.02 /
  0.00 s; the pruned int8 H3 on Comfy Cloud drifted +0.80 / +0.40 /
  +2.34 s and repeated lines. A global nudge fixes none of this —
  per-clip measurement does.
- **Overlap words:** each cut *owns* a contiguous range and the
  owned ranges tile [0, duration] exactly; the audio a cut is
  *fed* reaches 2–3 words into each neighbour, so trims happen on
  material both clips contain. Segment lengths are counted in
  whole frames off one shared grid — the finished video matches
  the song to under a frame at any cut count.
- **Cut planning:** words grouped to a target length, break
  preferred at a lyric-line end, then snapped to the nearest
  downbeat **only inside a word gap** (≤0.25 s tolerance) — a snap
  can never cut a syllable.
- With four-step turbo and no lyrics in the prompt the character
  "mouthed nonsense"; full steps + the cut's exact lyric lines in
  the prompt made it sing the words. Stated limits, honestly:
  bring your own vocal stem; drift *inside* a clip is only partly
  fixable; a clip that starts singing early can freeze a frame.

### ComfyUI-AudioLoopHelper — FOUND and read (fblissjr, experimental)

Full-length LTX-2.3 music videos from one song + one init image:
audio **frozen** via `noise_mask=0` so the picture is generated
against the waveform; loop timing driven by integer latent counts;
prompts pre-encoded once outside the loop. Workflow family worth
banking for the local lane: the default full-length render (one
continuous 2:51 from one init image), **per-section keyframe
re-anchoring** (fights drift on long renders, scene changes synced
to song structure), a **retake workflow** (regenerate one
[start, end] window with the rest held as fixed context — the
local-fix law as a shipped workflow), dialogue replacement
(video→audio inversion), and crash recovery (the assembled latent
is saved before decode; a decode-only workflow finishes a crashed
render). It also ships two trained **audio-only IC-LoRA adapters**
for LTX-2.3 (the in-context reference is audio alone; strength
~0.5, working band 0.3–0.75; a cross-modal cut that gives the
audio a direct path into the video stream, and an audio-only cut
that perturbs the video path least) with the data recipe and
training config published.

### Yvann nodes — read (yvann-ba/ComfyUI_Yvann-Nodes)

Audio-reactivity node pack (AnimateDiff/IPAdapter generation):
images→video and video→video driven by audio amplitude/frequency
analysis. Older stack than the H3/LTX lanes; banked as the
reference for audio-reactive non-singing layers.

### skillsdirectory listing — exists at the corrected URL

Round 3 tried a guessed slug and got a 404. The real listing,
`skillsdirectory.com/skills/emperiusm-comfyui-video-builder-agent-music-video`,
returns 200: a Claude skill driving ComfyUI Video Builder via MCP
with frame review and up to 3 rerolls. A wrapper around the same
workflow family; no unique craft identified beyond that.

## 2. User-sent posts never registered (the real missed list)

The Telegram inbox holds 338 distinct X post IDs; 332 are covered
by the registries or this repo. Six are not. Two of the six were
**used in production without ever being registered as research** —
the repo other agents read from has no trace of them, which is
the actual loss.

1. **@javierbits 2123163121087115711** (sent 2026-11-19, "here is
   faster better recognition i think") + the paired Hugging Face
   link, **Reson8/Rumble-2-Flash**: a 0.5B speech model matching
   NVIDIA's 30B on real call-centre audio (7.86% WER vs 7.78% on
   302 hours, 14 accents), >7,000× realtime in batches, Apache
   2.0. **What happened:** adopted — Rumble-2-Flash became the
   independent second ASR checkpoint (recorded in the daily notes
   2026-12-04 and MV-34's intake: 13/13 lines word-exact on the
   LAST SEAT master, caught an unscripted fragment, ~6× faster
   than the previous checker). Never registered in SOURCES, never
   written into the research synthesis.
2. **@n4ze3m 2121799813679419515 + 2121799819710910724** (sent
   2026-11-19, "use this as your narrator now… this is your
   redemption") — **tiny-voca**: a text-to-speech model trained
   without ever hearing a real human voice; 4.5M parameters, 18 MB,
   runs on CPU; code, weights, dataset and training recipe all
   open (github.com/n4ze3m/tiny-voca, huggingface.co/n4ze3m/
   tiny-voca, demo at tiny-voca.n4ze3m.com). **What happened:**
   used — THE RETELLING (delivered 2026-11-19) was narrated by
   tiny-voca. Never registered as a source; the model's existence
   and terms are recorded nowhere in the research repos.
3. **@xiaoying_eth 2122233774251618732 + 2122233776361410684**
   (sent 2026-11-17, "links in these posts") — see §3.
4. **@Adi_8xx 2124924879703298287** (sent 2026-11-24, "another
   one") — a "tung tung tung sahur" brainrot video. The account is
   banked and heavily studied (a full lilypad folder, five other
   posts registered), but this post was never studied or
   registered. It is a content post, not a tool post: the miss is
   one unstudied brainrot video from a known factory.

The other Telegram links check out: cantina.com (studied
2026-11-15), clippie.ai and vuela.ai fruit generators (studied
2026-11-18), EL4CTEO/blender-skills and Panniantong/Agent-Reach
(agent-reach eval exists), heygen-com/hyperframes (eval folder
exists). All present in the local record.

## 3. The @xiaoying_eth aggregation gap

The two posts in §2.3 are the second and third parts of a
three-post link-set thread. The set **was studied** — on
2026-11-17, in `research_notes/xiaoying-links-20261117/` (full
report + sources, retrieved via FxTwitter and GitHub) — but that
study was never aggregated into the master registry or this repo,
so it is invisible to the other agents. What it banked:

- **JuneYaooo/rea-video** (their top pick): agent-native video
  deconstruction — feed a video, get a VIDEO.md remake recipe.
  Directly the remake lane's analysis tool. Sibling **rea-toon**
  does the same for short drama (licence-flagged, noncommercial).
- **heygen-com/hyperframes**: agent-written HTML played directly
  as video (an eval was already running locally).
- **yihui-dev/awesome-opus5-5-videos**: 703 viral code-video
  prompts, mined as a prompt bank.
- **lemomo-ai/lemo-opuscar**: 99 STYLE.md code-film styles.
- **ahujasid/mcp-for-blender**: agent control of Blender (the
  Blender lane's MCP).
- **patch-gg/pixelfx**: 244 pixel effects + a Claude Code skill.
- **storytold/\*craft suite** (effectcraft and siblings): a Rust
  motion-graphics/VFX compositor family, one repo per craft.
- Banked as reference: remotion + remotion-dev/skills, GSAP,
  three.js, anthropics/skills.
- The thread's third link-set (from @gittrend0x, covered) and
  @shinshin86's avatar toolchain (mesh-avatar-studio, still2rig,
  live2d motions, aituber-onair) were in the same study.

Classification: studied locally, lost in aggregation — the same
failure mode as §2.1–2.2, one level up.

## 4. Cited-but-unbanked repos (triage)

From the 1,122-repo inventory, the MV-relevant names that no
registry covers, triaged briefly:

- **Already handled above:** rea-video, hyperframes, lemo-opuscar,
  pixelfx, storytold suite (§3); SingSync, AudioLoopHelper (§1).
- **Code-video lane (banked in the visual-forms research in
  substance):** remotion-dev/remotion + skills, greensock/GSAP,
  heygen-com/hyperframes — the code-rendered graphics family's
  engines; named here so the repo inventory is complete.
- **Small and specific:** c0ze/Lyrics-Video-Generator and
  junksidetm/lyric-motion-studio (lyric-video generators — the
  kinetic-typography lane); boson-ai/higgs-audio (open audio
  model); QwenLM/Qwen3-ASR (another ASR candidate, same family as
  the Rumble find); city96/ComfyUI-GGUF (the GGUF loader the local
  H3 lane depends on); wonderunit/storyboarder (storyboard tool).
- **Infrastructure, not sauce:** Comfy-Org/ComfyUI + Manager +
  frontend, comfyanonymous/ComfyUI, suno-ai/bark — known
  quantities, no study needed.

Everything else in the 472 uncovered X IDs and the wider repo
list is raw-capture neighbourhood, dependencies, or our own
distribution links — accounted for in the audit README, not
backlog.
