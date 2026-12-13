# MV-30 FIX2 RECUT LEDGER — warp speed-ratio cap (msg 966)

User order (Telegram msg 966, 2026-11-23): "mv30 shots approved,
recutting the shots to reduce mega fast ratio time warping, the
jumping fast and dancing motion sickness from them suddenly going
4x realtime". Fix1 shots/takes/likeness are APPROVED and FINAL.
This pass touches ONLY the warp frame maps inside the sung scenes.
No generation, no new takes, no re-fires. CPU only.

## Method
- Base: masters/mv30_coal-mine-songs_16x9_fix1.mp4 (md5
  58ec875e8c67882387183a851590c783 — verified at pass start).
  NEVER overwritten. Edit record = work/swing/plan_v3_fix1.json
  (38 render entries -> 37 shots, 4676f) — identical to fix1
  (plan.json on disk verified byte-identical plan list to v3).
- Speed ratio definition: local derivative M'(t) of the warp map
  M: take time -> song time (song-seconds per take-second).
  Perceived source playback speed = 1/M'. The cap interval
  [0.50, 2.00] is symmetric under inversion, so capping M' into
  [0.50, 2.00] caps perceived speed into [0.50x, 2.00x] too.
- Capped map construction (per warp): grid 96 steps/s over the
  take span; variables = per-interval derivative c_i in
  [0.50, 2.00]; hard constraint sum(c_i*dt) = song span (span
  endpoints EXACT). Objective (convex QP, FISTA + projection
  onto box-and-sum): fidelity to the original PCHIP derivative
  + weighted penalties on interior word-anchor images (base
  weight 300; hero/chorus spans 1500; spans whose worst anchor
  drift stays >120ms get weight x4 re-solve rounds, ledgered).
  The capped map is the piecewise-linear interpolant of the
  solved table, so its derivative IS c_i on every interval —
  the cap holds everywhere by construction, verified on a
  10x-finer sample before rendering.
- Rendering: work/fix2/render_capped.py — same frame-selection
  rules as the standing renderer (nearest; floor/earlier-frame
  bias on word-onset output frames), source frames reused from
  work/swing/warp/segNNN/src (fix1 extractions, unchanged).
- Non-warp segments (TRIM/COVER) are copied byte-identical from
  the fix1 segment build (work/segments/) — the edit record
  cannot drift. Warp segments re-encoded from capped renders
  into work/segments_fix2/, one concat pass to
  work/swing/joined_fix2.mp4, single encode to
  masters/mv30_coal-mine-songs_16x9_fix2.mp4.

## Step 1 — RATIO AUDIT (original fix1 maps)
(filled by audit_and_build_maps.py — see below)


## STEP A — TAKE-AUDIO ANCHOR AUDIT (msg 968 steer, done FIRST)

Every WARP span's anchor pairs were re-derived from the take's OWN
performed ASR word times (fix1 campaign ASR, chiefly
work/fix/qc/asr_merged_959.json — faster-whisper large-v3-turbo
word timestamps) and cross-checked against the stored fix1 warp
maps and an independent difflib re-pairing (anchor_audit.py;
full data: anchor_audit.json).

- spans checked: 28 — ALL status CLEAN
- anchor pairs verified against the takes' own ASR starts: 310,
  unverified: 0, anchors moved: 0 (every plan take_word matches
  its take's ASR start within 0.06s)
- NO anchor in the fix1 build was derived from song-side/assumed
  timings alone; the plan's take_words ARE the takes' performed
  timings. Nothing to recompute; the maps below are built on the
  audited anchors as-is.
- S22 note: its 7 pairs are all ASR-verified; the fix ledger's
  'positional placement' referred to pairing assignment across the
  take's two calls, not invented times.
- S05 note: only line 1's 5 words exist in the pairing — the take's
  ASR heard crowd noise over line 2, so line-2 words are carried
  by the map, never anchored (same as fix1).

## STEP 1 — RATIO AUDIT (fix1 maps)

Ratio = M'(t) = song-seconds per take-second (map derivative).
Perceived source speed = 1/M'. The [0.50, 2.00] cap is
inversion-symmetric, so capping M' caps perceived speed too.
fix1 extremes on disk (work/swing/warp_report_summary.json):
s02 M' [0.352, 2.431], s04 [0.072, 2.934] (COMPLETION.json
reading [0.046, 2.539]), s05 [0.088, 1.951], s16 [0.187, 7.502],
s19 min 0.000 (flat spot = perceived infinite fast-jump).

| seg | scene | fix1 M' min | fix1 M' max | worst perceived speed |
|---|---|---|---|---|
| 001 | S02 | -0.000 | 2.449 | inf (flat spot) |
| 003 | S03 | 0.163 | 2.716 | 6.14x |
| 004 | S04 | 0.046 | 2.539 | 21.86x |
| 005 | S05 | 0.231 | 1.454 | 4.34x |
| 007 | S06 | 0.329 | 1.433 | 3.04x |
| 008 | S07 | 0.409 | 1.997 | 2.45x |
| 010 | S08 | 0.206 | 2.356 | 4.86x |
| 012 | S09 | 0.059 | 1.837 | 16.95x |
| 013 | S10 | 0.574 | 3.652 | 3.65x |
| 014 | S10 | 0.001 | 1.550 | 714.00x |
| 015 | S11 | 0.310 | 1.467 | 3.23x |
| 016 | S12 | 0.210 | 1.850 | 4.75x |
| 017 | S13 | 0.212 | 2.217 | 4.71x |
| 018 | S14 | 0.166 | 1.495 | 6.03x |
| 019 | S15 | 0.293 | 1.249 | 3.41x |
| 020 | S16 | 0.456 | 1.800 | 2.19x |
| 021 | S17 | 0.123 | 1.648 | 8.15x |
| 022 | S18 | 0.000 | 2.184 | inf (flat spot) |
| 023 | S19 | 0.000 | 3.278 | inf (flat spot) |
| 024 | S20 | 0.122 | 2.139 | 8.17x |
| 025 | S21 | 0.062 | 2.730 | 16.02x |
| 026 | S22 | 0.305 | 4.099 | 4.10x |
| 027 | S23 | 0.000 | 1.469 | inf (flat spot) |
| 028 | S24 | 0.106 | 4.663 | 9.42x |
| 029 | S25 | 0.295 | 2.973 | 3.39x |
| 032 | S26 | 0.000 | 2.806 | inf (flat spot) |
| 033 | S26 | 0.243 | 1.868 | 4.11x |
| 036 | S26 | 0.000 | 5.066 | inf (flat spot) |

## STEPS 2+3 — CAPPED REBUILD + SYNC COST (chunk before warp)

Method per span: (1) chunk map = piecewise-linear through the
audited anchors (full temporal resolution, zero smoothing);
(2) chunk-internal cut-point moves of the take-side span edges
inside the take's handles where a head/tail chunk was out of
cap (song-side edit points never move); (3) only if interior
chunks remain out of cap, a capped QP warp (96 steps/s,
derivative follows the chunk map, anchors at escalating weight,
all other words at soft weight 25; seg022 S18 carried words at
400). Final derivative verified inside [0.500, 2.000] on a
20001-point sample for every span (asserted in build_maps2.py).

FEASIBILITY WALL (why some drifts are large): 22 of 28 spans
contain at least one inter-anchor chunk whose performed ratio
lies outside [0.50, 2.00] — the take genuinely rushes or holds
beyond what a capped warp can express between its neighbours.
Raising anchor weight x64 changed worst anchor drift by <2ms on
every walled span (measured, qp_rounds in map_summary.json),
proving the residual drift is geometric, not a solver failure:
the capped map is the smoothest endpoint-exact compromise, and
the drift is the disclosed price of killing the speed jumps.

| seg | scene | method | cut moves (take-side) | new ratio range | worst word drift |
|---|---|---|---|---|---|
| 001 | S02 | chunk-slip | t1 9.22->9.10 | [0.500, 1.954] | are +3ms |
| 003 | S03 | capped warp | — | [0.500, 1.892] | Get +329ms |
| 004 | S04 | capped warp | — | [0.500, 1.525] | Get -690ms |
| 005 | S05 | capped warp | — | [0.500, 1.285] | all +137ms |
| 007 | S06 | capped warp | — | [0.500, 1.190] | Judges +36ms |
| 008 | S07 | chunk (already in cap) | — | [0.537, 1.688] | the -54ms |
| 010 | S08 | capped warp | — | [0.500, 1.378] | Coal -290ms |
| 012 | S09 | capped warp | — | [0.500, 1.077] | get -560ms |
| 013 | S10 | capped warp | — | [0.868, 2.000] | ain't -320ms |
| 014 | S10 | chunk-slip | t0 2.48->3.52 | [0.500, 1.435] | in +1ms |
| 015 | S11 | capped warp | — | [0.500, 1.239] | blow -72ms |
| 016 | S12 | both | t1 9.19->9.16 | [0.500, 1.587] | told -98ms |
| 017 | S13 | capped warp | — | [0.500, 1.889] | too -198ms |
| 018 | S14 | capped warp | — | [0.500, 1.179] | Coal +583ms |
| 019 | S15 | capped warp | — | [0.500, 1.112] | your +167ms |
| 020 | S16 | chunk (already in cap) | — | [0.548, 1.632] | mine -20ms |
| 021 | S17 | capped warp | — | [0.500, 1.478] | Blow +377ms |
| 022 | S18 | capped warp | — | [0.500, 1.895] | Smooth -420ms |
| 023 | S19 | both | t1 9.48->8.90 | [0.500, 2.000] | off +326ms |
| 024 | S20 | capped warp | — | [0.500, 1.861] | machine +236ms |
| 025 | S21 | capped warp | — | [0.500, 2.000] | Blow -529ms |
| 026 | S22 | capped warp | — | [0.500, 2.000] | are +400ms |
| 027 | S23 | both | t0 0.80->1.26 | [0.500, 1.295] | get -273ms |
| 028 | S24 | capped warp | — | [0.500, 2.000] | in +190ms |
| 029 | S25 | both | t1 6.41->6.45 | [0.500, 1.969] | off, +26ms |
| 032 | S26 | chunk-slip | t0 1.90->1.83 | [0.730, 2.000] | Smooth +140ms |
| 033 | S26 | both | t1 5.46->4.18 | [0.500, 1.130] | are -172ms |
| 036 | S26 | chunk-slip | t0 5.20->7.22; t1 7.93->8.48 | [0.500, 2.000] | Smooth +3ms |

Method tally: capped warp x17, both (slip + capped warp) x5,
chunk-slip x4, chunk already-in-cap x2.
Cut moves (all inside the takes' handles; song-side edit points
never moved): seg001 S02 t1 9.22->9.10 (tail chunk was 0.462);
seg014 S10 t0 2.48->3.52 (head chunk 0.245 — leaves a 1.04s
unused gap after seg013's span of the same take, no overlap);
seg016 S12 t1 9.19->9.16 (0.473); seg023 S19 t1 9.48->8.90
(0.384); seg027 S23 t0 0.80->1.26 (0.244); seg029 S25 t1
6.41->6.45 (2.119, above cap); seg032 S26 t0 1.90->1.83 (2.438);
seg033 S26 t1 5.46->4.18 (0.265); seg036 S26 t0 5.20->7.22
(head chunk 0.019 — the take's first anchor word starts late)
and t1 7.93->8.48 (3.746).

### Every word drift > 120ms (disclosed, per msg 966 law)

- seg003 S03 (mv30_s03_fix4): the -201ms, coal -231ms, mine -281ms, Get +329ms, your +209ms, booty +169ms
- seg004 S04 (mv30_s04_fix1): itself -180ms, Get -690ms, your +340ms, booty +230ms, In +200ms
- seg005 S05 (mv30_s05_fix1): all +137ms
- seg010 S08 (mv30_s08_fix1): Coal -290ms, mines +180ms
- seg012 S09 (mv30_s09_fix1): get -560ms, your +250ms, booty +220ms
- seg013 S10 (mv30_s10_fix2): ain't -320ms
- seg017 S13 (mv30_s13_t1): too -198ms, want +162ms
- seg018 S14 (mv30_s14_fix2): are -227ms, calling -407ms, Coal +583ms
- seg019 S15 (mv30_s15_fix3): mine -123ms, your +167ms
- seg021 S17 (mv30_s17_fix2): all -293ms, Blow +377ms
- seg022 S18 (mv30_s18_fix1): Smooth +364ms, all +134ms, Smooth -420ms
- seg023 S19 (mv30_s19_t1): off +326ms, Smooth -174ms, off -154ms
- seg024 S20 (mv30_s20_fix1): The -184ms, machine +236ms
- seg025 S21 (mv30_s21_fix2): Blow -529ms, it +251ms, smooth +201ms, off +171ms
- seg026 S22 (mv30_s22_fix1): are +400ms, Coal -260ms, mines -140ms
- seg027 S23 (mv30_s23_fix1): mine, -139ms, get -273ms, your +207ms
- seg028 S24 (mv30_s24_fix1): your +122ms, in +190ms
- seg032 S26 (mv30_s26_fix4): Smooth +140ms
- seg033 S26 (mv30_s26_fix2): are -172ms

Hero/chorus spans (booty/wooty lines): seg003 S03 worst +329ms
('Get'), seg004 S04 worst -690ms ('Get'), seg012 S09 worst
-560ms ('get'), seg027 S23 worst -273ms ('get') — all four sit
on feasibility walls (interior chunks at 0.12-0.45); anchor
redistribution was attempted via 4 escalating QP rounds per
span and the wall held. These drifts are the accepted,
disclosed cost of the cap on those spans.

CAPPED-WITH-RESIDUAL spans: NONE — every span's endpoints are
exact and every final derivative is inside [0.500, 2.000].
The residuals live in word drift (above), not in ratio.

Tooling notes: the first solver (audit_and_build_maps.py,
PCHIP-base QP with nested bisection projection) was far too
slow and was killed with no output; replaced by build_maps2.py
(chunk-first + optimized QP). A service restart killed the
first build_maps2 run after seg001; per-warp rec files make
the build resumable (19 stale OLD-format maps from the killed
first solver were detected by format check and deleted). v1
maps (anchors-only penalties) were superseded by v2 (all-word
soft penalties) — comparison in map_summary_v1_pchipanchors.json
/ map_summary_v2.json; only seg022 changed materially, and it
was re-solved once more at carried-weight 400 (final).

## PACING RE-VERIFY (pre-encode, from the fix2 segment record)

Edit record identical to fix1 (same plan, same 38 entries, TRIM/COVER
segments byte-identical copies, WARP segments same frame counts —
build verified 38/38 segments, 0 frame mismatches). Recomputed from
the plan/segment record with the S10 pair merged into one shot:
- shots: 37; median 6.21s; mean 5.27s
- sub-1s shots: 2 (S08 COVER 0.50s + S09 COVER 0.50s — the named
  lead-ins, same as fix1); sub-0.5s: 0
- densest 30s window: 9 shots
- PACING LAW: PASS, identical to fix1 (expected — nothing editorial
  moved; only intra-span time distribution changed)

## ASSEMBLY

Concat (single pass, -c copy, concat_list_fix2.txt over
work/segments_fix2/) -> work/swing/joined_fix2.mp4, ffprobe-verified
BEFORE encode: 4676 frames, 194.832s, 1280x720, 24fps. fix1's
joined.mp4 untouched; ONE assembly pass owned joined_fix2.mp4.

## ENCODE + QC COMPLETE (2026-11-23)

- Segments: 38/38 built in work/segments_fix2/, 0 frame mismatches
  (TRIM/COVER byte-identical to fix1; WARP re-rendered from capped
  maps; seg029 src re-extracted because its tail cut move extended
  t1 past the fix1 extraction — handled by the builder).
- ONE concat pass -> work/swing/joined_fix2.mp4 (verified 4676f /
  194.832s before encode). Single uninterrupted encode pass
  (encode_master_fix2.sh, identical finishing chain to fix1).
- MASTER: masters/mv30_coal-mine-songs_16x9_fix2.mp4
  md5 da9ae923dd664f798a00a86060b1b792, 122,074,199 bytes,
  1280x720 24fps 4676f 194.833s, h264 CRF18 + AAC 192k + mov_text,
  burned-in karaoke + gold ~ WuBu ~ bug.
- CRF-18 proof: CRF-23 twin work/swing/master_crf23_fix2.mp4
  66,926,574 bytes -> ratio 1.82x.
- CHAT COPY: masters/mv30_coal-mine-songs_16x9_fix2_50mb.mp4
  md5 b35c8a4b58788633d3966db80e297760, 40,010,772 bytes (<= 50MB).
- Base fix1 master untouched (md5 re-verified
  58ec875e8c67882387183a851590c783).
- QC: freezedetect 0 freezes >= 2s; spot frames at the worst fix1
  spans (S02 12.0s, S04 28.5s, S16 108.0s, S17 band 112.5s, S19
  129.0s) all PASS — work/fix2/qc/spot_*.png.
- NO delivered flag written — parent delivers.
- work/fix2/COMPLETION.json holds the full machine-readable record.
