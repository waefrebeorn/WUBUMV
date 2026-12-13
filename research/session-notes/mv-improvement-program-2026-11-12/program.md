# MV IMPROVEMENT PROGRAM — audit + ranked fix queue

**Order:** user Telegram msg 303, 2026-11-12 03:25 EST (verified verbatim from inbox.log):
"fix up and make all the other music videos better and along the way find more research
to do, rinse repeat and i will send you more music to make videos once you have improved /
you can fix all of them tbh, the cdn is there for you to be the best too".

**Coordinator:** 84937925 (spawned 2026-11-12 ~03:27 EST). **Scope:** audit + scope ONLY.
No video generation, no refires, no reassembly, no edits to any project file, no commits,
no Telegram. MV-14 EXCLUDED (still assembling). The parent chains fixes one by one.

**Sources read in full:** `DETECTION_FINDERS.md` (1300 lines, runs 1–15, F-01–F-17),
`~/MEMORY.md` (per-MV delivery lines), loop-02 report (dismissed-tools rescued cores).
Sprint reports 1–6 consulted via the DETECTION_FINDERS run log (runs 5–13, written by the
sprint coordinators) + targeted reads of `M6_CALIBRATION_MV14.md` and
`SPRINT_2026-11-11.md`. Per-MV project records read: progress files, assembly notes,
assembly reports, ledgers, corrected notes, timing diagnostics for MV-2–MV-13.

**Status of the catalogue at audit time**
- Delivered + user-approved/closed: MV-7 (rebuild-2, approved 2026-11-08), MV-8 v3
  (accepted 2026-11-09), MV-9 + MV-10 (approved 2026-11-09 ~22:04).
- Delivered, awaiting user verdict: MV-12 (2026-11-10 15:03 EST), MV-13 v2 (2026-11-11 02:30 EST).
- Delivered, no verdict recorded in the files: MV-2 v6, MV-3 corrected, MV-4, MV-5 v4, MV-6.
- MV-11 rebuild delivered (flag `MV11_REBUILD_DELIVERED.flag`); user verdict recorded in
  alignment synthesis as "approved as slop but boring, single-subject" — the verdict that
  produced the MONTAGE-FIRST rule.
- NEVER re-deliver: MV-2 v1, MV-3 original/retimed, MV-5 v1–v3, MV-6 CRF-15 + MP3-in-MP4,
  MV-7 hobo original/corrected cut/otaku cut, MV-8 v1/v2, MV-9 first master (SLAM bleed),
  MV-11 master #1 + #2, MV-13 v1. Any fix ships as a NEW version (v-next), never an overwrite.

## Tools that exist NOW (what a fix can be built with — no new research needed)

| Tool | State | What it measures / does |
|---|---|---|
| TSM M6 duplicate ratio | TESTED + calibrated on 51 MV-14 takes | Per-take gate bar (usable-window scope only): flag for EYE REVIEW when window M6 > 0.10 AND window longest-dup-run ≥ 0.30s. Never auto-reject, never full-take scope (5/46 KEEPs false-flag). Master-level: v2 0.197 vs v3 0.049 (4.0x). |
| C11 Farneback flow (`c11_flow`) + `flow_curve.py` | DONE sprint 7, validated vs cv2 (synthetic EPE 0.0004–0.019px, Middlebury within 0.06px) | Motion-energy curve + cut-point energy contrast — the GAP-1 montage-timing metric, never yet run on a delivered master. |
| C11 beat tracker / `c11_mir` | DONE sprints 3–4; every feature corr 1.000000 vs librosa | DP beats, MFCC/chroma/RMS/band loudness/centroid/rolloff/tempogram; onset floor default OFF. |
| Word-time snapper | DONE sprint 5 (166/212 moved, median \|corr\| 0.052s) | DP snap of ASR word onsets to flux onsets ±0.4s. Stay-rule patch + stem blind check OWED — snapper output needs the stay rule before it is trusted for re-warps. |
| Kinetic rebuild (`kinetic_ass.py`) | SLAM-bleed fix LIVE (2026-11-09); per-line fs scaling capped 1100px (MV-13 v2 fix) | Rebuild .ass, re-encode halves, re-mux. Double-backslash audit = grep (see MV-12 finding). |
| Reassembly (split-encode CRF-18 halves + .ass burn + capped-apad mux) | Standing pipeline (MV-8 v3 → MV-13 v2) | Per-phrase smooth warps (never slow past 2x / 0.5x floor), swing-keyframe PCHIP, BAD-WORD RULE cuts to montage. |
| Replacement visuals pack | Standing rule (2026-11-09) | Fresh visuals timed to the song for a bad span. NEEDS GENERATION (429 hard stop; volley cap 6). |
| MDX-Net ONNX CPU port | DONE run 14 (corr 0.9675 vs Demucs; 1.78x slower, 1,592s/track) | Torch-free vocal stem for word re-timing + ear verification. Demucs stays the faster segmenter (894s/track). |
| Blender 4.5.15 Cycles | Verified (720p ≈ 1–2 min/frame; EEVEE blocked) | Post-rendered graphics (impact frames, Clippy-scale fixes) — no generation needed. |
| FFmpeg `scdet` threshold=20 | TESTED | Take-joint detector (hits 4–8/16 planned cuts) — segments per-take, never proof the scene plan was followed. |
| FFmpeg `freezedetect` | TESTED, NEGATIVE on v2/v3 | Does NOT discriminate rejected from accepted. Do not trust alone for the halted-moment gate. |

## What does NOT exist (fixes gated behind research — see §4)

- **Voicing gate: FAILED STRUCTURAL (sprint 8, DONE ~03:28 EST, committed 5fe297ec,
  parent-verified).** Boundaries 8/24 mix / 14/24 stem best of 150 combos vs the 80% bar
  (0 combos reach it); CPP/HNR do not separate sung from instrumental on the dense mix;
  the snapper stay-rule is UNBUILDABLE on this curve. Demucs stays the segmenter.
  Next candidates: MDX-Net ONNX (adopt-as-is) and birdsong spectral entropy (loop-2 #2).
  Loop 3 takes the stall branch: jitter/shimmer/voice-break + flow interpolation.
- HPSS boundary gate: FAILED 12.5% vs 80% (sprint 6). Harmonic ≠ vocal.
- MAR curve / SyncNet / AV-HuBERT / TransNetV2 / MediaPipe: model-bound, UNTESTED,
  do-not-attempt as SLERM; classical cores banked in loop-02 (#3 CCA, #5 Viola-Jones).
- BeatNet / madmom: BLOCKED on the Python 3.12 wall (`longintrepr.h` removed); no
  python ≤3.11 on the box. C11 DP is the independent second opinion instead.
- MSAF structure, Essentia arousal/valence: adopt-via-pip, UNTESTED here.
- Flow interpolation for warp gaps, viseme-template lip-reading, CCA sync score,
  Viola-Jones face box, DTW forced aligner, MSAF-structure C11: all unsprinted,
  banked as research threads (§4).

## NEW FINDING from this audit (verified on disk, 2026-11-12)

**MV-12's delivered kinetic .ass carries the same double-backslash bug that forced
the MV-13 v1 rebuild.** `work/assembly/mv12_kinetic.ass` has **99 Dialogue events**
with `\\i1` in the override (`{\fnNoto Sans\\i1an4\pos(...)}` / `\\i1an5`), spanning
**33.20–75.10s** (88 events intended `\an4`, 11 intended `\an5`). Per the MV-13 v1
finding, the extra backslash eats the following alignment tag: those Dim words render
at the Dim style's default alignment (5, bottom-center) instead of middle-left /
middle-center, and the italic never applies. The Dim words are the non-highlighted
words of HIGHLIGHT lines — for ~42s of the delivered master they sit at the bottom
center, where the highlighted Cadmium word and the era-logo lower-third live, instead
of beside them. All other delivered masters' .ass files scan CLEAN (0 double-backslash
lines, including MV-13 v2, MV-9, MV-10, MV-8 v3, MV-5, MV-6, MV-7, MV-3, MV-4, MV-2).
**Fix: kinetic rebuild only — no generation.** (Queue item Q1.)
Width check run on the same pass (0.60×fs/char, the MV-13-corrected estimator):
no kinetic line in MV-12/13/11/9/10/8-v3 exceeds 1000px estimated — the MV-13
overflow bug does NOT reproduce in the delivered masters.

---

## §1 — Per-MV audit

Columns: **Flaw** (what is wrong, with the measurement) · **Fixable now?** ·
**Fix** (precise change) · **Needs** (generation count / reassembly only / measurement) ·
**Verification** (named gate, never "looks better").

### MV-2 — 'Toll Roads Are Dumb' (THE VOICE) — v6 delivered 2026-11-04, 268.0s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| Character inconsistency: S04a 34.56–41.30, S07 72.28–80.78, S21 205.20–214.44 (~24.5s) show a different cartoon face (daytime other performer: darker skin, rounder face, gold chain) vs the night-VOICE everywhere else | YES | Restage the 3 scenes on the STYLIZED axis (volley-18 restages failed because they came back photorealistic + legible text — the axis is "flat cartoon, night-VOICE lock, never photorealistic") | Generation: 3 takes (1 volley slot each, can share a volley with Q6's re-cut takes) | Full-res eye read (face = night-VOICE lock) + G1 identity gate + motion audit; master re-gate after reassembly |
| Section-boundary error: cuts sit on the 10s grid early; worst C2/Bridge 2.51s late; Intro/V1 2.5s early, V1/C1 + C1/V2 + V2/C2 1.5s early | YES | Re-cut: move cuts to true line boundaries (the v6 record shows cuts CAN track line boundaries within 0.01–2.51s from 168.01 on — extend that treatment to the whole cut) | Reassembly only (same takes, new cut points) | Per-section boundary error ≤0.5s vs LYRIC_TIMELINE; motion audit; audio agreement ≥0.998 |
| Open ear item: performed chorus line — captions + S07/R2/R8 mouths use performed words ("we've been slamming the danger roads") vs sheet ("weaving and slamming, the danger grows") | MEASUREMENT FIRST | Stem-verify: MDX-Net vocal stem + faster-whisper on the chorus; if the ear hears "weaving", revisit captions + those 3 takes' mouths | Measurement (stem + ASR, ~30 min compute) | Stem word times + 2-ear agreement; only then decide re-cut vs accept |
| GAP-C "first"=fast class provisional | MEASUREMENT FIRST | Same stem pass as above; GAP-C words re-timed on the stem | Measurement | Stem word times within ±0.1s of SONG_WORDS or re-placed |
| Pocket-square colour drift (blue/red-orange vs CADMIUM in many takes); S26 t2 mic handheld + mid-take turn; S11 t2 turn mid-take; S25 t2 place beat early at 5s; S07 t2 green-arrow gantry signals | NIT / RE-CUT | S25 re-cut (use the take's later frames for the place beat); the rest are disclosed nits — accept unless a restage volley is already firing for the face fix | Reassembly only for S25; nits ride along with the Q6 restage if cheap | Frame reads at the S25 place beat; full-res eye read |

### MV-3 — 'I Am Your Dad' — corrected master delivered 2026-11-06, 354.8s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| **S13 L14 onset 90.66s CLOSED — the only remaining closed onset in the whole catalogue.** The only s13 take holds a near-static painted red-lip smile (probe strip: no mouth opening in 2.0s). No shift/warp can create an opening; no other take exists | YES | Replacement visuals pack for S13: one new take with a visible mouth opening on L14, OR re-cut S13 to montage/cover (BAD-WORD RULE: the span plays as montage + kinetic, never a frozen smile) | Generation: 1 take (new mouth take) — or reassembly only (montage cut) | Mouth gate on the master: onset reads O/T at 90.66s (was C); gate tally 99 onsets re-read, CLOSED count 1 → 0 |
| 3 near-still runs ≥24f during words, inherited from the retimed base: 30f @208.25 S25, 27f @299.62 S35, 24f @348.29 S39 (structural/cover takes) | YES (measure first) | M6 + flow-curve audit on the corrected master; any run that flags gets a replacement visuals pack for that span | Measurement first (M6 per-segment + flow curve); generation only if a span flags | Window M6 > 0.10 AND longest-dup-run ≥ 0.30s = eye-review flag; flow curve shows motion at the run |
| S39 whole-slot cover: final mantra at 351.55 has no visible articulation | YES | Replacement take for S39 that sustains the mantra (the take sings it once, then silent ~6s while the song repeats 3+ times) | Generation: 1 take | Mouth gate: articulation visible at 347.7 / 350.0 / 351.9; M6 audit |
| S02 take sings "dad" where the song performs "game" (captions now tell the truth) | PARTIAL | The picture mouth shapes "dad" while the song sings "game". Fix = replacement take performing "game"; otherwise accept — captions are correct and master audio is the song | Generation: 1 take, or accept | Mouth/viseme read at the L02 onset (MAR curve when it exists; eye read until then) |
| S28/S29 O→T trades (shifts fixed L31/L32 C→O but moved L30/247.10 O→T) | ACCEPT | Net: a hard-closed onset eliminated in both scenes; no closed onset remains. No further fix — the trade is the least-bad outcome of the shift | None | Already gated: 99 onsets O 70 / T 18 / o 3 / C 8 → C 1 (S13 only) |

### MV-4 — 'This Time It's Real' — delivered 2026-11-05, 238.8s ("WORKING SYNC", not "SYNCED")

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| S12 weakest sync: 8/17 words within ±0.50s, median \|offset\| 0.528s (take fast-then-slow; no single warp fixes a drifting take) | YES | Per-word warp reassembly: snapper + swing-keyframe PCHIP on S12's measured take-word times (the tool the v1 build lacked — the grid placement was a single-warp compromise) | Reassembly only (snapper output + stay-rule patch — see note) | Per-scene words within ±0.50s ≥ 15/17, median ≤0.25s; mouth gate on the master |
| S26 weak: 1/4 words within ±0.50s, median 0.876s (4-word slow line, take evenly spaced, song back-loads the words) | YES | Same per-word re-warp as S12; if the snapper cannot place 3/4 words, replacement take | Reassembly only first; generation: 1 take fallback | Same bar as S12 (≥3/4 within ±0.50s) |
| S29 repeat gap: song repeats "Good news, everyone" twice (211.75–213.89 + 214.17–216.73), take sings it once; second repeat has no dedicated mouth (max paired offset 1.99s) | YES | Re-cut: second repeat plays as montage + kinetic (BAD-WORD RULE), first repeat keeps the sung take | Reassembly only | Mouth gate: no closed mouth claimed as singing on the second repeat; kinetic carries the repeat |
| S01/S02 loosest early scenes (8/15, 9/16 words within ±0.50s; medians 0.214s / 0.345s — mid-line tempo break a single warp cannot fix) | YES | Same per-word re-warp as S12 | Reassembly only | Words within ±0.50s ≥ 12/15 and ≥ 13/16 respectively |
| Last-word ends at the −0.75s bound (S03, S07, S08, S12, S15, S17): mouth closes up to 0.75s before the song's held final note ends | YES | Re-warp with tail-loop / held-note extension on those 6 scenes (the take's final word stretched to the song's held note, inside the 2x cap) | Reassembly only | Mouth state at the held note: open through the note end (±0.25s) |
| Hue drift: S10 blue-violet skin, S16 blue-grey skin + red lips, S17 blue-violet, S25 lavender-grey (strongest); BOLT round head + antenna ball in S14/S21/S22 (bible: rectangular, no antenna ball); S30b ship-design drift (teal/red rocket vs yellow/blue delivery ship) | YES, inside the gate | Re-fire the 7 scenes with the bible locks restated (skin-tone lock, BOLT rectangular head + no antenna ball, ship lock = yellow/blue delivery ship) | Generation: ~7 takes | Full-res eye read vs PRODUCTION_BIBLE (skin, BOLT head, ship); G1 gate |
| S23/S25 montages, not mouth-sung slots | ACCEPT | Disclosed by design; captions flag them. No fix — the picture does not pretend to sing | None | — |
| S19 garble (take audio garbles "the old ones"; placement tight 13/13 within ±0.50s, median 0.119s) | ACCEPT | Master audio is the song; placement is tight. No fix — take audio is dropped | None | — |
| **CONSTRAINT — licensed-boundary thread OPEN.** User direction "recreate the Futurama stuff" vs the original-characters-only hard gate: characters part stated once, never confirmed; designs/logos never stated; lyrics undecided. No new licensed-property build until stated plainly + confirmed. | — | All MV-4 fixes above stay INSIDE the confirmed gate (original WuBuTV-native characters/designs only). Hue re-fires and re-warps do not touch the open decision. Any fix that would import a licensed design/logo/lyric reading is BLOCKED until the user states + confirms it. | — | — |
| Master-audio agreement NON-repeatable — never use as a gate | — | Use the dictation + PCM-identity gates instead (already the MV-4 practice) | — | — |

### MV-5 — 'Easy now, easy now' — v4 delivered 2026-11-06, 206.4s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| L104 (CAT inter-line in S25) lands on s25_t1's own closed-mouth passage — the least-bad line-onset failure among sung-phrase lines; any swap would break L103 or breach the 0.5× slow cap | YES | Replacement take for the S25 span performing L104 with a visible mouth event | Generation: 1 take | Mouth gate: L104 reads O/T at onset (was C); gate tally 94/98 → 95/98 |
| S16 chorus-2 has NO singing take (verified by full scans of s16_t1–t6): hooks ride sanctioned inserts; CAT inter-lines L58/L60/L62 ride the s16_t1 base as declared cover | YES | New singing takes for the chorus-2 span (S16) — 1–2 takes covering L57–L64 so the inter-lines are sung, not covered | Generation: 1–2 takes | Mouth gate: L58/L60/L62 read O/T (were C on cover); hooks stay 29/29 |
| L16 disclosed stretch (take performs it in 1.8s, song 4.72s, setpts 1.2556 → 0.80× playback) | YES | Replacement take for L16 at song tempo | Generation: 1 take | Warp factor for L16 within [0.80, 1.25] without the stretch disclosure |
| S01 leader: 40 cloned frames of s01_t1 f0 before the first word (pre-word, sanctioned) | ACCEPT | Sanctioned pre-word instrumental; MV-3 precedent. No fix | None | — |
| Bridge grid ambiguity (S21: Gemini-aligned onsets ~1 line off the v1 grid the montage was cut on) | MEASUREMENT FIRST | Re-verify S21's montage cut points against the stem word times; re-cut if a cut lands on a word | Measurement (stem ASR) + reassembly only if misaligned | Cut points land on word boundaries or in silence (103-cut audit) |
| Ear items: L12 = GIRL, L15 = GIRL, bridge ALTERNATING GIRL-first | APPEARS CLOSED in v4 | v4 anchors L12 on s06_t2 (GIRL) and L15 on s07_t2 (GIRL, one phrase) — the ear verdict is implemented in the cut. Needs an ear check on the v4 master to confirm, not a re-fire | Ear check (parent/user) | Ear confirms L12/L15 read as GIRL on the v4 master |
| Drift nits (CAT fangs on singing beats; girl seated ON bike where vehicles ask standing; hat variance; basket wicker colour; background extras reusing purple hair; duplicate cat S11 t4) | NIT | Accept — disclosed, not rejects. Re-fire only if a volley is already open for L104/S16 | None | — |

### MV-6 — 'Sell the Lemons' — delivered 2026-11-06, 228.8s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| S13 STRUCTURAL: chant groups ×3 (133.00–145.90) play as montage cover per parent decision 1 — no singing take exists for the chants | YES | New singing takes for the S13 chant groups (1–3 takes, one per chant group) | Generation: 1–3 takes | Mouth gate: chant onsets read O/T on the master (were montage) |
| Outro lead-in "Bacon head…" (218.46) soft onset: S18's mouth closed at the onset frame, micro-opens land mid-phrase; no alternative picture exists in the pool | YES | New take for the outro lead-in with a visible mouth event at 218.46 | Generation: 1 take | Mouth gate: onset reads O/T at 218.46 |
| S16 upscaled 1168×640 → 1280×720 in-slot (decision 5) | YES | Re-fire S16 at house resolution | Generation: 1 take | ffprobe 1280×720 native, no upscale in the segment |
| Plate re-use: S06 chunks repeat inside C1; S17 chunks repeat inside FC; S12 at distinct trims in bridge / S13 cover / L8 sliver / outro clicks | YES | Fresh plates for C1 and FC (new montage takes to replace the repeated chunks) | Generation: 2–4 takes | F-06 videohash / F-17 temporal-signature audit: no chunk reused twice in the master |
| V3 L8 head (166.66–168.12) montage + kinetic (S15 t1 punch-in impossible: signage + closed mouth + 2.03× warp) | ACCEPT unless re-firing | The punch-in is dead on three grounds. Only fix is a new take performing L8 head — fold into the S13 volley if one opens | Generation: 1 take (optional, low priority) | Mouth gate at 166.66 |
| S11 distant pseudo-glyph signage (none readable); intro hook #3 (15.70) has no singing take (kinetic over cover) | ACCEPT / NIT | Hook #3 is kinetic-over-cover by prepro design. S11 signage is below G2. No fix | None | — |
| Warp extremes: slowest S02 hook #a ×1.925 (0.52× speed, inside the 0.5× cap) | ACCEPT | Inside cap, disclosed. No fix | None | — |

### MV-7 — 'I'm The Nobody Man' — rebuild-2 delivered, APPROVED 2026-11-08 23:40, 187.2s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| Structural lines (beat-cut montage, no sung picture at honest speed): V1.2 (best take needed 2.12x), V1.3 (1.97x), PC2.2 (2.03x), C1.Tb (head-bow covers word 1's mouth), FC.1 (2.21x), FC.2 (2.45x — take delivers it as two phrases across a 2.14s gap vs the song's 0.24s) | YES | Pacing takes: re-fire the 6 lines as single-line takes with pacing as the named axis (the rebuild-2 method that fixed 26 lines) | Generation: 6 takes | Mouth gate 56/56 → structural list 6 → 0; warps inside [0.80, 1.25] per line |
| FC.4 final word "man": U33's take truncates it — that word span only is montage (bad-word rule) | YES | Fold into the pacing volley: one take performing FC.4 complete | Generation: 1 take | Mouth gate at the FC.4 "man" onset |
| C2.4 weakest pass (transitional at onset, opening from +1) | YES | Re-fire C2.4 on the mouth-timing axis, or accept — it PASSES the gate as written | Generation: 1 take (optional) | Mouth gate: C2.4 reads O at onset (was T) |
| I2c intro-chant tail: 43f near-dup run (global frames 426–469) — held tail, per-frame diffs 0.11–0.56, never 0.00, pose visibly drifting | MEASUREMENT FIRST | M6 audit on the master; if the window flags (M6 > 0.10 AND run ≥ 0.30s), replacement visuals pack for the tail | Measurement first (M6); generation only if flagged | M6 gate bar; eye read (held note vs frozen frame) |
| B.1–B.5 montage by design; B.6 tail fixed with montage | ACCEPT | By design (bridge takes' audio is not the bridge lines). No fix | None | — |

### MV-8 — 'Wipe and it's still there' — v3 delivered, ACCEPTED 2026-11-09 ~08:52, 187.2s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| GAP-1 montage timing + GAP-4 vibes: never MEASURED on the v3 master. F-05 flow curve and F-08/F-11 envelope correlation exist now but have never been run on v3 | YES (measure) | Run the F-05 flow curve (cut-point energy contrast) + F-08 audio-vs-motion envelope correlation per section on the v3 master; any section that flags gets a replacement visuals pack | Measurement first (c11_flow + c11_mir features); generation only if a section flags | Flow curve: motion-energy peaks on cuts (both sides non-trivial); per-section envelope correlation ≥ the v3 baseline, and any flagged section beats the v2 number |
| GAP-2 mouth detector on warped renders: inserts are the only mouth-sung picture in v3; still eye-verified only | RESEARCH-GATED | Needs the MAR gate (loop-2 #5 face box) or CCA sync score (loop-2 #3). Until then, eye verification stands | Research (R1/R2) | — |
| GAP-3 per-shot motion audit: F-09 freezedetect negative on both v2 and v3; F-12 scdet is a take-joint detector, not a scene-boundary detector | YES (measure) | M6 per-segment audit on the v3 master is DONE (worst O-A 0.223, longest-dup-run 0.04s — passes the gate). Remaining: F-17 temporal-signature reuse check (v3 vs its takes) — still owed | Measurement (F-17 signature, ρ ≥ 0.9 flag) | Signature correlation < 0.9 between distinct segments; exactly one match per take |
| v2's lessons are all banked (M6 4.0x split, freezedetect negative, scdet take-joint) | — | v3 is the accepted master. No reassembly unless the Q13 audit finds a failing section | — | — |

### MV-9 — 'Gotta hold it' — delivered + APPROVED 2026-11-09 ~22:04, 184.0s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| S08b "Box" leads the song by ~1.6s: song holds "festival" 81.62–83.96 (2.34s) while the take's "Festival" is 0.98s; slowing to match would be 2.39×, past the cap | YES | Replacement take with a longer "festival" (pacing axis: hold the word ~2.3s) | Generation: 1 take | Mouth gate: "Box" lands within ±0.5s of 83.96 (was −1.6s); warp inside cap |
| S12a pair onsets drift (pair 2 +1.13s, pair 3 +0.50s vs the song's uneven chant spacing) | YES | Per-word re-warp (snapper + swing-keyframe) on S12a; pairs land on the song's held "need" words | Reassembly only | Pair onsets within ±0.5s of song times |
| S12a/S12b warps 1.64× / 1.61× — just past the grey edge (1.60), within the 2× cap | ACCEPT unless re-firing | The S08b/S11a volley could include pacing takes for S12a/S12b at song tempo; otherwise accept — inside cap, disclosed | Generation: 2 takes (optional) | Warps ≤1.60× if re-fired |
| S11a water runs DOWN not uphill (one psychedelic beat missed) | YES | Replacement take with the uphill-water beat | Generation: 1 take | Full-res eye read: water runs uphill |
| S06 line-doubling/fence-tilt beat NOT visible (psychedelic touch lands only via glow + look + grass) | YES | Replacement take staging the line-doubling/fence-tilt | Generation: 1 take (instrumental cover slot — low priority) | Full-res eye read: doubling/tilt visible |
| S15 CUT 3 (door swinging shut) is not a distinct cut | YES | Replacement take with a distinct door-swing cut | Generation: 1 take (low priority) | Full-res eye read: distinct swing cut |
| S12b kinetic follows the take's warped word times (ASR collapsed the whole block into one 11.3s "to") | YES (measure) | Stem-verify the S12b block word times (MDX-Net stem + faster-whisper), rebuild the kinetic for 134.42–145.72 on stem times | Measurement + reassembly only | Kinetic words land within ±0.25s of stem word times |
| S04b chant tail ~1 word out of phase by the end (take sings 2 "hold it" pairs where the song sings 4) | ACCEPT / RE-CUT | Re-cut: use fewer pairs / trim the tail; or accept — chant, mouth repetitive, disclosed | Reassembly only (optional) | Pair count matches the song's 4 |
| S02 8f freeze of the last frame (wordless window, sanctioned MV-8 v3 precedent); S01b 60f near-still run (assembly uses moving cuts only); S05b ~10f held blue-door detail | ACCEPT | Sanctioned / trimmed out at assembly. No fix | None | — |
| First master SUPERSEDED (SLAM bleed "goty") | — | Never deliver it. Current master is the fixed one (md5 7eee36c4…) | — | — |

### MV-10 — 'Aging tropes' — delivered + APPROVED 2026-11-09 ~22:04, 178.0s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| **SYSTEMATIC TAKE-HEAD MOUTH-LAG (the master ships with it, disclosed).** Takes' visible mouths lag their own generated audio by ~0.5–1.4s at take heads, so six sampled onsets land on closed mouths: Bend 29.82, Bop 44.72 (closed through 45.68, opens at "you" 46.14), Standing 66.94 (opens ~0.4s in), Bop 89.18 (opens ~90.62), Bop 140.86, Bop 154.48 (opens by ~155.5). Mouths track correctly for the rest of every line. | YES — PARENT-ORDERED VOLLEY ONLY | Re-fire S04a/S07a/S11a/S12 (+ S03a/S06a) on a MOUTH-TIMING axis: the line's first word ≥1.5s into the take (pre-roll staging — see R7), so the mouth is already open at the onset. Parent already decided this is the only fix (assembly notes + parent ship decision). | Generation: ~6 takes. **Do not fire without a parent order** — the user approved the master with the flaw disclosed at exact times. | Mouth gate on the new master: all six onsets read O/T at onset (were C); no other onset regresses |
| S12 "you" hold: 43f/1.79s near-still run (157.17s) + 23f @159.00 — eye says sustained singing (open mouth, micro-drift), the v6 numeric gate fails on it | MEASUREMENT FIRST | M6 audit on the master; if the window flags, a slower-take re-fire for S12 (pacing axis) adds motion to the hold — fold into the mouth-lag volley if it opens | Measurement first (M6 + flow curve); generation only if flagged | M6 gate bar; eye read (held note with open mouth + drift, not a frozen frame) |
| S11b warp risk: RESOLVED at assembly (eye-check PASS — mouth parted/wide open at 148.82/149.02/149.16; no re-fire owed) | — | None. Closed. | — | — |
| S12 tail words not used (Suno vocal drops the tail); S03a eyes closed throughout (recollection); S10a ratio 0.66 grey zone (1.51× speedup at assembly); S02 ratio 1.50 grey zone | ACCEPT | Disclosed, inside caps. No fix | None | — |

### MV-11 — 'Water hit my balls' — rebuild delivered, 172.4s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| **Single-subject flow — the user's verdict on the rebuild ("approved as slop but boring").** One bowl, one duck, one room for 172s; montage density is now a QC dimension and MV-11 predates it. Calm stretches: S23 settle (motion mean 0.39, calmest take of the rebuild), S16 drop hold (no literal freeze hold at the silence — crown keeps morphing 5.0–5.5s) | YES | Montage-density pack: cutaway inserts + alternate-angle takes for the calm stretches (S23 settle, S16 drop hold, S15 front-loaded arc tail) — the MONTAGE-FIRST treatment applied to the rebuild | Generation: 2–4 takes (cutaways / alternate angles) | Montage density audit: no section holds one vantage >10s without a cutaway; motion audit; M6 per-segment |
| S20 duck rides ABOVE the top frame edge 4.0–7.5s (crest ride; camera never leaves the wide, bowl fully visible; the vehicle's "duck visible every frame from 2s on" MISSED at 4/6/7.5s) | YES (re-cut first) | Re-cut S20 from the same take's visible frames (duck visible 0s/2s/9s) + kinetic carries the crest span; if the re-cut leaves the climb short, replacement take for S20 | Reassembly only first; generation: 1 take fallback | Full-res eye read: duck visible at every sampled frame of the S20 slot |
| Eruption lags: S03/S09 crowns erupt ~1–2s after the 0.00 "Water" (chain-frame calm-water lag); S14 column erupts ~2–3s after "splashes"; S15 reverse splash front-loaded (peaks ~2s, settles by 6–7s) | PARTIAL | Kinetic SLAM already carries the hits in post (disclosed, by design). A replacement take with the eruption AT frame 0 breaks the chain (the chain frame is calm water by construction) — accept the SLAM carry, unless the flow-interpolation research (R6) lands | Accept (SLAM carry); research R6 | Flow curve: motion-energy peak within ±0.5s of the "Water"/"splashes" onsets, or SLAM frame read at the onset |
| S06 flashes read as one continuous gold wash, not distinct per-beat pulses; duck drifts more than it nods | NIT | Accept — disclosed. A re-fire trades the gold wash that works | None | — |
| Continuity nits: second towel invented in S02 (reads as another hook), GONE in S06 (world reverted to one towel); S10 duck duplicates in the surplus tail (trimmed, not in the master); S12 faint second-bowl reflection; S18/S19 duck's faint tile reflection; S21 duck cropped at top edge at 1.5s; S17 duck partially cropped at 2.0s | NIT / RE-CUT | S21/S17 crop: re-cut from the take's uncropped frames if they exist in the surplus; towel/relection nits: accept (disclosed, below threshold) | Reassembly only for the crops; nits accepted | Full-res eye read at the S17/S21 crest frames |
| S07 t2 push-in goes past the bowl by ~3s (bowl out of frame 3–5s) | NIT | Accept — better than t1, same shape as v1 t3. The S07 slot is sung and the mouth gate passes | None | — |

### MV-12 — 'Micro Soft (Lost the Bet)' — delivered 2026-11-10 15:03, AWAITING VERDICT, 114.2s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| **Kinetic defect (FOUND BY THIS AUDIT): 99 Dim events with `\\i1` eating the `\an4`/`\an5` alignment tag, 33.20–75.10s.** Dim words render bottom-center (style default 5) instead of middle-left/middle-center; italic never applies | YES | Kinetic rebuild: fix the .ass (single backslashes), re-encode halves, re-mux | Reassembly only (no generation) | Rebuilt .ass: 0 double-backslash lines; frame reads at 33.20 / 47.44 / 51.26 / 56.76 / 80.86 show Dim words at their intended \an4/\an5 positions; gates re-run (SEI crf=18, audio ≥0.998, motion audit) |
| Bridge density 40.5/min vs rule-4 target 66/min (61%) — FAIL on the letter. Plan-level: bridge slots are ~1.5s/shot by design; assembly delivers the plan's density exactly, no jump-cut hack applied | YES | Re-cut the bridge from the SAME takes' surplus frames: each bridge take is 5s against a ~1.5s slot, so ~3.5s of unused footage per take exists — cut each bridge slot into 2 sub-shots from different trims of the same take (different framing/moment), doubling the cut count without new generation | Reassembly only | Density audit: bridge ≥66/min; vantage audit (no two consecutive shots share a camera move); motion audit; full-res eye read |
| 4 lyric words dropped from kinetic: "I'm gonna win" (unverified — gap 76.74–80.86 is instrumental per the plan) + pre-chorus garble tail "you" | MEASUREMENT FIRST | Stem-verify "I'm gonna win": MDX-Net vocal stem + faster-whisper on 76.74–80.86. If sung, add the 4 words to the kinetic (same rebuild as the \\i1 fix); the garble "you" stays dropped unless the stem hears it | Measurement (stem + ASR) + reassembly only | Stem word times for "I'm gonna win" within the gap, 2-ear agreement; kinetic shows all 182 + 4 words, verified on frames |
| 13f near-still @38.58–39.08s during words (S20 screen settle, under the 24f fail threshold) | MEASUREMENT FIRST | M6 + flow-curve audit on the master; if the window flags, replacement visuals pack for S20 | Measurement first; generation only if flagged | Window M6 ≤ 0.10 OR longest-dup-run < 0.30s; flow curve shows the settle is live |
| Clippy renders small/ambiguous at the corner (reads as a white edge mark at still scale) | YES | Post fix: re-render the Clippy photobomb bigger in post (Blender/C11 canvas graphic, same S08/S29/S49 placements) — no generation | Reassembly only (post graphic) | Full-res frame reads at S08/S29/S49: Clippy reads as Clippy in one sentence |
| Partial gag misses: S39 cup spills ONTO the desk instead of falling off; S51 rack morphs into a rainbow surfboard (the ride survives, the rack-as-board does not) | YES (optional) | Replacement takes for S39 + S51 on the GAG axis | Generation: 2 takes (low priority — both KEEP on "judge the action") | Full-res eye read: spill lands off the desk / rack reads as a board |
| Nits below G2 (accept): S46 blue orb passes over the face ~0.5s + orb colours wobble at the tail; S52 t2 illegible neon scribble-signs; S45 faint motion-blurred scribbles; S20 22f near-still run at the slot tail; S33 17f in-slot hold; S42 10f head settle | ACCEPT | Disclosed, below threshold. No fix | None | — |

### MV-13 — 'Movin' On Newton' — v2 delivered 2026-11-11 02:30, AWAITING VERDICT, 185.6s

| Flaw | Fixable now? | Fix | Needs | Verification |
|---|---|---|---|---|
| S25 "What?!" PARTIAL sync: mouth CLOSED at line onset 68.42s (take 1.35s), OPEN at 68.94s (take 1.87s) — the second bark of "What? What?" lands, the first does not | YES | Replacement take for S25 with the mouth open on the FIRST "What?!" (mouth-timing axis), or re-cut S25 to montage + kinetic for the first bark only | Generation: 1 take (preferred) or reassembly only (montage cut) | Mouth gate: mouth OPEN at 68.42s on the master (was C); second bark still lands |
| S04 "Come on!" bark trimmed: song "Come on!" 17.0–17.48s vs take 0.0–0.8s — 3.9s mistimed, would need ~8.8× slow to land: STRUCTURAL | YES | Replacement take sung at song tempo for S04, or keep the closed-mouth moonwalk montage (current state — kinetic carries "Come on!") | Generation: 1 take (preferred) or accept the montage | Mouth gate: "Come on!" onset reads O/T (was montage); warp inside cap |
| S17 Newton mouth opens slightly ~54.42s (bafflement — reaction, not singing) during the chant's first hit | ACCEPT | Reaction, not singing; disclosed. No fix — a re-fire would trade a KEEP take for the same reaction | None | — |
| S34 quill snap not distinctly shown (ink blot lands ~1.6s, paper out of frame by 2.2s; blank-paper + window-pass arc carries the thesis) | YES (optional) | Replacement take with the quill snap distinct | Generation: 1 take (low priority) | Full-res eye read: quill snap distinct at ~1.6s |
| S55 shoulder pat lands ~3.3s, beyond the slot | YES (re-cut) | Re-cut: shift the S55 window later in the take so the pat lands inside the slot (check the warp caps — the take is 5s, the slot 2.47s) | Reassembly only | Full-res eye read: shoulder pat inside the S55 slot |
| S61 "NOVA" neon sign at ~1.1s | ACCEPT | Clean window covers the slot (verified magnified at QC). No fix | None | — |
| S42 tail settles into a held lowered pose 3.3–4.4s (diff 2.02, S12 class) | MEASUREMENT FIRST | M6 audit on the master; if the window flags, replacement visuals pack for S42 | Measurement first; generation only if flagged | M6 gate bar |
| v1 kinetic defect (overflow + \\b1) — FIXED in v2 and verified on the master | — | Closed. v1 DELETED, never deliver. | — | — |

---

## §2 — Ranked fix queue

Ordered by biggest user-visible improvement per unit of work. Reassembly-only before
generation (no budget, no volley cap). Awaiting-verdict masters' disclosed flaws before
approved masters' disclosed flaws. Research-gated items sit behind their research (§4).
The parent chains fixes one by one; each item is one fix job.

| # | Fix | MV | Work | Why this rank |
|---|---|---|---|---|
| Q1 | Kinetic rebuild: fix 99 `\\i1` Dim events + Clippy scale-up in post + add "I'm gonna win" words if the stem verifies them | MV-12 | Reassembly only (+ measurement for the 4 words) | Biggest visible defect in the catalogue: ~42s of misplaced kinetic type on the newest awaiting-verdict master, zero generation, one re-encode |
| Q2 | Bridge density re-cut from surplus take frames (each bridge take has ~3.5s unused) | MV-12 | Reassembly only | Fixes a disclosed FAIL (40.5 vs 66/min) with footage already on disk |
| Q3 | Per-word re-warp of S12 + S26 + S01/S02 + S29 repeat re-cut to montage + last-word tail-loops | MV-4 | Reassembly only (snapper + stay-rule patch) | Fixes the two weakest sync scenes in the catalogue (8/17 and 1/4 words in ±0.5s) with no generation. BLOCKED on the snapper stay-rule patch (sprint-5 follow-up) — do Q3 after the patch lands |
| Q4 | Replacement takes for S25 ("What?!") + S04 ("Come on!") | MV-13 | Generation: 2 takes | The only sync disclosures on an awaiting-verdict master; 2 takes close them |
| Q5 | Replacement visuals pack for S13 L14 (mouth take) or montage re-cut; S39 mantra take | MV-3 | Generation: 1–2 takes (or reassembly only for the montage cut) | The only closed onset left in the catalogue; 1 take kills it |
| Q6 | Restage S04a/S07/S21 (stylized, night-VOICE lock) + section-boundary re-cut + S25 place-beat re-cut | MV-2 | Generation: 3 takes + reassembly only | 24.5s of the wrong face is the most visible defect in MV-2; the re-cut is free |
| Q7 | S12a pair-drift re-warp (reassembly) + S08b "Box" take + S11a uphill-water take (+ S06/S15 optional) | MV-9 | Reassembly + generation: 2–4 takes | Approved master; the re-warp is free, the takes are small |
| Q8 | Mouth-lag re-fire volley: S04a/S07a/S11a/S12 (+ S03a/S06a) on the mouth-timing axis | MV-10 | Generation: ~6 takes. **PARENT ORDER ONLY** | Systematic flaw, but the user approved the master with it disclosed; do not fire without a parent order |
| Q9 | Montage-density pack for the calm stretches (S23/S16/S15) + S20 duck re-cut from visible frames | MV-11 | Generation: 2–4 takes + reassembly only | Addresses the user's actual verdict ("slop but boring"); the S20 re-cut is free |
| Q10 | L104 take + S16 chorus-2 singing takes (1–2) + L16 tempo take | MV-5 | Generation: 3–4 takes | Closes the last 4 closed onsets in v4 (94/98 → 98/98) |
| Q11 | S13 chant takes (1–3) + outro lead-in take + S16 house-res re-fire | MV-6 | Generation: 3–5 takes | Turns the structural chant cover into sung picture; outro onset fixed |
| Q12 | Pacing takes for the 6 structural lines + FC.4 "man" take | MV-7 | Generation: 7 takes | Approved master; the structural list is the only remaining sync gap |
| Q13 | Hue-drift re-fires (S10/S16/S17/S25 skin lock, BOLT head, S30b ship) | MV-4 | Generation: ~7 takes | Cosmetic; inside the confirmed original-characters gate; the open licensed-boundary decision does NOT block these |
| Q14 | Measurement audit on the v3 master: F-05 flow curve + F-08/F-11 vibe correlation + F-17 temporal-signature reuse check | MV-8 | Measurement only | Accepted master; audit first, replacement pack only if a section flags |
| Q15 | Cross-catalogue M6 + flow-curve audit on ALL delivered masters + F-06/F-17 reuse checks | ALL | Measurement only | Finds halted moments the original frame-diff audits missed; feeds the next queue |
| Q16 | Ear + stem verifications: MV-2 performed chorus line, MV-5 L12/L15 ear check on v4, MV-12 "I'm gonna win" stem check, MV-9 S12b stem word times, MV-5 S21 bridge grid check | MV-2/5/9/12 | Measurement (stem + ASR + ear) | Feeds Q1, Q6, Q10; no fix decided until the measurements land |

**Generation budget for the whole queue (if every take fires):** ~44 takes ≈ 8 volleys at
cap 6. The queue is ordered so the first 6 items need only 6–7 generation takes total
(Q4: 2, Q5: 1–2, Q6: 3) plus reassembly-only work — the visible wins land before the
budget is spent.

**The single biggest improvement:** Q1 — the MV-12 kinetic rebuild. One re-encode fixes
99 misplaced lyric words across 42 seconds of the newest master, restores the Clippy gag
to readable size, and (if the stem verifies it) restores 4 dropped words. No generation,
no volley, no budget.

---

## §3 — What this audit verified on disk (new evidence, not carried claims)

1. **MV-12 `\\i1` defect** — 99 Dialogue events, 33.20–75.10s, 88 × `\an4` + 11 × `\an5`
   eaten; Dim style default alignment 5. All other delivered .ass files scan clean.
2. **Kinetic width check** — 0.60×fs/char estimator over MV-12/13/11/9/10/8-v3: no line
   over 1000px estimated. The MV-13 overflow bug does not reproduce in delivered masters.
3. **Sprint 8 is DONE and FAILED structural** (MEMORY.md update during this audit:
   committed 5fe297ec, parent-verified) — boundaries 8/24 mix / 14/24 stem vs the 80% bar;
   snapper stay-rule UNBUILDABLE on the voicing curve. Loop 3 takes the stall branch.
4. **MV-11 rebuild master exists and is gated** (md5 0b51559e…, audio min corr 0.9977,
   motion PASS, 22 joints eye-PASS) — its remaining flaws are density + crop nits, not sync.
5. **MV-10 S11b warp risk is CLOSED** (eye-check PASS at assembly; no re-fire owed).
   MV-10's only open item is the mouth-lag volley, which needs a parent order.
6. **MV-9's first master is SUPERSEDED** (SLAM bleed "goty"); the current master is the
   fixed one (md5 7eee36c4…). MV-13 v1 is DELETED. MV-2 v1, MV-5 v1–v3, MV-8 v1/v2,
   MV-11 #1/#2 are never to be re-delivered.

## §4 — New research threads banked (the "find more research" half of the order)

Each thread: seed question in the Slopcannon-loop style. Ordered by how many queued
fixes they unblock.

### R1. CCA audio-visual synchrony — SyncNet's classical core (loop-2 #3)
- **Seed:** now that M6 separates rejected from accepted on *motion*, can a classical
  CCA lag/peak score separate MV-8 v2 from v3 on *sync* — and give every sung take a
  number instead of an eye-read?
- **Unblocks:** MV-8 GAP-2 (mouth detector on warped renders); a take-level sync score
  for volley QC with no GPU and no weights file. Needs the face box (R2) first, or
  prototype against hand-marked mouth boxes.
- **Bar:** 2× separation on the v2/v3 pair to pass (4× to beat M6); per-take lag within
  ±100ms of hand-checked lag on 5 MV-14 takes with visible mouths.

### R2. Viola-Jones face box + MAR gate (loop-2 #5 + loop-1 #3)
- **Seed:** can a classical face box + mouth-region proxy put a mouth-open curve on
  every sung take — and does MAR × vocal RMS separate a singing mouth from a quiet one?
- **Unblocks:** R1's visual feature; the mouth-open-vs-quiet gate; the "is there a face
  at all" check for montage slots. The cascade weights are adopted (like Whisper's),
  the algorithm is slermed.
- **Bar:** face-box IoU ≥ 0.7 vs InsightFace on 20 MV-14 takes; false-positive rate
  < 5% on faceless frames; mouth-region proxy contains the mouth in ≥90% of hand-checked frames.

### R3. Take-head mouth-lag — a generator property, not a warp error
- **Seed:** the takes' visible mouths lag their own generated audio by ~0.5–1.4s at take
  heads (MV-10: 6 onsets; MV-7 otaku cut: the same failure; MV-5 v3's diagnosis: take-audio
  word times lead the visible mouth). Is the lag a fixed property of the generator's
  first ~1s — and can a vehicle that puts the line's first word ≥1.5s into the take
  (pre-roll staging) remove it without re-fires?
- **Unblocks:** Q8 (MV-10 volley) — the volley's vehicles depend on the answer; Q4/Q5/Q10
  (every mouth-timing re-fire). Measure the lag distribution across all KEEP takes with
  visible mouths first; if the lag is ~constant, the vehicle fix is free.
- **Bar:** lag distribution (median, p90) over ≥30 mouth-visible takes; a pre-roll
  vehicle that lands the first mouth event within ±0.25s of the song onset on 4/5 test takes.

### R4. Birdsong syllable splitter — Sound Analysis Pro's classical pipeline (loop-2 #2)
- **Seed:** does spectral-entropy syllable segmentation agree with the snapper's word
  boundaries within ±0.1s on ≥70% of MV-14's words — a second, independent segmentation
  that cross-checks the snapper's early-snap failure mode?
- **Unblocks:** the snapper stay-rule (a second segmentation is the in-span evidence the
  stay rule needs, now that the voicing curve cannot supply it); an entropy feature for
  the "is this a note or noise" QC decision. Next candidate after sprint 8's failure.
- **Bar:** ≥70% boundary agreement ±0.1s; median sung entropy < percussive entropy
  (p < 0.01 on MV-14's 212 words).

### R5. Flow interpolation for warp gaps (1102 report §2)
- **Seed:** can C11 Farneback flow interpolate the 0.5–1s BAD-WORD spans instead of
  cutting them to montage — and does the interpolated span pass the M6 + eye gates?
- **Unblocks:** MV-11's eruption lags (S03/S09/S14/S15 — the chain frame is calm water,
  so the eruption cannot be at frame 0); every future BAD-WORD cut. Needs the timing-
  methods report read in full first (loop-2 honest scope).
- **Bar:** interpolated span M6 within the KEEP range; eye read cannot tell the
  interpolation from a real take at 1× playback.

### R6. MSAF classical structure — Foote + CBM (loop-2 #4)
- **Seed:** can Foote novelty + CBM recover the hand-marked section boundaries of
  MV-14/MV-13/MV-12 within ±0.5s on ≥6/7 — audio-derived fences for the piecewise
  grid and the monotonic walk?
- **Unblocks:** loop-1's #4 (per-section phase needs per-section boundaries); the
  fences the monotonic forward walk enforces. Foote first (~80 lines on c11_mir chroma),
  CBM second (DP reuse).
- **Bar:** ≥6/7 boundaries within ±0.5s on each of MV-14, MV-13, MV-12.

### R7. DTW forced alignment — Sakoe-Chiba over MFCCs (loop-2 #6)
- **Seed:** can Sakoe-Chiba DTW over MFCCs align the known lyric sheet to the song
  within 50ms median vs MFA — the classical forced-aligner the snapper needs as a
  cross-check?
- **Unblocks:** a second, independent word grid for every re-warp in Q3/Q7; the
  monotonic forward walk for repeated choruses (DTW with section fences enforces it
  by construction). The DP is the same code as the snapper's, with a different cost matrix.
- **Bar:** median |offset| vs MFA ≤ 50ms; ≥80% of words within ±100ms; no word placed
  outside its section fence.

### R8. Voice-break / jitter / shimmer — the stall branch (loop-3 seed, post-sprint-8)
- **Seed:** CPP/HNR do not separate sung from instrumental on the dense mix — do
  jitter/shimmer/voice-break measures (the ones CPP replaced in the clinic) separate
  them where CPP failed?
- **Unblocks:** the voicing-gate job, second attempt — if these separate, the snapper
  stay-rule and the unsung flag get their sensor after all. If they do not, the
  boundary job stays with Demucs/MDX-Net and the loop moves on.
- **Bar:** same as sprint 8's bar 2: ≥80% of vocal-activity boundaries within ±0.5s
  (bar held, NOT lowered).

### R9. Wrong-lyric-segment consistency gate G7 (1102 report §5)
- **Seed:** does word-set overlap between take ASR and the planned lyric set catch
  wrong-segment takes (overlap < 0.5 → REJECT) — formalize as QC gate G7?
- **Unblocks:** a formal gate for a failure class currently caught by eye only.
  Classical as stated; never formalized.
- **Bar:** G7 flags every known wrong-segment take in the ledger with zero false
  REJECTs on KEEP takes (homophone hand-check override allowed).

### R10. M6 on masters, not takes — the catalogue-wide halt audit
- **Seed:** the M6 gate is calibrated on takes; does the whole-master M6 + per-segment
  M6 + longest-dup-run audit of every delivered master find halted moments the original
  frame-diff audits missed — and does the v2/v3 4.0× split hold across the catalogue?
- **Unblocks:** Q15 directly. The v2/v3 split was one pair; the catalogue is twelve
  masters. If M6 flags a delivered master, that master gains a queue item with a number.
- **Bar:** per-master M6 + longest-dup-run table; any master with window M6 > 0.10 AND
  run ≥ 0.30s in a sung span gets a named fix item.

### R11. Kinetic width estimator calibration
- **Seed:** MV-13's char_w underestimates glyph widths 6–15% — can a measured per-font
  glyph-width table (from the actual Noto fonts) replace the 0.52×fs estimate, and does
  it predict overflow on every delivered .ass?
- **Unblocks:** the cross-cutting kinetic audit (Q15's kinetic half); every future
  kinetic build. Small tooling sprint, not a research programme.
- **Bar:** predicted width within ±5% of rendered width on 20 sampled lines across
  3 fonts; zero false negatives on the delivered .ass files.

### R12. Essentia valence, classical core — Thayer's 2D model (loop-2 #8)
- **Seed:** does chroma-template mode estimation separate the MV-14 bridge (minor-key,
  low) from the final chorus (major-key, high) by ≥0.3 on a −1..1 scale — a valence
  curve as a second opinion on section boundaries and cut-density planning?
- **Unblocks:** GAP-4 (vibe fit) alongside R1's audio side; cut-density planning
  ("cut density follows measured loudness" needs a curve, and valence is its second axis).
- **Bar:** arousal correlates with measured RMS at r ≥ 0.9 (sanity); valence separates
  bridge from final chorus by ≥0.3, matching the hand-marked section map.

### Also banked (one line each, from loop-02 — no new seed needed here)
- **TransNetV2 classical shell** (loop-2 #7): histogram-difference + frame-similarity +
  NMS to locate the ~0.5s morph point in two-image takes within ±0.2s.
- **Viseme-template lip-reading** (loop-2 #12): speculative; only after R1 + R2 land.
- **wubu_synth meta-tool** (loop-2 #13): survey its templates, generate a sprint's
  scaffolding from them, report whether it saves a sprint's worth of hand-written C.
- **THE VESSEL** (loop-2 blind draw): continuity form idea for replacement packs — the
  song carried in a vessel, handed on / poured out each 10s beat, the cut hiding in the
  pour or the handoff. Test as a still-chain pair before volley use.

---

## §5 — Constraints, open decisions, and what this program does NOT do

- **MV-14 excluded** — still assembling; its lessons (subtitle compositional axis,
  S39 bad-word cut, take-tail fades) are already in the standing rules and need no audit.
- **MV-10's mouth-lag volley needs a parent order** (Q8). The user approved the master
  with the flaw disclosed; firing without an order would re-open a settled delivery.
- **MV-4's licensed-boundary thread is OPEN** (designs/logos/lyrics undecided). All MV-4
  fixes in this queue stay inside the confirmed original-characters-only gate. Nothing
  in this program asks the user to re-state it — the parent owns that conversation.
- **Ear items are parent/user decisions** (MV-2 performed chorus line; MV-5 L12/L15
  confirmation on v4). This program measures (stem ASR) but does not re-cut on an ear
  call it cannot make.
- **429 / daily video budget is a hard stop.** Generation items in the queue fire only
  when the budget is available; the probe/standing-retry authorization covers volleys,
  not this program's fixes — the parent chains each fix's firing.
- **No fix without a named verification gate; no research thread without a seed question.**
  Every queue item above names its gate. Every thread above names its seed and its bar.
- **Delivery surface:** the CDN, per fix, parent-owned. A fixed master ships as a new
  version (v-next) with a new md5 + chat copy ≤50 MB (audio copied); the superseded
  master is never re-delivered and never overwritten.

## Files
- This report: `~/workspace/research_notes/mv-improvement-program-2026-11-12/program.md`
- Sources: `~/workspace/wubutv-network/musicvideo/detection-research/DETECTION_FINDERS.md`,
  `~/workspace/research_notes/slopcannon-improvement-loop/loop-02/report.md`,
  per-MV progress/assembly/ledger files under `~/workspace/wubutv-network/musicvideo/MV-*/`.
