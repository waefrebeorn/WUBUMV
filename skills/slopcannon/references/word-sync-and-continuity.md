# Word-sync and continuity method

> Extracted verbatim from the slopcannon SKILL.md on 2026-12-14 (section: WORD-SYNC / CONTINUITY METHOD). The skill body carries the always-on law; this file carries the measured depth for that topic.

## WORD-SYNC (2026-11-04, user standard) — the whole game

Word sync is not a QC extra; it is the assembly itself. Every word on
screen is synced to the word in the song, by conversion math. The visible
word layer — grey caption whose keyword fills yellow as the word is sung, plus
one tilted label popping on a sung word — is an ASS pass built from the SONG's
word times (`SONG_WORDS.json`), never from the take's own audio: the take's
speech is invented, so a layer timed to it points at a clock the song does not
have. Build it with the repo's `tools/visual-forms/kinetic_ass.py` (HIGHLIGHT
preset) rather than hand-typing karaoke tags; recipe and the faster-whisper
numpy trap are in `references/word-sync-text-layer.md`.

- MEASURE BOTH SIDES: the song's word times come from LYRIC_TIMELINE.md /
SONG_WORDS.json (measured, never the sheet where performance differs).
Each take's sung word times come from transcribing the take's own
generated audio with word timestamps. Slot alignment is not word
alignment: a take placed by its window while its words sit elsewhere
in that window is NOT synced, and never ships as sync.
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
phrases; it does not chop words. The warp actually applied is
PHRASE-LEVEL AND SMOOTH — one factor (or one linear ramp) per sung
phrase, never per-word setpts steps inside a phrase. Per-word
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
take's own generated audio. Transcribe every take per word; each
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
- PORTAL-CHAIN TRANSITIONS — THE LOOPHOLE (2026-11-15, Kurupuri / LoopHole Project study). Alongside frame chaining, a take may be built as a link in a portal chain: it OPENS with an arrival (a character or object falls, drops, or enters from above into the world) and CLOSES with an exit through a clearly visible portal — hole, door, screen, mouth, drain — that the next take's world sits behind. The joint is a designed EVENT, not just a matched frame, so the chain survives world changes that break frame chaining. UNIVERSAL-JOINT HEADS AND TAILS: give the takes of a chain one standard entry state (arrival-from-above) and one standard exit state (exit-through-portal) and any take can follow any take — a replacement-pack take only has to satisfy the joint contract, not match a specific neighbour. Bumper form: fall in on the downbeat, one threat/transformation event, run, jump out on the final hit — the exit loops back to the opening fall, making the bumper literally loopable.
- AUTOGENERATED IMAGE-REFERENCE STACK, PER PROJECT. At plan time, generate the project's own reference stack: one start/end reference pair per scene, built from the project's own material (its style lock, its KEEP takes, its anchor stills) — never one anchor still reused across scenes. The stack is a project file (REFERENCE_STACK.md + work/stills/stack/), written before volley 1, and every vehicle names the stack frames it uses.
- TIME THE PROMPTS FROM THE MUSIC. Prompt timing comes from the measured track: beat grid, onset times, word times (LYRIC_TIMELINE.md / SONG_WORDS.json). Each prompt carries its motion beats keyed to the song's own events (brass stabs, word onsets, downbeats) — never a generic "then it moves."
- PLAN A FULL 10 SECONDS OF PROMPT. Every 10s take gets motion planned across the whole duration: what moves in seconds 0–3, 3–7, 7–10, keyed to the song. A prompt that only describes an opening image and hopes for the rest is not a vehicle. Empty motion (a held frame with nothing moving) is cut at assembly — the take's usable span is its in-motion span.
- EDIT USING IN-MOTION SHOTS. Assembly cuts land only on frames already in motion (measured frame-diff above the scene's live baseline at the cut frame). Cuts never land on a still, a hold, or an anchor-still head: trim every take's anchor-still head before it enters the cut. A cut that lands on a still is a QC fail.
- STOP-START FLOW IS A QC FAIL. A take that reads still → burst → still, or a master that reads stop-start across joints, fails G6 even if every word lands. Continuity is checked at the joints: the last frame of take N and the first frame of take N+1 must match in framing, lighting, and subject position (frame-diff + eye read) before the joint ships.

