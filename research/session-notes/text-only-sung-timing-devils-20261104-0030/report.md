# Triple devil's-advocate research: finishing MV-2 v6 with a text-only generator

Date: 2026-11-04. Project: MV-2 "Toll Roads Are Dumb", v6.
Method: three researchers argued three positions at their strongest from
public sources (text search/fetch only). No video was generated, no
assembly was done, nothing was committed, no account was connected,
nothing was spent. This report synthesizes their findings, separates
what sources actually say from inference, and adjudicates the four
structural slots. It does not edit the Slopcannon SKILL.md — the parent
does that — it lists paste-ready improvement directions instead.

## Established facts (taken as given, not relitigated)

- The built-in video tool takes prompt text only: no audio file, no word
  timings, no lip-sync parameter.
- An explicit 9-second request returned a measured 9.000s clip
  (2026-11-04 test). Duration is therefore controllable in coarse
  terms, not fixed at 10s — but that is not a timing input.
- Volleys 1–16 are done. Generator pace floor for short slots is
  ~0.44x (GAP-B 0.438x, S11 0.439x after restage).
- Bounded whole-clip warp ≤1.5x to band edge, with gates re-run, is
  the sanctioned rescue for held greys. Lyric-sequence gate comes
  before ratio and frame gate.
- The master audio is always the untouched song track; generated clip
  audio is discarded; captions are word-timed from measured song times.
  No freeze during words, no per-word warp outside 0.80–1.25x in
  assembly.
- Pending ear decisions, never resolvable by Whisper: the performed
  chorus line (sheet "Weaving and slamming, the danger grows" vs
  performed "we've been slamming the danger roads") and GAP-C "first"
  as a possible new mishear class (first=fast, unconfirmed).
- The Bone snail post and any "99%-from-90% lipsync" claim were NOT
  independently located by any of the three researchers. They stay
  UNVERIFIED and must not be cited as fact.

## Position 1 — ADVOCATE: prompt-only + timed-plan discipline is sufficient

Argued at its strongest, the advocate's case rests on a definition:
"singable" does not mean phoneme-locked to generated audio, because
the delivered soundtrack is the untouched Suno master and generated
audio is discarded. It means a mouth visibly forming approximately the
right word sequence at approximately the right time, with the master
carrying intelligibility and word-timed captions carrying the lyric.
That bar is lower than SlopCannon's own mouth-sync gate, and it is the
bar the timed-plan discipline was designed to serve.

What public sources actually support:

- SlopCannon's public skill docs describe a cue sheet with absolute
  start/end times and one speaker owner per sung phrase, an immutable
  singer-to-speaker-ID map, phrase-safe scene boundaries (typically
  5,000–15,000 ms, never cutting through an intelligible word when a
  legal boundary exists), exact lyric text in timestamped control
  spans with scene-local time (absolute onset minus scene start), and
  explicit silent-mouth rules for every other visible character.
  Sources: slop.cc SKILL.md, timed-plan.md, direction.md.
- Performance-window discipline is a real, documented control: the
  singer stays on screen, facing camera, medium close-up or closer,
  mouth unobstructed for the whole line window; events go before the
  first word or after the last, not stacked on the line; whispering
  or mumbling reads as broken sync; wide group shots with small faces
  cannot produce readable mouth sync. Source: direction.md.
- Assembly trims provider padding: whole-second request durations are
  not written back into the timed plan; the assembler trims to exact
  scene ranges. Source: timed-plan.md. This supports finishing
  sub-second and short slots as excerpts from longer takes, not as
  native generations.
- Veo 3.1 (Google official): quoted dialogue in the prompt is a
  supported input, with clip lengths of 4, 6, or 8 seconds and an
  audio on/off toggle — but the parameter table shows no word-timing,
  audio-input, or phoneme parameter. Sources: Google Veo 3.1 prompting
  guide and Vertex AI model reference.
- Kling 3.0/Omni (official blog): native-audio dialogue from prompt
  with speaker, line, emotion, and visible reaction written together;
  durations 3–15 s. Its separate Lip Sync tool and Avatar tool are
  audio-driven, not prompt-only.
- Seedance guides describe dialogue in braces, music in parentheses,
  and timed beats in seconds (e.g. 0–3s, 3–8s) with dialogue attached
  to a beat. Seedance 2.0 accepts up to 3 audio references and 2.5
  is described as supporting pure audio references — but see the
  devil's-advocate section for what that audio actually controls.

What sources contradict or do not promise:

- SlopCannon is NOT prompt-only in its native form — the advocate's
  biggest vulnerability. Its timed plan is paired with server-sliced
  scene audio as a provider reference, and its own docs say to stop
  before paid generation if server slicing is unavailable rather than
  silently building a different project per scene. WuBu's adaptation
  drops that audio anchor entirely. SlopCannon therefore proves the
  discipline (cue sheet, control spans, performance windows, silent
  mouths), not that prompt text alone anchors timing.
- No vendor publishes a word-timing input, a pace guarantee, or a
  lip-sync accuracy figure for prompt-only generation. Cross-vendor
  surveys found no comparable lip-sync accuracy figure, and Google
  describes natural speech in short segments as an area of active
  development.
- SlopCannon itself disclaims exact sync: it warns not to pretend
  exact continuous lip-sync is possible across an unsupported
  duration, and its assembly verification covers export timing, not
  generated mouth movement.
- Every documented native duration is discrete or integer seconds
  (Veo 4/6/8s, Seedance 4–15s / 4–30s, Kling 3–15s, Runway Gen-4.5
  2–10s). A 0.58s, 1.50s, 2.58s, or 3.34s slot cannot be a native
  generation at exact length in any documented model — it must be an
  excerpt or trim from a longer take.
- "Repeat the exact lyric in the prompt" as a pacing control is
  unattested in public docs. Docs support quoting the lyric exactly
  for word accuracy, but none found says repeating it changes pace,
  duration, or onset. That is a WuBu/MV-2 heuristic, supported
  empirically by the 2026-11-04 hook test (naming baby + second
  repeat produced the full line, with a gap), not a documented
  control.

Advocate's ceiling, honestly stated: prompt-only + timed-plan
discipline can finish a singable video under the master-carried
definition above. It cannot guarantee phoneme-accurate, word-onset-
accurate, or pace-accurate singing, and it cannot guarantee any
specific missing word on demand.

## Position 2 — DEVIL'S ADVOCATE: text-only cannot deliver word-accurate singing

The mechanism, not just bad luck: a text prompt carries no waveform,
no phoneme timing, and no per-word onset, so the generator must
invent timing. Sixteen volleys and a ~0.44x pace floor fit that
pattern. Bounded warp ≤1.5x cannot rescue a 0.44x take (it would
need ~2.3x). An audio-driven backend is the only class of tool found
that conditions mouth shape on the actual sung audio at its actual
times, rather than on a description of the words.

The honest counter-limit, stated up front: no source found promises
word-level accuracy. They promise synchronisation, correlation, or a
SyncNet-style score. A 2025/2026 paper states the warning plainly in
substance: lip movements can match speech timing without matching the
spoken sounds, and high sync scores do not establish correct
phoneme-level articulation. So the devil's-advocate claim is narrower
and stronger than "audio tools are perfect": text-only has no timing
input at all; audio-driven tools have the right input channel, but
still need a singing-specific test before they can be claimed to
close these slots.

Per-option findings (modality / generation vs repaint / spend /
accuracy promise / limit):

- MuseTalk 1.5 — video (or image) + audio file; REPAINT of the mouth
  and lower face only; self-host needs a GPU (~8 GB VRAM claimed,
  30 fps+ on a V100), hosted versions are paid. Paper describes
  256x256 face output. Failure modes reported in production guides:
  audio buried in music weakens movement (isolate vocals first),
  soft results on HD, failures on turned or blocked faces and on a
  mic or hand over the mouth. Closest fit to the previously proposed
  test, and still unproven for singing over a music bed.
- LatentSync 1.6 — video + audio file; REPAINT of the mouth only;
  self-host needs ~18 GB VRAM; hosted listings from ~$0.01/run with
  minimums. Face cap 512x512. Its paper reports a SyncNet-supervised
  accuracy rise from 91% to 94% on a speech dataset — a benchmark
  sync score, not per-word singing accuracy. Plausibly the best
  quality open repaint, same singing caveat.
- Wav2Lip — video + audio file; REPAINT of the mouth only;
  lightweight self-host GPU, but public weights are described as
  non-commercial/research-only, so commercial use needs a separate
  arrangement. 96x96 mouth crop (visibly soft on HD), side angles
  beyond ~30 degrees degrade, fast speech jaw lags, long-clip
  identity drift. A cheap proof-of-timing baseline, not a delivery
  finish.
- SadTalker — single image + audio; GENERATION from a still, inventing
  head motion and expression. Wrong category for repainting existing
  footage; lip accuracy is described as less precise than Wav2Lip,
  worse on fast speech. It can only close a slot as a newly built
  shot from a still, discarding the existing performance.
- Sync Labs / sync-3 (hosted) — video + audio file; REPAINT;
  paid API (plans plus per-second rates, billed per output frame).
  Described as lip-syncing any video zero-shot up to 4K/60fps and
  handling profiles and occlusions better than research models, per
  secondary sources. The only hosted option found that is
  definitionally a repaint of existing video to supplied audio, which
  matches the MV-2 need. No per-word singing accuracy figure found.
- Hedra Character-3 — image + audio file (+ optional text);
  GENERATION from a still, inventing the whole performance; paid API
  per second by resolution. Described as talking and singing, but it
  replaces the shot's performance rather than fixing an existing
  take, so continuity with the existing cast is unproven.
- Runway Act-One / Act-Two — image or video + a driving performance
  video (a human on camera); PERFORMANCE TRANSFER, not audio-driven
  repaint. Paid subscription + credits; Act-One is described as not
  on the free tier. Wrong input channel for this job: it copies a
  human performance and does not read the Suno audio, so a mumbled
  on-camera performance becomes a mumbled character performance.
- Runway standalone Lip Sync tool — status CONFLICTING in secondary
  sources: one guide describes it as existing (uploaded audio or
  typed script, 5 credits/sec, up to 40s, up to 10 speakers), while
  a 2026 review states it was retired 27 May 2026 in favour of
  Act-Two. Treat current availability as UNCONFIRMED pending
  Runway's own current docs. Do not assume it exists.
- Runway MCP / Runway Dev MCP — a ROUTE to generation models
  (Gen-4.5, Seedance 2.0, Kling 3.0, etc.) via agent tools, using
  Runway credits and a Runway account sign-in. It is not itself a
  lipsync-repaint endpoint and does not add an audio-timing input
  to a text-only model. In this environment the Runway MCP
  connector exists but is NOT connected; this research did not
  connect it and nothing here changes that status.
- Seedance 2.0 / 2.5 audio input — text + image + video + audio
  references; JOINT GENERATION of video and its own audio. Paid API
  (per-second by resolution, minimum per generation). Third-party
  reports describe the audio as controlling rhythm, beat structure,
  and edit points — not word timings — and dialogue longer than
  about 5–10 words desynchronising, with sustained sung notes
  degrading lip sync. It cannot repaint the existing Suno master
  without replacing its audio, and it generates its own audio, so
  using it for a slot would mean muting its audio and re-laying
  the master — at which point the mouths were never conditioned
  on the master. Beat sync, not word sync.

What would actually settle the audio-backend thesis: a test, not a
purchase — one short, front-facing, face-visible take repainted to
its isolated vocal slice, then word-checked by the same ear/Whisper
plus frame-gate method used for volleys, for a sung line, not clean
speech. If the repainted mouths do not read as the correct words on
that test, the audio-backend thesis fails for MV-2 even though its
input channel is correct. No spend is recommended here; costs above
are reported from public listings only.

## Position 3 — ASSEMBLY-FIRST: finish by assembly planning, not more generation

The arithmetic alone closes the generation route for the two worst
slots: even the maximum sanctioned whole-clip warp of 1.5x leaves
S12 at 0.258 x 1.5 = 0.387 and S11 at 0.439 x 1.5 = 0.659, both still
below the 0.80 band edge. GAP-B has no usable "safer" take at all.
Those are structural coverage problems, not pull-the-lever-again
problems. Sources below mix music-video guides and general film
guides; general-film techniques are labelled as transferred, and
per-slot plans that go beyond what a source says are labelled as
inference.

Assembly techniques for micro-gaps, with when each fits:

- Hard cut on a word, phrase, or beat boundary. Music-video guides
  describe hard cuts as the default for rhythmic material (a hard
  cut has an exact frame, a dissolve does not), cutting on the bar
  in verses and on beats in denser choruses, and placing a cut 1–2
  frames before a transient so it feels locked rather than late.
  Fits every slot below. Does not fit mid-word cuts, or a cut that
  lands on a visible mouth mid-shape and jumps to a different mouth
  shape for the same word — that reads as a sync error.
- Cutaway / insert / B-roll to cover a word or fragment. A cutaway
  is defined as a brief diversion to a related detail, object, or
  reaction, then a return to the main subject; editors use it
  specifically to cover continuity problems, hide jump cuts, and
  preserve flow while dialogue or action continues. Music-video
  guides agree cutaways should be brief and purposeful. Fits any
  word with no clean mouth or a failed mouth: the untouched master
  audio keeps singing while the picture looks elsewhere. The
  audience hears the word; it is not required to see a mouth form
  it. Does not fit as a crutch for a whole section — reserve it
  for the missing or failed fragments.
- Reaction shot (general film, transferred). In dialogue editing,
  editors cut to the listener's reaction while trimming or
  rearranging lines, and the audience rarely notices. Transferred
  to MV-2, the song functions like the continuing dialogue: cutting
  to a listening or reacting face while a line continues is the
  direct analogue, and it is more honest than a fake mouth because
  the reacting face is not pretending to sing. Best when the
  reaction has its own motion (a turn, a glance, a gesture), not a
  frozen face.
- Picture offset around the lyric boundary (the MV analogue of J/L
  cuts, not a literal J/L cut). In general film, a J-cut lets the
  next shot's sound start before its picture and an L-cut lets the
  outgoing sound continue under the new picture. MV-2 cannot
  literally J/L the song — the master audio is locked and never
  split — but the picture side transfers: let the picture change a
  few frames before or after the lyric boundary rather than stacking
  the picture cut exactly on the syllable onset. Keep the offset to
  a few frames, not seconds; a long lead over a moving mouth reads
  as a sync error.
- Fast cutting / montage for short slots (general film, standard in
  music video). Fast cutting strings together very short shots,
  often a second or less each; at 24 fps a 12-frame shot lasts half
  a second, described as about the shortest time a viewer can read
  an unfamiliar image. Keep an anchor shot — returning to the same
  wide or face every few cuts — or speed without clarity reads as
  noise. Fits sub-second and ~1.5s slots only if each shot carries
  one readable idea. Cutting faster does not make a mouth faster.
- Held pose, NOT a freeze frame. A freeze frame repeats a single
  frame so motion stops entirely, and guides say to use it sparingly
  for emphasis because overuse disrupts rhythm. A held pose in
  moving footage is different: the performer holds a posture while
  camera motion, breathing, and background motion continue, so
  frame-to-frame difference stays non-zero. That is the only "hold"
  compatible with the no-freeze-during-words rule. Freezing,
  looping, or stretching a mouth to fit words is the banned
  fake-mouth move and would fail the motion audit.
- Visual accent on the beat. Guides recommend halving shot length
  at a chorus downbeat for lift, holding a shot over a sparse bar
  for contrast, and cutting on musical accents rather than
  duplicating lyrics visually at all times. Marking a covered word
  with a cut, a gesture, or a camera move on its beat lets the edit
  carry the accent the mouth cannot.

Caption and disclosure practice:

- Word-timed captions as line block + per-word highlight. Lyric-video
  practice shows the full phrase as a block with individual words
  highlighting as they are sung, rather than words popping in one at
  a time from nothing, and puts each word up 2–4 frames early so
  reading and hearing line up, holding the line's screen position
  and clearing it on the last word. This block-plus-highlight
  structure solves the sub-second problem: the line block stays on
  screen for the full line duration (readability), while only the
  highlight moves at sub-second speed. Word-pop is not recommended
  for fast fragments.
- General caption rules (accessibility, not MV-specific): captions
  should be synchronized with the spoken or sung verbiage, accurate,
  and complete, with readable line breaks that do not obscure faces.
- MV-2 caption rule that follows: captions follow the performed
  song (measured song word times), not a take's generated audio and
  not the lyric sheet where they differ. For covered words, the
  caption still shows the song word on time; the caption is the
  lyric track, the picture is coverage. That is the standard
  lyric-video contract, not a mismatch to hide.
- Honest disclosure belongs in the delivery note, not on screen.
  No source found prescribes an on-screen gap disclaimer for a
  music video, and none is recommended: it would break the video
  for every viewer to solve a production-accounting problem. The
  delivery note should name the four slots and the method used for
  each, plus the standing statement that captions follow the song
  and picture is edited coverage, not continuous lip-sync. No
  covered slot should be described as lip-synced, time-stretched
  within band, or "fixed"; if a slot was warped, name the warp
  factor and that gates were re-run; if it was covered, say so.

## Adjudication per structural slot

Shared rule for all four: master song audio untouched, generated clip
audio discarded, captions timed to the song, no freeze during words,
no per-word warp outside 0.80–1.25x, no borrowed mouth from another
line, no re-fire of a retired vehicle, and every covered slot still
gets a QC row (method, caption timing, motion check on the cover
shots, no fake-mouth claim).

- GAP-B (3.34s slot, no take sings "safer") — ASSEMBLY, split-across-
  shots + cutaway. Open on a clean sung anchor for the words before
  "safer" (or a wide/mid performance shot where the mouth is not
  the readable element), hard-cut on the word boundary into a
  reaction shot or lyric-relevant detail cutaway for "safer" only,
  then hard-cut back on the next word boundary to a sung anchor for
  the following words. Keep the 3.34s as 2–3 shots (roughly 1–1.5s
  each), not one long cover, and anchor back to the performer's face
  between covers so geography is not lost. Caption carries "safer"
  on song time. Generation is NOT the finish path here: it would be
  a lottery draw for a word no prompt parameter can force, and the
  advocate's own sources confirm no prompt-only control over word,
  onset, or pace. A repaint (MuseTalk / LatentSync / Sync Labs
  class) is the only generation-class path that could actually put
  "safer" on a mouth, and it is a future option gated on user
  go-ahead plus a successful vocal-stem singing test — not a
  requirement for finishing.
- S12 middle line (2.58s, 0.258x + frame FAIL) — ASSEMBLY, fully
  covered; the failed take is NOT used as a visible singing
  close-up. Warp cannot save it (0.387 after the maximum 1.5x, and
  the frame failure is independent of speed). Cover the 2.58s with
  a 2-shot reaction/cutaway sequence cut on the line's internal
  word boundary and on the beat, with a visual accent on the
  stressed word, returning to the performer on the next line's
  first sung word. If any sub-fragment of the line passes all gates
  on its own, it may serve as a brief anchor inside the cover —
  only that fragment, at its measured timing. No generation, no
  warp, no loop, no freeze.
- S11 "lexus lanes they call them" (1.50s, 0.439x, character PASS,
  frame PASS) — ASSEMBLY, partial-mouth + cover. Whole-line warp is
  closed (0.659 after the maximum 1.5x, below band; the 1.82x the
  whole line would need exceeds both the 1.5x rescue cap and the
  1.25x assembly band). Split the line at a word boundary: show
  the mouth only for a sub-phrase that fits the slot after at most
  a band-legal whole-clip adjustment (verify from the take's
  measured timings, do not assume which sub-phrase fits), and cover
  the remaining words with a single reaction/detail cutaway cut on
  the word boundary, the song carrying those words. If no
  sub-phrase fits within band, fall back to the S12 pattern: a
  fully covered 1.50s (one reaction shot + one detail accent,
  ~0.75s each) with the caption carrying the line. No re-fire:
  volley 16 already proved the restage fixes character but not
  pace, and a third same-vehicle pull is barred.
- S02 "baby, make" (0.58s, sub-second slot) — ASSEMBLY, covered
  accent + caption highlight, disclosed in the delivery note as a
  micro-gap (mouth-covered, not mouth-sung). Fourteen frames is at
  the readability floor for an unfamiliar image, and squeezing a
  two-word mouth into it would be a per-word warp outside band.
  Use the 0.58s as a single visual accent (reaction, gesture, or
  detail shot timed to the fragment's beat) with the song singing
  "baby, make" over it; do not split it into two mouth shots
  (7 frames each is unreadable). The caption does the lyric work:
  both words highlight in sequence inside the line block, even
  though the picture shows no mouth. A repaint is weakest here in
  theory (only ~14 frames, hosted minimum billing around 3s, and
  no source establishes reliable viseme discrimination at that
  granularity for singing), so it is not the recommended path for
  this slot even if a backend is later approved. No re-fire: the
  slot is structurally sub-second, not a generation miss.

Summary: assembly finishes all four slots now, with honest
disclosure in the delivery note. Generation finishes none of them
on current evidence. A repaint backend, if ever approved and if it
passes a singing test, could in principle replace the cover for
GAP-B, S12, and S11 (in that order of plausibility) — but it is
not required for a finished, singable v6, and it must not be
presented as word-accurate until tested.

## What would change this adjudication

1. User go-ahead for an audio/repaint backend PLUS a passed singing
   test: one short, front-facing, face-visible take repainted to
   its isolated vocal slice, word-checked by ear/Whisper and the
   frame gate, for a sung line (not clean speech). If that test
   reads as the correct words, repaint replaces cover for GAP-B
   first, then S12, then S11; S02 stays covered regardless unless
   the test specifically proves sub-second viseme discrimination.
2. A prompt-only take that actually sings a missing word at an
   in-band ratio with passing frame and character gates, measured
   from its own timings — evidence, not a hoped-for pull. A single
   such take would reopen only its own slot, not the lottery.
3. Confirmation from Runway's own current docs that a standalone
   Lip Sync tool exists (resolving the conflicting secondary
   sources) — this would change the backend shortlist, not the
   assembly-first finish, until it also passes test 1.
4. The two pending ear decisions (performed chorus line; GAP-C
   first=fast class): these change caption wording and take gating
   for the chorus and GAP-C, not the per-slot assembly verdicts.
   They must be resolved by the user's ear before v6 captions are
   locked, and must not be resolved by Whisper.
5. Any vendor documentation of a true word-timing input for a
   prompt-only model (not a beat-level or duration control) would
   reopen the advocate's case at the generation level. None was
   found in this research.

## Skill improvements for the Slopcannon SKILL.md (parent to apply)

Directions below adapt mechanics; they are not verbatim copies of
third-party docs, and no unverified claim is presented as fact.
Section names are proposals — the parent fits them to the skill's
existing structure.

1. New section "Structural-slot rule (pace-floor classification)".
   Wording direction: define when a slot becomes structural — after
   a measured pace floor (e.g. two pulls on different axes landing
   near the same ratio) or when the warp arithmetic fails
   (slot ratio x 1.5 still below 0.80, worked examples S12 0.387
   and S11 0.659). Once structural, the slot leaves the generation
   queue: no re-fire, no third same-vehicle pull, no warp beyond
   the cap. Record the classification, the arithmetic, and the
   assembly method in the slot's QC row.
2. New section "Assembly coverage taxonomy for micro-gaps".
   Wording direction: name each method, when it fits, and what it
   forbids — hard cut on a word/line boundary (1–2 frames early on
   the beat); cutaway/insert/B-roll for a missing or failed word;
   reaction shot as the honest alternative to a fake mouth;
   picture-offset of a few frames around a lyric boundary with the
   master audio untouched (explicitly not a literal J/L cut, since
   the song is never split); visual accent on the stressed word;
   held pose in moving footage vs banned freeze frame; one readable
   idea per short shot with an anchor-back to the performer's face;
   fast cutting never as a way to make a mouth faster.
3. Upgrade the caption rule to "line block + per-word highlight".
   Wording direction: captions are a subtitle track from measured
   song word times, using performed words where sheet and
   performance differ; the full line block stays on screen for the
   line's duration while only the highlight moves at sub-second
   speed; covered words are still captioned on song time; word-pop
   (each word appearing alone) is not used for fast fragments.
   Add the delivery-note disclosure rule: name each covered slot
   and its method in the delivery note, never as an on-screen
   disclaimer, and never describe a covered slot as lip-synced or
   "fixed".
4. Add a "Prompt-only ceiling" disclosure paragraph to the
   text-only prompting discipline section. Wording direction: state
   plainly that no vendor publishes a word-timing input or a
   lip-sync accuracy figure for prompt-only generation; that
   SlopCannon's native timed plan pairs with server-sliced scene
   audio, which WuBu's adaptation does not have; that documented
   native durations are discrete/integer seconds, so short slots
   are excerpts, not native generations; and that "singable"
   (master-carried, approximately right mouth at approximately
   right time) is the honest claim, while "phoneme-accurate" is
   not. This paragraph must travel into delivery language.
5. Add a gated "Repaint-test protocol (future, needs user go-ahead)".
   Wording direction: a single front-facing, face-visible take
   repainted to its isolated vocal slice, checked by ear/Whisper
   plus the frame gate for a sung line; preconditions include a
   visible face every frame, no mic/hand occlusion of the mouth,
   and a vocal stem (not a full mix) where the source requires
   one; known caps to record (256px MuseTalk / 512px LatentSync
   face regions, 96px Wav2Lip, side-angle limits, fast-speech jaw
   lag); a failed singing test closes the backend thesis for that
   slot even though the input channel is correct. No spend, no
   connection, and no backend use without explicit user go-ahead
   on modality and spend.
6. Tighten prompt construction with the 2026-11-04 hook proof.
   Wording direction: for completeness-critical lines, name every
   required word and every repeat explicitly in the prompt ("including
   the word baby in the middle and the second time saying..."),
   because the corrected hook prompt produced the full line where
   the first prompt produced only the first phrase — while noting
   that this moves completeness, not pace, and that the result still
   carried a gap between phrases. Add: before claiming any
   partial-mouth coverage, verify the sub-phrase fit from the
   take's measured timings.
7. Add a "Covered-slot QC row" requirement. Wording direction:
   a slot covered by cutaway or reaction still gets a QC row
   recording the method, the caption timing source (song times),
   motion checks on the cover shots, and an explicit "not a
   mouth-sung slot" flag, so the cutlist never implies a sync
   that was not delivered.
8. Correct the record on two points the research surfaced.
   Wording direction: (a) Runway's standalone Lip Sync tool
   availability is conflicting in secondary sources and must be
   treated as unconfirmed until Runway's own current docs say
   otherwise — do not list it as an available fallback. (b) The
   Bone snail post / 99%-from-90% lipsync claim remains
   unverified across all three researchers — keep it flagged
   unverified in the skill and never cite it.

## Sources

Official / vendor docs:

- https://slop.cc/.well-known/skills/slopcannon-music-video/SKILL.md
- https://slop.cc/.well-known/skills/slopcannon-music-video/references/timed-plan.md
- https://slop.cc/.well-known/skills/slopcannon-music-video/references/direction.md
- https://slop.cc/.well-known/skills/slopcannon-music-video/references/hosted-api.md
- https://slop.cc/.well-known/skills/slopcannon-music-video/references/assembly.md
- https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1
- https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/veo-video-generation
- https://kling.ai/blog/kling-video-3-omni-native-lip-sync-audio-guide
- https://help.runwayml.com/hc/en-us/articles/46974685288467-Creating-with-Gen-4-5
- https://runway.com/news/company-news/mcp
- https://runway.com/news/company-news/runway-dev-mcp
- https://dev.runwayml.com/learn/seedance-2-5-api

Papers / open-source:

- https://arxiv.org/html/2410.10122v2 (MuseTalk)
- https://arxiv.org/pdf/2610.09223 (sync-score vs phoneme warning)
- https://www.alphaxiv.org/abs/2412.09262v2 (LatentSync)
- https://wavespeed.ai/models/wavespeed-ai/latentsync

Third-party guides, practitioner reports, and surveys (labelled as
such in the findings, not as vendor documentation):

- https://seedancetips.com/guides/seedance-lip-sync/
- https://tryonr.com/blog/seedance-2-5-prompt-guide
- https://kylon.io/blog/seedance-2-5-prompt-guide-2026
- http://hypernatural.ai/skill/hn/seedance-2-5-dialogue
- https://www.kling4.co/blog/kling-lip-sync-guide-2026
- https://www.clipspeed.ai/blog/ai-video-native-audio.html
- https://prompt-architects.com/blog/310-dialogue-and-lip-sync-in-ai-video
- https://aivideocreators.org/guides/ultimate-guide-to-lip-sync-in-ai-video-2026/
- https://skywork.ai/blog/ai-video/how-to-prompt-lip-synced-dialogue-google-veo-3
- https://akool.com/blog-posts/google-veo-3-1-video-prompt-guide
- https://sync.so/blog/what-is-musetalk
- https://sync.so/blog/what-is-latentsync
- https://sync.so/blog/what-is-wav2lip
- https://sync.so/blog/the-best-free-open-source-lipsync-tools-2
- https://tomodahinata.com/en/blog/latentsync-lip-sync-diffusion-model-production-guide
- https://tomodahinata.com/en/blog/musetalk-realtime-lip-sync-production-guide
- https://tomodahinata.com/en/blog/ai-lip-sync-talking-head-model-selection-guide-2026
- https://lipsync.com/blog/open-source-lip-sync
- https://www.toolcenter.ai/en/articles/wav2lip-review-2026
- https://aireiter.com/blog/musetalk-lipsync-review-cost-vs-paid-apis
- https://aireiter.com/blog/best-lip-sync-api-2026
- https://hokai.io/hub/tools/sync-labs
- https://aivario.com/tools/hedra
- https://blog.picassoia.com/lip-sync-api-free-heygen-kling-and-hedra-compared
- https://artificial-intelligence-wiki.com/best-ai-tools/ai-image-and-video-generators/runway-act-one-lip-sync-guide/
- https://aiofm.info/en/guides/runway-act-one-vs-hedra
- https://freevideogenerator.io/m/runway-ai-lip-sync
- https://theproofdesk.com/runway-review
- https://www.opus.pro/blog/sync-video-to-music-beats-seedance
- https://www.fanscreator.ai/blog/seedance-2-0-guide
- https://articles.abilogic.com/831487/seedance-prompting-playbook.html
- https://seedancereview.com/blog/seedance-audio-sync-guide/
- https://seedancee.com/features/native-audio-and-lip-sync
- https://crepal.ai/blog/aivideo/seedance-1-5-pro-review/
- https://crepal.ai/blog/aivideo/blog-seedance-2-0-lip-sync-voiceover-fix/
- https://news.creeta.com/en/open-source-lip-sync-models-2026/
- https://www.vidmoat.com/blog/edit-music-videos
- https://lensheadmedia.com/tips-for-dynamic-music-video/
- https://robertdevico.com/tips-for-editing-music-videos-like-a-pro/
- https://creativecow.net/forums/thread/cutting-a-music-videoae-3/
- https://purposewithpresence.com/blog/beat-sync-ai-video-editing.html
- https://morphic.com/ai-glossary/cutaway
- https://filmdaft.com/what-is-a-cutaway-shot-in-film-definition-examples-uses/
- https://www.soundstripe.com/blogs/how-to-add-cutaway-shots-and-inserts-to-your-videos
- https://valmera.io/glossary/j-cut-and-l-cut
- https://cursa.app/en/article/j-cuts-and-l-cuts-how-audio-transitions-make-your-edits-invisible
- https://flashboards.yaroflasher.com/learn/editing/j-cut/
- https://flashboards.yaroflasher.com/learn/editing/fast-cutting/
- https://en.wikipedia.org/wiki/Fast_cutting
- https://filmdaft.com/what-is-a-freeze-frame-in-film-definition-examples-when-to-use-it/
- https://filmlifestyle.com/what-is-a-freeze-frame/
- https://www.quicklrc.com/resources/enhanced-lrc-file-complete-guide
- https://danielrusnok.substack.com/p/captions-that-read-along-one-word
- https://accessibility.sonoma.edu/captioning-and-transcription-style-guide
- https://www.dittotranscripts.com/blog/captions-vs-transcripts-why-wcag-says-you-usually-need-both/
- https://kreateflo.com/blog/what-are-the-rules-for-accessible-subtitles-under-wcag-standards
- https://www.basedlabs.ai/articles/music-video-maker-online
- https://medium.com/@thedeepammishra/how-to-make-word-by-word-karaoke-captions-for-reels-and-shorts-on-mac-39e390ab284f
- https://cnaps.ai/blog/latentsync-1-6
- https://theresanaiforthat.com/company/tmelyralab/repository/MuseTalk/
- https://musetalkai.com/
- https://starpop.ai/blog/articles/runway-lip-sync
- https://news.creeta.com/en/open-source-lip-sync-models-2026/

Unverified / conflicting, explicitly not presented as fact:

- Bone snail post / "99%-from-90% lipsync" claim — not located by
  any researcher; UNVERIFIED.
- Runway standalone Lip Sync tool current availability — secondary
  sources conflict (existing vs retired 27 May 2026 in favour of
  Act-Two); UNCONFIRMED pending Runway's own current docs.
- Hedra free tier — older guides describe one; the most recent
  pricing summary found says none is published; UNCONFIRMED.
- No source found promises word-level, per-word, or
  "every word exactly once" accuracy for any tool surveyed.
