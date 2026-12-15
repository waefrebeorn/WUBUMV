# Text-only operating discipline — 55-rule fold, adjudication, warp-rescue

> Extracted verbatim from the slopcannon SKILL.md on 2026-12-14 (section: Text-only operating discipline). The skill body carries the always-on law; this file carries the measured depth for that topic.

## Text-only operating discipline — 55-rule fold (2026-11-04), research adjudication, and warp-rescue method

This section folds three things into one mandatory discipline: the user's 55 text-only instructions (2026-11-04), the triple devil's-advocate research adjudication (report at `research_notes/text-only-sung-timing-devils-20261104-0030/report.md`), and the warp-rescue method proven on MV-2 v6. Where this section and an older section disagree, this section governs for text-only work. Nothing here is copied verbatim from any third-party skill; mechanics are adapted into WuBu's own wording.

### Production bible and cue sheet first, always

- Before any scene prompt is drafted, write a one-page production bible locking character names, immutable speaker IDs (LEAD=S1 and so on, never remapped), identity features, camera grammar, and forbidden elements.
- Build an internal word-timed cue sheet from measured song word onsets before writing prompts, even though the generator never sees it. It exists so local timing language is better and phrase-safe cuts can be found. Output the full timed plan JSON before writing individual prompts.
- Never plan a scene boundary through an intelligible word or held note. Land every cut on silence, breath, or phrase end, and document the choice. In the timed-plan beats, keep the H3-style span and the silent-mouth sentence so the prompt step has a clean source to copy from.
- Keep all local timing language in one format (`from X.X to Y.Y seconds`, whole or half seconds only) because the text-only model has no sub-second awareness.

### Prompt construction, in fixed order

Every singing prompt is fully self-contained — the model has no memory of previous prompts or of the global song — so restate identity, framing, and vocal ownership in every single prompt:

1. Framing + identity lock in the first sentence: face and mouth constraint before anything else. Medium close-up or tighter, mouth unobstructed, facing camera, head movement restrained. Restate the full identity lock (face shape, hair, wardrobe, signature prop) every time; consistency degrades faster than length hurts.
2. Performance window, not a vague "sings": `From 0.0 to 3.2 seconds LEAD (S1) sings clearly and articulately, mouth opening and closing on the words "exact line".` Put the exact lyric string in quotation marks at least twice per prompt — once early, once near the end. For completeness-critical lines, name every required word and every repeat explicitly ("including the word baby in the middle and the second time saying…") — the 2026-11-04 hook proof shows this moves completeness, not pace.
3. Silent-mouth sentence immediately after the vocal window for every other visible character, in positive phrasing: "mouth remains closed," "mouth stays closed and still," or "remains silent." For a character that must stay silent, repeat the closed-mouth instruction in both the middle and the end of the prompt. One primary singer per prompt; never ask one prompt to switch speakers mid-clip. When two characters share a frame, keep the non-singer in softer focus or slightly behind and restate the closed-mouth rule twice. For instrumental or non-singing sections, write "mouth remains closed and still throughout" so the model does not invent singing.
4. Articulation clause, always: "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth." Ban "whisper," "mumble," "hushed," "softly," and "under breath" from singing prompts; use "clear," "open," "articulated," and "visible jaw movement" instead.
5. Action ordering: any entrance, camera move, or secondary action goes before the first word or after the last word, never stacked on the vocal window. Never stack a loud described event (splash, impact, shout, object interaction) on a vocal window — the model generates sound for the event and the mouth follows that instead of the lyric. Use "steady camera" or "locked-off camera" unless a deliberate post-vocal move is required.
6. End state + reinforcement: "After the final word the mouth closes and stays closed for the remainder of the clip," plus a stable end pose so assembly trimming has a clean frame to cut on. Close with the forbidden checklist as a negative list: "no text, no logos, no extra limbs, no morphing."
- Positive anatomy language only ("one smooth head, two eyes, normal human mouth"); avoid negative phrasing the model may invert. Limit cast per prompt to characters that must be visible. Carry one continuity anchor (same lighting direction, same background element, same wardrobe state) into consecutive prompts. For turnarounds or over-the-shoulder shots, add "seen from behind, back to camera" when the reference is front-facing. If a wide group shot is required, accept readable individual mouth sync is impossible and plan it as non-singing or as a cutaway.
- Short slots: request the shortest reliable duration the tool actually returns (measured, never trusted from the tool's claim) and describe the excess as a held closed-mouth pose or gentle exit. For very short fragments, expand the held pose rather than forcing the model to finish faster. For structural slots, write the vocal into the earliest portion of the clip and the rest as a static or gently exiting closed-mouth pose that trims cleanly. If the tool offers a duration parameter, request the shortest value that has previously returned a usable clip and describe content to fill exactly that length. Document the tool's actual minimum reliable generation length and use it as the hard floor for slot planning.

### Vehicle template — kinds, footer, macros, pilot (2026-11-13, loop 3 measured + survey + probes)

Every vehicle declares its kind, carries the prohibition footer, and
reuses macro-managed identity — measured on slopcore's PROMPTS.md
(101 prompts, 2026-11-12): kinds lips 8 / motion 44 / insert 49,
{END} footer on 91/101, timed beats on 100/101. The transfer is
structure, not length: slopcore prompts are NOT short (median 158
words macro-expanded) — the template change stops appearance
restatement from eating the vehicle budget; it does not impose a
word-count mandate. The short-vs-long A/B (survey §7 #1) is unrun;
validation bar is the next volley measured against the MV-14 baseline
(65/65 KEEP, 7 REJECTs, 5 of them G2 subtitle failures) — pass is
KEEP rate held + G2 subtitle failures down.

- KINDS. `lips`: the singer performs on camera; the vehicle names the
line and the mouth rule. `motion`: nobody sings; the vehicle carries
the action on the song's beats. `insert`: a still-first-frame plate,
silent — the plate is the exact first frame. The kind sets plate +
mouth rules; a vehicle that does not declare its kind is not a
vehicle.
- {END} FOOTER. Every vehicle ends with the prohibition footer,
verbatim: "One continuous shot, no cuts. No text, letters or logos."
Plus the survey #3 block: "No on-screen text, no subtitles, no
captions, no morphing, no duplicate props, no camera shake."
(MV-14: 5 of 7 REJECTs were G2 subtitle failures — the footer is
aimed at those.)
- MACRO-MANAGED IDENTITY. Character and room are written once per
project (identity macros in the project record) and expanded into
every vehicle — never restated in full per vehicle. Appearance
restatement is what inflates vehicles; the macros are what keeps
them tight.
- PILOT PATTERN (volley-0) — DO NOT USE on the free backend. It fires three
throwaway clips to validate a new template, which is exactly the probe the user
forbids. When a template changes, the validation is the next REAL take, judged
as that slot's take; if the template is wrong, the slot is a reroll with the
template as the named axis.
- ASPECT LINE. Whenever images are attached, write the aspect as
"in exactly 16:9 aspect ratio (landscape)" — bare "16:9" loses to
attached images (probe P2 returned 1152×768 3:2 despite "16:9" in
the text; survey §7 #4). Exact hue does not reliably carry by name
(magenta returned purple); when hue matters under an aspect
conflict, put the TEXT FIRST — text-first held magenta at 20.31%
where image-first lost it to 0.11% (probe P5).
- DURATIONS. Request 5 or 10 seconds only. Durations quantize to
{5, 10} on the current tool: "exactly 7 seconds" returned 10.000s
(probe P4, 2026-11-12). Cut in assembly for anything else. 15s/20s
untested.
- LOOK BLOCK (2026-11-13, taste research — name the hardware, not
the vibe; vague adjectives "cinematic / moody / atmospheric" are
banned as the ONLY style language). After the action text, every
vehicle carries, in fixed order (keep the whole block ≤40 words):
(1) LENS + TEXTURE: "Shot on 35mm film, [28mm|50mm|85mm] lens,
[shallow depth of field, background dissolving | deep focus, sharp
foreground to horizon]. Texture: visible fine 35mm grain, slight
falloff toward the corners." Focal defaults: 35mm journeys/montage,
50mm performance, 85mm singing close-ups. (2) THREE-LAYER DEPTH:
"Foreground: [object/texture within ~1m of lens, slightly soft,
5–15% of frame at an edge/corner] — Midground: [subject + action] —
Background: [world, with one readable event or light change]." A
vehicle naming fewer than two layers is rejected at plan review.
Subject on a thirds intersection, never dead centre except a
deliberate formal/confrontation beat; horizon on a thirds line,
never mid-frame; declare any empty area meant for kinetic type.
Frame-within-a-frame at least once per 10 s beat in montage
sections. (3) ONE MOTIVATED LIGHT: exactly one named key source +
its in-frame motivation + direction + contrast, e.g. "Key: low warm
sun through the window at frame left, 45° to subject, 8:1
chiaroscuro, no fill." Contrast ~2:1–4:1 for comedy/pop brightness,
≥8:1 dramatic; EYES RULE — the key must leave both eyes readable;
singing takes default to Rembrandt/loop lighting, full chiaroscuro
is for montage/non-singing slots only. (4) PALETTE LINE: "Palette:
[2 primaries max] + bone + ink; accent [colour] on ≤10% of frame
area (one prop / one lamp / one garment detail)." One warm accent
per cool shot and vice versa. The PLAN carries a SECTION COLOUR MAP
(verse cool/desaturated, chorus warm/saturated, bridge colour-shift
not set-shift; Kelvin band stated when the section's emotion turns:
warm 2000–3500K, cool 5000–10000K). Never generate grey/monochrome
refs or takes — colour lives in the ref, the grade lives in post.
(5) POSE SILHOUETTE SENTENCE: "Pose: [one verb + one shape]" —
limbs separated from the torso, head clear of the shoulder line; no
"standing and singing" (a standing figure's silhouette is a
rectangle). POSE-AS-CUT: at each 10 s boundary the pose changes
while the world changes around it — the cut hides in the pose
change. (6) ONE MOTIVATED MOVE: move + reason + reveal, e.g.
"Camera: slow push-in over 10s, closing on her face as she realises
— reveals the [carry] glowing behind her, 50mm." No vehicle names
two moves; no "slow zoom" (a push-in is the honest version). Move
vocabulary: singing close-up = locked-off or slow push-in ONLY;
journey/montage = tracking or pull-out; hook hit = push-in landing
on the downbeat; transition = whip pan (the blur hides the cut —
pairs with the two-image morph, which is STAGED as the transition:
the carry crosses the lens or passes behind the subject across the
0.5–1.0 s morph; never ask the morph to be invisible, and cut ON the
morph landing in assembly, never hold on the end-anchor frame). A
locked-off take must carry INTERNAL motion (subject moves, light
changes, crowd crosses) — locked camera + still subject is the
halted-photo failure, not a style. (7) STABILITY BLOCK (positive
phrasing — the tool has no negative-prompt field; exclusions are
written as positive stable states): "Same face, same proportions,
same [canon traits] throughout. Hands relaxed, fingers together, at
rest or holding [one named object]. Locked camera, lighting and
background unchanged." STAGING BANS (checkable): no open hand
mid-gesture toward camera; no fingers spread; no hand gripping +
turning + face acting in one take; no rapid expression change in a
singing take; no extreme close-up of a face in motion (medium
close-up is the safe floor); never two hard problems in one take
(face acting + hand interaction + camera move — pick one).
BACKS-TO-CAMERA IS FIRST-CLASS COVERAGE (MV-14 crowd precedent):
backs, profiles, hands-on-objects, over-the-shoulder for any slot
where the face is the risk; a mouth that can't be trusted is never
shown — kinetic type carries the line. Portrait/close-up vehicles
add: "skin pores and stubble visible, uneven skin tone, fine lines,
soft natural light from one source." REF QC (before a still enters
a vehicle): SILHOUETTE TEST — threshold the ref to solid black at
~120 px wide; if the character/prop isn't identifiable, re-generate
the ref; COLOUR CHECK — the ref visibly contains the palette
accent. CASTING: for each character, generate 3 silhouette-distinct
directions as stills first (turnaround + one action pose + face
sheet) and pick by thumbnail readability.
- POST TEXTURE PASS (assembly, 2026-11-13, taste research): after
grade/match, apply fine monochrome grain weighted to
midtones/shadows (invisible on a still at normal viewing distance,
obvious when toggled off), a fraction-of-a-stop vignette centred on
the optical centre, saturation −10–15%, blacks lifted slightly —
the SAME grain profile on every clip in the cut. Judge grain on the
final export at phone size, never on a 480p preview; keep it light
for the ≤50 MB chat copy.

### Timing-first review, revision rules, and winning patterns

- Review in this order: (1) mouth visibly moving during the described window, (2) mouth closed outside it, (3) identity, (4) actual measured duration (ffprobe, not the tool's claim). Record duration, song slot length, and ratio in every status update so pace-floor decisions stay data-driven.
- If the mouth stays nearly still, revise by moving the vocal instruction earlier, repeating the lyric a third time, and strengthening the articulation clause before any re-roll. If the mouth performs a different phrase, treat it as a prompt failure and rewrite — never re-roll identical text.
- Keep a running "winning prompt patterns" list inside this skill and a per-character reusable vocal block extracted from every successful singing take; later scenes inherit the phrasing that actually produced the strongest mouth movement.

### Structural-slot rule (pace-floor classification)

- Document the measured pace floor for the current tool (MV-2 through volley 16: ~0.44x on short slots). A slot becomes STRUCTURAL when it has hit that floor on pulls along different axes (GAP-B 0.438x, S11 0.439x after restage), or when the warp arithmetic fails: slot ratio x 1.5 still below 0.80 (S12: 0.258 x 1.5 = 0.387; S11: 0.439 x 1.5 = 0.659).
- Once structural, the slot leaves the generation queue immediately: no re-fire, no third same-vehicle pull, no warp beyond the cap. After two failed compression attempts on a slot, stop generating and write the assembly treatment instead. When research or prior volleys have already established a structural gap, lead with the assembly plan rather than proposing another generation.
- Record the classification, the arithmetic, and the assembly method in the slot's QC row.

### Warp-rescue method (sanctioned rescue for held greys)

- Held greys (ratio 0.60–0.80 or 1.25–1.60) may be rescued by a bounded whole-clip warp (video + audio) of at most 1.5x, warped to the band edge, with the lyric-sequence gate, ratio gate, and frame gate all re-run on the warped output. Warping or freezing to manufacture coverage from a clear miss stays out; the viewing-cut fallback stretches were a user-ordered exception with disclosure, not QC passes.
- Adjudication precedents: when Whisper onset/end disagrees with deterministic warp math, the frame-gate vocal window wins; the done→dumb normalization is an established class (a take heard as "done" for a "dumb" slot may stand, recorded as such); onset re-measurement from visual + acoustic evidence (mouth state + RMS jump) is accepted (GAP-C, hook opener); scaled-ratio confirmation per the S09 precedent is accepted (GAP-D, GAP-E, hook opener) when the warped boundaries match the scaled span within ~0.08s.
- Usable band 0.80–1.25 remains the GENERATION criterion (a take whose
  line ratio sits in band needs little or no warp). ASSEMBLY placement
  is per-word time warping (user law 2026-11-06): speedups unrestricted
  (disclose), slowdowns capped at 2x slow. Any freeze during words and
  any reused take covering vocal words at a different song position
  remain banned.

### Assembly coverage taxonomy for micro-gaps

- Hard cut on a word, phrase, or beat boundary (1–2 frames early on the beat where it helps the cut feel locked). When the tool returns a clip longer than the song slot, plan a hard cut or short dissolve at the last clean closed-mouth frame rather than time-stretching.
- Cutaway / insert / B-roll for a missing or failed word: brief, purposeful, then return to the performer. The untouched master audio keeps singing while the picture looks elsewhere; the audience hears the word without needing to see a mouth form it. Never use cutaways as a crutch for a whole section.
- Reaction shot as the honest alternative to a fake mouth: a listening or reacting face (with its own motion — a turn, a glance, a gesture, not a frozen face) while the line continues. Prefer cutting to a non-singing reaction shot or visual accent over looping a mismatched mouth to fill a micro-gap.
- Picture offset of a few frames around a lyric boundary with the master audio untouched. This is explicitly NOT a literal J/L cut — the song is never split — only the picture change may lead or lag the boundary by a few frames, never seconds.
- Visual accent on the stressed word (a cut, a gesture, a camera move on its beat) so the edit carries the accent the mouth cannot. Fast cutting never makes a mouth faster; keep one readable idea per short shot and anchor back to the performer's face between covers. A held pose in moving footage (posture held while camera, breathing, and background motion continue, so frame difference stays non-zero) is allowed; a freeze frame (one frame repeated, motion stopped) during words is banned.

### Edit rule — cutting (user law 2026-11-06, from the MV-5 v2 playback verdict; applies to all MVs and to MV-3)

- Lyrical portions are cut SUSTAINED: hold one continuous picture per singer-passage; cut only where the singer changes or the scene changes. No per-line chopping inside a take, no donor-tail inserts mid-passage, no freeze-leader gaps that read as jumps. Warp, don't cut. A hard jump cut (same angle, same subject, re-cut mid-line) is jarring and banned in lyrical portions.
- Fast cutting belongs ONLY to beat-matched montage: cutaways, refrains-as-montage, and fast back-and-forth sections (rap/bridge). Cuts land on the beat, one readable idea per short shot, anchor back to the performer's face between covers.
- A sung line gets a SUNG picture: the character who sings the line must be shown singing it. Never cover a sung line with another character's mouth, and never cover a sung line with a closed-mouth reaction shot. Reaction/cutaway covers are for silence and gaps only.
- Fast alternating lines (rap/bridge, ~1s per line) are a montage problem, not a per-line generation problem: fire a volley of montage clips (6) staged for alternating energy and beat-matched cutting, instead of asking the model to sing one line per take. The pace floor (~2.5s/line, measured volleys 12/13) makes per-line generation for ~1s lines structural by definition.
- After assembly, run one final pass checking only mouth state at every cut point to avoid closed-to-open or open-to-closed pops.

### Captions, honest language, and the assembly map

- Captions are a subtitle track from measured song word times, using performed words where sheet and performance differ — never a take's generated audio, never the sheet where it differs. Form: line block + per-word highlight. The full line block stays on screen for the line's duration while only the highlight moves at sub-second speed; each word highlights 2–4 frames early. Word-pop (each word appearing alone) is not used for fast fragments. Covered words are still captioned on song time; the caption is the lyric track, the picture is coverage.
- Never claim frame-accurate lip-sync in any status report. Use "directional mouth movement roughly occupying the described window." The final assembly runs under the original master song audio only; generated clip audio is discarded.
- Write assembly notes that honestly disclose every remaining micro-gap and why generation could not close it. End every production with an assembly map listing each structural slot, the chosen generation take (or lack of one), the planned cut strategy, and an explicit disclosure of any remaining micro-gap. Disclosure belongs in the delivery note, never as an on-screen disclaimer.
- A slot covered by cutaway or reaction still gets a QC row recording the method, the caption timing source (song times), motion checks on the cover shots, and an explicit "not a mouth-sung slot" flag, so the cutlist never implies a sync that was not delivered.

### Prompt-only ceiling (say this plainly, every time it matters)

- No vendor publishes a word-timing input or a lip-sync accuracy figure for prompt-only generation. SlopCannon's native timed plan pairs with server-sliced scene audio, which this adaptation does not have — it proves the discipline (cue sheet, control spans, performance windows, silent mouths), not that prompt text alone anchors timing. Documented native durations are discrete or integer seconds, so short slots are excerpts or trims from longer takes, never native generations at exact length. "Singable" here means a mouth visibly forming approximately the right word sequence at approximately the right time under a master-carried soundtrack — not phoneme-accurate, word-onset-accurate, or pace-accurate singing. Repeating the exact lyric in a prompt is supported for word accuracy; no public doc says repetition changes pace or onset — that part is a WuBu heuristic with empirical support (the 2026-11-04 hook test), not a documented control.

### Repaint-test protocol — TESTED AND REJECTED, do not rebuild

This was built and run on a real take (masked-mouth repaint, CPU, a bound face box) and the
output was judged garbage: the 96 px patch lands below the drawn mouth, the
mustache floats over a repainted blob, and mouth shapes read as droops rather
than syllables. Do not resurrect it under a new name, do not retry it "on a
better take", and do not offer it as a fallback when sync misses. What replaces
it in practice: a timing clause plus stress-weighting in the vehicle, and
montage/kinetic coverage for words no mouth can carry. Keep the caps below only
as a record of why the route is closed (MuseTalk ~256 px face region, LatentSync
~512 px, repaint ~96 px mouth crop; side angles, jaw lag and music beds all
degrade it further).
- Record corrections: Runway's standalone Lip Sync tool availability is CONFLICTING in secondary sources (described as existing vs retired 27 May 2026 in favour of Act-Two) — treat as UNCONFIRMED pending Runway's own current docs, never list it as an available fallback. The Bone snail post / "99%-from-90% lipsync" claim remains UNVERIFIED across all researchers — never cite it as fact. The Runway MCP connector exists but is NOT connected; it is a route to generation models, not a lip-sync repaint endpoint, and connecting it would be a separate credit-spending route needing its own go-ahead.
