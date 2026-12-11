# MV-32 "Fries In The Bag" — PRE-PRODUCTION PLAN

Track: Suno render md5 `e14da42b5c513f053727c79c483fb2f4`, 172.400 s,
vertical lyric video 824×1464 10 fps. Measured tempo **77.0 BPM**
(period 0.779 s, phase 0.650 s; style prompt claimed 76 — measurement wins).
Energy: quietest 2 s at 0 s (−26.7 dB), loudest 2 s at 158 s (−11.3 dB);
the track builds toward the final chorus (150–160 s ≈ −12 dB).

Text authority: lyrics.txt (66 sung lines, 11 sections) + baked OCR
(see LYRIC_TIMELINE.md). Timing authority: torchaudio MMS-FA forced
alignment on the Demucs vocal stem (SONG_WORDS_FA.json) — WhisperX, the
briefed primary, stalled in pyannote VAD on this VM
(work/qc/whisperx_stalled.log), so the roles inverted; chunked
faster-whisper ASR on the stem is the cross-check
(work/qc/fa_crosscheck.json).
**Times in the scene table below are MEASURED (FA), never a uniform grid.**
First word onset: 7.20 s. Line-alignment reconciled 2026-11-22 against
the true 66-line sheet (an earlier draft's ranges drifted +1 line from
S05 onward; every beat citation now names a line inside its own scene).

## Plan shape: THE FULL RESTAGE — "The First Shift"

The song's lyric stock restaged onto a known story's plot beats IN PLOT
ORDER: a kid is hired at the coal-fry counter, works his first shift,
gets lied to, finds the money job ain't real, gets vetoed by the Boss,
and walks out. Plot beats: the hire (V1) → the lie (V1) → the rush (C2)
→ the paycheck (V2) → the veto (V2) → the shift rewinds (breakdown) →
the walkout (final chorus + outro). FIVE lyric lines land on story beats
that illustrate their meaning: "They hired the kid" (the hiring),
"Put the fries in the bag" (the order-up), "Money job ain't real"
(the paycheck), "Unacceptable" (the veto), "It's over" (the walkout).

Why restage over montage: the verses tell a complete employment story
(hired / lied to / money-job / unacceptable / over) that montage cannot
carry; the chorus repeats 4× and needs plot positions, not four stagings
of the same dare; and it differentiates from MV-30's purgatory/judgment
world and MV-31's GTA6 restage with a third, smaller story (the first
shift). One world held throughout: the fry line inside the coal mine
(counter, fryer glow, coal sack, time clock, hatch). No world snaps,
no glowing-carry spine (both spent MV-11–14, ledger warning).

## Hero lines (chorus keys — the lines the video is remembered by)

1. "Put the fries in the bag" — title line, the order-up (V1 + V2).
2. "Get your bootyhole in the coal" — chorus hook, the dare (all choruses).
3. "Blow your shit smoove off" — chorus detonation (all choruses).
4. "They hired the kid" — story hook (V1).
5. "Unacceptable" — the Boss veto (V2).
6. "Coal mines are calling" — the call (intro, both Calls, outro).

## Energy arc (cuts/minute, measured plan)

- Intro (S01): ~7/min — one long ignition take, the fryer blast.
- Verse 1 (S05–S07): 12–20/min — the hire story, steady.
- Pre-chorus ramp into Chorus 1: 20→40/min.
- Chorus 1 (S02–S04): 40–66/min — the dare, the swing, the cascade.
- Call 1 (S08): drop to ~10/min — the freeze holds the call.
- Chorus 2 (S09–S11): 40–66/min — the rush, the chain, the strikes.
- Verse 2 (S12–S14): 12–20/min — the paycheck, the count, the veto.
- Call 2 (S15): drop to ~10/min — the blackout holds the call.
- Chorus 3 (S16–S18): 40–66/min — the relay, the giant, the join-in.
- Breakdown (S19–S21): 15–25/min TEXTURE BREAK — tableau, rewind,
  micro-event; the stillest section of the video.
- Final Chorus (S22–S23): DENSEST, ≥1.5× verse density — the parting,
  the peak formation, BAG SWING #3. Holds the visual peak.
- Outro (S24): 10–15/min — the walkout, lamps dying.

Tension/release per section: intro TENSION (the fryer blast, the dare
issued) → chorus 1 RELEASE (the crew assembles, the dare lands) →
verse 1 TENSION (the hire, the lie) → call 1 HOLD (the freeze) →
chorus 2 RELEASE (the rush) → verse 2 TENSION (the paycheck is zero,
the veto) → call 2 HOLD (the blackout) → chorus 3 RELEASE (the relay)
→ breakdown TENSION→STILLNESS (the shift rewinds, one tiny thing) →
final chorus PEAK RELEASE (the parting, the formation) → outro RESOLVE
(the walkout, the basket at rest).

Final frame rhymes with the first: S01 frame 0 = basket plunging into
the fryer, steam bursting; S24 final = basket at rest on the counter,
steam settling. Same basket, same steam, motion reversed.

## Scene table

Times: song in/out are MEASURED FA line times (see LYRIC_TIMELINE.md).
SINGING = the Singer's mouth carries the line; CUTAWAY = wordless event
cover (assembly may cut away from a sung line only where tagged).
EVENT: one happening per scene (library number or INVENTED, start →
peak → payoff, peak on a named beat/word). MOTIF: motion motif —
distinct within the video except THE BAG SWING (the declared repeatable,
S03/S16/S23). Checked against USED_EVENTS.md (through MV-29) and the
MV-30 + MV-31 prepros: no event repeats either of the two most recent
MVs without materially different staging (named where it applies);
signature-tier events (1.1, 1.6, 3.1, 6.1, 10.5): MV-30 and MV-31 used
NONE, so MV-32 spends exactly ONE — 10.5 The Micro-Event (S21).

| # | Song in–out | Lines | Tag | Setting | Characters + bank refs | One beat | One camera move | Motif | Transition | EVENT |
|---|---|---|---|---|---|---|---|---|---|---|
| S01 | 7.20–19.98 | L1–L3 Intro | SINGING | Fry line, fryer glow | Singer (Von panel) | Basket plunges, steam erupts on "calling" | Locked-off medium wide | plunging | Hard cut to S02 | INVENTED "The Fryer Blast" |
| S02 | 25.82–31.18 | L4–L5 Chorus 1 | SINGING | Counter | Singer + crew backs | Crew arrives one by one on the dare | Locked-off wide, slight push-in | assembling | Cut on the third arrival | 4.4 Cast Assembly |
| S03 | 32.00–35.26 | L6–L7 Chorus 1 | SINGING | Counter | Singer solo | THE BAG SWING #1: sack hoisted overhead, peak on "wide" | Locked-off medium, full profile | bag-swing #1 | Cut on the held sack | 10.1 Signature Move |
| S04 | 35.26–43.98 | L8–L11 Chorus 1 | SINGING | Counter | Singer + crew | Trays cascade down the counter on "Blow your shit smoove off" | Locked-off wide | cascading | Cut on the upright tray | 5.2 Prop Cascade |
| S05 | 44.78–51.12 | L12–L15 Verse 1 | SINGING | Door + time clock | Kid (original), Singer | The time clock STAMPS the Kid's card again and again on each repeat — the clock acts on its own | Locked-off medium | stamping | Cut on the stamped card | 11.1 The Named Object Acts |
| S06 | 51.18–55.84 | L16–L18 Verse 1 | SINGING | Counter | Boss (original), Kid | The Boss runs the Kid's first order; the grin that hired him slides off his face and burns on "Lied to your face" | Locked-off medium close | sliding | Cut on the Boss's deadpan | 11.2 Idiom Acted Out |
| S07 | 56.44–57.58 | L19 Verse 1 | SINGING | Fry line | Kid solo | The Kid walks the whole line, arrives at the fryer on "Nigga it's over" | Tracking forward | advancing | Cut on arrival | 10.4 The Unstoppable Walk |
| S08 | 57.64–59.02 | L20 Call 1 | SINGING | Fry line | Singer + frozen line | The line freezes; only the Singer moves through the statues | Locked-off wide | freezing | Cut on the unfreeze | 9.1 The Freeze |
| S09 | 59.06–64.18 | L21–L22 Chorus 2 | SINGING | Counter | Singer foreground, chaos behind | The rush erupts behind the Singer's calm delivery | Locked-off medium | erupting | Cut on the glance back | 6.5 Chaos Behind, Calm In Front |
| S10 | 64.26–68.68 | L23–L25 Chorus 2 | SINGING | Counter | Singer solo | One flicked coin sets the whole counter chain going; the chain completes on "Blow your shit smoove off" | Locked-off wide | chaining | Cut on the caught coin | 5.1 The Chain Reaction |
| S11 | 68.68–76.26 | L26–L28 Chorus 2 | SINGING | Counter | Singer solo | Pose struck on each repeat; the line changes around the pose | Locked-off medium | striking | Cut on the biggest pose | 8.1 Pose-Strike Chain |
| S12 | 76.38–79.54 | L29–L30 Verse 2 | SINGING | Counter | Kid solo | The fry station assembles itself around the Kid on "Money job ain't real"; the clock spins useless on "Clock in for nothing" | Locked-off wide | assembling | Cut on the finished station | 5.5 They Build It Themselves |
| S13 | 79.60–84.08 | L31–L33 Verse 2 | SINGING | Clock + counter | Kid, Boss | The Kid counts his pay across the counter; the slip reads ZERO and the Boss's veto shout lands on "Unacceptable" | Locked-off medium | counting | Cut on the held-up slip | 11.3 The Number Made Real |
| S14 | 84.24–88.96 | L34–L36 Verse 2 | SINGING | Counter → hatch | Boss (original) | The Boss snaps counter→hatch, same pose, on "It'll never end"; fist raised on the last "Blow" | Locked-off, pose held | snapping | Cut on the raised fist | 8.4 Location Snap, Pose Held |
| S15 | 89.00–90.24 | L37 Call 2 | SINGING | Fry line, dark | Singer silhouette | Lights die except fryer glow; the call rings in the dark | Locked-off wide | blacking-out | Cut on the lights slamming back | 7.2 The Blackout Snap |
| S16 | 90.60–95.58 | L38–L39 Chorus 3 | SINGING | Counter | Singer + line | The bag passes hand to hand down the line — BAG SWING #2 as the pass | Locked-off wide | bag-swing #2 (handing-off) | Cut on the last hand | 4.1 Clone Handoff |
| S17 | 95.68–101.76 | L40–L42 Chorus 3 | SINGING | Counter | Singer + crew | The giant fry carton looms; the Singer uses it as normal | Low locked-off | towering | Cut on the shrug | 2.3 The Wrong-Size Prop |
| S18 | 101.76–107.32 | L43–L45 Chorus 3 | SINGING | Counter | Singer + line | One joins the shake, then two, then the whole line | Locked-off wide | joining-in | Cut on the unison shake | 9.4 Join-In Wave |
| S19 | 107.66–115.00 | L46–L49 Breakdown | SINGING | Fry line | Line tableau | The frozen tableau wakes one figure at a time on the split "Spread them cheeks / Wide" | Locked-off wide | waking | Cut on the story playing out | 10.3 The Tableau Wakes |
| S20 | 115.16–120.36 | L50–L52 Breakdown | SINGING | Counter | Kid solo | The spilled fries climb back into the basket on "it's over" (L52) | Locked-off medium | rewinding | Cut on the pristine counter | 3.3 Reverse-Time Rebuild |
| S21 | 120.56–126.54 | L53–L55 Breakdown | SINGING | ECU Kid | Kid (original) | ONE tiny thing: coal dust trembling on his lip on "Smoove off" | Locked-off ECU | micro | Cut on the release | 10.5 The Micro-Event (signature-tier, the video's one) |
| S22 | 126.60–135.80 | L56–L59 Final Chorus | SINGING | Fry line | Kid + line | The line parts; the Kid revealed holding the bag high | Locked-off wide | parting | Cut on the held bag | 9.5 The Parting |
| S23 | 135.80–146.54 | L60–L64 Final Chorus | SINGING | Fry line | Singer + line | The line scatters and reforms; BAG SWING #3 peaks on the last chorus | Locked-off wide | bag-swing #3 (scattering/reforming) | Cut on the held formation | 9.2 Scatter & Reform |
| S24 | 149.34–166.68 | L65–L66 Outro | SINGING | Fry line, dark | Kid solo | The Kid walks out, lamps dying one at a time; final frame rhymes S01 | Slow retreat | retreating | End of video | INVENTED "The Walkout" |

Coverage notes (assembly): instrumental gaps — 19.98–25.82 (pre-chorus
ramp: S02's assembly cuts carry the 20→40/min ramp), 146.54–149.34
(final-chorus tail into the outro), 166.68–172.40 (outro fade: S24's
retreat holds to the last frame). S07 (1.1 s), S08 (1.4 s) and S15 (1.2 s)
are short sung stings cut from full 10 s takes; every scene's vehicle
plans a full 10 s of motion regardless of its song span.

## Event / motif check (two-most-recent MVs)

MV-30 events (5.6, 2.5, 11.3, 9.3 + invented: Cage Descent, Rear-Line
Ignition, Seam Gives, Stepping-Inside, Empty Cage, Cart-Line Shake, Relay
Swings, Confetti Rain, Script Comes Down, Upload, Answering Dark,
Full-Line Bounce, 10.2, Hero Pop, Wire Chant, Boss's Veto, Empty Seam,
Barred Gate, Everything Line, Judge Descends, Domino Pops, Lights Go Down
the Line): MV-32 repeats NONE. Note 11.3 The Number Made Real (S13):
MV-30 used 11.3 for "One point four trillion" — MV-32's S13 is the pay-slip
ZERO count, a materially different staging (count completes on a pay slip,
not a number made real by a crowd) — named here per the rule. The Boss's
veto: MV-30's S19 "Boss's Veto" is a chant scene; in MV-32 the veto shout
lands inside S13's count scene (the slip reads ZERO, the Boss shouts
"Unacceptable" over it) and S14 is a separate location-snap (8.4) on
"It'll never end" — different events, different staging.
MV-30's motif THE BALLOON POP: not repeated anywhere in MV-32; the bag
replaces the balloon as the carry object.

MV-31 events (all invented: Crayon Crack, Holler Down, Air Controller,
Wave-Off, Broadside Line, Bell Strike, Dust-Off, Break-Bucket Story, Bag
Comes Down, Turn-Away, Pump Line, Cart Ride, Shoulder Slap, Dangling
Controller, Kneeling Swing, Up-Shaft Call, Ring Line, Dust Spiral, Close
Confession, Headshake Dust, Relight Line, Full Tunnel, Dust Haze, Great
Shake-Off, Long Walk Back): MV-32 repeats NONE. The bag in MV-32 goes UP
overhead (the swing), never down on a rope (MV-31's Bag Comes Down) —
different direction, different event. The cart is not used (MV-31's Cart
Ride). The dust-off chain is not a primary event (dust settles as set
dressing only).

Signature-tier: MV-30 and MV-31 used none of 1.1 / 1.6 / 3.1 / 6.1 /
10.5. MV-32 spends exactly one: 10.5 The Micro-Event (S21).

## Callbacks (msg 932 — montage/fast-cut coverage only)

Each source clip used AT MOST ONCE, as a single fast-cut slice (1.5–4 s)
inside the named scene; words + context matched; the clip's other
appearance is in its home master (different video), so the 30-second
visual-separation rule is satisfied by single use. Reused clips are
coverage, never primary KEEP takes. Assembly cuts the slice to the MV-32
song's own word onset (the track audio carries the words; the clip is
picture).

| Slot | Source clip (md5) | Target scene / MV-32 span | Words matched | Source span in take | Context match |
|---|---|---|---|---|---|
| CB-1 | MV-30 S22 `takes/mv30_s22_t1.mp4` md5 `12bb3b842c43129c384d9bfd40815a0a` | S08 Call 1 | "Coal mines are calling" ×2 | Take sings the call twice, 0.00–3.54 s and 3.64–8.70 s | Veteran + Hero sing walking toward the barred gate — the call sung to the mine |
| CB-2 | MV-31 S02 `takes/mv31_s02_t1.mp4` md5 `cba86f721cf1fb4acbe55d9fb3b6a99d` | S15 Call 2 | "Coal mines are calling" | 0.0–1.84 s, cupped-hand holler | The holler down the tunnel — the call in the dark |
| CB-3 | MV-31 S09 `takes/mv31_s09_t1.mp4` md5 `173f41355704d3e7349bc25af50b7117` | S06 Verse 1 ("Put the fries in the bag") | "Fries in the bag" | 6.1–9.1 s; bag held HIGH overhead @9.5 s | The bag held high on the line — the title line, same words, same gesture |
| CB-4 | MV-31 S12 `takes/mv31_s12_t1.mp4` md5 `867a475504c18a24f625244427b1e84c` | S16 Chorus 3 ("Get your bootyhole in the coal") | "Get your bootyhole in the coal" | 3.24–8.02 s, seated cart pass-by | The chorus dare sung in profile in the mine — same line, same world |
| CB-5 | MV-30 S19 `takes/mv30_s19_t1.mp4` md5 `cb3568a4006669949f479f7599490423` | S13 Verse 2 ("Unacceptable") | "Unacceptable" | Boss shout visible @4.0 s | The Boss's veto shout — DISCLOSED: the shout is performed but NOT ASR-verified in the take; the track audio carries the word at assembly |
| CB-6 | MV-31 S15 `takes/mv31_s15_t1.mp4` md5 `076cfaa0e4c83038ca993b38a1e4915d` | S23 Final chorus ("Blow your shit smoove off") | "Blow your shit smoove off" | 0.0–2.06 s, kneeling swing | The detonation line sung low in the pit — same words, same register |
| CB-7 | MV-31 S25 `takes/mv31_s25_t1.mp4` md5 `ef50871abe59b04179bac9f352d8f76c` | S24 Outro ("Coal mines are calling / It's over") | "Coal mines are calling" + "It's over" | 1.8–4.88 s + 4.88–7.58 s; usable span 0–8.58 s (frozen tail excluded) | The walk-back outro — same two lines in order, same walk-out context |
| CB-8 | MV-30 S18 `takes/mv30_s18_t1.mp4` md5 `f926c52d779d9fb261cc295ad58c6a16` | S20 Breakdown ("Smoove off") | "Smoove off" | Clean anchor @2.56 s | The wire chant — the breakdown chant line, same word |

Deliberately NOT callbacked: MV-30 balloon-pop takes (S05/S11/S17/S25 —
would re-import MV-30's motif); MV-31 dust-off takes (S07 — would
re-import MV-31's chain); any clip whose words do not match exactly
(MV-30's "in the coal mine" ≠ MV-32's "in the coal").

## Banger test

- FRAME 0 IS THE PEAK IMAGE: S01 opens with the basket already plunging
  into the fryer glow, steam bursting, Singer's mouth open mid-call —
  carry element (the basket) + motion event (the plunge) + open mouth.
  No leader, no establishing still.
- FIRST CUT at ≤2.5 s on the first downbeat or first word onset,
  whichever is first. MEASURED: first word onset is 7.20 s (FA), so the
  first cut rides the beat grid (77.0 BPM, phase 0.650 s — downbeats at
  0.65 / 1.43 / 2.21 s) inside S01's ignition take.

## Volley-1 vehicles

Written per the CHORUS-HOOK TEST: hook scene FIRST (S03, the Bag Swing
dare — the chorus hook). Every vehicle leads with the EVENT sentence
before the LOOK block; motion planned across the full 10 seconds
(0–3 / 3–7 / 7–10), keyed to the song's own events. No vehicle names a
character, outfit, prop, or place with no bank row. Prompt bases (msg
932a): vehicles reuse known-good MV-30/31 prompt text where the staging
matches — lineage noted per vehicle file. Files: `mv32_s<kk>_vehicle_v1.txt`.

Volley 1 (6 vehicles, written 2026-11-22, fire in this order):
1. `mv32_s03_vehicle_v1.txt` — HOOK. Solo profile Singer, locked-off,
   THE BAG SWING #1 (peak on "wide", L6). Prompt base: MV-31 S17 safe
   vehicle (solo profile + locked-off + singular action).
2. `mv32_s01_vehicle_v1.txt` — the Fryer Blast; frame 0 mid-plunge,
   mouth open mid-call (L1–L3).
3. `mv32_s02_vehicle_v1.txt` — Cast Assembly; crew as backs only,
   one likeness per frame (L4–L5).
4. `mv32_s04_vehicle_v1.txt` — Prop Cascade (L8–L11).
5. `mv32_s05_vehicle_v1.txt` — the clock stamps the Kid's card; the
   Singer sings in profile at the counter edge (L12–L15).
6. `mv32_s06_vehicle_v1.txt` — the Lie; the Boss performs L16–L18
   (mouth-carrier note: where the Singer is off-frame, the on-screen
   character performs the line — MV-30 S19 Boss-shout precedent; take
   audio is dropped at assembly regardless).
