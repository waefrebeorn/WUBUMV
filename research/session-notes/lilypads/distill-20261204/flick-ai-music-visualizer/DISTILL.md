# Distill — Flick: "AI Music Visualizer: Turn a Song Into a Video"

Source: https://flick.art/blog/ai-music-visualizer (fetched in full via browser.open, page text saved as page.txt in this folder)

## WHAT THIS IS

A vendor blog post from Flick, an AI video-making product, arguing for a different meaning of "music visualizer" [PUBLISHED]. Most tools with that name draw shapes that pulse with the audio; Flick's version generates one filmed shot per section of a song — with characters, places, and story — and cuts the clips to the track on a timeline inside the same project [PUBLISHED]. The evidence on the page is one worked example: Catch Out, a 4:06 short by Dr. Dreams from the Summer 2026 Flick Residency, set to three songs he wrote himself and built from 29 clips generated in Flick [PUBLISHED]. The page reprints several of the film's actual shot prompts word for word and counts the prompt habits across them [PUBLISHED]. Everything about Flick's own product (plans, credits, model access) is the vendor's own claim and is flagged as such below.

## THE USEFUL CONTENT

**The four-step method** [PUBLISHED]:

1. **Map the song into sections.** Upload your track (or make one with Flick's Text to Music), then write down where each verse, chorus, and bridge starts, because each section becomes one place or one action on screen. In Catch Out's road montage each stop gets its own shot: a truck stop, a highway shoulder, a busking corner, an overpass.
2. **Lock your characters.** Make a character sheet (turnaround) for each person: plain background, front, side, and back views, so every shot that cites it keeps the same face and clothes. Dr. Dreams made a sheet for each crew member and for Thor the dog, and cites them in 22 of his 29 shot prompts.
3. **Write a timed shot per section.** One prompt per section, each beat marked with a timecode such as [00:00] and [00:04], plus "no background music", so the actions land where the bars do. The page's example generation route is Seedance 2.0 on "Omni Reference", which takes the sheets as references [PUBLISHED — vendor's stated workflow].
4. **Cut the clips to the track.** Lay the song on the timeline, drop the best take of each shot over its section, and trim every cut onto a beat — "the song decides how long each picture stays" [PUBLISHED].

**Why "no background music" goes in the prompt** [PUBLISHED]: video models that make sound often add their own score, and a generated score under your song clashes with it; ruling it out leaves just the action's own sound to mix under the track. The page's strongest example prompt ends a trainyard chase with "tense, kinetic, no music, just footsteps and diesel hum" and closes on "engine roar, no music" — i.e. name the sounds you DO want while banning music. Counts from the page: Dr. Dreams ruled out music in 12 of Catch Out's 29 shot prompts; another residency film, Lifeguard by Owen Doerr, asks for no music or no score in all 69 of its prompts; across 67 films, 1,679 of 4,096 generated video prompts ask for no music or no score [PUBLISHED — Flick's own count of its canvases].

**Prompt habits, counted across Catch Out's 29 prompts** [PUBLISHED — Flick's own count]:

| Habit | What it does for the music | In Catch Out |
|---|---|---|
| "no background music" or "no music" | Keeps the model's score off, so your song is the one piece of music | 12 of 29 |
| Timecoded beats, [00:00] [00:04] | Puts each action on a time you can line up with the bars | 27 of 29 |
| "handheld" camera | Gives the shot movement that reads as rhythm under a song | 23 of 29 |
| Characters cited by reference | Keeps the same faces from verse to chorus | 22 of 29 |

**How the reprinted prompts are built** [PUBLISHED — the prompts themselves, copied from the film's public canvas]: a style line first ("live action film"), then timecoded beats; each beat names the camera move first, then who does what ("[00:04] camera orbits as gumby leaps up into the dumpster…", "[00:07] handheld camera tracks patches as she digs through the dumpster from the side, laughing"). Characters and locations are cited by their reference-sheet names inside the prompt text. One prompt adds a cast-count guard: "There should only be three people walking, and a dog." The montage structure is one location per clip, and the cut moves on as the music does [PUBLISHED]. The page notes the montage order and where each song plays are Flick's reading of the finished film, and the canvas holds more than one take of some shots, so a clip shown may not be the take in the final cut [PUBLISHED].

**Product facts as the vendor states them** [PUBLISHED — vendor claims, not verified]: you can upload your own song or write one with Text to Music (Eleven Music writes it from a prompt for genre, mood, and lyrics; runs on the Free plan); clips are a few seconds each, up to 15 seconds with Seedance 2.0, joined on the timeline; the free tier gives 100 credits at sign-up and 100 credits every day, covering Text to Music and MiniMax H3 Max video; Seedance 2.0 needs the Standard plan at $20 a month. Flick does NOT make audio-reactive visualizers — the page says so directly: timing is set by the maker, with a timed prompt per section and trimming on the timeline [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- The transferable method is tool-independent: section map first, character sheets locked before any shot is prompted, one timed prompt per section, cuts trimmed onto beats [INFERRED from the page's four steps]. Any shot generator plus any editor can run it; nothing in the four steps requires Flick itself.
- "No background music" (plus naming the wanted sounds) is the single most repeated prompt habit in the corpus the page counted, and it matches the standing problem of models scoring over a supplied track — worth treating as a default line in any music-driven shot prompt [INFERRED].
- Timecoding beats inside the prompt ([00:00], [00:04]…) is how this maker makes a generated clip land on the song's bars before the edit even starts — the timing is written into the generation, not only fixed in the cut [INFERRED from the reprinted prompts].
- Character turnaround sheets cited by name in every prompt is the consistency mechanism: 22 of 29 prompts cite them, and the sheets are made before the shots, on plain backgrounds, front/side/back [PUBLISHED counts; INFERRED as the reusable pattern].

## FLAGS

- This is a vendor page selling Flick. All product claims — pricing ($20/month Standard), credit amounts (100 at sign-up, 100/day), which models are on which plan (Seedance 2.0, MiniMax H3 Max, Eleven Music), and the 15-second clip length — are Flick's own statements [PUBLISHED], not independently verified here.
- The habit counts (12/29, 27/29, 23/29, 22/29; 1,679 of 4,096 prompts across 67 films) are Flick's counts of its own users' canvases [PUBLISHED] — plausible as a maker's log, but reported by the seller and not audited.
- The worked example is a residency film made inside the vendor's own programme, so it is a best-case demonstration, not a typical-user result [INFERRED].
- The page's definition fight ("visualizer" = filmed shots, not pulsing shapes) is a marketing position [PUBLISHED as the page's framing]; the useful method survives without accepting the label.
