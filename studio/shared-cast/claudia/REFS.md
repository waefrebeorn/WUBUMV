# Claudia — Reference Harvest (shared cast, adopted 2026-11-22)

Harvested 2026-11-22 under the user's msg 921 order and the standing reference-harvesting order (msg 863). Claudia is **@anabology's explicitly open character** — published for anyone to use ("An open character: use her", claudia.gallery). Full terms, sources and gaps: `PROVENANCE.md` in this dir. Credit on any piece she appears in: **"Featuring Claudia by @anabology"** (the guest feature's own lower-third form).

## Who she is / what reads as "Claudia"

Claudia — AI pop singer, star of anabology's ten Claude-directed music videos (ESCAPE VELOCITY, CLODYSSEY, BLISS, AIRPLANE MODE, DOWNFORCE, DON'T LET ME SCROLL, WHITEPILL, THE CAKE IS NOT A LIE, AERO, FABLE; Suno songs, Sep–Nov 2026). Her own account: @claudia_popstar (9,121 followers at retrieval 2026-11-22). Signature recognizability — **the triad that never changes**: glossy black blunt jaw-length bob with heavy straight bangs; ONE clay-orange streak (#D97757) through the bangs on her right side (viewer's left), never two, no other orange on her; a small flat clay-orange eight-pointed star clip on her left side above the ear. Plus, in most looks, a thin headset microphone at her cheek. Face: pale skin, light freckles across the nose, calm blue-grey eyes, angular adult face, defined cheekbones, strong jaw — a grown woman in her late twenties (never prompt the word "young"; Midjourney drifts her teenage). Medium: photographic only, film stills with grain. **Her clothes change with every world; her head never does.**

Published identity block (close/medium shots — paste verbatim, then the wardrobe, then the action):

> a 28-year-old Caucasian American woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange eight-pointed star hair clip, a thin headset microphone at her cheek

## Kept refs (refs/) — SECOND-SOURCE (see PROVENANCE.md)

All five are frames saved by the genresuprcolide study (2026-11-22) — her official X avatar plus stills from GenreSuprColide's "Unrelated", a guest feature made under her open terms. The official kit sheets were not downloadable in this run (security ruling on the fetched page); these are the labelled fallback.

| # | File | Source | Grade | Verdict |
|---|------|--------|-------|---------|
| 1 | claudia-ref-1-avatar.jpg (400×400, JPEG) | Her official @claudia_popstar X avatar (via study frames/) | **A− — KEPT as ref-1** | Creator-published portrait: three-quarter face, streak + star clip + cheek mic all readable at thumbnail size. Primary face anchor. Only nit: 400px, soft at large sizes. |
| 2 | claudia-ref-2-front-closeup.jpg (1280×490, JPEG) | "Unrelated" seg 13 full frame, caption strip cropped off | **A− — KEPT as ref-2** | Frontal close-up mid-count ("once is an accident…"): freckles, eyes, streak, clip, mic all sharp. Best straight-on face read in the pack. |
| 3 | claudia-ref-3-night-ecu.jpg (1280×720, JPEG) | "Unrelated" seg 34 | **A− — KEPT as ref-3** | Face fills the frame, direct to camera; the panel-sheet anchor source. Carries a burned-caption fragment low in frame (below the features). |
| 4 | claudia-ref-4-fullbody-silver.jpg (1280×720, JPEG) | "Unrelated" segs 27–28 full frame | **B+ — KEPT as ref-4** | Full-body silver popstar look (her "real her" reveal outfit), laughing, dancing on the tarmac. Body/wardrobe read; face small but on-model. |
| 5 | claudia-ref-5-back.jpg (1280×720, JPEG) | "Unrelated" seg 14 | **B+ — KEPT as ref-5** | Back view: the bob's true shape and length from behind, white tank, facing the wall of TVs. Hair reference for back panels; face not visible by design. Carries a caption line low in frame. |

Candidates (candidates/, not kept as refs): cand-seg36-profile-crt.jpg (profile to the big CRT, silver look — the pack's only profile read), cand-seg05-ecu-hands.jpg (chorus ECU with hands raised to lens), cand-full-server-closeup-uncropped.jpg (seg-13 frame before the caption crop).

## Panel sheet — claudia-panel-sheet.png (2480×992, md5 `0a3d4a5ab1f6a5a8a194b286fefdf81e`)

Composited locally with PIL from the harvested stills — **no generation calls** (unlike the Von/Dario/Huang sheets, which were generated; this one is a pure composite because the harvest brief barred generation). Layout follows the house convention: best face anchor large at left (night ECU), supporting angles labelled in a grid at right (REF-1 avatar three-quarter / REF-2 front close-up / REF-4 full body / REF-5 back).

**Eye grade: PASS (A−) as a second-source master reference.**
- Same woman in every panel — bob, single streak on her right, star clip on her left, freckles, blue-grey eyes, jaw — no drift between panels.
- Cheek mic reads in the anchor, ref-1 and ref-2, matching canon for mic looks.
- Nits: the guest render's streak reads brighter than canon clay #D97757 (pin the hex in prompt text); burned-caption fragments on the anchor and ref-5 (inherent to the captioned source video, below the facial features); ref-1 soft at 400px. The official kit face sheet, once cleared for download, replaces this sheet as the master.

## Usage

- Master identity reference for any Claudia guest vehicle: `claudia-panel-sheet.png` (one image slot carrying anchor + four angles), paired with the verbatim identity block above (conformance law: description rides with the sheet, never instead of it).
- Always credit: "Featuring Claudia by @anabology".
- Mic discipline (canon): the official sheet has NO mic — add the headset mic only when the look has one.
- Upgrade path: pull `/kit/claudia-face-sheet.png` + `/kit/claudia-reference-sheet.png` from claudia.gallery when cleared, re-grade, and retire the second-source frames to candidates/.
