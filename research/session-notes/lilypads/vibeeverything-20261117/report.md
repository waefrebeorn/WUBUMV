# Lilypad study — LOOPY (@VibeEverything) — 2026-11-17

Node: **user-sent** (Telegram msg 594, 2026-11-17) — not a rotation
hop. The user sent one X post; the post is a pointer at two free
Higgsfield prompt skills, so the study's weight sits on the post
itself and on the skills' primary sources.

Method: the post was read in full via the FxTwitter API
(`api.fxtwitter.com/status/2122656898281590897`, the standing
proven route — Xitter down, x.com not read directly) and its
attached image was downloaded and viewed. The referenced skills
were studied from primary sources: Higgsfield's own blog workflow
("Make Viral AI Short Films With This Exact Workflow", 
higgsfield.ai/blog/case4k, read in full 2026-11-17) and the skill
files themselves in the OSideMedia `higgsfield-ai-prompt-skill`
GitHub repo (`skills/higgsfield-acting/SKILL.md` v1.3.0 and
`skills/higgsfield-seedance/SKILL.md` v1.16.0, read directly).
Provenance caution on the repo: it is third-party-maintained
(OSideMedia, MIT) and now unmaintained (final release v3.42.0,
2026-10-23); its acting skill is explicitly tagged as adapted
from Higgsfield's official open-sourced "Hell Grind" feature-film
brief, and the official Seedance skill file (`.skill`) is
distributed by Higgsfield itself through its blog. Mechanics
below are banked; wording provenance is marked where it matters.
Cross-platform triangulation for the creator: web search in
English and Korean plus social.search (Instagram/Facebook/
Threads) — **no identity-verified off-X accounts were found**;
every hit was a name collision (VibeMe AI, Vibe Video AI,
VibeyVee, VibeLoop — different entities, rejected). His own
video catalogue was therefore not viewed, and nothing about it
is claimed. Research only; no login, follow, like, post or
purchase.

## The post (evidenced — FxTwitter full read)

- X post 2122656898281590897, @VibeEverything, posted
  2026-11-17 11:43:36 UTC. At read time: 194 likes, 31 reposts,
  12 replies, 9,749 views.
- Text (Korean; translation mine): "Higgsfield has shared two
  free prompt skills that make every shot look like 'actually
  filmed' real footage. 1️⃣ **Seedance Prompt Writer** → turns
  an idea into a shot carrying lighting, camera angle and
  action. → splits the cut into a per-second timeline and
  directs angle and lighting. → pins an **END STATE** on every
  shot so positions and props don't get tangled. 2️⃣ **Acting
  Director** → instead of emotion descriptions like 'sad
  expression,' it plants the character's goal, situation and
  task to draw out living acting. Usable without any Higgsfield
  integration — drop the skill files into Claude or ChatGPT and
  just pull the prompts out. Skill download & workflow below."
  (The download link lives in the thread below the post;
  FxTwitter returns the single post and does not expose the
  replies — the official distribution route was instead
  evidenced from Higgsfield's own blog, below.)
- Attached image (viewed): Higgsfield's official card —
  "Seedance Prompt Writer + Acting Director — 2 free skills
  for shots that look actually filmed."

## Who he is (evidenced from the X profile via FxTwitter)

- **LOOPY**, @VibeEverything — verified X account, joined
  June 2023; 16,960 followers, 2,596 following, 1,578 media
  posts at read time. Bio (Korean): "AI 🧑‍💻 creator — likes
  money-making things, tasty things, fun things, pretty
  things"; contact vibeeverything@naver.com (a Korean portal
  address). 
- **Lead-level only:** the profile and this post support
  reading him as a high-volume Korean AI-tool/workflow
  curator-creator — he surfaces tools and workflows (this
  post is a tool find, not a showcase of his own footage).
  His own original video work was not opened this run and
  is not characterised here.

## The two skills (evidenced — primary sources)

### 1. Seedance Prompt Writer (official Higgsfield skill)

The workflow, from Higgsfield's own tutorial (a pirate short
film built end-to-end, every prompt published):

- **Assets before generation.** Character sheets, locations
  and props are built first, because a fixed reference is
  what keeps faces, props and places identical shot to shot.
  Routine: Soul Cinema for the raw pass (simple prompt, lots
  of variety) → GPT Image 2 for edits and the final clean
  sheet → every scene written by the skill and generated in
  Seedance 2.0.
- **One element, one name.** Every asset is registered in
  Higgsfield under Elements with *exactly the same name* the
  prompts use (`@eduardo`, `@loc_cabin`, `@spyglass_sheet`…);
  the prompts auto-match inputs by tag, so nothing gets
  mixed up. The repo's naming convention extends it:
  type + project + name + angle + scene + version — and a
  changed asset is a *new asset with a new name, never an
  overwrite*.
- **The sheet face rule.** The hero sheet is a 3-view sheet
  (full-body front, full-body back, frontal close-up) on a
  neutral mid-grey seamless — then the faces on the
  full-body panels are **erased**, keeping only the close-up
  face: "A character sheet with multiple faces confuses
  Seedance later — it doesn't know which face to lock onto,
  and your hero slowly drifts scene by scene."
- **Locked prompt template.** Every prompt follows one
  order: scene context → references → shot-by-shot action →
  lighting → locks. Audio is real-world sound only; music
  is added later, in the edit.
- **Six-slot formula** (the repo's Seedance director skill):
  Camera + Subject + Action + Setting + Style + Lighting,
  in that order.
- **The cut-format ladder.** Four named precision levels:
  (1) ONER — "one continuous shot, the camera does not cut
  on its own"; (2) SEQUENTIAL cuts, no timecodes; (3) TIMED
  MULTISHOT — explicit cuts at stated seconds whose times
  sum to the declared duration; (4) FREESTYLE b-roll. When
  cuts are specified, add the lock: "cuts only at the
  specified points, the camera does not cut on its own."
- **Per-second beats belong to oners.** For single-shot
  continuous motion, bracketed beats (`[0-3s] subject
  enters frame, [3-7s] camera pushes in`) give fine control
  — but per-second labels inside an intended oner are read
  by the model as cut instructions. Pick a side.
- **END STATE discipline** (the tweet's phrase; the
  mechanism is evidenced throughout the sources): every
  shot's prompt states where the shot *ends* ("The shot
  ends on his walk out"), each `@tag` reference line carries
  the element's *current state*, and standing locks pin the
  drift sources — set contents ("the set contains only what
  the reference shows — no added furniture, rooms, or
  geography"), real heights for every multi-character frame
  (the model equalises heights), and scale anchors on wide
  shots. The next shot starts from a declared state, which
  is exactly why positions and props don't tangle.
- **Filter preflight** (Seedance-specific, lesson
  generalises): the content filter reads full-scene intent,
  not keywords — describe a SCENE, not a subject; an instant
  fail (<10 s) is a filter rejection, a delayed fail
  (>30 s) is infra/complexity, and an instant fail is never
  regenerated unchanged.

### 2. Acting Director (Higgsfield "Hell Grind" brief)

The performance system behind Higgsfield's 95-minute AI
feature film, as carried in the repo's `higgsfield-acting`
skill (tagged OFFICIAL for the untagged core text):

- **Core axiom: acting is BEHAVIOUR under pressure, not a
  display of emotion.** Never write the emotion. A character
  wants something, something is in the way, they act to get
  it; emotion is the byproduct.
- **The five pillars of every scene:** (1) **Objective** —
  a verb aimed at a partner, right now, from a specific
  person (*make him confess*, *beg a week's extension*);
  never a state ("be angry" cannot be played). Behind it a
  super-objective across the whole story. (2) **Obstacle
  and stakes** — what prevents them, and what happens if
  they fail must frighten them. (3) **Tactics** — the
  concrete method as an action verb (press · charm · shame
  · plead · provoke · bargain · threaten · stall); when a
  tactic fails, a living person *changes* it — one tactic
  for a whole scene is dead acting. (4) **Beats** — 2–4
  beat changes per scene, each *visible in behaviour*: a
  pause, a posture change, a tempo change, a shift of
  gaze. (5) **Subtext** — never performed; it leaks when
  the true objective is played under the false text
  (questions that aren't questions, repetitions, jokes at
  the wrong moment, too-short answers).
- **The acting master profile.** One paragraph of 150–220
  words per character — body first (centre of gravity,
  tempo, openness, breath carry the biography), every tic
  carrying a trigger, every mask carrying a crack (at
  least one "However, when X…" clause). Written once, then
  **rewritten per scene, never pasted** — and scene
  adaptation *transforms, never deletes*: a behaviour that
  can't physically happen is displaced into another
  outlet, not removed.
- **Eye life is mandatory — dead eyes are the number-one
  tell of AI acting.** Give the eyes a *task* aimed at the
  partner (checking both their eyes for trust, registering
  whether each point landed, stealing a look and snapping
  back); saccades keep the gaze moving; blink quality is
  tied to state (rapid bursts under stress, slow lids in
  control); eyes lead the head — the thought is readable
  in the eyes before the words. Catchlights only make the
  task legible; they never fix a dead stare. Cheapest
  shorthand: *one lazy blink → a quick DOUBLE-BLINK → one
  HARD reset-blink*.
- **Listening beats speaking.** The reaction starts
  *before* the partner's line ends; a hard question earns
  a micro-pause. Ensemble reactions travel in a **wave,
  never in sync**; the strong are still and quiet, the
  weak fidget and shout — status is read from the
  movement budget. Distance is drama: a change of
  distance *is* a beat change.
- **States, not transitions.** Models fail process and
  nail state: "mid-throw, arm extended," not "reaches in,
  pulls out, winds up."
- **Voice is locked.** One voice prompt per character,
  from one voice bible, pasted verbatim every time they
  speak, never adapted per scene.
- The system ships a 15-symptom atlas of bad acting with
  prompt-level fixes and a 0–5 performance scale — hero
  shots aim at 4+.

## Fit for WuBu (brief evaluation)

Our generator is not Seedance/Higgsfield and takes no skill
files — but both skills are model-agnostic *prompt-writing
disciplines* (the post itself makes this point: files into
any LLM, prompts out), so the transfer surface is the prompt
craft inside Slopcannon scene plans and show take prompts.

- **High fit:** the END-STATE pin (the prompt-text twin of
  the house Strong Reference rule — our law chains frames;
  this chains *declared states*, and is gate-checkable in
  the prompt text itself); the acting system (our shows'
  named failure is flat, dead-eyed performance and
  emotion-word prompting — objective/tactics/beats plus an
  eye task is a direct upgrade to CHAR-panel and take
  prompts); the sheet face-erasure (a concrete counter to
  the identity drift our two-image anchor workflow fights);
  the cut ladder with timed-multishot arithmetic (our 10 s
  units); one-element-one-name registry discipline (our
  per-project reference stacks); states-not-transitions
  (peak-frame prompt wording).
- **Low fit:** Higgsfield platform features (Elements,
  Soul ID) are not our stack; the filter preflight is
  Seedance-specific, though its lesson — describe a scene,
  not a subject — generalises.
- **Caution:** the OSideMedia repo is unmaintained (final
  v3.42.0, 2026-10-23); the living source for the Seedance
  writer is Higgsfield's own `.skill` file via its blog.
  Bank the mechanics, not the repo.

## Took (mechanics only — banked)

1. **THE END-STATE PIN** — every take prompt ends with a
   declared end state written as a lock line: positions,
   props in hand, gaze target, light. The next unit's
   prompt opens from that exact state. Checkable at gate
   time — a prompt with no end-state line does not fire.
   The prompt-text twin of last-frame → first-frame.
2. **OBJECTIVE, NOT EMOTION** — the performance block of a
   take prompt is written as a verb aimed at the partner +
   the obstacle + one tactic change mid-unit; emotion
   adjectives are banned from the block. With it, the
   **EYE TASK**: every speaking or close take names what
   the eyes are *doing* to the partner, and "what are the
   eyes doing?" becomes a scored critic-loop question.
3. **THE MASTER PROFILE, REWRITTEN** — each recurring
   character gets one 150–220-word acting profile (body:
   centre of gravity, tempo, openness, breath; one tic
   with its trigger; one mask with its crack), rewritten
   per unit and never pasted raw — the performance twin
   of the CHAR panel.
4. **ERASE THE EXTRA FACES** — a multi-view reference
   sheet keeps exactly one face (the close-up); faces on
   body panels are erased before the sheet is used, so
   the generator's face-lock has a single target.
5. **THE CUT LADDER** — every unit declares its cut
   format by name (ONER / SEQUENTIAL / TIMED MULTISHOT
   with seconds summing to the unit / FREESTYLE) plus the
   lock line "cuts only at the specified points."
   Per-second beats are oner grammar only — time labels
   inside a oner read as cuts.
6. **ONE ELEMENT, ONE NAME** — the project reference
   registry holds one exact @name per element across all
   prompts and panels (type_project_name_angle_scene_
   version); a changed asset gets a new name, never an
   overwrite.
7. **STATES, NOT TRANSITIONS** — peak and action frames
   are prompted as held states ("mid-throw, arm
   extended"), not as process chains.
8. **THE LISTENING WAVE** — in two-handers and crowd
   beats, reactions start before the partner's line ends
   and travel in a wave, never in sync; the strong
   character's stillness against the weak one's fidget
   is the status read.

**Banked form idea: THE PINNED EXIT** — every unit exits
on a *designed* end-state frame, not wherever the
generation happened to stop: subject held mid-state, eyes
on their task, props placed, light declared. The next
unit's first frame must match the pinned exit before any
new action begins — the exit frame is built first in the
plan, and the unit is generated backwards from it. Test
on one two-unit join before volley use.

## Adjudicated OUT / not adopted

- Higgsfield platform features (Elements matching, Soul
  ID) — not our stack; the naming discipline transfers,
  the platform doesn't.
- The Seedance content-filter preflight as a procedure —
  Seedance-specific; only its describe-a-scene lesson
  transfers.
- The OSideMedia repo as a living dependency — unmain-
  tained; banked as a document, not installed.
- Any claim about LOOPY's own video work — not viewed
  this run (coverage note below).

## Coverage (honest close)

- **Yielded work:** X (the post in full + profile, via
  FxTwitter — evidenced); Higgsfield's official blog
  workflow (full read — evidenced); the two skill files
  on GitHub (read directly — evidenced, provenance
  marked above).
- **Blocked / empty:** x.com direct (not attempted —
  standing route is FxTwitter); the post's thread replies
  (not exposed by FxTwitter — the "download below" link
  itself was not retrieved; the official distribution
  route was evidenced from Higgsfield's blog instead);
  Instagram/Facebook/Threads via social.search (zero
  results for the handle); YouTube/TikTok via web search
  in English and Korean (only name collisions — no
  identity-verified accounts found).
- **Thin part:** the creator himself. This study banks
  the *find* he surfaced and the craft inside it; LOOPY's
  own catalogue and process remain unstudied, and this
  report does not pretend otherwise.
