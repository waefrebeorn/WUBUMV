# Slopcannon QC — scored gates, triage, no silent passes

Stage 5 of Engine v2. QC is a separate pass with named gates, not
adjectives in a prompt. A failed gate is a reroll reason or a plan
rewrite, never a note. Every take gets a QC row before it can enter
the cut; no master assembles with a failed gate open.

## The gates

- G1 Character consistency: same character across first/mid/last
  appearance (face, hair, outfit, prop). Drift = fail. Compare stills,
  never memory: a take is not consistent because the last take was.
- G2 Zero unwanted on-screen text: any legible letter, number, word,
  glyph, or sign text in generated footage = fail, including a single
  glyph and including text on a structure the vehicle told to be
  blank. Blank panels are text-clean; lettered panels are not, even
  partial ("TOL" counts). Captions live only in the post layer, never
  in generated frames. Sweep the **assembled cut**, not only the takes:
  a newspaper cover, a billboard ad or a TV caption passes a take-level
  glance and only reads on the master, so one frame per cut point goes
  past the eye before delivery. A take that carries lettering is named
  and banned in the settings map — banning it re-permutes the whole
  assignment, so re-run the plan validation afterwards instead of
  hand-patching the finished plan.
- G3 No licensed material: no licensed characters, plots, dialogue,
  logos, or real-person likeness for commercial use; no unconfirmed
  reference. Hard fail: block assembly until replaced or disclosed.
- G4 Performance-window (SINGING scenes only, see
  references/performance-window.md): frames at 2s/5s/8s; KEEP only if
  at least 2 of 3 samples show face-to-camera with the mouth visible
  AND at least 1 shows an open-mouth vocal passage. Diagnose before
  rerolling: FACING (never faces camera), DELIVERY (faces camera,
  mouth never opens), STAGING (action stacked on the vocal). Text and
  facing are separate gates: a take can pass one and fail the other.
- G5 Audio-sync placement: the take's trim points equal its true
  lyric window; cuts land on line/section boundaries; no drift
  checked only at the start — verify full-length alignment on the
  assembled master.
- G6 Banger check (on the plan, before assembly): hook in the first
  3 s, motif present at least 3 times, last chorus is the visual
  peak, no scene repeats the previous scene's shot type without a
  reason. A video passing G1–G5 but failing G6 goes back to PLAN,
  not to reroll lottery.

## Method rules

- Sample at 2s/5s/8s per take. When two reads disagree, widen the
  sample (1s/3s/4s/6s or 1 fps) instead of picking one read.
- A still of a face with an open mouth is checked against its
  speaking beat before being called a break. A closed-mouth passage
  is judged against the final true windows, not against a uniform
  grid: "between lines" and "not performing" look identical in one
  frame.
- Small objects are tested by thresholding the pixel difference and
  clustering the hits, never by averaging a whole region.
- A take that contains a sustained to-camera vocal passage followed
  by its designed post-line beat (turn, tear, place, step-back) passes
  G4 even if the beat occupies the back half of the take: judge the
  order (vocal first, beat after), not the beat's clock position.
- Nits are disclosed, never hidden and never promoted to fails:
  pocket-square hue variance, added accessories (tie, chain, bow
  tie), blank panels where the vehicle asked for none, handheld mic
  vs stand, framing widening after the vocal. A nit class that
  repeats across takes is logged once and referenced, not re-litigated.

## Triage (review fatigue is a failure mode)

- Score every take, then surface only the worst scenes + first,
  chorus, and last scenes for human-facing review. The rest
  auto-advance with their best take, logged.
- **One review pass per volley, not per clip.** A full song is 12–20
  scenes; reviewing every take of every volley is how standards
  collapse into approvals.
- **Keep the verdict ledger as the single source of truth for which take plays.**
  Write `{scene: {take, verdict, why}}` and have the contact-sheet builder show only the
  take a verdict names — otherwise a scene with two takes appears twice on the sheet, the
  reviewer judges the superseded one, and the assembler reads whichever filename sorts
  last. The `why` field is mandatory: "KEEP" with no reason cannot be re-checked later,
  and a refire prompt cannot be written from it.
- **Count only what you judged.** A finished take on disk is not a verdict, and a ledger
  entry written before the frames were looked at is a placeholder. State the tally as
  "N judged / N KEEP" from the ledger itself and name any scene whose take is still
  unjudged — reporting 22/22 when scenes 22 and 23 had only landed, not been seen, is the
  same error as a silent pass and is read as a lie once the user checks.
- **Never report a side effect before reading it back.** A take is downloaded when the file
  exists at its size; a job is cancelled when `GET /api/jobs/{id}` returns 404, not when the
  DELETE answers `{}`; a run is submitting over the path its code takes, not the path its
  log text claims. Verify the specific thing, then say it.
- **A challenge ("you lie") is answered with a measurement, not a restatement.** Re-measure the
  exact claim — distinct take count, closest pair, street frames on a sampled grid, printed
  text on the master — and put the number in the reply with the correction attached. Repeating
  the earlier claim louder converts a fixable error into a credibility problem, and the user
  was right each time it happened here: the recycled take, the near-identical composition, the
  foreign footage. When the material cannot satisfy the rule (not enough rooms for the slot
  count), say that plainly and fire more takes rather than shipping the compromise.
- **Print the target line on every sheet row** and the refire prompt names the miss
  ("no boot, no pages on the floor") rather than restating the whole vehicle. A row judged
  without its lyric cannot separate a staging miss from an identity miss.
- **A verdict the user has given is final.** When the user looks at a take and says it is
  fine, write KEEP and stop arguing: identity is their call on their own character, and
  re-litigating an approved frame spends a reroll and their patience on a settled question.
  Judge what they cannot see from a thumbnail — staging against the line, continuity between
  neighbours, whether the mouth moves on the hook — and say an identity concern once, in one
  clause, then defer. The same applies in reverse: never let an approved verdict launder a
  take that clearly breaks a hard gate (legible text, wrong lyric window).

## Confidence tags on the QC report itself

- [confirmed]: measured (timing, md5, ffprobe, legible-text present/absent on sampled frames).
- [inferred]: model-judged (identity similarity, lip-sync plausibility, mouth-open reading).
- [assumed]: user claim (rights, lyric correctness where no alignment exists). A scene with only [assumed] on a rights or sync item cannot be marked ready.

## Face drift cannot be gated with pixels on cel art (measured 2026-12-04)

Tried a cheap identity gate: crop the head off the approved plate, TM_CCOEFF_NORMED
match in each take frame, ORB-match the crop, threshold. It does not separate good
takes from bad ones:

| take | TM | ORB | truth |
|---|---|---|---|
| approved Cleveland take | 0.418 | 0.005 | correct character |
| rejected afro/hoodie take | 0.322 | 0.000 | wrong character |
| wide shot, small subject | 0.275 | 0.010 | correct character |
| medium shot, mild drift | 0.465 | 0.024 | visibly drifting |

TM drops with subject size (a wide shot scores below a wrong character in close-up) and
ORB is noise on flat cel shading. **The reliable check is a human-style look at frames**
— one frame per second, asking "same man?" — plus rerolling on the first sign of drift.
Do not ship a numeric face gate that fails every take; it manufactures false confidence.

## A mouth-motion metric does not discriminate either (measured 2026-12-04)

Built the method the H3 lip-sync guides describe: per-frame mean difference in a box round
the mouth, cross-correlated with the take's own voice RMS envelope, best lag within ±0.6 s.
Results on takes whose truth is known:

| take | truth | mouth energy | lag | corr | metric said |
|---|---|---|---|---|---|
| c11_t2 (gold, singing) | sings | 1.08 | -0.58 s | 0.15 | SYNCED |
| c14_t1 (hook) | sings | 0.60 | -0.21 s | 0.22 | SYNCED |
| c00_t1 (laugh, no line) | not singing | 3.20 | 0.38 s | 0.11 | NOT SINGING |
| sL_t1 ("stands still") | mouth barely moved | 1.02 | -0.29 s | 0.22 | SYNCED |

It got the obvious non-singer right but passed a take whose mouth barely moves, and the
correlations are uniformly ~0.1–0.2, i.e. noise-level. Framing changes, head motion and
background motion swamp the mouth signal.

**Use instead:** (a) ASR of the take — does it say the line, and when; (b) three frames
across the line, eyes on the mouth; (c) the pass/fail sheet with the lyric printed on the
row. Do not ship a sync score that cannot separate a still mouth from a singing one.

## ASR gate tooling (run it, do not hand-wave it)

- The gate needs `faster-whisper` + `av` + `numpy` + `Pillow` in the **same interpreter that
  runs the gate**. When a gate dies on `No module named 'av'` / `numpy` / `PIL`, install
  them into that interpreter (`python -m pip install numpy pillow av faster-whisper`) and
  re-run — do not fall back to judging by eye.
- faster-whisper calls `av.open(..., metadata_errors="ignore")`, which newer PyAV rejects
  with `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. Patch it at
  import time — wrap `av.open` with a lambda that drops that kwarg — before importing
  `WhisperModel`. Keep the patch inside the ASR helper so every gate inherits it.
- Decode once per take to a mono 16 kHz wav and cache it next to the QC artifacts; the same
  wav feeds ASR and the word-fragment cutter, so a re-gate costs seconds.
- Word timestamps are the input to both gates: ASR-vs-line for the words column and the
  fragment spans for word-cut stitching (`references/word-cut-stitch.md`). Save them as
  JSON per take so a later pass never re-transcribes.

## Concepts must be keyed to the real lyric lines, not to list position (measured 2026-12-04)

A concept table written from an assumed line order drifted one index off the transcript, and
the result was invisible until the sheet printed the lyric: a hook line was generated as a
bedroom "wakes up and stretches" shot (mouth shut, cannot sing) and a wall-smash take was
filed under "to wake up and feel like me." Both takes were good; both were on the wrong line.

- Build the concept list *from* the transcribed lines — text, start, end — and print
  `index | line text | concept` before firing anything. If a concept's action does not read
  like its printed line, the table is wrong, not the take.
- Detect special cases (hooks, sing-along lines) by matching the **line text**, never by
  index arithmetic on a hand-written dict.
- When concepts and takes are already fired out of order, remap by meaning instead of
  re-firing: the wall take belongs to the wall line, the bedroom take to the waking line,
  and only the genuinely missing kind (a hook with no singing shot) needs a new fire.
- A take's filename records when it was fired, not what it depicts. The verdict ledger is
  what binds a take to a scene; a correct take under the wrong index is fixed there.

## Reuse is a measured gate, not an impression (measured 2026-12-04)

Two failure modes produce "you reused the same shot", and only the first is obvious:

1. **The same file used twice.** Count pieces against distinct takes (`scripts/validate_plan.py`
   now fails a plan where any take appears twice). A six-take spare pool for wordless gaps put
   nine of 28 takes in a 40-piece cut 2-3 times each.
2. **Different files, one composition.** Every take fired from one reference still is a
   variation of that still. `scripts/take_similarity.py` compares one frame per take on a
   64x36 grey thumbnail: median pair distance on a varied set was ~62/255, while the closest
   pair came in at 6.7 — visually the same frame. Pairs under ~25 read as one shot repeated.

Gate before assembly: no take twice, and no two takes in one cut closer than ~25. That number
is a floor, not the gate — a cut holding a 21.6 minimum still put five of twelve sampled frames
in one composition, because a flat cel figure on a repeated background barely moves the pixels
however different the take is. The deciding check is a contact sheet of the whole cut with the
question "which two of these share a room", supported by a `take -> setting` map with
adjacency, a cap per **world** — every `street_*` label counts as one street, or the cap
counts eighteen settings and ships half a film on one backdrop — and a per-third cap so the
street shots cannot all pool in the last forty seconds
(`references/album-pipeline.md` §15). When the set cannot
satisfy either, the answer is new takes from **different rooms, not different angles of the
same one**. Report the distinct-take
count and the closest pair alongside the master; "no reuse" without those numbers is a claim
the user will falsify in one viewing.

Same rule for footage of anyone who is not the character: a branded mascot clip cropped into
a brand open is still foreign footage in a character film.
