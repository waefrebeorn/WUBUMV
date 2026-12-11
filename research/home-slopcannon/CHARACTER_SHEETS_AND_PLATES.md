# Character sheets, plates, and placement — the deep-research round

Written 2026-12-11, on the user's order, using the house method: the
**lilypad** study pattern (land on a source, extract what it actually
teaches, hop to the next) expanded by the **Kevin Bacon** rule (from
each seed, follow its connections outward — authors, linked repos,
cited tools — one ring at a time, and queue the next ring instead of
losing it).

**Hop map for this round.** Ring 0 (seeds): the four pastes in this
folder. Ring 1: the AirBuddDwyer quickstart docs in full and the
official SlopCannon skill (DEEP_STUDY.md). Ring 2 (this file): the
sources those point at and the ones the open web adds — the H3 Image
Character Sheet Builder (Civitai), Consistent Character Creator 3.8
(Qwen-Image-Edit), the ComfyUI character-generation and face-ID
skills, the iimagined consistent-character build sheet, a 2026
identity-preservation production guide, the traditional model-sheet
craft literature (Ducklygen's AI turnaround walkthrough, Island
Class, the model-sheet guides), triXope Film Auteur Studio,
Framewright, and the ComfyUI storyboard-to-video template. Ring 3 is
queued at the end.

**The user's directive that frames this round (2026-12-11):**
remaking famous videos with recognizable casts is a wanted lane —
it is the Cannon's top tier and he wants it here. And his criticism,
recorded plainly: WuBu leans too heavily into likeness rejection.
The refusal record in this project's playbook (MV-34's photoreal
stills refused 6-for-6, and the rest) is a property of the *hosted*
generator's filters. Local open-weights models have no provider
moderation layer: on the local stack, likeness work fails as quality
problems to fix, not as refusals. The workflow answer is routing —
likeness-heavy work goes to local models (see §5 of this study). His
own standing lines stay his: the recent-death rule and the
child-figure policy are unchanged; what changed is the posture and
the route.

## 0. The mechanised workflow (2026-12-11, SAUCE_ROUND_7)

The official ComfyUI template "Generate Multiple Angles with 3D
Camera Node" mechanises this chapter: Qwen-Image-Edit-2511
(int8_convrot) + fal's Multiple-Angles LoRA, with a Compose
Camera Angle Prompt node whose 3D viewport writes the exact
angle phrase (8 horizontals × 4 elevations × 3 shot sizes;
horizontal 0–360°, vertical −30–60°). Your image sits on the
cube's front face, which kills the mirror trap. Turbo (4 steps,
CFG 1, Lightning) for drafts; 40 steps CFG 4 for keepers. The
craft rules below still govern what a good set looks like — the
template is how you produce it without hand-typed angle prose.

## 1. The turnaround sheet — craft rules (traditional, confirmed for AI)

A turnaround is the same character, same pose, same size, from
standardized angles, lined up on shared guides. The craft literature
and the AI walkthroughs agree on the working rules:

- **The view set.** Three views (front, side, back) is the minimum;
  four adds a three-quarter; the full five-view spin is front,
  three-quarter front (45°), side profile (90°), three-quarter back
  (135°), back. Two to five views is the practical range; more views
  make the rotation smoother.
- **Lock the front view first.** Everything starts from one front
  view that is already canon: neutral standing pose, arms slightly
  away from the body (A-pose/T-pose for 3D use), nothing held. Every
  prop has to be drawn again from every side, and props are where
  views stop agreeing — a hero prop gets its own ref anyway (playbook
  §5.15).
- **One view per run, from the locked reference, accumulating.**
  Asking for all angles in one picture returns them at mismatched
  sizes. The working order: front → three-quarter (given the front)
  → side (given front + three-quarter) → back (given all three).
  Each new angle sees the ones already agreed.
- **Literal camera language per angle.** Front: facing camera
  directly, both eyes visible, body symmetrical. Three-quarter: body
  turned 45°, far eye partly hidden, near arm in front. Side: strict
  profile, one eye visible. Back: seen from directly behind, no eyes,
  no face features visible.
- **Guides carry the proportions.** A thin ground line in every view;
  feet on it; the top of the head reaches the same height in all
  views. Guide lines at head top, eye line, chin, shoulders, chest,
  waist, hips, knees, ground, carried across every view. The camera
  is flat/orthographic — perspective is a defect in a turnaround.
- **The mirror trap.** A one-sided detail (a badge on the character's
  left) stays on the character's *own* left in the back view; naive
  flipping puts it on the wrong side. Check swapped details view by
  view.
- **The full model-sheet package** around the turnaround:
  construction/proportions (a chosen head count with landmarks),
  an expression sheet, a poses/actions sheet, and details/notes
  (props, colour codes, standing reminders). The turnaround is the
  core; the rest is what a long production actually reaches for.

## 2. Turnaround tooling — the local workflows

- **H3 Image Character Sheet Builder (Civitai, ComfyUI, local).**
  One reference in, the whole sheet out **in a single render**: top
  row full-body front, left profile, right profile, back, plus an
  optional three-quarter; bottom row face close-ups front, left
  profile, right profile, smiling. Because every view comes from the
  same render, markings, hair, clothing, and proportions are the same
  across views by construction — the single-render answer to the
  one-view-per-run size problem. Style follows the reference (photo
  stays photo, anime stays anime). Character notes cover what the
  picture cannot show (the back of a costume).
- **Consistent Character Creator 3.8 (Qwen-Image-Edit-2511, open
  weights, GGUF builds for modest VRAM).** A modular one-canvas pack:
  turnaround group, close-up group (frontal neutral — locks skin
  tone and micro-detail), profile, back, T-pose, scene variants,
  try-on/pose paths, and a **dataset export** — one photo in, a full
  character pack out, all local.
- **ComfyUI's official character-turnaround template** exists but runs
  on a hosted partner model (Nano Banana Pro), so the hosted filter
  applies — noted as the pattern (headshot row + full-body row +
  stitch), not the route. The local routes are the two above plus
  FLUX Kontext / Qwen-Image-Edit one-view-per-run accumulation.
- **Pixal3D (ComfyUI, Tencent ARC).** A turnaround sheet (front,
  side, back on one image) feeds its multi-view pipeline to produce a
  PBR 3D model whose front matches the input 1:1 — the sheet as a 3D
  previs/blocking source. Relevant here because this project's
  Blender work can block scenes against a real model of the cast.

## 3. The identity ladder — holding a likeness on local models

Every consistent-character workflow has the same two halves (the
iimagined build sheet states it cleanly): **an identity source that
conditions every generation, and a face-detailer pass that
re-renders small faces with that same identity.** The sources, in
the order the 2026 guides rank them:

- **Zero-shot adapters (no training).** InfiniteYou — highest
  identity match, ~24 GB. FLUX.2 native multi-reference — up to 10
  reference images, strong identity preservation. FLUX Kontext —
  context-aware editing, holds consistency across iterative edits
  (the natural engine for one-view-per-run turnarounds and for
  state-change refs). InstantCharacter (FLUX.1-dev) — the 2026
  production guide's top no-training pick. PuLID — face-locking on
  FLUX/SDXL; on stylized work it can look pasted on (mitigations:
  start inserting the ID at timestep 0–1, stack with a LoRA at
  strength ≤0.6). InstantID (SDXL only) and IP-Adapter FaceID —
  the proven lower-VRAM pair (working anchors: IP-Adapter weight
  0.6–0.8; with InstantID keep CFG at 4–5 to avoid burning, inject
  ~35% noise into the negative). ReActor — fastest, a face swap,
  lowest quality; a repair tool, not an identity source.
- **The character LoRA is the gold standard for a recurring cast.**
  Train on the approved angle set — the build sheet's key line: a
  set of approved angle views *doubles as a character sheet and a
  LoRA dataset*. Working numbers from the 2026 guide: ~30 images,
  1,500–3,000 steps, rank 16–32 on FLUX.1-dev; Z-Image Turbo trains
  usable character LoRAs from as few as 6–15 images. A LoRA plus a
  light adapter stack (LoRA + PuLID + pose control) measured as the
  strongest production combination.
- **Licensing footnote from the build sheet:** InsightFace-based
  face models (InstantID, FaceID, PuLID's face encoder) are
  research-only licensed. Fine for this house's own productions;
  noted so nobody builds a commercial product on them unknowing.

## 4. Storyboard plates — creation and placement

- **The two-pass pattern (ComfyUI's storyboard-to-video template):**
  pass one generates the storyboard — one panel per shot from an
  image model, shot descriptions written against the panels, panels
  stitched into a sheet; pass two feeds the finished board to the
  video model as its visual contract. The board is an artifact the
  director approves before any video compute is spent — the same
  storyboard-first law, mechanized.
- **triXope Film Auteur Studio (ComfyUI node pack, local)** runs the
  whole chain in one node: screenplay → cast/prop/location reference
  generation → storyboard keyframe per shot → a 3D blocking bin per
  shot (camera framing + a short camera/actor move) → H3 render with
  an editable timeline. Notable for this house: it implements the
  bible rule *in code* — the shared shot prompt gets only its look,
  and cast wording goes only on shots that name a character, so the
  style text cannot add people to an empty shot.
- **Framewright (local-first storyboard studio, Windows)** freezes
  each shot's intent — camera language, approved references, spatial
  notes, locked rules — into a reviewable *generation packet* per
  shot, with approved first and last frames sitting under the shot
  and a version stack beside it. The packet idea transfers even
  where the tool does not: one frozen packet per scene is what our
  per-line visual sheets already approximate.
- **Shot-continuity discipline from the storyboarding guides:**
  storyboard frames are built with the same prompt structure as the
  final shots (lens/camera, lighting schema, subject staging,
  environmental depth), and blocking is pinned with pose/depth
  control (OpenPose / depth ControlNet from a floor plan) so framing
  and character placement agree across every panel — the board and
  the film are the same composition at two fidelities.
- **Plate placement rules (from the Cannon's record, DEEP_STUDY §4):**
  plates are people-free; a plate must visibly contain every set
  piece the scene names; vehicle interiors get dedicated interior
  plates; the per-scene reference subset is chosen from the bank per
  scene and **the per-scene ref table is printed before the first
  fire**; scene ref counts are capped (theirs: 9, all kinds counted).

## 5. Agentic usage — how an agent runs all of this

The pattern that repeats across the hosted skill, triXope,
Framewright, VidBoard, and the Batch-2 orchestration repos:

1. The agent builds the bank first: canon front view → turnaround
   (sliced into per-view refs) → face close-ups → location plates →
   prop refs, each named and kinded (character / location / product).
2. The agent writes the timed plan and the storyboard; a human (or
   the standing rules) approves the board before generation.
3. Per scene, the agent attaches the scene's ref subset from the
   table — never the whole bank — and writes the scene's locks
   (cast limit, space, blocking, vectors) from the plan.
4. Generation fires the riskiest scene first; takes are checked
   against the bank (identity, mouth ownership, anatomy, story);
   failures get one reroll, then a local fix.
5. The agent keeps the ledger: which refs each scene used, take
   history, and the state changes (a new look or a lasting change
   mints a new ref, edited from the approved master, and the table
   is updated the same day).

## 6. More rules and fixes harvested this round

From the quickstart playbook §§4–7 and the mistakes narratives:

- **The control-scene diagnostic.** A run of input rejections may be
  the platform, not the prompt: fire ONE scene whose refs are only
  plain location plates. If it passes while every character-ref scene
  fails, the fault is in a ref, not the wording (their Ænema case:
  11 rejections, a ref-processing bug). This is a named first step
  for our refusal bisection.
- **The moderation-ref swap.** A tight bare-shoulder close-up ref
  bounced 12 of 13 scenes carrying it as content moderation; the
  covered full-body ref of the same character cleared 12 of 12 on
  the first retry. Some refusal classes live in the *ref*, and the
  fix is a different ref of the same person, not softer prompts.
- **The free-fix shelf** (theirs, §5 of their playbook — the ones new
  to our §8): chromakey a black/green void over the plate for the
  exact frame window; fix a wrong-mouth stretch with the take's own
  closed-mouth frames, reversed or boomeranged; splice the right
  character in from another take; a merely slow shot at 1.25× +
  frame interpolation was indistinguishable to the director; an
  early mouth is fixed by sliding the take later and covering the
  gap with a neighbouring cutaway; a black strip down one side is
  cropped to 16:9 and scaled back; a take that runs the wrong way
  (dry to rain) is played reversed; a duplicated background character
  is removed with a local clean-plate edit of that region only,
  feathered and tracked. Tracking overlays end ~0.2 s before the cut.
- **Finish discipline.** Encode each piece alone, then join — never
  one giant filter graph (theirs OOM'd on a full video; the rule
  matches our own assembly traps). A generated grain pass via a
  noise filter explodes file size; use encoder grain tuning with a
  rate cap or static grain.
- **Dance, completed.** Pose-track the original first — read the key
  poses off the original video before paying for generation. Name
  finger shapes when hands matter. Spins render too slow: ask for
  fast continuous rotation, one full turn every ~2 seconds. A
  traveling move needs its direction written. "Moving like a living
  doll" makes a take stiff.
- **Speaking-scene mechanics.** Models cut 0.5–1 s early, so the next
  speaker mouths the end of the previous line — the CUT RULE prices
  this in. Cross-correlate any swapped audio stem before assembly
  (their Baker Street swap was 88 ms off). Generated title cards add
  stray characters on their own: every card prompt carries "NO
  characters, NO people" and every card is looked at before use.
- **Checklist economics.** Their pre-quote checklist caps a scene
  beat at 2,800 characters (trim location and camera words first,
  never wardrobe or face words), sizes refs at ≤768 KiB, and re-runs
  the cast-leak lint after *any* plan edit — a plan edit is exactly
  when a leak gets in.

## 7. What changed in the playbook because of this round

- §4: the storyboard-plate step — plates and storyboard keyframes are
  built from the plan and approved before firing, and the per-scene
  ref table is printed in the prepro.
- §5.6 rewritten: naming is the *hosted route's* refusal trigger — a
  route fact, not a creative law. New §5.16: the local route for
  likeness-heavy work (the remake lane), with the identity ladder.
  New §5.17: the turnaround workflow — the sheet is a creation
  artifact; its slices are the conditioning inputs (which is why the
  formation ban in §7.3 does not apply to it: that ban is on
  conditioning with a group image, and a turnaround's views are one
  subject, sliced into singles before use).
- §7.9 (new): the control-scene diagnostic. §7.10 (new): the
  moderation-ref swap.
- §8: the free-fix shelf, extended.
- §9.7: never one giant filter graph.

## 8. Ring 3 — the queued hops

- InfiniteYou and InstantCharacter primary repos (the two top
  no-training identity sources) — workflow-level detail.
- FLUX.2 multi-reference guide (ComfyUI's own FLUX.2 klein guide) —
  the native multi-ref route, up to 4–10 refs.
- VidBoard's Visual Bible format (Batch 2) against our prepro —
  start/end frame pairs as the plate standard.
- LSDub's shot-scoring method (Batch 2) — the warp-don't-regenerate
  numbers, for the CPU-only side of the house.
- Lily Cut's 55 shot templates — a shot-template library is a thing
  our form bank does not have yet.
- The glass-bead game doc (quickstart) — their mash-up concept
  method, for the remake lane's pitch stage.
