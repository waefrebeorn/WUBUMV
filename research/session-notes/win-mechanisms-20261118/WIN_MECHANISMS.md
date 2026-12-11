# WIN MECHANISMS — winning upstream instead of rejecting downstream

Doctrine (user msg 695, 2026-11-18): *"too many rejection mechanisms
instead of win mechanisms to win by being better in prompting."*

Every mechanism below is stated the same way: the failure it kills,
the evidence, where it lands, and an honest status — **PROVEN** (it
has already held on our record), **PROVEN-ELSEWHERE** (field evidence
only), or **PROPOSED** (designed, not yet fired). The pattern across
the proven ones is the doctrine in miniature: every fix that held
was a *prompt-side* change; every failure that migrated was a defect
whose prompt-side fix hadn't been written yet. HOLD ON U3's log says
it in one line: five takes, five different kill classes, **"the
failure migrates, it does not repeat"** — because each refire carried
the previous class's prompt fix. Win mechanisms are how the first
take gets all of the fixes at once.

---

## W-1. The Absence Block — every load-bearing absence, asserted late, in positive terms
**Kills:** R-1 PROP/TEXT classes (full tin, held objects, lettered
blank board) — three of U3's five kill classes and U4's kill class.
**The move:** at vehicle build, inventory every absence the unit's
story depends on (empty tin, empty palms, blank board, no coins
anywhere) from the locked script's facts, and close the vehicle —
*after* the action sentences, near the speech block — with one
assertion per absence, stated positively and concretely: "the coin
tin is empty — bare rusted metal inside it, nothing in it; no coins
in the tin, no coins on the counter, no coins anywhere in the
scene." One early mention does nothing (U3 t4's vehicle said "open,
empty coin tin" once, early, and the tin rendered full).
**Evidence: PROVEN, 3-for-3 at its debut loci** — board blank
(U3 t3, after t2's "COURIER" kill), palms empty (U3 t4, after t3's
held-objects kill), tin empty (U3 t5, after t4's full-tin kill).
**Honest limit:** U4 t1's board lettered "ANSEL" *despite* the full
hardening set — the assertion is necessary, not sufficient, when
the surface sits large in frame. That residue is W-2's job.
**Lands:** template §4.4 — a generated ABSENCE INVENTORY field per
unit (derived from the script, checked at pre-flight: every scripted
absence fact has a matching closing assertion).

## W-2. Attractor-surface geometry — design blank surfaces small, background, or out of frame
**Kills:** the W-1 residue (R-1 TEXT class on declared-blank
surfaces: "LA…", "COURIER", "ANSEL", "WATCHER"-on-crates).
**The move:** a named blank surface in a named set is a *text
attractor* — the model letters it because the scene tells it the
surface is for writing. Counter at the design layer, not the prose
layer: PEAK panels compose declared-blank boards small, angled, or
background; units whose board must be large are designed board-free
(the standing fallback the U4 remedy already names); all real
in-world text rides PIL plates composited at assembly (already the
template's default carrier — make it the *only* carrier, designed
in from the PEAK, not fallen back to).
**Evidence: PROVEN as diagnosis** (U4 t1 gate log: the re-assertion
"did NOT hold it this time — the board sits large in frame");
**PROPOSED as a design rule** (no episode has yet been PEAK-designed
board-small from the start).
**Lands:** template §3 PEAK spec (blank-surface composition rule) +
§4.2 REFERENCE PRIORITY note.

## W-3. Speaker-face binding + the casting rule in words
**Kills:** R-1 IDENTITY speaker-swap (U3 t1: the speaker rendered as
a second Courier — a designed speaker played by another character).
**The move:** in every speaking unit, bind the *speaker's* canonical
face panel as an image in the call itself (not text-carried, not
assumed from the chain frame), and state the casting rule in words
in the vehicle: exactly one Courier; Laura is the woman in the
forest-green work shirt with the chalk stub.
**Evidence: PROVEN** — introduced at U3 t2, identity then PASSED in
t2, t3, t4, t5 and U4 t1 (five consecutive takes, two units). The
gate log records it verbatim: "LAURA-face image-bound + the casting
rule in words is the working fix for speaker identity."
**Lands:** template §4.2 — speaker-face binding becomes the default
REFS_BOUND entry for any unit with speech, non-waivable without a
logged reason.

## W-4. The prompt lint — meta-word scrub and name hygiene, run before firing
**Kills:** R-6 SPEECH prompt-leak (U3 t2's spoken "pause" ×2) and
the B-4 name class (cast names in free prose render as on-screen
text or get spoken).
**The move:** a mechanical scan of the assembled vehicle, outside
the fenced speech block, for speakable meta-words (pause / beat /
clause / hesitation / full stop / colon / says + stage-direction
vocabulary) and for cast names outside the line wrapper and
reference labels. Thirty seconds of grep before the call instead of
a refire after it. Voice specs are *scrubbed forms only* — the raw
spec's speakable phrases never enter the vehicle (the session-8
audit pattern, generalized from habit to script).
**Evidence: PROVEN** — the manual scrub held three consecutive U3
takes (t3/t4/t5 ASR clean) and U4 t1 (17/17, no meta-word spoken).
What is proposed is only the automation: today it is a human audit
logged per session; it should be a script with a pass/fail printout
filed in work/qc/.
**Lands:** pre-flight script spec (`lint_vehicle.py`: word list
versioned with the method) + checklist item; template §4 note.

## W-5. Span arithmetic from a measured rate card
**Kills:** R-2's most expensive root cause — ON AIR E2's 38-word /
4-speaker unit, which burned a master plus 12 repair attempts
across 6 rounds and still shelved the episode.
**The move:** budget every unit against *measured delivered speech*,
not a generic words-per-second guess: delivered speech runs
0.3–0.45 s/word and does not compress on direction; pauses survive
direction; a generation's speech expands toward its container
(Container Law). Each show keeps a RATE CARD — its own measured
s/word and pause behaviour from landed takes — and the §4.1
spoken-load audit computes span_cost from the card. Camp B (one
speaker per unit) stays the default; a second speaker is a budget
event, not a casting convenience.
**Evidence: PROVEN in both directions** — negatively, 12 times on
ON AIR U2 (every arrangement of an over-load unit failed: single
generations starved the last speaker, splits failed the span sum);
positively, every E3 unit written to the tightened caps delivered
verbatim speech at t1 (ONE SHORT E3 U1–U5 all PASS; HOLD ON's
tightest unit, U3 at 2.33 wps design, landed complete with tail to
spare).
**Lands:** template §4.1 — RATE CARD field per show (seeded with
the ON AIR measurements), audit reads the card, not a constant.

## W-6. Verbatim-or-nothing panel sourcing, face-first build order
**Kills:** R-5's biggest single burn — HOLD ON E3's wrong-man cast
set (24 images + a blocked session + 8 extension images).
**The move:** panel prompts quote the cast card's LOOK_BLOCK_
VERBATIM character-for-character — never a summary, never a
paraphrase, never the rejected panels. Build order: face first,
eye-verified against the block, hashed as CANONICAL_FACE_REF, then
bound as the conditioning image for every other view of that
character. (B-13's route split stands: on trained-identity routes
the face binds by reference instead; on our description-bound
route, verbatim in full.)
**Evidence: PROVEN** — the finisher's verbatim rebuild produced a
six-view set the Sequence Gate read as one man in all six views,
first try, after the summary-built set failed completely.
**Lands:** template §3 pre-step + pre-flight checklist (source of
every panel prompt = the card file, cited by md5).

## W-7. Measurement before re-render — settle panel disputes with numbers
**Kills:** R-5's slow bleed — ONE SHORT E3's §3 rounds 4–7, three
re-renders chasing contradictory reader verdicts on one prop's size.
**The move:** when two reads of a panel set disagree, widen the
sample and *measure* (visual-grounding bounding boxes, ratios
against a fixed reference in the same frame) before spending
another image. The measurement governs; the re-render is the last
resort, not the second round.
**Evidence: PROVEN** — the disc dispute closed on bbox ratios
(1.11 vs 1.01 by height; the "several times wider" claim was a
profile-view artefact), Sequence Gate signed on measured evidence,
zero further images spent.
**Lands:** §3 Sequence Gate procedure note (disagreement →
measurement step is mandatory before any repair render).

## W-8. First-frame / last-frame design packs — the joint is designed, not discovered
**Kills:** tail-drift and joint failures inside R-1, and the
PERFORMANCE-tail class (U3 t5: the pinned end state broke only in
the final ~0.5 s — a smile and lowering hands on the exact frames
the next unit chains from).
**The move:** per unit, the END STATE pin is paired with a closing
**tail-performance assertion block** in the vehicle (the U4 vehicle
already carries one, written *because* of t5): the final frames'
required state restated as picture facts at the end of the prompt —
faces flat or as pinned, hands where pinned, nothing relaxing.
PEAK panels are designed as the unit's first frame and the chain
frame as its last, at master aspect, so the SR1 joint is a designed
artefact on both sides.
**Evidence: PARTIALLY PROVEN** — the end-state pin + chain-frame
system held every ONE SHORT E3 joint and HOLD ON's J1; the
tail-assertion block is **PROPOSED-grade** (written into U4's
vehicle; its first full test is the v6 production now running).
The parent-ruled tail trim remains the disclosed fallback, not the
plan.
**Lands:** template §4.4 — TAIL ASSERTION field beside END STATE.

## W-9. Pre-ruled attractors — decide what the model wants to draw, before it draws it
**Kills:** the U1 saga inside R-1 — three takes (t1, t2, t3)
fighting the licensed-princess attractor on the Peach, at the cost
of two blocked sessions, for a rendering the user then ruled
*always acceptable* (msgs 663/664) and desirable (msg 665's maximum
iconographic casting + the cosplay key).
**The move:** at cast-card stage, classify every character
**ICONOGRAPHIC** (a famous form is the expected render; drift gates
do not apply to the iconographic traits; cosplay framing is the
sanctioned route when generation resists) or **ORIGINAL** (full
drift gates). The classification is written on the card, so no take
is ever again rejected for a trait the network wants.
**Evidence: PROVEN by ruling** — U1 t2, rejected on identity alone,
became the accepted U1 unchanged; U2–U6 then passed identity with
the princess form in frame. The three spent takes are the cost of
learning this *after* firing instead of at the card.
**Lands:** template §1 cast card — ATTRACTOR CLASS field.

## W-10. Dialogue that passes the ear by construction (the rebuilt method, kept)
**Kills:** R-2/R-3's deepest class — masters that pass every paper
gate and die on the user's screen (HOLD ON E2, ONE SHORT E3's talk).
**The move:** this win mechanism already exists and is now the
standing method — banter-first drafting, want carriage (wants
recovered from behaviour, never announced), fact spend, plainness
pass, contractions by default — with the Stranger Test at script
lock, where a rewrite costs nothing, instead of sense-making
discovered at the master, where it costs the episode. The v6
evidence: hear-before PASS with zero stumbles in every run (the v5
method needed five versions to get there), Q1 unanimous in all five
Stranger readings.
**Evidence: PROVEN at script stage** (v6 record); the master-stage
proof is the v6 production now running. The Q2 Camp B clarification
(parent ruling, in DIALOGUE_METHOD §3) is part of the mechanism:
the test's unit of analysis now matches the form it judges.
**Lands:** already landed (DIALOGUE_METHOD.md, template v5.1) —
recorded here so the doctrine names it as the win mechanism it is,
not as another gate.

## W-11. Specimen banks per character (voice + face + expression)
**Kills:** voice/identity drift across episodes, and flat
PERFORMANCE reads.
**The move:** each cast card carries 2–3 specimen lines in the
character's actual voice (B-5, landed), the canonical face ref
(W-6), and — new — a small expression set generated once per
character at bible stage (the HOLD ON §1 ledger shows expression
sets were *deferred for allowance* and never built; every
performance defect since has been paid per-take instead). The
template §5.4 REJECT_BANK (known drift stills per character) is
the negative half of the same bank: piloted on one show, it turns
per-take QC from discovery into matching.
**Evidence:** specimen lines **PROVEN-ELSEWHERE + landed** (B-5/B-10
confirmations); expression sets and REJECT_BANK **PROPOSED** (both
named in the current template/ledger, neither yet built).
**Lands:** §1 cast card (expression set field), §5.4 REJECT_BANK
pilot on HOLD ON.

## W-12. Per-model syntax cards — the wrapper is applied, never improvised
**Kills:** vehicle-format failures and exact-line corruption on
model switches.
**The move:** the colon form is the *script* layer; at vehicle
build, each line is rendered in the target model's own syntax from
its MODEL_SYNTAX card (Sora 2 Dialogue block / Kling tone
parenthesis / Seedance {} braces), with delivery tag (B-1),
listener state (B-2), and prompt-enhancement OFF wherever the route
exposes it. One verb per character per beat (B-3) is checked by
the W-4 lint's verb-count pass.
**Evidence: PROVEN-ELSEWHERE** (40-source online study, B-1..B-9);
on our description-bound native route the colon form + delivery
tags are already the landed subset.
**Lands:** template §0 MODEL_SYNTAX cards (already fields; the win
is treating the card as a build step with a checklist line, not
documentation).

---

## WHAT DOES NOT CHANGE

The gates stay. Ear test, F-9, Gate (f), the master-stage Stranger
Test, per-take QC — none of these are theatre; each has caught real
defects the layer above it missed, and the user's verdict outranks
them all regardless. The doctrine is not "fewer gates." It is:
**a defect class that has fired twice gets a prompt-side mechanism
with its name on it, and the mechanism is checked before firing —
so the gate's job becomes confirming a win instead of discovering
a loss.** The calibration ledger (template §5.4) is where the
conversion is tracked: every new kill class is logged with the win
mechanism it spawned, or explicitly marked none-yet.

## TOP 5 (by expected savings per episode)

1. **W-1 Absence Block** — kills the most frequent take-kill classes; proven 3-for-3.
2. **W-5 Rate-card span arithmetic** — kills the only episode-scale loss class; proven both directions.
3. **W-3 Speaker-face binding** — kills the speaker-swap class outright; proven 5 consecutive takes.
4. **W-4 Prompt lint** — converts a per-session human audit into a 30-second script; the leak class never reaches a call.
5. **W-9 Pre-ruled attractors** — one field on the cast card; would have saved 3 takes and 2 sessions on HOLD ON E3 alone.
