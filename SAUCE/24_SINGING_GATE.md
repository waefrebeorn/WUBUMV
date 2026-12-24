# Singing gate — complaint, gaps, fix (2026-12-24)

User verdict on retimed MV-32/MV-14 clips: not lip-synced, not
singing portions, intros, random talking. Regression. Correct.

## Gaps logged from the complaint
1. Testbed measured s01 takes vs master 0; intro/vocal-entry offset
   dominated, retime "fix" was placement noise, not lipsync.
2. Envelope correlation cannot tell singing from intro/talking/
   cover. No singing-section detection existed.
3. --find-start aliases by beats; delivery placement must come from
   scene plan/cutlist song spans, never find-start guessing.
4. No frame QC before delivery. Contact sheet would have caught it.
5. Anchor column order trap: take_sync --anchors-out =
   take_s,song_rel_s; syl_warp anchors = take_s,song_s. Swapping
   silently freezes video (mapped unique frames = 1). Render QC
   must assert unique mapped frames > 50% of output.
6. Anchors past slot end / non-increasing endpoints (take 10s,
   slot ~6s) must be trimmed/deduped, not warped raw.
7. 10s intro clips are not evidence. Deliver longer singing reels.

## Fix
tools/c11/singing_gate.py: slots only where plan kind=lips/SINGING/
SINGER with a known song span — scene 1 included when so marked
(hook scene sings; excluding it by number let it ship ungated),
intro/cover/motion/insert excluded by kind, not by number; take vocal_frac>=0.70, mouth_motion
>=3.0 (singing measured 5.5-15.8); contact sheet of final viewed.

Research (Keenable): singing voice activity detection is its own
task (NanoPitch VAD+pitch; vocal activity detection in polyphonic
music, Mauch/Goto ISMIR2011; Humphrey et al. SPM2019); lip-sync
offset evaluation standard is SyncNet-style mouth/audio agreement
(Chung & Zisserman 2016), envelope-only is insufficient evidence.

## Delivered singing reels (retimed per-anchor, master audio)
- MV-24 s07+s11+s12 (63.52-69.52, 82.54-88.72, 88.72-96.04):
  16.6s. Before lag/drift ms: s07 -544/-132, s11 +930/+218,
  s12 +1307/-435. Mouth 5.53/6.79/6.83, vocal 0.82/0.99/0.84.
- MV-15 s04+s08+s11 (18.48-25.04, 44.80-50.44, 63.12-69.54):
  17.2s. Before: s04 +650/+567, s08 +223/+373, s11 -953/-468.
  Mouth 12.14/15.78/6.81, vocal 0.91/0.99/0.81.
Contact sheets viewed: character singing to camera throughout,
mouth open and varying. Audio jumps between non-contiguous song
sections at segment joins (reel, not continuous song span).
After-numbers are anchor-circular; user eye/ear is the verdict.
