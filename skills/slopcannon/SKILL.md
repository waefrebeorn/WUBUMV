# Slopcannon Engine v2 — song in, music video out

Rebuilt from square one 2026-11-01 from the aggregated research
(`wubutv-network/musicvideo/notes/SLOPCANNON_AGGREGATED_RESEARCH_2026-11-01.md`).
Learning library (fresh slop.cc scrapes, 2026-11-01):
`wubutv-network/musicvideo/slopcannon-learning/` — read file 08 there
before claiming any Slopcannon behavior for WuBu's tool.
Toolset (Slopbot's functions rebuilt on Muse tools, 2026-11-01):
`references/toolset.md` — read it before claiming a tool exists,
quoting a credit balance, or promising a recovery action Muse has
no equivalent for.
This version supersedes the patched v1 skill outright: the old cheap
peak-tween assembly stage is gone, the uniform scene grid is gone, and
every stage now has an exit gate. Nothing from v1's wording survives
except what re-earned its place here.

Built from scratch with WuBuTV tools. Never copy another workstation's
UI, credit system, branding, or prompt format. The public workflow shape
is song in and timed video out. Everything else here is WuBuTV native.

## The one rule above all stages

The song is the timing authority. The story, the cuts, and the captions
follow the song, never the other way around. The user's track is muxed
untouched as the sole master audio; generated audio is dropped, never a
soundtrack and never a timing source. "Untouched" means content and
timing — the CODEC is a delivery law: an MP4 master's audio stream is
AAC (48 kHz stereo, ~192k) with faststart, exactly like every shipped
MV master. NEVER stream-copy an MP3 track into an MP4: ffmpeg decodes
it fine (so a PCM-identity gate passes), but phone players render the
file silent — this exact bug shipped on MV-2 (2026-11-02) and again on
MV-6 (2026-11-06). The master gate must ffprobe the audio codec, not
just decode the audio.

The VIDEO encode is also a house format: libx264 preset medium,
**CRF 18**, yuv420p, 1280×720, 24 fps (x264 core 164 SEI options must
read crf=18.0). Every shipped master — MV-2 v6, MV-3 corrected, MV-4,
MV-5 v4 — is CRF 18. MV-6 first shipped at CRF 15 (5.06 Mbps, 150 MB)
and the user's phone would not load or play it (2026-11-06); the
CRF-18 re-encode (111 MB) is the shipped master. The delivery gate
reads the x264 SEI from the delivered file, not the encode command.

## Companion skills (the mondo set, 2026-11-06)

This engine governs every MV build. Two companion skills carry the
measured knowledge it leans on — read them where they apply:
`~/workspace/custom-skills/video-api-mastery/SKILL.md` (measured
behavior of the generator itself: image refs are strong conditioners,
never frame sources; character identity is the strongest carrier;
duration/aspect steer exactly by text; audio is always synthesized —
before any generation call using image refs, a specific duration or
aspect, or multiple images) and
`~/workspace/custom-skills/visual-mv-forms/SKILL.md` (visual-first
forms beyond singing — kinetic typography, visualizers, montage,
graphic systems, stills in motion, code-rendered graphics, countdown
forms — for structural slots, rap/bridge sections, instrumentals, and
hooks; kinetic type/graphics are an ASSEMBLY layer in post, never
generated in-clip text). One-page map of the whole set:
`wubutv-network/musicvideo/MONDO_INDEX.md`. Where a companion skill
and this engine disagree, this engine governs.

## WORD-SYNC (2026-11-04, user standard) — the whole game

Word sync is not a QC extra; it is the assembly itself. Every word on
screen is synced to the word in the song, by conversion math:

- MEASURE BOTH SIDES (anchors re-based 2026-11-22, lipsync fix
wave): the song's word times and each take's word times come
from FORCED ALIGNMENT of the known lyric text — never from
Whisper cross-attention word timestamps. Whisper word times
measure at 100.8 ms mean abs error (43% of boundaries within
50 ms; production p95 drift ±380 ms; up to ~1.2 s
misattribution on sustained vowels) — the least accurate
timing source in the literature, and the swing offset was the
difference of two such guesses, so the errors added. Pipeline:
(1) SEPARATE vocals both ends (Demucs htdemucs two-stem; song
once per project, each take on arrival). Keep the mix: if a
phrase's alignment confidence is low, retry that phrase on the
mix and keep the better score, and verify every accepted onset
against the original mix's RMS — separation artefacts invent
onsets the mix does not have. (2) FORCED-ALIGN per line/phrase,
never whole-track (alignment error builds over long stretches):
WhisperX primary, torchaudio MMS-FA as cross-check. Words
where the two aligners disagree by >80 ms are CONTESTED.
Outputs: SONG_WORDS_FA.json (song side) and per-take
words_fa.json — every word carries start, end, aligner score.
(3) LANDMARK DTW between the two performances per phrase:
pin the path through words where the two ends already agree
within 40 ms, DTW on phonetic-posterior features (the
aligner's own emissions), Sakoe-Chiba band set from landmark
disagreement (default ±400 ms), open-end mode for partial
spans. Measured: −47.5% word-boundary error vs aligning each
side independently (Sharma & Li 2019). Skip DTW where
landmarks agree everywhere — agreement is already the
measurement. (4) PER-WORD ONSET REFINEMENT by
cross-correlation in ±250 ms windows (GCC-PHAT, or RMS-novelty
correlation): accept only on peak prominence, else tag the
word onset:soft and keep its alignment value — vowel-initial
legato words have no attack and the refinement must abstain
rather than manufacture precision. (5) RMS SILENT-SPAN GATE:
a word whose stem RMS sits below −42 dBFS across its span is
flagged silent-span — a bad-word candidate regardless of
transcript. Whisper's job is now TRANSCRIPT ONLY: what was
sung (G7, bad-word witness). It is no longer the clock. Slot
alignment is not word alignment: a take placed by its window
while its words sit elsewhere in that window is NOT synced,
and never ships as sync.
- CONVERT, THEN PLACE: for every sung word, compute offset (take word
time minus song word time) and pace drift (first-word vs last-word
offset). Shift and warp the picture so the take's words land on the
song's words. Warp the picture, never the song.
- PER-WORD TIME WARPING IS THE METHOD (user law 2026-11-06): anchor
every word. Warp the interval between each pair of word anchors —
each take word is time-warped individually so it lands on its song
word — instead of relying on one uniform warp per scene or line.
SPEEDING UP is fine, including hard squeezes (disclose extremes in
the assembly notes). SLOWING DOWN is the capped direction: never
slow any interval past 2x slow (playback speed below 0.5x) — past
that the picture visibly degrades. A slot whose words cannot land
inside those bounds is structural: montage or cover, never a >2x
slow stretch. Gates re-run on the warped output.
- V4 CORRECTION (2026-11-06, earned on MV-5 v3's rejection — this
amends how the per-word law above is APPLIED): per-word data PLACES
phrases; it does not chop words. The warp actually applied is a WHOLE-TAKE PCHIP MAP
(2026-11-22, lipsync fix wave — supersedes the phrase
factor/ramp): a monotone piecewise-cubic (Fritsch–Carlson)
time map through the eligible anchors, rendered by the
frame-map renderer (Stage 6). PCHIP is C1 (speed continuous —
no lurch at anchors), monotone by construction (time never
reverses), overshoot-free, and local (one bad anchor poisons
only its two adjacent intervals). Per-word setpts steps stay
banned (MV-5 v3). Per-phrase factor/ramp warps are retired
for sung content: they concentrate every slope jump on
line/hook onsets — the frames the master gate reads. Natural
cubic splines and Catmull-Rom are disqualified: both can go
non-monotone on swing-shaped data (dense words, then a held
note). Per-word
stepping lurches the playback speed at every word boundary and
reads on screen as jarring jumps even when every word "lands."
Anchors are VISIBLE MOUTH EVENTS in the take, not the take's audio
words: audio-word warping preserves the mouth lag (~0.5–1s inside
some takes) that the mouth-lag caution below warns about. Every
hook/refrain occurrence gets its OWN mouth-verified anchor — hooks
are the weakest anchors in the song (ASR may hear the hook word
zero times) and must never ride inferred or neighbouring anchors.
The master gate READS MOUTH STATE at every line onset AND every
hook onset (open / transitional-open / closed, at onset and +0.15s);
any hook onset closed is a GATE FAIL. Placement evidence (pixel-diff
frame matching) is NOT a sync gate: donor/cover frames sitting on an
onset pass placement while the singer's mouth is shut. If a phrase's
smooth warp cannot fit inside the caps, swap to another existing
KEEP take; if none fits, flag the slot STRUCTURAL and take the
least-bad smooth warp, disclosed. A hook that cannot land
open-mouthed at a phrase edge gets the sanctioned bad-word
treatment: beat-cut to montage for exactly that hook, back at the
next good anchor. Insert candidates chosen to fix an onset must be
verified from FULL-RES candidate strips — tile/contact scans of
take tails are unreliable and land inserts on calm frames.
Proven on MV-5 v4 (2026-11-06): hooks 6/30 open (v3) → 29/29
open-or-transitional; in-phrase judder steps 89 → 0.
- SWING KEYFRAMES + BAD-WORD MONTAGE CUTS (user law 2026-11-06):
the per-word warp is built from SWING KEYFRAMES measured off the
take's own generated audio (the measurement source is superseded
by the forced-alignment pipeline in MEASURE BOTH SIDES above).
KEYFRAME ELIGIBILITY (2026-11-22, lipsync fix wave): every
word carries a confidence (aligner score × two-aligner
agreement × refinement status). A word anchors the curve only
if it is high-confidence: not CONTESTED, not silent-span, not
onset:soft without corroboration. Ineligible words are
INTERPOLATED from their neighbours, never anchored — the
least reliable words no longer vote with the same weight as
the best. MAP ANCHOR DENSITY: the warp map anchors only
phrase edges, hook onsets, stressed words, and words whose
measured offset deviates from their neighbours by >1 frame;
the map carries the words in between. (Adjacent-word offsets
are correlated — drift is smooth, per-word jitter is noise;
per-word anchors inject the noise into the map.) Hooks still
get their OWN mouth-verified anchor per occurrence (V4 law).
BAD-WORD detection gains two independent triggers beside
Whisper transcript disagreement: forced-alignment confidence
and the silent-span RMS gate. A word all three dislike is a
bad word however good its timestamp looks. RESIDUAL REPORT:
after the warp map is built, apply it arithmetically to the
take's aligned word times and report per-phrase residual RMS
and p95 against the song grid. Residual p95 > ~120 ms = the
phrase's warp is built on sand: route to take-swap /
structural treatment BEFORE assembly. Free — no render, no
re-transcription.
Transcribe every take per word; each
word's offset (take word start − song word start) and the drift to
the next word form the swing curve, and the keyframes sit on the
words themselves — warp interval by interval between keyframes so
the take's timing swings land on the song's. Compare against the
BEAT MIX: measure the song's beat grid (tempo, beat times,
downbeats) and use it as the hint layer — montage cuts land ON
beats, return cuts land ON word onsets, accents land on stressed
words. When a take MESSES UP a word (wrong word, missing word,
repeated word, or an interval that cannot land inside the warp
caps), that word span is BAD: never warp it into place, never
freeze it — FAST CUT on the nearest beat to montage/B-roll for
exactly that span, then cut BACK to the lipsync take (or the
alternate proper take for that line) at the next good word anchor.
A bad word is the sanctioned exception to sustained lyrical
cutting: out for the bad span only, back on the next good word.
Caution (earned 2026-11-02): take audio words are HINTS — they can
lead the visible mouth by up to ~1s inside a take; if the master
gate shows a consistent mouth lag for a scene, shift that scene's
keyframes by the measured mouth offset. Tooling: work/swing/
per project (beat_grid.json, swing_keyframes.py, SWING_METHOD.md).
- WARP, NEVER FREEZE: gaps are covered by bounded time-warp and by
moving picture. A still frame during words is a fail, not coverage.
Slow drift is motion; a repeated frame is a freeze.
- MONTAGE IS MATERIAL: where no take syncs, cutaway / B-roll /
reaction / dead footage edited to the music is legitimate picture —
edited together into a good music video, not a failure to hide. A
cover slot gets a QC row flagged "not a mouth-sung slot" with its
caption still keyed to song word times; the audience hears the word
while the picture looks elsewhere.
- GATE ON THE MASTER: before delivery, word-match-check the finished
master itself — sampled sung words across the song, mouth/cut/caption
against song word times. "Roughly occupying the window" no longer
ships. What ships is measured word placement, or disclosed cover.
This claims measured placement, not phoneme-accurate generation.
The measured form of this gate is G8 MEASURED SYNC (Stage 6,
2026-11-22): per-word mouth-anchor errors measured on the
finished master itself, with coverage law, asymmetric bands,
and verdict composition — not a word-match sample alone. The
ear check and the word-match sample stay; G8's numbers sit
beside them, report-only until its validation phases promote
it (Stage 6).
- SNAPPER ERROR MODEL (2026-11-13, loop 6 measured): mix-snap anchors
are accompaniment-locked, not voice onsets. A stem-snap on the same
words differs by a median 32–48 ms, agreeing within one 16 ms STFT
frame on only 69–73 of 212 words — the stem lattice is not the mix
lattice. Never use a mix-snap position as voice-onset ground truth;
a snapper position is an anchor, not a measurement of when the voice
starts.
- F0 SOURCE RULE (2026-11-13, loops 5–6): never use a saved pYIN
track's f0_hz as "the voice's F0" without a pinning audit. Sprint 8's
saved tracks are NOT voice-F0 tracks: the mix track is pinned at the
50 Hz floor on 81% of voiced frames, the stem track pinned at the
800 Hz ceiling on 63%. The correct source until RMVPE-on-stem
replaces it is stem autocorrelation (median F0 238.8 Hz on the
measured track). Any F0 claim from a pinned track is withdrawn, not
cited.
- MOUTH-OPENNESS RULE (2026-11-13, loop 6 CCA): the visual feature
for mouth motion is mouth OPENNESS (lip distance), never raw
frame-diff in a mouth box. Frame-diff in a mouth box correlated
with shuffled controls at r 0.93 — above the true mouth signal at
r 0.698 — so it cannot separate mouth motion from any other motion.
Any AV-sync or mouth-gate measurement built on frame-diff is invalid
until re-run on openness.
- SINGER-CUT DISCIPLINE (2026-11-13, taste research — the MV-5
verdict, "cat talking when she is"): inside a sung phrase, the ONLY
legal singer change is at a phrase boundary, and it is reached via
look → cut → reaction: the outgoing shot ends on a look, a breath,
or the other singer's reaction — never a hard cut from one open
mouth to another open mouth mid-phrase. A singer change mid-phrase,
or a cut to a closed or wrong mouth under a sung line, is a
MOUTH-LIE CUT — a named G6 GATE FAIL, not a disclosed nit. For
alternating lines (MV-5 bridge, GIRL-first), the plan writes the
listener's reaction as its own planned slot in the vehicle — the
listener's face is a planned shot, not assembly salvage.

## CONTINUITY METHOD (2026-11-10, user law — the MV-11 rejection rebuild)

MV-11 v1 passed every internal gate and was rejected on playback: "the same image and then some 4 seconds of splash gen." The failure was structural, not a bad take: every take opened on the same anchor still, held, burst, and stopped — stop-start flow. The method below replaces the anchor-still workflow on every build from now on. It is a generation method, not an assembly fix: continuity is made at fire time.

- LAST FRAME → FIRST FRAME CHAINING. Take N+1 is generated with take N's last frame as its first image reference (two-image call: first image = previous take's last frame, second image = the scene's own reference). Each take starts exactly where the last one ended. NEW FIRST FRAMES ARE ALLOWED for cuts: when a cut needs a fresh start (new angle, new setting, new scene), generate a new first frame for it — the rule exists to have MORE CONTINUITY, not to forbid new starts. A fresh first frame must still line up with the outgoing frame's world (same lighting, framing, and subject position) so the joint doesn't jump; a new start that breaks the world is a continuity fail, same as a broken chain. Never chain from a rejected take; a chain break (a rejected or unusable take) restarts the chain from the last good take's last frame.
- RESUME CHAINING (2026-11-13, probe P1 measured). `resume_from_snapshot_id` carries the scene into a new clip with no image resent: one short text entry on the prior clip's snapshot id continued the scene (frame-0 MAE 45.24 vs the resumed ending, same snapshot base id, new suffix). Resume is the first-choice chain for continuations; the two-image last-frame chain stays the fallback for fresh starts (resume needs a prior snapshot).
- STATE IN PROMPT TEXT (learn-deeply 2026-11-27) — the prompt-text twin of last-frame chaining. Our chaining is image-level; the factories also carry state in words, and words survive a chain break. Every vehicle's action block ENDS with the shot's END STATE in prose (who is where, holding what, in what condition, the light as at the end), and every reference line states the element's CURRENT STATE (wardrobe state, body-ledger state, prop in hand). A shot with no end state in the text tends to drift or cut early; a chain break loses the frame but not the state.
- PORTAL-CHAIN TRANSITIONS — THE LOOPHOLE (2026-11-15, Kurupuri / LoopHole Project study). Alongside frame chaining, a take may be built as a link in a portal chain: it OPENS with an arrival (a character or object falls, drops, or enters from above into the world) and CLOSES with an exit through a clearly visible portal — hole, door, screen, mouth, drain — that the next take's world sits behind. The joint is a designed EVENT, not just a matched frame, so the chain survives world changes that break frame chaining. UNIVERSAL-JOINT HEADS AND TAILS: give the takes of a chain one standard entry state (arrival-from-above) and one standard exit state (exit-through-portal) and any take can follow any take — a replacement-pack take only has to satisfy the joint contract, not match a specific neighbour. Bumper form: fall in on the downbeat, one threat/transformation event, run, jump out on the final hit — the exit loops back to the opening fall, making the bumper literally loopable.
- AUTOGENERATED IMAGE-REFERENCE STACK, PER PROJECT. At plan time, generate the project's own reference stack: one start/end reference pair per scene, built from the project's own material (its style lock, its KEEP takes, its anchor stills) — never one anchor still reused across scenes. The stack is a project file (REFERENCE_STACK.md + work/stills/stack/), written before volley 1, and every vehicle names the stack frames it uses.
- TIME THE PROMPTS FROM THE MUSIC. Prompt timing comes from the measured track: beat grid, onset times, word times (LYRIC_TIMELINE.md / SONG_WORDS.json). Each prompt carries its motion beats keyed to the song's own events (brass stabs, word onsets, downbeats) — never a generic "then it moves."
- PLAN A FULL 10 SECONDS OF PROMPT. Every 10s take gets motion planned across the whole duration: what moves in seconds 0–3, 3–7, 7–10, keyed to the song. A prompt that only describes an opening image and hopes for the rest is not a vehicle. Empty motion (a held frame with nothing moving) is cut at assembly — the take's usable span is its in-motion span.
- EDIT USING IN-MOTION SHOTS. Assembly cuts land only on frames already in motion (measured frame-diff above the scene's live baseline at the cut frame). Cuts never land on a still, a hold, or an anchor-still head: trim every take's anchor-still head before it enters the cut. A cut that lands on a still is a QC fail.
- STOP-START FLOW IS A QC FAIL. A take that reads still → burst → still, or a master that reads stop-start across joints, fails G6 even if every word lands. Continuity is checked at the joints: the last frame of take N and the first frame of take N+1 must match in framing, lighting, and subject position (frame-diff + eye read) before the joint ships.

## The project record (the engine's memory)

Chat history is never the project memory. Each project lives under
`~/workspace/wubutv-network/musicvideo/<slug>/` and its state is a set of
files, not a transcript. Every stage reads the record and writes its own
gate result before the next stage starts:

- `track.mp3` (+ `track.mp4` if supplied) — the delivered master, fingerprinted (md5), never overwritten or re-encoded.
- `lyrics.txt` — verbatim, the text of record.
- `LYRIC_TIMELINE.md` — measured section boundaries + per-line start/end times (see references/timeline.md).
- `ASSET_BOARD.md` — per-section search context + KEPT/DEMOTED/KILLED rows (see references/asset-search.md).
- `MV_PREPRO_MV-<n>.md` — the plan: one machine-readable row per scene (see references/direct.md).
- `POSE_CARDS.md` — one pose card per signature pose (see references/pose-reference.md).
- Vehicle files `mv<n>_s<kk>_vehicle[_v<n>].txt` — the full prompt per scene, written before firing.
- `takes/mv<n>_s<kk>_t<t>.mp4` — every take kept, including rejected takes, with md5.
- `TAKE_HISTORY.md` + `VOLLEY_PROGRESS.md` — fired scenes, active takes, flagged scenes with their reroll axis, scenes still to fire.
- `CUTLIST.md` — active take per scene + trim points.
- `MUSIC_VIDEO_LEDGER.md` — masters + provenance manifest (scene/take/QC/rights per master).

Name a project `MV-<n> "<Title>"`. Music videos take their own numbers
and never take bumper, episode, or commercial numbers.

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

WORD GRID (2026-11-22, lipsync fix wave): SONG_WORDS.json stays
the timing authority, but its word times are produced by FORCED
ALIGNMENT of the sheet text against the separated vocal stem
(see WORD-SYNC, MEASURE BOTH SIDES), written as
SONG_WORDS_FA.json with a per-word aligner score. Whisper
transcription of the track is a verification read (performed vs
sheet differences, chant garble), never the source of word
times. Per-phrase vocal stems are cut at this stage and cached
in work/swing/ — the input every later measurement consumes
(alignment, SyncNet windows, envelope checks, any future
repaint test).

### 2. Bank (lock the look before spending a frame)
Read references/asset-search.md and references/pose-reference.md. Build
ASSET_BOARD.md (one row per scene: archetype, motif, pop-culture
mechanic + its WuBu-native SLERM translation, first/last/new/transition
slots, KEPT/DEMOTED/KILLED) and POSE_CARDS.md. Identity is selected
from the bank per scene, never re-described in prose. LIKENESS
EXCEPTION (2026-11-22): a character carried as a real person's
likeness is banked as a full affirmation canon block + a locked
panel sheet, built and graded at this stage before any vehicle is
written — see CONFORMANCE + ADHERENCE (2026-11-22) at the end of
this skill, which governs all likeness work. Story changes
become variants assigned only to later scenes, never edits to the
original. SFW poses only; never copy a gallery image, prompt, or
workflow file. NAMED PERMANENT ASSET REGISTRY (learn-deeply
2026-11-27): every character, hero prop, and standing set in the
bank carries ONE canonical name; a variant is a new named asset,
never an overwrite of the old one, and vehicles cite assets by
their registry name. The registry outlives any single build — the
factories file identity (one character sheet used in 167
generations; 130 of 161 prompts in the alanxiao corpus cite a
reference by exact name); re-deriving identity per build is where
drift and spend leak. GATE: no vehicle may name a character, outfit, prop, or
place that has no bank row.

### 3. Plan (the contract)
Read references/direct.md. Write MV_PREPRO from the timeline: one row
per scene in song order with number, song in/out, lyric lines covered,
SINGING or CUTAWAY tag, setting, characters + bank references, one
beat, one camera move, motif callback, transition.
HERO LINES (2026-11-22, lipsync fix wave): mark the hero sung
lines in the cue sheet at plan time — chorus keys, the lines
the video is remembered by. Hero lines get the reroll budget,
the warp effort, and the bilabial QC row (Stage 5); non-hero
sung lines are planned as coverage from the start instead of
arriving there after failed pulls. Sync effort is budgeted,
not spread evenly: a few sung close-ups, chosen well (Kult
Studios' rule).
The plan must pass the banger test as a gate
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
PLAN SHAPE — THE FULL RESTAGE (2026-11-22, Bone study): a
named plan shape alongside the default montage plan. The
song's lyric stock is restaged onto a known story's plot
beats IN PLOT ORDER (Bone's TITANIC restage of the Smoove
song family: 23 segments, ~7.2 s average). GATE: at least
two lyric lines must land on story beats that illustrate
their meaning — doom/hook lines on consequence beats (in the
mine world: the elevator that never comes, the shift that
never ends) — else it is a costume montage, not a restage.
Supporting laws from the same study: DESIGNATED HOOK SINGER
+ a recurring stage device carry the title phrase; DIEGETIC
HOOK NAMING — one in-world proper name per video (a ship, a
place, a crew name), never caption text; CAMEO ECONOMY — a
likeness cameo is one scene, one signature garment, the
pivotal line; PACING RULER — opening identity anchors hold
3.3–5.2 s each, spectacle set pieces may hold 11–13.5 s.
(The FULL RESTAGE deliberately fails the episode shuffle
test — plot order is the shape. It is an MV plan shape, not
an episode-script shape.)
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
A REFUSED fire (integrity check, no frames) is not a denied reroll:
diagnose the checkpoint by failure timing before re-firing — see
CONFORMANCE + ADHERENCE (2026-11-22), block diagnosis.
Keep every take; never chain from a rejected take; never auto-pick the
newest. TWO-SPEED SPEND (learn-deeply 2026-11-27): volume and
coverage shots fire cheap — text-led, loose mode, no stills-first
stack; hero shots (hero lines, peaks, locks) fire the full stack.
A take rejected for its energy is recycled as tension or cutaway
material before it is binned. (The factories run a draft/finish
split: the cheap pass makes the scenes, the strong pass remakes
only the shots that carry the piece.) GATE: after every volley, VOLLEY_PROGRESS.md + TAKE_HISTORY.md
are updated before anything else is fired.

### 5. QC (scored gates, triage, no silent passes)
Read references/qc.md. Every take is scored against named gates
(G1 character consistency, G2 zero unwanted on-screen text, G3 no
licensed material, G4 performance-window for SINGING scenes, G5
audio-sync placement, G6 banger check on the plan, G7 wrong-lyric —
what the take actually sings; G8 MEASURED SYNC joins at Stage 6, on the finished master) with pass/flag/fail
per scene and confidence tags. A failed gate is a reroll reason or a
plan rewrite, never a note. TRIAGE: the reviewer (agent + user) looks
at only the worst scenes + first, chorus, and last scenes; the rest
auto-advance with their best take, logged. When two reads disagree,
widen the sample instead of picking one. GATE: no take enters the cut
without a QC row; no master assembles with a failed gate open.
SILENT-REWRITE AUDIT (brainrot-prompting 2026-11-27 — Hedra's
audit of 16,800 calls across 7 APIs): refusal has FIVE forms,
not one — hard block (~40% of cases), SILENT REWRITE (the call
is billed and returns footage, but the subject, setting, or
action was substituted), soft degradation, latency throttle
(~2.3× median), and post-hoc flag. Counting hard refusals
alone therefore understates the refusal surface. Every landed
take is diffed against its vehicle for subject / setting /
action substitution and graded for degradation, not merely
counted as landed; a take whose content was silently rewritten
is ledgered as a refusal-class event with the substitution
named, and feeds the refusal telemetry like a hard block.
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
SYNC CLASSIFICATION AT QC (2026-11-22, lipsync fix wave):
every singing take is measured before it is warped.
(1) SYNCNET LAG CURVE against the take's own audio
(syncnet-python; INTERNAL measurement only — research-
licensed weights, scores never appear in deliverables):
record global AV offset + confidence and the lag-over-time
curve. Classify mechanically, in Bone's taxonomy: constant
lag → OFFSET (shift); lag that grows → DRIFT (warp input);
low confidence throughout → WRONG PERFORMANCE (reroll or
cover — never warp it, never slide audio to disguise it).
When several takes cover a slot, rank by min |offset| / max
confidence. (2) BILABIAL SPOT-CHECK (hero lines): verify one
clear B/P/M closure near the take's start and one near its
end against the song — the cheapest catch for the
constant-offset class; a named QC row for hero lines.
(3) TIER A SYNC STATS: the G8 statistics (bias, late/early
share, scatter, drift) computed on the take's swing offsets,
plus the swing residual report (WORD-SYNC). A take whose
offsets cannot land inside the caps is flagged before
assembly spends a warp on it. Tier A predicts; only Tier B
(G8, Stage 6) gates.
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
true lyric windows with uniform fit per scene, cuts on line/section
boundaries. WORD-SYNC standard applies: place by measured word times
(take word timestamps vs song word times), warp within caps, montage
cover where no take syncs. NO peak warp, NO time-stretch of the song, NO stretching
a short line to a scene. Suno track sole master audio. Captions in post
as a subtitle track, never burned into footage. `~ WuBu ~` corner bug.
ONE 16:9 master only (standing rule 2026-11-05 — no 9:16 reframe, no
chat copy). ffprobe + md5
verification, CUTLIST.md + MUSIC_VIDEO_LEDGER.md written. GATE: master
boundaries equal lyric times; spot-check frames at line starts.
PACING LAW (2026-11-23, standing — the cut rate is a gate, not a
taste call): MV-32's held cut measured 107 segments in 172 s at a
1.33 s median and read on playback as cut-rate slop — density had
rotted into chopping. The law, measured on the edit plan BEFORE
the master encode and ledgered with the master's paperwork:
median shot ≥2.5 s AND mean shot ≥2.5 s per master; sub-1 s shots
≤5% of runtime AND ≤8 per master, each one a NAMED hit (the hit is
named in the cutlist before encode, not justified after); sub-0.5 s
shots ZERO, except one pre-named BLAM frame-hit; ≤15 segments in
any 30 s window; one shot per sung line, with at most ONE named
callback cutaway per line. Warp sub-segments are RENDER units, not
edit units — a line split into warp pieces for sync is still ONE
shot for every cap above. Callback/cutaway footage counts toward
every cap. Density lives in the frame and the scene, never in the
cut rate: a master that needs more energy gets a denser scene,
not a shorter shot. A plan that fails any line of this law is
re-cut before encode; there is no disclose-and-ship path.
FRAME-MAP WARP RENDERER (2026-11-22, lipsync fix wave —
replaces per-phrase setpts warps for SUNG segments):
(1) work/swing/swing_keyframes.py emits, beside the keyframe
table, warp_map.json per take: the anchor list actually used
(after eligibility + density filtering and the mouth-lag
shift). The map is a ledger artifact — reproducible,
diffable, not an ffmpeg command line. (2) work/swing/
render_warp.py fits PchipInterpolator (scipy, installed) to
warp_map.json, verifies monotonicity and realized per-frame
speed numerically, and logs cap violations BEFORE rendering
— a violation is a structural finding, not a render error.
It renders the warped PNG sequence from the inverse map:
comfort band 0.80–1.25 → nearest real frame; speedups →
nearest frame, with SHUTTER INTEGRATION above 1.25x (average
≈ s/2 source frames per output frame at speed s — the 180°
equivalent; kills strobing, does not move onsets); slow band
0.50–0.80 → RIFE arbitrary-t synthesis at exact fractional
positions, GATED on the warp prototype (§6.11 of the wave
aggregate) — until it passes, slow-band spans render
nearest-frame and are disclosed grey; the pipeline never
blocks on RIFE. Output frame count = round(span × 24) BY
CONSTRUCTION — the frame-exactness gate becomes arithmetic,
and the gate still verifies. (3) QUANTIZATION BIAS: when an
anchor's ideal position falls between frames, snap the mouth
event to the EARLIER frame (worst case −41.7 ms, inside the
−125 ms tolerance, instead of +41.7 ms at the +45 ms
detectability edge). Same bias for real-frame onset snapping:
nudge anchors ≤½ frame so line/hook onsets land on real
source frames wherever the caps allow. (4) SYNTHESIS
DISCIPLINE: never interpolate across a cut; a synthesized
frame never substitutes for a real onset frame — synthesized
onset frames pass the mouth-state gate + eye check like real
frames (interpolators can be temporally right and visemically
wrong — Adobe LiFi: lips stay static in synthesized frames
while speech continues); frame blending is banned on mouths
(double-mouth ghosting); minterpolate mci is emergency-only;
FILM is the large-motion fallback. The M6 dup-run gate runs
on synthesized spans too. (5) Assembly notes gain two
mandatory lines per sung segment, from warp_render_log.json:
"warp: PCHIP, anchors N, onset error mean/max X/Y frames"
and "synthesis: RIFE k frames / none". A realized Δspeed >
0.25 within one output frame flags an anchor review
(prototype tunable, not a gate line). Non-sung covers,
montage and bad-word spans render as today (setpts/concat).
CAPS UNCHANGED: comfort band 0.80–1.25 (nearest-frame, no
synthesis); slow floor 0.5x for sung content, synthesis or
not; speedups uncapped but disclosed; out-of-cap intervals
are structural — swap take or beat-cut montage. No execution
trick rescues an out-of-band ratio.

G8 MEASURED SYNC (2026-11-22, lipsync fix wave — runs on
the finished master, after assembly, beside the master
word-match check): per singing insert, measure per-word
mouth-anchor error e = t_mouth − t_song ON THE MASTER.
Mouth anchor = the MAR rising edge nearest each sung word
(Face Mesh landmarks 13/14 over 61/291, raw landmark
geometry only — never blendshape coefficients; openness
only, never frame-diff, per the MOUTH-OPENNESS RULE),
matched monotonically in word order. Calibrate the zero on
user-approved masters (natural mouths lead voice by
100–300 ms): report calibrated error e′ = e − e₀. Windowed
SyncNet offsets (vocal-stem audio, windows = sung lines,
never across a cut) corroborate: median offset, drift fit,
jumps ≥2f. LSE-C/LSE-D are read only against the house
baseline from approved masters — LSE can downgrade a PASS
to WARN, never create one (the scores are gameable: Wav2Lip
beats real footage on LSE-D). Gap score: closed-lip fraction
inside song-silent gaps ≥0.5 s where the singer's face is
visible, excluding the 3f before the next onset. COVERAGE
LAW: unscored ≠ passed. Coverage = anchored words / sung
words per insert; face-not-found spans count against it.
≥80% scored; 60–80% scored but capped at WARN; <60%
INCONCLUSIVE — routed to the eye/structural decision, and a
master with any INCONCLUSIVE singing insert cannot report a
clean PASS. Declared cover slots are listed, never scored.
BANDS (per insert, on e′): bias |median| PASS ≤1f / WARN
≤2f / FAIL >2f. Late share (e′ > +1f) PASS ≤10% / WARN
≤25% / FAIL >25%. Early share (e′ < −3f) PASS ≤10% / WARN
≤25% / FAIL >25%. Scatter (MAD) PASS ≤1f / WARN ≤1.5f /
FAIL >1.5f. Drift PASS ≤1f end-to-end / WARN ≤2f / FAIL
>2f. Any window jump ≥2f = FAIL, frame address reported.
Gap score PASS ≥0.80 / WARN 0.65–0.80 / FAIL <0.65 (the
0.80 line is borrowed — HighSync's silence-test floor —
until Phase-1 calibration replaces it with a house number).
The asymmetry is perceptual law, not slop: viewers detect
audio leading at ≈+45 ms (≈1f) and tolerate audio lagging
to ≈−125 ms (≈3f) (ITU-R BT.1359-1); jitter is detected at
~40 ms even under a tolerated constant delay, which is why
scatter gets its own band. VERDICT COMPOSITION: any insert
FAIL → master FAIL; any insert WARN or INCONCLUSIVE →
master capped at PASS WITH FLAGS, flags disclosed at
delivery. Output: work/qc/sync_gate.json + a GATE_LOG.md
section with per-insert rows and the frame addresses of
jumps and worst words. Script: detection-research/
sync_gate.py. VALIDATION BEFORE BLOCKING: Phase 0 synthetic
controls (±2f shifts, 1.02×/0.98× re-warps of MV-8 v3
inserts; recovered bias within ±0.5f on 6/6) → Phase 1
calibration on approved masters (MV-8 v3, MV-7 rebuild2,
MV-5 v4, MV-2 v7, MV-23, MV-29) → Phase 2 separation on
rejected masters (MV-8 v2, MV-5 v3, MV-2 v6 — every
negative must FAIL; MV-2 v6 strictly worse than v7) →
Phase 3 shadow mode, report-only, on the next two builds.
G8 blocks only after its verdict agrees with the user's
playback verdict on both shadow builds. Bands move at most
once, per the Phase-2 recalibration rule. F-27 flow warping
error is EXCLUDED from sync verdicts (tested inverted on
the MV-8 v2/v3 pair); F-40 BAS and the F-36 coupling
approximation are report-only companions.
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
CHAT SIZE RULE (user order 2026-11-06): a chat-sent master must be 50 MB or
under. If the house master exceeds that, send a bitrate-capped delivery
encode of the same cut (video only; the AAC audio stream is copied
untouched, faststart on) and say so plainly — the CRF-18 house master stays
the canonical master on disk and on the CDN.
END CARD (2026-11-22, Bone study): an MV cut for X posting
carries a final 3–4 s end card — song title / creator / tool
credit ("Made with slopcannon") — as a post layer, never as
generated in-clip text. Chat/CDN masters are unaffected
unless the delivery is the X cut.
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

## MV-2 v5 proof (2026-11-02) — the timed-pipeline lessons, earned the hard way

MV-2 "Toll Roads Are Dumb" v5 is the proof cut: every take anchors only
to its own vehicle's line, at that line's own song position, in order.
It supersedes v3 (disputed sync) and v4 (Whisper-LCS matching, wrong
chorus occurrence, noise-merge anchor drops). Apply these on every
future build; they are gates, not notes:

- Prompt-grounded anchoring: the vehicle prompt (BEAT line) is the ground
  truth for what a take sings. A take anchors only to its own prompted
  line, at that line's song position. No cross-line matching, no
  noise-merge dropping of anchors, no shifting a first anchor to a
  visible open mouth — word identity outranks open-mouth state.
- Validate anchor-table indexing before building: anchor indices must be
  raw `take_words` indices, not filler-excluded numbering (v5 caught
  S16/S17/S18 written in filler-excluded numbering and fixed them).
- Never format a possibly-None timeline value in a flag/log line: the
  S21 zero-duration Whisper burst (song words 333–338 all at 205.20)
  crashed the first v5 build on exactly that.
- Freeze frames are selected by frame index, never by time +
  `end_frame=1`: `end_frame` is an absolute stream frame number, so the
  old form selected nothing and the first v5 render lost ~11.8s, shipping
  256.21s of video against 268.01s of audio.
- Enforce exact frame counts per segment before concat: each warped
  segment renders 1–3 frames long from fps-after-concat rounding, and
  that accumulates — the second v5 render drifted +0.99s by the tail
  (S26 vocal 1.05s late; a master frame at song 257.97 showed postvocal,
  mouth closed). Fix: force every intermediate to `round(span*24)`
  frames (trim tail / clone last frame), then re-concat. After the fix
  every vocal start sat within 0.062s of its song position.
- Verify the master the way v5 was verified, never from the cutlist
  alone: real video-stream duration + frame count, per-clip durations
  against cutlist spans, cumulative drift, AND frames pulled from the
  master itself at song word times (scene identity + facing + mouth).
  A cutlist's intended spans are not proof — two v5 renders proved it.
- Disclose the honest limit at delivery: v5 fixes WHICH words are on
  screen WHEN, at frame accuracy. It does not claim phoneme-perfect
  mouths — the generator's mouth lags its own take audio inside takes.

## MV-2 v6 time-ratio rule (2026-11-02) — v5 REJECTED by the user

v5 passed internal word-frame checks and was still rejected on
playback: words with no video covering them, frozen motion, and halted
moments from too-slow time splices. The audit of CUTLIST_V5.json
proved the mechanism, so this rule supersedes v5's warp/freeze modes:

- v5's numbers: 49.56 s of the 268.01 s master is frozen picture
  (36.72 s of pure freeze segments + 12.84 s frozen inside warped
  intervals via the >2.5x freeze branch) — 18.5% still image. Of 270
  warped word intervals, only 68 sit near natural speed (0.80–1.25x);
  74 are slowed 1.25–2.5x, 83 sped 0.4–0.8x, 32 squeezed below 0.4x,
  13 frozen outright. Frame-accurate word placement is worthless if
  the picture between the frames does not move at natural speed.
- TIME RATIO IS A GENERATION CRITERION, NOT AN ASSEMBLY FIX. For each
  candidate take, measure its prompted line against the song line it
  must cover: line ratio = song line duration / take line duration
  (first word onset to last word end, both sides). A take is usable
  only if its line ratio sits in 0.80–1.25 AND its word intervals do
  not need warping outside that band to land. Assembly may trim and
  cut on word boundaries; it may NOT setpts-warp a word interval
  outside 0.80–1.25x, may NOT freeze a frame while words are playing,
  and may NOT stretch, squeeze, or slow a mouth to fit.
- REROLL FOR RATIO. A take outside the band is a generation miss,
  not an assembly problem: reroll it with PACING as the named axis —
  prompt the line faster or slower to match the song slot, shorten or
  split the vehicle line so one take covers what fits the slot, or
  restage the scene around a shorter line. One variable per reroll,
  same volley cap (6 per volley), same two-denied-rerolls
  retirement. Worst v5 offenders, reroll first: S13 (0.34x — a 5.40 s
  take squeezed onto a 1.82 s song line), S23 (0.42x), S10 (0.46x),
  S05 (0.47x), S16 (0.51x), S06/R1 (1.49x/1.81x — stretched, then
  frozen), S08 (1.41x), S18 (1.41x).
- EVERY SONG OCCURRENCE GETS ITS OWN TAKE. A take anchors to its own
  line at its own song position, and that position only. Reused
  footage no longer covers vocal words: a repeated chorus line at a
  later song position needs a fresh take generated for that position,
  not a Chorus 1 take replayed. Reuse is retired as vocal coverage.
  Words with no take singing them in that position are a generation
  gap to fill by firing, never a freeze or a repeat to paper over.
- FREEZE IS BANNED DURING WORDS. Frozen frames are allowed only in
  true no-word windows (instrumental gaps, pre-first-word leader),
  and even there they must read as a held shot, not a stalled video.
  While any word plays, the picture must move.
- MOTION QC IS A GATE, NOT A STILL CHECK. v5's still-frame checks at
  word onsets could not see frozen or slowed motion. v6 verifies the
  delivered master itself across whole vocal segments: sample frames
  through each segment and require continuous frame-to-frame motion
  during words; any frozen run over ~0.5 s during words, or any
  interval playing noticeably slow or fast, is a QC fail and a reroll
  reason, not a disclosed nit. A cut that only passes as stills does
  not ship.
- 10-SECOND-FIT + PROPER CUTS (2026-11-02, user order + triple
  devil's-advocate adjudication, full plan in the MV-2 project
  V6_10S_CUT_PLAN.md). No assembly segment over 10 seconds.
  Hard cut on a word/line boundary only — never mid-word. A song
  line over 10s at natural pace is SPLIT before generation at a
  phrase/breath boundary into sub-slots each under 10s, each with
  its own take. Pacing words are a HYPOTHESIS, not a method: they
  move energy directionally, but no evidence shows a 2-3.4x span
  compression, so a pacing reroll is judged as a selection test,
  and the structural fixes are split/shorter lines, not a third
  pacing rewrite. The band is narrowed with a GREY ZONE:
  clear miss <0.60x or >1.60x = reroll/split; grey 0.60-0.80x
  or 1.25-1.60x = re-measure with forced alignment against the
  known lyric sheet plus ear check on first/last words before
  calling it a miss. Never QC on raw Whisper timestamps alone.
  Per-word warp figures are diagnostics, not gates. Report
  corrections folded in: Kling multi-shot per-shot seconds and
  Seedance 2.5 integer-second timestamps ARE documented (shot/
  beat level only, not word level) — neither changes the
  T2V-only word-timing verdict. FRAME RULE (2026-11-03, user:
  "anything with more frames is good, its less frames thats
  bad"): QC at native fps, not 0.5s samples — count frames
  that actually change INSIDE the vocal span and the longest
  near-duplicate run during the words. Gate (refined volley
  9: fraction alone misranks — S08 t9 is 49% changed but
  mean diff 1.92 with max run 3, moving at half rate,
  while S16 t4 is 29% with mean 0.35, essentially still):
  FAIL if vocal near-dup run >=24 frames (1s) during vocal
  OR vocal mean diff <0.5; changed fraction is a quality
  note, not the gate. The old 0.5s-sample motion gate
  passed frame-poor takes (S16 t4) and is superseded for
  the vocal window. Also check the RAW word list for
  repeat defects: the second-delivery scan flags full-line
  repeats only, so a repeated final word (R4 t4's second
  "done") slips past it — and the scan must check for ANY
  beat-word subsequence recurring after the first delivery,
  not just a full-beat recurrence from the beat start
  (volley 10: S16 t6 re-sang its tail "for a dollar and
  a dime" 5.52-8.04 after a grey first delivery, and S22
  t2 repeated its final "done" — both slipped past the
  full-line scan). A take sings its line exactly
  once, no part of it a second time. SPLIT-HALF RULE
  (volley 12): a zero-word full-clip Whisper result is NOT
  a no-line verdict — S22 t4's full-clip decode blanked on
  loud audio while the 0-5s half decoded the line cleanly.
  Split-half recheck before calling any take lineless.
  Mishear classes normalized before matching: tall=toll,
  told=toll, toe=toll, paid=pay, tell=sell (volley 12).
  Audio-driven lip-sync, Kling
  multi-shot, Seedance timestamps, and performance capture are
  the honest escalation ladder if T2V-only keeps missing; each
  needs its own user go-ahead and is not used by default.

## Text-only prompting discipline (2026-11-04) — adapted timed-plan method for a prompt-text-only backend

Backend reality, stated plainly: the generator takes prompt text (plus an optional still image) only. It receives no audio file, no word timings, no lip-sync parameter, and no duration-forcing signal beyond whatever clip-length controls the tool itself offers. Timed-plan cues — local timestamps, control spans, exact lyric quotes — are therefore directional: they raise the chance of usable mouth movement and roughly correct pacing, but they never guarantee frame-accurate sync, and they never make the generator "hear" the song. The pace floor measured through volley 16 (short slots resisting compression below ~0.44x) is structural for this modality, not a prompting failure to be out-pulled.

- Production bible still mandatory, and it travels into every prompt: named cast with immutable speaker IDs (never remapped), identity locks restated in every prompt, vocal ownership per phrase, forbidden elements, camera grammar. The generator sees no global timeline, so each prompt must be self-contained.
- Cue sheet is a planning artifact, not generator input: build it from measured word onsets before writing prompts, cut only at phrase-safe boundaries, and mark any slot that has hit the pace floor as STRUCTURAL (assembly problem, not another generation pull). Record the duration the tool actually returns for a given request length so assembly math stays honest — measure it, never trust the claimed length.
- Prompt construction, in this fixed order: (1) framing + identity lock first, mouth clearly visible and unobstructed, facing camera; (2) performance window with a local time bracket in whole or half seconds and the exact lyric string, repeated at least twice in the prompt; (3) silent-mouth instruction for every other visible character, in positive phrasing ("mouth remains closed and still for the entire line"); (4) articulation emphasis — clear, open mouth shapes on every syllable, no whispering, no mumbling, visible jaw movement; (5) action ordering — entrances, camera moves, and secondary action only before the first word or after the last word, never stacked on the vocal window; (6) end state — mouth closes after the last word and stays closed, clean held pose; (7) reinforcement near the end restating that mouth movement follows the exact lyric.
- "AT NOT OF" (user standing rule, 2026-11-10): lead every scene prompt with 'at <place>', never 'of <place>' — "iPhone video at a gas station", not "of a gas station". Starting at the place grounds the model as an active participant in the scene rather than a passive observer, and the takes read markedly more real. Good prompting and good grammar are rarely the same — embrace the weird phrasing. Applies to every vehicle prompt: the framing text opens by placing the camera at the place, then describes what happens there.
- Short slots: do not request impossible compression. Ask for the shortest reliable duration the tool actually returns, put the vocal performance in the first portion of the clip, and describe the mouth closing after the last word with the remainder as a held pose or gentle exit. Accept that the clip will be longer than the song slot and mark the excess for assembly trimming or a hard cut. Once the pace floor is measured for a slot, stop pulling on it.
- Multi-character: one primary singer per prompt for reliable mouth activity. Keep any non-singer's mouth explicitly closed and the singer in tighter framing. For alternating lines, generate separate clips — a text-only model has no reliable way to hand off speakers mid-clip.
- Timing-first review after every generation: mouth visibly moving inside the described window, still or closed outside it, identity and framing intact, actual duration measured (ffprobe, not the tool's claim). If the mouth performs a different phrase or stays nearly still, revise the prompt — stronger articulation language, tighter framing, repeated lyric, vocal instruction placed earlier — rather than firing an identical pull. If duration stays systematically longer than the song slot and further pulls do not compress it, classify the slot structural and stop generating.
- Assembly for structural gaps: hard cuts, short cross-fades, or a cut to a non-singing reaction shot or visual accent in preference to stretching or looping a mismatched mouth. The original song stays the master audio under all assembled clips; generated clip audio is discarded. Disclose any remaining micro-gap honestly in the final notes.
- Proof from the 2026-11-04 test: an explicit 9-second request returned a measured 9.000s clip, and a corrected hook prompt that named "including the word baby in the middle and the second time saying toll roads are dumb" produced "Toll roads are dumb" (0-2.32s) followed by "Baby toll roads are dumb" (3.8-6.88s) — the full line, with a gap, not a compression fix. Repeated lyric + explicit completeness wording moves the output; it does not repeal the pace floor.

## What this engine refuses (hard stops)

- A plan from a uniform grid or an unmeasured timeline.
- A SINGING vehicle without performance-window staging.
- A take in the cut without a QC row, or a master with a failed gate open.
- A third reroll of the same vehicle (retire + restage instead).
- Generated audio as soundtrack or timing source; any time-stretch of the song.
- A master in an MP4 container whose audio stream is not AAC (MP3-in-MP4 plays silent on phones — MV-2 2026-11-02, MV-6 2026-11-06). The delivery gate ffprobes codec_name and refuses anything but aac.
- Captions burned into generated footage; text or logos generated inside a clip.
- Licensed characters, plots, dialogue, logos, or real-person likeness for commercial use.
- The peak-tween assembly method, in any form, forever. It produced fake alignment on MV-2 v1 and was rejected by the user.
- Any slow-down warp past 2x slow (playback speed below 0.5x) on any
  interval, any frozen frame while words are playing, and any reused
  take covering vocal words at a different song position. (Per-word
  time warping itself is the sanctioned method since 2026-11-06 —
  see WORD-SYNC; speedups are fine, slowdowns are capped.)
- Stop-start flow: a take that opens on a held still and bursts late, or
  joints that do not line up frame-to-frame (see CONTINUITY METHOD).
  A master that reads still → burst → still fails even if every word lands.
- A hard jump cut inside a lyrical passage, or a closed-mouth cover under a sung line. Both produced the MV-5 v2 playback rejection (2026-11-06).
- Slopcannon's name, cannon branding, contest/merch mechanics, wiki text, prompts, or UI — the workflow is rebuilt, the brand is not.

## Alternatives for better results

- If a track is short, a single volley may cover the whole song. Say so in the plan instead of padding scenes.
- If a scene keeps missing on the same axis, restage it from scratch instead of rerolling the same vehicle a third time.
- If the user names a character, a setting, or a story beat with the track, that direction outranks the defaults for that track only.
- If the media tool ever accepts audio input, the Meyer black-frame audio-driving method becomes available and replaces prompt-steering for sync — until then, prompt-steering + coverage budget is the whole sync story. A MuseTalk/LatentSync repaint test on one flat-cartoon take is the other future path; it needs user approval for GPU/cloud spend and is not built.

## Text-only operating discipline — 55-rule fold (2026-11-04), research adjudication, and warp-rescue method

This section folds three things into one mandatory discipline: the user's 55 text-only instructions (2026-11-04), the triple devil's-advocate research adjudication (report at `research_notes/text-only-sung-timing-devils-20261104-0030/report.md`), and the warp-rescue method proven on MV-2 v6. Where this section and an older section disagree, this section governs for text-only work. Nothing here is copied verbatim from any third-party skill; mechanics are adapted into WuBu's own wording.

### Production bible and cue sheet first, always

- Before any scene prompt is drafted, write a one-page production bible locking character names, immutable speaker IDs (LEAD=S1 and so on, never remapped), identity features, camera grammar, and forbidden elements.
- Build an internal word-timed cue sheet from measured song word onsets before writing prompts, even though the generator never sees it. It exists so local timing language is better and phrase-safe cuts can be found. Output the full timed plan JSON before writing individual prompts.
- Never plan a scene boundary through an intelligible word or held note. Land every cut on silence, breath, or phrase end, and document the choice. In the timed-plan beats, keep the H3-style span and the silent-mouth sentence so the prompt step has a clean source to copy from.
- Keep all local timing language in one format (`from X.X to Y.Y seconds`, whole or half seconds only) because the text-only model has no sub-second awareness.

### Prompt construction, in fixed order

Every singing prompt is fully self-contained — the model has no memory of previous prompts or of the global song — so restate identity, framing, and vocal ownership in every single prompt:

1. Framing + identity lock in the first sentence: face and mouth constraint before anything else. Medium close-up or tighter, mouth unobstructed, facing camera, head movement restrained. Restate the full identity lock (face shape, hair, wardrobe, signature prop) every time; consistency degrades faster than length hurts.
2. Performance window, not a vague "sings": `From 0.0 to 3.2 seconds LEAD (S1) sings clearly and articulately, mouth opening and closing on the words "exact line".` Put the exact lyric string in quotation marks at least twice per prompt — once early, once near the end. For completeness-critical lines, name every required word and every repeat explicitly ("including the word baby in the middle and the second time saying…") — the 2026-11-04 hook proof shows this moves completeness, not pace.
3. Silent-mouth sentence immediately after the vocal window for every other visible character, in positive phrasing: "mouth remains closed," "mouth stays closed and still," or "remains silent." For a character that must stay silent, repeat the closed-mouth instruction in both the middle and the end of the prompt. One primary singer per prompt; never ask one prompt to switch speakers mid-clip. When two characters share a frame, keep the non-singer in softer focus or slightly behind and restate the closed-mouth rule twice. For instrumental or non-singing sections, write "mouth remains closed and still throughout" so the model does not invent singing.
4. Articulation clause, always: "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth." Ban "whisper," "mumble," "hushed," "softly," and "under breath" from singing prompts; use "clear," "open," "articulated," and "visible jaw movement" instead.
5. Action ordering: any entrance, camera move, or secondary action goes before the first word or after the last word, never stacked on the vocal window. Never stack a loud described event (splash, impact, shout, object interaction) on a vocal window — the model generates sound for the event and the mouth follows that instead of the lyric. Use "steady camera" or "locked-off camera" unless a deliberate post-vocal move is required.
6. End state + reinforcement: "After the final word the mouth closes and stays closed for the remainder of the clip," plus a stable end pose so assembly trimming has a clean frame to cut on. Close with the forbidden checklist as a negative list: "no text, no logos, no extra limbs, no morphing."
- Positive anatomy language only ("one smooth head, two eyes, normal human mouth"); avoid negative phrasing the model may invert. Limit cast per prompt to characters that must be visible. Carry one continuity anchor (same lighting direction, same background element, same wardrobe state) into consecutive prompts. For turnarounds or over-the-shoulder shots, add "seen from behind, back to camera" when the reference is front-facing. If a wide group shot is required, accept readable individual mouth sync is impossible and plan it as non-singing or as a cutaway.
- Short slots: request the shortest reliable duration the tool actually returns (measured, never trusted from the tool's claim) and describe the excess as a held closed-mouth pose or gentle exit. For very short fragments, expand the held pose rather than forcing the model to finish faster. For structural slots, write the vocal into the earliest portion of the clip and the rest as a static or gently exiting closed-mouth pose that trims cleanly. If the tool offers a duration parameter, request the shortest value that has previously returned a usable clip and describe content to fill exactly that length. Document the tool's actual minimum reliable generation length and use it as the hard floor for slot planning.

### Vehicle template — kinds, footer, macros, pilot (2026-11-13, loop 3 measured + survey + probes)

Every vehicle declares its kind, carries the prohibition footer, and
reuses macro-managed identity — measured on slopcore's PROMPTS.md
(101 prompts, 2026-11-12): kinds lips 8 / motion 44 / insert 49,
{END} footer on 91/101, timed beats on 100/101. The transfer is
structure, not length: slopcore prompts are NOT short (median 158
words macro-expanded) — the template change stops appearance
restatement from eating the vehicle budget; it does not impose a
word-count mandate. The short-vs-long A/B (survey §7 #1) is unrun;
validation bar is the next volley measured against the MV-14 baseline
(65/65 KEEP, 7 REJECTs, 5 of them G2 subtitle failures) — pass is
KEEP rate held + G2 subtitle failures down.

- KINDS. `lips`: the singer performs on camera; the vehicle names the
line and the mouth rule. `motion`: nobody sings; the vehicle carries
the action on the song's beats. `insert`: a still-first-frame plate,
silent — the plate is the exact first frame. The kind sets plate +
mouth rules; a vehicle that does not declare its kind is not a
vehicle.
- {END} FOOTER. Every vehicle ends with the prohibition footer,
verbatim: "One continuous shot, no cuts. No text, letters or logos."
Plus the survey #3 block: "No on-screen text, no subtitles, no
captions, no morphing, no duplicate props, no camera shake."
(MV-14: 5 of 7 REJECTs were G2 subtitle failures — the footer is
aimed at those.)
- ROLE SENTENCES (learn-deeply 2026-11-27). Every image entry in an
interleaved call carries a role sentence in the adjacent text —
"Image 1: identity — [name]. Image 2: world — [set]." — one job
per image, never two. Our tool has no role fields and no @tokens;
the role sentence is the portable version of the factories'
reference-role systems (MiniMax H3's documented per-image pattern;
Flick's one-job-per-reference rule). Log role sentences in take
telemetry until their adherence effect is measured (video-api-mastery
keeps the measurement status).
- MACRO-MANAGED IDENTITY. Character and room are written once per
project (identity macros in the project record) and expanded into
every vehicle — never restated in full per vehicle. Appearance
restatement is what inflates vehicles; the macros are what keeps
them tight. SUPERSESSION (2026-11-22): for a character carried as
a real person's likeness, the compact macro is superseded by the
full affirmation canon block, which IS restated in full in every
vehicle — drift lives where the description is silent (MV-29
likeness lab). See CONFORMANCE + ADHERENCE (2026-11-22).
- PILOT PATTERN (volley-0). Before any 6-video volley, fire three
test clips on the new template (the pilot) — burns 3 of the budget
to save the other 3 from a template error. Slopcannon's volleys fire
6 cold; slopcore's intake runs a pilot first.
- ASPECT LINE. Whenever images are attached, write the aspect as
"in exactly 16:9 aspect ratio (landscape)" — bare "16:9" loses to
attached images (probe P2 returned 1152×768 3:2 despite "16:9" in
the text; survey §7 #4). Exact hue does not reliably carry by name
(magenta returned purple); when hue matters under an aspect
conflict, put the TEXT FIRST — text-first held magenta at 20.31%
where image-first lost it to 0.11% (probe P5).
- DURATIONS. Request 5 or 10 seconds only. Durations quantize to
{5, 10} on the current tool: "exactly 7 seconds" returned 10.000s
(probe P4, 2026-11-12). Cut in assembly for anything else. 15s/20s
untested.
- DIALOGUE BUDGET — RATIFIED (learn-deeply 2026-11-27). One line
per clip; spoken (non-sung) content budgets ~13–15 words per 10 s
unit, spelled non-lexical sound included. This changes nothing:
our F-25 cap in the episode pipeline already sits at the
factories' measured budget (Veo guidance 12–15 words per 8 s
clip; fruit-drama tutorials one sentence per 5–8 s clip). The
ratification is recorded so the cap is defended by outside
evidence, not habit.
- LOOK BLOCK (2026-11-13, taste research — name the hardware, not
the vibe; vague adjectives "cinematic / moody / atmospheric" are
banned as the ONLY style language). After the action text, every
vehicle carries, in fixed order (keep the whole block ≤40 words):
(1) LENS + TEXTURE: "Shot on 35mm film, [28mm|50mm|85mm] lens,
[shallow depth of field, background dissolving | deep focus, sharp
foreground to horizon]. Texture: visible fine 35mm grain, slight
falloff toward the corners." Focal defaults: 35mm journeys/montage,
50mm performance, 85mm singing close-ups. (2) THREE-LAYER DEPTH:
"Foreground: [object/texture within ~1m of lens, slightly soft,
5–15% of frame at an edge/corner] — Midground: [subject + action] —
Background: [world, with one readable event or light change]." A
vehicle naming fewer than two layers is rejected at plan review.
Subject on a thirds intersection, never dead centre except a
deliberate formal/confrontation beat; horizon on a thirds line,
never mid-frame; declare any empty area meant for kinetic type.
Frame-within-a-frame at least once per 10 s beat in montage
sections. (3) ONE MOTIVATED LIGHT: exactly one named key source +
its in-frame motivation + direction + contrast, e.g. "Key: low warm
sun through the window at frame left, 45° to subject, 8:1
chiaroscuro, no fill." Contrast ~2:1–4:1 for comedy/pop brightness,
≥8:1 dramatic; EYES RULE — the key must leave both eyes readable;
singing takes default to Rembrandt/loop lighting, full chiaroscuro
is for montage/non-singing slots only. (4) PALETTE LINE: "Palette:
[2 primaries max] + bone + ink; accent [colour] on ≤10% of frame
area (one prop / one lamp / one garment detail)." One warm accent
per cool shot and vice versa. The PLAN carries a SECTION COLOUR MAP
(verse cool/desaturated, chorus warm/saturated, bridge colour-shift
not set-shift; Kelvin band stated when the section's emotion turns:
warm 2000–3500K, cool 5000–10000K). Never generate grey/monochrome
refs or takes — colour lives in the ref, the grade lives in post.
(5) POSE SILHOUETTE SENTENCE: "Pose: [one verb + one shape]" —
limbs separated from the torso, head clear of the shoulder line; no
"standing and singing" (a standing figure's silhouette is a
rectangle). POSE-AS-CUT: at each 10 s boundary the pose changes
while the world changes around it — the cut hides in the pose
change. (6) ONE MOTIVATED MOVE: move + reason + reveal, e.g.
"Camera: slow push-in over 10s, closing on her face as she realises
— reveals the [carry] glowing behind her, 50mm." No vehicle names
two moves; no "slow zoom" (a push-in is the honest version). Move
vocabulary: singing close-up = locked-off or slow push-in ONLY;
journey/montage = tracking or pull-out; hook hit = push-in landing
on the downbeat; transition = whip pan (the blur hides the cut —
pairs with the two-image morph, which is STAGED as the transition:
the carry crosses the lens or passes behind the subject across the
0.5–1.0 s morph; never ask the morph to be invisible, and cut ON the
morph landing in assembly, never hold on the end-anchor frame). A
locked-off take must carry INTERNAL motion (subject moves, light
changes, crowd crosses) — locked camera + still subject is the
halted-photo failure, not a style. (7) STABILITY BLOCK (positive
phrasing — the tool has no negative-prompt field; exclusions are
written as positive stable states): "Same face, same proportions,
same [canon traits] throughout. Hands relaxed, fingers together, at
rest or holding [one named object]. Locked camera, lighting and
background unchanged." STAGING BANS (checkable): no open hand
mid-gesture toward camera; no fingers spread; no hand gripping +
turning + face acting in one take; no rapid expression change in a
singing take; no extreme close-up of a face in motion (medium
close-up is the safe floor); never two hard problems in one take
(face acting + hand interaction + camera move — pick one).
BACKS-TO-CAMERA IS FIRST-CLASS COVERAGE (MV-14 crowd precedent):
backs, profiles, hands-on-objects, over-the-shoulder for any slot
where the face is the risk; a mouth that can't be trusted is never
shown — kinetic type carries the line. Portrait/close-up vehicles
add: "skin pores and stubble visible, uneven skin tone, fine lines,
soft natural light from one source." REF QC (before a still enters
a vehicle): SILHOUETTE TEST — threshold the ref to solid black at
~120 px wide; if the character/prop isn't identifiable, re-generate
the ref; COLOUR CHECK — the ref visibly contains the palette
accent. CASTING: for each character, generate 3 silhouette-distinct
directions as stills first (turnaround + one action pose + face
sheet) and pick by thumbnail readability.
- LOOK LINE (learn-deeply 2026-11-27). One verbatim LOOK LINE per
world, pasted unchanged into every vehicle of that world — the
LOOK BLOCK above is how the line is built; this rule is that it
is never re-paraphrased per vehicle. Where worlds alternate
inside one piece, each world also carries a hex palette object,
the palette switch carries the world switch, and one hex rhymes
across worlds to bind them. (Measured: one look line reused
word-for-word in 196 of 254 video prompts in the Flick corpus;
paraphrase is where look drift lives — flagged in our own
practice since 2026-11-15, now law.)
- POST TEXTURE PASS (assembly, 2026-11-13, taste research): after
grade/match, apply fine monochrome grain weighted to
midtones/shadows (invisible on a still at normal viewing distance,
obvious when toggled off), a fraction-of-a-stop vignette centred on
the optical centre, saturation −10–15%, blacks lifted slightly —
the SAME grain profile on every clip in the cut. Judge grain on the
final export at phone size, never on a 480p preview; keep it light
for the ≤50 MB chat copy.

### Transliteration prompting (2026-11-24, msg 942 — standing)

- SUNG LINES ARE WRITTEN PHONETICALLY IN THE VEHICLE, spelled as
  performed, not as spelled. The generator performs what it can
  pronounce; orthography that fights the performance (silent
  letters, checkpoint-sensitive spellings, blended hook lines)
  costs takes. Respell consistently per recurrence — the same
  word gets the same transliteration every time it appears in
  the project.
- THE TRUE LYRIC SHEET STAYS THE SOLE AUTHORITY. Transliteration
  lives only inside prompt text. QC, take ASR (G7), captions,
  and the plan all resolve against the sheet's true wording —
  a take is never passed or failed against its own respelling.
- LEDGER EVERY FIRE'S TRANSLITERATION. TAKE_HISTORY records the
  respelled line as fired, beside the sheet line it carries, so
  the effect of each respelling is measurable across volleys.
- PROVEN CARRIAGE (MV-33, 2026-11-24): a checkpoint-sensitive
  line refused in standard orthography landed as a KEEP when
  carried by transliteration only; MV-34's hook lines landed the
  same way ("Jensun's back" performed back as "Jensen's").
  Transliteration is a carriage route, not a euphemism pass —
  where a line still refuses in every carriage, it settles as a
  designed cover (picture only, track audio sings the words);
  never fire the same refused text a sixth way.
- PRINT-SUPPORT NOTE (brainrot-prompting 2026-11-27):
  transliteration as a REFUSAL-EVASION technique has zero
  published evidence — phonetic respelling appears in the
  published literature only as a voice/performance technique
  (Velora, KursVideoAI), never as a moderation finding. Its
  standing here rests on our own measured carriage results
  above (MV-33, MV-34), not on print; do not cite published
  support for the evasion claim.

### Timing-first review, revision rules, and winning patterns

- Review in this order: (1) mouth visibly moving during the described window, (2) mouth closed outside it, (3) identity, (4) actual measured duration (ffprobe, not the tool's claim). Record duration, song slot length, and ratio in every status update so pace-floor decisions stay data-driven.
- If the mouth stays nearly still, revise by moving the vocal instruction earlier, repeating the lyric a third time, and strengthening the articulation clause before any re-roll. If the mouth performs a different phrase, treat it as a prompt failure and rewrite — never re-roll identical text.
- Keep a running "winning prompt patterns" list inside this skill and a per-character reusable vocal block extracted from every successful singing take; later scenes inherit the phrasing that actually produced the strongest mouth movement.

### Structural-slot rule (pace-floor classification)

- Document the measured pace floor for the current tool (MV-2 through volley 16: ~0.44x on short slots). A slot becomes STRUCTURAL when it has hit that floor on pulls along different axes (GAP-B 0.438x, S11 0.439x after restage), or when the warp arithmetic fails: slot ratio x 1.5 still below 0.80 (S12: 0.258 x 1.5 = 0.387; S11: 0.439 x 1.5 = 0.659).
- Once structural, the slot leaves the generation queue immediately: no re-fire, no third same-vehicle pull, no warp beyond the cap. After two failed compression attempts on a slot, stop generating and write the assembly treatment instead. When research or prior volleys have already established a structural gap, lead with the assembly plan rather than proposing another generation.
- Record the classification, the arithmetic, and the assembly method in the slot's QC row.

### Warp-rescue method (sanctioned rescue for held greys)

- Held greys (ratio 0.60–0.80 or 1.25–1.60) may be rescued by a bounded whole-clip warp (video + audio) of at most 1.5x, warped to the band edge, with the lyric-sequence gate, ratio gate, and frame gate all re-run on the warped output. Warping or freezing to manufacture coverage from a clear miss stays out; the viewing-cut fallback stretches were a user-ordered exception with disclosure, not QC passes.
- Adjudication precedents: when Whisper onset/end disagrees with deterministic warp math, the frame-gate vocal window wins; the done→dumb normalization is an established class (a take heard as "done" for a "dumb" slot may stand, recorded as such); onset re-measurement from visual + acoustic evidence (mouth state + RMS jump) is accepted (GAP-C, hook opener); scaled-ratio confirmation per the S09 precedent is accepted (GAP-D, GAP-E, hook opener) when the warped boundaries match the scaled span within ~0.08s.
- Usable band 0.80–1.25 remains the GENERATION criterion (a take whose
  line ratio sits in band needs little or no warp). ASSEMBLY placement
  is per-word time warping (user law 2026-11-06): speedups unrestricted
  (disclose), slowdowns capped at 2x slow. Any freeze during words and
  any reused take covering vocal words at a different song position
  remain banned.
- (2026-11-22, lipsync fix wave: a rescue warp on a sung span
renders through the frame-map renderer (Stage 6); the 1.5x
bound, the band-edge target, and the re-run gates are
unchanged. Audio-side time-stretch of the TAKE's audio —
WSOLA / rubberband / phase vocoder — is not a sync treatment
and is never used: the take's audio is never heard, so there
is nothing to move. Its only lesson is calibration: WSOLA's
independent ±15–20% comfort band lands on the house's
measured 0.80–1.25 picture band — two unrelated measurement
programs agreeing is what a cap should look like.)

### Assembly coverage taxonomy for micro-gaps

- Hard cut on a word, phrase, or beat boundary (1–2 frames early on the beat where it helps the cut feel locked). When the tool returns a clip longer than the song slot, plan a hard cut or short dissolve at the last clean closed-mouth frame rather than time-stretching.
- Cutaway / insert / B-roll for a missing or failed word: brief, purposeful, then return to the performer. The untouched master audio keeps singing while the picture looks elsewhere; the audience hears the word without needing to see a mouth form it. Never use cutaways as a crutch for a whole section.
- Reaction shot as the honest alternative to a fake mouth: a listening or reacting face (with its own motion — a turn, a glance, a gesture, not a frozen face) while the line continues. Prefer cutting to a non-singing reaction shot or visual accent over looping a mismatched mouth to fill a micro-gap.
- Picture offset of a few frames around a lyric boundary with the master audio untouched. This is explicitly NOT a literal J/L cut — the song is never split — only the picture change may lead or lag the boundary by a few frames, never seconds.
- Visual accent on the stressed word (a cut, a gesture, a camera move on its beat) so the edit carries the accent the mouth cannot. Fast cutting never makes a mouth faster; keep one readable idea per short shot and anchor back to the performer's face between covers. A held pose in moving footage (posture held while camera, breathing, and background motion continue, so frame difference stays non-zero) is allowed; a freeze frame (one frame repeated, motion stopped) during words is banned.

### Edit rule — cutting (user law 2026-11-06, from the MV-5 v2 playback verdict; applies to all MVs and to MV-3)

- Lyrical portions are cut SUSTAINED: hold one continuous picture per singer-passage; cut only where the singer changes or the scene changes. No per-line chopping inside a take, no donor-tail inserts mid-passage, no freeze-leader gaps that read as jumps. Warp, don't cut. A hard jump cut (same angle, same subject, re-cut mid-line) is jarring and banned in lyrical portions.
- Fast cutting belongs ONLY to beat-matched montage: cutaways, refrains-as-montage, and fast back-and-forth sections (rap/bridge). Cuts land on the beat, one readable idea per short shot, anchor back to the performer's face between covers.
- A sung line gets a SUNG picture: the character who sings the line must be shown singing it. Never cover a sung line with another character's mouth, and never cover a sung line with a closed-mouth reaction shot. Reaction/cutaway covers are for silence and gaps only.
- Fast alternating lines (rap/bridge, ~1s per line) are a montage problem, not a per-line generation problem: fire a volley of montage clips (6) staged for alternating energy and beat-matched cutting, instead of asking the model to sing one line per take. The pace floor (~2.5s/line, measured volleys 12/13) makes per-line generation for ~1s lines structural by definition.
- After assembly, run one final pass checking only mouth state at every cut point to avoid closed-to-open or open-to-closed pops.

### Captions, honest language, and the assembly map

- Captions are a subtitle track from measured song word times, using performed words where sheet and performance differ — never a take's generated audio, never the sheet where it differs. Form: line block + per-word highlight. The full line block stays on screen for the line's duration while only the highlight moves at sub-second speed; each word highlights 2–4 frames early. Word-pop (each word appearing alone) is not used for fast fragments. Covered words are still captioned on song time; the caption is the lyric track, the picture is coverage.
- Never claim frame-accurate lip-sync in any status report. Use "directional mouth movement roughly occupying the described window." The final assembly runs under the original master song audio only; generated clip audio is discarded.
- Write assembly notes that honestly disclose every remaining micro-gap and why generation could not close it. End every production with an assembly map listing each structural slot, the chosen generation take (or lack of one), the planned cut strategy, and an explicit disclosure of any remaining micro-gap. Disclosure belongs in the delivery note, never as an on-screen disclaimer.
- A slot covered by cutaway or reaction still gets a QC row recording the method, the caption timing source (song times), motion checks on the cover shots, and an explicit "not a mouth-sung slot" flag, so the cutlist never implies a sync that was not delivered.

### Prompt-only ceiling (say this plainly, every time it matters)

- No vendor publishes a word-timing input or a lip-sync accuracy figure for prompt-only generation. SlopCannon's native timed plan pairs with server-sliced scene audio, which this adaptation does not have — it proves the discipline (cue sheet, control spans, performance windows, silent mouths), not that prompt text alone anchors timing. Documented native durations are discrete or integer seconds, so short slots are excerpts or trims from longer takes, never native generations at exact length. "Singable" here means a mouth visibly forming approximately the right word sequence at approximately the right time under a master-carried soundtrack — not phoneme-accurate, word-onset-accurate, or pace-accurate singing. Repeating the exact lyric in a prompt is supported for word accuracy; no public doc says repetition changes pace or onset — that part is a WuBu heuristic with empirical support (the 2026-11-04 hook test), not a documented control.

### Repaint-test protocol (future, gated — NOT built, NO spend without user go-ahead)

- If a repaint lane is ever approved, the test is a TWO-HORSE
test (amended 2026-11-22, lipsync fix wave): one short,
front-facing, face-visible FLAT-CARTOON take repainted to its
isolated vocal slice (phrase by phrase, never the full mix),
then word-checked by ear/Whisper plus the frame gate, on a
sung line (not clean speech) — LatentSync 1.6 vs OmniSync.
Why two horses: LatentSync leads published sync (Sync-C 8.9
on HDTF, Apache-2.0, 512×512 face region, 18 GB VRAM) but
its generation success on STYLIZED characters is 35.56%
against OmniSync's 87.78% (AIGC-LipSync benchmark) — for our
cast the stylized number, not the headline metric, decides.
OmniSync's code license must be verified from its repo
BEFORE the test (unverified in the 2026-11-22 pass).
MuseTalk 1.5 is the compute fallback only (MIT, ~256px face
region, real-time) and only with vocal-activity gating — its
silence-test score is 0.68, i.e. it mouths through non-vocal
spans. LICENSE DISQUALIFICATIONS for any shipped path:
Wav2Lip (non-commercial), VideoReTalking (CC BY-NC-SA 4.0),
Sonic (non-commercial weights; also a photo animator, not a
repaint). SadTalker is image+audio only — not a repaint.
InfiniteTalk is Apache-2.0 but re-renders the whole
performance at 14B compute — not a first test. Preconditions
unchanged: visible face every frame, no mic/hand occlusion
of the mouth, a vocal stem (not a full mix) where the source
requires one. Side angles, fast-speech jaw lag, and music-bed
audio all degrade results. Plausibility order unchanged:
GAP-B, then S12, then S11; S02 stays covered regardless
unless a test specifically proves sub-second viseme
discrimination. A failed singing test closes the backend
thesis for that slot even though the input channel is
correct. What a pass changes: structural sung slots gain a
third treatment — warp the greys, repaint the structural,
cover only what fails both.
- Record corrections: Runway's standalone Lip Sync tool availability is CONFLICTING in secondary sources (described as existing vs retired 27 May 2026 in favour of Act-Two) — treat as UNCONFIRMED pending Runway's own current docs, never list it as an available fallback. The Bone snail post / "99%-from-90% lipsync" claim remains UNVERIFIED across all researchers — never cite it as fact. The Runway MCP connector exists but is NOT connected; it is a route to generation models, not a lip-sync repaint endpoint, and connecting it would be a separate credit-spending route needing its own go-ahead.

## CONFORMANCE + ADHERENCE (2026-11-22) — affirmation canon, stills-first likeness, panel sheets, exaggeration physics, block diagnosis

Folded from the prompt-arts + reference-adherence research wave
(aggregate: `research_notes/slopcannon-prompt-arts-20261122/AGGREGATE.md`,
rules R1–R34 with sources) and the MV-29 LIKENESS LAB CONFORMANCE
LEDGER (2026-11-22), whose findings are ground truth wherever the
research and the lab disagree. User law behind it: msgs 851/852
(work harder for conformance — verbose, thorough statements and
affirmation), 856 (race and nationality are load-bearing
description), 858 (exaggeration law), 861 (stills-first adherence),
863 (harvest 3–5 references per person), 864 (panel sheets). This
section governs any character carried as a real person's likeness,
and its identity-text rules (canon structure, keep/avoid layer,
drift repair) apply to original recurring characters too.

### The affirmation canon (identity text)

- ONE FROZEN BLOCK PER CHARACTER, PASTED VERBATIM INTO EVERY
  VEHICLE. Fixed internal order: medium/style → age + ethnicity/
  origin + skin → face structure → hair shape → signature detail
  AND its location → accessory → wardrobe top-to-bottom (materials,
  cuts, lengths, colours per garment) → footwear → signature prop.
  Labeled per-feature paragraphs of positive declarative statements.
  Counts, sides, and measurements are stated, not implied
  ("exactly two…", "her own LEFT ear", "about 4 inches above the
  knee"). Near-miss alternatives are named inside the affirmation
  ("It's not navy or sky blue"). Signature anomalies are affirmed,
  never apologized for. The medium/look is affirmed as part of
  identity ("Photorealistic… warm golden light, gentle film
  grain"), closing with an overall-feel sentence. The block is
  version-locked: never paraphrased, never split, never trimmed
  because a feature is invisible in this shot — it rides into hand
  close-ups and crowd shots alike. Conformance is saturation.
- NAMING PROHIBITION (practice stands; the causal finding is
  DEMOTED to hypothesis, 2026-11-22 refusal-learning wave). A
  real person's proper name NEVER appears as a visual identity
  claim in a prompt: no "a cosplay portrayal of [Name]", no
  "looks like [Name]" hedge — a name inside a hedge is still a
  name in the text. The prohibition stays as practice: names in
  prompt text are an externally documented, independent text-side
  tripwire, and keeping them out costs nothing. But the lab
  evidence that naming CAUSED the two lab refusals is n=2 and
  fully confounded (those fires also introduced the affirmation
  block and a new prompt shape, and the Huang fire's still was
  already QC-flagged defective) — the refusal-learning telemetry
  (research_notes/refusal-learning-20261122/03_telemetry.md §2(1))
  grades the naming finding UNRESOLVED, not ground truth. The
  A/B fires LAB-DARIO-2 / LAB-HUANG-2 (AB_PLAN.md in the same
  directory) decide it. The name lives
  only inside sung lyric lines, where the song puts it, and in
  project paperwork. The generic frame ("for an amazing television
  show") is staging, not wording: it shapes what the output looks
  like and is never relied on as a filter pass. PRINT-SUPPORT
  NOTE (brainrot-prompting 2026-11-27): cosplay framing as a
  refusal technique has ZERO published evidence — no guide,
  vendor doc, or audit in the 2026-11-27 research wave supports
  it. It stands on user law (msg 665) and our own telemetry
  alone; never cite print support for it that does not exist. Original fictional
  characters may carry a name heading on their canon block; the
  prohibition is about real people's names.
- DESCRIPTION COMPLETENESS (msg 856). Race/ethnicity AND
  nationality are stated in the block, verbosely, with context —
  AND decomposed into the visible facts the model can draw (skin
  tone, hair, eye shape, bone structure, build): the origin word
  anchors the cluster, the features do the drawing. Age is a
  stated grown-adult number/range. The word "young" is banned;
  every canon carries a per-character banned-word list (words
  measured to cause drift). Lab status, stated honestly: the
  race/nationality amendment is applied but its conformance effect
  is UNTESTED, and a bare phrase alone showed no differential
  block effect in the lab's sample of two — the statements stand
  on user law, and their effect is measured by the lab resume
  recipe, never assumed.
- ADULT-AGE ANCHOR + YOUTH-CODED-WORD STRIP (brainrot-prompting
  2026-11-27 — Paintbrush, SpicyLab): the lexical half of the
  ADULTS ONLY law. State adult ages plainly AND strip
  youth-coded words entirely — girl / teen / young / youthful /
  petite / school / dorm and their kin never appear in a
  vehicle, because an age number does not launder youth-coded
  styling: the styling words are what the check reads. Watch
  Scunthorpe collisions too — innocent compounds containing a
  flagged substring ("cocktail dress", "peacock-feather fan",
  "shiitake mushrooms") trip the same filters; respell or
  rephrase the compound, never argue with the check.
- KEEP/AVOID LAYER. On top of the block, an always/never layer
  rides in the same vehicle: "Outfit, always the same:" …
  "always SOLID GOLD, never black or silver" … "Always photoreal,
  never cartoon." A default-expression rule with explicit
  exceptions ("deadpan by default; he smiles only when the scene
  says so"). Left/right anchors stated in words (watch LEFT
  wrist, ring RIGHT hand) to pre-empt mirror drift. Deliberate
  variants are declared as NAMED alternates so a variation never
  becomes uncontrolled drift.
- DRIFT REPAIR = ADD THE MISSING AFFIRMATION. When a feature
  drifts, the diagnosis is "the block is silent there" — the lab
  verdict on MV-29's shipped stills: every omitted feature
  (curl length/density, face roundness, cheek fullness, jaw
  softness) drifted; every stated feature landed. The fix is a
  new positive statement at the head of the canon, never a
  negative: "not X" appears nowhere in either published
  conformance system.
- IDENTITY SATURATES; POSE AND MOOD DO NOT. The canon is identity
  only, once per prompt. Pose locks and mood adjectives pasted
  into every take froze the performance in the documented case
  (an upright-head lock read as stiffness; repeated mood words
  read as menacing). Movement and feeling are written per-shot as
  visible actions.
- DISTANCE-SCALED CANON. Full block for close/medium shots; a
  ~25-word short form for full-length/wide shots (the full text
  makes the model crop into a close-up whatever the framing
  says). In a video vehicle carrying an image reference, the
  re-assertion compresses to a 3-feature face triad ("with her
  black bob, clay-orange streak and headset microphone").
- BOOKEND + NUMBERED REQUIREMENTS. Full block up front; a
  compressed re-affirmation as the closing line ("the same woman
  — [2–3 load-bearing features] — throughout"); likeness vehicles
  close with a numbered requirements list: identity kept exactly
  as referenced throughout, ONE character only (no twins,
  doubles, or second figure), natural anatomy, and the anti-text
  requirement. This rides alongside the {END} footer, which is
  unchanged: the footer is measured house law (MV-14's G2
  failures), and every ban that matters is paired with the
  positive statement of what IS there — exclusions beyond the
  footer are failure-specific, added against an observed failure,
  never stacked speculatively.
- SECTION-REVIEW. Every long vehicle is read in small sections
  before firing. Unreviewed sections are where the failures hide;
  length is the method, so review is the discipline.

#### PILOT — identity block re-spec A/B (brainrot-prompting 2026-11-27, S4)

DOCTRINE CONFLICT, stated plainly: published practitioner
sources (Elser, Razi, Castaly, DreamDrive) hold that exhaustive
identity prose can CONTRADICT the reference pixels and get
read as a remix instruction — the opposite of this canon's
measured verbose-affirmation doctrine (msgs 851–866), which
stands untouched until this pilot decides. The pilot class:
an identity block re-specified as 5–7 NON-NEGOTIABLE ANCHORS +
character-specific negatives + one scale/relationship line,
pasted verbatim, never retyped. PROTOCOL: the same scene is
fired both ways — canon block vs re-spec block, same stills,
same staging — and every paired fire is ledgered with land
rate and likeness grade per class. DECISION RULE: whichever
class wins on ≥6 paired fires becomes the default; until then
the canon above governs every production fire, and pilot fires
are experiments, not remedies (same exemption class as the
refusal-learning A/B plan).

### Stills-first adherence (the image stage carries the face)

- PIPELINE ORDER IS LAW (msg 861): casting test → locked sheet →
  one approved first frame per shot → video animates approved
  stills only → a small pilot of test clips before the main run.
  Adherence is won in the stills, never in the video. This
  composes with the CONTINUITY METHOD: the approved still is the
  take's first frame; chaining and resume work from there as
  before.
- FIX THE STILL, NOT THE TEXT (lab ground truth, independently
  confirmed in the field as "fix the source, not the frame"). A
  defect baked into a conditioning still — MV-29's REF_HUANG
  lapel-mic blob and film-frame border — survives every vehicle
  that describes it away. Regenerate or edit the still before the
  volley; correct a plate with an image edit, then re-make
  everything downstream of it; never patch video frames and never
  expect vehicle text to patch a still.
- THE ORIGINAL PHOTO RIDES ALONGSIDE ANY GENERATED SHEET
  (brainrot-prompting 2026-11-27 — Starrd, paid-render data). A
  generated sheet or panel RE-RENDERS the person; conditioning
  on the sheet alone makes the video render a drifted
  intermediate of an intermediate. Wherever a generated sheet
  is fed, the original harvested photograph is fed with it, so
  the model always has the un-rendered source to anchor to.
- MODIFY, DON'T REGENERATE. The storyboard frame is an EDIT of
  the approved character into the generated world: frame first,
  sheets after, "Keep this photograph exactly as it is… Change
  only the head and face, to match her in the references" — one
  change per edit round, under an explicit KEEP / CHANGE / SCOPE
  list, the KEEP block copied forward unchanged. Close-ups are
  edits of their wide frame; last frames are edits of first
  frames; crowds are added by edit, not generated into the plate.
  If features drift after many edit rounds, restart from the
  original photo, not the latest result.
- PLATE PRE-FLIGHT. Before any plate feeds a video: signature
  details present and on the correct side, adult face, natural
  anatomy checked at 100% (a thumbnail hides a third arm), no
  text, not a near-duplicate of a plate already used.

- IMAGE-IN-IMAGE MOTION (2026-11-24, msg 938 — the panning-photo
  verdict, restated as doctrine). The failure the user rejected
  was never the stills — the stills were exactly what he wanted
  to see moving; the failure was motion prompting that treated
  the photo as a backdrop to pan across. Once a good still
  exists, KEEP IT AS THE IMAGE and prompt the motion as
  image-in-image: "make this image move" plus the direction of
  motion, short, positive-only, no negative phrasing. The still
  is the scene; the words only say how it comes alive.
- STILLS ARE INPUT ONLY, NEVER OUTPUT FOOTAGE (msg 964). A
  still — however good — never ships as footage: no panning
  photos, no Ken Burns plates standing in for takes. Actual
  video refires with real motion are the only fix for a failed
  motion take; a landed take that reads as a knock-off likeness
  is a REJECT, refired with a genuinely new input class, never
  papered over with the still it came from.

### Panel sheets and reference sets

- THE PANEL SHEET IS THE MASTER REFERENCE (msg 864): one subject,
  many angles, ONE image, ONE reference slot. Build spec: one
  large upright face-on main portrait (chin level, neck straight
  — a tilted main view permanently tilts every take) +
  three-quarter L/R + profile + back + an expression row; a
  face-and-body sheet serves full-length shots. Same lighting
  across every panel, plain seamless light-grey/off-white
  background, heads at the same scale and height, even gutters,
  no overlaps, NO text or labels on the sheet (the prompt
  explains the layout), ≥2048px on the long edge, nothing held
  in the hands. Generate 3–4 sheet variations, lock one, freeze
  it for the project.
- SHEET FACE RULE (learn-deeply 2026-11-27). Exactly ONE face per
  sheet: blank or erase the faces on the full-body panels and
  keep the single frontal close-up face — a sheet carrying
  multiple faces confuses the model's lock, and the hero drifts
  scene by scene (Higgsfield's sheet discipline). And the
  default has moved: for NEW show casts, 3–4 SEPARATE angle
  images (frontal first, then profile, back/detail, as separate
  files) replace the composite panel as the identity reference;
  panels are retained as QC reference only — EXCEPT the three
  cases where a composite sheet stays a PRIMARY reference
  (brainrot-prompting 2026-11-27, S6 refinement; video-api-
  mastery carries the precise rule). Likeness sheets that stay
  in service carry this face rule.
- PROP SHEETS (learn-deeply 2026-11-27). A plot-critical prop
  (the jar, the key, the stolen face) gets its own reference
  sheet, cited by registry name whenever the prop appears —
  props are cast, not described. Character-centric stacks
  re-describe the prop per vehicle and the prop drifts; the
  factories sheet their hero props (a cardboard box with every
  side annotated; a pistol sheet) and cite them like cast.
- ONE-PERSON DECLARATION. A sheet is always fed with its role
  stated in the vehicle's first reference sentence: "The
  reference image is a sheet of ONE [person] shown from several
  angles; it is one person, not several." Without that sentence
  a grid of views can come back as a crowd. This is NOT the
  banned pattern: indexing DIFFERENT individuals by position in
  one lineup ("soldier 3, top-left figure") stays banned — the
  model binds such a sheet as one subject and spawns/morphs
  figures. One individual at many angles, declared, is the
  standard; many individuals in one image is the failure.
- NEVER A LONE FACE CROP. The measured A/B: a single large face
  crop as the identity reference warped necks and
  over-conditioned; the whole sheet held the face through every
  shot. The sheet (or the full multi-angle set) is the reference;
  a crop is not.
- HARVEST, VOTE, FREEZE (msg 863). Per person: harvest wide,
  then vote in two stacked criteria — (1) recognizability decides
  the LOOK (write the identity-anchor list first: face shape,
  hair, marks, signature wardrobe; the winner is the version a
  viewer names instantly, the silhouette that reads at thumbnail
  size); (2) cleanliness decides the FILE of that look (face
  large and inspectable, both eyes visible, nothing covering
  features, relaxed expression, no blur, filters, or blocky
  compression; the cleanest file beats the larger file). Keep
  3–5 per person. Working set order: frontal first (sharpest,
  most evenly lit, straight-on — the first slot is read as the
  frontal view), three-quarter, profile, full-body; each
  reference carries a distinct job; same person, same era —
  mixed hair eras average into neither. The set and the identity
  text are FROZEN for the whole project: never swap a reference
  or reword the block to fix a shot; that drift compounds.
- REFERENCE SCOPING SENTENCE. Every vehicle using a reference
  states what it is FOR and what it is not: "[Image] is [her]
  face from every angle: identity only, never shown as a frame;
  its layout, its plain background and its several views are not
  used. She is ONE person." A face reference is cropped to face
  and hair so its outfit cannot bleed into the shot.
- DUAL CARRIAGE, NO DISAGREEMENT. On this stack, text and image
  carry identity together (the lab: description + conditioning
  still shipped and passed; silence in the description is where
  drift lived). The canon block is therefore written FROM the
  approved stills and checked against them, so words and photos
  never tell different stories — where they would disagree, fix
  the still or the text before firing (the disagreement itself
  blends into drift; that warning is adopted even though the
  "stop describing once references are attached" prescription
  behind it is Kling-Elements-specific and is NOT imported). A
  short frozen identity line also does tie-breaker duty where a
  reference cannot resolve: back views, very wide shots, tiny
  faces.

### Block diagnosis and the restated action-peak law

- DIAGNOSE THE CHECKPOINT BY FAILURE TIMING before changing
  anything. Hosted generators check up to three places: prompt
  text, reference images, finished clip. INSTANT refusal (no
  frames, integrity-check class) = INPUT checkpoint: a name in
  the text (fix: remove the name — that is a wording fix, and it
  is the naming prohibition above) or a face in the reference
  still (fix: restyle or replace the still; no action change
  helps, generation never starts). FAILURE AFTER RENDERING (near
  the end of the render) = OUTPUT checkpoint: the rendered action
  is the evidence, and rewording a prompt that renders the same
  action cannot clear it.
- THE ACTION-PEAK LAW, RESTATED (supersedes any same-wording
  restage reading of the older reroll rules): output blocks are
  fixed at the action peak; input blocks are fixed at the input.
  For an output-side block: retry ONCE first (borderline checks
  are stochastic), then restage the peak — change the staged
  action's most extreme frame, or relocate the peak into the
  edit/composite, where no generator filter sees it (the meme
  scene's own dominant workflow: generate the likeness in the
  safest staging — a still, a seated singing shot — and let
  compositing do the elaborate staging).
- STYLIZATION IS A LEVER ON BOTH CHECKPOINTS. Photorealism is
  itself a trigger: a flatter, more stylized design gives the
  filters less to mistake for a photo of a real person, and a
  drawn character with realistic skin/lighting/proportions is
  read as one. Where a likeness staging keeps dying at the input
  checkpoint, flatten the design before restaging the action.
  Non-human/mascot forms pass far more easily than photoreal
  people.
- SIMPLE, SINGULAR MOTION ON BORDERLINE LIKENESS SHOTS. One
  clear action, steady camera. Complex motion can be flagged
  even when the source image passed — and the still passing
  proves nothing about the video; they are checked separately.
- REFUSAL BISECTION + FEARED-WORD SUBSTITUTION
  (brainrot-prompting 2026-11-27 — Fear Lexicon, arXiv
  2611.02348; Golchin & Wetter, arXiv 2602.16729; SpicyLab).
  When a vehicle refuses at the input checkpoint and the
  trigger is not obvious, BISECT: halve the prompt text and
  resubmit each half, 3–4 rounds, until the refusing span is
  isolated — never guess-and-rewrite the whole vehicle. The
  measured reason: one unrelated feared word can raise an LLM
  refusal by up to 49 points, and swapping it for its
  least-feared synonym raises the answer rate by up to 28
  points; cue-stripping passes 90–98%+ in the published tests.
  Bisection finds the word; substitution fixes it with the
  smallest possible change to a vehicle that otherwise works.
  This is a diagnosis tool for NEW vehicles — the standing
  same-day-refire law above still governs refused SCENES: a
  bisected fix is a new input class only when the isolated
  trigger is actually removed.

### Exaggeration physics (msg 858 — the meme is the proportions in motion)

- SHOW THE SIZE, DON'T JUST STATE IT. Bare numbers under-render;
  consequence language renders: "wide round belly that pushes the
  apron far forward and hangs over his waistband", "buttocks so
  wide they brush both walls of the mine tunnel". State
  "realistic weight distribution, not slimmed" — models quietly
  normalize bodies toward the mean unless the frame and the words
  forbid it, so sheet and scene prompts both demand full-body
  panels that fill the frame.
- ANCHOR SCALE TO THE WORLD, IN EVERY SCENE PROMPT. Scale is
  invisible on a plain sheet; re-assert it against scene objects
  (doorframes, furniture, other people — "the other miners'
  helmets reach only to his hip") in every shot, not only in the
  character sheet. The camera does half the work: low angle, from
  below, the exaggerated form filling the frame edge to edge.
- ELASTIC RUBBER GRAVITY IS MOTION BEHAVIOUR, WRITTEN ON THE
  BEAT. Name the body parts + the beat: "hips shifting side to
  side on the beat, shoulders rolling, weight moving foot to
  foot, on the beat." Soft-body physics vocabulary: "realistic
  soft-body physics", "jiggling and bouncing", "soft yielding".
  Squash goes on soft bodies only; where the model won't produce
  squash, exaggerate through pose and cutting instead. Register:
  deadpan — "completely serious, he never smiles, he never
  explains himself." The joke is the contrast (size against job,
  outfit, or skill), never the body itself, and the character is
  good at what he does. Tame motion is a different, dead video:
  prompts lean INTO the exaggerated motion or the meme is lost.
- THE BUFF PASS (msg 1001, 2026-11-23 — exaggeration lives in the
  BODY, the face stays faithful). When a likeness scene needs the
  meme energy, transform the BODY — buff/bulbous build, booty
  flop, elastic weight — and leave the FACE exactly as the
  adhered still has it: "MAKE THEM BUFF THEN THEY KEEP THE FACES
  CAUSE ITS A BUFF PASS / THEN THE FACES DONT NEED TO CHANGE."
  Do not chase likeness by reworking the face when the body can
  carry the scene; face rework is what drifts identity. Reference:
  @Fiscaldemon's coal-mine restage (x.com/fiscaldemon/status/
  2124870307152368000). Standing portrayal note: Dario is FAT AND
  BALD and the user loves that take — keep it.
- ANTICIPATION + FOLLOW-THROUGH AS TIMED CLAUSES. Give the
  anticipation its own clause and time; name the loose part that
  follows through ("her scarf swings forward and settles after
  she stops"); one secondary action max per shot. Keep orbits
  under ~45° on front-only-referenced characters — solid drawing
  breaks in rotation.

### Scene-winner patterns (performance, coverage, review)

- PROSE ORDER OUTRANKS TIMESTAMPS. The model follows the order
  of the shot prose over the numeric onset: entrances, set
  pieces, reveals, and pull-backs sit entirely before the first
  word or after the last, and when a line conflicts with a staged
  event, MOVE THE LINE LATER in the prose rather than restating
  the timestamp harder. Vehicle review includes the whale test:
  read the prose in order and ask what the mouth would do at each
  sentence. (Sharpens the existing action-ordering rule; the
  loud-described-event ban on vocal windows stands unchanged —
  the model generates sound for described events and the mouth
  follows that instead of the lyric.)
- CLOSED-MOUTH FORMS ARE A CLOSED SET. Silent mouths are written
  only as: "mouth remains closed", "mouths stay closed",
  "closed-mouth", "remains silent", "stays vocally silent" —
  "with mouth closed" is not a recognized form. (The house forms
  already in use — "mouth remains closed", "mouth stays closed
  and still", "remains silent" — sit inside the set.) After every
  sung/spoken line, write the closure: "His lips close the moment
  the line ends." Lines end with ordinary punctuation, no
  ellipses. Off-screen voices take the timed form ("From X to Y
  an off-screen voice speaks; [NAME]'s mouth stays closed during
  it") or "says in an off-screen voiceover".
- MOUTH STATE AFFIRMED FOR EVERY SHOT, PER-SECOND TIMELINE. Sung
  shots quote the exact words with delivery behaviour ("her jaw
  opening wide on the long notes", "head tilting back slightly on
  the long notes"). Non-sung shots close with the mouth
  affirmation ("Her mouth stays closed, face expressionless").
  Every second of the timeline states the performance state —
  silence seconds are written out, not skipped.
- DENSITY BUDGETS FOR COVERAGE. Alongside the per-10s word caps:
  plan dialogue-style and dense sung coverage against ~40 words
  and ~6 lines per minute, ≥35% of runtime silent, and ~50%
  mouth exposure — the rest of the spoken seconds carried by
  reactions and hands. Plans stop asking for wall-to-wall mouth
  time.
- ORIENTATION/CAMERA TRAPS. "backward-tracking camera" for
  subjects advancing on a frontal lens (bare "frontal tracking"
  dollies the camera forward while the subject faces the lens —
  the moonwalk effect); "seen from behind, backs to camera" for
  forward tracking behind advancing characters (already house);
  facing and travel must agree, and a deliberate backward step is
  written as one ("backs away from the door, still facing it").
  Round brackets carry facing/motion parentheticals. A
  front-only-referenced non-human character stays in front of
  the camera: no orbits, back views, or props hiding the body —
  they produce tails, extra faces, and duplicates.
- FIXED REVIEW ORDER. Every take is reviewed in this order:
  (1) correct singer + line timing (frames across the window,
  not a still), (2) identity/anatomy, (3) story beat/emotional
  performance, (4) continuity into adjacent scenes, (5) camera
  polish/background. A beautiful take with the wrong vocalist is
  not approvable by default. Add the camera-travel check:
  subject growth or background warping is NOT camera travel.
- REROLL BRIEFS: THREE-PART FORM, BATCHED FROM THE FULL CUT.
  What failed + what must change + what must stay (same
  references, same light, old take kept for comparison). Watch
  the whole cut before rerolling anything — a scene weak alone
  often works between its neighbours — and batch the reroll list
  from that watch alongside per-take QC. (Extends the
  one-variable-per-reroll rule; does not replace it.)

## DEVIL'S-ADVOCATE IMPLEMENTATION (2026-11-22, DA pass 2)

Adopted from the production advocate's findings (research_notes/
devils-advocate-20261122/01_production.md). These rules govern
until their own named tests land.

- REFUSAL TELEMETRY IS A LEDGER FIELD. Every fire — image or
  video — is logged in TAKE_HISTORY with: the still/refs used,
  the recipe (which refs + identity-text length, compact vs full
  canon), the refusal stage (still vs video), the checkpoint
  class (instant = INPUT, post-render = OUTPUT), and the outcome.
  A refusal pattern you cannot read off the ledger does not get a
  new law; it gets logged first.
- CHECKPOINT DISCIPLINE IN PRACTICE. The block-diagnosis section
  above is binding on remedy choice: an INSTANT refusal is an
  input problem — change the INPUT (still, refs, text load),
  never just the action peak. The action-peak law applies to
  OUTPUT blocks only. "Retry ONCE" applies only to output-side
  (post-render) failures; an instantly refused design is never
  re-fired unchanged. (MV-31 S04 falsified the peak remedy for
  input blocks: same still, new peak, refused again.)
- COMPACT-RECIPE CANDIDATE (n=9 stills + MV-31 run 3's video
  fires; candidate, not yet law): stills built with panel sheet
  ONLY + a compact identity paragraph landed 4/5 while full-canon
  stills refused 4/4, and video fires carrying the full canon
  paste refused 5/6 in the same project. Until the MV-31 run-4
  A/B lands, likeness stills AND vehicles default to the compact
  recipe (panel sheet + ≤60-word description-only identity
  paragraph); the full canon stays in the prepro as the identity
  source of truth, not as prompt ballast. STATUS UPDATE
  (2026-11-22, refusal-learning wave): the run-4 A/B has landed —
  six scenes fired on both text loads with identical refs flipped
  exactly one (S15); text load is NOT the dominant variable, and
  the pooled compact edge survives only at the still stage, where
  it is confounded with ref load. The compact recipe stays the
  default (cheaper; the only vehicle change with a landing), but
  it is no longer carried as a refusal remedy — see the
  REFUSAL-LEARNING AMENDMENT below.
- HOOK-FIRST SAFEST STAGING. A chorus/hook scene's FIRST fire is
  always its safest solo staging. Spectacle/formation versions
  are upgrades fired only after a hook KEEP exists. (Four straight
  builds shipped their hook windows as covers because the most
  refusable staging was spent on the hook first.)
- PLAN AFFORDABILITY ARITHMETIC. At plan lock: scenes owed ≤
  video budget × trailing landing rate × 0.8. If the arithmetic
  fails, the plan shrinks at the plan stage — ensemble/formation
  scenes are designated assembly covers up front — instead of
  failing at the budget wall mid-build.
- ASPECT IS A GATE, NOT A NOTE. Every vehicle states the output
  size in words ("1280×720 landscape 16:9"). Any landed take not
  at the house resolution is a QC FLAG recorded in the gate log —
  never a prose note in the take history. (Measured cause: refs
  attached + silent aspect text → output adopts the refs' aspect.)
- LANDED MEANS ON DISK. A generation counts as landed only when
  the file is on disk AND its md5 is written into TAKE_HISTORY in
  the same step. A take that exists only as a delivery URL does
  not exist. (Two shipped builds carry wordless covers where a
  "landed" take died in a tool handoff.)
- LIPSYNC FOLD IS PROVISIONAL. The forced-alignment / PCHIP /
  G8 stack folded 2026-11-22 is the standing method but carries
  PROVISIONAL status until the timing-prototype A/B table lands;
  MV-30/MV-31 assembly gates on the table, not the calendar.
- G7 REPORTING SPLIT. Gate logs report clean G7 passes and
  hand-check-override passes as separate counts. An override pass
  is a disclosed judgment, never folded silently into the PASS
  column.
- LAW-PROMOTION DISCIPLINE. A production claim enters as a
  CANDIDATE with its sample size and a named test in the text.
  Promotion to standing law requires the test to land. No new
  standing laws from n=2 samples.

### REFUSAL-LEARNING AMENDMENT (2026-11-22, refusal-learning wave)

Adopted from the refusal-learning wave (research_notes/
refusal-learning-20261122/AGGREGATE.md; telemetry over all 135
fires in MV-29, the MV-29 likeness lab, MV-30, MV-31). Where
this amendment and an earlier refusal note disagree, this
amendment governs — it rests on the itemized fire dataset, not
on samples of two.

- SAME-DAY REFIRE OF A REFUSED SCENE IS BUDGET BURN. In the
  MV-30/31 regime, repeat attempts on a scene that has already
  refused land 1/19 (5%) — across action-peak changes, text-load
  changes, and still restages alike. A refused scene waits for a
  fresh session/day or a genuinely new input class (a different
  reference design, a different carriage route — not a tweak of
  the same package). Never spend a same-day peak/text/still
  tweak on a refused scene and call it a remedy. (The designed
  single-variable A/B fires in the wave's AB_PLAN.md are
  experiments, not remedies, and are exempt by name.)
- FORMATIONS ARE NEVER THE SUBJECT OF A CONDITIONING STILL.
  Frontal formation/chorus-line stills refused 0/9 across both
  coal-mine builds, both recipes, all windows. A formation or
  chorus line enters a fire only as background behind a
  solo-conditioned shot (the two formation video landings on
  record, MV-30 S05/S11, were both built exactly that way).
  Formation scenes are planned as solo-conditioned fires or
  assembly covers — never as formation stills.
- NAMING FINDING DEMOTED TO HYPOTHESIS. The claim that a proper
  name in prompt text caused the MV-29 lab refusals is n=2 and
  fully confounded (see the amended NAMING PROHIBITION in the
  canon section). The no-names practice itself stands —
  externally documented and zero-cost — but no further doctrine
  may be built on the causal claim until LAB-DARIO-2 /
  LAB-HUANG-2 land.
- REFUSAL TELEMETRY FIELDS — LOG LATENCY, FRAMES, FACE SCALE.
  Extends the ledger-field rule above: every fire (image or
  video) additionally logs (i) refusal latency (seconds from
  fire to verdict), (ii) frames produced before the verdict
  (0 for instant refusals), and (iii) face scale of the
  conditioning still (face height as a fraction of frame
  height). Reason: the handle receipts' check_type
  (jev_video_output / jev_image_output / mango_guard /
  public_figure_likeness) encodes NO checkpoint information —
  identical instant refusals carry different labels — so
  checkpoint diagnosis rides on behavior (latency + frames),
  never on the receipt label. Face scale joins the log because
  it is the largest unmeasured variable in the dataset (one
  n=1 data point on record); no face-scale rule exists until
  the logged data makes one.

### MV-34 AMENDMENT (2026-11-24) — description-only carriage + prompt-text refusal triggers

Proven on MV-34 "Jensen's Back" (10/10 KEEP, delivered
2026-11-24), the build that falsified the compact recipe for one
figure class. Where this amendment and the compact-recipe
default disagree, this amendment governs for the class it names.

- DESCRIPTION-ONLY T2V IS A PROVEN CLASS FOR UNDISGUISED
  PHOTOREAL HUANG. Volley 1 fired the compact recipe (approved
  stack still as first frame + description paragraph) at
  undisguised photoreal Huang stills: 6/6 refused at the OUTPUT
  checkpoint — including an empty-office scene with no person in
  frame, which implicates the conditioning image, not the scene
  content. The class is CLOSED for this build/figure class; the
  stack stills remain approved as QC references only. Volley 2
  dropped the conditioning image entirely — costume-shorthand
  text identity only (black leather jacket IS the silhouette;
  no names in prompt text) — and landed the build: 6/6 in the
  recovery run, 10/10 KEEP by delivery. The conditioning route
  is chosen EMPIRICALLY per figure and per build: pilot-test one
  fire before a volley commits, and a route that refuses is
  reclassed, never re-fired unchanged.
- PROMPT-TEXT REFUSAL TRIGGERS (description-only class, measured
  from the V-12…V-22 contrast — the refusals on this class are
  INSTANT zero-frame INPUT-checkpoint events, so the trigger
  rides in the prompt text package): (1) NAME-HOOK LOAD — the
  proper-name hook quoted in 2+ lines of one vehicle; every
  landed vehicle quotes it at most once. Carry repeat hook hits
  by transliteration (see Transliteration prompting). (2)
  INTENSIFIER / ESCALATION LANGUAGE — "erupts", "burst open",
  "full stride", "TWICE… louder… BIGGER"; landed vehicles use
  plain restrained verbs. (3) MAXIMAL STAGING — cheering crowds
  with phones raised, a hero stride through a parting crowd;
  restage to the safest solo staging (the threshold, the empty
  floor) and let post carry the spectacle. A non-word inside a
  quoted line ("bord") also refused; respell it ("bawrd") or
  transliterate the line.
- GENRE-FIRST ACTION REWRITE (brainrot-prompting 2026-11-27 —
  Scenario help center, HackerNoon; extends the intensifier
  finding above from MV verbs to action staging generally).
  When an action scene refuses: state the MEDIUM in the first
  clause (the genre frame does the checkpoint work), write
  IMPACT language instead of injury language, and put the
  consequence in the EDIT — cut before contact — rather than
  in the generated frames. Named per-model trigger words on
  record: Kling V3 reads "burst" / "explosion" as effect-word
  triggers; Seedance flags "blade" / "axe" / "spike" /
  "eliminated" — and the Seedance check can run on the
  FINISHED video including its soundtrack, so a clean prompt
  does not clear a hot track. Trigger lists are per-model and
  dated; ours are hypotheses until measured on this tool.

## Ribbon editing — chunk timing before warp (2026-11-23, msg 968; research: research_notes/ribbon-editing-20261123/)

The timeline is a ribbon: one continuous strip of performed takes laid against the
locked song. You solve timing by cutting and re-joining the ribbon — slip, roll,
re-chunk, smooth the join — and only ever stretch it as the last resort. Stretching
destroys temporal frame resolution and reads as motion sickness (user verdicts,
msgs 966/968). Warp speed cap [0.50, 2.00] is standing law (msg 966) and is a legal
limit, not a comfort zone. This section amends the assembly step: where older text
describes warp-first assembly, this section governs.

### The lineup authority

- The generated take's OWN audio is the exact timing lineup. Every sung span's
  anchors are computed from the take's performed word timings, matched to the song.
  Plan/assumed timings never anchor a span alone.
- Measure take word onsets by FORCED ALIGNMENT of the take audio against the text
  the take was given (resolved to the true lyric sheet). Free-ASR word timestamps
  are estimates that drift; they are a transcript QC check, never a timing input.
- Force-align the song against the lyric sheet once per project; that is the song's
  timing authority.
- A take whose performed words mismatch the sheet is flagged word-mismatch in the
  plan. Never zip-align a mismatched take silently.

### Chunking

- Chunk = a maximal run of sung words bounded by pauses (>= 0.35 s gap in the song)
  or line/scene edges. Never split a word.
- Cut chunks WITH handles (target >= 6 frames each side where the take provides
  them). Handles are what slip and roll spend; a bare chunk cannot be edited.
- The song track is never cut. All joins are picture-side.

### The solver ladder (per chunk, in order — stop at the first step that passes)

Budget: every word onset residual inside +40 ms early / -60 ms late (target);
hard fail at +45 / -125 ms (detectability). Measure the per-word residual table
for every chunk; if it isn't measured, it isn't shipped.

1. SLIP — one constant offset per chunk from its first word onset, verified against
   its last. Most chunks end here: takes usually sing the phrase in time and are
   merely placed wrong.
2. ROLL — chunk internally right, boundary wrong: move the shared cut point inside
   the inter-chunk pause. Both chunks stay at 1.00x. The song's pauses are the
   timeline's slack — spend them here, not inside words.
3. RE-CHUNK — one interior word off, edges right: split at the nearest word edge
   or internal pause, re-slip the pieces. Never split inside a word. Ledger every
   split (split count is a take-quality signal).
4. SMOOTH — boundary still jumps after slip/roll: <= 3-frame blend across the
   boundary, inside the pause, fitted toward the adjacent word peaks. Morph-class
   only with pose AND momentum match, <= 10 frames, QC frames mandatory; artifact
   -> remove it, ship the hard cut. Roll before you blend: a better-matched cut
   point beats any blend. No smoothing inside a chunk, ever.
5. WARP — LAST RESORT, residual only, inside a chunk: slope within [0.50, 2.00];
   slope constant inside each word (changes only in word gaps); sung material
   targets [0.80, 1.25]. Re-measure every word after warping; a word still outside
   the hard limit sends the chunk back to step 3 finer. A chunk that cannot pass
   is a FAILED chunk — ledger it and cover it; never stretch it into compliance.

### QC additions

- Per-scene max |word residual| reported; any word past the hard limit fails the
  scene's sync, however clean the render looks.
- Warp-slope histogram per master: any slope outside [0.50, 2.00] fails the build;
  % of sung frames outside [0.80, 1.25] is reported in the completion ledger.
- Join ledger: every blend (position, length, class, solver step that sent it
  there, QC verdict) ships with the master's paperwork.

## Deep-improve workflow (2026-11-23, msg 979 — MV-32 fix1 REJECTED on playback)

User verdict on MV-32 fix1: "not synced and rejected for lack of sync and words
not hitting context rhythm either", with the order DEEP IMPROVE WORKFLOW. The
fix1 master had DISCLOSED its warp-cap breach at delivery (32/39 segments
capped-with-residual, worst local ratio 20.32) and was still rejected — the
disclosure did not soften the verdict by one degree. Three standing upgrades:

1. ONE RENDERER. The capped-QP frame-map renderer (MV-30 fix2 lineage:
   chunk-first maps, derivative inside [0.50, 2.00] BY CONSTRUCTION, verified
   on dense samples) is the only permitted warp renderer. Endpoint-exact PCHIP
   is RETIRED — it guarantees span endpoints while letting local ratios spike
   arbitrarily between them, which is precisely the failure the user hears.
   MV-30 fix2 (capped-QP, drift disclosed, ratios never breached) was APPROVED;
   MV-32 fix1 (PCHIP, ratios breached, breach disclosed) was REJECTED. That is
   the whole comparison.
2. THE HISTOGRAM IS A STRUCTURAL GATE, NOT PAPERWORK. The warp-slope histogram
   is computed BEFORE the master encode; any local ratio outside [0.50, 2.00]
   BLOCKS the encode. There is no disclose-and-ship path for warp ratios: a
   disclosed breach is still a rejected master (msg 979). Fix the chunking
   until the histogram passes; where the cap forces word drift, the drift is
   what gets disclosed (MV-30 fix2 precedent: 22/28 spans with out-of-target
   inter-anchor ratios, every drift named, master approved).
3. CONTEXT RHYTHM. Endpoint accuracy is not rhythm. Every anchored word is
   additionally checked against the song's beat/phrase grid: a word placed
   against the phrase flow (mid-beat where the song breathes, compressed where
   the song stretches) reads as unsynced even with exact endpoints. Prefer
   chunk boundaries at phrase edges; inside a chunk, let inter-word gaps keep
   the song's natural proportions rather than squeezing them to fit — the
   residual table reports per-word drift AND each word's beat-grid offset, and
   a span whose words fight the grid goes back to re-chunking at phrase edges
   before any warp is considered.

## DEADSUN PROMPT-CRAFT FOLD (2026-11-24 — user order msg 1018: "learn how to prompt to make ours more like theres and be better")

Source study: ~/workspace/research_notes/lilypads/deadsun-promptcraft-20261124/STUDY.md
(@deadsun_0's published prompt text + stated method + the wider scene's
performance-prompting literature, gap-analysed against this skill). His
grammar, in one line: ONE performance, described as an escalating sequence
of physical beats in prose order, the sound spelled, the camera reduced
to one held state. His length ("thousands of words" on Seedance) is a
budgeting discipline underwritten by original faces + local generation +
section review — only the review holds on our stack, so length transfers
as a BUDGET WITH A NAMED JOB, never as a word count.

### ADOPTED (now house law for every vehicle)

- **A1 — SPELL THE NON-LEXICAL SOUND.** Held notes, melisma, wails,
  chants and ad-libs are prompted the way lyrics are transliterated: the
  sound itself spelled phonetically inside quotation marks, PLUS its
  behaviour ("wobble and break", "shaking and rising"). A held word is
  content, not a gap — the prompt describes what the held sound DOES.
  (His published prompt's ghost-moan spelling; the sermon's ~6.5 s
  one-word melisma is the same move at lyric scale.)
- **A2 — EMOTION AS PHYSICAL TELLS WITH TIMING.** The performance
  sentence carries 1–3 body tells pinned to musical events ("eyes close
  on the held note", "jaw tight, a breath held before the line") —
  never a mood adjective alone, never pure jaw mechanics alone.
  Corroborated independently by LTX's official guide ("express emotion
  through physical cues, not abstract labels") and the Atlas MV
  workflow (tells pinned to the musical event animate; labels flatten).
- **A3 — PERFORMANCE-SECTION REVIEW.** Before any fire, read the
  vehicle's PERFORMANCE sentences alone, in order, as their own pass —
  the same discipline the canon section already gets for identity. A
  section nobody read does not fire. (His stated #1 prompt pain:
  failures hid in unreviewed sections of long prompts.)
- **A4 — FRAME-0 PERFORMANCE STATE.** A sung take opens MID-PERFORMANCE:
  mouth open on the first word, the tell already on the face, the
  physical state (sweat, strain, grin) present from frame 1 — stated in
  the vehicle as a performed state, extending FRAME 0 IS THE PEAK IMAGE
  from composition to affect. His economics: 12 s average watch; the
  audience judges the take before it warms up.

### ADAPTED (his idea, our constraints)

- **B1 — THE PERFORMANCE PARAGRAPH (budgeted).** For performance-
  escalation scenes only (testimony, climax, sermon-shaped slots): one
  continuous present-tense prose paragraph of beats joined by then/as,
  ending on a visible state, budgeted SEPARATELY from identity text.
  The per-second mouth-state timeline stays the timing authority; the
  paragraph carries behaviour. Never pasted into likeness carriage —
  the compact recipe stays the likeness default.
- **B2 — CONSTRAINT-ONLY CAMERA for insert/motion kinds.** Non-likeness
  inserts: the camera instruction drops to a single constraint
  (locked-off, or one named move) and framing floats; curate hard
  after. NEVER for lips or likeness kinds (his own consistency pain
  marks the boundary).
- **B3 — ROLE SPLIT INSIDE THE VEHICLE.** Still carries identity, prose
  carries performance, assembly carries timing. In image-to-video
  performance takes, prose stops re-carrying identity beyond the
  existing short-form triad re-affirmation; the saved words move to
  tells and beats (A1/A2). Re-describing what the first frame already
  shows dilutes the motion instruction (ClipDance i2v rule).
- **B4 — THE ANSWER-TAKE PATTERN.** Call-and-response material is
  designed as its own vehicles: matched light/framing declared, the
  call quoted as OFF-SCREEN audio in the existing timed off-screen form
  (responder's mouth closed during it), then the answer performed with
  its own tells. Two singers never share a prompt — the response is a
  take, not a speaker switch.

### REJECTED-WITH-REASON (do not import)

- **R1 — No storyboards / AI decides the shot, for likeness work.** His
  faces are originals and consistency is STILL his stated #1 pain.
  Stills-first adherence is lab-earned law here; drift lives where
  description is silent. (Inserts only, via B2.)
- **R2 — Thousands-of-words vehicles as a default.** Hosted caps,
  first-sentence dilution, audio-anchor loss, and our likeness refusal
  surface (MV-33 S05) all price length per job. Budget, not default.
- **R3 — A second audio model as the vocal fix.** Masters ride the Suno
  track by user law; generated audio is never the soundtrack. The
  principle (separate the vocal job from the picture job) already lives
  in msg 968 — take audio is the alignment authority.

### BEYOND-HIM UPGRADES (ours to build; named so they get built)

- **U1 — THE PERFORMANCE SCORE.** At plan time every sung scene gets a
  3-point performed-intensity curve (entry state, peak word, exit
  state) plotted from the song's measured energy; QC grades the take's
  audio envelope + frame read against the CURVE, not just the words.
- **U2 — THE NON-LEXICAL VOCAL MAP.** At intake, alongside
  LYRIC_TIMELINE: every held note, melisma, chant, wail and ad-lib
  with durations, each assigned a spelled vocalisation (A1) and a
  planned visual treatment — so the hardest timing material is planned,
  not discovered in assembly as silent-span flags.
- **U3 — PROMPT-GRAMMAR TELEMETRY.** TAKE_HISTORY gains per-fire
  grammar fields: prose-beats vs windowed form, tell count,
  vocalisation spelled (y/n), identity-words vs performance-words.
  Prompt craft becomes a dataset, like refusals already are.
- **U4 — RESPONSE-FIRST PLANNING.** For response-shaped hooks, plan the
  answer/cutaway takes BEFORE the call takes — the reaction is the
  retention beat; the singer's take is the one that can flex.
- **U5 — THE PROMPT LINT.** A pre-fire checklist pass over every
  vehicle: mood adjective with no tell; >1 camera move; quoted-line
  count over budget; missing end state; identity/performance word
  ratio over the kind's budget. Seconds to run; human eyes (A3) go to
  the sections that need them.

## BOSS BEE "FAKE BODY" FOLD (2026-11-24; study: research_notes/lilypads/bossbee-fakebody-20261124/STUDY.md)

Source honesty: the artefact is a reposted TikTok AI cartoon episode (Boss_Bee_ is an aggregator, not the generator — 2026-11-18 roach-network study); no prompts are published. Everything below is reconstruction from the artefact, labelled as such in the study. Pipeline shape: character stills + one fixed style block carry all identity; each setup is an i2v clip with a short (~50-word) BEHAVIOURAL prompt; voices, word captions and end card are post; zero lip-sync prompting.

ADOPTED:
- BB-A1 PROP CONFESSION OPENING (shows + MV cold opens): the premise object is held to camera and USED in shot 1, never explained in dialogue — the prop is the plot; every later beat is the prop meeting the world. The FIRST-3 design block gains a named object-demo opening option.
- BB-A2 MATCHED VERDICT PAIRS: write climaxes as TWO prompts — same set/apparatus, opposite outcomes (excess success vs held zero-movement failure, e.g. "the barbell does not move at all"). The verdict is delivered by physics, not dialogue; contrast is prompted, not left to editing.
- BB-A3 SERIES ASSET AMORTISATION: character stills + style block + set stills are built once and costed across the whole series as a named plan line (an amortisation ledger: cost + use count per series still), not re-derived per episode.

ADAPTED:
- BB-B1 SHORT BEHAVIOURAL PROMPTS OVER DESIGNED STILLS for NON-SUNG, non-likeness story/coverage clips: the scene still carries staging/wardrobe/set; the video prompt shrinks to behaviour + one camera state (≤~50 words), never re-describing what the still shows. Sung takes keep the full timed-window vehicle (word-sync is our cost; his pipeline pays none).
- BB-B2 THE X-RAY CONFESSION as a lore effect beat: at the moment a performance cracks, the character flashes their true rendered inside for one beat (dedicated effect fire off the base take's last frame). A named VISUAL tell for the gentrification lore (msg 583), which until now was shown only by behaviour/pleading.
- BB-B3 PART-2 CARD REGISTER: show freeze cards are phrased as the AUDIENCE'S demand in the show's register ("WANT PART 2...CUH?"), not as neutral production labels — same mechanism as HOLD ON's street-vote freeze, wording upgraded. Test on one episode before it becomes law.

REJECTED: caption-carried comprehension in place of lip-sync (word-sync is the product); a licensed-universe cast as the series engine (structure transfers, cast does not); tolerated garbled in-video text (G2 stands).

UPGRADES (neither pipeline runs these): THE VERDICT PAIR, TIMED — the success lands on the hook's strong beat, the failure held across the exact span the lyric brags about; PROP CONFESSION, SUNG — the premise object presented BY the first sung line, held up on the word that names it.

## BRAINROT.TV / TUNG SAHUR FOLD (2026-11-24; study: research_notes/lilypads/adi8xx-tungsahur-20261124/STUDY.md)

Source honesty: the artefact is a TikTok episode by @brainrot.tv673 reposted by aggregator @Adi_8xx (watermark in every frame + TikTok end card in the file). No prompts published; pipeline is reconstruction from the artefact: approved character stills + one style block carry identity; each setup is one still + one short behavioural prompt; the story lives in the SHOT LIST (storyboard-carriage), post is hard cuts + a music bed. 62s, 17 shots, median 2.47s, zero dialogue — a complete crime/discovery/revenge/counter-escalation arc told by pantomime, props and diegetic signage.

ADOPTED:
- BT-A1 THE UPGRADE ARMS RACE as the invader-layer serial engine (shows): home character vs invader; every episode ends with the LOSER BUYING the winner's last weapon from a standing SHOP set at a visible price — the invaders' advantage is purchased superiority, never home characters' stupidity. That is the msg-583 power relation mechanised, with a built-in next episode and a rising power ladder.
- BT-A2 PROCESS-CHAIN PLOTTING for wordless / QUIET units: one transformation step per shot (raw → cooked → product → business), a body/prop through-line as the plot. A complete, direct, ESL-proof story at zero dialogue load — the pictures DO everything (msg 739/757 medicine). Named planning pattern for shows' quiet units and MV coverage slots.
- BT-A3 DIEGETIC BRAND SIGNAGE: show titles and "~ WuBu ~" rendered INSIDE the fiction at generation time (signage, screens, packaging, the HOLD ON chalk wall), refreshed across the episode; the corner bug stays as backstop. Side effect: a repost of our work advertises us, as his repost advertised him.

ADAPTED:
- BT-B1 THE CCTV CONFESSION → THE WALL REMEMBERS: the discovery beat is proof shown on a surface inside the scene, never spoken. In HOLD ON the surface is the chalk wall replaying what it saw (a held frame/object that testifies); the mechanism transfers, the monitor does not.
- BT-B2 THE CASH-DESK BOSS SHOT → THE TABLEAU BUMPER: one status tableau, complete at frame 1 (feet up, desk of impossible objects, conquered territory behind), one slow push or one object motion, no plot. A bumper form: first-3 law satisfied by the tableau itself.
- BT-B3 THE CELEBRITY VENDOR: a recognisable likeness (Musk cast pack already held) as the upgrade SHOPKEEPER in the shows — sells to both sides, always profits, a standing neutral power in the lore. Faces faithful per the BUFF PASS; exaggeration goes in the shop, not the face.

REJECTED: the repost method itself (we publish originals); the cannibal ingredient — the pipeline FORM transfers, a castmate butchered into food does not (objects/places/powers transform, not a recurring cast member's body); unchained per-clip drift — his wardrobe/world drift is tolerated by his genre; our STRONG REFERENCE rule (msg 507) is strictly better and load-bearing.

UPGRADES (neither pipeline runs these): BT-U1 THE PRICE LIST THAT GROWS — the shop's price list is visible in every feud episode and prices RISE each round; escalation made countable on screen, the ALGO's tax on the war. BT-U2 FREEZE ON THE PURCHASE — end the feud unit frozen on the loser's hand touching the next upgrade, open question over it (should he buy it?): HOLD ON's freeze grammar married to his engine's free decision beat.

## BRAINROT-PROMPTING FOLD (2026-11-27, msg 1257 — deep online research into the top brainrot factories' prompting craft)

Source honesty, first: NO named factory publishes its prompts.
Every fruit/brainrot artefact below is third-party tutorial
reverse-engineering or a vendor/studio reconstruction
(aggregation: research_notes/brainrot-prompting-20261127/
PROMPTING_STRATS.md; deep report: research_notes/
brainrot-prompting-guides-20261127-1825/report.md). These are
imported as dated, sourced rules in the fold pattern of the
sections above — each carries its evidence source, and each is
a hypothesis on OUR tool until production telemetry confirms
it, per the vendor-scope meta-rule in video-api-mastery.

### Drama vehicles — anti-bleed, faces, dialogue, camera

- **BP-1 ANTI-BLEED STAGING (S1 — Dawnwood; Kling VIDEO 3.0
  guide).** In any multi-character drama vehicle: pin each
  character to ONE reference token and never re-describe them
  under a second name; enumerate the cast as a closed set —
  "only A and B appear; nobody else" — because a person merely
  NAMED in dialogue gets drawn into the frame. Anti-clone line,
  verbatim class: "each listed character appears exactly once
  per cut, matching only their own reference; left/right
  placement stays consistent across cuts." Every spoken line
  is attributed speaker + listener, with the mouth law spelled
  out: "only [Name]'s lips move; everyone else keeps their
  mouth closed and listens." Off-screen and phone lines are
  marked off-screen, with all on-screen mouths closed
  (Dawnwood). This is the drama twin of the WORD-SYNC
  singer-cut discipline: bleed is a staging failure, fixed in
  the vehicle, never in assembly.
- **BP-2 FACES AS MUSCLE RECIPES; NO EMOTION LABELS (S5 —
  Dawnwood; Kling 3.0 blueprint; ReelStack/InVideo;
  PhoneDiffusion).** Emotion words are BANNED as performance
  direction: models amplify a label ("furious", "devastated")
  to hysterics. A FACE line is a muscle recipe — anger =
  masseter clench, corrugator drawn down, unblinking stare;
  sadness = trembling chin, glassy eyes, tear pooling at the
  lower lid. Melodrama scale comes from the PREMISE plus ONE
  delivery adverb per line plus soap stings in the sound
  layer — never from stacked emotion adjectives. Two corollaries
  from the same sources: (a) EXPRESSION COMES FROM THE CUT'S
  DIRECTION, never from the reference sheet — a sheet's neutral
  face is an identity carrier, and a vehicle that fails to
  direct the expression inherits the blank (Dawnwood, deep
  report); (b) the performed line ENDS CLEAN — "the voice
  stops dead after the last word and the lips close"
  (Dawnwood's stray-syllable fix), and a silent scene is
  written positively: "nobody speaks, shouts or calls out;
  only breathing, impacts and footsteps" (Dawnwood).
- **BP-3 DIALOGUE SYNTAX FOR DRAMA (S11 — Kling 2.6 Audio
  Guide; Veo 3.1 guide; ToonlyAI; Dawnwood).** Named speaker +
  action FIRST, the exact line in quotes, ONE delivery note —
  nothing else competes with the line. Speaker labels stay
  unique per character across the whole production: no
  pronouns, no synonyms for a labelled speaker. Turn changes
  are marked ("Immediately, …"); while one speaks, the other
  is written silent in the same vehicle ("during this, [other
  character] remains silent"). Budgets CONFIRM the house law:
  ~2.5 words/sec performed; 8–15 words per 8s clip; one line /
  one speaker per clip by default — the template's ~13–15
  words per 10s loaded-unit budget (§4.1) stands, now with the
  two-speaker apparatus above when an exchange is fired as one
  clip. Fruit-factory practice runs shorter still (2–7
  words/line, ≤2 speakers, ≤4 lines per generation — deep
  report, Rushilo/Frutti corpus): when a drama unit feels
  crowded, shorten toward the factory numbers before restaging.
- **BP-4 CAMERA: ONE MOVE, NAMED AMPLITUDE AND SPEED (S14 —
  MiniMax H3 guide; fal; Kling blueprint).** A camera
  instruction is ONE named move + an amplitude modifier
  ("with small amplitude") + a speed modifier ("at slow
  speed") — never a move list, never an unmodified move.
  Shot size is the emotion dial: ECU = climax, tight CU =
  dialogue, medium = body business, strict profile = tension,
  locked-off = micro-expressions. The published ladder runs
  Setup (medium, static) → Shift (dolly-in) → Climax (ECU);
  never cut wide-to-macro. This sharpens the LOOK BLOCK's ONE
  MOTIVATED MOVE: the move now carries its amplitude and speed
  in the same clause. Field lesson from production (Hook
  Studio, deep report): ask KNEE-UP, not "head to toe" — the
  model crops feet anyway — and demand smooth steady camera,
  because fast shaky camera motion-blurs the take.
- **BP-5 EVERY ACTION GETS AN ENDPOINT + A PHYSICAL
  CONSEQUENCE (S15 — fal; Yrom; Sora 2 guide).** Verbs, not
  adjectives: "a stunning dancer" gives the model nothing to
  animate. Each action sentence closes on where the body/prop
  ENDS and what the action visibly DID (the glass is down and
  empty; the door is shut and the key is out). This is the
  per-action twin of the END STATE doctrine — the pin closes
  the shot, the consequence closes each beat inside it.
- **BP-6 THE FRUTTI ONE-RULE + THE ENDING RULE (deep report —
  Frutti.ai Prompt Book 2026 corpus).** One subject, one
  visible conflict, one action, one payoff IN THE LAST FRAME.
  "A prompt without an ending drifts to a stop"; two verbs =
  two clips. Long descriptive prompts drift — the factory
  corpus's discipline is the opposite of maximal text: the
  smallest vehicle that carries the one conflict. (MV maximalism
  is a density doctrine for the FRAME and the CUT, msg 435 —
  it was never a licence for bloated vehicles; this rule is
  where the two doctrines meet.)
- **BP-7 OUTFIT REPEATED NEXT TO THE NAME (deep report — Atlas
  Cloud).** In multi-cut drama, each shot line repeats the
  character's outfit next to their name ("Maro (chalk-white
  tiles, red apron) lifts…"). Faces drift between cuts when
  the wardrobe anchor is stated once at the top and never
  again; the per-shot repetition is the cheap fix the
  factories actually run. Composes with the canon: the block
  rides verbatim AND the shot line carries its one-line echo.
- **BP-8 ONE PIPELINE PER SERIES (deep report — Rushilo;
  GrowthTribune/UIUX/Soundverse syntheses).** One image model
  + one video model per series; the same reference ORDER every
  time; style words identical across shots; change ONE thing
  at a time when iterating; a short continuity/global block
  repeated word-for-word in every shot prompt. Drift past ~6s
  of continuous generation is the factories' planning unit:
  a 60s episode is 12–15 short clips, not six long hopes —
  which is our 6×10s unit shape read from the other side.

### The fruit-soap look stack (S22 — CreatVid; Hollywood Record; Hook Studio)

- **FS-1 THE LOOK STACK IS THREE CUES, STATED SEPARATELY:** a
  render-engine cue + a lighting cue + a material cue —
  "octane render / soft studio lighting / glossy plastic,
  subsurface scattering" is the published stack shape. A genre
  look is never one adjective ("Pixar-style"); it decomposes
  into engine, light, and surface, each independently swappable
  when a take's look is diagnosed.
- **FS-2 CAST = COLOUR + SHAPE + ONE ACCESSORY, PASTED
  VERBATIM.** A fruit character's identity line is the colour,
  the fruit shape, and exactly ONE accessory — the costume-token
  discipline the template already runs for non-principals,
  confirmed as the factories' principal practice too.
- **FS-3 FRUIT-HEAD ANATOMY LINE, verbatim class:** "whole
  people, fruit head, all skin the colour and texture of the
  fruit." The anatomy sentence is what stops the render from
  producing a human head beside a fruit prop — the head IS the
  fruit, the body is a person's, the skin carries the fruit's
  colour and texture. Caveat, recorded honestly: the
  "Pixar-meets-brainrot" token circulating in tutorials is
  untested genre labelling, not a measured stack element.

## CINE STYLES FOLD (2026-11-27, msg 1274 — prompts, cinematic styles & shooting craft)

Source: `~/workspace/research_notes/prompts-cinematic-styles-shooting-20261127-2044/report.md` (deep online research; official Veo 3.1 / Kling / Runway guides opened in full; ranked 15 techniques at the report's end). The model-dialect material (formula orders, per-model negatives and dialogue grammars, Hailuo brackets, the rejected `(term:1.3)` weighting and fabricated `--cfg`/`--camera` flags, multi-shot labels known-but-not-adopted) lives in video-api-mastery, CINE STYLES FOLD — read it before porting any foreign prompt. What follows is the production-law half: shooting and style rules that bind OUR vehicles and OUR assembly. Each rule cited (cine-styles 2026-11-27).

### The grade block (cine #9, #10)

- Every world carries ONE locked GRADE BLOCK: temperature + palette (2 dominant colours + 1 accent, named identically every time) + black/highlight behaviour ("crushed blacks, soft highlight roll-off") + film stock/grain where the world carries one ("shot on 35mm film, fine grain"). The block is written once per world, carried VERBATIM, and OPENS every vehicle for that world — repetition across prompts is what holds a 60-second episode's look together, not any single prompt's cleverness.
- NEVER the bare word "cinematic" — it carries no temperature, no palette, no black behaviour, and whole-frame teal drift is its measured failure shape. A grade that cannot be stated as temperature + palette + blacks/highlights is not a grade yet.

### The lighting sentence (cine #11)

- Lighting is written as SOURCE + DIRECTION + QUALITY + COLOUR, in that completeness, every time: "soft key from camera left, dim fill right, thin rim outlining shoulders" (three-point); "evenly lit white studio, almost no shadows" (high-key — the soap/fruit-melodrama register); "single overhead bulb, most of room falls into darkness" (low-key). A practical (lamp, window, neon sign) is NAMED IN THE SCENE SENTENCE FIRST, then referenced in the lighting sentence — a light the scene never introduced does not survive the generation.

### Lens and stock words (cine #12)

- A lens is a number PLUS its visible consequence: "35mm lens, faces undistorted at arm's length", "long lens, background stacked flat behind him". The number alone is a coin flip; the consequence is the instruction.
- Film look rides on STOCK words — stock + grain + halation + colour behaviour ("16mm, coarse grain, halation on the window light") — never on bare `f/1.4`, ISO values, camera-body names, or "8K". 35mm LENS and 35mm FILM are different claims; never let one stand for the other.

### Action written as physics (cine #13, #2)

- Every action beat is written in three phases: ANTICIPATION → ACTION → RECOVERY ("he crouches, springs, lands and steadies"). A beat with no anticipation reads weightless; a beat with no recovery reads cut off.
- SECONDARY MOTION carries a delay or a duration: "her coat keeps swinging half a second after she stops", "the jar wobbles twice before it settles". Contact and weight words do the heavy lifting on hits: lands, grips, presses, thuds — a hit that is not written as contact is not read as contact.
- ONE BEAT, ONE VERB, ONE CAMERA MOVE per shot (sharpens BP-4): the verb count is the beat count — a vehicle whose action sentences carry three verbs is three shots pretending to be one, and the model will choose which one to perform.

### Coverage and axis — the shows' dialogue craft (cine #6, #7)

- MASTER-FRAME-FIRST: a dialogue exchange is covered from ONE master two-shot, generated first; over-the-shoulder reverses are DERIVED from the master (image-conditioned on it), never fired as independent text-to-video shots. Independent shots halve the failure rate's denominator — the master's left/right, eyelines and light direction are the exchange's constitution.
- THE 180° LINE IS WRITTEN INTO EVERY DIALOGUE VEHICLE: "camera on the left side of the table; MARO looks screen-right, PELL screen-left" — the model has no axis concept, so the words are the only handle. Cuts change angle by ≥30° (a smaller change reads as a jump, not a cut) and land ON ACTION wherever the beat allows.
- One active mover per 5 seconds of dialogue coverage; the listener's job is reaction, and the reaction is written (BP-2 muscle recipes), never left to the model.

### Frame-sheet QA and risk-first fire order (cine #15)

- CONTINUITY QA runs on a FRAME SHEET: the first and last frames of every unit, laid out in cut order, read in ONE PASS PER MISTAKE TYPE (identity pass, wardrobe pass, light pass, axis pass) — a single mixed read misses what a typed pass catches. This is the eye-half of the STRONG REFERENCE joint check, given a procedure.
- FIX ORDER at the seam, cheapest first: TRIM → CUTAWAY → REORDER → FLIP → RE-RENDER. A seam problem is an edit problem until all four cheaper fixes fail; re-render is the last resort, not the first instinct.
- RISK-FIRST FIRE ORDER inside a volley: the shot that proves identity + voice + light fires FIRST, prop-interaction second, easy atmosphere coverage LAST. A volley that opens on atmosphere spends its budget proving nothing; if the proof shot fails, the whole scene design changes while change is still cheap.
- J/L CUTS hide generation seams: at assembly, let a unit's sound lead the picture in (J) or linger past it (L) wherever the seam shows — the ear forgives what the eye catches. (Sound = the take's native audio bed and the master track only; this changes no audio law.)
