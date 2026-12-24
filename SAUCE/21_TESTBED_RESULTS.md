# Testbed results — every old MV measured (2026-12-24)

Method: tools/c11/testbed.py. One take per project (s01 preferred,
else first verified take) vs smallest verified master from HF
(projects/*/MANIFEST.md), audio stream-extracted, take_sync
--envelope (s01: --song-start 0; else --find-start). Fixable rows
retimed through syl_warp anchors and re-measured closed-loop
(anchors from the same windows: proves warp machinery, not
independent sync). No generation, no media committed.

## Summary
- Projects: 36; measured 33; NO-MEDIA 3 (MV-1, MV-37, MV-38: no verified master+take pair)
- Verdicts: GROWING DRIFT 21, FIXED OFFSET 11, NO-MEDIA 3, IN SYNC 1
- Confidence high 8, low 25
- Median |lag| 632 ms, median |drift| 168 ms across measured takes
- Retimed 15; after: IN SYNC 3, |lag|<=80 ms 7
- Reading: s01 takes rarely start aligned to master 0 (intro/vocal
  entry offset dominates, median |lag| ~0.6 s); envelope correlation
  on periodic music aliases by one beat, so low-confidence rows are
  measurements to verify, not truth. Only MV-9 read IN SYNC raw.

## What these numbers replace, and what they do not establish
This sweep is now the measured basis for the sync numbers in
SAUCE/17; earlier proposed/assumed sync thresholds and the early
350 ms-cluster readings quoted in SAUCE/20's first draft are
superseded by the table below (final method: global-lag window
restriction, RANSAC line continuity, Theil-Sen drift).

- The verdict line itself was NOT measured here. IN SYNC =
  |lag| <= 80 ms and |drift| <= 80 ms, trusted window at
  correlation >= 0.35, is inherited from the Slop Cannon kit's
  take-sound-sync (healthy take reads 0 or about +21 ms there).
  This sweep shows old raw takes almost never met it — 3 of 33
  had |lag| <= 80 ms, 12 of 33 |drift| <= 80 ms, 1 of 33 both —
  but it does not show 80 ms is where a viewer stops noticing.
  Status: INHERITED-UNVALIDATED working line, kept for verdicts
  and reporting until known-placement takes are judged by eye/ear.
- Median |lag| 632 ms is a placement statistic, not a lipsync
  error and not a target: s01 takes were compared against master
  0 without their intro/vocal-entry offset removed. Median
  |drift| 168 ms is the cleaner sync signal. Anyone quoting
  "632 ms" as how late our mouths are is misreading the sweep.
- Confidence split, computed from the table: high 8 (median
  |lag| 963 ms, |drift| 145 ms), low 25 (median |lag| 460 ms,
  |drift| 193 ms). Confidence tracks alias ambiguity, not take
  quality — high-confidence takes are not better synced, just
  better measured. Low-confidence lag may be off by one beat.
- Retime, computed from the table: 15 retimed, 17
  NOT-FIXABLE-AMBIGUOUS left alone (of 32 measured not IN SYNC).
  After retime median |lag| 299 ms, median |drift| 94 ms;
  IN SYNC 3 of 15, |lag| <= 80 ms 7 of 15. High-confidence
  retimes: 6, only 1 IN SYNC after (MV-32). Several retimes
  worsened or flipped sign (MV-31 +1160 -> -1582 ms, MV-16
  -933 -> -1512 ms, MV-21 +460 -> -684 ms) — beat alias baked
  into anchors. A worse after-number means revert, not re-warp.
- Circularity stands: retime anchors came from the same windows
  used to re-measure, so after-numbers prove warp machinery, not
  independent sync. The synthetic closed-loop proof in SAUCE/20
  (+9.7/-21 ms undoing a known 125% warp) has the same limit.
  Independent verification is mouth-openness anchors or eye/ear.
- Not measured by this sweep, still UNKNOWN in SAUCE/17:
  mouth-openness threshold, likeness similarity, word-accuracy
  pass line, formal LUFS target, and any perceptual sync
  threshold. Envelope sync numbers must not stand in for them.
- Sample limits: one take per project (s01 preferred), smallest
  verified master, regenerated singing timbre vs song. Numbers
  describe that sample; a take with known song-start, or action
  takes, or a different generator may read differently. Re-run
  the sweep rather than extrapolating.

## Per-project table

| project | take | win | start s | find corr | global lag/corr | lag ms | drift ms | verdict | conf | after lag/drift |
|---|---|---|---|---|---|---|---|---|---|---|
| MV-1_ON_FILE | - | -/- | - | - | -/- | - | - | NO-MEDIA | - | - |
| MV-2_toll-roads-are-dumb | mv2_s01_t1.mp4 | 14/37 | 0.0 | 0.0 | +780/0.276 | +800 | -73 | FIXED OFFSET | high | -23/+156 GROWING DRIFT |
| MV-3_i-am-your-dad | mv3_s01_t1.mp4 | 5/33 | 0.0 | 0.0 | +0/-0.017 | -1472 | +218 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-4_this-time-its-real | media-generation-mv4-s01-t1-0-0... | 9/37 | 0.0 | 0.0 | +1120/0.111 | +1156 | -317 | GROWING DRIFT | low | +654/+203 GROWING DRIFT |
| MV-5_easy-now-easy-now | media-generation-mv5-s06-t2-0-5... | 15/17 | 83.19 | 0.464 | +0/0.464 | -87 | -303 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-6_sell-the-lemons | mv6_s01_t1.mp4 | 4/37 | 0.0 | 0.0 | +0/0.009 | +632 | -1 | FIXED OFFSET | low | NOT-FIXABLE-AMBIGUOUS |
| MV-7_the-nobody-man | media-generation-mv7-s01-t1-0-5... | 9/37 | 0.0 | 0.0 | +0/0.109 | +22 | +240 | GROWING DRIFT | low | +22/+353 GROWING DRIFT |
| MV-8_wipe-and-its-still-there | D-A.mp4 | 9/37 | 0.02 | 0.493 | +0/0.493 | +138 | -412 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-9_gotta-hold-it | media-generation-mv9-s01a-t1-0-... | 19/37 | 125.81 | 0.406 | +0/0.406 | -74 | +51 | IN SYNC | low | - |
| MV-10_aging-tropes | media-generation-mv10-s02-t2-0-... | 12/37 | 110.78 | 0.38 | +0/0.38 | +128 | +259 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-11_water-hit-my-balls | media-generation-mv11-r2-s01-t1... | 5/37 | 0.0 | 0.0 | +0/-0.206 | -996 | +1 | FIXED OFFSET | low | -1205/+18 FIXED OFFSET |
| MV-12_micro-soft-lost-the-bet | media-generation-mv12-s01-t1-0-... | 6/17 | 0.0 | 0.0 | +740/0.218 | +742 | +154 | GROWING DRIFT | low | +305/+274 GROWING DRIFT |
| MV-13_movin-on-newton | media-generation-mv13-s01-t1-0-... | 9/17 | 0.0 | 0.0 | +140/0.317 | +302 | -168 | GROWING DRIFT | high | -299/-53 FIXED OFFSET |
| MV-14_clip-it | media-generation-mv14-s01-t1-0-... | 5/37 | 0.0 | 0.0 | +0/-0.269 | +785 | -17 | FIXED OFFSET | low | +26/-100 GROWING DRIFT |
| MV-15_unread-dms | mv15_s01_t1.mp4 | 11/37 | 0.0 | 0.0 | +350/0.264 | +446 | +114 | GROWING DRIFT | high | -347/+65 FIXED OFFSET |
| MV-16_wrong-for-years | mv16_s01_t1.mp4 | 5/37 | 0.0 | 0.0 | +0/0.051 | -933 | +310 | GROWING DRIFT | low | -1512/-64 FIXED OFFSET |
| MV-17_fridge-light-mystery | mv17_s01_t1.mp4 | 3/37 | 0.0 | 0.0 | +0/0.088 | +552 | +73 | FIXED OFFSET | low | NOT-FIXABLE-AMBIGUOUS |
| MV-18_whats-a-sigma-mom | media-generation-mv18-s14i-t1-0... | 9/17 | 14.08 | 0.303 | +0/0.303 | -112 | +205 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-19_confused-npc | mv19_s01_t1.mp4 | 5/17 | 0.0 | 0.0 | +580/0.277 | +361 | +62 | FIXED OFFSET | low | -10/+0 IN SYNC |
| MV-20_laundry-life | mv20_s01_t1.mp4 | 3/17 | 0.0 | 0.0 | +20/0.138 | +165 | -15 | FIXED OFFSET | low | NOT-FIXABLE-AMBIGUOUS |
| MV-21_wowie-pants-that-fit | mv21_s01_t1.mp4 | 8/37 | 0.0 | 0.0 | +220/0.409 | +460 | +0 | FIXED OFFSET | low | -684/-94 GROWING DRIFT |
| MV-22_i-love-spaghetti | mv22_s01_t1.mp4 | 17/37 | 0.0 | 0.0 | +1590/0.253 | +1385 | +25 | FIXED OFFSET | low | NOT-FIXABLE-AMBIGUOUS |
| MV-23_call-me-ranch | mv23_s01_t1.mp4 | 9/37 | 0.0 | 0.0 | +960/0.153 | +1009 | -482 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-24_the-jelqer | mv24_s01_t1.mp4 | 10/37 | 0.0 | 0.0 | +1320/0.197 | +1243 | +122 | GROWING DRIFT | high | NOT-FIXABLE-AMBIGUOUS |
| MV-25_turkeys-not-the-only-one | mv25_s01_t1.mp4 | 4/37 | 0.0 | 0.0 | +0/0.031 | -45 | -382 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-26_gotta-poop | mv26_s01_t1.mp4 | 6/37 | 0.0 | 0.0 | +0/-0.076 | +633 | +470 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-27_wubu | mv27_s01_t1.mp4 | 15/37 | 0.0 | 0.0 | +1240/0.135 | +1293 | -261 | GROWING DRIFT | high | NOT-FIXABLE-AMBIGUOUS |
| MV-28_pull-me-into-your-orbit | mv28_s01_t1.mp4 | 7/37 | 0.0 | 0.0 | +100/0.193 | +104 | +84 | GROWING DRIFT | low | -20/-20 IN SYNC |
| MV-29_dario-belongs-in-the-rubber-room | lab_dario_a1_denamed_t1.mp4 | 12/37 | 166.13 | 0.345 | +0/0.345 | -120 | +425 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-30_coal-mine | mv30_s01_t1.mp4 | 10/37 | 0.0 | 0.0 | +880/0.166 | +1036 | +42 | FIXED OFFSET | high | -4/-110 GROWING DRIFT |
| MV-31_gta6-happened | mv31_s01_t1.mp4 | 13/37 | 0.0 | 0.0 | +1190/0.274 | +1160 | -190 | GROWING DRIFT | high | -1582/-102 GROWING DRIFT |
| MV-32_fries-in-the-bag | media-generation-mv32-s01-fix1-... | 10/37 | 0.0 | 0.0 | +900/0.129 | +889 | -217 | GROWING DRIFT | high | +55/-68 IN SYNC |
| MV-33_glue-your-shit-smooth-on | media-generation-mv33-s06-t2-0-... | 21/37 | 11.83 | 0.331 | +0/0.331 | +89 | +193 | GROWING DRIFT | low | NOT-FIXABLE-AMBIGUOUS |
| MV-34_jensens-back | media-generation-mv34-s01-t2-de... | 9/37 | 0.0 | 0.0 | +1600/0.135 | +1394 | +1 | FIXED OFFSET | low | NOT-FIXABLE-AMBIGUOUS |
| MV-37_jingle-balls | - | -/- | - | - | -/- | - | - | NO-MEDIA | - | - |
| MV-38_glue-smooth-on | - | -/- | - | - | -/- | - | - | NO-MEDIA | - | - |

## Code issues found by the sweep and fixed
- 44.1/22.05 kHz integer decimation skewed every lag ~10%+: exact
  fractional-box resampling to 8 kHz (synthetic -320 ms now exact).
- Unknown take position unmeasurable: --find-start envelope scan,
  second-peak ambiguity, LOW CONFIDENCE under corr 0.5.
- 1 s windows alias by one beat: whole-take global envelope lag
  restricts window search to +/-250 ms; RANSAC line continuity
  (100 ms inliers, slope cap 80 ms/s) replaces 350 ms cluster;
  Theil-Sen robust drift replaces thirds medians.
- --json printed window lines before JSON: pure JSON + confidence.
- Anchors covered only inlier tail: full-span endpoints at median lag.
- Parallel master downloads filled 512 MB /tmp (5 fetch fails):
  stream-extract audio with ffmpeg, never store the master.
- Negative global correlation reported as a lag: now no-peak = 0.

## Known limits
- Envelope correlation cannot fully disambiguate beat-periodic music;
  low-confidence lags may be off by one beat. Mouth-openness anchors
  (syl_warp --dtw) remain the independent check. Per-syllable anchor
  workflow from lyrics: SAUCE/20. Threshold status and confidence
  rules for quoting these numbers: SAUCE/17.
- find-start corr 0.30-0.49 on non-s01 takes: location is a proposal.
- MV-37 master lives under deliveries/ with no take in manifest sample;
  MV-1/MV-38 have no verified HF master+take pair. NO-MEDIA means
  unmeasured, not zero lag and not a pass.
