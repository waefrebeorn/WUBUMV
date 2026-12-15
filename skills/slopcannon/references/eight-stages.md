# The eight stages, each gated

> Extracted verbatim from the slopcannon SKILL.md on 2026-12-14 (section: The eight stages). The skill body carries the always-on law; this file carries the measured depth for that topic.

## The eight stages (in order, each gated)

### 0. Receipt (intake)
Read references/intake.md. Copy the track, record its md5, log the
receipt, keep the lyrics verbatim, measure duration with ffprobe. Ask
the rights question once: does the user own or hold licence for this
track, and are the characters original? Log the answer in the project
record. Never send a track back for a timing miss. Defaults unless the
user overrides per track: full song, WuBuTV cast performing in the
world of the song. FORMAT RULE (user, 2026-11-05 01:31 EST, standing):
ONE 16:9 master only — no 9:16 reel, no chat copy. Fast and best.

### 1. Timeline (measure, never guess)
Read references/timeline.md. Build LYRIC_TIMELINE.md from the delivered
track before any scene is planned: section boundaries, per-line times,
confidence tags ([confirmed] measured, [inferred] section label or
bracket estimate, [assumed] user claim). GATE: no plan may be drafted
from a uniform grid or from timings measured against a different master.
If the track is re-delivered, the timeline is re-measured; the old grid
is void.

### 2. Bank (lock the look before spending a frame)
Read references/asset-search.md and references/pose-reference.md. Build
ASSET_BOARD.md (one row per scene: archetype, motif, pop-culture
mechanic + its WuBu-native SLERM translation, first/last/new/transition
slots, KEPT/DEMOTED/KILLED) and POSE_CARDS.md. Identity is selected
from the bank per scene, never re-described in prose. Story changes
become variants assigned only to later scenes, never edits to the
original. SFW poses only; never copy a gallery image, prompt, or
workflow file. GATE: no vehicle may name a character, outfit, prop, or
place that has no bank row.

### 3. Plan (the contract)
Read references/direct.md. Write MV_PREPRO from the timeline: one row
per scene in song order with number, song in/out, lyric lines covered,
SINGING or CUTAWAY tag, setting, characters + bank references, one
beat, one camera move, motif callback, transition. The plan must pass the banger test as a gate
(2026-11-13, taste research — this replaces the old "hook in the
first 0.5–3 s" wording). FRAME 0 IS THE PEAK IMAGE: carry element +
a motion event + an open mouth if the intro is sung — no leader, no
establishing still, no cloned pre-word frames. START ALREADY
TRANSFORMED (2026-11-15, esoteric-AI-video attention study): where
the intro slot carries a transformation or wrongness event, frame 0
shows the TRANSFORMED state — the hook is a state, not an event the
viewer waits for, and there is no "before" shot. The grab is a
prediction error: one scene-inconsistent, disgust-textured thing
inside an instantly legible space registers in ~100–200 ms, before
caption or narrative can — so the space reads normal and the one
thing in it does not. The FIRST CUT lands
at ≤2.5 s, on the first downbeat or first word onset, whichever is
first. The intro passes a MUTED 3-SECOND TEST at QC: motion visible,
carry element visible, mouth open if sung. A plan whose S01 vehicle
describes a settle, a zoom-in, or "the scene opens" fails this gate.
The plan carries a PER-SECTION ENERGY ARC in cuts/minute, measured
at plan time: verse 12–20, pre-chorus ramp 20→40, chorus 40–66,
bridge 15–25 (a texture break — location, colour, speed, or one
unbroken take; never just more of the same faster), outro 10–15.
The FINAL CHORUS is the densest section (≥1.5× verse density) and
holds the visual peak. Never cut on every beat for a whole section —
vary on-beat/off-beat; hold a shot across bars to build tension,
then snap back. The plan NAMES, per section, the tension (what
tightens) and the release (what lets go); a section with no named
tension/release is an unplanned section. One repeatable motif
returning at least 3 times, bridge contrast, final frame rhyming
with the first. Short lines (~2–3 s) are pickups inside longer
sections, never stretched to a full scene; long holds get an explicit
coverage decision. CHORUS-HOOK TEST (cheap proof before full spend):
the first volley leads with the hook scene; if its QC fails the plan's
look, fix the plan before firing the rest — never fire a whole song on
an unproven look. GATE: the plan is written to the project record
and self-approved under standing authorization (user, 2026-09-29) —
no per-plan user approval is sought or awaited before render spend;
volleys proceed autonomously per Stage 4. Only identity,
irreversible, and rights-and-money decisions surface to the user.
The user sees the plan in the delivery, not before spend. Proposals
are diffs to plan rows, not prose.
EVERY SLOT CARRIES A NAMED EVENT (2026-11-13, user order — "bland
events and same events makes a bland video"): a scene row that is a
subject at a place ("at the pier, she sings") is an atmosphere, not
a scene. Before the banger test, every row of the scene table
carries an EVENT column naming one happening from the studio Event
Library (~/workspace/wubumv/studio/event-library/EVENT_LIBRARY.md —
64 events, 12 families) — start → peak → payoff, the peak on a
named beat or word. (1) DISTINCT WITHIN THE VIDEO: no library event
repeats across the plan's rows; a returning motif is staged as a
different event or an explicit escalation, never a re-run.
(2) CHECKED AGAINST THE LEDGER: the plan is checked against
USED_EVENTS.md in the same directory — an event used in either of
the two most recent MVs needs a materially different staging
(named in the plan) or a different event; signature-tier events
(library 1.1, 1.6, 3.1, 6.1, 10.5) never appear in consecutive MVs.
(3) Montage rows draw EVENTS, not atmospheres — a montage row
naming a mood instead of a happening fails this gate. (4) The intro
slot takes a HIGH-energy event, already in motion at frame 0.
(5) THE VEHICLE LEADS WITH THE EVENT: in every vehicle, the event
sentence (what happens, peak on its beat/word) is written before
the LOOK block and all other prompt detail. Full procedure:
studio/event-library/WORKFLOW.md. (6) MOTION-MOTIF AXIS
(2026-11-15, MV-21 verdict — the user docked motif overlap at
85%): distinct events are not enough. The plan also carries a
MOTIF column naming each slot's motion motif — the locomotion /
motion pattern the slot is built on (surfing, falling, passing
through snow, rising, spinning, pouring, chasing…). No motion
motif repeats across slots within one video, checked with the
same rigour as event distinctness: slots that share a motif are
a repeat even when every named event differs (MV-21's events
were ledger-distinct; its surfing and snow-passage motifs were
not). A returning motif is legal only as an explicit escalation
named in the plan, never as a re-run under a new event name.
A plan with no EVENT column, a duplicated event, a duplicated
motion motif, or an unchecked ledger repeat FAILS Stage 3.
EVENT OPTIONS FROM THE 2026-11-15 STUDIES (named classes the EVENT
column may draw on; the distinctness and ledger rules above apply
unchanged): (a) GAG-TRANSFORMATION TIMING — a transformation event
staged like a manzai joke: mundane setup held just long enough to
read as normal, the turn, then the morph as the punchline, its peak
on the named beat/word. A transformation that starts wrong and
stays wrong is a state (see START ALREADY TRANSFORMED), not this
event. (b) COGNITIVE-GLITCH / SCALE-VIOLATION class — one
impossible thing inside a legible space: a scale violation or
impossible geometry with no creature at all (the place itself is
wrong), a morph left unresolved at the cut, texture wrongness, or
impossible physics played deadpan by everyone on screen. One
invasion per slot — the background must read instantly so the
violation does too. (c) THE SOFT THREAT (surreailist study) — a
caring, sacred, or beautiful gesture held one beat past comfort or
turned slightly wrong: the slow register of the transformation
family, no jump and no morph climax. (d) ONE COHERENT ELSEWHERE —
the plan names the single elsewhere its portals and transformations
open onto, and every take in the video is a grab from that same
place; a shared world-logic is what lets montage cuts jump worlds
without reading as random. (e) THE KEYHOLE (surreailist study) —
the slot framed as a keyhole glimpse of a larger unseen film: the
plan names the unseen film the slot belongs to and shows only the
glimpse; the pull is the implied rest of the room. A framing
discipline for dread-register slots, not a footage technique (full
form in visual-mv-forms). (f) THE FOG SEAM (surreailist study) —
loop or bridge closure by one cyclical ambient mover (fog, rain,
breathing, candle flicker) inside a held tableau: the scene never
finishes happening, so the loop closes by construction — the
closure claim is still subject to the LOOP IDENTITY GATE
(Stage 6). Bumper and
instrumental/bridge slots only — sung slots stay under the motion
law (full form in visual-mv-forms). (g) THE LIQUID WALL (Muroi
study) — a peak-frame event: a visually complete photoreal scene
in which exactly ONE load-bearing boundary behaves liquid
(rippling wall, meniscus floor, sagging door), the failure placed
on a contact line the eye checks, the subject kept solid as the
verification anchor, and the liquid state present at frame 0 — no
glitch vocabulary, no textural brokenness, one wrongness only.
Its timing companion THE VERIFICATION FREEZE (a 6–12f suspension
inside motion at the peak frame) is defined in visual-mv-forms.
Dose note (attention study): keep the
threat obviously artificial — morbid curiosity is reward-linked,
but recreational fear has an inverted-U dose curve; threatening
enough to hold, artificial enough not to repel.

### 4. Fire (volleys, capped, one variable per reroll)
Read references/fire.md and references/performance-window.md. Write
each scene's vehicle before firing it, then fire the vehicle verbatim.
At most 6 videos per volley, including videos made by handed-off
agents — that cap is the budget unit, and the volley manifest (scenes,
takes owed, what each fixes) is stated before firing. Volleys proceed
autonomously on standing authorization ("always fire, never ask", user
2026-11-03, re-asserted 2026-11-05 ~02:45 EST) — the cap is a batching
limit, never a user-interaction gate: never present a volley as waiting
on, triggered by, or "firing on" the user's message, and never beg for
interaction to continue. SINGING vehicles
follow performance-window staging: the vehicle names its line, the
singer is (facing camera; static, MCU-or-closer) during the line, all
gesture and camera movement strictly before the first word or after
the last word. Reroll only the scenes that missed, one named axis per
reroll (facing, delivery, staging, text, wordmark, style), changing
exactly one variable. After two denied rerolls a scene retires: fresh
staging drafted from scratch, never a third reroll of the same vehicle.
Keep every take; never chain from a rejected take; never auto-pick the
newest. LENS AND MOVE ARE OBEYED, FRAMING ADJECTIVES ARE NOT; when a framing keeps losing, BUILD
THE PLATE — crop a frame from an approved take to the shot size and angle, upload it,
fire i2v off it. The reference carries the framing; the prose carries only motion.
Recipes: `references/prompting-craft.md` §10, `references/identity-across-shots.md`. SPEECH COMES FROM A DIALOGUE TAG, NOT FROM ADJECTIVES (the single biggest
miss on this backend). A singing vehicle writes the line as an H3 dialogue tag with the speaker
named, its voice described once, its stable ID and the line's LOCAL onset — `At
00:00.500, CLEVELAND, a middle-aged Black man with a warm resonant mid-range voice (S1),
sings: <d>[English]the exact words.</d>` — then "after the last word his mouth settles
closed". Prose ("he sings the hook twice") gives the model nothing to say.
STILLNESS WORDS FREEZE THE MOUTH: "static", "stands still", "camera completely still"
stop the performance; write head and shoulders moving and a slow camera drift. A SINGING
SLOT BINDS A CLEAN, FACE-FORWARD, MOUTH-CLOSED PLATE — an open-mouth ref tends to freeze
half-open. Budget ~8 words per 5 s. Mechanism and citations:
`references/h3-dialogue-syntax.md`. Only the exact
words go inside the tag, with ordinary punctuation and no ellipses; action and
voice stay outside it; every other visible character gets a positive
closed-mouth line. Open the vehicle with one style sentence naming the medium
and keep photographic words (cinematic, volumetric, 4K, render, anamorphic,
grain) out of a cel take. Timed markers ("At 00:03.800, after his last word,
…") land within ~0.2 s and beat vague ordering. Wording that still helps on
top of the tag: "visible jaw drop and teeth", "chest rising with the breath",
and keeping every gesture or settle beat out of the vocal window. Full syntax,
worked example and page citations: `references/prompting-craft.md` §8. GATE: after every volley, VOLLEY_PROGRESS.md + TAKE_HISTORY.md
are updated before anything else is fired. Renaming is part of the fire:
a finished clip is downloaded to `takes/<project>_s<kk>_t<t>.mp4`, md5'd,
and logged with its verdict and the winning prompt VERBATIM — the exact
wording that produced it, since that phrasing is what the next slot reuses.
A clip sitting in a downloads folder with no row is not a take. A completed job
is never lost with the file: its mp4 URL is stable, so re-download it into the
convention name instead of paying a new render (and never delete a project
directory while a download is still landing in it).

### 5. QC (scored gates, triage, no silent passes)
Read references/qc.md. Every take is scored against named gates
(G1 character consistency, G2 zero unwanted on-screen text, G3 no
licensed material, G4 performance-window for SINGING scenes, G5
audio-sync placement, G6 banger check on the plan, G7 wrong-lyric —
what the take actually sings) with pass/flag/fail
per scene and confidence tags. A failed gate is a reroll reason or a
plan rewrite, never a note. TRIAGE: the reviewer (agent + user) looks
at only the worst scenes + first, chorus, and last scenes; the rest
auto-advance with their best take, logged. When two reads disagree,
widen the sample instead of picking one. GATE: no take enters the cut
without a QC row; no master assembles with a failed gate open.
A SINGING TAKE IS PROVEN BY ITS OWN AUDIO, NOT BY A MOVING MOUTH: transcribe
the take's own track (faster-whisper, house config) and require the planned
line inside the window before the take can be called a performance. A take
whose audio does not contain the line is a silent poster — reroll it with the
dialogue tag as the named axis. Frame the same rule for QC rows: the row
records the ASR words and their times, not an impression of the mouth.
VERDICT LANGUAGE (user standard): report a failed take as failed, in one
sentence, naming the defect the eye sees — a pasted mouth, mush at 480p, a fused
hand — then what it can still be used for, if anything. No hedging, no
defending a technique because it was built, no "but technically it works." When
the user says a take looks like shit, the correct response is agreement with
the specific reason, and the take stays on disk as the record rather than being
re-explained.
G6 COUNTED RULES + FEEL TRIAGE (2026-11-13, taste research — the
"gates passed, master still wrong" class ends here): (a) no single
vantage held >10 s without a cutaway; (b) every montage span ≥5 s
contains ≥3 distinct collision types per 10 s (scale change, angle
change, world/location change, graphic match, action match,
light/tone flip) — metric-only cutting (uniform shot lengths
regardless of content) FAILS G6; (c) a MOUTH-LIE CUT (singer change
mid-phrase, or a cut to a closed/wrong mouth under a sung line —
see WORD-SYNC singer-cut discipline) FAILS G6; (d) RULE-OF-SIX
TRIAGE READ, per section, by a named reader: score emotion, story
(new information per cut), and rhythm (tension→release, not flat)
1–5 each; ANY section scoring ≤2 on emotion FAILS G6 even if every
numeric gate passes (named failure mode: "MV-5 class"); (e)
GRAIN-TOGGLE TEST on the master: toggle the post grain pass off —
if the frame does not suddenly look plastic, the grain is too light
or absent (see the vehicle LOOK BLOCK).
G7 WRONG-LYRIC GATE (2026-11-13, loop 7 — validated, adopted): a
take is gated on WHAT it sings, not only how it looks or moves. Run
take ASR (house lyrics config: faster-whisper large-v3-turbo int8,
cpu_threads=2, NO VAD) and compute the word-set overlap
|A ∩ P| / |P| between the take's screened ASR words A (word
probability ≥0.5 in segments with avg_logprob ≥ −1.0; the raw word
set is always printed alongside, never hidden) and the slot's
planned words P. P comes from the SCENE PLAN's lyric fragment for
the slot — the song word grid is the TIMING authority, NOT the text
authority (grid ASR garbles chant: loop-7 measured grid-sourced P
false-REJECTing 6/65 own-pairs vs 1/65 for plan-sourced P). overlap
< 0.5 → REJECT. A wordless slot (P empty) passes iff A is also
empty; singing words into a wordless slot is the same failure.
Tool: detection-research/g7_wrong_lyric/g7_check.py. Validation on
the standing fixture (MV-14's 65 KEEP takes, md5-verified against
the ledger, + MV-2 known positives): sung own-pairs 43/43 ≥ 0.5
(median 1.0); BOTH real wrong-segment takes caught (MV-2 S04 t3 at
0.125 — it sings a different segment; MV-2 S21 t1 at 0.0); the
cross-pair discriminating stratum (1,692 pairs) medians 0.0. The
pre-stated bar (zero false REJECTs on own-pairs) was missed by
exactly one case, an ASR-layer artifact, NOT re-tuned away:
HAND-CHECK OVERRIDES (log the override + reason in the take
ledger; the REJECT stands in the gate output) — (a) homophones /
ASR mishears the ear clears ("told" for "toll", "wanna" for "want
to"); (b) sibling scenes whose planned sets have Jaccard ≥ 0.5: a
cross-match against the sibling is expected and is not evidence
against the take, BUT the take must contain at least one word of
its own scene's set difference when that difference is non-empty
(distinctive-word rider — G7 alone cannot catch a swap between
one-word-apart lines); (c) wordless-slot hallucination: whisper
invents confident phrases on musical audio (MV-14 S14 precedent:
"We'll be right back." at avg_logprob −0.959 on a verified-wordless
empty-desk take) — override only with eye/RMS proof the take is
wordless. STANDING FIXTURE: cross-pair every volley's takes
against the project's other scenes' planned words at QC time; a
take whose overlap vs a DIFFERENT scene exceeds its overlap vs its
own scene is flagged WRONG-SEGMENT for hand-check even if both
scores pass 0.5. G7's honest scope: it catches wrong-segment and
invented-word takes; it cannot catch sibling swaps (rider above),
hook-slot assignments, word order, or timing.
EVENT-READ TEST (2026-11-13, event doctrine): for every shipped
scene the QC record carries one sentence naming what HAPPENS in
it. A scene whose honest sentence is "the singer sings at [place]"
fails like a motion-law fail, and the slot restages with a real
event from the Event Library. The shipped master's event list is
appended to studio/event-library/USED_EVENTS.md as part of
delivery bookkeeping. MOTION-MOTIF READ (2026-11-15, MV-21
verdict): the QC record also names each shipped scene's MOTION
MOTIF, read off the take itself — what the subject's motion
actually does (surfs, falls, passes through snow, rises,
spins…) — not off the plan. Two shipped scenes sharing a motion
motif fail like a duplicated event, even when their event
sentences differ; the slot restages on a different motif or
ships as a disclosed escalation. TRANSFORMATION TIMING READ (2026-11-15,
Kurupuri study): a shipped transformation slot is also read for
gag timing — setup readable as normal, the turn, and the cut
landing on the morph's PEAK, not its settle. A morph left
unresolved at the cut is legal — it keeps the information gap
open — and is not a fail.

### 6. Assembly (window-first section-timing)
Read references/assemble.md. QC-passed takes only, trimmed to their
true lyric windows, cuts on line/section boundaries. Word-synced scenes are
placed with the PCHIP picture warp (one anchor per matched word from both
grids, plus an END anchor; speedups free, never slower than 0.5x playback);
wordless slots take a uniform fit. The SONG is never time-stretched — only the
picture is. WORD-SYNC standard applies: place by measured word times
(take word timestamps vs song word times), warp within caps, montage
cover where no take syncs, and captions keyed to song word times. NO peak warp, NO time-stretch of the song, NO stretching
a short line to a scene. Suno track sole master audio. Captions in post
as a subtitle track, never burned into footage. `~ WuBu ~` corner bug.
ONE 16:9 master only (standing rule 2026-11-05 — no 9:16 reframe, no
chat copy). ffprobe + md5
verification, CUTLIST.md + MUSIC_VIDEO_LEDGER.md written. GATE: master
boundaries equal lyric times; spot-check frames at line starts.
LOOP IDENTITY GATE (2026-11-15, MV-21 verdict): if the build
claims a loop (bumper loop, FOG SEAM closure, a LOOPHOLE chain
returning to its opening), the master's END frame must match
its BEGINNING frame in subject identity, pose, and state —
frame-matched, verified by eye side-by-side. A frame-difference
or MAE number is supporting evidence only and never passes the
joint by itself: MV-21's joint passed internally at MAE 17.81
on a composition rhyme and the user judged the end frame a
different identity — "an esoteric idea instead of actually
being a loop." A build that cannot frame-match its joint does
not claim a loop; it ships disclosed as a RHYME, not a loop.
HEAD/TAIL TRIM LAW (2026-11-13, taste research): no take enters the
cut with >0.5 s of pre-action settle — scene in-point = the latest
of (first frame with frame-diff above the scene's live baseline,
first mouth event −0.25 s); scene out-point = the last motion frame
+ ≤0.3 s; a tail settle longer than 12 frames is trimmed, not
shipped. Where a take's mouth LAGS its own audio (MV-10 class,
0.5–1.4 s), trim the lag out and place the mouth event on the song
onset — do not warp the lag into place and do not ship it as a
disclosed nit; if trimming breaks the warp caps, the slot goes to
montage (bad-word rule). PICTURE LEADS THE BEAT: at every SECTION
boundary the incoming shot's first frame lands 2–6 frames BEFORE
the downbeat (verify on the master: section-boundary cuts sit in
[−6f, −2f] relative to the downbeat); at every PHRASE end the
outgoing singer's reaction holds 0.3–0.5 s into the next phrase
before the cut. MOTION MATCH AT EVERY JOINT (extends the CONTINUITY
METHOD joint check from static to motion): every cut lands 2–4
frames BEFORE a motion peak inside the outgoing take, never on a
settle; the incoming take's first 6 frames contain motion in the
same screen direction or a matched shape/position (graphic match),
verified by frame-diff + eye read; a joint where outgoing motion is
~0 is a QC fail even if the frames match statically. Vehicles
therefore name their exit motion ("ends mid-reach / mid-turn /
mid-crest") so assembly has motion to cut on.

### 7. Delivery + provenance
Deliver the master in chat as an attachment, never as a bare link.
CHAT SIZE RULE (user order 2026-11-06, re-earned when a 47 MB master
attached to nothing and the user received no file at all): a chat delivery has to
be small enough that it actually ARRIVES — treat ~10 MB as the working ceiling,
not 50. The CRF-18 house master is canonical on disk; for chat, re-encode a
delivery copy of the same cut (libx264 preset medium, CRF 25–26, AAC 128k,
`-movflags +faststart`), which lands a 45 s 720p cut around 8–12 MB. Verify the
copy's duration and stream count with ffprobe before attaching, and say in the
message that it is the delivery encode. A master over the ceiling must never be
sent as-is and then described as delivered.
Announce it to `#wubu-mv-6a90e1` like every other delivery. The
delivery message discloses flags and the honest lipsync limit: this
pipeline maximizes the plausibility of mouth motion against the master
— it has no audio-conditioned generation and must not claim
phoneme-accurate lipsync. The provenance manifest (scene/take/QC/rights
per master) ships in the project record. The MV kickstand jobs read
VOLLEY_PROGRESS.md: mv-kickstand-watch (hourly, read-only) and
mv-kickstand-nag (hourly, nudges only when a project has waited over
6 hours on the user). Kickstand jobs never fire, reroll, or edit a
project — volleys proceed autonomously on standing authorization; they
never wait on the user's message.

