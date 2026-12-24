# The MV project archive — MV-1 to MV-34, MV-37 and MV-38

Every music video WuBu produced in the production era (and one that was
only ever planned) has a folder here, along with the later in-progress
builds MV-37 and MV-38. **These are not finished products
on a shelf — they are the record of what was done**: what each video
was, how it was made, what failed, what the user ruled, and what assets
it left behind. Read them as raw material and evidence, verdicts and
flaws included. Music videos are their own series — `MV-<n> "<Title>"` —
they do not take bumper, episode, or commercial numbers.

Assets index: [`ASSETS.md`](ASSETS.md) — record files, vehicle prompts,
completion records, and the master filenames to look up in the HF media
dataset manifest. Era context: [`../HISTORY.md`](../HISTORY.md).

## How to read a project

Start with the folder's **`PROJECT.md`** — the making-of dossier. It tells
the whole story of that video in plain language: the song and where it came
from, how the track was measured, the scene plan, how the takes were
generated, what failed and got re-fired, the versions that were built, the
user's verdicts, and where the finished video shipped. Where the record is
thin, the dossier says so instead of guessing.

Under the dossier sits the full production record the dossier was drawn
from:

- `INTAKE.md` — what arrived, when, track md5, the rights answer
- `suno_prompt.txt` / `lyrics.txt` — the song's creation prompt (where kept) and the true lyric sheet
- `AUDIO_ANALYSIS.md` — BPM, structure map, energy notes
- `LYRIC_TIMELINE.md` + `SONG_WORDS.json` — every word placed on the song's timeline by forced alignment
- `MV_PREPRO*.md` — the scene plan: every scene, its song span, its named event
- Vehicle files (`*_vehicle*.txt`, `mv*_s*_vehicle*.txt`) — the actual generation prompts, per scene and take
- `TAKE_HISTORY.md` / `VOLLEY_PROGRESS.md` — every fire, keep, reject, and refusal, with reasons
- `CUTLIST.md` — the assembly: which take span sits on which song span, and the warps applied
- `COMPLETION*.json` + `*_DELIVERED.flag` — the close-out record: master spec, gate results, delivery
- `work/` — the build's working papers: QC reports, gate runs, audits, analysis dumps

The method behind all of it is written down at the repo root:
[`THE_WUBU_MV_PLAYBOOK.md`](../THE_WUBU_MV_PLAYBOOK.md) (the complete
method) and [`THE_SINGING_TAKE_GUIDE.md`](../THE_SINGING_TAKE_GUIDE.md).
Media — takes and masters — never lives in this repo; it is archived in
the Hugging Face media dataset. This repo is the text record: code and
text only.

## The projects

| MV | Title | The short story |
|---|---|---|
| MV-1 | ON FILE | A fully written, gate-checked package that was never produced — no track was ever delivered. The dossier documents the plan and the gap. |
| MV-2 | Toll Roads Are Dumb | Seven versions. The uniform 10-second grid made v1/v2 unwatchable; v6's time-ratio volleys and warp rescue landed it, then a lyrics redo closed it. |
| MV-3 | I Am Your Dad | The Monster Man performer lock, a same-day rejection, the tempo-drift diagnosis, the accepted re-cut, and a lyrics redo that grew the sheet from 493 to 612 words. |
| MV-4 | This Time It's Real | A song about Futurama, built as an original spaceport cartoon — the bible barred licensed designs. The lyrics redo found the caption words were mostly right but the times were wrong. |
| MV-5 | Easy Now Easy Now | A black cat and a girl trading a two-voice song. Six delivered versions; the cat mouthing the girl's lines killed one master on the ear test; v6 re-fired everything under the corrected look lock. |
| MV-6 | Sell the Lemons | A clicker-game escalation with one singer. The base transcription missed the first 30 seconds entirely; a small-model pass moved the song's start to 2.72s. |
| MV-7 | I'm The Nobody Man | Four builds. The "hobo" build and the otaku rebuild were both rejected on timing; rebuild-2 anchored to mouth events and passed 56/56 onsets. |
| MV-8 | Wipe and it's still there | v1 rejected (child-reading hero) and held — never posted, ever. v2 rejected for centring a singer against orders. v3, montage-first flat cartoon, accepted; project closed. |
| MV-9 | Gotta hold it | The young half of the MV-9/MV-10 same-man-two-ages pair. 36 generations, 25 kept — most rejects were generated readable text. v1 approved; a Q7 fix build awaits the user's verdict. |
| MV-10 | Aging Tropes | The old-age half of the pair: one singer, five shared motifs, 13 scenes. Shipped with a disclosed flaw — mouths lag their audio at six take heads. |
| MV-11 | Water Hit My Balls | Three full builds. The original was rejected in minutes; the duck-and-toilet rebuild was rejected and the duck banned outright; "The Ball Park" restaged the whole song as ball-pun montage. |
| MV-12 | Micro Soft (Lost the Bet) | A 57-scene montage carried by the era-correct Microsoft logo. The mouth rule — no prominent open mouths in montage, the generator invents speech — was born here. |
| MV-13 | Movin' On Newton | A 70-scene rap montage around two original characters and a blank glowing tablet captioned in post. v1 failed on kinetic-type overflow; v3 is the master. |
| MV-14 | CLIP IT | A song about the clipping workflow itself, staged across a cutting room, a drive vault, and a rooftop. Its war was burned-in subtitles; a Blender impact frame was built as a proven side path. |
| MV-15 | Unread DMs | Cut to an 897-accent map instead of a bar grid, graphics-first, one room. The first master was rejected on the project's own zero-still honesty rule and re-conformed with real motion. |
| MV-16 | Wrong for Years | Karaoke-bar anime, 48 takes. A grid audit forced 14 re-fires; then the user's "wrong Suno take" correction triggered a full rebuild on the correct 198s take. |
| MV-17 | Fridge Light Mystery | A solo night-kitchen stakeout; every shipped sung take a perfect word match. The first master came out short because two assembly runs raced on the joined file — rejected, re-encoded clean. |
| MV-18 | What's a Sigma? ~Mom | A photoreal two-hander dialogue in one house. The generator's daily budget stopped day one; five refused scenes ship as disclosed wordless covers. |
| MV-19 | Confused NPC | A loop/reset world in one apartment — one singer, one roommate who never sings. Four scenes had to be split because the generator sang repeated lines only once. |
| MV-20 | Laundry Life | A week-long laundry cycle in one room. The build coordinator died in a daemon restart mid-final-volley; a recovery coordinator finished from the on-disk takes. |
| MV-21 | Wowie Pants That Fit | A wordless test build: one pair of navy trousers travelling a dreamscape, cut as a seamless loop. The generator kept putting people in the pants; the build script banned it by timecode. |
| MV-22 | I Love Spaghetti | One trattoria, one chef, a fork-twirl staged three times up to the whole-table peak. The first master failed duration — timestamps scaled without resampling frames — fixed at segment level. |
| MV-23 | Call Me Ranch | A western tailor shop. Two encoders wrote the master at once and corrupted it; the shipped master is a clean solo re-encode. S11 keeps its embroidered suit — the plain re-fire was refused twice. |
| MV-24 | The Jelqer | A crude outlaw ballad rebuilt as a clean comedy western: six sung porch scenes, 17 wordless covers, the crudest lines carried as visual rhymes. |
| MV-25 | Turkey's Not the Only One | The generator refused the sung hook three times, so all six hook windows ship as wordless covers; six more takes were re-fired after the eye check found apparent children in the background. |
| MV-26 | Gotta Poop | The cheapest build in the archive — 17 of 40 generations, zero refusals. One man's dash across a city, the 42-second chant cut as natural-speed montage. |
| MV-27 | WuBu | The network anthem: 252 seconds, exactly 6,048 frames, 149 segments with no picture span reused. ASR cannot hear the names "WuBu"/"WaefreBeorn" — the name lines were timed by sequence and disclosed. |
| MV-28 | Pull Me Into Your Orbit | A planetarium ballroom where the couple ends one ring closer every chorus. The lyric sheet was recovered by OCR of the burned-in karaoke; the build ran across two days after hitting the 24-hour generation limit. |
| MV-29 | Dario Belongs in the Rubber Room | "The padding spreads" — a padded cell invades every set. After delivery, fix1 re-fired all 20 sung scenes with corrected, de-named likeness descriptions and phonetically spelled lines. |
| MV-30 | Coal Mine Songs | A purgatory coal mine, defined by refusals: 18 of 40 fires landed. Fix1 replaced the covers with real takes; fix2 was a warp-only recut that capped a worst 714× speed ratio into the legal band. **Never on TikTok** (coal-mine lyric rule); Instagram and Threads are fine. |
| MV-31 | GTA6 Happened | The likeness-refusal wall at its hardest: 41 fires landed 12 takes. Fix2 finally put real sung takes in 20 of 24 scenes. |
| MV-32 | Fries In The Bag | The coal-mine lyric stock restaged as "The First Shift," a hire-to-walkout plot on one fry-line set. Transliterated prompt lines landed 3/3; untransliterated ones improvised. Fix2 is a capped, assembly-only re-render. |
| MV-33 | Glue Your Shit Smooth On | The coal-mine song as a baroque court piece. The hook doublet was refused in every spelling, so those spans ship as assembly covers by ruling. **Never on TikTok** (same rule as MV-30). |
| MV-34 | Jensen's Back | A 60-second boardroom anthem — the catalogue's shortest. The render performs only 25 of the sheet's 60 lines, so the plan restaged just the performed structure. Photoreal stills were refused 6/6; description-only went 10/10. Not TikTok-banned — the song is the boardroom song; the mine connection is only the other projects' staging. |
| MV-37 | Jingle Balls | A cancelled 2026-12 build, now locked as a 20-scene one-volley plan: Theo Von as Santa, real reference sheets only, singing and action mouth states kept separate. The first volley landed 3 of 6 before the user cancelled; nothing shipped, and the coal-mine song keeps its TikTok ban. |
| MV-38 | Glue Your Shit Smooth On (It Is Not Over) | The coal-mine song restaged as a baroque court piece: 18th-century Theo treating glue-stick applications as high ceremony. Locked as 20 scenes, one volley, singing takes and stick-figure action plates kept separate; no master yet and nothing on HF. |

## Beyond the archive

MV-35 and MV-36 were built later, on the workstation, under the
Loremotion pipeline — their project folders are not on this machine.
[`MV-35-36_WORKSTATION_NOTE.md`](MV-35-36_WORKSTATION_NOTE.md) records
what this repo knows about them (MV-36 "On My Way" is also tracked live
in `docs/mv36-state.md`) instead of leaving the gap silent.

## Standing rules visible in these records

- The song is never cut or re-timed; all timing truth is forced alignment of the real audio against the true lyric sheet.
- Adults only, always — child figures appear only in the three accepted lanes (choir, actor in a play, horror). MV-8 v1 is why this is a hard law.
- No licensed characters as themselves; cosplay/parody framing is the accepted transform (see MV-4, MV-29).
- One re-fire for a defect, then the best take ships with the flaw disclosed (the playbook, section 1.9).
- The coal-mine songs carrying the banned lines (MV-30 and its alternates, MV-33) never go on TikTok.
- MV-8 v1 never posts anywhere, under any label.
