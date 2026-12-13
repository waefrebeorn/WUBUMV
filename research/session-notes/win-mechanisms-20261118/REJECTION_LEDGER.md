# REJECTION LEDGER — every mechanism that says NO, what it cost

Audit date: 2026-11-18. Evidence: the E2/E3 production record on disk
(GATE_LOGs, DECISION_LOGs, master-gate verdicts under
`wubutv-network/new-era/morph-episodes/`) plus the Slopcannon MV record.
Costs are stated in the units the record actually keeps: generation
calls, coordinator sessions, whole masters. Wall-clock hours are not
logged per gate; where a span is dated, the dates are given.

The shape the ledger exposes: **almost every expensive rejection was
an upstream arithmetic or prompt defect discovered downstream.**
The two E2 episodes whose loads were inside the arithmetic from the
start (ONE SHORT E2, THE LAST SEAT E2) passed F-9 and the ear test
clean and shipped. Everything else paid at the most expensive stage
that could catch it — or at the user's screen.

---

## RANKED BY TOTAL COST ON THE RECORD

### R-1. Per-take picture-drift QC (IDENTITY / TEXT / PROP / PERFORMANCE / WARDROBE)
**Where:** template §5.1, after a take is generated.
**Fires on the record:**
- HOLD ON E3 (one day, 2026-11-18): 11 video calls fired across 3
  units; **7 takes killed, 2 more rescued only by rulings** (U1 t2 by
  the user's iconographic ruling, msgs 663/664; U3 t5 by a parent-ruled
  tail trim). Kills: U1 t1 (IDENTITY princess morph + TEXT "LA…"),
  U1 t3 (IDENTITY attractor head + TEXT "WATCHER" on crates),
  U3 t1 (IDENTITY — speaker rendered as a second Courier),
  U3 t2 (TEXT "COURIER" on the blank board + SPEECH prompt-leak),
  U3 t3 (PROP — palm holding objects under an "empty hands" line),
  U3 t4 (PROP — the "empty" tin rendered full of coins),
  U4 t1 (TEXT "ANSEL" on the blank board, speech 17/17 clean).
- ONE SHORT E3: U6 t1 killed (IDENTITY duplication + WARDROBE),
  U6 t2 killed (WARDROBE — the disc became a hat, second time).
**Cost per fire:** 1 video call **plus the chain multiplier** — a dead
unit blocks every downstream unit (SR1 chaining), so one kill
routinely ends the session. HOLD ON E3 production ran **10+
coordinator sessions in one day** and the episode was still unfinished
when the dialogue verdict paused it. U3 alone: 5 takes, 5 different
kill classes, across 5 sessions.
**Root causes (all upstream):** attractor surfaces designed large in
frame; absence facts ("empty tin", "blank board") asserted once,
early, or not at all; speaker face not image-bound; voice-direction
prose pasted into the vehicle (see R-6).

### R-2. Master-stage gates — ear test, F-9, Gate (f)
**Where:** template §5.4, after assembly. The most expensive place a
defect can be caught: the whole episode already exists.
**Fires on the record:**
- THE NIGHT LIST E2: **three masters built** — v1 F-9 FAIL, v2 F-9
  FAIL, v3 F-9 PASS but **ear-test FAIL** → episode shelved.
- HOLD ON E2: first master **F-9 FAIL** (run 2, protocol-correct);
  repair master passed F-9 and was then **user-rejected** (msg 579,
  "THIS WAS MISHMASH") — two masters, zero ship.
- ON AIR E2: master **ear-test FAIL** → **6 repair rounds, 12+
  generation attempts on the single unit U2** (takes 1–10B incl. two
  split-take composite designs) → repair closed UNREPAIRED, episode
  shelved. Root cause was script arithmetic: 38 words / 4 speakers in
  a 10 s unit at a measured, non-compressible ~0.3–0.45 s/word.
**Cost per fire:** one whole master (6 takes + assembly + full gate
stack) at minimum; an entire episode at worst. Three of five E2
episodes died or were shelved at this stage.
**The control group:** ONE SHORT E2 and THE LAST SEAT E2 passed F-9
and the ear test first time and shipped — their spoken loads were
inside the rate arithmetic from the script stage.

### R-3. The user's playback verdict (the gate above the gates)
**Fires on the record:** HOLD ON E2 repair master rejected after
passing F-9 (msg 579); HOLD ON E1 rated **one star** after passing
its gates (msg 513); ONE SHORT E3 delivered with F-9 + ear test +
Gate (f) all PASS and condemned the same day — not for its pictures
but for its dialogue method (msg, 2026-11-18 ~19:28 EST).
**Cost per fire:** everything spent below it, plus the method
rebuild it triggers. This is the ledger's central finding: **the
gate stack certified fidelity (words present, faces matching) while
the user was judging sense.** The rebuild (DIAGNOSIS D-1..D-8) found
the gates and the writing shared one vocabulary, so ledger-style
lines scored *better* at Gate E than speakable ones — the rejection
system was selecting for the failure it later rejected.

### R-4. Script-stage cold gates — Gate E, hear-before-it-moves, Stranger Test
**Where:** room stage, before any generation. Zero generation cost;
the cost is room rounds and days.
**Fires on the record:**
- HOLD ON E3 v5 script: hear-before **4 FAIL runs** (stumbles
  8→7→6→3→0), Gate E **4 FAIL runs** (4/12 → 12/12) — five script
  versions, ~10 cold reads by five independent readers each round.
  The script then passed everything — and its dialogue method was
  condemned by the user anyway (R-3).
- HOLD ON E2 script: Gate E FAIL, repair FAIL, FAIL again — resolved
  only by a **network-wide protocol clarification** (commit e68677c4)
  plus a one-line quote-lock, then PASS. The clarification pattern
  recurred: rotating failure sets where the audit's interpretation
  conflicted with standing form law.
- HOLD ON E3 v6 (rebuilt method): hear-before PASS all runs (zero
  stumbles — the method working), Gate E PASS, but the **Stranger
  Test failed all 5 readings** across 3 repair rounds — resolved by
  the parent's written Q2 unit-of-analysis clarification (Camp B
  joints), not by more rewrites. The gate's teeth were real; its
  unit of analysis was wrong for the form.
**Cost per fire:** one room round (cheap in calls, expensive in
calendar); the hidden cost is **false confidence** — a script that
passes 10 cold reads can still be carrying a method-level defect no
reader was asked to judge (pre-Stranger-Test era).

### R-5. Panel-stage gates — panel eye-gate, Sequence Gate, Animatic Gate
**Where:** template §3, before the first video call.
**Fires on the record:**
- HOLD ON E3 pre-pro: **24 of 24 image generations spent** building a
  six-view cast set for Ansel from a post-compaction *summary*
  instead of the cast card — the wrong man. Session blocked at 0
  video; remedy cost **+8 extension images** and a finisher session
  (verbatim rebuild passed first try — see WIN W-6).
- ONE SHORT E3: §3 gates ran **7 rounds across 2 blocked sessions**
  (Sequence FAIL ×5 by reader verdict) before a single video call;
  21/24 images spent. The last three rounds argued one prop's
  apparent size (too big → too small → too big) and were settled not
  by another render but by **measurement** (visual-grounding bbox
  ratios: disc/head 1.11 vs 1.01 — set-consistent).
- HOLD ON E3 panel nits: PEACH-face and LIME-face built but NOT
  GATED (expression register off-card), PEAK-U1-slam2 superseded
  (wardrobe + body-form defects caught at set review).
**Cost per fire:** image generations + whole sessions; cheaper than
R-1/R-2 per fire, but it fires *before* any video exists, so its
cost is pure runway.

### R-6. Per-take ASR diff (speech completeness / prompt-leak)
**Where:** §5.1, per take. Mostly a PASS machine on E3 (nearly every
killed take had verbatim speech — "the take is killed on picture
alone" recurs through the HOLD ON log), with two real kills:
- U3 t2: the word **"pause" spoken twice**, RMS-verified voiced —
  voice-direction prose ("her pauses are full stops") pasted into
  the vehicle was *spoken by the model*. Prompt-detail leakage
  (msg 581's named class), caught only after generation.
- ON AIR U2 repairs: ASR completeness + span gates fired on nearly
  every attempt (dropped last speaker, garbled "false", spans
  summing to 18.7 s against a 10 s container) — the mechanism worked
  perfectly; the defect it kept catching was written at script stage
  (see R-2 root cause).
**Cost per fire:** 1 take; the leak class costs a full refire for a
defect a 30-second text scan prevents (WIN W-4).

### R-7. Spoken-load / span audit (Pass 4, template §4.1)
**Where:** script/vehicle stage. On the E3 record this gate mostly
passed and *deserved* to: E3 units written to the tightened caps
(16–20 words, Camp B) delivered verbatim speech on first takes
(ONE SHORT E3: U1–U5 all PASS at t1). Its historical cost is the
inverse — the episodes written **before** the audit existed in
measured form (ON AIR E2's 38-word unit) paid R-2 prices. The
audit's weakness: its rates were generic estimates until the ON AIR
record measured the real ones (0.3–0.45 s/word, pauses that
direction does not remove).

### R-8. Session-cap and tool-layer stops (friction, not judgement)
The 6-successful-calls session cap and the session-repeat bar turned
single kills into multi-session episodes: ONE SHORT E3 took 4
production sessions, HOLD ON E3 10+. Each restart re-pays
context-loading and re-derivation. Not a quality gate — but it
multiplies the cost of every fire above, and it is why a kill in
unit 6 of 6 costs a new session, not a new call.

### R-9. MV-side gates (Slopcannon record, for completeness)
- **G2 subtitle/text failures** were historically the top MV reject
  class (MV-14: 5 of 7 rejects) — reduced by the vehicle footer
  discipline, i.e. already converted to a win mechanism once.
- **G7 wrong-lyric gate** (take-ASR word-set overlap < 0.5 → REJECT):
  plan-sourced prompts produced 1/65 false rejects vs 6/65 for
  text-only — the measured proof that prompt sourcing, not gate
  tuning, moves the reject rate.
- **Wordmark hard gate** ("~ WuBu ~" exact): one refire on drift,
  second drift = no ship. Fires rarely; cost is bounded by design.

---

## THE LEDGER IN ONE TABLE

| Rank | Mechanism | Stage | Fires (E2/E3 record) | Cost per fire |
|---|---|---|---|---|
| R-1 | Per-take drift QC | take | 9 kills + 2 ruling-rescues | 1 call + session (chain block) |
| R-2 | Ear test / F-9 / Gate (f) | master | 6 master-level fails, 3 episodes shelved | 1 master – 1 episode |
| R-3 | User playback verdict | above gates | 3 (E1, E2, E3-dialogue) | everything + a rebuild |
| R-4 | Gate E / hear-before / Stranger | script | ~15 FAIL runs | 1 room round; false-confidence risk |
| R-5 | Panel / Sequence / Animatic | pre-pro | 24+ images burned; 7 §3 rounds | images + sessions |
| R-6 | Per-take ASR / prompt-leak | take | 2 kill classes | 1 take |
| R-7 | Spoken-load audit | script | (preventive; see R-2 for its absence) | — |
| R-8 | Session caps / repeat bars | infra | every multi-kill episode | +1 session per restart |
| R-9 | MV G-gates / wordmark | take | G2 historically top MV class | 1 take |

**Reading:** the pipeline does not have a gate-quality problem; it
has a *defect-arrival* problem. The gates mostly catch real defects.
The defects arrive because the prompt/design layer ships known
failure shapes — unasserted absences, unbound speaker faces,
attractor surfaces framed large, loads beyond measured speech
arithmetic, panels built from summaries — and each shape is only
discovered by paying for the generation that fails on it.
WIN_MECHANISMS.md is the conversion list.
