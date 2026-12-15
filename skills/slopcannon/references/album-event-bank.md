# Quahog Golden Album — the per-track event bank

Source of record: `WaefreBeorn/wubuwizard-cleveland-video` on HF
(`ab_prompts.md`, `AB_DA.md`, `lyrics/quahog_golden_album.txt`). Read them before
planning any track of this album; the events below are already distinct, so a
slot that is "Cleveland sings at a place" is a plan defect, not a shortage.

| # | Track | Event (Concept C) |
|---|---|---|
| 1 | G.O.L.D. | ascending into the sky over an exploding porcelain bathtub, gold aura off the mustache |
| 2 | Freestyle Driving Lesson | station wagon as a spiked war rig smashing a "Welcome to Quahog" billboard |
| 3 | Cleveland Sings Golden | 500-ft glowing hologram over neon Quahog in the rain, crowd looking up |
| 4 | Seth's Lament | anime climax: Seth vs Ernie the Giant Chicken, stylus vs fire |
| 5 | Cleveland Slumbers in Gold | bathtub adrift in a gold vortex, planet-sized Peter heads |
| 6 | Bring My Cleveland Back | cult robes around a beer summoning circle, floating yellow polo + mustache |
| 7 | Cleveland Is Golden | solid 24k Cleveland as a titan holding the Griffin house in one hand |
| 8 | 24K Cleveland | fish-eye vault kick, gold Emmys and champagne, yellow silk suit |
| 9 | Cleveland's Quahog Hour | DBZ high-five shockwave ripping asphalt off the street |

## What audio and lyrics actually exist on HF

- `official_lyrics/trackNN_official.txt` + `official_lyrics/ALL.txt` + `lyrics/quahog_golden_album.txt`
  — the sheet is the TEXT authority for this album. Copy it into the project as
  `LYRICS_OFFICIAL.md` and caption from it; ASR supplies times only.
- `tiktok_clips/trackNN_clip_{start,mid,end}.mp4` — 15 s each, three slices per track.
  Concatenating them gives a ~45 s bed that JUMPS at 15 s and 30 s: the sections do not
  run continuously across those seams, so caption text is sheet-accurate but section
  order is approximate by construction. Say that in the delivery rather than inventing
  word times for a passage the bed never contains.
- There is no full-length master for most tracks on HF (`tracks/` holds only track01 and
  track06). Treat the clip bed as the song; do not promise a full-song master from it.

## The clips are NOT the album's look

`tiktok_clips/` shows a different show: a live-action-style family dinner, purple-robed
wizards with teal orbs, groups of blue-robed figures with glowing hands, captioned with
the same parody lyric. Measuring "the album's look" off those frames produces a robed
wizard series, not Cleveland. For this album the look reference is the APPROVED CEL TAKE
(canon in `references/cast-locks.md`), and the clips are useful only for tempo, cut
rhythm and packaging (word-timed labels, keywords filling as they are sung).

Measured on track 3: 45.0 s bed, **122.50 BPM**, beat period 0.490 s, phase 0.380 s;
sung range 8.20–44.10 s in 18 ASR lines; the hook "Gonna be, gonna be golden" sits at
18.12–19.90 and 25.96–27.74 — those two are the singing slots, everything else is
coverage or a visual form.

## How the bank is used (from AB_DA.md)

- **Concept C is the moment genre, not the art style.** Wrap every concept in the
  series' constant coating (here: photoreal small-town Americana grade) so the
  album reads as one show. Never let a single track introduce its own base style.
- **Reserve the maximal concepts for chorus / drop / climax.** Verses stay in the
  plain register — the street, the room, the pair. Nine Michael-Bay clips in a row
  exhausts the viewer and fragments the identity.
- **Prefixed identity, never substituted.** Every concept prompt carries the cast
  lock (`references/cast-locks.md`) in front of the scene text; the concept alone
  renders a random man, not Cleveland.
- **Engine names are style hints.** "Unreal Engine 5", "Octane", "ray-traced" in
  a text-to-video prompt approximate a look at best; keep the descriptive
  adjectives and treat the engine name as optional.
- **Wardrobe changes are flagged, not silent.** A track that dresses him in a
  yellow silk suit is a deliberate outfit change for that track, logged in the
  take history.
- **Lyric first, concept second.** The line the slot covers comes from
  `lyrics/quahog_golden_album.txt`; the concept is staged around that line, never
  the reverse.
