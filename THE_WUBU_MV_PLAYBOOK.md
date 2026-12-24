# THE WUBU MUSIC VIDEO PLAYBOOK

Everything about how WuBu turned a Suno track into a finished music video, written down in full so another agent can do the same work the same way. This is the complete method: every step, every number, every gate, every lesson that was paid for with a failed build. Nothing here is theory. Every rule below exists because a real video proved it, usually by breaking first.

The productions this comes from: MV-1 through MV-34 (November 2026), MV-37/MV-38, the Slopcannon pipeline, the video-api lab measurements, and the user's verdicts on every delivered master. **Newer SAUCE wins where it conflicts with this playbook** — in particular SAUCE/15 (writing from the lyrics, stick-figure storyboard plates) and SAUCE/24/25/26/27/28/29 (singing gate, per-syllable sync, time-morph-only gaps, 2026-12-24), which replace every older word-landmark / envelope / chunk-warp method below. The user's playback verdict outranks every gate in this document. Gates catch defects; the owner's ear decides quality.

---

## 0. THE JOB IN ONE PARAGRAPH

The user sends a finished song (a Suno MP3). You return ONE finished music video: a single 16:9 master, 1280×720, 24 fps, the song uncut and untouched as the audio, with generated picture cut and per-syllable time-morphed so the singing lands on the song's real syllable timings (dead time time-morphed, never jump-cut, faded, ghosted, or frozen), burned-in karaoke subtitles in the house style, and every scene a distinct named event. You do the whole job yourself — intake, planning, generation, QC, assembly, delivery — and you report what you made, including its flaws. You never ask the user to pick between production options. You decide, you build, you verify, you report.

## 1. THE LAWS THAT NEVER BEND

1. **The song is gospel.** The track is never cut, never re-timed, never replaced, and song syllable onsets never move to fit a take. Timing truth comes from the song itself: the canonical SONG_WORDS.json (forced alignment of the actual audio against the true lyric sheet where available), eyeballed before use — grids carry zero-duration words, overlapping ends, and label garbles (SAUCE/26/27). ASR timestamps are approximate screening/alignment input, never presented as exact and never the clock on their own; song-segment ASR in isolation hallucinates and drops words.
2. **One master.** One 16:9 master per video at the house spec (section 10). No vertical cut, no alternate master, unless the user asks. Platform crops are separate, later, and labeled.
3. **Never pay.** No paid APIs, no paid generation routes, no cloud GPU. CPU-only tooling on the local box. If a route costs money, it is closed unless the user reopens it by name.
4. **Never stop firing early.** Internal daily numbers are invented; the generation tool's own 429 is the only real stop signal. When generation closes, probe every ~30 minutes — checking costs nothing, and production resumes the moment it opens.
5. **Adults only, always.** No child figures in any innuendo, ever, in any form. Child figures are acceptable only in three lanes: a choir singing, an actor in a play, or horror (monster yelling, running to mommy). Anything outside those lanes does not ship. This law exists because MV-8 v1 was rejected in part for a child subject in frame.
6. **Recent deaths are off limits.** No likeness of a recently deceased real person. Roughly 25 years is the user's line before a public figure becomes fair meme material. One named figure is out entirely by the user's personal rule — when in doubt about a real-person likeness, ask whether the person is alive and whether the portrayal is respectful; if either answer is shaky, use an original character instead.
7. **Licensed characters:** do not build a video around a licensed property's characters, sets, or signature scenes as themselves. Cosplay/parody framing — an original character clearly dressed as or riffing on a famous figure — is the accepted transform. When a plan names a licensed property, state the boundary plainly and apply the transform; never translate it silently.
8. **The take's own audio is the only lineup authority.** Generated takes come with their own generated audio. That audio is how you line the take up against the song. Speech-like artifacts in AI clip audio get cut silent in the master, never shipped. Commentary/voiceover is an editing-layer decision, never TTS pasted over native speech.
9. **Disclose flaws, ship anyway (within the rules).** One re-fire for a defect, then the best take ships with the flaw stated in the delivery note. Perfection loops burn the user's tokens and goodwill. The exception: a hard-law violation (section 1, items 5–7) never ships at all.
11. **Bland is the failure mode.** A guy staring at the screen talking — centered, symmetrical, constant push-in, face on screen the whole runtime — is not a music video, however well synced. The anti-bland craft is §4 (named events, motion motifs, banger test, lead share, cinematography brief) and §12 (visual forms), and the taste harness that feeds them is `research/prompt-craft/PROMPT_CRAFT.md` §8. A scene plan that fails the bland check in `ONBOARDING.md` does not fire.
12. **Write everything down.** Every production leaves a paper trail in its project folder (section 2) and the text record is committed to the repo. Media goes to the media archive. If it is not written down, it did not happen.

## 2. PROJECT LAYOUT

Every MV gets a folder: `musicvideo/MV-<n>_<slug>/` in the network repo. The standard record set, created in this order:

- `track.mp3` (and `track.mp4` if the source arrived as video) — the song, untouched, md5 recorded at intake.
- `lyrics.txt` — the true lyric sheet, verbatim. **The sheet is the text authority. ASR output is never the text authority.**
- `INTAKE.md` — what arrived, when, md5, duration, the one-time rights question and its answer.
- `AUDIO_ANALYSIS.md` — BPM, structure map (intro/verse/chorus/bridge/outro with timestamps), energy notes, the dadaspec spectrogram read where used.
- `LYRIC_TIMELINE.md` + `SONG_WORDS.json` — forced-alignment output: every word of the sheet placed on the song's timeline, with per-line status counts (confirmed / inferred / unmatched).
- `MV_PREPRO.md` — the scene plan (section 4).
- Vehicle/prompt files per scene, `takes/` for generated clips, a take history log (section 6).
- Assembly scripts and the joined file; `COMPLETION.json` + `DELIVERED.flag` written by the producing agent only, after the master passes probe.

Text and code commit to the GitHub repo. Media (takes, masters) goes to the Hugging Face media dataset. Never commit media to the text repo.

## 3. INTAKE — THE SONG FIRST

Do all of this before planning a single scene.

1. Save the track untouched. Record its md5. Probe it (duration, sample rate, channels).
2. Get the lyric sheet. If the user pasted lyrics, that text is the sheet. If not, transcribe — but mark the sheet as ASR-derived and treat every later lyric decision as provisional.
3. Ask the rights question once (is this the user's own track to use?) and record the answer in INTAKE.md. Once. Never again for that track.
4. Analyze the audio: BPM, section boundaries, where the energy rises and falls. A spectrogram thumbnail (dadaspec-style RGB spectrogram) is a standing per-track structure map — build one; it makes section boundaries visible at a glance.
5. Build the lyric timeline by **forced alignment**: the sheet's words aligned onto the real audio. This produces SONG_WORDS.json — the single timing source every later step reads (some projects keep it in `work/analysis/`; find it, do not re-ASR the segment in isolation, which hallucinates/drops words — SAUCE/26/27). Count and record confirmed/inferred/unmatched lines; unmatched lines get hand-placed or the scene over them is planned as a cutaway. Eyeball every span's word list before sync: label corrections are disclosed with timings untouched; zero-duration words drop and overlapping ends clamp in the planner, but a misheard word that passes BAD 0/0 is still a wrong anchor (MV-20 S09).
6. Map the non-lexical vocals: ad-libs, chants, laughs, breaths, "yeah"s. They are staging material (a chant can carry a crowd scene) and sync hazards (a mouth moving on a non-word still has to land on the sound).

**The beat grid gets a lock score and an ear check.** Judge any measured grid by its lock score — onset strength on the grid over onset strength overall: 1.0 is chance, 2–4 is a real lock, below ~1.6 the grid is not locked and cuts built on it will look arbitrary (Locke-Werks' planner reports the number and says so rather than returning a confident wrong answer). The score measures where the transients are, not where beat 1 is, so it can prefer the wrong grid: **downbeat phase is settled by ear**, with phase-variant click tracks (music low, clicks on beats, higher clicks on bar lines), in one sitting — never by metric alone. Two different faults take two different fixes: rotate beats within the bar when the bar starts in the wrong place; slide the whole grid (fractions allowed) when cuts sit slightly early or late — funk grids often lock half a beat early onto the offbeat hats.

**Generation audio on audio-driven lanes is a lead-only stem.** On lanes that take audio (local H3/LTX, the hosted Cannon), a track with ad-libs, backing harmonies or call-and-response gets a clean lead-only vocal stem as the generation audio — fed the full mix, every non-singer on screen starts mouthing the ad-libs (the SexyBack case study's rule, from its full text). The full mixed song is swapped back at assembly; the stem exists only to drive mouths.

**Corroboration from the Cannon's own record (2026-12-11):** the hosted SlopCannon pipeline runs on Whisper timestamps, and its never-again list concedes twice that raw Whisper drifts ~1 second early after silence and cannot be trusted around sustained held notes or post-solo verse entries — their fix is to snap onsets to the clean vocal waveform and review lip-sync at playback speed. Both halves are already law here (canonical song words are the clock, eyeballed; the ear test runs at playback speed; per-syllable anchors do the sync, §9). Even the pipeline that uses Whisper does not trust it raw.

**Affordability check, before planning:** count the scenes the budget can actually land. Planned scenes ≤ generation budget × measured landing rate × 0.8. If the plan needs more scenes than the budget lands, cut scenes on paper, not in the volley.

## 4. PRE-PRODUCTION — THE SCENE PLAN

**Write from the lyrics first (SAUCE/15).** State the joke in one plain
sentence — if you cannot, storyboard nothing yet. Then the lyric table,
one row per line: exact words | visible meaning that second | who |
prop/set. If a line plays, its meaning is visible that second; literal
first; dirty double meanings stay in the words, not the picture; a
repeated line gets the same action, bigger each time; a line with
nothing to show gets a reaction, not an invented event. No invented
plot or fluffy wording over lyrics that already say what happens.
Singing and action are separate takes cut together; something happens
every ~3 seconds, 1.5–2.5 events per scene (lyric action, reaction,
closing beat to camera), first 3 seconds packed.

MV_PREPRO.md lists every scene in song order. Each scene gets:

- **Its song span** (start/end from the lyric timeline) and its section (verse, chorus, etc.).
- **SINGING or CUTAWAY.** A singing scene needs a face, a mouth, and the words of that span. A cutaway carries story, jokes, spectacle, or a form (section 11) while the song plays over it. Every structural slot that is not a mouth-sung take gets a visual form, never a default singing shot.
- **A named EVENT.** Something happens that you can say in five words: "the fridge light turns red," "her headband switches heads." If you cannot name the event, the scene is filler — rewrite it or cut it.
- **A MOTION MOTIF**, different from its neighbors. No two adjacent scenes share an event type or a motion motif. Montage-first: distinct named events, not variations of one shot.
- **The banger test.** Frame 0 is the peak image — the strongest frame of the whole video is its first frame, not a warm-up. The first cut lands at or before 2.5 seconds.
- **Energy arc.** Cut density follows the song's energy, measured across shipped builds: intro ~12–20 cuts/min, verse ~20, chorus 40–66 cuts/min, bridge 15–25, outro 10–15. These are planning guides; the pacing law (section 8) is the hard gate.
- **The FULL RESTAGE shape** (learned from the scene's best practitioner): when restaging or covering a known performance shape, restage the whole arc — build, peak, release — not a highlight fragment.
- **The one-page song score comes first.** Before any scene is written: each section with timestamps, its energy, its visual family (location/angle set), the escalation planned for each chorus, and the one money shot placed on the biggest musical moment.
- **CAST LIMIT, per scene.** Every scene names the only characters allowed in it ("the only named character in this scene is X; no lookalikes; everyone else is nobody"). A character never appears before their entrance — earlier scenes write their spot EMPTY. The shared style text never names or describes a character: naming leaks cast into scenes they do not belong in (the Cannon's quickstart ships a linter for exactly this failure; the bootleg equivalent is a text scan of the shared blocks before the first fire).
- **Location caps and the lookalike flag.** Cap the scenes per location in the plan. If ~10% or more of the scenes will look alike, flag it in the plan before firing, not after.
- **Lead share.** The lead is on camera for no more than about half the runtime. Long singing windows are split with no-face story cutaways; sync only matters while the face is on screen.
- **Every plan fact names its shot.** For each fact the plan asserts, name the scene and the visible thing that carries it, and keep it through the prompt stage. A fact nobody can point at on screen is not in the video.
- **Silent beats can be stills.** A stare, a narration beat, a card can be planned as a local still with a push or zoom (form family F, section 12) instead of a fired take — the Cannon's record has one build where 8 of 24 scenes done this way cut the cost by roughly a third. Plan them as stills on paper, not as failed takes.
- **The standing cinematography brief** (condensed from ViceLitty's brief, via the Cannon's record): coverage like a professionally shot film — three-quarter views, side profiles, over-the-shoulder, low and high angles, wides, mediums, tight reaction close-ups, detail inserts. Singers default to three-quarter / medium close-up with the mouth visible, never lens-staring; nobody looks into the lens unless the shot asks for it, and a three-quarter framing names its off-camera gaze target or the model defaults to a lens stare. No repetitive straight-on centered compositions, no symmetrical lineups, no weightless floating cameras, no constant push-ins. No two figures mirror each other unless choreographed; background activity is independent, never unison. Characters are already engaged in their activity when the shot begins; reactions come through specific changes in attention, not face-stretching. **Deliberate exceptions are named in the plan with their reason** — centered symmetry for a chosen eerie or deadpan beat, the lens stare for one menace beat, a marked axis flip for a reality break — so nobody "fixes" them later. Shot-for-shot parody matches outrank every line of this brief.
- **The glass bead game — the remake lane's concept method** (from the Cannon's kit). Don't swap characters; translate the whole world, so the relationships survive, not just the faces. The test: after the first obvious joke, find **five more connections you didn't plan** — if they come easily the idea is strong; if the first joke is all there is, it's weak. Map jobs, not scenes (the lead, the tempter, the one left behind); commit all the way; a real feeling sits under the joke. Limits are moves: a forced substitution that connects to *more* things than the original is a better bead, not a compromise. Save the obvious joke — a catchphrase lands once, at the very end. Three collisions at once: story × picture × sound. Tone: dead serious, nobody winks — the comedy is the collision.
- **The full-treatment fields** (from the kit's Pyramids plan, read in full round 8): a concept document for anything longer than a single scene also carries the **apparition's rule** — a haunting figure gets one physical law, stated once and applied everywhere (the Pyramids rival appears only in reflective surfaces; the lead notices and does not react); the **protected serious beat** — the one moment marked "played completely seriously, no joke," its meaning written out, which the comedy never undercuts; and the **two-arc split** — the emotional arc and the comedy arc written as separate sections, each checkable on its own terms. The planning document it produces (logline, casting table, look, motifs, story in acts, song-section map, refs needed, avoid-list, no lyrics) is a **starting point, not a plan**: its timings are guesses, and everything is re-timed against the real audio before references are made.
- **The storyboard is a table** with, per scene: time range, lyric, who is on screen, action, camera (shot size, angle, move), location, references attached, estimated cost, and its event count. It is signed off as an artifact before anything fires; the plate step below produces its visual half.
- **Storyboard plates before firing — stick figures, not likeness keyframes (SAUCE/15 §§4–5).** A plate is a photoreal background set plus black stick figure(s) showing the pose: no face, no costume, no likeness, no text, one visible event, camera stated (shot size, focal length, height, side, movement), pose readable at thumbnail size. The plate carries where and what; the reference sheets carry who. Plate types P1–P8 (hook, panel, unison, portrait, destination, damage, guest, outro); guests are stick figures too, max 2, each with one job — guests react, the star acts. Empty location plates for recurring sets sit alongside. Sheets are references, plates are first frames — never send a grid sheet where a first frame is expected. The board is approved as an artifact before generation compute is spent. **The per-scene ref table is printed in the prepro**: for every scene, exactly which refs attach (identity sheets + one composition + max 2 guests, one job each) — never the whole bank, and the count small enough to read at a glance.

Continuity between scenes is planned here, not improvised later: scenes chain **last-frame → first-frame** (the final frame of take N becomes the reference image for take N+1), and long scenes use **resume chaining** (generate, take the tail frame, continue). Cuts land **in motion** wherever possible — a moving camera or moving subject across the cut hides the seam and carries energy.

## 5. CASTING AND LIKENESS

Getting the same person, recognizably, across 20–40 generated takes is the hardest part of the job. What the productions proved:

1. **Stills first, always.** Solve the likeness as still images before any video fires. A character that is not locked as a still will not hold in motion.
2. **Identity has two tracks; pick one per character and never mix them.** **Track A — real person: likeness-in-image.** Identity lives in the reference images only; the person is never described in prompt text and never named in a prompt. Every prompt opens "Use the likeness in image exactly: same man, same face, same costume as the reference images, likeness 101, do not redesign, do not beautify, do not change age." and gives every reference one named job ("[Image1] only for face. [Image2] only for pose. [Image3] only for costume and light. [Image4] only for composition, ignore its text. Preserve identity throughout."). Attach the right three: identity sheets + one composition + max 2 guests. Use the real sheets from the site the user pointed at; never generate substitutes; the credit travels with the character. Prompt text covers action, camera, set, and light only. **Track B — invented character: canon text allowed, marked as such.** The identity canon is a frozen verbatim block, word-for-word identical in every prompt, in a fixed internal order, never paraphrased per take, and marked `INVENTED CHARACTER — canon text:` so it is never mistaken for a description of a real person. Paraphrase is drift. The compact default: a panel sheet plus a ≤60-word identity paragraph.
3. **Conditioning route is chosen per figure, by pilot fire — never assumed.** Fire a small pilot first. The measured record:
   - Panel-sheet conditioning went **0-for-4 in MV-33** (the sheet route failed completely for that figure).
   - Photoreal stills were **refused 6-for-6 in MV-34**, while **description-only text-to-video landed 10/10 KEEP** on the same figure.
   - The 2026-11-27 correction: the default likeness input is **3–4 separate angle images (frontal first)**, not one panel sheet — with three standing exceptions where a sheet is still right. The 2026-12-11 refinement (SAUCE_ROUND_7): the sheet failure was a model mismatch, not a law — a panel sheet works when the model was *trained on panel sheets*, built to that model's spec. Three sheet regimes now stand, each with its own conditions: the hosted generator (failed 0-for-4), H3 R2V (sheet as its own Picture, panels described, shots pointing at panels), and LTX's Ingredients IC-LoRA (one composite sheet, black background, no text, a face close-up plus turnaround per character, product renders for props, one location panel, two-part prompt "Reference sheet: … / Generated video: …", trained at 768×448 / 121 frames — off-spec sizes are out of distribution). When a sheet is used: ≥2048px, one face per sheet. The angle set needs **range**, not just angles: wide, three-quarter, side-profile and action-ready plates (mid-stride, turning, reaching) — a centered passport headshot locks the model into centered talking heads, and the shot names the angle it wants. And a scene's first frame is a **shot-specific anchor — the character in the scene's setting** — never the raw character sheet or a neutral-backdrop portrait: a sheet used as a first frame bakes its studio lighting into every scene (venetanji's trap).
   A route that refuses is **reclassed, never re-fired unchanged.** Change the input class, not the wording.
4. **Face scale matters:** the face must be ≥20% of frame height in conditioning images and in singing takes, or identity and mouth sync both fall apart. In action takes the opposite bound holds: face under 40% of the frame, takes 8s or less on the likeness lane, ending facing camera where likeness returns.
5. **Track B identity descriptions are affirmation-style** (invented characters only — a real person is Track A and is never described): state what the person IS, in full sentences, with race and nationality stated accurately and plainly. Drift lives where descriptions are silent — every attribute you leave unstated is an attribute the generator re-rolls per take. Fill the description until there is nothing left to improvise.
6. **On the hosted route, naming a real person in the prompt is the refusal trigger.** The likeness lab proved it by A/B: the same figure, named, refused; described, landed first try. That is a fact about the hosted generator's filters, not a creative law, and the description route it measured is a record, not the current default: SAUCE law (SAUCE/02, SAUCE/15 §7) supersedes it for real-person work — never name them, and never describe them either; likeness-in-image with one job per reference carries identity, because a text description gives a stranger ("goatee guy") and the take is dead. Description-only remains a measured fallback lane (MV-34, §5.3) to be reclassed into deliberately, not a habit. On the local route (§5.16) there is no provider filter to trip, and likeness work is done directly. Route by lane, not by habit.
7. **The buff pass:** exaggeration goes in the body, faces stay faithful. (The user's favorite read of a recurring character was the exaggerated-body version.)
8. **Body placement law:** butt on the back only. (Earned the stupid way.)
9. **Master-set drift repair:** keep a master set of approved stills per character. When a take drifts, repair against the master set — re-anchor with the master images, do not just re-roll and hope.
10. **Face + full-body pair, bound as one person** (the Cannon's rule, confirmed by our drift record): every recurring character carries both a full-body/outfit ref and a dedicated hi-res face close-up, and every prompt that uses them binds the two as one person. Full-body alone drifts faces on singing close-ups; face alone loses body proportions. When a real face is the source, the real photo anchors first and is never beautified; the face close-up is made from both the full-body ref and the original photo, so the outfit matches while the face stays anchored to the real source.
11. **Refs are made on the character's home background** — the location they are mostly seen against, never a studio void or a grey lineup backdrop. A ref's background follows the character into close-ups set elsewhere. Every close-up carries a background lock naming its plate, and every scene with a character carries a location ref. Location plates are people-free and are inspected in full before firing: the Cannon's record has a plate's backwards basketball hoops inherited across 27 scenes because nobody looked. And the backdrop votes: in a wide shot with three or more characters, several plain-grey portrait refs can **outvote the one location plate** — the SexyBack takes started in the real set and dissolved at 0:04–0:06 into a grey studio lineup. Stage multi-character wides **in depth** (one figure foreground, the rest 15–60 feet back in the set), carry the explicit lock "the location fills every frame; no fade, no dissolve, no line-up facing camera", and check the END of the take, where the dissolve lives.
12. **Eyes need a real-eye ref.** If eyes show in the video (glasses or mask come off), a ref showing the real eyes is in the bank before firing. Faces that drift at distance carry 2–3 face refs (front, three-quarter, profile) and sing their lines in MCU/CU, never in mid or wide shots.
13. **A reference beats the prompt for wardrobe and state.** A new look is a new ref, attached only to its scenes. A lasting change (injury, damage, costume state) gets its own ref, made as an edit of the approved master — never described in words only.
14. **A face ref is attached once per scene.** When one actor plays two roles sharing a face, the face ref attaches once; the roles carry separate full-body refs and separate speaker identities, and shared scenes state they are two separate people with the same face who never swap clothes.
15. **Hero props get their own ref.** A logo or hero prop that must stay crisp in wides gets a dedicated prop ref attached alongside the character refs — never buried inside a character ref or a shared crowd ref. Screen graphics are described, never attached as prop refs. On-screen text is never generated; it is added in post (section 10).
16. **The local route — likeness-heavy work and the remake lane** (user directive, 2026-12-11: remaking famous videos with recognizable casts is a wanted house lane). Hosted filters are the source of nearly every likeness refusal in this record; local open-weights models (the workstation's ComfyUI stack: Qwen-Image-Edit, FLUX, H3/LTX) carry no provider moderation layer, so likeness work there fails as fixable quality problems, not refusals. The identity ladder, ranked by the 2026 production guides: zero-shot adapters first (InfiniteYou for the highest match; FLUX.2 native multi-reference, up to 10 refs; FLUX Kontext for iterative edits; InstantCharacter; PuLID; InstantID + IP-Adapter FaceID at weight 0.6–0.8, CFG 4–5), always paired with a face-detailer pass that re-renders small faces with the same identity source. The fast edit rung is **FLUX.2 klein 4B** (Apache 2.0 — the 9B is gated under a non-commercial licence, so the 4B is the one that ships): fp8 at ~8.4 GB VRAM, distilled 4 steps CFG 1 at about a second an image, references fed as ReferenceLatents, prompts that describe only the change and what must stay, output resolution kept close to the input; reliable at 2 references, workable at 3–4 — the draft and edit tool for turnarounds and plates, not the final stills tool, and its rendered text is never trusted (the wordmark rule). For a recurring cast member, the gold standard is a **character LoRA** trained on the approved turnaround set (§5.17) — the angle views double as the training dataset (~30 images, 1,500–3,000 steps, rank 16–32). The user's own standing lines still govern what gets made (laws 5–7); this section governs where likeness work runs. For local lip-sync finishing on that lane only — never as a substitute for the singing gate, per-syllable sync, and independent verification in §9 — **LSDub** (HumanjavaEnterprises/comfyui-lsdub, open weights, Apache-2.0) warps the singer's own harvested mouth — teeth, lips, tongue lifted from the take's best frames — to the vocal instead of regenerating the shot: faces ≥240px get the full treatment, 120–240px are cropped and upscaled first, wide shots are flagged for a recut rather than faked, and every shot is scored (sung onsets met by a mouth rise, p/b/m closures met by shut lips, stray shuts counted, mouth-rise lateness per syllable as median and p90). Local H3 numbers that govern this lane: legal lengths are 17k+5 frames, and the video and audio clocks agree exactly only at 39, 90, 141, 192, 243, 294, 345, 396 frames; turbo/distilled schedules barely apply references (reference shots want turbo off or ~25 steps) and speech needs 12+ steps because audio converges later than video; refine passes run denoise 0.1–0.5 at a low sigma shift (at the generation default shift, even denoise 0.10 discards 40% of the source); H3 takes no negative prompt — all H3 prompt craft is positive description. **The local file and sampler canon** (Darksidewalker's measured guide, the deepest local-H3 document in the record): render with the `pruned_int8_convrot` checkpoint (~1% measured deviation from bf16, invisible in a render), the Qwen3-VL encoder as int8_convrot, and the standard int8 video VAE — the SOL VAE decodes faster but leaves faint seams on its 128-px grid on smooth skin. GGUF does not carry this architecture (no room for the rotation contract or the protected structural tensors). Sampler `euler` + `simple` — the stock res_multistep default misbehaves on merged and turbo builds, and a large share of "this turbo is bad" reports are solver choice. Base 30 steps CFG 3, turbo 8 steps CFG 1, shifts 12/3 unless the file ships its own pair. Most gains land by step 16; high-frequency detail improves to ~50; reference adherence needs steps because reference tokens ride every step. There is a floor: below ~0.2 MP (never below a 240 px short edge) H3 falls apart — one token per 32 px leaves too little grid for attention to hold a scene. **Continuity is a latent session, not a last frame**: pin each take's video+audio latent checkpoint, continue from it with an overlap tail (22 frames by default; smaller frees the change, larger locks harder), one contract per session (family, build, LoRAs, shifts, canvas), anti-burn LoRA ~0.5 from the second clip, and review the audio seam, not just the picture. Finishes: latent upscale ×2 is gentle; Hi-Res Regenerate at start noise 0.6 adds real detail and still holds the shot — the published 0.909 recipe re-draws instead of upscaling. Never stack finishes; finishes never touch the audio. Two shipped open-source pipelines implement the whole local cannon and corroborate each other: **Lily Cut** (bar-aligned clips of 2–5 bars, 55 shot templates, per-member references, singer assignment from the vocal stem, the Native Audio Lock node that locks the song into the H3 audio latent, a render queue that resumes after power loss, frame-accurate stitching, optional VideoSeal provenance watermark) and **OneShot MV** (energy-tiered cutting — long shots in quiet parts, a cut per bar in verses, a new face on the beat in the chorus; a vision check on every portrait; SyncNet-scored take checks; looks-on-the-drop via a pose guide taken from the lead clip; drum-stem-driven cutaways and post FX; EDL/FCP XML export). LTX also has **ID-LoRA** (a reference image plus a short audio clip gives new clips with that person's appearance and voice) and **Dub-It IC-LoRA** (re-dubs an existing video — new lip movements and audio matching target text, identity preserved), and its IA2V defaults are measured: 1280×720, distilled LoRA 0.5, two-stage 8+3 steps, image strength 0.7 then 1.0, frames at 8k+1, prompt enhance off when exact text matters; LTX takes a negative prompt via NAG at CFG 1, H3 does not. The **performance-transfer route** (round 7): when a scene's motion matters more than its novelty, don't generate the movement — inherit it. Wan2.2 Animate takes a character image and a driver video and puts the character into the performance (motion and expression transfer, or character replacement in an existing clip; SAM 3 masking, a relight LoRA to blend, FP8 for quality or GGUF Q4 for low VRAM; UNI3C borrows the camera move too), and Wan2.1 InfiniteTalk supplies the audio-driven singing/talking over long sequences (expect colour shift past about a minute on image input). For the remake lane this is the direct machine: take the original's performance, put our cast in it. And the turnaround machine is now a template, not a craft project: Qwen-Image-Edit-2511 with the Multiple-Angles LoRA and the 3D Camera node — drag the camera in a viewport, the node writes the exact angle phrase (8 horizontals × 4 elevations × 3 shot sizes), turbo at 4 steps CFG 1 for drafts and 40 steps CFG 4 for keepers. For full-length local LTX work, **AudioLoopHelper** (fblissjr) is the reference build: the song frozen via `noise_mask=0` so the picture generates against the waveform, loop timing from integer latent counts, per-section keyframe re-anchoring against drift, and a retake workflow that regenerates one [start, end] window with the rest held as fixed context; its audio-only IC-LoRA adapters (strength ~0.5) steer a render from a reference audio clip alone.
17. **The turnaround workflow — building the spinning character sheet.** Lock the canon front view first (neutral pose, nothing held, a plain ground line under the feet). Build the views one per run, accumulating references — front → three-quarter (sees the front) → side (sees front + three-quarter) → three-quarter back → back (sees all previous) — with literal camera language per angle (both eyes visible / one eye visible / no face features visible) and a flat, orthographic camera. The full spin is five views (front, 45°, 90°, 135°, back); three (front, side, back) is the minimum. Check every view against the guides: feet on the same ground line, head-top at the same height, and one-sided details on the character's own correct side in the back view (the mirror trap). Local tooling: the H3 Image Character Sheet Builder renders the whole sheet in one pass (full-body row + face close-up row, so proportions agree across views by construction); Qwen-Image-Edit packs (e.g. Consistent Character Creator) build it as modular groups with a dataset export. **The sheet is a creation artifact, not a conditioning input**: slice it into separate per-view images, which become the angle refs of §5.3 and the LoRA dataset of §5.16. (This is why the formation ban, §7.3, does not apply: that ban is on conditioning with a group image of several people; a turnaround is one subject, and it is sliced into singles before use.)
18. **The reference budget** (measured on local H3, wordbrew's toolkit). A reference image costs a fixed token share — one latent frame's worth — while the target grows with duration, so a reference's grip collapses as the clip lengthens: three references hold ~19% of a 39-frame render and ~3% of a 294-frame one; past some point the source's own appearance wins over the reference. Short scenes are how references keep their grip. On local H3, **three character references held motion in testing; a fourth broke it** — cap character refs at three for moving shots on that lane.

## 6. GENERATION — FIRING TAKES

### The tool contract (measured, not documented — from the video-api lab)

- Inputs are an **ordered list of text and image entries**. There are **zero numeric parameters** — no seed, no duration dial, no aspect dial. Everything is steered in the text.
- **No audio input. No video input.** You cannot hand the tool the song. The take performs to its own generated audio; you line it up in assembly (section 8).
- **An image input is a strong conditioner, never a frame source.** Measured: image-conditioned generations land at frame-difference MAE 43–52 against the reference versus ≈111 for unconditioned control — the image steers look, pose, and palette hard, but the output is a new performance, not the image animated. Plan for performance, not playback.
- **Duration is steered in text and it is exact:** "exactly 5 seconds" in the prompt produced 5.000s output; unstated duration defaults to 10.000s. Fire only **5-second or 10-second** durations.
- **Aspect is steered in text and text beats image:** state "16:9 landscape" in words. If aspect is unstated, the output adopts the aspect of the input images — a portrait conditioning still will silently make a portrait video. (This exact failure shipped once. State the aspect every time.)
- **Output audio is a lottery.** Some takes come back with speech, some with music, some silent. Never plan on a take's audio being usable as anything but a lineup reference.

### The prompt build

Every take prompt is built in a fixed construction order (do not reorder; prose order outranks timestamps):

1. **Identity opening + framing, first sentence.** Track A: the likeness opening (§5.2) with every reference given one named job — face, pose, costume and light, composition (ignore its text). Track B: the marked canon paragraph, verbatim. Framing rides with it: medium close-up or tighter for singing, mouth unobstructed, facing camera; wide shots are cutaways, never singing takes. Identity, framing, and vocal ownership are restated in every prompt; consistency degrades faster than length hurts.
2. **The performance window or the scene event.** Singing: the exact line quoted **at least twice**, once early and once near the end, with times — "From 0.0 to 3.2 seconds, [NAME] sings clearly and articulately, mouth opening and closing on the words 'exact lyric line'." No line in the prompt, no singing. Budget 2.5 words per second; a line that does not fit splits across two takes, never crammed. Action: the one visible event in motion language, following its stick plate (below), mouth remains closed, ending facing camera. **Describe the motion, not the image.** "She turns, laughing, and points at the camera" generates; "a woman in a kitchen, happy" stalls. Frame 0 is already mid-performance or mid-event, never a neutral warm-up.
3. **Silent mouths, immediately after the vocal window.** One singer per prompt; call-and-response is two takes. Every other visible character gets the closed-mouth rule, in the closed-set forms only (open-ended mouth instructions smear; the recognized set: "mouth remains closed", "mouth remains closed and still", "mouths stay closed", "closed-mouth", "remains silent", "stays vocally silent" (the one list, SAUCE/02 §4) — "with mouth closed" is not a recognized form). After every line: "His lips close the moment the line ends." Off-screen lines take the timed form ("From X to Y an off-screen voice speaks; [NAME]'s mouth stays closed during it"); instrumental spans are written positively ("mouth remains closed and still throughout"). Silence seconds are written out, never skipped. Non-lexical sounds (held notes, chants, ad-libs) are spelled phonetically in quotes plus their behaviour, never skipped.
4. **The articulation clause, always, on singing takes:** "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth." Banned in singing prompts: "whisper", "mumble", "hushed", "softly", "under breath" — each instructs the mouth to barely move. Performance is tells, not labels: 1–3 physical tells pinned to musical events (eyes close on the held note, jaw tight before the line) plus one delivery adverb per line; emotion adjectives alone ("furious", "joyful", "dramatic mood") are banned as direction.
5. **Business scheduled around the vocal window.** Entrances, pointing, walking, prop handling, camera moves, and loud described events go BEFORE the first word or AFTER the last — never stacked on the singing. Every competing action on the vocal window is a tax on the mouth. Prose order outranks timestamps: when a line conflicts with a staged event, move the line later in the prose.
6. **The look block — the real-camera 7 as facts.** (1) Light source: position, direction, shadow; never just "cinematic lighting". (2) Focal length: 24 environment, 35 natural, 50 eye, 85 portrait, 135 compressed. (3) Camera position: height, distance, side. (4) Real human detail: pores, stray hair, blinking, clothing creases; no plastic skin. (5) Physical movement: gaze before head, fingers wrap before they lift, cloth lags behind the body. (6) Every camera move has a reason; slight handheld is fine; no mechanical orbit. (7) One grade across all shots; never write "8K". Formula order matters and differs per model dialect: what leads the prompt is what the model weights most. Put the subject and action first, style last.
7. **End state.** Lips close and stay closed; a stable end pose assembly can cut on; action takes end facing camera, where likeness holds.
8. **Duration + aspect sentence** ("exactly 10 seconds, 16:9 landscape").
9. **The ban stack + {END} footer, verbatim**, closing every prompt the same way: "No text, no watermark, no logos, no extra limbs, no morphing, face unchanged from reference." Text is added in post or code, never asked of the generator.

**Stick plates stage the action takes.** A plate is a photoreal background set plus black stick figure(s) drawn over it showing the pose — no face, no costume, no likeness in the plate, no text, one visible event, camera stated (shot size, focal length, height, side, movement). The plate carries where and what; the references carry who. Submit plate (staging and action only — no stick figure in the take) plus likeness references. Guests are stick figures too, max 2, each with one stated job; guests react, the star acts. Plate types P1–P8 and the full method: SAUCE/15 §§4–5. Sheets are references, plates are first frames — never send a grid sheet where a first frame is expected.

**Plain refusal-safe verbs; hype refuses.** Write catches, presses, puts back, sits, turns, hands, shakes his head, grins. Never "erupts", "burst open", "TWICE… louder… BIGGER", "chaotic energy", stacked superlatives, or maximal crowd staging — intensifier language and maximal staging are measured refusal triggers (§7.4), and plain verbs with solo staging are what landed. Energy is tells and behaviour, never superlatives. A crash-out is given to a guest, never the star, and only when it lands the joke.

**Paste-ready shapes** (fill, do not reorder; Track B swaps the likeness opening for the marked canon paragraph):

> Singing: "Use the likeness in image exactly, likeness 101, do not redesign, do not beautify. [Image1] only for face. [Image2] only for costume and light. Medium close-up, face large in frame, mouth unobstructed, facing camera, [set], [light source and direction], 85mm, camera at [height, distance, side]. From 0.0 to [X] seconds he sings clearly and articulately, mouth opening and closing on the words '[exact line]', clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth. [Other character] mouth remains closed. His lips close the moment the line ends. [Business after the last word]. He sings the words '[exact line]' — nobody else sings. Steady camera, [one grade]. Exactly [N] seconds, 16:9 landscape. No text, no logos, no extra limbs, no morphing."

> Action: "Use the likeness in image exactly: same man, same face, same costume as the reference images, likeness 101, do not redesign. [Image1] only for face. [Image2] only for costume and light. Follow the stick-figure direction plate for staging and action only — no stick figure in the take. [One visible event, plain verbs]. [Guest reacts — one job]. Mouth remains closed. Ends facing camera, [button]. [Focal length], [light source], [camera position and move with its reason], [one grade]. Photorealistic, calm, no crash out. Exactly [N] seconds, 16:9 landscape. No text, no watermark, no extra limbs, no morphing."

> Stick plate: "16:9 storyboard direction plate: [location, photorealistic set, light source and direction]. [Stick figure position and pose, one action]. [Second stick figure + its one job, if any]. Stick figures are drawn direction lines only, no face detail. Camera: [shot size, focal length, height, movement]. No text."

**Before / after.** BEFORE (fails — no line, business stacked, mood label, hype): "A man in a leather jacket stands on a rooftop at night, city lights behind him. He points at the camera, kicks a can, and walks around. Cinematic, dramatic mood. 10 seconds, 16:9." AFTER: the singing shape above — likeness opening and binds, medium close-up at the microphone, the exact line quoted twice inside a timed performance window, articulation clause, lips closing at the line's end, and the pointing moved after the last word into the mouth-closed span. Why: a prompt with no quoted line gives the model nothing to perform; business is not banned, business is scheduled around the vocal window. Full autopsy: `THE_SINGING_TAKE_GUIDE.md` §5; more pairs: SAUCE/11.

Prompt discipline:
- **Requirement load is real.** Every requirement you add costs the others. Keep a take prompt to what that take must do; the tail of an over-long prompt gets dropped by the model — put the must-haves early.
- **A camera move is four facts, not a word** (Director's Wiki, round 8): path, framing, subject relationship, endpoint. The movement term is a creative cue, not a guaranteed control — whether the take actually followed the move is a review item at QC, never an assumption.
- **Negation rules differ per model.** Some models honor "no X," some treat a negative list as a menu. The photoreal-negative-list trap: a long list of "no blur, no distortion, no extra fingers" on a photoreal prompt measurably made outputs worse and refusals likelier. Use positive statements of what IS in frame; use negatives sparingly and only where that model is measured to honor them.
- **Transliteration prompting:** for lyrics in another language or names the singer must pronounce, spell the generation prompt's lyric line phonetically so the mouth shapes come out right. The true lyric sheet remains the QC authority — transliteration lives in generation prompts only, never in the sheet, the subtitles, or the record.
- **Role sentences with negative boundaries:** when a character must NOT do the obvious thing ("the guard does not react"), state the role and its boundary as a positive hold: what they do instead, held for the duration. Binding stability comes from repeating the hold, not from the word "don't."
- **Orientation and motion vector, per subject, per scene** (the Cannon's official syntax): every named subject gets its facing and travel direction stated — "(profile, facing frame-left; walks right to left, easy pace)." Characters walking toward a frontal camera are written as a backward-tracking camera; tracking behind them is "seen from behind, backs to camera," so front-facing portraits are not animated walking backward.
- **Blocking is restated, never inherited.** Multi-person scenes carry a written blocking map (seat by seat in a car; side of frame and depth for each person), and every scene restates who is sitting, standing, or on the floor. Posture implied from the previous scene is how people swap places between cuts. A look between two people gets its own single — never "looks back at her" inside a two-shot.
- **Concrete space, in words and feet.** No vague distance words ("distant," "silhouettes") — the model amplifies them literally; write proximity in feet and show emotional distance as body language (turning away). Rooms get size locks ("small, cramped, packed, no empty floor"); a bare room name renders as an arena. Never name a set piece the location plate does not show. A vehicle interior needs its own dedicated interior plate or the seating scrambles.
- **Prose order beats timestamps** (the Cannon's direction law). The model follows the order of the shot prose over the onset time: an event written before the line plays over the line, and the mouth performs over the silence after it. Entrances, reveals, set pieces, time-lapses and pull-backs go before the first word or after the last, or carry their own stated time inside the scene. Time an event; never stack it on a line.
- **H3 prompt structure** (the official guide's shape): subject definitions first — every attachment named, with what to keep and what to drop from it — then numbered `[Shot N]` blocks (the first at 0.00 with no timestamp, later shots opening with a single cut time, never a range), dialogue inside `<d>` tags, on-screen text in double quotes verbatim, and the soundscape and non-diegetic-music fields filled or marked N/A. Skipping the keep/drop line is why references get "ignored". A keyframe run states its alignment out loud ("at 0.00 seconds, <Picture 1> is fully referenced") — the model does not infer first frame from last. Quality words do nothing and burn tokens; 100–200 words doing the work beat 600 of prose. Canvas is a behaviour setting: the same prompt and seed produce different dialogue at different canvas sizes, so lock the canvas before tuning the prompt, and upscale a take that works instead of re-rendering it bigger.
- **Dialogue staging budget** (the wiki's staging guide, which matches our own record): one line per shot by default; about 40 words and 6 lines a minute; at least 35% of runtime silent; never let a line describe what the picture shows. After each line, write that the speaker's lips close. Show the speaker's moving mouth for about half the spoken seconds and give the rest to reactions and hands; a reply can play over the listener as an off-screen voice with the listener's mouth closed.
- **Loud described action steals the mouth.** The model performs to the whole scene chunk, including sound it generates for described events: in the Cannon's record a splash louder than the line drove the mouth from the splash, and a described phone bursting out of a lake replaced two words behind a singer in close-up. Keep loud described action out of performance windows; land hits before the first word or after the last. A steady music bed under the vocal is fine.
- **Delivery words still the mouth.** "Whisper", "mumble" and "hushed" ask for a nearly still mouth, which reads as broken lip-sync — ask for clear, articulated delivery. Reaction scenes (a crowd roars, a character laughs) are written as physical action, never with a sing, rap or whisper verb.
- **Describe bodies positively.** State what the body IS ("one smooth body, two arms, two legs"); a negative ("no tail") makes the named thing more likely. Crowds and transformations carry "exactly two arms" and "each character exactly once." Any raised arm names where both hands are. Never turn a character back-to-front in one take — a third arm grows; cut instead. For non-human characters keep the camera in front: the model invents whatever the ref does not show, and orbits and back views grow tails, extra faces, and duplicates.
- **Trigger words are prompt poison.** Freeze and horror words ("stop cold," "freeze," "scared out of her mind") and un-timed speech words ("he does not sing," "whispers") break takes; describe concrete physical actions in a fully lit room ("lips pressed together"). Profanity substrings and weapon/standoff words trip input filters even inside innocent words — convey tension through posture, lighting, and eye contact (see also the bisection triggers, section 7.4).

### Volleys

- Fire in **volleys of at most 6**, hook scene first — the opening scene's take sets the video's ceiling and its stills feed later chaining.
- Every take is logged in the take history with telemetry: prompt version, conditioning inputs, **refusal latency, frames-before-verdict, face scale**, outcome. The telemetry is how refusal patterns get diagnosed (section 7) instead of guessed at.
- **One named reroll axis.** When a take misses, the re-fire changes exactly one named thing (the axis: framing, motion, mouth state, conditioning). Random re-rolls teach nothing and burn budget.
- **Two denied rerolls retire the slot.** If a slot refuses or fails twice on rerolls, restage the slot differently (different form, different staging, cutaway instead of singing) — do not fire a third time into the same wall.
- Cross-MV callbacks (the msg-932 rules): a clip may cameo in a later video under strict limits — each clip used once, never within 30 seconds of another callback, coverage shots only, never a singing close-up. (Applied 3 times in MV-30.)

## 7. REFUSALS AND FAILURE DOCTRINE

Refusals are data. The apparatus:

1. **Diagnose the checkpoint.** An **input refusal** (the prompt/images are rejected before generation — fast, no frames) is a different problem from an **output refusal** (generation runs, frames come back blocked or the take is killed at review). The fix for one does nothing for the other. Telemetry tells you which: refusal latency near-zero = input; frames-before-verdict > 0 = output.
2. **The same-day refire ban.** Re-firing a refused setup the same day landed **1 in 19 (5%)**. A refusal means the route is reclassed (section 5.3): change the input class — stills → description, panel → angles, named → described — or wait for a genuinely different staging. Never re-fire the refused thing unchanged and call it persistence.
3. **Formation stills are banned as conditioning** — measured 0-for-9. Group-formation reference images do not survive conditioning; condition on individuals and compose in the prompt.
4. **Refusal bisection.** When a scene refuses and the trigger is unclear, bisect: fire halves of the prompt (characters separately, staging without the action, action without the intensifiers) until the triggering element is isolated. MV-34's triggers, found this way: name-hook load (a real person's name anywhere in the prompt), intensifier language, and maximal staging (too many superlatives stacked). All three are now prompt-review items before any fire.
5. **The bad-word beat-cut rule.** If a specific lyric word reliably kills takes, cut the beat: stage that word on a cutaway, a graphic, or a reaction — the word still lands in the song and the subtitles; the mouth in frame is not singing it.
6. **Refused hooks ship as wordless covers.** If the hook scene cannot be generated as staged, the fallback is a wordless cover of the hook (form, graphic, or spectacle carrying the same song span) — the video ships whole rather than not at all.
7. **429 is the only stop.** Rate-limit = hard stop, probe again in ~30 minutes, resume when open. A 429 is not a verdict on the work; it is a closed door that reopens.
8. **Log every refusal** with its telemetry. The refusal log is a technique mine: patterns across refusals (face scale, name hooks, intensifiers) became standing rules. An unlogged refusal will be paid for again.
9. **The control-scene diagnostic.** A run of input refusals may be the platform or a ref, not the prompt. Fire ONE scene whose refs are only plain location plates. If it passes while every character-ref scene fails, the fault is in a ref — bisect the refs, not the wording. (The Cannon's Ænema case: 11 rejections that turned out to be a ref-processing bug, found this way.) Run this before the third prompt rewrite on any refusal streak.
10. **The moderation-ref swap.** Some refusal classes live in the reference image itself: in the Cannon's record, a tight bare-shoulder close-up ref bounced 12 of 13 scenes carrying it as content moderation, and the covered full-body ref of the same character cleared 12 of 12 on the first retry. When one ref correlates with a refusal streak, swap the ref — same person, different framing — before touching the prompt.

## 8. QC — THE GATES

Every take passes the gates before it may enter assembly. The gates are defect-catchers with numbers; the final master additionally passes the **ear test** (section 8.2).

### 8.1 Take gates (G1–G8)

- **G1 — Identity:** the character is recognizably the canon character, face ≥20% of frame height in singing shots, no drift against the master set.
- **G2 — Event:** the named event of the scene visibly happens. If a cold viewer cannot say what happened, the take fails regardless of how good it looks.
- **G3 — Motion:** the motion motif is present and differs from the neighboring scenes' motifs.
- **G4 — Clean frame:** no extra limbs/faces, no text artifacts, no watermark garbage, no child figure anywhere near an innuendo lane (hard law), no licensed character appearing as itself.
- **G5 — Duration/usable span:** the take contains a usable span at least as long as its planned slot, with the performance inside it (see the singing-sample rule below).
- **G6 — Counted content rules:** the scene's counted requirements (props, people, repetitions) are counted in the actual frames, not assumed from the prompt.
- **G7 — Lyric truth (the screening gate):** ASR the take's own audio (Checkpoint B config: distil-large-v3, vad_filter on, no conditioning on previous text) and compare against the sheet. **Wrong-lyric overlap < 0.5 = reject.** Screening thresholds: avg_logprob ≥ −1.0 and mean word probability ≥ 0.5 to pass screening; shipped takes measured at 1.00. Hand-check overrides exist for known ASR failure modes (ASR mishears names and homophones — a flagged take gets a human-ear listen before rejection, and the ASR error is logged, not silently fixed).
- **G8 — Singing gate + sync class (SAUCE/24/25):** only lips/SINGING slots with a known song span enter sync; contact sheet viewed, singing throughout. Per-syllable alignment under 80%, any BAD-SYLLABLE (outside 25–300%) or BAD-GAP (outside 25–200%), or a mouth that never opens classifies the take refused/hopeless before assembly time is spent on it. Envelope correlation is not a sync class and not evidence of lip-sync.

**Non-singer rules (from the Cannon's record, each one paid for there):** never show a non-singer during a lyric without the singer in the shot. Two characters who share the same voice never share a singing shot. A singing take that runs 3+ seconds past its last line with the singer's face on screen is cut at the line end or covered with a planned cutaway. Nobody in frame is idle while someone sings: non-singers get a small specific object or fidget — never default bobbing or waving, never unison movement or staring. A band on stage is restated whole in every wide: no member missing, no instrument unplayed or swapped, and the drummer never centered directly behind the lead singer in a wide.

**The wordmark gate (hard fail — user ruling, 2026-10-11):** any frame showing UNC's hoodie must read exactly "~ WuBu ~" in yellow/gold — the tildes are part of the wordmark ("~ WuBu ~ is ~ WuBu ~"). A drifted wordmark is a hard QC fail across every build: re-fire once; if the re-fire drifts too, the take does not ship.

**The singing-sample rule:** judge a singing take on samples at 2s, 5s, and 8s — a take that performs only in its first two seconds is a 2-second take wearing a 10-second coat; plan its slot accordingly.

**The silent-rewrite audit:** generators silently rewrite — a character's stated attribute, a prop, a line — without refusing. The audit compares the delivered frames against the prompt's stated requirements one by one. Anything the prompt demanded that the frames do not show is a rewrite; log it, and either accept it knowingly or re-fire on that axis.

**QC method rules (paid for):**
- A contact sheet is NOT a drift check. When two reads of the same sheet disagree, widen the sample (an 8-frame tile across the take) instead of picking a winner.
- Never judge a small object by region averages — threshold the pixel difference, cluster the hits, require a spatial pattern. Region means dilute a small moving object below the noise floor.
- Never read emotion off a still. A mid-speech open mouth reads as emotion to almost every reviewer; check whether it is a speaking beat before calling it an expression break. Emotion is judged on 1–2 second moving windows only.
- Check the opening frames of every take. A stray opening empty-plate flash is covered by extending the previous take's spare tail — a free fix, not a re-fire.
- Watch the end of every take, not just frame 1. Takes die at the tail; the 2s/5s/8s sampling rule exists because of it.
- **One failed reroll, then fix locally.** Never reroll the same scene more than once. After one failed reroll, the fix is local and free — trim stray opening frames, cover with a cutaway, edge-crop, zoom a still — before a flaw is accepted and disclosed under law 9.
- **The free-fix shelf** (try before accepting a flaw; most are the Cannon's, proven there): chromakey a black/green void over the plate for the exact frame window; fix a wrong-mouth stretch in an action/cutaway slot with the take's own closed-mouth frames (never reversed/boomeranged or frame-blended inside a singing slot or a sync gap — §9); splice the right character in from another take; a merely slow non-singing shot sped up with real frames only (frame interpolation/blending ghosts and is banned in sync gaps — time-morph instead, §9); an early mouth fixed by sliding the take later and covering the gap with a neighbouring cutaway; a black strip down one side cropped to 16:9 and scaled back; a take that runs the wrong way (dry to rain) played reversed; a duplicated background character removed with a local clean-plate edit of that region only, feathered and tracked. Tracking overlays end ~0.2s before the cut. **The local retake shelf** (round 5): a wrong stretch inside an otherwise good H3 take is a window regeneration, not a re-roll — H3Retake freezes everything outside the window as latents and regenerates only the window (video+audio, video only, or audio only), wired with the same sampler and sigmas as the original render, its prompt written as the shot at that moment; Retake Stitch anchors the splice on the base clip's own frames either side of the range. A wrong dialogue line is an Audio Retake Studio job (select the words on the waveform, new take of the line, the mouth repainted; about seven seconds per pass). A soft or wrong-mouthed face is a TaoMate-FVSR job (the soundtrack drives the mouth, a reference frame holds identity, pasted back at source resolution — and swapping the audio makes it a dub). A wrong object or light is a Paintaplate job (paint the first frame, the edit carries through the shot, untouched pixels bit-identical). A take whose tail degrades gets a **Geiru Drop** (LongForge's named fix, round 8): extend the render 17 frames early and cut the tail artifacts off, rather than shipping or re-rolling the take. And when a retime makes the picture obey but the speech comes back rushed, the audio is retimed with the same hold map the video used — never by ear.
- **Review order** (the Cannon's, adopted): (1) correct singer and line timing, judged on frames across the whole performance window, never one still; (2) identity and anatomy; (3) story beat and emotional performance; (4) continuity into adjacent scenes; (5) camera polish and background detail. A beautiful take with the wrong vocalist is a failed take.
- **The story-check taxonomy** — name the failure class when a take fails: **event** (the main event not seen whole), **identity** (a character turns into another, or an unnamed one takes part), **location**, **prop**, **state**. A take report that cannot name its class has not finished the check.
- **Check the last frame, not the first** (Locke-Werks): in image-to-video the first frame is baked in from the start frame and guaranteed to look right; an over-long request returns a valid file of mud or black at the end. The ends get their own checks — stray empty-plate flashes in the opening frames, grey-studio dissolves in the ending frames.
- **Classify the sync error before fixing it** (the wiki's diagnosis guide): fixed offset, growing drift, and wrong performance are three different failures with three different fixes — applying a global nudge to drift makes the start look better and damages the end. Diagnose from clear events (a clap, a lip closure) at the start, middle and end **of the exported file**, not the editing preview. The kit's own take-sound repair adds thresholds — historical screening only, superseded as sync proof by §9/SAUCE/25 (envelope correlation cannot tell singing from intro/talking and its after-numbers are anchor-circular): correlate the take's audio against the song window by window; ignore offsets under 80 ms (a healthy take reads 0 or about +21 ms); cap a repair at 1,500 ms; require trusted windows covering at least 40% of the scene before changing anything; and validate any sync measurer against a synthetic fixture with known offsets before trusting it on real takes. Review the mouth by sound, not by letter (the wiki's phonemes-and-visemes guide): /p/ /b/ /m/ closures look alike, the mouth prepares for the next sound before the boundary, so check a few recognisable closures and releases at normal speed — and for singing, the held vowel as well as its consonants; brief for observable changes, never letter-by-letter poses. And judge continuity the way the viewer does (the wiki's continuity guide): the goal is understandable storytelling, not pixel sameness — a tidy cut still fails if the viewer cannot tell who moved, what changed, or where the next event occurs; keep camera positions on one side of the action axis, and keep a written continuity log of story states beside the permitted-changes list.
- **Judge identity against the permitted changes**: the plan writes down the state changes the story allows (a wet coat after the storm) before generation, so review neither rejects a correct progression nor accepts an unexplained transformation because a frame looks attractive. When a shot drifts, simplify the one variable most likely to expose it and change one factor at a time.
- **Per-take sync offset is measured, not assumed** (SingSync's method, with their numbers): ASR the rendered take, match its words against the vocal slice it was fed, and take the offset as the median of the matched pairs; if the error drifts inside the take, that is exactly what per-syllable anchors (§9) exist for — one anchor per syllable, never one shift, and never splice-retiming that jump-cuts dead time; a take that sings the line twice refuses until sub-span selection exists (SAUCE/27). Their demo estimator measured mean error 0.013s against injected offsets, and their model table is the warning: the same plan sang +0.64/+3.28/+1.68s late on one model and +0.02/+0.02/0.00 on another — no global nudge fixes per-take offsets. The plan side matches: each cut owns a contiguous range, owned ranges tile the song exactly, and the audio fed to a cut reaches 2–3 words into each neighbour so trims land on material both sides contain.

### 8.2 The ear test (governs the master)

The finished master is **listened to, beginning to end, by the producing agent**, before delivery. Voice/character match is a QC item: the right character must be the one apparently singing each line (the MV-5 failure: the cat mouthing the girl's lines — a delivered master rejected for exactly this). If the ear test fails on timing, the rule is **replace the visuals pack, do not wrestle the retime** — rebuild the slot with new takes rather than defending a bad cut, and never re-retime on the same anchors to chase a better number. A scene whose mouth verification reads INCONCLUSIVE (correlation <0.3 or lag not near 0) is delivered, if at all, named inconclusive — never reported as measured lip-sync.

## 9. ASSEMBLY — CUTTING AND PER-SYLLABLE SYNC

This is where the video is actually made. The song plays untouched; the picture is conformed to it.

### 9.1 The ribbon method

- Lay the song down as one unbroken ribbon. **The song is never cut**,
  and song syllable onsets never move to fit a take.
- Singing scenes enter assembly only through the **singing gate**
  (SAUCE/24): lips/SINGING slots with a known song span from the scene
  plan/cutlist — never find-start guessing, which aliases by beats —
  and a viewed contact sheet showing singing throughout. Intros,
  talking, and non-singing portions are not sync material.
- One assembly pass owns the joined file. The joined file is **probed
  before the single master encode** — never encode blind.

### 9.2 Per-syllable sync — the only sync method (SAUCE/25/26/27)

This replaces every older solver ladder, chunk warp, word-landmark
DTW, and envelope retime. A global lag/drift number cannot sync
syllables, and after-numbers computed from the same anchors used to
retime are circular. The tool is `tools/c11/syllable_sync.py`:

1. **Canonical song words, eyeballed.** Use the project's
   SONG_WORDS.json (MV-15…20 keep it in `work/analysis/`). Song-segment
   ASR in isolation hallucinates and drops words; a misheard word can
   pass BAD 0/0 and still anchor wrong (MV-20 S09). Label corrections
   disclosed, timings untouched; zero-duration words drop, overlapping
   ends clamp (SAUCE/27).
2. **Align take words to song words** by sequence; mismatches printed,
   never silently paired; alignment under 80% refuses (exit 4). A take
   that sings the line twice or fuller than its span refuses honestly —
   sub-span selection is unbuilt. Pick takes whose duration
   approximates the span; 10s takes against ~5s spans mostly refuse.
3. **One anchor per syllable** into the monotone-cubic framemap
   (`syl_warp`). State plainly whether anchors are per-syllable or
   word-level; never upgrade an estimate to a measurement. Whisper word
   times are approximate, never exact.
4. **Bands refuse.** Per-syllable speed outside **25–300%** is
   BAD-SYLLABLE; gap speed outside **25–200%** is BAD-GAP; either
   refuses and the render is written `.REFUSED.mp4` — inspection only,
   never deliverable, never renamed into a delivery.
5. **Verify independently.** Mouth motion never builds the anchors.
   Correlation under 0.3, or best lag not near 0, prints INCONCLUSIVE
   and forbids claiming measured lip-sync; say so in the delivery
   message, eye/ear decides. ROI frame-diff can falsify, rarely
   confirm (small/dark/bearded/profile faces); SyncNet-style
   mouth/audio agreement is the real bar. Never re-retime on the same
   anchors to chase a better number — a worse after-number means
   revert or replace the take.

Measured record: MV-24 S11 proof run (22 syllables, 25.2–284%, mouth
verification INCONCLUSIVE); batch 1 delivered 4, batch 2 delivered 11
with 15 refused (SAUCE/26/27) — every delivered clip INCONCLUSIVE or
lag-not-near-0 on mouth verification, anchors per-syllable exact,
measured lip-sync not claimed. That honesty is the standard.

### 9.3 Time-morph law — dead time

- **Time morphing only.** Gaps, breaths, lead-in and tail dead time get
  a plateau speed ramp through the take's whole dead span: ease in near
  100%, fast/slow plateau mid-gap, ease back out. Policies: direct,
  morph-fast, morph-slow, morph-borrow (borrow song time from the
  previous syllable's tail, compress toward the 300% cap, keep ≥80ms,
  onsets unmoved). A hold is allowed only when there is literally no
  dead footage, and over 0.5s it is BAD-GAP.
- **Never jump-cut, fade, blend, ghost, or freeze dead time.** All were
  tried and rejected by the user on 2026-12-24 ("it had a jump cut
  noooo", "FADE EWWW / TIME MORPHING ONLY"); legacy cut anchors parse
  but count BAD-GAP — jump cuts are banned in code, not just in taste.
  Every output frame is a real take frame; `render_retime.py` never
  blends, and a framemap discontinuity is a planner bug to report, not
  a seam to dissolve over.
- **Never retime onto a non-singing mouth.** Anchors sit on actual sung
  syllables only (the MV-2 lesson); a mouth that never opens is
  unfixable by retiming — restage or replace the take.
- Known open gaps, stated not hidden (SAUCE/26/27): borrow only from
  the previous syllable (a long pause after a short syllable, or a held
  first syllable, may have no in-band morph); easing peaks over 300%
  are warn-only while the BAD check is secant-only; hold ≤0.5s still
  freezes when no dead footage exists.

### 9.4 What the old numbers now mean

The pre-2026-12-24 warp numbers — factor capped [0.50, 2.00], comfort
band 0.80–1.25×, capped-QP renderer only, per-word residual budgets,
MV-33/MV-34 within-±120ms counts — are **history, not method**. They
describe masters built before per-syllable sync existed; do not plan,
gate, or report new work against them. The current bands are §9.2's
25–300% syllable / 25–200% gap, enforced by refusal, with the segment
table (`segments.csv` / `segment_table.md`) and error table as the
record. Picture still leads the beat in cutting; syllable onsets
themselves sit on the song, unmoved.

### 9.5 Take-to-slot fit

- Take duration approximates the song span, or expect refusal.
- Alignment ≥80%, word list eyeballed, BAD-SYLLABLE 0, BAD-GAP 0, or
  the slot is restaged/replaced — not retimed harder.
- Easing warns and extreme-but-in-band speeds (a held syllable
  compressing toward 27%) are disclosed in the delivery note with the
  segment table, not smoothed over.

### 9.6 Pacing law (hard gate on the assembled cut)

- Median shot length ≥ 2.5s (mean also ≥2.5s).
- Sub-1s shots: ≤5% of shots AND ≤8 total, each one named in the plan.
- Sub-0.5s shots: **zero.**
- ≤15 segments in any 30s window.
- **Freezedetect = zero** on the master: no frozen frames anywhere.

(The MV-2 lesson underneath this law: the uniform 10-second grid — one take per 10s block, cut on the block lines — made v1/v2 unwatchable. The song's phrasing sets the cuts, never a grid.)

### 9.7 Assembly traps (each one shipped once, never again)

- **Filter order:** `setpts` before `fps` in the ffmpeg chain. The reversed order broke MV-22's first master.
- **Generated-take timestamp offset:** native takes can carry a ~0.125s start_time offset that filter-concat preserves. Conform timestamps in the chain (video `setpts=N/(24*TB)`, audio `atrim` to exact length, audio re-encoded, never copied from a padded join) and verify start_time = 0 and stream durations on the probe.
- **No output `-r` flag** after a setpts chain — it duplicates a tail frame at the vsync stage. The setpts grid carries the timing.
- This ffmpeg build writes `crf=23.0` into the x264 SEI string **regardless of the requested rate control** — SEI is not proof of CRF. Proof is the size differential (section 10).
- **Never one giant filter graph.** Encode each piece alone, then join. A single filter graph over a whole video OOMs (the Cannon's Black Hole Sun lesson; the ribbon method's one-pass ownership of the joined file exists for this reason).

## 10. SUBTITLES — BURNED-IN KARAOKE

- **Burned-in karaoke is the house standard.** A soft subtitle track alone (mov_text) does not ship.
- **Timing comes from the measured song word times** (SONG_WORDS.json), never from ASR guesses and never hand-timed by eye.
- **Text comes from the lyric sheet**, even where ASR hears otherwise. Sheet over ASR, always.
- Format: the full line shown as a block, with **per-word highlight landing 2–4 frames early** — the highlight leads the voice the same way the picture leads the beat.
- Where word times are missing for a line, the fallback is syllable-weight distribution across the line's span, recorded as a fallback in the build notes (each shipped build's fallback counts are in its folder).
- **ASS traps:** the header must carry the full style block including the "Layer" field — a missing field once stacked all 281 captions of MV-29 into one pile. ASS times are centiseconds, not milliseconds — a units slip makes every caption wrong by 10×.
- **Kinetic type** (for graphic/form slots, section 11) uses the five house moves with fixed specs — SLAM, CASCADE, HIGHLIGHT, STACK, ACCENT BAR — with the house palette. Words can carry a section by themselves; a rap or bridge slot with no mouth in it is a legitimate, often stronger, choice.

## 11. MASTER SPEC AND DELIVERY

**Master spec (every MV, no exceptions):**
- 1280×720, 24 fps, H.264 (libx264) **CRF 18**, AAC 48 kHz ~192 kbps, faststart on. **Never MP3 audio inside an MP4.**
- CRF-18 proof = **size differential**: encode the same chain at CRF 23 and compare — shipped builds measured 1.82–2.09× the CRF-23 size. (The SEI string always reads 23.0 on this ffmpeg build; ignore it.)
- Probe the master: exact frame count, stream durations equal, start_time 0, freezedetect zero.

**Delivery:**
- The finished master goes to the user **as a chat attachment**, never a bare link. If the master exceeds the ~50 MB attachment ceiling, deliver a disclosed bitrate-capped encode and say so in the delivery note.
- X/Twitter cuts carry a **3–4s end card**.
- The delivery note is honest and plain: what the video is, what its known flaws are (extreme in-band speeds, easing warns, INCONCLUSIVE mouth verification named as inconclusive — the honest lipsync disclaimer ships with the video, not buried; refused scenes named, .REFUSED.mp4 files never delivered), and what was re-fired or restaged along the way.
- A corrected or rebuilt file is always delivered under a **fresh filename** — never the name of the superseded delivery.
- Provenance lands in the ledger: track md5, take history, gate results, per-scene segment/error tables with BAD counts and sync verdicts, CRF differential. `COMPLETION.json` + `DELIVERED.flag` close the production.

## 12. VISUAL FORMS — THE OTHER HALF OF THE CRAFT

A music video is not a singing contest. The song is the score; mouths are one instrument among many. Every non-singing slot gets a **form**, chosen on purpose:

- **The families (A–I):** singing performance; kinetic typography; visualizers and spectrogram art; montage/collage; graphic systems (counters, lists, diagrams that move); stills in motion (locked stills with camera moves, light shifts, pose cuts); non-singing performance (dance, gesture, tableau); code-rendered graphics (programmatic motion — counters, particles, type systems rendered in code, frame-exact by construction); effects layers over generated footage.
- **Named forms in the bank, each with working rules:** THE LOOPHOLE, THE KEYHOLE, THE FOG SEAM, THE GAG-TRANSFORMATION, THE LIQUID WALL, THE VERIFICATION FREEZE — plus the seam devices THE POSE-CUT (the cut hidden inside a pose change) and THE LIGHT-SHIFT (the cut hidden inside a lighting change).
- **Architecture:** build in layers, one honest tool per job — generator for life, code and post for precision, the song's own grid as the contract between them. A stack of sharp tools beats one big generator hoped at.
- **Slot → form logic:** hooks and choruses can sing; rap, bridges, instrumentals, and structural slots default to forms. A counter hitting on the beat can land harder than a close-up. Never apologize for a section with no mouth in it.
- **Composition model:** three layers — a base (generated scene or still), a system layer (type, counters, graphics), and an effects layer (light, grain, seams). Form QC checks each layer separately before the composite.
- Blender and code-rendered routes are proven feasible on the CPU-only box for the graphic families; the proof gate is a short rendered test before a full slot is built on a new form.

## 13. WRITING THAT GETS SUNG OR SAID

**Writing from the lyrics comes first (SAUCE/15 §2).** The lyric table
— exact words | visible meaning that second | who | prop/set — is the
script; the joke is stated in one plain sentence before storyboarding.
Literal first, dirty meanings stay in the words, repeats grow, lines
with nothing to show get reactions. Invented plot and fluffy wording
over lyrics that already say what happens are the named failure
(MV-38). Storyboard plates are stick-figure direction plates, not
likeness keyframes (§4).

MV work is song-driven, but the same laws govern any spoken line, title card text, or delivery-note copy the production writes:

- **Every line must DO something** — demand, refuse, lie, bargain, confess, block, hand over. A line that only remarks is cut.
- **The Mouth Test:** read every line aloud as a real person in that room, in that moment. Contractions, fragments, repeats, hedges, attitude — all allowed, all human. Measured factory dialogue runs ~200 words/min with 30–50% of the words being human packaging (greetings, hedges, reactions). Lines engineered to be pure plot come out as proverbs and summaries, and the user rejects them on hearing: "they speak like not human." Wording is spoken, never summarized; aphorisms are banned unless the character is established as a proverb person.
- **Plain, direct, ESL-friendly.** Simple words, clear order, no mystery-register indirection. The viewer who catches every word is the design target.
- Beats join by **therefore** or **but**, never by "and then." If two scenes can swap order without breaking anything, there is no story between them.

## 14. OPERATIONS

- **Backup:** text and code to the GitHub repo (file-scoped commits, never `git add -A` in the shared repo); media to the Hugging Face media dataset. Research and production notes are written with references and backed up the same way — the work must survive the agent.
- **Batch intake:** multiple tracks arriving together get a batch table (per-track BPM, section map, lyric match counts) before any single production starts, so the batch is planned as a slate, not a pile.
- **Background machinery is OFF** by user order (2026-12-11; sole later exception was the wuBu3D wizard heartbeat). Do not restart crons, hooks, Freeq, Hermes, or kickstands without the user's explicit say-so — see SAUCE/09.
- **Zombie sweep:** before big runs, sweep for dead processes holding the box; a loaded box OOM-kills ASR and renders mid-flight.

## 15. THE FAILURE MUSEUM (dated, so the next agent does not re-pay)

- **MV-2 v1/v2** — the uniform 10s grid cut. Fix: cuts follow the song's phrasing; pacing law (9.6).
- **MV-2 v4** — warping onto non-singing mouths. Fix: anchors on sung syllables only (9.3).
- **MV-5** — the cat mouthing the girl's lines; master rejected on the ear test. Fix: voice/character match is a QC item (8.2); on timing failure, replace the visuals pack instead of wrestling the retime (8.2, §9).
- **MV-8 v1** — child subject in frame; rejected. Fix: the adults-only law (1.5).
- **MV-22** — first master broken by filter order. Fix: setpts before fps (9.7).
- **MV-29** — missing ASS header field stacked all 281 captions. Fix: full style block, checked (10).
- **MV-32 fix1** — PCHIP warp renderer produced sub-floor warps; rejected at the time in favour of a capped-QP renderer. Superseded 2026-12-24: the current framemap is monotone-cubic with per-syllable/gap refusal bands (§9.2); neither old renderer is the method now.
- **MV-33** — panel-sheet conditioning 0-for-4. Fix: per-figure pilot fire; route reclassed (5.3).
- **MV-34** — photoreal stills refused 6-for-6; description-only went 10/10. Fix: describe, never name; change input class, never re-fire unchanged (5.6, 7.2).
- **Formation stills** — 0-for-9 as conditioning. Banned (7.3).
- **Same-day refires of refused setups** — 1-for-19. Banned (7.2).
- **Portrait conditioning still** silently set a portrait aspect. Fix: aspect stated in text, every prompt (6).
- **Envelope retimes delivered as lip-synced (2026-12-24)** — global lag/drift numbers, anchor-circular after-numbers, non-singing portions and intros retimed as if singing. Fix: singing gate + per-syllable anchors + independent verification, INCONCLUSIVE named (§9, SAUCE/24/25).
- **Jump-cut and fade gap fixes (2026-12-24)** — dead time trimmed by cut, then blended; both rejected by the user. Fix: time-morph only, cut anchors count BAD-GAP in code (§9.3, SAUCE/25).
- **Batch refusals are the system working (2026-12-24)** — 11 delivered, 15 refused in batch 2: line sung twice, span truncating the line, holds with no dead footage, garbled canonical grids. Fix: eyeball word lists, match take duration to span, restage — never force a refused render into delivery (SAUCE/26/27).

## 16. THE BOOTLEG MAP — THIS PIPELINE AGAINST THE CANNON

The user named it on 2026-12-11: **WUBUMV is the Slop Cannon bootleg.** Same machine, built from our own parts, run under our own laws. The map, so the next agent can see the whole thing at once (the full research is in `research/home-slopcannon/`):

| Hosted Cannon | The bootleg (this playbook) |
|---|---|
| Reference Bank — named stills, subset per scene | Master set + identity canon, per-figure conditioning route (§5) |
| Producer — project-aware planning chat | MV_PREPRO + per-line visual sheets, written before any fire (§4) |
| Scene timeline scored against word timings | Canonical SONG_WORDS.json, eyeballed — our clock is stricter than theirs (§3, §9) |
| Singing spans + immutable singer→speaker map | SINGING / CUTAWAY per scene + the singer map in the prepro (§4) |
| Timed-plan validator (5–15s scenes, cast kinds declared) | Plan discipline: CAST LIMIT per scene, cast kinds named in the canon, scene spans from the timeline (§4, §5) |
| Fire — parallel volley, exact quote first | Volleys of ≤6, hook scene first; no quote because there is no spend (§6) |
| Take check against the cast's reference pictures | G1–G8 gates + the ear test (§8) |
| Reroll failed scenes only | One re-fire on one named axis, then a free local fix, then ship with the flaw disclosed (§7, §8) |
| Server assembly, master at PTS 0 | The ribbon method and the master recipe — the same law, kept independently (§9, §11) |
| Credits + human approval of every exact spend | Never-pay law (§1.3); the user's standing autonomy replaces per-quote approval |

Where the bootleg deliberately differs: their generator takes audio in and locks lip-sync natively — ours takes no audio, so we measure against the song and conform in assembly (§9). Their own never-again list concedes why raw Whisper cannot be trusted (§3). Their stack is a hosted credits system or a GPU box; ours is free routes and a CPU-only box (§1.3). Their default clock is Whisper with waveform snapping; ours is canonical song words plus per-syllable anchors with time-morphed gaps and refusal bands (§9, SAUCE/25/26/27). The discipline — reference banks, timed plans, cast locks, take gates, one honest master — is the same discipline, and it is the part that was ever worth copying.

---

*Source record: the Slopcannon skill (full pipeline manual), the video-api-mastery lab notes, the visual-forms catalog, the MV-1…MV-34/MV-37/MV-38 production folders and learning logs in this repo, SAUCE/15 and SAUCE/24/25/26/27/28/29 for storyboards-from-lyrics and per-syllable time-morph sync, the Home Slop Cannon research pack and the Cannon's own published documents as studied in `research/home-slopcannon/` (2026-12-11), and the user's verdicts as recorded in memory. Where this playbook and a project folder disagree, the project folder is the record of what actually happened; this playbook is the method that came out of it.*
