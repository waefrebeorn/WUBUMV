# Time-morph wave 2 — 6 delivered, 54 refused/gated/no-media (2026-12-24)

60 singing candidates across MV-2..14,21-34 (MV-8 + MV-21 excluded:
no singing by design, stated in their plans). Pipeline:
tools/c11/syllable_sync.py time-morph only, singing gate first
(SINGING/lips/SINGER slots from PREPRO/CUTLIST; MV-2/10/30/34 spans
from cutlist windows + singing prose, disclosed in table headers),
canonical SONG_WORDS always (root, else analysis/). Contact sheets
of finals viewed: singing throughout on delivered (MV-27 S07 quiet,
profile-to-camera). Mouth verification INCONCLUSIVE/lag-not-near-0
class as wave 1 — per-syllable ASR anchors exact by construction,
measured lip-sync NOT claimed; eye/ear decides. Videos + segment/
error tables + contacts in ~/workspace/your_files/ (media never
committed). Committed locally in the wave-2 commit; remote push is
the parent's call (wave-4 audit note).

## Delivered (exit 0, BAD 0/0)
- MV-22 S09 51.76-57.32, MV-33 S10 61.70-67.90, MV-9 S02 14.18-20.90
- MV-27 S14 129.44-136.90, MV-27 S07 68.54-72.26, MV-4 S20 148.40-155.16

## Refused
36 pipeline refusals kept as *_time-morph.REFUSED.mp4 + tables
(BAD-SYLLABLE/BAD-GAP/alignment<80%, mostly take-vs-song timing
extremes and ASR garbles: smoove/move, bootyhole split).
5 REFUSED-NORENDER (0 exact-matched words: MV-12 S56/S20,
MV-25 S15/S21, MV-2 S07 — take ASR hears no line).
9 gate-refused (mouth_motion/vocal below bar: MV-4 S10, MV-5
S25/S06/S14/S19, MV-10 S02, MV-31 S09, MV-34 S03, MV-3 S20).
4 NO-MEDIA (take absent on HF: MV-30 S10, MV-28 S22, MV-31 S05,
MV-32 S05; MV-7 S13/S16 likewise, substituted S03/S05).

## Code fixes (tests added)
1. load_words rejected most canonical SONG_WORDS shapes in repo:
   {w,s,e} MV-9..14, {w,start,end} MV-33/34, {word,t0,t1} MV-2,
   [word,start,end] triples MV-3. Now all normalize.
2. singing_gate slots missed MV-30/31 plan kind SINGER.
3. Zero song gap + take pause + borrow caps exhausted (MV-32 S18:
   "off" ends=next starts 102.50, pause 0.56s) emitted duplicate
   song anchor, syl_warp exit 1, no REFUSED render. Planner now
   collapses: previous syllable segment stretches over dead take
   footage (continuous morph, no jump), speed verdict refuses.
4. Fixed a stray paren breaking syllable_sync.py syntax mid-batch
   (concurrent edit), compile-verified.
