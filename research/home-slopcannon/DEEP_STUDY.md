# Deep study — the Cannon's own documents, read in full

On 2026-12-11 the user ordered the deep research behind the pastes in
this folder, and named the relationship plainly: **WUBUMV is the
Slop Cannon bootleg.** This file is the record of that research — the
primary sources read end to end, what they actually say, and what was
adopted into `THE_WUBU_MV_PLAYBOOK.md` as a result. The amendments are
listed at the end; the playbook is the method, this file is the
evidence for the changes.

## Sources read in full (2026-12-11, all live)

1. **The official SlopCannon skill** — slop.cc/.well-known/skills/
   slopcannon-music-video/SKILL.md (462 lines). The hosted loop's own
   operating manual for an agent.
2. **AirBuddDwyer, "SlopCannon: never again"** — the complete 315-line
   list, one line per mistake that already cost credits, each tagged
   with the video it was learned on.
3. **AirBuddDwyer, "SlopCannon Guide"** — the three-component model and
   the full *Ironic* case study, plus the scaling table.
4. **The Cinematography Brief** (source: ViceLitty) — the standing
   camera/framing/acting brief applied to every one of their videos,
   with a director's addendum of deliberate exceptions and a 14-point
   per-scene checklist.
5. **AirBuddDwyer, "SlopCannon playbook"** §§1–3 — the 10 slop
   commandments, the pitch tier list, and the scene-writing rules
   (brief accounting, space, cast, references).
6. **slop.cc/llms.txt** and the **quickstart README** (verified in the
   first pass; see STUDY_NOTES.md).

## What the hosted Cannon actually enforces (from the official skill)

The hosted system is stricter than the pastes suggested. The parts
that matter for the bootleg:

- **A timed-plan validator.** Plans are schema-v1 JSON in exact integer
  milliseconds, one self-contained beat per scene, covering the song
  continuously. A strict vocal flag refuses any visible singing verb in
  a scene that has no dialogue span with an exact local onset
  (`localMs = absoluteOnset − scene.start`), a stable speaker ID, and
  an explicit silent-mouth rule for everyone else visible. Scenes must
  sit inside the provider's 5–15 s window; rapid 1–3 s edit ideas live
  as internal shots inside a valid scene, never as scenes themselves.
- **An immutable singer map.** One named singer-to-speaker-ID map per
  production (LEAD=S1, FRIEND=S2), never remapped in a later scene. A
  speaker who is not in a scene's cast is heard off-screen in that
  scene, with every visible mouth closed while the line plays.
- **Cast kinds are declared, not implied.** Every cast picture carries
  a `kind` (character / product / location; `frame` in edits). A quote
  missing a kind is refused before pricing. A place is a location, a
  business's own product photo is a product and is judged on identity,
  not shape.
- **One subject per reference.** A character reference depicts exactly
  one individual. Multi-character lineups or grid sheets are never
  uploaded as a character ref, because the model binds each reference
  slot as a single subject and spawns extra figures or morphs
  proportions when another character enters. (This is the hosted,
  official version of our formation-still ban — same rule, same
  mechanism, independently arrived at.)
- **Orientation and motion vectors.** Every named subject in every
  shot gets an explicit facing + travel vector in brackets after its
  name. Characters walking toward a frontal lens are written as
  "backward-tracking camera"; tracking behind them is "seen from
  behind, backs to camera," so front-facing portraits are not animated
  walking backward.
- **Non-human bodies are described positively.** For a mascot or plush
  character the camera stays in front (the model invents whatever the
  reference does not show — orbits and back views grow tails, extra
  faces, duplicates), and the body is described by what it is ("one
  smooth seamless egg-shaped body with only two arms and two legs"):
  writing "no tail" makes tails more likely.
- **B-roll share is a plan number.** Roughly 40–50% of scenes are
  B-roll or cutaways with every line playing as voice-over and no
  mouth drawn to it. Cuts are bridged with an explicit action-out and
  action-in.
- **Server scene-audio slicing.** The master is uploaded once; the
  server cuts one exact scene-range audio chunk per scene (local zero,
  silence only for provider padding). If slicing is unavailable, the
  skill says stop — do not silently rebuild the project per scene.
- **Take checking is a named gate.** The check tool watches the take
  next to the cast's reference pictures and names defects with the
  second they appear at — extra tail/face/limb, duplicate, changed
  shape, mouth moving in a voice-over shot — and, given the scene
  text, story defects too (main event not seen whole, a character
  turning into another, wrong place/prop/look). A failing check is
  shown to the user, never rerolled without approval.
- **Assembly law is identical to ours.** Trim each take to its exact
  scene range, discard every generated clip's audio track, place the
  unshifted master at PTS 0. Word for word the same rule this
  project's playbook already keeps.

## The never-again list, distilled

315 lines; the transferable rules, grouped. (Hosted-only items —
credit mechanics, upload caps, provider text filters — are omitted;
the full list is worth reading in the repo itself.)

**Plan shape**
- Flag it before firing when ~10% or more of the scenes look alike.
- Cap scenes per location in the treatment (their failure: 8 boat
  scenes in a row).
- Keep the lead on camera for no more than about half the runtime;
  their playbook tightens it to 40–50% and splits long singing windows
  with no-face story cutaways.
- Every fact the plan asserts must name the shot and the visible thing
  that carries it, and survive into the prompt. A fact nobody can
  point at on screen is not in the video.
- Silent beats (stares, narration over a still, cards) can be free
  local stills with a push or zoom — in one production, 8 of 24 scenes
  done this way cut the cost by roughly a third.
- Story order is written explicitly, never left implicit; a one-time
  request is never promoted into an every-scene rule.

**Space**
- No vague distance words. "Distant" and "silhouettes" get amplified
  literally; write concrete proximity in feet, and show emotional
  distance as body language (turning away).
- Rooms get size locks in words: "small, cramped, packed, no empty
  floor." A bare "gym" renders as a cavernous empty arena.
- Never name a set piece the plate does not show; never put people in
  a location plate; a vehicle interior needs its own dedicated
  interior plate or the seating scrambles.
- Cages, doors, stranded vehicles get an explicit SPACE line: camera
  side, who stays outside, what never moves.

**Cast and blocking**
- A character never appears before their entrance; earlier scenes
  write the spot EMPTY.
- Multi-person rooms and cars get a written BLOCKING MAP (seat by
  seat), restated per scene; posture is restated in every scene too —
  never inherited from the scene before.
- Any raised arm names where both hands are. Crowds and
  transformations carry "exactly two arms" and "each character
  exactly once."
- A look between two people gets its own single; never "looks back at
  her" inside a two-shot.
- A solo push-in or foreground close-up over a background carries
  "exactly ONE <name>, nobody else" — both setups duplicated the
  character without it.
- Never turn a character back-to-front in one take (a third arm
  grows); cut instead.
- Insert objects are named with what they are NOT (named refs bleed
  onto unnamed body parts — unnamed shoes took a cast member's boots).
- A hit is written as the hitter's action in their shot, then a hard
  cut to the receiver; written the other way, the wrong person gets
  hit.
- One actor, two roles: one full-body ref per role sharing a single
  face ref (attached once, deduped), separate speaker IDs, and "two
  separate people with the same face, never swap clothes" in shared
  scenes.

**References**
- Refs are made on the background the character is mostly seen
  against — never a studio void. A ref's background follows the
  character into close-ups set elsewhere.
- A close-up needs a BACKGROUND LOCK naming its plate; every scene
  with a character carries a location ref.
- Real faces: the real photo goes in FIRST, with "do NOT beautify";
  the tight face ref is generated from both the full-body ref and the
  original photo, so the outfit matches while the face stays anchored
  to the real source. Faces that drift at distance get 2–3 face refs
  (front, three-quarter, profile). If eyes show, a ref must show the
  real eyes.
- A reference beats the prompt for wardrobe: a new look is a new ref.
  A lasting change (injury, damage, costume state) gets its own ref,
  made as an edit of the approved master.
- A hero logo prop gets its own dedicated PROP ref; never bury it in
  a character ref or a shared crowd ref. Screen graphics are described,
  never attached as prop refs.
- On-screen text is never generated; it is added locally.
- Ref count per scene is capped (their plan rejects more than 9
  references in one scene, characters + faces + props + location
  counted together).
- Trim location and camera words to fit a length cap — never wardrobe
  or face words.

**Lip-sync and timing**
- Never open a mouth before the first lyric, and never time it from
  memory.
- A singing take must not run 3+ seconds past its last line with the
  singer's face on screen; cut at the line end or plan a cutaway for
  the gap.
- Never show a non-singer during a lyric without the singer in the
  shot. Characters who share the same voice never share a singing
  shot.
- **Their own list concedes the Whisper problem twice**: raw Whisper
  timestamps drift ~1 s early after silence, and cannot be trusted
  around sustained held notes or post-solo verse entries — onsets get
  snapped to the clean vocal waveform, and lip-sync is reviewed at
  playback speed. This is the Cannon's own record agreeing with this
  project's law 1 (forced alignment is the clock) from inside a
  Whisper-based pipeline.
- A speaking scene is written with second-by-second SCREEN ORDER and
  an explicit CUT RULE, never "cut to him on each reply."
- Rapid verses are split into per-bar spans with matching syllable
  counts so sync does not drift mid-scene.

**Crowds and non-singers**
- Nobody in frame is idle while someone sings. Non-singers get a
  small specific object or fidget — never default bobbing or waving,
  never unison movement or staring. Crowds are irregular clusters
  with natural gaps.
- A band on stage is restated whole in every wide: no member missing,
  no instrument unplayed or swapped; the drummer is never centered
  directly behind the lead singer in a wide.

**Finish and fixes**
- Never reroll the same scene more than once. After one failed
  reroll, solve it with a free local fix: trim stray opening frames,
  cover with a cutaway, edge-crop, or zoom a still.
- Check the opening frames of every take: a stray opening empty-plate
  flash is covered for free by extending the previous take's spare
  tail.
- Watch the end of every take, not just frame 1.
- A break is cut at the master's exact frame, never at a scene
  boundary.
- Weather and mood changes live in the scenes that have them, never
  in the bible — their sunny scenes drifted into the storm the bible
  mentioned.
- Trigger and freeze words ("stop cold", "freeze", "scared out of
  her mind") and un-timed speech words ("he does not sing",
  "whispers") are banned from prompts: describe concrete physical
  actions in a fully lit room ("lips pressed together").
- Profanity substrings and weapon/standoff words trip automated
  input filters even inside innocent words ("cockily", "shotgun",
  "STANDOFF"); tension is conveyed by posture, lighting, eye contact.

## The cinematography brief, condensed

Standing orders for every video, condensed into the production bible
and reflected in each scene beat:

- Coverage like a professionally shot film: three-quarter views, side
  profiles, over-the-shoulder, low/high angles, wides, mediums, tight
  reaction close-ups, detail inserts. Avoid repetitive straight-on
  centered compositions, symmetrical lineups, weightless floating
  cameras, constant push-ins, unnecessary orbiting.
- Singers default to three-quarter / medium close-up with the mouth
  visible, not lens-staring. Nobody looks into the lens unless the
  shot asks for it. Three-quarter framing without a named off-camera
  gaze target defaults to a lens stare — name the target.
- Independent movement: no two figures mirror each other unless
  choreographed; background activity is independent, never unison.
- Natural acting: characters are already engaged when the shot
  begins; believable weight shifts, breathing, eye movement;
  reactions through specific changes in attention, not face-stretching.
- Backgrounds are furnished for their actual use, with clutter and
  wear; consistent light, contact shadows, believable skin and fabric.
- **Deliberate exceptions are named in the plan with their reason** —
  centered symmetry for a chosen eerie/deadpan beat, the lens stare
  for one menace beat, floating camera for a following-feeling beat,
  a marked axis flip for a reality break — so nobody "fixes" them
  later. Shot-for-shot parody matches outrank every rule above.
- The per-scene checklist (14 items) reduces to: purpose and turn;
  song slot and downbeat; geography opens wide; size + angle clearly
  different from the previous scene; blocking with sides, depth,
  height, one movement verb each; locked screen sides for recurring
  pairs; performance as physical actions with an object, played
  sincerely; everyone in the background doing something specific;
  one motivated camera move or a deliberate lock-off; a named visible
  light source; the handoff to the next cut; AI-risk check (avoid
  on-screen text, hand close-ups, complex contact, tunnels — suggest
  by shadow, reaction, or cutaway); the scene plants, varies, or pays
  off the motif.
- Priority order when rules conflict (after Walter Murch): sincere
  performance and the scene's turn > parody fidelity > clean
  geography > polish.
- Before writing scenes, make a one-page score of the song: each
  section with timestamps, its energy, its visual family, and the
  escalation planned for each chorus; pick the one money shot and put
  it on the biggest musical moment.

## The quickstart playbook's pitch and plan rules

- **Remake something known; get the joke in 3 seconds; mind the niche
  tax.** Their tier list is blunt: original concepts land low,
  recreations of videos people already know top the chart, and a
  stranger must get the joke at once. A big plan needs a mainstream
  song AND a recognizable cast — niche on either axis caps the reach
  whatever the spend. (Reach numbers are background here, per this
  project's content-first rule; the craft point that transfers is
  legibility: the cold viewer gets it in 3 seconds or the concept is
  carrying weight it cannot hold.)
- **The song is finished before the video starts.** Never plan on an
  unfinished track; never propose shortening a song the director
  asked for in full.
- **Pick what the tool can do.** Exact choreography, tunnels,
  detaching body parts, long continuity — if the joke rests on one,
  test that beat first or change the concept.
- **Account for every shot of the brief** in a table (brief shot →
  carrying scene, or "cut: why") before the storyboard is approved; a
  character silently losing half their shots is a planning failure,
  not an edit.
- **Original plots use Save the Cat** (their stated method): logline,
  one of the 10 genres, an early likeable beat, the 15-beat sheet
  scaled to runtime, every scene carrying an emotional polarity turn.
  This project's writing law (therefore/but joins, the Mouth Test,
  every line does something) stands as written; the polarity turn —
  each scene ends in a different emotional state than it began — is
  the piece that adds something ours did not say.
- Dance is never described in general words: name the move, define it
  mechanically, pose-ref it, time it. A move is never written as a
  held pose.

## Case-study numbers (the guide's scaling table)

| Scale | Scenes | Stills | Example |
|---|---|---|---|
| Tight single-set concept | 22–23 | 12–13 | *Break Stuff*, *Ironic* |
| Bigger gag playground | 31 | 27 | *Brooklyn Zoo* |
| Full ensemble showcase | 36 | 48 | *Frogue* |

*Ironic* in full: 3:50 runtime, 22 scenes, 13 stills (6 character +
7 people-free location plates, all built from 3 source photos), the
face close-up attached to 11 scenes, 0 rerolls. The guide is honest
that the location plates were polish, not the barrier: with only the
costume stills and the face close-up the video would have been largely
the same — the car would just have looked different in every shot.

## What was adopted into the playbook

Amendments to `THE_WUBU_MV_PLAYBOOK.md`, all from the sources above,
adapted to this project's generator (no audio input, forced-alignment
clock, free routes only):

1. §3 — the Cannon's own Whisper-drift concessions cited under law 1's
   enforcement: onsets snap to the clean vocal waveform; sync is
   reviewed at playback speed.
2. §4 — plan shape: per-scene CAST LIMIT line; location scene caps;
   the ~10% lookalike-scene flag; lead-on-camera share (~half the
   runtime at most); every plan fact names its carrying shot; silent
   beats may be planned as local stills; a one-page song score before
   scenes are written; the condensed cinematography brief as standing
   scene-writing rules, with deliberate exceptions named in the plan.
3. §5 — reference craft: face + full-body pair bound as one person in
   every prompt; refs made on the character's home background, never
   a studio void; real-eye refs when eyes show; lasting state changes
   get their own ref edited from the approved master; a face ref is
   never attached twice in one scene; drift-prone faces sing in
   MCU/CU only.
4. §6 — prompt discipline: orientation + motion vector per named
   subject; blocking map and posture restated every scene; concrete
   proximity in feet and space locks in words; bodies described
   positively; trigger/freeze words and un-timed speech words banned;
   a set piece is never named unless the plate shows it.
5. §8 — take gates: the non-singer rules (singer in shot during a
   lyric; same-voice characters never share a singing shot; a singing
   take running 3+ s past its last line with the face on screen is
   cut at the line end or covered); opening-frame and end-of-take
   checks; the free-fix list after one failed reroll (trim, cover,
   crop, still zoom) before a flaw is accepted.
6. §16 (new) — the bootleg map: this pipeline, part by part, against
   the hosted Cannon's, so the next agent can see the whole machine
   at once.
