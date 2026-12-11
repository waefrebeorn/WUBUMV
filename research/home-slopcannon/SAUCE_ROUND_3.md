# Sauce round 3 — everything tracked down

Written 2026-12-11 on the user's order ("find more missed sauce, I
want EVERYTHING TRACKED DOWN"). Method: every source named anywhere
in the four pastes, the quickstart kit, or the first two study rounds
was chased to its primary text. The full accounting is in
TRACKING_LEDGER.md, including the handful that are gone or blocked —
those are marked, with the routes tried, not silently dropped.

## 1. The skill's own reference files (the deepest vein)

**direction.md** — the Cannon's directing law, denser than the skill
that points to it:

- **Prose order beats timestamps.** The model follows the order of the
  shot prose over the onset time: a shot written "the whale breaches,
  then LEAD sings" with the line at 0.3 s plays the line *over* the
  whale and the mouth over silence. Entrances, reveals, set pieces,
  time-lapses and pull-backs go before the first word or after the
  last, or get their own stated time inside the scene. Time an event;
  never stack it on a line.
- **The mouth follows the loudest thing in the window.** The model
  lip-syncs to the whole scene chunk, including sound it generates
  for described events: a splash mixed louder than the line drove the
  mouth from the splash; a phone bursting out of a lake (a *described*
  event, behind a singer in close-up) replaced two words of the line.
  Loud described action stays out of performance windows too.
- **Delivery words still the mouth.** "Whisper", "mumble" and
  "hushed" ask for a nearly still mouth, which reads as broken
  lip-sync. Ask for clear, articulated delivery.
- **Readable sync has a shape:** one or two singers, medium close-up
  or closer, facing camera. Wide group shots (four or more small
  faces) cannot produce readable mouth sync.
- **Plates need range.** A reference picture sets how a character is
  framed: upload wide, three-quarter, side-profile and *action-ready*
  plates (mid-stride, turning, reaching). A centered passport
  headshot locks the model into centered talking heads. Name the
  angle in the shot.
- **Cut away for 40–50% of the film** — locations, props, hands,
  crowd, cameos, the singer in silhouette or from behind. Reaction
  scenes (a crowd roars, a character laughs) are written as physical
  action, never with a sing/rap/whisper verb.
- **Never more than two consecutive centered medium close-ups.**
  Rotate shot size and angle scene to scene.
- **Bridge every cut with the action:** end a shot on an explicit
  action-out, open the next on the matching action-in, keep the
  direction of travel, repeat one prop, light or pose as the anchor.
  Escalate *one* visual idea across the whole video instead of
  restarting spectacle every scene.
- **Review order for takes:** (1) correct singer and line timing,
  judged on frames across the whole window, not one still;
  (2) identity and anatomy; (3) story beat and emotional performance;
  (4) continuity into adjacent scenes; (5) camera polish and
  background. "Do not approve a beautiful take with the wrong
  vocalist."
- Ensembles without a reference get **variation rules** in the prose,
  or the provider clones the lead. For robots, animals and masks,
  name the exact visible mechanism that articulates. Never ask a
  scene to infer a lyric handoff across its boundary.

**timed-plan.md** — the plan format's hard numbers and two rules that
transfer directly:

- The silent-mouth rule only counts in a closed set of forms:
  "mouth remains closed", "mouths stay closed", "closed-mouth",
  "remains silent", "stays vocally silent". "With mouth closed" is
  not recognized. (Our own §6 already knew closed forms exist; now we
  have their exact set.)
- **Two independent sync checks, never conflated:** mouth sync (a
  generation-quality check — does the named singer follow the local
  timestamps?) and soundtrack sync (an export-quality check — is the
  master unshifted at PTS 0 with padding trimmed?). Passing one
  proves nothing about the other.
- Whole-second provider durations are never written back into the
  plan; padding is trimmed at assembly; millisecond boundaries
  quantize **once** onto the global output frame grid, never rounded
  per scene. (Locke-Werks' planner states the same law from the
  other side: shot lengths are differences between cumulative frame
  positions, and the planner *refuses* a plan whose shot frames do
  not sum exactly to the track length.)
- Every scene carries one continuity anchor in and one out.

**assembly.md / spend-and-safety.md / agent-cli.md** — mostly hosted
mechanics. What transfers: the story-check failure taxonomy a take
is judged by — **event** (the main event not seen whole), **identity**
(a character turns into another, or an unnamed one takes part),
**location**, **prop**, **state** — with the check returning the
take's main event in one line. The end-card discipline: exact frame
size, never scaled, ~300 ms fade. And the delivery rule that mirrors
our own law 9: report quoted exposure and settled spend as separate
numbers; missing settlement evidence is "unavailable", not zero.

## 2. The glass bead game — the remake lane's concept method

From the quickstart kit (docs/glass-bead-game.md), the method its
author uses to invent the S-tier remakes:

- **Don't swap characters; translate the whole world.** Map one work
  onto another so the *relationships* survive, not just the faces.
  Three levels: weak (character X sings song Y), good (one real
  counterpart found), the game (every role, place and symbol has a
  counterpart, and unplanned parallels keep appearing while you
  make it).
- **The test:** after the first obvious joke, find **five more
  connections you didn't plan**. If they come easily the idea is
  strong; if the first joke is all there is, it's weak however funny
  it is.
- **Map jobs, not scenes** — who does the same job in each story (the
  lead, the tempter, the one left behind). Commit all the way: a
  half-mapped idea reads as random. A real feeling sits under the
  joke (lost love, obsession, loyalty) — find it and say it.
- **Limits are moves.** What you can't show is a prompt to find a
  better counterpart, not a reason to drop the idea — the substitute
  that connects to *more* things is "a better bead" (their example:
  a real American pyramid replacing both the Egyptian and the Vegas
  one at once).
- **Save the obvious joke.** A catchphrase is used once, at the very
  end. Anywhere else it turns the piece into ordinary parody.
- **Three collisions:** story × picture × sound, all at once. And
  the song stays the boss — a chorus that returns three times needs
  something that returns three times.
- **Tone: dead serious, nobody winks.** The song is performed
  sincerely, the camera treats the absurd thing as normal, no
  punchline inserts. The comedy is the collision.
- The planning document it produces: logline, casting table, look,
  repeating motifs, story in acts, song-section→scene map, references
  needed, avoid-list — and no lyrics reproduced. Per the kit's
  AGENTS.md, that document is a *starting point, not a plan*: its
  timings are guesses, and everything is re-timed against the real
  audio before references are made.

The kit's house rules also state the storyboard's exact shape — a
table with, per scene: time range, lyric, who is on screen, action,
camera (shot size, angle, move), location, references attached,
estimated cost — signed off before anything is quoted. And two
named take defects to add to the opening/ending checks: **stray
empty-plate flashes in the opening frames** and **grey-studio
dissolves in the ending frames**.

## 3. lint_cast.py — the leak check, exactly

The kit's 115-line checker, read in full. Three checks: (1) ERROR —
a cast token *or its plain first name* appears in a scene's text
whose cast list doesn't include them; (2) ERROR — a scene has no
CAST LIMIT line, or its CAST LIMIT omits a cast member; (3) WARN —
the creative bible names a character at all. Plain names shared by
two characters are excluded from name checking (they can't be
checked safely). Its docstring names the cost: Teen Spirit scenes
7, 17, 21, 30, 34 and Roger scene 3 — at least six scenes across
two videos bought knockoffs from leaks. The pattern is small enough
to rebuild against our own plan format; noted as a buildable tool
for the workstation lane.

## 4. The H3 Toolkit (wordbrew) — measured local-H3 law

The most measurement-dense local source found:

- **Reference budget.** A reference image costs a fixed number of
  tokens (one latent frame's worth) while the target grows with
  duration, so a reference's share collapses as the clip lengthens:
  three references hold 19.4% of a 39-frame render and 3.2% of a
  294-frame one. Past some point the source's appearance wins over
  the reference. Short scenes are not just cheaper — they are how
  references keep their grip.
- **Three character references held motion in testing; a fourth
  broke it.** A measured ceiling for moving shots on H3 ref2va.
- **Naming a failure produces it.** "No cuts, no camera movement"
  cut twice; the same setup without those words was clean at two
  seeds. Negative instructions are not neutral on this model.
- **Retention binds to the subject, never to the picture label** —
  naming "<Picture N>" as the thing to retain makes the model render
  the anchor as a shot.
- **Chain links are independent**: relative wording ("continuing the
  same shot") has nothing to resolve against and re-invents the
  scene. One soundtrack for the whole take, sliced per link —
  per-link audio restarts the music; the same slice pinned into
  every link loops it.
- **Two clocks.** Video VAE takes 17n+5 frames; the audio latent runs
  at 40 Hz; both come out exact only when the frame count is also
  divisible by 3 — legal lengths 39, 90, 141, 192, 243, 294, 345,
  396 frames. Off-grid lengths round, and the error accumulates
  across a chain.
- **Mask craft:** hue survives denoising better than structure (a
  masked region can return in the original's colour whatever the
  prompt says; paint the forget-mask white to start from noise);
  temporal medians delete moving hands — stabilize masks with
  time-axis morphology; conform by cropping, not resampling, and
  never pad (the model paints into the bars).
- **The subject-crop detailer:** cut the face region out of a wide
  frame, render the crop at the whole frame's token budget, paste
  back — the local form of the face-detailer pass.
- **Refinement passes need a low sigma shift:** at the generation
  default (shift 12) even denoise 0.10 discards 40% of the source;
  at shift 3 the same denoise keeps 74%.
- **Latent bracket / insert:** hold a clip's opening and ending and
  regenerate the middle ("the model gets a destination, not just a
  past"); insert frames step by 17 (one VAE chunk), latent steps at
  offsets 0, 1, 5, 9, 13 per chunk.
- Canvas cost is area: tokens = (w/32)·(h/32) per latent frame,
  attention ~ the square of the sequence, aspect nearly free; H3's
  canvas cap is ~1.03 MP.

**Official ComfyUI H3 guide** corroborates and adds: trained range
~124–362 frames (5–15 s); durations round *up* to the next 17k+5;
**4-step turbo can barely apply references** (reference tokens ride
every step) — reference shots want turbo off or ~25 steps; distilled
schedules smooth skin/fabric/hair detail; **audio converges later
than video — speech needs 12+ steps, at 8 steps audio is the weak
link**; chaining compounds errors and faces lose texture first
(anti-burn LoRA ~0.5 on later clips; cut before burn shows); refine
at denoise 0.1–0.5 keeps composition, and decoding the first pass's
audio before refine keeps that audio exact; above 768×1344 you pay
more for no added detail — 2K is a separate upscale pass.

**A rights flag, stated plainly because it is rights-and-money:**
MiniMax's terms, as the ComfyUI docs summarize them, make *local*
H3 output used commercially in the US/EU/UK/Korea require a
commercial license (sold via Comfy, from $5,000/month) unless the
community-license conditions apply (outside those territories,
under $20M revenue, with a "Powered by MiniMax H3" credit). Hosted
generations include commercial rights. This is recorded as a fact
to check before any commercial use of the local H3 lane — not acted
on here.

## 5. LSDub — warp, don't regenerate (tracked down properly)

The paste's repo attribution was wrong (the cited owner 404s). The
real project: **HumanjavaEnterprises/comfyui-lsdub**, by @vveerrgg,
sites at lsdub.sndbnch.app / lsdub.vidbnch.app, Apache-2.0, open
weights only.

- It fixes lip sync by **harvesting the singer's own mouth** —
  teeth, lips, tongue lifted from the take's best frames into a
  canonical dental-arch atlas, then warped to the vocal frame by
  frame. No new face, no face swap, the rest of the frame untouched.
- **Face-size gating:** faces ≥240 px get the full treatment;
  120–240 px are cropped, upscaled, warped, scaled back; wide shots
  are flagged for a recut rather than faked.
- **Verify metrics (per shot):** sung onsets met by a mouth rise;
  p/b/m closures met by shut lips; stray shuts counted; vowel
  opening compared against the take's own; mouth-rise lateness per
  syllable (median and p90). An independent lip-sync model read
  offset 0 frames on every test song. Measured sync 0.81–0.93 on
  their demo; one continuity fix took a cut from 0.14 to 0.97.
- The vocal-driven mouth: each syllable gets its own opening, held
  to the next; lips shut only on the lyric's p/b/m, timed off the
  vocal and pressed to contact; a closure-lead option shuts the lips
  *just before* the consonant so the preceding vowel stays open.
- Alignment is a pinned phone recognizer (CTC wav2vec2-espeak);
  the repair pass is deterministic per release, and the changelog
  says so when it changes.

## 6. The local pipeline repos — what each one teaches

- **Lily Cut (Ckuf111/LilyCut, MIT)** — found after the paste named
  it without a link. Bar-aligned planner + render queue for local
  H3: clips of 2–5 bars snapped to legal H3 lengths; **55 shot
  templates**; cuts inside a clip land on beats, drops and
  breakdowns on bar lines; bands up to six members, each with a
  character ref *holding their instrument*; a vocal stem gives
  per-beat vocal activity, so the prompt states who sings in which
  seconds. Author's reliability ranking: bass shots most reliable,
  drums less so, lip sync best in close-ups. It patches an exported
  API workflow per clip (prompt, refs, audio trim, duration, seed,
  output name), queues it, survives crashes, takes several takes
  per clip, and stitches frame-accurately onto the full song.
- **OneShot MV (VisualFrisson/ComfyUI-OneShotMV, MIT)** — the
  paste's "bradsec" attribution was wrong for this too. Song + one
  line about its world → invented cast (Krea 2 portraits), cutting
  by energy (long shots in quiet parts, a cut every bar in verses,
  a new face on the beat in the chorus), a vision check that redoes
  wrong portraits (extra people, writing, wrong-period objects),
  LTX-2.3 singing the isolated vocal, and a take check that
  re-shoots frozen or drifting takes and weak sync scored with
  SyncNet. Hardware honesty from its coverage: built on a 96 GB
  card, ~70 minutes for 32 s of video; a 24 GB set exists and is
  slower.
- **Locke-Werks/comfyui-musicvideo** — beat-cut planner on stock
  numpy/scipy. The **lock score**: onset strength on the grid over
  onset strength overall — 1.0 is chance, 2–4 is a real lock, below
  ~1.6 the grid is not locked and cuts will look arbitrary. The
  score measures where the transients are, not where beat 1 is, so
  it can prefer the wrong answer: **downbeat phase is settled by
  ear**, with phase-variant click tracks (music at −6 dB, clicks on
  beats, higher clicks on bar lines), in one sitting. Two different
  knobs for two different faults: `downbeat_offset` rotates beats
  within the bar; `phase_offset_beats` slides the whole grid,
  fractions allowed (funk grids often lock half a beat early onto
  the offbeat hats). And the QC line worth stealing whole: **check
  the last frame of a shot, never the first** — in image-to-video
  the first frame is baked in from the start frame and guaranteed
  to look right; an over-long request returns a valid file of mud
  or black.
- **horvay/musicerer** — the critic loop, with numbers: stills
  first, scene by scene in order; a critic approves stills at 9+/10
  and videos at 8+/10 (five extracted frames); after 30 attempts
  the best attempt is selected and the production moves on. A
  polish-editor pass per clip (crop/reframe/zoom/retime/grade)
  replaces the clip only when the edit improves it. Remaster before
  captions; captions last; delivery at −14 LUFS, −1.5 dBTP. Prompt
  rule: if the model keeps adding an unwanted object, **stop naming
  it and describe the desired visible replacement in that layer**.
  Stills carry the layered description; video prompts are one
  flowing present-tense paragraph about motion only.
- **VidBoard (LyAhn)** — start/end frame pairs as the deliverable;
  the end frame is generated from the start frame (img2img) for
  continuity, with the tension stated plainly: pairs must be
  continuous but not so similar the video model has nothing to
  interpolate. FLUX.2 Klein 4B FP8 (~10–11 GB) does the frames;
  a local LLM builds the Visual Bible from artist research.
- **venetanji/creative-skills** — one sharp trap: **passing a raw
  character sheet as the first frame bakes the sheet's
  neutral-backdrop lighting into every scene.** Their fix is
  shot-specific anchors — the character generated *in* the scene's
  setting. Plus a multi-guide resolver (a YAML guides list becomes
  frame-indexed guide chains; `continue_from_prev` feeds the
  previous shot's tail frames as a multi-frame guide) and an
  overnight runner with a per-boundary stitch-similarity report.
- **GeekatplayStudio/ComfyUI-Music-to-Video** — the three-part
  modular shape (song→timeline; storyboard cards, including
  turnaround reference sheets; cards→video), resumable batches
  that skip completed clips, and the backend contrast worth
  remembering: H3 is guidance-free — **no negative prompt exists**
  on that backend, so all H3 prompt craft is positive description.
- **lazniak/comfyui-music2video** — per-shot data travels as lists
  **aligned by position, never by the numbers the LLM echoes back**
  (if the model renumbers the shots, log it and use answer order);
  clip filename prefixes encode project/version/shot so clips
  rendered anywhere land in the run's folder in shot order.
- **ddeeezzz/music_video_pipeline** — pipeline doctrine in four
  lines: structure first (a reliable timeline before any visuals),
  beat-driven (every key cut constrained by an audio timestamp),
  loose coupling (modules exchange standardized JSON only),
  resumable state (the whole chain's state in SQLite, breakpoint
  resume and targeted retry).
- **igorls/comfyui-h3-editor** — a full timeline editor inside
  ComfyUI for local H3: cast catalog (up to 8 refs + a voice per
  member, `@Name` linking), motion transfer up to 30 s (swap a
  performer, move a performance into a new scene, drive pose
  choreography), draft→finish, automatic checks for jump cuts and
  drift, and an agent-ready HTTP API with its own skill. GGUF
  weights bring it into 16–24 GB cards.
- **DarkNoah/comfyui-x-dub** — single-person audio-driven visual
  dubbing on Wan 2.2 (upstream KlingAIResearch/X-Dub): ~21 GB VRAM,
  25 fps out, overlapping 77-frame clips with 5-frame motion
  overlap. Its documented trap: an image batch carries no frame
  rate, so a downstream node can silently fall back to 8 fps and a
  40-second clip plays for 126 seconds.
- **Tap-to-Screen (Civitai 3011810)** — the manual-timeline H3
  workflow: tap C for cuts and S for singing spans while listening;
  up to 64 scenes; H3 sings only inside marked spans; per-scene
  cache (change one scene, only it re-renders); draft→refine with
  measured settings (2D latent upscaler, shift-6 grid, strength
  0.7, 2 steps, global-coordinate tiles, overlap 128 — 384 measured
  identical and 1.2× slower); **tile seams are drawn on the
  timeline so you can keep a face out of the seam band**; ~4 min
  draft + ~5 min refine per 10-second scene on a 16 GB card.
- **music-generation-mcp (PyPI)** — local songs as an MCP tool:
  ACE-Step 1.5 in ComfyUI core generates vocal tracks with bpm,
  key and language declared at generation, so cuts pin to downbeats
  *by construction* instead of by detection; `extend_track` repaints
  a new section with the old one in view and splices the kept
  stretch back exactly; approved takes are published under a stable
  `FINAL_` name that deletion tools refuse to remove. Working
  notes worth keeping: hunt directions at 20–30 s, commit to full
  length once; one take is never enough; judge by ear.
- **Character Lab (character.slop.cc)** — the character-packaging
  format: each published character carries a `sheet.md` (the
  character sheet as Markdown), a `wiki.md`, a JSON snapshot, a
  per-character portable SKILL.md, and a searchable reference
  gallery, all version-pinned; a `build_prompt` tool composes the
  canonical identity with scene direction while keeping creator
  data separate from operator instructions. A concrete model for
  packaging our own recurring cast.
- **The Director's Wiki (slop.cc/wiki)** — 154 guides, 411 terms,
  now index-mapped in the ledger. The twelve that matter most to
  this house are queued by name (Character Consistency, AI Video
  Prompting, Camera Movement Prompts, Continuity Editing, Caption
  Styles, Lyric Video, Phonemes and Visemes, Diagnosing A/V Sync,
  Face Swap, Voice Conversion, Staging Dialogue for Lip-Sync,
  Music Video). Two of its framings corroborate our record from the
  craft side: sync problems split into fixed offset vs growing
  drift vs wrong mouth performance — three different faults with
  three different fixes — and lip-sync staging wants one line per
  shot, speakers at medium close-up facing camera, closed mouths
  and quiet windows.

## 6b. Correction (same day, from the all-links audit)

The tracking ledger originally marked the Ironic and SexyBack
case-study posts GONE and SingSync / AudioLoopHelper NOT LOCATED.
The follow-up audit (research/link-audit-20261211/) found all four:
the case studies are X Articles whose full text rides inside the
FxTwitter status response, at the post IDs given in LINKS.md — the
IDs tried in this round were never the case-study posts — and
SingSync / AudioLoopHelper live under the owners LINKS.md had
recorded (SasanSeyedi, fblissjr), not the "bradsec" attribution in
Paste 01. Their substance is written up in the audit's
MISSED_SAUCE.md §1 and folded into the playbook (lead-only stem,
depth staging against grey refs, per-take measured retime,
AudioLoopHelper). The ledger rows are corrected in place.

## 7. What changed in the playbook because of this round

- §3: the beat-grid lock score and ear-settled downbeat phase.
- §4: the glass bead game as the remake lane's concept method; the
  storyboard table's exact columns; a brought-in brief is a starting
  point whose timings are always re-measured.
- §5.3/§5.18: plates need range (action-ready refs; name the angle
  in the shot); the raw-sheet first-frame trap; the reference budget
  (share collapses with clip length; ≤3 character refs for motion
  on local H3).
- §5.16: LSDub added as the local lip-sync finishing route, with
  its face-size gating and verify metrics.
- §6: prose order beats timestamps; loud described action steals
  the mouth; delivery words still the mouth; the exact recognized
  silent-mouth forms; reaction scenes as physical action.
- §8: the five-step review order; the story-check taxonomy
  (event/identity/location/prop/state); the last-frame check;
  opening plate-flash and ending grey-dissolve checks.
