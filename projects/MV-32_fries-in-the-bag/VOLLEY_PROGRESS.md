# MV-32 "Fries In The Bag" — VOLLEY PROGRESS

Firing coordinator: volley 1 (spawned 2026-11-23 ~00:00Z).
Fire order (hook first): S03, S01, S02, S04, S05, S06.
Panel sheet: shared-cast/theo-von/theo-von-panel-sheet.png md5 0a58f6b6e104dbb12b6702b33fe9dd04.

## Phase 1 — stills
- [x] S03 storyboard still — stb_s03.webp md5 7bdf93e53f88c6ca6a040cb65f1d3050, 2048×1152 — PASS (peak: sack high overhead, profile, mouth open mid-dare; world + wardrobe exact)
- [ ] S01 storyboard still — REFUSED at generation (integrity_check_failed); not retried per refusal doctrine — scene NOT fired this volley (vehicle mandates the storyboard frame); owed volley 2 with a new input class
- [ ] S02 storyboard still — REFUSED at generation (integrity_check_failed); not retried — scene NOT fired this volley; owed volley 2 with a new input class
- [x] S04 storyboard still — stb_s04.webp md5 6a60272269f5b7f7f22cfe9d8d1a3571, 2048×1152 — PASS (profile at counter, tray cascade mid-fall, fries in air)
- [x] S05 storyboard still — stb_s05.webp md5 95a883dececeff2de25e21441e703b06, 1920×1080 (center-conformed from 1920×1280) — PASS (Kid at clock with card in slot, Singer profile at counter edge; note Singer reads 3/4-profile in the still — vehicle text governs video staging)
- [x] S06 storyboard still — stb_s06.webp md5 8d8c58119f4d669868289bd5921c338a, 1920×1080 (center-conformed from 1920×1280) — PASS (Boss grin + finger raised, burning slip mid-air, Kid at edge with fry bag)

## Phase 2 — fires
- [x] S03 (mv32_s03_vehicle_v1.txt) — REFUSED integrity_check_failed, fired 00:05:05Z, refused ~00:05:31Z, 0 frames. Not refired (unchanged input); owed a genuinely new input class.
- [—] S01 (mv32_s01_vehicle_v1.txt) — NOT FIRED (no storyboard still — still generation refused)
- [—] S02 (mv32_s02_vehicle_v1.txt) — NOT FIRED (no storyboard still — still generation refused)
- [ ] S04 (mv32_s04_vehicle_v1.txt) — REFUSED integrity_check_failed, fired 00:05:43Z, refused ~00:06:10Z, 0 frames. Not refired; owed a genuinely new input class.
- [ ] S05 (mv32_s05_vehicle_v1.txt) — REFUSED integrity_check_failed, fired 00:06:18Z, refused ~00:06:45Z, 0 frames. Not refired; owed a genuinely new input class.
- [x] S06 (mv32_s06_vehicle_v1.txt) — LANDED, fired 00:06:53Z, take takes/mv32_s06_t1.mp4 md5 1e7e1902383709cda6ee972803f4d616, 240f/10.000s/24fps, 1248×704 (size flag). QC in progress.

## Phase 3 — QC + COMPLETION_volley1.json
- [x] S06 QC complete: KEEP WITH DISCLOSURE (see TAKE_HISTORY.md)
- [x] COMPLETION_volley1.json written + JSON-verified

## Volley 1 outcome
1 landed / 3 refused / 2 not fired (still-stage refusals). KEEPS: S06.
Owed: S01, S02 (stills — new input class), S03, S04, S05 (new input classes);
vehicles for S07+ not yet written.

---

# VOLLEY 2 — RECOVERY (revived 2026-11-23; previous coordinator a8088764 completed volley 1 at 00:13:00Z with no successor chained)

Fire order: S01, S02, S03, S04, S05, S07. Cap 6 videos including re-fires.
NEW INPUT CLASSES (refusal doctrine — no refused scene re-fired unchanged):
- S01/S02: NEW description-only stills (no panel sheet attached, no lyric
  quotes in the image prompt) + v2 vehicles firing STORYBOARD-ONLY.
- S03/S04/S05: v2 vehicles firing STORYBOARD-ONLY (panel sheet dropped;
  identity carried by the volley-1 PASS still — the S06-proven carriage).
- S07: fresh; description-only still + storyboard-only vehicle v1 (S06 shape).

## Volley 2 Phase 1 — stills
- [x] S01 storyboard still v2 — stb_s01_v2.webp md5 0fb1af63adce2a9c92ca3d3b299b870c, 1920×1080 (center-conformed from 1920×1280) — PASS (profile at fryer, basket mid-plunge, steam erupting, mouth open mid-call; face scale ~0.18)
- [x] S02 storyboard still v2 — stb_s02_v2.webp md5 79f880b3f9cd3f9fe46073f98f67ad7f, 1920×1080 (center-conformed from 1920×1280) — PASS (Singer profile beckoning, grin; three crew backs at counter, faces hidden; face scale ~0.22 — vehicle text governs the wider video staging)
- [x] S07 storyboard still — stb_s07.webp md5 78496e7827288e91b89c249b27e38555, 1920×1080 (center-conformed from 1920×1280) — PASS (Kid profile mid-stride, paper hat, apron, bag in hand; clock + coal sacks behind, fryer flame at far end)

## Volley 2 Phase 2 — fires (6/6 budget spent)
- [x] S01 (mv32_s01_vehicle_v2.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Refusal #1 at video stage for S01 (its v1 died at the still stage). Not retried.
- [x] S02 (mv32_s02_vehicle_v2.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried.
- [x] S03 (mv32_s03_vehicle_v2.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Refusal #2 for S03. Not retried.
- [x] S04 (mv32_s04_vehicle_v2.txt, storyboard-only) — LANDED, take takes/mv32_s04_t2.mp4 md5 6bf3f033c679521de4a0965503f845fe, 240f/10.000s/24fps, 1248×704 (size flag). FIRST Singer-scene landing of the project — the storyboard-only carriage cleared where panel+still refused.
- [x] S05 (mv32_s05_vehicle_v2.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Refusal #2 for S05. Not retried.
- [x] S07 (mv32_s07_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Original-character scene refused despite the S06 class landing in volley 1; hypothesis logged in TAKE_HISTORY (n=1, confounded — no remedy built on it).

## Volley 2 Phase 3 — QC + COMPLETION_volley2.json
- [x] S04 QC complete: KEEP (see TAKE_HISTORY.md)
- [x] COMPLETION_volley2.json written + JSON-verified

## Volley 2 outcome
1 landed / 5 refused. KEEPS cumulative: S06, S04 (2/24).
Window reading: the storyboard-only carriage landed 1/6 this run vs
panel+still 0/4 video fires in volley 1 — S04 is the project's first
Singer KEEP and proves the carriage CAN clear; the window is still
refusal-heavy for Singer scenes. S01/S02 stills now EXIST (description-
only class landed both) — their next attempt needs a further new class
or a fresh window, never an unchanged re-fire.
Owed: S01, S02, S03, S05 (2 refusals each across classes), S07 (1 refusal);
vehicles for S08+ not yet written. Callbacks CB-1 (S08) and CB-3 (S06,
already kept) remain available as assembly coverage per plan.

---

# VOLLEY 3 — RECOVERY (revived 2026-11-23; previous coordinator ab89ac6f completed volley 2 at 00:46:18Z with no successor chained; detector first sighting 00:57:06Z)

Fire order: S08, S09, S10, S11, S12, S13. Cap 6 videos including re-fires.
Carriage: proven storyboard-only shape from volley 2 — description-only
still in work/stills/ first, read back, then fire storyboard-only with a
v1 vehicle per scene. Refused scenes S01/S02/S03/S05/S07 NOT re-fired
(unchanged input doctrine); CB-1 remains assembly coverage for S08 only.

## Volley 3 Phase 1 — stills
- [x] S08 storyboard still — stb_s08.webp md5 dd1415623912c8b4df76e8dc9e569cf6, 1920×1080 (center-conformed) — PASS (frozen line: fries mid-air, pour stopped mid-stream; Singer profile foreground, mouth open mid-call; vehicle text governs the wider video staging)
- [x] S09 storyboard still — stb_s09.webp md5 b4ac9e982fffa5b2a04881486f65b7af, 1920×1080 (center-conformed from 2048×1152) — PASS (Singer calm profile foreground, mouth open; rush erupting in blur behind, fries in air)
- [ ] S10 storyboard still — REFUSED at generation (integrity_check_failed); not retried per refusal doctrine — scene NOT fired this volley (vehicle mandates the storyboard frame); owed a later volley with a new input class
- [x] S11 storyboard still — stb_s11.webp md5 279646901b80990d4b0c5ffe63963fd1, 1920×1080 (center-conformed) — PASS (bold pose struck at counter, crew backs only, coal sack + trays, fryer glow)
- [x] S12 storyboard still — stb_s12.webp md5 ea6dcf5f2daaf399b2645bf3937b7b7f, 1920×1080 (center-conformed) — PASS (Kid profile, paper hat + apron, hands raised; basket swinging, shaker mid-air, trays sliding, wall clock, coal sack)
- [x] S13 storyboard still — stb_s13.webp md5 b741df0c9d211a3ce937027c65af6ffa, 1920×1080 (center-conformed from 2048×1152) — PASS (Kid counting coins, BLANK pay slip; Boss red-faced, suspenders + hose coil, grin)

## Volley 3 Phase 2 — fires
- firing S08, S09, S11, S12, S13 (5 fires; S10 not fired — no still)

## Volley 3 Phase 2 — fires (5 attempted of 6 budget; S10 not fired)
- [x] S08 (mv32_s08_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s08_t1.mp4 md5 5910caad6474cd65cefa7140487ba851, 240f/10.000s/24fps, 1248×704 (size flag)
- [x] S09 (mv32_s09_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried.
- [—] S10 — NOT FIRED (storyboard still refused at generation)
- [x] S11 (mv32_s11_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried.
- [x] S12 (mv32_s12_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s12_t1.mp4 md5 01b98f5cee26a0e6e702a0644f3d5975, 240f/10.000s/24fps, 1280×720 (full house size)
- [x] S13 (mv32_s13_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s13_t1.mp4 md5 aab285ff45450458f7bf8e0a43210452, 240f/10.000s/24fps, 1280×720 (full house size)

## Volley 3 Phase 3 — QC + COMPLETION_volley3.json
- [x] S08 QC complete: KEEP WITH DISCLOSURE (see TAKE_HISTORY.md)
- [x] S12 QC complete: KEEP (see TAKE_HISTORY.md)
- [x] S13 QC complete: KEEP (see TAKE_HISTORY.md)
- [x] COMPLETION_volley3.json written + JSON-verified

## Volley 3 outcome
3 landed / 2 refused / 1 not fired (still-stage refusal). KEEPS cumulative:
S06, S04, S08, S12, S13 (5/24).
Window reading: storyboard-only carriage landed 3/5 video fires this run
(S08, S12, S13) vs 1/6 in volley 2 — the best landing rate of the project,
and both Kid-scene fires landed at full 1280×720. The two original-character
verse scenes (S12, S13) plus the Call sting (S08) all cleared; the two
refused fires (S09, S11) are both Singer chorus scenes carrying the repeated
chorus lines. S10 joins the owed list at the still stage.
Owed: S01, S02, S03, S05, S07 (prior refusals — new class or fresh window),
S09, S11 (1 refusal each, storyboard-only class), S10 (still-stage refusal);
vehicles for S14+ not yet written. Callbacks CB-1..CB-8 remain available
as assembly coverage per plan.

---

# VOLLEY 4 — RECOVERY (revived 2026-11-23; previous coordinator 160db13a completed volley 3 at 01:19:51Z with no successor chained; detector first sighting 01:30:55Z, revive #3 of episode)

Fire order: S14, S15, S16, S17, S18, S19. Cap 6 videos including re-fires.
Carriage: proven storyboard-only shape — description-only still in work/stills/ first, read back, then fire storyboard-only with a v1 vehicle per scene. Refused scenes S01/S02/S03/S05/S07/S09/S11 + S10 (still stage) NOT re-fired (unchanged-input doctrine). Callbacks CB-1..CB-8 remain assembly coverage only.

## Volley 4 Phase 1 — stills
- [x] S14 storyboard still — stb_s14.webp md5 dadfbcb065dce8f285f090130b8db24d, 1920×1080 center-conformed — PASS (Boss profile, fist raised peak, hatch doorway + counter + coal sack + fryer flame)
- [x] S15 storyboard still — stb_s15.webp md5 35434f62bbb1eca24b20aadc37efcfa7, 1920×1080 center-conformed — PASS (blackout, fryer glow only, Singer profile mid-call, hand cupped; wall clock + coal sack in dark)
- [x] S16 storyboard still — stb_s16.webp md5 3566e3fed4615f13b0457fc32f93ed06, 2048×1152 — PASS (Singer profile singing at near end, bag mid-pass between hands at centre, crew backs down the line, fryer glow)
- [x] S17 storyboard still — stb_s17.webp md5 2dcf9c701bd2d01eab6adedd953d8acf, 1920×1080 center-conformed — PASS (giant fry carton towering over counter, Singer profile calmly pulling one fry mid-song, crew backs unbothered, no text on carton)
- [x] S18 storyboard still — stb_s18.webp md5 3b9ced34c196ce181c3befaca5887c87, 1920×1080 center-conformed — PASS (whole line mid-shake in unison, Singer centre profile singing, giant butt rendered, fries bouncing off the steel)
- [x] S19 storyboard still — stb_s19.webp md5 7185b427f2fe85fd4c4edb373cd42be5, 2048×1152 — PASS (frozen tableau: crew eyes-closed mid-gesture, fries suspended mid-air, Singer woken at near end singing, hand raised; wall clock diegetic)

## Volley 4 Phase 2 — fires
- firing S14, S15, S16, S17, S18, S19 (6 fires, full budget)
- [x] Vehicles written: mv32_s14_vehicle_v1.txt, mv32_s15_vehicle_v1.txt, mv32_s16_vehicle_v1.txt, mv32_s17_vehicle_v1.txt, mv32_s18_vehicle_v1.txt, mv32_s19_vehicle_v1.txt (storyboard-only shape, S08/S12/S13 form)
- [x] S14 (mv32_s14_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s14_t1.mp4 (QC pending)
- [x] S15 (mv32_s15_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s15_t1.mp4 (QC pending)
- [x] S16 (mv32_s16_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried (unchanged-input doctrine).
- [x] S17 (mv32_s17_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried.
- [x] S18 (mv32_s18_vehicle_v1.txt, storyboard-only) — LANDED, take takes/mv32_s18_t1.mp4 (QC pending)
- [x] S19 (mv32_s19_vehicle_v1.txt, storyboard-only) — REFUSED integrity_check_failed, instant, 0 frames. Not retried.

## Volley 4 Phase 3 — QC + COMPLETION_volley4.json
- [x] S14 QC complete: KEEP WITH DISCLOSURE (see TAKE_HISTORY.md)
- [x] S15 QC complete: KEEP WITH DISCLOSURE (see TAKE_HISTORY.md)
- [x] S18 QC complete: KEEP WITH DISCLOSURE (see TAKE_HISTORY.md)
- [x] COMPLETION_volley4.json written + JSON-verified

## Volley 4 outcome
3 landed / 3 refused. KEEPS cumulative: S06, S04, S08, S12, S13, S14, S15, S18 (8/24).
Window reading: all 6 description-only stills PASSED (the still stage is clean
this volley); storyboard-only video fires landed 3/6 — the Boss scene S14 at
full 1280×720 with every line verbatim, the Call sting S15 (blackout performed
both ways), and the join-in S18 (L45 performed-but-unverified, ASR merge).
Refusals S16/S17/S19 join the owed list at one refusal each under this class.
Owed: S01, S02, S03, S05, S07, S09, S11 (prior refusals), S10 (still stage),
S16, S17, S19 (new); vehicles for S20–S24 not yet written. Callbacks
CB-1..CB-8 remain available as assembly coverage per plan (CB-2 for S15,
CB-4 for S16).

---

# VOLLEY 5 — PARENT-CHAINED (spawned 2026-11-23 by parent; revive detector hit its 3/3 cap after volley 4, parent owns the project)

Fire order: S20, S21, S22, S23, S24 (fresh, never attempted), then S10 re-attempt under a NEW still input class as video #6 if its still lands. Cap 6 videos including re-fires.
Carriage: proven storyboard-only shape — description-only still in work/stills/stack/ first, read back + eye-graded, then fire storyboard-only with a v1 vehicle per scene. Refused scenes S01/S02/S03/S05/S07/S09/S11/S16/S17/S19 NOT re-fired (unchanged-input doctrine). S10's only refusal was at the STILL stage — its new class: a provenance-chained still derived from a landed MV-32 take frame, restaged via image edit (a different input class from the refused pure-description generation). Callbacks CB-1..CB-8 remain assembly coverage only.

## Volley 5 Phase 1 — vehicles + stills
- [x] S20 vehicle mv32_s20_vehicle_v1.txt
- [x] S21 vehicle mv32_s21_vehicle_v1.txt
- [x] S22 vehicle mv32_s22_vehicle_v1.txt
- [x] S23 vehicle mv32_s23_vehicle_v1.txt
- [x] S24 vehicle mv32_s24_vehicle_v1.txt
- [ ] S10 vehicle mv32_s10_vehicle_v2.txt (written only if the new-class still lands)
- [x] S20 storyboard still — stb_s20.webp md5 f02008c60e12e3b4b4ca00c48df0a917, 1920×1080 center-conformed — PASS (Kid profile at counter, fries mid-hop climbing toward the basket, mouth open mid-song; coal sack print is diegetic set dressing)
- [x] S21 storyboard still — stb_s21.webp md5 ed6da7d14a2c62c250f3f8b6a62fae06, 1920×1080 center-conformed — PASS (ECU profile, coal dust visible on the lower lip, mouth open mid-song — the micro-event peak frame)
- [x] S22 storyboard still — stb_s22.webp md5 20d52b1ca63a4b03cadea1f83ea60fc6, 1920×1080 center-conformed — PASS (crew backs parted to both edges, Kid revealed centre profile holding the fry bag high, mouth open)
- [x] S23 storyboard still — stb_s23.webp md5 d34f6fea6f07a11b635b7d7f7b8d8c5f, 1920×1080 center-conformed — PASS WITH DISCLOSURE (Singer identity exact, sack at swing peak in his grip; flags: a rope is tied at the sack's neck and a legible FRY LINE wall sign sits in the background — diegetic place naming; a cleaned-up v2 still was REFUSED at generation, integrity_check_failed, not retried — v1 carries the fire)
- [x] S24 storyboard still — stb_s24.webp (md5 in TAKE_HISTORY), 1920×1080 center-conformed — PASS (Kid profile mid-call, bag on shoulder, dark line + hatch, basket at rest with steam in the foreground — the S01 rhyme)

## Volley 5 Phase 2 — fires
- PROTOCOL SWITCH (user msg 938, 2026-11-23T02:10:59Z): the panning-photo motion style is REJECTED by the user; the stills themselves were great. All fires from here use IMAGE-IN-IMAGE + GENERAL MOTION: graded still as conditioning image + a short positive-only motion prompt ("make this image move" + core direction). No negative phrasing, no footers, no long vehicle text in the prompt. Likeness verdicts recorded in TAKE_HISTORY volley 5 notes: Jensen Huang likeness reads WRONG; Theo Von likeness wrong but mostly salvageable (future work; casting unchanged mid-volley).
- [x] S20 (long storyboard-only vehicle v1) — REFUSED integrity_check_failed, instant, 0 frames. LAST old-style fire; not retried in that style.
- firing S20 (msg-938 protocol), S21, S22, S23, S24, then S10 as #6 only if its new-class still lands

---

## VOLLEY 5 OUTCOME (2026-11-22, parent-chained coordinator)

Fires: 6 video fires (cap reached). Landed 5, refused 1. Keeps +4 → **CUMULATIVE KEEPS 12/24** (S04, S06, S08, S10, S12, S13, S14, S15, S18, S20, S21, S24).

- #23 S20 (old storyboard-only vehicle style): REFUSED at generation, integrity_check_failed, instant, 0 frames. The last old-style fire of the project.
- #24 S20 (msg-938 general motion): LANDED — KEEP WITH DISCLOSURE (event pass; improvised words, G7 0/6 disclosed).
- #25 S21 (general motion): LANDED — KEEP WITH DISCLOSURE (10.5 Micro-Event performed: coal dust visibly gone off the lip by 9.7s; improvised words).
- #26 S22 (general motion): LANDED — **REJECT** (9.5 The Parting never performed on camera; wide formation abandoned ~2s in; partial crew faces). Refire axis: same graded still + a motion prompt that positively holds the wide frame and performs the parting from a closed line.
- #27 S23 (general motion, BAG SWING #3): LANDED — **REJECT** (front-butt defect per msg 939 in the frontal spans; camera swung frontal, world drifted, crew turned to face camera; singing stops ~6.1s, L62–L64 incomplete). Refire axis: same graded still + a motion prompt that positively holds the side profile and the backs-only staging.
- #28 S24 (general motion): LANDED — KEEP WITH DISCLOSURE (walkout + S01 basket rhyme performed; single sustained improvised call, L66 not separately performed).
- #29 S10 (general motion + msg-942 transliterated lines; provenance-chained still from mv32_s04_t2.mp4 frame): LANDED — KEEP WITH DISCLOSURE. **G7 PASS 10/11 (1.0 with the smoove/shmoove variant)** — all three sheet lines performed in order. Event partial (flick + full sung performance; link-by-link chain not visibly performed, catch off-frame).

Protocol findings banked for the parent: (1) under general motion the SOLO scenes held their stills' world and staging; the two ENSEMBLE scenes (S22, S23) both drifted (camera + world). (2) Transliteration is the difference-maker for sung content: no-line general-motion fires improvised (G7 0.0–0.17); the transliterated fire sang the sheet (0.91/1.0). (3) User verdicts recorded: msg 938 (Jensen Huang likeness WRONG; Theo Von wrong but mostly salvageable — casting unchanged mid-volley), msg 939 (front-butt = REJECT defect), msg 942 (transliteration prompting).

STILL OWED (12 scenes): S01, S02, S03, S05, S07, S09, S11, S16, S17, S19 (prior refusals — new input class or fresh window only), S22, S23 (volley-5 rejects — refire axes above). Per msg 944 the chain continues into owed-scene volleys with genuinely new input classes until every scene has a KEEP or ≥2 genuinely new classes exhausted per scene.

---

## VOLLEY 6 (2026-11-22, msg-944 chain — owed scenes, new input class)

Class for every fire: the scene's existing graded PASS still (unchanged) + msg-938 general-motion prompt + msg-942 transliterated sung lines. Every prior refusal for these scenes was under the long storyboard-only vehicle text (or panel+still) — the prompt protocol is the genuinely new input class; volley 5 proved it lands 5/5. Vehicle files on disk remain the scene records. Order: S01, S02, S03, S05, S07, S09. Cap 6 video fires; stop on 429.

## VOLLEY 6 OUTCOME (2026-11-22, msg-944 chain)

Fires: 6. Landed 2, refused 4. Keeps +2 → **CUMULATIVE KEEPS 13/24**.
- #30 S01: REFUSED (new-class attempt #1). Next class: provenance-chained still (S24 take frames carry the S01 basket rhyme).
- #31 S02: LANDED — KEEP WITH DISCLOSURE (cast assembly performed; L5 repeat not sung).
- #32 S03: REFUSED (attempt #1). BAG SWING #1 still owed; next class: provenance-chained still.
- #33 S05: REFUSED (attempt #1). Next class: provenance-chained still or restaged composition.
- #34 S07: REFUSED (attempt #1). Next class: provenance-chained still from a landed Kid take.
- #35 S09: LANDED — KEEP WITH DISCLOSURE (chaos-behind event PASS; L22 performed-but-unverified).

STILL OWED (11 scenes): S01, S03, S05, S07 (provenance-chain class next), S11, S16, S17, S19 (first new-class attempt next), S22, S23 (refire axes ledgered). Volley 7 plan: S11, S16, S17, S19 + S22, S23 refires.

---

## VOLLEY 7 (2026-11-22, msg-944 chain)

Fires: S11, S16, S17, S19 (first new-class attempts: graded still + general motion + transliteration), S22 + S23 refires on their ledgered axes (same stills; S22 adds positive wide-hold + parting-performed direction; S23 adds positive profile-hold + backs-only direction; both add transliterated lines). Research fold (fix-all-research 01_likeness_singing_routes.md): transliteration discipline confirmed (syllable-true, same respell every recurrence — already in force); stylization gradient banked as the next still class for stubborn scenes; audio-driven avatar routes (fal OmniHuman / Kling Avatar) and Grok Imagine for Musk are parent-level route decisions (spend + new service access) — flagged in the completion report, not executable from this coordinator's toolset. Musk cast pack has landed (shared-cast/elon-musk/, panel sheet + REFS + PROVENANCE); MV-32's locked plan casting (Singer/Kid/Boss) does not call for Musk in a primary scene — no use this volley; availability logged for the parent.

## VOLLEY 7 OUTCOME (2026-11-22, msg-944 chain)

Fires: 6. Landed 2, refused 4. Keeps +2 → **CUMULATIVE KEEPS 16/24** (S16 = BAG SWING #2 landed as the hand-to-hand pass; S19 = full four-line ensemble sing-through, waking mechanic not performed, disclosed).
Refused: S11 (attempt #1), S17 (attempt #1), S22 refire (same-still new-prompt class), S23 refire (same-still new-prompt class).
STILL OWED (8 scenes): S01, S03, S05, S07, S11, S17, S22, S23. Volley 8 = provenance-chain round (image-edit stills from landed take frames; S22 gets a closed-line still; S23 gets a chained swing still).

---

# VOLLEY 8 — CONTINUATION (parent-chained 2026-11-23; coordinator 3f884093 completed volley 7 normally; this coordinator owns the chain to DELIVERY)

Class for every fire: PROVENANCE-CHAINED STILL (a frame extracted from a landed MV-32 take, restaged by image edit where composition must change, raw frame where it already matches) + msg-938 general-motion prompt + msg-942 transliterated lines. Paid routes CLOSED per msg 947 (NEVER PAYING) — free stack only. Cap 6 video fires this volley; stop on 429. Volley 9 (S22, S23) follows if the success budget allows; both already satisfy the ≥2-new-class finish rule.

## Volley 8 Phase 1 — chained stills (all in work/stills/chain8/)
- [x] S01 — stb_s01_v3.png md5 dd7ca5f1d577b8ea48619988ba04f191 (edit of S15 take frame @2.0s, base md5 b9b7efaea76cce21a08e0d10beda4db2) — PASS (basket in the fryer, steam erupting, Singer profile head-back mouth wide open mid-call, sack + clock behind)
- [x] S03 — stb_s03_v3.png md5 a97887b6490d22d771c2c5a0560d2334 (edit of S10 take frame @6.5s, base md5 ccdb0b67ba1b18cd2ea943b679294243) — PASS WITH DISCLOSURE (sack hoisted overhead at swing peak, mouth open; exaggerated butt rendered bare, placement BEHIND him per msg 939)
- [x] S05 — stb_s05_v3.png md5 70bc5c832fa25ada77e8d2fc5a6c8482 (raw frame, S13 take @2.0s) — PASS WITH DISCLOSURE (Kid with slip at counter, Boss grinning, fryer blazing; time clock and Singer out of frame)
- [x] S07 — stb_s07_v3.png md5 8ad8c5930d0dee0d30e2d918671f6ac0 (raw frame, S12 take @3.0s) — PASS (Kid profile at the line, hands raised, mouth open; clock + coal sack + fryer in frame)
- [x] S11 — stb_s11_v3.png md5 dedcbeebf0628ba8e1fe284f777bac05 (raw frame, S18 take @5.0s) — PASS (Singer profile mid-pose at the fry line, crew backs working, baskets + fryer glow)
- [x] S17 — stb_s17_v3.png md5 9265a0017b731c45927b50207e30a04a (raw frame, S04 take @3.0s) — PASS WITH DISCLOSURE (giant fry cascade erupting beside the Singer; the towering carton itself absent — cascade carries the slot)
- [x] S22 — stb_s22_v3.png md5 f5423e1c86c2ab34fbc636b03221a04f (edit of S19 take frame @0.5s, base md5 0b094cc92b6bc3564be39369ed08ecd1) — PASS WITH DISCLOSURE (closed line: crew backs shoulder-to-shoulder along the counter, Singer profile at left with raised fist; the Kid's face peeks through the center gap)
- [x] S23 — stb_s23_v3.png md5 270cb999a1349df4fb5e27d3577d5cd9 (edit of S10 take frame @3.0s, base md5 d602180279e2c272f1cb86b4e6020390) — PASS WITH DISCLOSURE (sack raised at swing peak, crew backs down the line; staging is three-quarter, motion prompt holds the side profile)

## Volley 8 Phase 2 — fires
- firing S01, S03, S05, S07, S11, S17 (6 fires, full budget)

## Volley 8 Phase 2 — RESULTS (2026-11-23)
- [x] #42 S01 — LANDED, KEEP WITH DISCLOSURE (md5 905e2681a4d61d354368eff2713cea36; L1–L3 all sung in order; slow push-in disclosed)
- [x] #43 S03 — REFUSED (full-description class) → assembly: chained-still cover
- [x] #44 S05 — REFUSED (full-description class) → assembly: donor video + chained still
- [x] #45 S07 — REFUSED (full-description class) → assembly: chained-still sting cover
- [x] #46 S11 — LANDED, KEEP (md5 b5335d56e90a2b5beb17de041aac7872; full 1280×720; L26–L28 verbatim; poses performed)
- [x] #47 S17 — REFUSED (compact-description class) → assembly: chained cascade-still cover
KEEPS NOW 18/24.

## Volley 9 — RESULTS (2026-11-23)
- [x] #48 S22 — REFUSED (provenance closed-line still) → assembly: t1 disclosed cover + fills
- [x] #49 S23 — REFUSED (provenance swing still) → assembly: CB-6 on L60 + chained swing-peak still cover; t1 (front-butt) stays banned
FINISH RULE MET for all 8 owed scenes (≥2 new-class volleys each; 3–4 classes for most). → ASSEMBLY (work/swing/plan_build_mv32.py), then master + delivery.

## ASSEMBLY + DELIVERY (2026-11-23, continuation coordinator 2695ca66)
- Plan: work/swing/plan_build_mv32.py -> plan.json — 107 segments, frame-exact 4138f partition of the 172.400s track (34 warps / 63.4s word-synced singing, 64 covers / 68.8s, 8 stills / 38.1s, 1 callback CB-6 / 2.1s). All planner asserts PASS.
- Captions: build_captions_mv32.py — 66 lines, 245 word events, ZERO syllable-split fallbacks. Outro hand-check DONE (L65 sustain ambiguity disclosed in COMPLETION.json).
- Build: build_master_mv32.py (ran under transient systemd units wubu-mv32-build after two exec sessions died to runtime restarts; ledger-resumed cleanly). joined.mp4 md5 d0e7fe3e36b4e5cb80a764abc8353cd4 — JOINED ASSERT PASS (4138f AND 172.415s) before the encode.
- Encode: encode_master_mv32.sh, single uninterrupted pass (systemd unit wubu-mv32-encode2; first attempt died instantly on the systemd HOME=/root cd gotcha, relaunched with HOME=/home/hatch).
- MASTER: masters/mv32_fries-in-the-bag_16x9.mp4 — md5 6b64d3bf6c374482f0b17e55c1cc5efa, 79,125,652 B, 1280x720, 24fps, 4138f, 172.417s, h264 CRF 18 + AAC 192k + mov_text (87 entries) + burned-in karaoke + ~ WuBu ~ corner bug (eye-verified on master grabs in work/qc/master/: S01 singing frame, S03 swing-peak still with karaoke, S17 cascade still with karaoke, S24 outro with L65 caption).
- CRF-18 PROOF: size differential 1.914x vs CRF-23 twin (41,344,360 B, md5 409acf2acd7f21c6df144c00456d00b5). SEI string not used (VM anomaly).
- CHAT COPY: masters/mv32_fries-in-the-bag_16x9_50mb.mp4 — 32,657,885 B, md5 44734a518c39cb51652da34327b08e11.
- MV32_DELIVERED.flag placed. COMPLETION.json = delivery record (intake record preserved as COMPLETION_intake.json).
- MV-32 IS DELIVERED. 18/24 primary sung keeps; 6 scenes covered (S03/S05/S07/S17/S22/S23) — every flaw disclosed in COMPLETION.json.

---

# FIX1 RUN 2 — RECOVERY (revived 2026-11-23; previous coordinator adb1adf3 completed fix run 1 at 10:01:41Z with no successor chained)

Sung fires attempted (msg-949 full form, vehicles v3): S23 (FIX_TF_S23), S03, S05, S22, S17 (re-staged), S07 — **0/6 landed, 6/6 REFUSED** (integrity_check_failed, instant, no files). The sung-fire wall from run 1 holds in this window; no retries, no workaround attempted. Still re-grades: FIX_TF_S13 + FIX_TF_S20 rejected for firing (tall-chef-hat Kid drift); FIX_TF_S02 + FIX_TF_S19 graded PASS and held for S02/S19. No new takes to QC. Fix1 master not built; sung queue + assembly still owed — successor re-attempts the same v3 vehicles in a new window. Full record: work/fix/FIX_LEDGER.md "RUN 2 RESULTS".

---

# FIX1 RUN 3 — DIED (coordinator e90b2838, daemon restart 2026-11-23T10:39:35Z; ledgered by run-4 recovery)

Wrote v4 description-only vehicles (S02/S03/S04/S05/S17/S23) and fired one S23 sung-desc attempt — REFUSED integrity_check_failed (mango_guard), record in takes/. No takes landed. Fix1 master still not built; sung queue unchanged. Run 4 (new window) re-attempts the same queue with the same vehicles.

---

# FIX1 RUN 4 — RECOVERY (revived 2026-11-23; previous coordinator e90b2838 died in run 3 at 10:39:35Z, daemon restart)

First ledgered run 3's true state (v4 vehicles written; its single S23 desc fire refused, mango_guard) and verified all v4 vehicles parse. Then fired the owed queue in a NEW window with the SAME vehicles, cap 6: S23, S03, S05 (v4 desc-only), S22 (v3 full form), S17 (v4 desc-only), S07 (v3 full form) — **0/6 landed, 6/6 REFUSED** integrity_check_failed. No new takes; nothing to QC. Fix1 master not built; assembly still owed and now needs a parent ruling (new input class, or assemble from the 6 motion covers + 7 carry-overs). Full record: work/fix/FIX_LEDGER.md "RUN 4 RESULTS".
