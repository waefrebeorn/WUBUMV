# MV-30 callbacks under user decree msg 932 (Telegram 2026-11-22T21:28:57Z, STANDING for MV-30/31/32)

Cross-MV montage/fast-cut callback reuse: known-good prompts as bases +
montage-reusing footage across MV-30/31/32 IF words and context match.
HARD LIMITS: each clip reused AT MOST ONCE, never within 30 seconds
visually of its other appearance. Scoped to montage/fast-cut callback
coverage only — a reused clip is coverage, not a primary KEEP take;
distinct-events/motif rules still govern primary scenes.

## Reuses applied in this assembly (3)

### 1. MV-31 S02 "The Holler Down" → MV-30 S14, L25
- Source: `MV-31_gta6-happened/takes/mv31_s02_t1.mp4`, take span 0.0–2.7 s
  (md5 `cba86f721cf1fb4acbe55d9fb3b6a99d`), target MV-30 song span
  92.3–95.01 s (65 f, seg_026).
- Words match: MV-31 S02 sings "Coal mines are calling" (G7 PASS overlap
  1.0, ASR all 4 words in order, sung 0.0–1.84 s) = MV-30 L25 verbatim.
  The 0.86 s tail is the take's echo-listen grin — reads as call + echo.
- Context match: same Singer (Theo Von, same conformance), same coal-mine
  tunnel world, lantern at shoulder, MCU holler facing camera.
- Limits: reused ONCE in MV-30 (this span only); primary take in MV-31
  S02 (different video — no within-video second appearance).

### 2. MV-31 S12 "The Cart Ride" → MV-30 S10, L17
- Source: `MV-31_gta6-happened/takes/mv31_s12_t1.mp4`, take span 0.0–3.17 s
  (md5 `867a475504c18a24f625244427b1e84c`), target MV-30 song span
  65.2–68.37 s (76 f, seg_019). Take line 1 ends 3.24 s; the trim cuts
  the last 0.07 s (2 f) of "itself" — mouth essentially closed, negligible.
- Words match: MV-31 S12 line 1 "This coal ain't gonna mine itself"
  (G7 PASS overlap 1.0, ASR verbatim 0.0–3.24 s) = MV-30 L17 verbatim.
- Context match: same Singer, coal face, seated cart ride in profile,
  pickaxe raised, cart rolling — same world, dynamic callback cut.
- Limits: reused ONCE in MV-30 (this span only); primary take in MV-31
  S12 (different video).

### 3. MV-31 S25 "The Long Walk Back" → MV-30 S26, L57 (outro call)
- Source: `MV-31_gta6-happened/takes/mv31_s25_t1.mp4`, take span 1.8–4.88 s
  (md5 `ef50871abe59b04179bac9f352d8f76c`), target MV-30 song span
  182.43–185.52 s (74 f, seg_046). Replaces the STB_S02_VETERAN still
  that was timed to the call line — the call is now sung on camera by
  the Singer instead of carried by a still.
- Words match: MV-31 S25 sings "Coal mines are calling" (G7 PASS overlap
  1.0, ASR verbatim 1.8–4.88 s) = MV-30 L57 verbatim.
- Context match: same Singer walking away down the tunnel singing the
  call over his shoulder, shrinking into lantern depth — MV-30 S26's
  outro function, same world. Take defects avoided: duplicate second
  figure at 0.5 s is BEFORE the trim start (1.8 s); frozen black tail
  after 8.58 s is PAST the trim end (4.88 s).
- Limits: reused ONCE in MV-30 (this span only); primary take in MV-31
  S25 (MV-31's own outro, different video).

## Evaluated, not used
- MV-31 S03 / S08: "She left me over GTA 6" — GTA6-specific, no MV-30
  line matches. S08's L14 "Nigga it's over" is performed-but-unverified.
- MV-31 S09: "Unacceptable" / "Get in that hole" / "Fries in the bag" —
  no MV-30 cover slot needs these words (MV-30's "Unacceptable" is S19,
  already a KEEP).
- MV-31 S07 / S15 / S20: "Blow your shit smoove off" — matches MV-30
  L7/L8/L19/L20/L31/L32/L53/L54, but every slot needing those lines is
  already a KEEP warp (S05/S11/S17/S25) or needs a different first line
  (S21 needs "Get back in the hole"). No cover slot needed a smoov-off
  callback.
- MV-31 S10: "She left me over GTA 6" + call — first line has no MV-30
  match; its call duplicates S02's, already spent on S14.
- MV-31 S17: L41–L42 "Get your bootyhole" / "mine itself" would match
  S15's L29/L30, but its per-take ASR/G7 record was not verified in this
  pass — no reuse without verified words. Left for a later pass if needed.
- MV-31 S01: wordless crayon plate — no words to match.
- MV-32 "Fries In The Bag": intake/plan only, no footage exists yet —
  no MV-32 callbacks were possible in this assembly.

## Compliance summary
- Clips reused in MV-30: 3 (mv31_s02_t1, mv31_s12_t1, mv31_s25_t1).
- Each reused exactly ONCE; no clip appears twice in MV-30, so the
  30-second rule is satisfied trivially (single appearance each).
- All three are coverage inside cover scenes (S10/S14/S26 have no primary
  KEEP take by design); no primary scene's KEEP take was replaced.
- No new volleys were fired for this (directive: do NOT fire new volleys).
- Audio from all three takes is dropped at assembly regardless; master
  audio is the Suno track.
