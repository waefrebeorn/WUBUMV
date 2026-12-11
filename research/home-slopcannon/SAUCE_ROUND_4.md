# Sauce round 4 — the kit's own code, the wiki, and the local-model deep end

Written 2026-12-11, closing the queue left by rounds 1–3 and the
link audit. Sources: the quickstart repo cloned in full (examples
and the skill's own scripts), the Director's Wiki (index + three
guides read in full), the official ComfyUI H3 prompt guide,
Darksidewalker's H3 usage guide (read in full, 721 lines), the
freakyjolly LTX-2.3 walkthrough, the OneShot MV and Lily Cut
READMEs, InfiniteYou and InstantCharacter READMEs, and the hosted
API / company-integration references (structure skimmed — they
describe the hosted service, which we do not use).

## 1. The kit ships its own code — and the code is the spec

The quickstart repo carries the skill's scripts (9,202 lines of
Node). Four of them matter more than any prose:

- **validate-timed-plan.mjs** — the plan validator, with hard
  constants: scene 5,000–15,000 ms; at most 512 scenes; at most 9
  cast; cast names at most 40 characters; a scene's beat text at
  most **2,800 characters** (the hosted app refuses longer, so the
  standalone copy does too); total beat text 120,000. It carries the
  exact silent-mouth regex and the visible-vocal regex (a vocal verb
  on a non-singer is an error class), the H3 dialogue tag shape
  `<d>[NAME]…</d>`, and a `--products` concept: places and props are
  declared separately from cast because "they have no mouth to keep
  closed". Our `tools/lint_cast.py` is adapted from this and from
  lint_cast.py.
- **take-sound-sync.mjs** — the take-audio stepping repair, as
  measured code: windowed cross-correlation against the song at
  8 kHz (1.0 s windows, 0.25 s hop, ±1.6 s search); a window counts
  at correlation ≥0.35 (delivered takes sit at 0.3–0.5 while
  aligned to the millisecond); offsets under **80 ms are left
  alone** (a healthy take reads 0 or about +21 ms); repairs cap at
  1,500 ms lag; trusted runs must cover ≥40% of the scene before
  anything changes; a repair that would create a visual
  discontinuity over 80 ms (two frames) is damage, not a fix. This
  is the audio-correlation twin of SingSync's ASR-word retime —
  two independent implementations of "measure the take, don't
  nudge the master".
- **prepare-scene-audio.mjs** — the hosted scene slice is mono
  24 kHz under a 786,432-byte cap (15 s = 720,044 bytes), source
  duration tolerance 250 ms.
- **run-sync-conformance.mjs** — they test the sync pipeline
  against a **synthetic fixture with known boundary frames**
  ([0, 151, 301, 452, 602, 753, 903] at 30 fps) before trusting it
  on real takes. A conformance harness, not a vibe: build a
  fixture with known offsets, prove the measurer finds them.

## 2. The Pyramids conversation — the glass bead game, live

The kit's examples include the full ChatGPT conversation that
produced the Pyramids plan. Beyond round 3's summary of the game,
the worked example adds: the **recast test** (Steve/Laura beat
Hank/Peggy because the new cast brings machinery the old one
couldn't — a canonical time machine, an alter ego who can appear
in reflections); the **apparition slot** (the original video's
inexplicable figure — John Mayer in the desert — stays
structurally intact and is translated, never replaced with a
logical character: Boomhauer, Waldo, or Stefan himself); the
**unglamorous modern self** (modern Peggy is just Peggy — same
glasses, same hair, work vest — and the recognition lands because
Hank sees the queen anyway); a **recurring bridge thread** (the
motorcycle ride carries the time travel, intercut with the
destination); and the **hallucination layer** (inside the
destination, mundane objects briefly become the ancient world's
versions — caps become headdresses, a taxidermy deer turns its
head).

## 3. Wiki guides read in full

- **Diagnosing A/V sync**: classify the error's shape before
  touching anything — fixed offset, growing drift, or a wrong
  performance — using clear events (a clap, a lip closure) at the
  start, middle and end **of the exported file**, not the preview.
  A global nudge applied to drift makes the start better and the
  end worse.
- **Staging dialogue for lip-sync**: one line per shot by default;
  the line's window runs first word to last; a working budget of
  about **40 words and 6 lines a minute, at least 35% of runtime
  silent**; never let a line describe what the picture shows;
  after each line, write that the speaker's lips close; show the
  speaker's moving mouth for about **half** the spoken seconds and
  give the rest to reactions and hands; a reply can play over the
  listener as an off-screen voice (an L-cut) with the listener's
  mouth closed; dialogue sits inside the tags, action and voice
  description outside, ordinary punctuation, no ellipses.
- **Character consistency**: keep a short identity record separate
  from scene variables; **write down the state changes the story
  permits in advance**, so review doesn't reject a correct
  progression or accept an unexplained transformation; review
  identity at the beginning, the most demanding movement, and the
  end; when a shot drifts, simplify the one variable most likely
  to expose it and change one factor at a time; judge neighbouring
  shots together early, under similar light, and test ambitious
  conditions deliberately later.

## 4. The official H3 prompt guide (docs.comfy.org)

- Prompt shape: `integrated_multimodal_description` with numbered
  `[Shot N]` blocks, then `overall_soundscape` (1–4 sentences) and
  `non_diegetic_music` (1–3 sentences, or N/A). Dialogue in `<d>`
  tags; on-screen text in double quotes, verbatim.
- `[Shot 1]` starts at 0.00 and takes no timestamp; later shots
  open with a **single cut time** ("At 00:03.500, the camera cuts
  to…"), never a range; cuts phrased as actions.
- **No negatives**: the base guider runs CFG 1 with no negative
  branch; ban lists add the concepts they name. State what appears.
- **Canvas is a behaviour setting, not just a size**: the audio
  latent follows clip length only while the video latent follows
  the canvas, so the same prompt and seed give different dialogue
  at different canvas sizes. Lock the canvas before tuning the
  prompt. Native canvas 1344×768 (0.98 MP); templates open at
  0.4 MP. In R2V a larger canvas also shrinks references less, so
  identity holds better. To keep a take that works, upscale the
  finished clip rather than re-rendering at a new canvas.
- **Reference sheets work in R2V if built right**: one image may
  hold multiple panels when the sheet gets its own `<Picture N>`,
  the panels are described, and shots point at a panel ("full
  front view of <Picture 2>"). This qualifies the wordbrew
  finding (retention binds to the subject, not the label) — labels
  plus panel-pointing is the supported way to use a sheet.
- Audio references carry retention markers: fully_copy /
  partially_copy / reference / weak_reference. Multi-speaker plus
  audio refs can misassign lines — tie lines to visible events,
  not timecodes.

## 5. Darksidewalker's H3 guide — the local deep end, measured

The most complete local-H3 document found (the author's own A/B
numbers throughout):

- **Files**: render with `pruned_int8_convrot` (21 GB; measured
  ~1% mean deviation from bf16 across the trunk, invisible in a
  render). Text encoder Qwen3-VL-32B as `int8_convrot` (27 GB,
  lives in system RAM). Video VAE: the standard
  `minimax_h3_video_vae_int8_convrot` — the SOL VAE family decodes
  faster but leaves faint seams on its 128-px grid on smooth skin
  (found 2026-12-07). **GGUF does not carry this architecture**
  (no place for the rotation contract or the protected structural
  tensors) — the guide's measured position, against the GGUF
  enthusiasm elsewhere in the record. Total install ~50 GB; keep
  100 GB free; 64 GB system RAM is the sane floor.
- **Sampler law**: `euler` + `simple`. The stock `res_multistep`
  default misbehaves on merged and turbo builds (its second-order
  history assumes a schedule the merge doesn't have) — a large
  share of "this turbo is bad" reports are solver-choice reports.
  Base: 30 steps, CFG 3. Turbo: 8 steps, CFG 1. Shifts video 12 /
  audio 3 unless the file ships its own pair. Most motion and
  prompt-following gains land by step 16; high-frequency detail
  keeps improving to ~50; **reference adherence needs steps** —
  reference tokens ride every step, so a 4-step run barely applies
  them. Under ~6 steps the voice degrades before the picture.
- **The floor**: below roughly 0.2 MP (never below a 240 px short
  edge) H3 stops being soft and starts falling apart — the VAE
  compresses 16× and the patch step 2×, so the model sees one
  token per 32 px; below the floor there isn't enough grid for
  attention to hold a scene.
- **Finishes, measured**: latent upscale ×2 adds detail 1.5–3.1×
  at kept 3.0–4.1; **Hi-Res Regenerate at start noise 0.6** adds
  detail 4.7–8.9× at kept 2.5–3.2 — it wins both numbers. The
  published 0.909 recipe is a reinterpretation tool, not an
  upscale (kept 6.7–9.3: it re-draws, and fills information gaps
  from the prompt — a ghost figure appeared inside a lightning
  flash). Never stack finishes. All finishes leave the audio
  bit-identical.
- **Continuity is a latent session, not a last frame**: each take
  leaves an immutable video+audio latent checkpoint; continuations
  generate from a pinned checkpoint with an overlap tail of
  5/22/39/56/73 frames (22 default — smaller overlap frees the
  change, larger locks harder); one contract per session (same
  family, build, LoRAs, shifts, canvas); an anti-burn LoRA at
  ~0.5 from the second clip on; generated bridges between pinned
  points run 12/29/46 frames. Review the audio seam, not just the
  picture.
- **Prompting**: 100–200 words doing five jobs beat 600 of prose;
  define each subject once by name in a labelled list, then use
  the name; one beat per clip; say **what must survive** from each
  attachment and what to drop — skipping that line is why
  references get "ignored"; a keyframe run must state the
  alignment out loud ("at 0.00 seconds, <Picture 1> is fully
  referenced") because the model does not infer first-frame from
  last-frame; quality words burn tokens and do nothing; if a
  reference does nothing, check the socket — conditioning that
  never reaches the sampler is silently ignored; a LoRA trained
  on a full build is silently skipped on a pruned base.
- **Prompt-writer tools** (his Prompt Forge): structure helpers
  that insert the skeleton and labels are the cheapest fix for the
  most common failure; but the LLM writer can echo an action into
  every shot, drop a subject definition, write more shots than
  the duration holds, or add music never asked for — read its
  draft like an engineer and cut invented detail.

## 6. LTX-2.3 (freakyjolly walkthrough, measured settings)

- IA2V defaults: 1280×720 (both dimensions divisible by 32),
  24/25 fps reads natural for speech, distilled LoRA 0.5,
  two-stage sampling (8 steps, then a 3-step upscale pass), image
  strength 0.7 then 1.0 across the passes, frame counts of 8k+1.
  Prompt enhance (Gemma) expands a short prompt — turn it off to
  use exact text. LTX takes a negative prompt (via NAG at CFG 1),
  unlike H3.
- The song template (LTX-2 A2V): maximum 1600×900 — over that,
  black video; audio at least 48 s; vocals separated automatically
  to drive the mouths, then mixed back; up to 48 s built from a
  first clip plus extension runs with crossfades.
- **ID-LoRA**: reference image + a short reference audio clip →
  new clips with that person's appearance and voice.
  **Dub-It IC-LoRA**: works on an existing video — new lip
  movements and audio matching target text while preserving the
  speaker's identity (a second local dubbing route beside LSDub
  and X-Dub).
- Fixes that match our own record: music too loud or unclear
  speech is the top sync killer — clean vocals, and slow speech
  syncs best; character drift usually means the prompt described
  a different scene than the image shows.

## 7. OneShot MV and Lily Cut — the local pipeline, shipped twice

Two independent open-source projects implement the whole home
cannon already; their designs corroborate each other:

- **Energy-shaped cutting** (OneShot): the song is tiered low /
  medium / high; quiet parts get long shots, verses a cut per bar,
  the chorus a new face on the beat.
- **Portrait vision check** (OneShot): every generated portrait is
  checked (one person, right gender, whole head in frame, no
  writing, nothing anachronistic, right outfit) and redone when
  wrong — the stills gate as an automated checklist.
- **Take check list** (OneShot): re-shoot missing, frozen or
  blown-out takes, dead mouths, drift to another person or place,
  bad framing, weak lip sync (scored with SyncNet).
- **Looks on the drop** (OneShot): a pose guide taken from the
  lead clip (IC-LoRA Union Control) lets a new look sing the same
  moment in the same pose; the edit cuts between looks on the
  beat with the faces in one spot.
- **Drum-driven cutaways** (OneShot): cutaway clips are driven by
  the drum stem with no vocal, so nobody starts singing; post FX
  (flash, zoom punch, glow, colour split) are driven by the drums
  per energy level and can be re-chosen without re-rendering.
  Exports an EDL and FCP XML beside the MP4.
- **Bar-aligned planning** (Lily Cut): clips of 2–5 bars; cuts
  inside a clip land on beats, events on bar lines; loudness per
  bar, drops and breakdowns detected; up to 6 band members, each
  with their own reference and instrument; the prompt states who
  sings and when, from the vocal stem, and outside the vocals the
  mouth stays closed.
- **Native Audio Lock** (Lily Cut's core node, from
  Shrek3OnVH5's workflow repo): a ComfyUI node that locks the song
  into the H3 audio latent — the named mechanism behind the
  "native audio lock" the pastes described.
- **Queue that survives** (Lily Cut): the render queue resumes
  from the unfinished clip after power loss or restart; several
  takes per clip selectable by thumbnails, with a second take
  usable as a double-exposure insert; stitching places clips on
  the timeline by frames and keeps the original song in full.
- **Provenance** (Lily Cut): optional invisible watermark (Meta
  VideoSeal, 256 bits, survives re-compression) plus MP4 metadata
  credit — a shipped answer to "how does anyone know this was
  AI-made and by what".

## 8. Identity adapters — the numbers

- **InfiniteYou** (ByteDance, FLUX): bf16 peak ~43 GB VRAM; CPU
  offload ~30 GB; 8-bit ~24 GB; both ~16 GB. Two variants:
  aes_stage2 (default, better text alignment) and sim_stage1
  (higher identity similarity). Tuning: raise
  infusenet_guidance_start slightly (0.1) first, then lower
  infusenet_conditioning_scale (0.9). Guidance 3.5, 30 steps.
- **InstantCharacter** (Tencent Hunyuan, FLUX): 28 steps, guidance
  3.5; an offload build runs under 22 GB VRAM.

## 9. What this round changed

- Playbook §5.16 gained the local file/sampler canon (Darksidewalker),
  the latent-session continuity law, the R2V sheet rule, the LTX
  ID-LoRA/Dub-It routes, and the Lily Cut / OneShot shipped-pipeline
  notes; §6 gained the H3 prompt structure and the dialogue-staging
  budget; §8 gained the sync error-shape diagnosis, the take-sound
  repair thresholds, the conformance-fixture rule, and the
  permitted-state-changes rule.
- `tools/lint_cast.py` built and tested (catches cast leaks,
  unrecognised mouth forms, and vocal verbs on non-singers; clean
  plan exits 0).
- `HOME_CANNON_BLUEPRINT.md` written: the whole local pipeline as
  one document, phase by phase, with the tool named for each phase.
- The six unregistered user-sent posts are now registered
  (SOURCES #659–664) and the xiaoying study is aggregated into
  this repo.
