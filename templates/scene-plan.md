> Read first: SAUCE/02, 11, 15, 17, 18, 24, 25, 26, 27, 28 (newest wins). Real person? Likeness comes from
> reference images only — never describe them, never name them in a prompt.
> Invented character? Canon text is allowed and must be marked as such.
> Action follows the lyrics. Something happens every ~3 seconds. Singing
> takes and action takes are made separately and cut together.

# Scene plan — <song title>

## Header block (fill every line; UNKNOWN is an answer, blank is not)
- Song: <title / file / duration measured from audio / BPM measured /
  first downbeat> — no audio yet? Write PROVISIONAL on every span
  (paper lane, START_HERE) and invent no timings.
- Lane: <hosted / local likeness / Slopcannon-prep / paper-only>
- Star: <who; real person (sheets only) or invented (canon text);
  sheet paths + maker credit> · Guests (max 2/scene): <who + credit>
- Lyric source: <sheet / forced alignment / ASR-screened only> ·
  SONG_WORDS: <project-root first, else work/analysis/, else NONE —
  make canonical words before syncing>
- Aspect/delivery: <16:9 master / other> · Held/ban check (SAUCE/07):
  <checked, result>
- Face budget: star drives every scene; lead face on screen ≤ half
  the runtime (count it in the table notes, do not eyeball it).

First, the song grid: <BPM measured from the audio, first downbeat,
sections with timestamps, energy per section, visual family per section,
where the strongest shot lands>. Scenes sit between phrases, 8 s or less
by default (longer only where SAUCE/18 routing allows), never cut through
a word. Fast cuts are shots inside a scene, not
new scenes. Takes inside a scene stay short: 8s or less on the likeness
lane; on the hosted lane fire only 5-second or 10-second durations,
stated in text ("exactly 5 seconds").

**Duration trap — three different numbers, never conflate them:**
(1) scene span = song seconds the slot covers; (2) take duration =
what you fire (hosted: exactly 5 or 10s; likeness lane: ≤8s);
(3) vocal window = seconds the line is actually sung inside the take.
A 6.2s span does not mean fire 6.2s, and a 10s take does not get
10s of screen time or 25 words. Plan the cover for span-minus-take
(cutaway/reaction/varied cut) in the row; never stretch the song,
never cram the line to fill the take. Word budget counts the vocal
window only: words ≤ 2.5 × vocal-window seconds. Cuts on bar lines, gag hits on
downbeats. Count scenes, cuts, and events before generating: an event
every ~3s, 1.5–2.5 events per scene (lyric action, gag reaction,
closing beat to camera). First 3 seconds packed: hook + gag + likeness.
Run the bland check in ONBOARDING.md on this plan before generating
anything. A plan that fails gets fixed, not generated.

Before the scene table, the lyric table (SAUCE/15 §2) — one row per
lyric line: exact words | visible meaning that second | who | prop/set.
If a line plays, its meaning is visible that second. Literal first;
dirty double meanings stay in the words, not the picture. A repeated
line gets the same action, bigger each time. A line with nothing to show
gets a reaction, not an invented event.

Lyric type (one per row): LITERAL (show it that second) ·
DOUBLE (literal picture, dirty meaning stays in words) · NAME-HOOK
(name once in total) · REPEAT (same action, bigger) · SUGGEST
(montage/graphics, no literal illustration) · INSTRUMENTAL (action/
cutaway, mouth rests) · NO-LYRIC (reaction, no invented event).

| # | Span (song s) | Take dur / vocal window | Lyric | Lyric type | Job | Event (5 words) | Events | Type | Opening / Middle / Ending | Camera | Mouths (every person) | Binds (right three) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:00–0:0X | 5s / 0.0–3.2s | | LITERAL | hook | | 2 | SINGING or ACTION or CUTAWAY + form | | shot size, focal length, height/side, move + reason, gaze target | star sings; guest mouth remains closed | identity sheets + one composition + max 2 guests, one job each |

Guest bind rows: under the table, one line per guest per scene —
`S01 guest1: [ImageN] only for guest face; job: reacts; mouth:
mouth remains closed` (closed set only, SAUCE/02 §4). A guest named
in a row with no bind row is not ready to fire; an unbound guest
becomes a second copy of the star.

Rules for every row:
- Singing scene: give the exact timing cue —
  `At 00:02.180, LEAD (S1) sings, [English]Exact lyric.` — quote the line
  TWICE in the prompt (name-hook line: the name once in total,
  SAUCE/15 §6), add the articulation clause, name who keeps their
  mouth closed (closed set only: "mouth remains closed", "mouth
  remains closed and still", "mouths stay closed", "closed-mouth",
  "remains silent", "stays vocally silent" — SAUCE/02 §4), and write the closure: "His
  lips close the moment the line ends." Budget: words ≤ 2.5 ×
  vocal-window seconds (not take duration). Business
  before the first word or after the last, never on the vocal window.
  Frame 0 already mid-performance.
- Action scene: name its stick plate. Mouth remains closed throughout.
  One visible event, a reaction, a closing beat. Ends facing camera.
- Cutaway: name the visual form (playbook §12). Never fall back to a
  default singing shot. Instrumental spans are action/cutaway slots:
  the character still lives, the mouth rests.
- Every row states its mouth state for every visible character, its
  binds with one job per reference, and its event count. A row missing
  any of the three is not ready to fire.
- The lead's face is on screen no more than half the runtime. The
  star still drives every scene (SAUCE/06) — back, hands, silhouette,
  reaction cutaway, and props carry scenes the face sits out.
- No two scenes in a row share event type, motif, location, or
  composition. One thing changes per cut.
- Real person: no description, no name — likeness opening + binds only.
  Invented character: marked canon paragraph, verbatim.

## Paste-ready prompt shapes (fill, do not reorder)

Construction order: likeness/canon + framing → binds → performance
window (line twice) or plate action → silent mouths → articulation →
business off the vocal window → real-camera facts → end state →
duration/aspect → ban stack.

**Singing take:**
> Use the likeness in image exactly, likeness 101, do not redesign, do
> not beautify. [Image1] only for face. [Image2] only for costume and
> light. Medium close-up, face large in frame, mouth unobstructed,
> facing camera, [set], [light source and direction], 85mm, camera at
> [height, distance, side]. From 0.0 to [X] seconds he sings clearly
> and articulately, mouth opening and closing on the words '[exact
> line]', clear open mouth shapes on every syllable, visible jaw drop,
> lips forming distinct shapes, no still mouth. [Other character]
> mouth remains closed. His lips close the moment the line ends.
> [Business after the last word]. He sings the words '[exact line]' —
> nobody else sings. Steady camera, [one grade]. Exactly [N] seconds,
> 16:9 landscape. No text, no logos, no extra limbs, no morphing.

Track B: replace the likeness opening and binds with
`INVENTED CHARACTER — canon text: <paragraph verbatim>`.

**Action take (stick plate + likeness):**
> Use the likeness in image exactly: same man, same face, same costume
> as the reference images, likeness 101, do not redesign. [Image1] only
> for face. [Image2] only for costume and light. Follow the
> stick-figure direction plate for staging and action only — no stick
> figure in the take. [One visible event, plain verbs]. [Guest's one
> job: reacts]. Mouth remains closed. Ends facing camera, [button:
> grin / head shake]. [Focal length], [light source], [camera position
> and move with its reason], [one grade]. Photorealistic, calm, no
> crash out. Exactly [N] seconds, 16:9 landscape. No text, no
> watermark, no extra limbs, no morphing.

**Stick plate (generate first, check fresh, then video):**
> 16:9 storyboard direction plate: [location, photorealistic set, light
> source and direction, visible lamps/windows placed]. [Stick figure
> position and pose, one action, reads at thumbnail size]. [Second
> stick figure + its one job, if any — max 2 guests]. Stick figures are
> drawn direction lines only, no face detail, no costume. Camera: [shot
> size, focal length, height, side, movement]. No text.

## Ban check per prompt (before firing)
- [ ] No whisper / mumble / hushed / softly / under breath
- [ ] No "8K", "masterpiece", bare "cinematic", hype or intensifiers —
      plain verbs only (catches, presses, sits, turns, hands)
- [ ] No text, watermark, logos, extra limbs, morphing
- [ ] No real-person description or name; invented canon marked
- [ ] Lyric quoted twice; articulation clause present; mouth states for
      everyone; business off the vocal window
- [ ] Real-camera 7 all stated or locked in the bible's look block

## Before / after (one row, two prompts)
BEFORE (fails — no line, business on the vocal window, mood label):
"He stands in a ballroom, happy, music playing, pointing at camera,
cinematic, 8K."
AFTER (singing): the singing shape above with the exact line quoted
twice, articulation clause, lips closing at the line's end, and the
pointing moved after the last word into the mouth-closed span.
AFTER (action): the action shape above — plate staging, one event in
plain verbs, mouth remains closed, ends facing camera.
Why: business is not banned; business is scheduled around the singing.
A prompt with no quoted line gives the model nothing to perform.

## Sync and assembly checklist (after takes land)
- [ ] Singing gate run (SAUCE/24): real singing slots only, contact
      sheet viewed
- [ ] Per-syllable sync run (SAUCE/25): canonical song-words used,
      search order project-root SONG_WORDS.json, then
      work/analysis/SONG_WORDS.json, then stop and make them by
      forced alignment (segment ASR alone hallucinates/drops words,
      SAUCE/26/27/28/29);
      word list eyeballed for mishears, zero-duration and overlapping
      words; label corrections disclosed, timings untouched
- [ ] No BAD-SYLLABLE (outside 25–300%) / BAD-GAP (outside 25–200%);
      alignment ≥80%; take duration approximates the song span and the
      take singing the line twice / fuller than the span: sub-span
      selection picks the better rendition (SAUCE/25 wave 2); check
      the discarded prefix/suffix it prints is really discardable
- [ ] Gaps time-morphed only — no jump cut, fade, ghost, or freeze
      hiding dead time (SAUCE/25/26/27/28/29); .REFUSED.mp4 never delivered
- [ ] Singing gate includes scene 1 when marked SINGING/lips/SINGER
      (SAUCE/24); intro/cover slots excluded by kind, not by number
- [ ] Sync verdict per scene written down; INCONCLUSIVE named as
      inconclusive, never reported as measured lip-sync
