# WRITING LOOP — LANE 2: GAPS IN OUR OWN WRITING STACK (2026-11-27)

Order: user Telegram msg 1253 — "find more angles of writing and more gaps
by doing a loop again." Method: DA-pass-4-style disk audit of the writing
stack itself — the legibility synthesis (the standard), the new slate
packet + 37-family device index + annex Parts A–H, the five per-show
annex extracts, the E3 production brief template (the document
production actually runs on), and the one story written so far
(THE_BIG_JAR_E1_PLAIN_STORY_DRAFT.md — audited, NOT edited; verdict
quarantine held). Every gap cites file + line/quote. Fixes name the
file and the change; the parent applies them.

Headline: **the standard is strong and the bank is rich — but the
standard never landed in the production document, the five new shows
have no bibles or fixed casts, and each show's engine is still two or
three mutually exclusive engines banked side by side.** DA4 found the
research loop leaks at the ends; the writing stack leaks at the joints
— between the synthesis and the template, between the packet and the
bible stage, and between one episode and the next.

---

## G1 — THE NEW SLATE HAS NO BIBLES AND NO FIXED CASTS (highest damage)

The packet's own First Move #2 ordered: "Write show bibles for the 5
above under new-era/shows/ (replace, don't append to, the gutted
bibles)" (NEW_SLATE_PACKET_2026-11-25.md line 151). It was never done.
`new-era/shows/` contains only SHOW-1..SHOW-5 — the-machine,
the-tenth-second, the-roster, the-count, the-last-seat — the OLD
morph slate, each correctly bannered SUPERSEDED. There is no bible
file for THE BIG JAR, SHE TOOK MY FACE, NO TALKING AT THE TABLE,
ONE MILLION PETALS or MY LANDLORD IS A BABY. The packet premise
paragraphs (5–8 lines per show) are their only spec.

This is not a filing gap. The template's §1 cast cards are "built at
bible stage, versioned in the repo" — with no bibles, the bible stage
has no home, so every owed plain story must invent its cast inline:
names, genders, costume tokens, registers. Concrete damage already
visible in the bank (see G4): the FACE premise and the FACE annex
disagree about who the characters even are.

**FIX (parent):** before the next plain story, write the five bible
files (new-era/shows/SHOW-6.. or by name) at packet-premise length
plus a CAST block per show: names, genders, one costume token each,
who is home character / who is invader (see G11). Mark First Move #2
done in the packet in the same commit.

## G2 — THE LEGIBILITY STANDARD NEVER LANDED IN THE TEMPLATE AS FIELDS

The synthesis §3 standard is "written to be applied at script stage,
on paper, before any generation." The template is the artifact the
parent actually fills in per episode — and it contains no field for
the standard's headline items:

- **No SENTENCE field.** Synthesis item 0: the episode exists first
  as one published sentence; "every beat in the episode is one of its
  clauses being executed on screen." Template §2 storyline
  declarations carry PETTY_WANT / STATUS_CHANGE / FACE_AT_RISK /
  AUDIENCE_SECRET / QUOTABLE — no field records the sentence, and no
  field checks beats against its clauses.
- **No cold-viewer test block.** Synthesis item 9 names the five-part
  test (five-second questions / pantomime pass / caption test /
  proof question / loss question) "the headline check" at script
  stage. Grep of E3_PRODUCTION_BRIEF_TEMPLATE.md for the test's
  vocabulary (pantomime, five-second, proof question, loss question,
  legibility) returns nothing in §§2–5. What the template fields
  instead: the Stranger Test (dialogue-only — the exact instrument
  the synthesis demoted, §3 item 9: "The dialogue cold read survives
  as a floor check only") and the Quote-Back Taste Test. Both are
  worth keeping; neither asks "at the turn, what object is held up?"
  or "at the end, what visible thing has the loser lost?"
- **No proof-beat / re-spend fields.** Synthesis items 5–6 (proof is
  a positive picture; premise re-spent in ≥4 of 6 units) have no
  per-unit field; §4's skeleton never asks what the unit's transfer
  or proof picture is.

This is the precise failure the template's own provenance says it was
built to prevent: Pass 2 found the Pass 1 protocol "landed in 0 of 10
fields in any working artifact — guide-only." The 2026-11-25 standard
is currently guide-only in exactly the same way. A script can fill
every template field, pass Stranger + Taste, and still ship Part 3's
disease — an absence for a proof, a record for a loss — because no
field asks.

**FIX:** add a §2 block to E3_PRODUCTION_BRIEF_TEMPLATE.md —
LEGIBILITY (synthesis §3): SENTENCE (verbatim, = the shipped
caption) · FRAME_1_TABLEAU (protagonist / instrument / stake in one
frame) · PROOF_PICTURE (the object held up or the bodily event at
the turn; absence/deduction/text = not ready) · LOSS_PICTURE (the
visible thing the loser loses) · RE-SPEND COUNT (units where the
mechanism is physically advancing: _/6, ≥4) · PANTOMIME RETELL
(six unit tableaux, retold cold: PASS/FAIL). Six fields; the
synthesis becomes checkable in the artifact.

## G3 — THE TEMPLATE'S ANNEX STEP IS STALE: PARTS A–E IN A PARTS A–H WORLD

Template line 380–383, the ANNEX CONSUMPTION STEP (the DA4 F1 fix):
"extract the show's annex items from new-era/NEW_SLATE_PACKET_
2026-11-25.md (Parts A–E)". The annex now runs A–H; Parts F/G/H
alone carry 65 items, including the strongest late devices (THE
MASK TEST, THE WEATHER AUDIT, GUILT AS A GARDEN). The packet's own
CONSUMPTION CHECKLIST (packet lines ~50–56) correctly cites
"A#… / B… / C… / D / E / F / G / H". A parent following the template
literally — the template is the instruction — under-consumes by
three parts and never sees the conflict, because the extracts under
annex-by-show/ (which DO cover A–H) are named in the same step only
as "the starting point."

**FIX:** one-line edit, template line 383: "(Parts A–E)" →
"(Parts A–H)". Add to the same step: "if the packet's annex has
parts beyond the letter named here, the packet wins — update this
line in the same pass as any future fold." (Standing rule so the
next fold can't re-stale it.)

## G4 — EVERY SHOW'S ENGINE IS STILL TWO OR THREE ENGINES (the real conversion blocker)

The conversion queue (packet lines 42–45) lists all four owed
stories' blocker as "None (parent writes it)". That is false for
each show in a different, concrete way — the stories are unwritten
not for lack of a work order but because mutually exclusive banked
engines have never been ruled between:

- **SHE TOOK MY FACE — the cast contradicts itself.** Packet line 84,
  the premise sentence: "She stole **his** smile for the wedding
  photo, she stole **his** voice for the song, but she didn't expect
  **him** to come collect them in person" — male victim, female
  thief. The annex majority assumes two women: Part A FACE #7
  (packet line 390) "Both women carry the same faint seam line";
  the aesthetic_misss transplants address a female victim
  throughout ("I just wanted my face, like you"); the premise's own
  frame 1 says "a fruit character with NO mouth" — gender unstated.
  Also undecided: E1's feature scope. The serial engine says "one
  feature per episode," but the premise sentence promises two
  thefts (smile, voice). And the face-keeper/enforcer — load-bearing
  in Part E (the re-stamp ceremony), Part D (the buyer orders the
  collection) and the aesthetic_misss curtain item — appears nowhere
  in the premise's cast.
- **ONE MILLION PETALS — three engines.** (a) The premise (packet
  line ~127): a haggle serial — "each episode one seller, one scam,
  one real cost," she pays with things she is wearing and visibly
  diminishes. (b) Part B adi_8xx: an arena ladder — referee, printed
  rules, one opponent per unit, bouts, fouls named from a balcony.
  (c) Part G PETALS #1 (packet line 1048): GUILT AS A GARDEN —
  "This is the show's engine, already built" — hurts grow flowers
  on the *debtor's* skin, transferable, forgiven one bloom at a
  time. (a) and (c) have opposite body math: in (a) she *loses*
  substance as she gains petals; in (c) she *grows* substance as she
  accrues guilt. All three are banked as the show's engine; no
  ruling exists. The one-million count is also never reconciled
  with the unit economics: at one seller per episode, the tally's
  movement per episode is undefined — how many petals change hands
  in 60 seconds, and does the number ever visibly move?
- **MY LANDLORD IS A BABY — three growth rules + a form war.** The
  premise (packet line 137): "the baby grows one visible size each
  time he is paid." Part A LANDLORD #11 (zombieonearth_): every
  "no" makes "the baby grow one size and the tenant's room shrink
  one size." Part G LANDLORD #4: he "grows with every rent paid in
  fun… and shrinks on cash-only months." Paid / refused / paid-in-
  fun are three different ledgers. Worse, the show's FORM is
  undecided: the premise adopts the catyfavorite storybook track
  (first-person narration, one plain sentence per shot) as its
  whole engine — but the synthesis sanctions that form narrowly
  (§5, ON AIR: "the one sanctioned form in which this show may
  narrate" — for lore material), and the synthesis's Exchange Rule
  (§3 item 4: every line a move, answered in-unit) cannot be obeyed
  by narration sentences, which are answered by nothing. Annex
  LANDLORD #8 already hedges toward dialogue (the interrogation
  shape "for the one narration exception") — the bank is arguing
  with the premise and nobody has ruled.
- **NO TALKING AT THE TABLE — the loss trigger can't fire.** Premise:
  "The first one who talks loses his chair" — in a show whose law
  is zero words. The banked mechanism that makes the trigger
  visible (Part A #10: every word costs one chair-inch, sawn on
  camera) is an annex item, not the premise; ijeonguu transplant #5
  allows "one short transactional line" in flat contradiction of
  the zero-word law; Part E spends the episode's "one line" as a
  phone picture. Three different answers to "what may break the
  silence, and what does it cost?" — unruled. Cast is also unfixed:
  hosts? rivals? a recurring pair plus guests? The premise says
  "two rivals" in frame 1 and "new guest/invader each episode" in
  the engine — the pair's identity (names, silhouettes, tokens) is
  nowhere decided.

**FIX:** one ruling block per show, written into the new bible
files (G1) before the plain stories: ENGINE (one, named, with the
losing variants explicitly retired to "reserve"), CAST (names /
genders / tokens / home-vs-invader), LEDGER RULE (the one body-math
sentence). Then correct the conversion queue's Blocker column —
"None" becomes the ruling each story actually waits on, so the
queue stops lying about why it's stalled.

## G5 — THE BIG JAR DRAFT HAS FOUR STORY HOLES ITS OWN CHECK DOESN'T CATCH

Quarantine respected: the draft is audited, not edited. Its printed
legibility check claims PASS on all five synthesis tests. Four
problems survive that check:

1. **The key comes back from nowhere.** Beat 5: the short neighbour
   "puts in the last thing he has — his door key. The jar reaches
   the FAIR DAY line." Beat 6: he walks beside the loser "holding
   the door key he won back." The key is inside a full, sealed-by-
   weight jar being carried home on the tall neighbour's head; no
   beat retrieves it, opens the jar, or pays it back. As staged,
   the winner's closing prop teleports. (Part D BIG JAR #2 banks
   the fix's shape — the giver "watches the fair from outside his
   own locked door" — i.e., the key staying IN is a feature; the
   draft instead silently returns it.)
2. **The win condition is undefined for a shared jar.** Both
   neighbours fill ONE jar (premise: "race to fill the big jar").
   Beat 5's key tips the shared fill to the line — why does that
   make the *short* neighbour the winner and the tall one the
   carrier? Beat 4's "the jar passes the short neighbour's side"
   invents a per-side fill reading that beat 1 never establishes
   (one jar, one fill level — a cold viewer cannot see "sides").
   The draft never states the scoring rule the audience is meant
   to referee by.
3. **The cheat is discovered, never shown — the audience is not
   ahead.** Synthesis §3 item 10 retains the gutting's one working
   part: "the cheat shown in U1 (the audience ahead of the town)…
   the cheat must delete or take something the viewer has read and
   priced." Draft beats 1–2 show honest filling only; beat 3
   *reports* the night-time re-use ("has been putting the same
   tile in twice, taking it out at night") in the same beat the
   town learns it. Viewer and town convict simultaneously, off a
   held-up tile that carries no mark — indistinguishable from any
   other tile, so the "positive picture" is a picture of *a* tile.
   The fix is already banked and even flagged in Part B's header
   (eatsimple_x #4: the paint spot shown going in twice BEFORE the
   accusation; DEVICE INDEX #35 THE COLOUR MATCH) — but the draft's
   self-check does not note that its proof beat currently fails
   the standard it cites, and the check's PASS will read as settled
   when the user approves the plot.
4. **No face ever changes.** The six beats contain no reaction beat
   at all — no poster-size emotion (synthesis Rule 10 / §3: every
   beat closes on a face changing state). The tall neighbour pays
   dinner, chair and hat without a single beat of loss landing on
   him; beat 6's carry is a picture, but whose face ends it is
   unstated. The draft's check doesn't test Rule 10 — its five
   bullets are the synthesis's five *summary* lines, not the §3
   standard's ten items (sentence-first, frame-1 tableau, exchange
   rule and button-as-person also go untested — excusable at plain-
   story stage for dialogue items, not for the button: beat 6 IS a
   person carrying a loss, the draft just never says so).

**FIX (at script stage, post-verdict, per the draft's own terms):**
(a) decide the key: it stays in (locked-door coda, Part D #2) or a
beat retrieves it in public; (b) state the scoring rule in beat 1
(first man's things to touch the line / a painted mid-line per
side — pick the one a frame can show); (c) move the cheat on
screen before the accusation — one night beat, marked tile, per
Part B's flagged fix; (d) add the reaction beats to the story
before dialogue exists. Also amend the draft-stage check template:
plain-story checks cite synthesis §3 items by number, not the
five summary bullets.

## G6 — THE SYNTHESIS STILL GIVES LIVE ORDERS FOR DEAD SHOWS

The packet head rules: the HOLD ON Part 4 proposal is DEAD, and
HOLD ON / CLAIM WINDOW / ONE SHORT / THE LAST SEAT / ON AIR / THE
SHOP are retired premises. But the synthesis — the document the
packet itself names as the surviving standard ("What survives: the
LEGIBILITY SYNTHESIS writing standard") — still contains, with no
superseded banner: §4 "HOLD ON PART 4 — CONCRETE APPLICATION
(PROPOSAL)" (SYNTHESIS.md line 624), a full six-unit beat sketch
with booked facts and a compliance checklist, and §5 "WHAT THIS
MEANS FOR THE OTHER FIVE SHOWS" (line 747), five sections of
amendments for the retired slate. This is DA4's F3 disease —
corrections never propagate to the corrected file — recurring
inside the writing stack one pass after it was diagnosed in the
research stack. Anyone (or any future session) reading the standard
alone receives detailed, confident instructions to build a wedding
episode for a cancelled show.

**FIX:** prepend a SUPERSEDED banner to synthesis §§4–5 (two lines:
"§4's Part 4 proposal and §5's old-slate amendments are superseded
by NEW_SLATE_PACKET_2026-11-25.md (2026-11-25 remake order); §§1–3
remain the standing standard"), exactly the F3 banner pattern.
Nothing deleted — provenance kept, authority removed.

## G7 — THE EXCHANGE RULE AND CAMP B ARE BOTH STANDING LAW, UNRECONCILED

Synthesis §3 item 4: the Exchange Rule "SUPERSEDES the gutting-era
one-speaker-per-unit grammar and the Camp B unit shape that produced
pronouncement units… a unit is one *exchange*." The template (v7
delta, line ~196) rules the opposite direction of travel: "the
F-25 spoken-load caps, the Container Law, Camp B, the ear test…
all stand exactly as written," and its machinery still enforces
the old shape — §4.4's per-beat verdict includes "SPLIT TO CAMP B"
(line 654), and the amendment register (line 1162) records "Camp B
(one speaker per clip) is the default." The two documents were
both edited after the synthesis (template v7, 2026-11-25 — the
same day as the remake) and neither names the conflict. In
practice the parent will obey whichever document is open. A unit
built as an exchange (two speakers, ~13–15 words total) is
buildable under the load caps, but the template gives no field
shape for it: §4.1 audits spoken load per speaker, not per
exchange, and Camp B remains the named fallback a stuck unit is
split *into* — i.e., back into pronouncement shape.

**FIX:** one amendment paragraph in the template §4 preamble:
"For new-slate shows, the unit shape is the EXCHANGE (synthesis
§3.4): two speakers may share a unit inside the F-25 caps; Camp B
is a generation fallback for a failed take, not the script's unit
grammar; §4.1 audits the exchange's total load." Retire "SPLIT TO
CAMP B" as a *script-stage* verdict (keep it at take stage).

## G8 — THE JOINT TEST WAS DROPPED IN THE REWRITE AND NEVER REPLACED

The old system's one structural story tool was the Therefore Test
(beats join by "therefore" or "but," never only "and-then") — the
synthesis autopsy itself leans on it ("its five joints are
therefore-joints on paper"). Synthesis §3's ten items contain no
joint rule: they govern the sentence, frame 1, the stake, the
ledger, exchanges, proof, re-spend rate, the button, onboarding,
and what survives. A script can pass all ten and still chain
and-then *between* units — the standard tests units and endpoints,
not the seams. The coverage map is thinnest exactly where episodes
sag: middles and transitions. (Template STATE_CLOSE = STATE_OPEN
covers wardrobe/prop continuity across the seam — production
state, not story causality: nothing anywhere requires unit N+1 to
open on unit N's consequence.)

**FIX:** restore the joint test as synthesis §3 item 6b (or a
packet-level standing line): "Every unit opens on the previous
unit's consequence or reverses it ('therefore' / 'but'); a unit
that merely follows ('and then') is cut or rebuilt" — plus one
field in the G2 legibility block: JOINTS (per seam: therefore /
but / AND-THEN). One line of doctrine, one field; the middle gets
a rule for the first time.

## G9 — NO VERDICT FEEDBACK LOOP EXISTS ANYWHERE IN THE STACK

The user's verdicts are the only taste instrument that has ever
caught this failure class — that is the premise of the synthesis
itself (occasion: msgs 1066/1070). Yet no artifact in the writing
stack records a verdict against a script, and no step requires
reading verdicts before writing:

- The synthesis is a one-off autopsy of ONE episode (Part 3).
  The other blanket-rejected work was never autopsied against the
  standard: does §3 explain the HOLD ON E2 ear failure ("dialogue
  matched ASR and still sounded like nonsense spoken")? It cannot
  — the standard is entirely visual/dialogic-structure; the
  *performed-ear* failure class has no item in §3 at all, and the
  template's hear-before-it-moves (which does address it) is never
  referenced by the synthesis or the packet.
- No file holds a verdict ledger for writing (predictions vs
  outcomes): which cold-viewer items a shipped script passed, what
  the user then said. Without it, every new standard is built from
  the single most recent verdict — the stack has no memory of its
  own calibration. (Release-side verdicts.jsonl exists for posting
  priority; nothing maps a verdict back to the script that earned
  it.)
- The plain-story stage — instituted precisely because the user
  must judge story before production (msg 743) — has no non-author
  check and the draft self-grades (G5): the first external read of
  a new-slate story is the user's, and the artifact he receives
  arrives pre-stamped PASS on all five checks by its own author.

**FIX:** (1) Create `new-era/VERDICT_LEDGER.md`: one row per
shipped/judged piece — script, §3 items passed at lock (from the
G2 fields), user verdict verbatim + date, the item the verdict
indicts. Seed it with the known rows (HOLD ON E2 "mishmash," E3
Part 3 blanket rejection, CLAIM WINDOW pilot praise, ONE STAR
calibration). (2) Add one line to the template §2 checklist:
"VERDICT_LEDGER read for this show's last verdict before drafting:
Y/N." (3) Plain-story drafts carry their legibility check as
QUESTIONS for the user ("does the key beat read?"), not PASS
stamps — or a second reader grades them; author's own PASS marks
come off the artifact the user judges.

## G10 — FORMAT IS UNDECLARED FOR THE NEW SLATE; NO COMPRESSION DOCTRINE

Every device in the bank was proven in vertical, longer forms —
60s to 411s (the adi feature), 84–185s melodramas, a 924s season
post. The new slate's format is nowhere declared in the packet:
no unit count, no unit duration, no aspect. The template silently
supplies the old slate's shape (§4 "repeat ×6" units), and NO
TALKING's banked anthology rhythm (several short complete gags,
each unit re-opening) may not fit a symmetric 6×10s skeleton —
nobody has checked. Nor does any document confront the standing
performance fact (in MEMORY, absent from the whole writing stack):
the only format that has ever performed for this network is the
10-second bumper. The stack plans five 60-second shows against a
record that says 60-second shows are exactly what has never
landed, without one line acknowledging the bet or what would make
it pay off this time.

**FIX:** declare the format in the packet slate header (units ×
seconds, aspect, per show where it differs — NO TALKING's gag
rhythm named explicitly), and add a three-line COMPRESSION note
per show in its bible (G1): what the source format's engine does
across 400s that this show must do across 60 — which device
carries the compression (re-spend rate is the current implicit
answer; say so, per show).

## G11 — LORE ASSIGNMENT AND TEXTURE ARE UNDECIDED FOR MOST OF THE SLATE

Standing lore: invader fruit/brainrot characters are taking over;
home characters know it and lose. The packet keeps gentrification
as "TEXTURE only… shown on bodies and sets, never explained." But
no document assigns the sides per show. In SHE TOOK MY FACE, is
the thief an invader wearing a home character, or a home character
stealing? The annex argues both ways at once (thecontentlab01
items frame the thief inside a home/family; aesthetic_misss items
print the stolen face on "the invader's products"). In THE BIG
JAR, the draft's one open item is the background texture ("fruit
characters moving into the emptied houses") — a good instinct that
exists for exactly one show; PETALS builds the invader into the
premise (in the chained garden) while NO TALKING and LANDLORD
have no texture spec at all (LANDLORD Part H #4's HELP CARD —
direct viewer address "under our lore law" — is rationed in the
annex but the lore law it cites is never stated in the packet).

**FIX:** in each bible (G1), one TEXTURE line: who is invader,
who is home, what the takeover looks like in this show's world in
one recurring background beat per episode. Five lines total; the
lore stops being a premise-level claim and becomes castable.

## G12 — SMALLER CONTRADICTIONS QUEUED FOR SCRIPT-STAGE RULINGS

Individually minor; collectively they guarantee the script-stage
parent re-litigates the bank instead of writing. Each needs a
one-line ruling in the relevant bible (G1), not a new study:

1. **Count-as-proof.** BIG JAR premise (packet line 77): "Proof
   beat: a produced object, **never a count**." Against it: Part A
   BIG JAR #1 (judge paints the running count on the glass), Part
   D BIG JAR #1 ("exact-count symmetry… counted aloud by the
   judge"), Part B eatsimple_x #1 ("CALL THE COUNT"). Scoreboard
   vs proof is a real distinction; the bank blurs it in both
   directions with no ruling.
2. **Three placements for the WORN NUMBER on BIG JAR** — painted
   on the jar (A #1), chalked on chests (A #17), stamped on
   foreheads (Part E). The DEVICE INDEX says "the per-show pick
   is made at script stage and recorded in the script header" —
   fine, but with three live options and no default, E1's script
   stage starts with a design meeting. Pick the default in the
   bible; variants stay reserve.
3. **Title doctrine ×3.** Synthesis item 0 (the episode sentence
   ships as caption/title) vs template §0 "TITLE (funnel
   grammar)" vs Part B seb transplant ("THE TITLE IS THE SCRIPT'S
   OWN QUESTION → all five shows' post copy"). Three instructions,
   three different titles.
4. **PETALS stake display.** Premise: a tally board "painted
   bigger each unit… never a ledger read-out" vs Part A #2 (the
   tally on a TV in a shop window) vs Part A #8 (the count over
   heads, answered per move) vs Part H #3 (two printed prices).
   One display mechanic must be the show's; the rest are clutter
   a cold viewer would read as different shows.
5. **FACE finale pile-up.** The bank holds at least four finale
   shapes (self-peel handover A #7, discarded mask H #3,
   grievance-recap collection Part B aderonke, buyer-ordered
   collection Part D #1) with no episode-count or arc plan that
   says which ends the serial — and no arc math anywhere: how
   many episodes, what escalates between them, when the engine
   must change. Diminishing returns (index #7) is banked as a
   device but wired into no show's season shape.

**FIX:** a RULINGS block at the foot of each bible (G1): one line
per open contradiction — picked option, retired options named.
Target: zero open contradictions per show before its E1 script.

---

## CONVERSION QUEUE — THE TRUE BLOCKER PER SHOW (correcting packet lines 42–45)

| Show | Packet says | Actually blocking |
|---|---|---|
| SHE TOOK MY FACE | "None" | Cast ruling (victim/thief genders contradict premise vs annex, G4) · face-keeper in or out of the cast · E1 feature scope (sentence promises smile+voice; engine allows one) · lore side of the thief (G11) |
| NO TALKING AT THE TABLE | "None" | Silence-law ruling: what may break it and at what visible cost (premise trigger vs A #10 chair-inch vs one-line exceptions, G4) · the recurring pair's identity/tokens · format fit (anthology rhythm vs 6×10s skeleton, G10) |
| ONE MILLION PETALS | "None" | Engine ruling among haggle-serial / arena-ladder / guilt-garden, incl. opposite body math (G4) · the count's per-episode movement · her name/cast |
| MY LANDLORD IS A BABY | "None" | Form ruling: narration engine vs Exchange Rule (G4) · growth-rule ruling (paid / "no" / paid-in-fun) · tenant's name · how a non-speaking principal is cast-carded under a template whose §1 assumes speakers |

None of these needs the user. All four are parent rulings the
packet's queue currently papers over — which is how the queue has
sat at "not started" with "no blocker" while the bank grew by
65 items.

## HEALTHY — WHAT THE AUDIT COULD NOT BREAK

- **The per-show extracts are complete and honest.** All five
  annex-by-show files cover Parts A–H, carry evidence tags
  ([ASR] / [frames] / [frames+inference] counts verified per file),
  and state their refresh path. DA4's F1/F7 fixes landed and held.
- **The device index works.** ≈ DEVICE INDEX annotations are
  present and accurate in Parts B–H; mutually exclusive variants
  are at least *collected* under one family (the failure is
  unmade picks, G12 — not unfindable duplicates, which was DA4's
  F2 and is fixed).
- **The synthesis autopsy is the real thing.** §2's Part 3
  dissection is mechanistic, evidence-cited, and its §3 standard
  correctly retires the exact devices that failed (absence-proof,
  one-word climax, pronouncement units). The standard's problem is
  deployment (G2, G6), not content.
- **The BIG JAR draft's plot skeleton is sound** — cheat → payment
  dwarfing the cheat → last-thing gift → bodily carry is the
  studied factories' shape; its holes (G5) are beat-level and
  fixable at script stage without touching the story the user is
  judging.
- **The verdict quarantine held through eight folds.** Every annex
  part marks BIG JAR items post-verdict ammunition; the draft file
  is byte-untouched since 2026-11-26.

## SCOPE NOTE

Read in full: SYNTHESIS.md; NEW_SLATE_PACKET_2026-11-25.md (all
1,113 lines); THE_BIG_JAR_E1_PLAIN_STORY_DRAFT.md; DA4.md. Read in
structure + writing-relevant sections: E3_PRODUCTION_BRIEF_TEMPLATE.md
(authorship block, §§0–2 in full, §3–§4 skeletons, §5 headings,
amendment register — production/QC machinery in §§4.2–5.5 sampled,
not line-audited; a template gap inside take-level QC fields is
out of this lane's scope). Annex extracts: headers + Part A in full
per show, item/evidence/part counts verified by grep across all
five. Not audited: DIALOGUE_METHOD.md and THE_NEW_STANDARD.md as
standalone files (their content reaches the stack through the
template, which was audited); the old shows' bibles beyond their
SUPERSEDED banners; nag/cron migration for the new slate names
(packet First Move #3 — a machinery question, flagged here only
where it touches bibles).
