# Timing, likeness, transport and edit craft

Hard-won rules for building a song-driven music video. Each one cost a rejected render, so treat them
as gates, not tips.

## 0. Read the repository before choosing a tool
- The repo already fixes the standing method: `tools/lyrics/README.md` and
  `tools/lyrics/lyrics-extraction-report.md` (lyric timing), `docs/architecture.md` (pipeline order and
  the sheet/ASR split), `tools/mv37/` (MV toolkit: asr37, gate37c, mouth_audit37, assemble37,
  fire_wrap37), `tools/c11_*` (audio/DSP core). Search these BEFORE installing or benchmarking anything
  third-party.
- The exact rules below were already written down in `tools/lyrics/README.md`; re-deriving them by trial
  cost a full render and the user's patience. When a step feels uncertain, the first move is `grep -ril`
  in the repo, not a new dependency.
- A skill index is not the repo map: read the repo docs for *this* track's project dir too
  (`work/*.py`, `work/qc_*/*.md`, handoff notes) — prior sessions left working scripts there.

## 1. Timing law (the one that matters most)
- **Sheet = word identity. Alignment = timing.** Never let an ASR pass decide which words exist; never
  let the sheet decide when they happen. Two separate authorities, always.
- **Backbone is `large-v3-turbo`, int8, `cpu_threads=2`, language pinned, `beam_size=1`,
  `condition_on_previous_text=False`, `repetition_penalty=1.1`, NO VAD.** `small`/`base` word
  timestamps smear on sung audio and the karaoke drifts line-by-line. (Measured here: `small` on the
  mix put only 9/24 words inside their own window; the phrase grid was visibly wrong.)
- **Separate first, then time.** MDX vocal stem (rea-video `stems.py` / c11_sep) is the better clock:
  stem onsets run 0.3–1.1 s EARLIER than mix passes on lead-under-hook lines.
- **Do not verify timing with ASR on 0.2–0.6 s clips, and do not verify by re-transcribing with a
  different model** — whisper hallucinates on fragments ("thanks for watching") and model-vs-model diffs
  measure the model, not the audio. A peak/RMS gate is also unreliable where singing is legato.
  What works: render a vocal-stem spectrogram (`showspectrumpic`) and draw a vertical line at every word
  onset. An onset sitting at the left edge of an energy burst is placed correctly, and any systematic
  early/late bias is visible at a glance in a single image the user can check with their own eyes.
- **Build the timeline from the sheet itself**, never from a legacy timeline file: parse the sheet markdown into section + line records, flatten its words in order, then global-align that sequence against the turbo word list with `difflib.SequenceMatcher(...).get_opcodes()` — `equal` blocks bind sheet word → measured start/end, unmatched sheet words spread evenly between their bound neighbours. Give each line its start from its first bound word and its end from its last, then clamp to monotonic non-overlap. This is what makes the karaoke spell the sheet ("glue", not the ASR's "blew") while still sitting on measured time.
- Cuts land on **word boundaries from the alignment**, never on an invented 3.2 s grid. Karaoke gets
  `\kf` per word from measured durations; interpolated words get a dim colour so guesses are visible.
- **Snap onsets to the vocal before building anything.** Measured on MV-37: even MMS_FA put the first word
  of a phrase 0.3–0.5 s early and dropped some words into gaps. Post-pass: spectral-flux (SuperFlux-style)
  onset envelope on the vocal stem (10 ms hop), move each word's start to the strongest attack inside
  ±0.40 s (weight it by vocal RMS so consonants in silence don't win), clamp monotonic — 280 of 319 words
  moved and the spectrogram lines landed on the bursts. Legato syllables have no attack; leave those alone.
  `build_karaoke.py` needs a `line` field on every word, so attach line ids from the sheet timeline first
  or it dies with `KeyError: 'line'`.
- **Snap with a bound, and take each line's start from its OWN first aligned word.** A free ±0.40 s snap
  can land a line start on the next syllable; measured error reached 1.8 s on one line and read as
  "mushed timing". Keep the snap inside ±0.12–0.20 s, and derive the line start from the first word of
  that line in the current word file — never from a previously snapped timeline, or you are re-snapping a
  snap. Rebuild the line timeline whenever the word source changes (mix → stem, ASR → FA → snapped).
- **Do not verify line timing by distance to detected peaks.** After a snapping pass that distance is zero
  by construction, and on unsnapped times it is large for every legato phrase — both numbers are
  artefacts. The check that survives: cut the vocal stem at the line start minus 0.3 s, transcribe a
  2.2 s window, and require a word at roughly zero offset. Expect a hit on most lines; a line that shows
  a spoken tag before it (an ad-lib like "Let's go!") is genuinely later than the sheet implies — shift
  that line, do not re-snap the whole timeline.
- For a known sheet the principled re-timer is a forced aligner (Qwen3-ForcedAligner-0.6B, or WhisperX
  wav2vec2) — see `tools/lyrics/README.md` and `tools/lyrics/lyrics-extraction-report.md`.

## 1b. Use OUR engines first (they exist; do not hand-roll)
- **`mvass`** (`wubutv-network/musicvideo/c11/mvass.c`, build with gcc from `~/wubu/tools/mingw64/bin`):
  `mvass build <words.json> <out.ass> [lead_s]` and `mvass check <file.ass>`. It enforces the house
  readability gates and prints `KARAOKE GATE: PASS`; the check line reports cue count plus counts of
  cues over 20 cps, over 42 chars, out-of-range durations and missing karaoke — any non-zero is a gate
  failure. A hand-written ASS in Python has no such gates and will ship unreadable cues.
- **`take_sync`** (`WUBUMV/tools/c11/take_sync.c`): windowed cross-correlation of a take against the
  song → IN SYNC (<80 ms) / FIXED OFFSET / GROWING DRIFT / UNMEASURED. Use it on assembled audio vs
  master, or on takes that carry the song's vocal. It returns UNMEASURED rather than inventing a
  number — i2v takes with model-generated audio legitimately read UNMEASURED.
- **`c11_superflux`** + `c11_voice` f0 track + `c11_hpss` harmonic dump: onset detection family for
  syllable/word onsets from the audio itself.
- **MV-35 planner pattern** (`MV-35_golden/work/plan_proof.py`): explicit SLOTS of
  `{kind: uniform|clip, take, t0, t1, s0, s1}` — a take window warped onto a song slot. Visual slots
  carry song+captions with no fake singing. Follow this shape for cut sheets instead of inventing a
  new JSON format each render.
- **`tools/lyrics/scripts/stem_envelope.py`**: 25 ms RMS activity per window on the stem, to answer
  "is anything sung here?" from the separated vocal instead of the mix.
- **`wubutv-network/musicvideo/tools/forced_align.py`** — the real re-timer, and the tool to reach for
  the moment the sheet is known: torchaudio **MMS_FA** CTC forced alignment of the sheet onto the audio.
  `--audio <track> --lines <json: [{i,text,t0[,t1]}]> --out SONG_WORDS_fa.json --total <duration>`.
  Each line's search window is bounded by its neighbours, so the line records must be non-overlapping
  approximations (a sheet-derived timeline already is). Never substitute even word-spreading for this.
  Its printed `mean_score` (commonly ~0.25–0.30 on sung audio) is **not** a quality gate — low scores
  still produce usable timings, so judge the result with the onset spectrogram and the snapping pass,
  never by discarding an alignment because the score looks small.
- **`wubutv-network/musicvideo/tools/build_karaoke.py`** — ASS straight from those words: one cue per
  line, clauses split when the spec demands, per-word `\k` leading the voice by 2–4 frames,
  `--check` prints the counted spec (cps ≤20, ≤42 chars, cue 0.83–7.0 s) and exits non-zero. Same job
  as `mvass build/check`; use whichever the project already wired, never a third hand-rolled writer.
- **`wubutv-network/musicvideo/tools/gate_master.py`** — the master gate: pacing law, timestamp
  hygiene, master spec and CRF-18 proof-by-size-differential. `--master X.mp4 --plan plan.py
  [--song track] [--crf23 file]`; exits non-zero on any failure. Run it rather than eyeballing pacing
  numbers, and treat a PASS as necessary-not-sufficient — it cannot see a repeated portrait.

## 2. Likeness law
- Identity is carried by the **user's own reference images**. Prose descriptions of a face do not hold
  it and actively cause drift.
- Two tiers: **canon** (user references — hero close-ups only) and **approx** (plates from whatever tool
  is available — wides, inserts, reaction beats, montage). Never mix tiers inside one lyric line.
- Back-view / wide / OTS plates are poison as i2v face sources: the model invents a stranger.
- Old-time plates must be edited **from old-time anchors**; rebuilding period identity from a modern
  photo produces "a random guy in a puffy wig" (measured twice).
- Wardrobe string must be **byte-identical** in every prompt; never restyle wardrobe in the same pass as
  touching the face. One wardrobe master image beats any adjective list.
- Naming a period hairpiece abstractly fails: "powdered white wig" renders as a turban. Describe the
  construction ("white powdered periwig with tight horizontal curls at the sides and side rolls above
  the ears") and add the negative ("not a turban, no head wrap"). A character sheet with front / 3-4 /
  profile / back of one costume is the durable fix — the back view also makes back-turned shots castable
  instead of banned.
- **In an i2v prompt, describe motion only.** The start frame carries who he is and what he wears; any
  appearance prose in the video prompt makes the engine rebuild him, which is the single biggest source
  of drift. Name one action, one camera behaviour (locked, or one named move), the physics (dust, flame,
  steam, cloth) and the mouth state at the end — nothing about the face.

## 3. Objective gates (CPU, no GPU needed)
- `cv2.FaceDetectorYN` (YuNet, 228 KB) — face present + face height as % of frame. Gate line clips at
  >=18% face height; reject clips that crop the chin off.
- `cv2.FaceRecognizerSF` (SFace, 37 MB) — cosine similarity to canon embeddings. >=0.55 same man,
  0.40–0.55 wides/montage only, <0.40 excluded. User verdicts always override the score.
- OpenCV 5 **has no `CascadeClassifier`** — do not reach for Haar cascades.
- Freeze scan + tile sheet per take stay mandatory; a take that passes ASR can still be unusable.

## 4. Transport
- loremotion bearer lives in localStorage `sb-<ref>-auth-token` as `{access_token, refresh_token,
  expires_at}`. `lomo_api.creds()` reads a different shape and dies with KeyError 'access_token', which
  looks exactly like "signed out". Read the right key over CDP, then refresh via
  `POST https://<ref>.supabase.co/auth/v1/token?grant_type=refresh_token` with the `anon` key.
- localStorage is **per origin**: read the bearer only after `Page.navigate` to `https://loremotion.com/` and letting the SPA hydrate. Reading storage from whichever tab happens to be active returns nothing and looks exactly like a sign-out — that false negative stops volleys that would otherwise fire.
- Token life ~3600 s: refresh **per volley**, not once per session. `captcha_failed` = expired bearer.
- **A volley that runs longer than one token life dies mid-flight.** Measured: a six-job serial run took
  ~1600 s, five jobs landed and the last came back `captcha_failed` with every retry failing because the
  loop never re-minted. Either refresh on a timer inside the job loop (~40 min cadence) or size each
  volley to finish inside one token; then re-fire only what is missing.
- **A submitted job is recoverable after its poller dies.** Keep the job id in the log; the render
  finishes server-side and can be fetched later by id (same UA/Referer headers) instead of being fired
  again and burning queue time.
- **A 429 is not automatically auth or rate-limit-per-account.** `429 {"error": "You already have 2 MiniMax
  H3 videos generating (limit 1 while the queue is over 100)"}` is a queue-length concurrency cap: run ONE
  worker while the lane's queue is long. A two-worker volley burns every retry and lands nothing, which
  reads exactly like an outage.
- Downloading rendered takes needs `User-Agent` + `Referer: https://loremotion.com/`; a bare urllib
  fetch gets 403 or a 0-byte 200.
- Free image lanes are metered: ai-image-to-image = 1 guest image/day (reset 00:00 UTC); HF ZeroGPU =
  ~240 s/day shared per IP **and** account; Pollinations kontext now 403 without auth. Plan volleys
  around that, and never script cookie rotation to defeat a daily cap.

## 5. Casting discipline
- **No doubling up:** every lyric line gets its own plate; a plate reused across lines reads as a
  mistake. Track plates in a registry with `face_forward`, `brand_text`, `likeness_grade`.
- Gibberish brand text on a hero prop is an automatic reject; real-world logos are a judgement call for
  the user, not for the pipeline.
- Keep rejected material on disk with its verdict — the drift curve is evidence, and the user's eye is
  the final gate on every frame.

## 6. Edit craft (what makes the cut read as a music video, not a slideshow)
- **One held shot per lyric line.** Cut on line and sentence boundaries, not on an even grid: sub-cuts
  every 2 s across unrelated material read as random jumping. Only split a line when it runs past
  ~5.5 s, and split once, at the midpoint. A sane floor is mean shot ≈ 2.5–3.5 s with your longest
  shot carrying the opening.
- **Never animate a still with `zoompan`/push-in.** Zoom rides are what turn a cut into a slideshow and
  produce the "opening is a zoomed-in photo" complaint. Stills either sit static or are not used in the
  film at all.
- **A still IS a frozen frame, so a still-built cut fails the freeze gate and reads as "unfinished
  takes".** Measured: the same plan built from staged stills produced 97 freeze events on the encoded
  deliverable; rebuilt from moving takes with the same timing it produced 0. Build the film from real
  takes only, and report the freeze count of the DELIVERABLE (`freezedetect=n=0.003:d=0.4`, zero events)
  as its own line in the gate report.
- **Get lens variety from crop variants of real takes, not from plates.** Render each usable take at
  full, ~1.18x and ~1.42x centre crops (`var_<take>_<1|2|3>`) — a reframe keeps the motion, so one take
  becomes three framings and a 50-shot cut can be 50 unique sources without a single still. Cap any one
  take family at two appearances per film and rotate takes per OCCURRENCE for repeated lyric lines (the
  same chorus line three times should not be the same shot three times).
- **Span discipline: use a sung clip only when its measured sung span matches the slot.** Measure per take:
  sung span from its own first/last word time (+0.1 s lead, +0.2 s tail) and its freeze runs; then size
  the slot to the span. If a clip's span is more than ~0.6 s off the phrase, use another shot for that
  phrase instead of padding the clip with a clone-frame tail — freeze-padding is the other half of the
  "unfinished take" complaint. Keep slots at or under the take length (a 5 s take supports ≤4.85 s), else
  the assembler's `tpad` clone re-introduces the freeze.
- **Reference sheets, turnarounds and portrait panels never enter a cut.** Scaled into 16:9 they crop to
  coat fabric and studio-white background. They are casting documents; if you must show one, letterbox
  it (`force_original_aspect_ratio=decrease` + `pad`), never crop.
- **Cast from a whitelist of user-approved material, not from a face-embedding score.** SFace rates an
  AI period plate as high as the user's own approved frames, and a canon set that mixes eras lets a
  modern face score high against modern references. Keep canon per era, and treat user verdicts as the
  only real gate.
- **Round-robin the source pools** so no take repeats until the pool has cycled. If a pool is too thin
  to fill the runtime, the honest fix is more plates or more takes — not more cuts from the same shots.
- **Pace by section, not uniformly**: choruses take two cuts per line, verses, calls and breakdown hold
  one. Enforce a minimum shot (~0.7 s) by merging short segments into their predecessor, and extend the
  final segment to the true song end — a sheet whose last line ends before the track does otherwise
  leaves a silent tail.
- **Guard the cut sheet**: assert every segment's source file exists before assembly. An empty pool
  silently produced a `takes/None.mp4` segment that killed the whole render.
- **After two failed string-patches on a generator, rewrite it clean.** Repeated `str.replace` surgery
  silently misses when the anchor text has drifted, which produced a script whose print said one output
  path while it wrote another, then a planner with a NameError from a misplaced block. A fresh 60-line
  script with the invariants written once is faster than a fifth patch. Before any render, assert the
  three invariants in one place: contiguous coverage `0..song_end`, every source file exists, no source
  used twice.
- **Keep the cut sheet contiguous.** Assembly asserts coverage from 0 to the song end, so each segment
  must start exactly where the previous one ended. When no unused source is left for a group, stretch
  the previous segment over the span; never `continue` past the group. A skipped group is a hole, and
  the render dies on the first assert with a message that names the wrong take.
- **Stage plates instead of cropping them.** Crop-to-fill on a portrait plate slices wigs and chins —
  that is the "reference alignment cropped wrong" complaint. Detect the face (YuNet), cut a 16:9 window
  from the ORIGINAL that keeps the whole head with about 10% headroom, and repeat the pass at three
  face-size fractions so one plate yields tight / medium / wide. Three real lenses per plate is the
  cheapest variety available when generation is rate-limited: `scripts/stage_plates.py`.
- **Serialise assembly runs inside one project.** The house assembler writes per-slot segments to a
  fixed scratch directory before concat, so two renders started together overwrite each other's
  `seg_NNN.mp4` and both come out corrupt. Check for a live ffmpeg before starting a second render, and
  parameterise the scratch path if you genuinely need parallel cuts.
- **Review the render as a tile sheet before sending** (`fps=1/N,scale,tile`), scanning specifically for
  modern wardrobe, sheet backgrounds, fabric crops and identical repeated frames. The user judges by
  eye; catching those four in one glance is the difference between a draft and an insult.

## 8. The mouth ceiling, and what word-by-word actually costs
- **An i2v take's mouth follows the audio the generating model invented, not your song.** No cut, warp,
  speed ramp or in-point search creates sync from that footage — the mouth is performing some other
  voice. Say this plainly when it is the blocker; the honest ceiling is far less costly than a fourth
  render that gets rejected for the same reason. Real sync has two routes only: (a) repaint the mouth
  onto the approved take with an audio-driven model (Wav2Lip-class, driven by the separated vocal stem),
  or (b) generate on a lane/model that accepts the song audio as input. Everything else is staging
  dressed as sync.
- Wav2Lip-class repaint is the CPU path: the ONNX model is a single ~140 MB file
  (`bluefoxcreation/Wav2lip-Onnx` → `wav2lip_gan.onnx`), runs under plain `onnxruntime`
  `CPUExecutionProvider`, and takes a 6-channel 96x96 face tensor (masked face + reference) plus a mel
  window (1x80x16) per frame, emitting 96x96 RGB. Verify the input contract with
  `onnxruntime.InferenceSession(path).get_inputs()` before building a loop around it; mel framing and
  the lower-face crop are the two things that silently produce a mush.
- **Word-by-word taking needs a take VOCABULARY, and it is expensive.** Build it by timing each take's
  own ASR and indexing word → (take, in-point); then for every song word pick a take that says that
  word and cut the picture to that word's window, merging adjacent words that share a take into runs so
  a phrase still reads continuously. Measured: with only ~9 castable takes this yields ~127 fragments
  at ~1 s median — visibly choppy, and the user rejects it as jitter. Word-accurate takeover is only
  viable once there are dozens of takes (roughly two or three per phrase); below that, anchor at line
  level and use word timing to choose the in-point, not the cut boundaries.
- **In-point search beats frame search.** When a take cannot be matched to the words, choose the cut's
  in-point from the take's measured mouth activity (most-open moment) and let the line sit on it — a
  mouth already moving under a sung line reads as singing, a closed mouth under one reads as a lie.
- **Do not trust a dark-fraction openness score as an automatic gate at small face scale.** The same
  statistic changes with crop magnification, so a scored gate can pass a plan the eye rejects. Use it
  to RANK in-points, then confirm on the deliverables' shot starts as a tile sheet and judge by eye.
- The repo's `mouth_openness.py` wants YuNet at `~/wubu/tools/models/yunet.onnx` and crashes with
  `!_src.empty()` when a detected box runs past the frame edge; clamp `x,y,fw,fh` to the image before
  cropping. Hunting a take's open span also means many small frame extractions — cache the frames to
  disk once, or the scan takes longer than the render.

## 7. Delivery while the pipeline runs
- **One video per reply, and nothing else in it.** A reply carrying the video *and* an evidence PNG
  delivers only the image — the user reports "you sent me a spectrogram, not a draft". Send the cut
  alone, then send the spectrogram / shot-index / likeness card as its own separate message.
- Send a **rendered draft**, never a description of progress. The spectrogram overlay, the shot-index
  grid and the likeness audit each answer a question the user asks by eye — but they ride in their own
  message, after the video has landed.
- Before claiming delivery, probe the file yourself: `ffprobe` duration/size, plus one decoded frame.
  A file that exists is not a file the relay accepted; state the measured size and duration.
- Media paths in a Telegram reply must be **native Windows absolute paths** (`C:\Users\...\take.mp4`);
  a POSIX/MSYS form is silently dropped and the user sees nothing.
- Keep volleys firing while the draft goes out, and say which queue is running and what gate each take
  must pass — review and generation happen in parallel, not in sequence.
- The user's own screenshots of takes are the best plates available: already approved by the only judge
  that matters, and mid-action. Gate them into the registry and chain the next take from them.
- Number every cut (`SHOT_INDEX`) so "shot 24 is wrong" is unambiguous instead of a guessing game.
- **Encode the delivery copy before every send, and measure it.** Keep the CRF-18 master on disk and
  ship a bitrate-budgeted copy that lands under ~18 MB (`-b:v` sized from the ceiling, audio ~96 kbps).
  A 40–50 MB draft over the relay ceiling simply never arrives, and the reply that called it attached
  reads as a false delivery report.
