# Ribbon Timeline Editing — Online Research

**Order:** Telegram msg 968 (2026-11-23): "learning how to manipulate frame smoothing for frame timing and keeping temporal frame resolution best as we can by cutting or using proper chunk timing / online research how to be a ribbon timeline editor in skills concept and you will understand your timing gaps".
**Companion file:** `02_pipeline_translation.md` (redesign of the WuBu assembly step + draft Slopcannon skill section).
**Method:** vendor documentation (Adobe, Avid/ProVideo Coalition, Pinnacle, Grass Valley, Blackmagic manual text), craft writing (Avid Education, CineMontage, dialogue editors), one peer-reviewed-style paper (WhisperX, arXiv), broadcast standards (ITU/EBU/ATSC via NAB + Wikipedia synthesis). Every load-bearing claim carries a source from the ledger at the end. Claims are labelled **VERIFIED** (vendor doc, standard, or ≥2 independent sources), **PRACTITIONER** (single credible craft source), or **UNVERIFIED** (no adequate source found — kept visible, never silently dropped).

---

## 0. The word "ribbon" — what it names

**UNVERIFIED as an industry term.** No NLE vendor or craft source found uses "ribbon timeline editor" as a named discipline. It is the user's term, and it names a real, documented model: the timeline as **one continuous strip** — historically a literal ribbon of film or magnetic tape — that the editor **cuts, slips, splices and re-joins**, rather than a stack of clips whose playback speed is a free variable. Tape editing was exactly this: locate the sound on the strip, mark it, cut it in a splicing block, rejoin (Tape Op's splicing tutorial; the Edit-All manual). Every technique below is a documented way of solving timing **on the strip** — by moving cuts and content — before anyone reaches for a speed change. That is the sense used in both files.

---

## 1. The trim toolkit: five ways to move timing without retiming

**VERIFIED** (Blackmagic Resolve manual text; Grass Valley EDIUS manual; Webiano knowledge base; HEXART/HVE docs — four independent statements of the same five operations):

| Operation | What moves | Clip content | Timeline length | Timing use |
|---|---|---|---|---|
| **Resize** | One clip edge | Unchanged | Leaves gap / overwrites | Plain trim |
| **Ripple** | One edge + everything downstream shifts | Unchanged | **Changes** | Tighten/loosen globally; closes gaps |
| **Roll** | The cut point between two clips (one grows, other shrinks) | Unchanged | Unchanged | **Move a cut earlier/later without shifting anything else** |
| **Slip** | The source window inside a fixed timeline slot | **Changes** (different part of the take shows) | Unchanged | **Re-time the content inside a fixed slot — the sync tool** |
| **Slide** | A whole clip between its neighbours (neighbours trim to follow) | Unchanged | Unchanged | Reposition a shot |

Two of these are the ribbon editor's sync instruments:

- **Slip** is the precise answer to "the take is in the right slot but the performance inside it is early/late": the clip keeps its place and length; which part of the take is shown shifts. Resolve manual: "Slip: Keeps a clip in the same place in the Timeline, while changing the range of media that appears in that spot."
- **Roll** is the answer to "the boundary between two chunks is in the wrong place": the cut moves, both neighbours keep their content, total length is untouched.

Rate stretch exists in the same toolkits — listed as a separate, sixth operation whose definition is "changes a clip's length by changing its speed" (HEXART). In the classic toolkit it is the odd one out: the only operation that alters the performance itself instead of the edit.

## 2. Three-point vs four-point editing: the industry already named this fork

**VERIFIED** (Pinnacle Studio official help; Videomaker; Autodesk/Avid system docs):

- A **three-point edit** sets any three of the four points (source in/out, timeline in/out); the fourth is derived. The clip plays **at its original speed**; fit is achieved by trimming. Pinnacle's help states the contrast outright: "In most cases, you will likely use 3-point editing because it lets you edit precisely **without adjusting the speed of clips**. **4-point editing, in most cases, results in adjusting the speed of the clip** so that it precisely fits a defined time in the Timeline."
- Three-point editing also gives **backtiming**: set the timeline *out* point and the edit is computed backwards from it (Autodesk: "If you mark an out point on the record clip, the edit back-times from that point") — the mechanism for landing a chunk's *last* word exactly on its song position and letting the start fall where the performance puts it.
- Pinnacle names the use case that is literally ours: 3–4-point mode "works particularly well for projects where you want [to] align clips precisely, such as **matching illustrative clips to narration or matching the clips to specific parts of a soundtrack**."

**Reading for the pipeline:** the warp-first build is a four-point/fit-to-fill workflow — both span endpoints are pinned and speed absorbs the difference. The ribbon method is the three-point discipline: pin the points that matter (word onsets), derive the rest by trimming.

## 3. Waveform-guided cutting and the radio edit

**VERIFIED craft consensus** (Avid Education; ProVideo Coalition; No Film School; dialogue-editor interviews):

- **The radio edit comes first.** Dialogue editors trim a scene **by ear, ignoring picture**, until the speech rhythm is right — "This focus on dialog cutting is often referred to as the radio edit. The dialog should flow smoothly, with an appropriate speed and rhythm for the scene" (Avid Education, *Trimming Dialog*). Only then are split edits (J/L) laid over it. ProVideo Coalition's FluidMorph masterclass likewise makes Step 1 "the radio edit" and Step 2 the smoothing — **smoothing is applied to an edit that is already right**, never used to make a wrong edit right.
- **The waveform is the cutting map.** Editors trim "based on the wide peaks and valleys in the audio": open areas with no audio are cut first, then finer valleys mark candidate points — flubs, breaths, dead air (No Film School / DSLR Video Shooter). Spikes mark slates, claps, onsets.
- **Cut on a consonant.** PRACTITIONER (Gearspace dialogue-editing thread, working editors): "Always cut on a consonant either at the beginning of a word or in the middle of a word (when cutting takes together)"; place an edit "just before a strong transient" so masking hides it. Micro-fades of **2–4 ms** at every audio join are the standing fix for clicks — joins are smoothed at millisecond scale, not frame scale.
- **Checkerboarding + smoothing passes.** Working dialogue editors (Francesco Varzi's workflow write-up; Brad Semenoff interview, A Sound Effect) split material across tracks by angle/character, then run dedicated *smoothing and filling* passes: pull **clip handles** to find usable ambience, crossfade boundaries, fill gaps — i.e., joins are a separate, deliberate pass over an already-timed assembly, with handle material as the smoothing medium.

## 4. The take's own audio is the alignment authority

**VERIFIED** (WhisperX paper, Bain et al., Oxford VGG, arXiv:2303.00747; music-video craft guides):

- **Raw ASR word stamps are not accurate enough to anchor an edit.** WhisperX exists because Whisper's "predicted timestamps corresponding to each utterance are prone to inaccuracies," word-level timestamps are "not available out-of-the-box," and buffered timestamp errors **accumulate and drift** across windows. The fix the paper demonstrates: **forced alignment** — a phoneme recognition model aligns the *known transcript* to the audio, producing accurate word-level times (state-of-the-art on word-segmentation benchmarks). Forced alignment beats free ASR stamps precisely because it is given the words and only has to find *when* they happen.
- **Music-video practice is the same doctrine.** The song is laid on the timeline first and **locked** — "That reference track is the spine of the whole edit: every cut, every sync point and every energy shift is measured against it" (Hanna Eng, music-video editing guide). Each performance take is then lined up against it **by its own recorded audio**: "the spike of a snare or a plosive in the take should line up with the same spike in the track," and sync is checked "on a sharp, visible moment such as a hard consonant or a hit." A take shot to a different mix "will drift, and no amount of editing fixes a performance shot out of sync with the track."
- **Corollary for generated takes:** a generated take's audio is its *scratch track* — the record of what was actually performed. Its performed word onsets, measured by forced alignment against the lyric it was given, are the only honest lineup. Plan timings describe the song, never the take. (AI-tool vendor Genflick describes the same architecture for AI clips — analyse "the video's own audio as the reference," match sung words, place each phrase "so it starts on the original word, within natural speed limits" — **PRACTITIONER/vendor**, directionally confirming, not independent proof.)

## 5. Chunk timing: handles, split edits, pre-lap / post-lap

**VERIFIED** (Adobe Premiere help; Apple Final Cut manual; Peachpit; Avid Education; HitFilm reference):

- **Handles are the working material of every timing fix.** "Handles are additional media frames before the In point and after the Out point of your clips" (Apple). Without handles there is nothing to slip into, nothing to roll into, and nothing to build a transition from — Adobe warns that a transition over handle-less clips fabricates repeated freeze frames ("Insufficient Media"). **A chunk cut exactly word-edge to word-edge with no handles is a chunk that can no longer be ribbon-edited.**
- **Split edits (J/L cuts) decouple the audio and picture boundaries.** A split edit is "one in which the video and audio start or end at different points" (Avid) — audio of the next chunk begins before its picture (J / pre-lap) or the previous chunk's audio continues under new picture (L / post-lap). Dialogue editors use them to "vary the rhythm and tempo of the edit" and to fix problems — i.e., a boundary that cannot be made right on both tracks at the same frame is made right on each track at its own frame.
- **Chunk granularity is the phrase.** The radio edit chunks speech at phrases/words; the morph-cut workflow then treats each inter-word pause as the natural place where time can be added or removed invisibly (Adobe: "Use the waveform to help spot areas with natural pauses to base your cut around").

## 6. Frame smoothing at joins — what it is, when pros use it, what breaks it

**The original frame smoothing is a diagonal cut.** Tape splicing blocks carry two grooves: vertical for a **hard cut**, 45° diagonal for a **soft cut** (Tape Op). The diagonal is a built-in crossfade: a 45° splice on quarter-inch tape at 7.5 ips is a **~33 ms** transition; the steeper stereo angle ≈ **10 ms** (Edit-All/EdiTall practice, Joel Tall via the naturerecordists archive). For seventy years, "smooth the join" has meant *a blend of roughly a frame or less, at the join, nowhere else*.

**Modern forms, VERIFIED** (Adobe Morph Cut overview; Adobe time-interpolation help; ProVideo Coalition; CineMontage Q2 2023):

| Method | What it does | Known artifacts / limits |
|---|---|---|
| **Hard cut** | Instant switch at the boundary | A visible jump if pose/momentum mismatch — but honest; the default |
| **Short cross dissolve** | Blends overlapping frames from both sides' handles | Ghosting/double image while blended; reads as a *transition*, so duration must stay tiny at an invisible join |
| **Frame blending** (retime) | Averages neighbouring frames into intermediate frames | "Ghosting/double-image effect"; Adobe: best for footage "that doesn't have a lot of fast movement" |
| **Frame sampling** (retime) | Repeats or drops real frames | "Slightly choppy"; uneven motion steps (see §7) |
| **Optical flow / morph** (Morph Cut, FluidMorph, Smooth Cut, Flow) | Face tracking + optical-flow interpolation synthesises in-between frames | "Blotchy results" with background/hand/body movement; face detection fails on tight crops and profiles (Adobe) |

**How pros actually use morph smoothing — the discipline, VERIFIED across Adobe + ProVideo Coalition + CineMontage:**

1. **Only on an already-correct edit** (radio edit first, §3).
2. **Only across a small, well-matched jump**: one subject, locked camera, static background, similar head position/scale/lighting on both sides, cut placed at a **natural speech pause** found on the waveform (Adobe).
3. **Short.** ProVideo Coalition: "Morph cuts often work best with **8–10 frames**" and a default half-to-one-second transition is usually *too long* — "there's often too much movement going on over the course of a second for the morph cut to convincingly blend." CineMontage's *The Last of Us* VFX editors: "We usually **start at four frames** and then adjust… you don't want the transition to happen over a long period of time because **the longer the morph, the more you notice it**."
4. **Roll the edit point before lengthening the morph.** "If your initial morph doesn't work, **roll the edit point forwards and backwards** and try to find a transition point where the head and body are a closer match… **matching the momentum of the motion matters more than a perfect match pose**" (ProVideo Coalition). Adobe echoes: make the transition "start and end toward the peaks of the last and first words around the edit point" — the blend window is fitted to the words, not the other way round.
5. **If it artifacts, it comes out.** Feature editors use morphs and dissolves "to transparently adjust the timing of a take, hiding jump cuts in a performance," and the standing rule is: "if there was visible artifacting s/he would **remove the effect and give up on the idea** or pass it along to [VFX]" (Creative COW, working feature editors). Smoothing is the *last* tool tried at a join and the first removed.

## 7. Temporal resolution: why real speed reads clean and warps read sick

**VERIFIED mechanisms:**

- **Judder is uneven frame duration.** "Judder is caused by inconsistencies in the time a frame is displayed" (How-To Geek); cadence mismatch makes "alternate frames last about 50 ms and 33.3 ms instead of a steady 41.7 ms," so "motion that should move the same distance every frame instead advances in uneven time steps, which the eye perceives as a regular hitch" (Webiano). A warp whose local speed oscillates frame-to-frame manufactures exactly this inside a single shot: frames are repeated or dropped in an irregular pattern, so motion advances in uneven steps even though the *average* speed is right. This is the mechanical content of "destroyed temporal frame resolution."
- **Every retime interpolation trades a real artifact.** Sampling = choppiness; blending = ghosting; optical flow = warping/blotching on complex motion (Adobe, §6 table). None of them recover the original motion; they spend image integrity to buy timing.
- **The sync budget is published.** Lip-sync tolerance windows (ITU-R BT.1359-1; EBU R37; ATSC IS-191; via NAB TV TechCheck + Wikipedia synthesis):
  - **Detectability:** audio +45 ms early / −125 ms late (ITU, expert viewers).
  - **Acceptability:** +90 ms / −185 ms (ITU).
  - **End-to-end targets:** EBU R37 **+40 / −60 ms**; ATSC **+15 / −45 ms**; film practice **±22 ms** (half a frame at 24 fps).
  These numbers are the answer to "how much residual error may a chunk carry?": inside ±~40–60 ms nobody can hear it; past ~+45/−125 ms attentive viewers *detect* it. Timing work below the detectability floor is wasted; timing error above it is a defect, however smooth the warp that produced it.
- **Vendor practice draws the same line around speech.** Eddie AI's help docs state a hard product rule: it "will not ramp a shot somebody is talking in," offering instead to "ramp the b-roll instead, **ramp across a pause between sentences**, or use a gentle constant speed" — and the gentle constant band that keeps a voice usable is **80–125%**. PRACTITIONER (BlitzCut guide): 1.1–1.25× on speech is "most viewers won't consciously notice"; past ~1.5× "viewers hear it." These are the only published working bounds found, and they sit far inside the house warp cap [0.50, 2.00] — i.e., the cap is a legal limit, not a comfort zone; sung material should live near 1.0× and do its travelling in the pauses.
- **Motion-sickness link — INFERENCE, labelled.** Published visually-induced-motion-sickness research is about immersive/omnidirectional video, not flat MVs: discomfort tracks **motion-pattern amplitude and frequency** and **changes in direction and speed** of the image motion (Pérez et al., Nokia Bell Labs, QoMEX; VR camera-shake sickness estimation, ICIP 2020). No source found publishes a numeric speed-ramp limit for 2D music video — **that specific number is UNVERIFIED in the literature**. The house evidence is stronger anyway: the user has twice reported motion sickness from fast warps (msgs 966/968), and the judder mechanism above explains it without needing the VR literature. The [0.50, 2.00] cap stands as house law on user verdict + mechanism, not on a published threshold.

## 8. Claim-status summary

**VERIFIED (vendor docs / standards / multiple independent sources)**
1. The five trim operations and what each preserves (slip = content moves inside a fixed slot; roll = the cut moves; ripple = downstream moves). (§1)
2. Three-point editing fits by trimming at original speed; four-point/fit-to-fill fits by changing speed. (§2)
3. Radio edit first, split edits second; smoothing is applied to an already-correct edit. (§3, §6)
4. Handles are required material for trims and transitions; no handles → fabricated freeze frames. (§5)
5. Whisper-family ASR word timestamps drift and are unreliable as anchors; forced alignment against the known transcript is the accurate method. (§4)
6. Morph-class smoothing works only on small, matched jumps at natural pauses, works best at ~4–10 frames, and is removed when it artifacts; momentum match beats pose match. (§6)
7. Judder = uneven frame durations; each retime interpolation has a characteristic artifact. (§6, §7)
8. Lip-sync windows: detectability +45/−125 ms; EBU target +40/−60 ms; film ±22 ms. (§7)

**PRACTITIONER (single credible source)**
9. Cut on a consonant; 2–4 ms micro-fades at audio joins. (§3)
10. Speech retime comfort ≈ 1.1–1.25× unnoticed, ~1.5× audible. (§7)
11. AI-clip sync tools converge on "the video's own audio as reference, phrases placed on the original words, within natural speed limits." (§4)

**UNVERIFIED / house**
12. "Ribbon timeline editor" as an industry term — not found; house term for the documented cut/slip/splice model. (§0)
13. A published numeric speed-ramp cap for 2D video — not found; the [0.50, 2.00] cap is house law (user verdict msgs 966/968) supported by mechanism (§7), and working speech-retime bounds (§7, item 10) suggest sung chunks should sit far inside it.
14. Transfer of VR motion-sickness findings to flat 2D warps — plausible mechanism, labelled inference. (§7)

## Source ledger (every URL used)

Trim toolkit / three-point / handles:
- https://mans.io/files/viewer/2187311/760 — DaVinci Resolve manual text (five trim operations)
- https://webiano.digital/knowledge-base/video/video-editing/ripple-edit/ — ripple vs roll/slip/slide table
- https://hve.hexart.io/docs/timeline/trimming/ — trim types incl. rate stretch definition
- https://wwwapps.grassvalley.com/manuals/EDIUS7_USER_EN/l04/l0_4_l1_9_l2_29.html — Grass Valley trim types
- https://help.pinnaclesys.com/pinnacle/v25/en/official-help/pinnacle/h2-3-point-and-4-point-editing.html — 3-point vs 4-point (speed contrast; soundtrack matching)
- https://www.videomaker.com/three-points-to-an-efficient-edit/ — three-point editing, backtiming
- https://download.autodesk.com/us/systemdocs/help/extensions/2011/conform/help/files/WScba3ee2b36d8cb6f1267c1751162be41eda-7fec.htm — three-point edit, back-time from out point
- https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/clip-handles-settings.html — Adobe: clip handles, insufficient media
- https://www.manualowl.com/m/Apple/M8987B%2FA/Manual/294593?page=540 — Apple FCP manual: handles at edit points
- https://www.peachpit.com/articles/article.aspx?p=3222412&seqNum=3 — Peachpit: importance of clip handles

Dialogue / waveform craft:
- https://ptgmedia.pearsoncmg.com/images/pdf_avideducationalseries/elementLinks/pdf_avideducationalseries.pdf — Avid Education: radio edit, split edits
- https://nofilmschool.com/2017/03/watch-how-use-waveforms-quickly-edit-dialogue — waveform-guided dialogue trimming
- https://www.asoundeffect.com/dialogue-editing-tips/ — Brad Semenoff dialogue-editing interview
- https://francescovarzi.com/2026/11/how-i-approach-dialogue-track-lying-and-editing/ — checkerboarding, smoothing/filling passes, handles as fill
- https://gearspace.com/threads/clicks-and-pops-when-editing-audio.583094/ — cut on a consonant; 2–4 ms join fades; diagonal-splice note

Alignment authority / music video:
- https://arxiv.org/html/2303.00747 — WhisperX paper (Bain et al.): ASR timestamp unreliability, forced phoneme alignment
- https://www.hanna-eng.com/guides/monter-un-clip-musical/ — MV editing: locked reference track, waveform sync of takes, consonant check
- https://genflick.com/blog/how-to-sync-a-song-to-a-video — playback + waveform match; AI word-by-word from the video's own audio (vendor)
- https://www.melodicpal.ai/blog/sync-video-to-audio — one locked master; EBU window cited for MV work

Frame smoothing / morph:
- https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-overview.html — Adobe Morph Cut overview (conditions, waveform pauses, word-peak alignment)
- https://www.provideocoalition.com/the-literal-invisible-cut-mastering-the-fluid-morph/amp/ — FluidMorph workflow: radio edit first, 8–10 frames, roll to match momentum
- https://digital.copcomm.com/i/1500026-q2-2023/45 — CineMontage: FluidMorph from 4 frames; longer = more noticeable
- https://creativecow.net/forums/thread/hiding-jump-cuts-in-aemorphing-maybeae/ — feature editors: morphs/dissolves to adjust take timing; remove on artifact
- https://helpx.adobe.com/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html — Adobe: frame sampling / blending / optical flow definitions
- https://tapeop.com/tutorials/11/intro-analog-tape-splicing-and-editing-and-tape-loops — splicing block: vertical (hard) vs 45° (soft) grooves
- http://bioacoustics.cse.unsw.edu.au/archives/html/naturerecordists/2011-10/msg00020.html — 45° splice ≈ 33 ms crossfade at 7.5 ips; stereo ≈ 10 ms (EdiTall)

Temporal resolution / sync budgets / retime bounds:
- https://www.howtogeek.com/753131/what-is-judder-and-why-do-tvs-have-this-problem/?utm_term=Autofeed&utm_medium=Social&utm_source=Facebook&fbclid=IwAR1qjwh2ANyRZvvP1Y2tQ_92sUlR4T1lMYgLrt9BohImRSHG7Qk7Tlr9BohImRSHG7Qk7 — judder = inconsistent frame display times
- https://webiano.digital/knowledge-base/video/video-quality/judder/ — cadence judder mechanics (50 ms vs 33.3 ms frames)
- https://en.wikipedia.org/wiki/Audio-to-video_synchronization — EBU R37 +40/−60; ATSC +15/−45; ITU detectability 45/125; film ±22 ms
- https://nab.org/xert/scitech/2009/TVTechCheck/TV100509.asp — NAB: ITU/EBU/ATSC tolerance figures
- https://www.heyeddie.ai/help/speed-ramps — Eddie AI: no ramps on speech; ramp across pauses; 80–125% gentle band
- https://blitzcutai.com/blog/how-to-speed-up-video-mac-iphone — practitioner speed-perception table for speech
- https://www.researchgate.net/profile/Pablo-Perez/publication/327638512_Towards_Systematic_Analysis_of_Cybersickness_in_High_Motion_Omnidirectional_Video/links/5c700acf299bf1268d1df532/Towards-Systematic-Analysis-of-Cybersickness-in-High-Motion-Omnidirectional_Video.pdf — Pérez et al.: sickness vs motion pattern amplitude/frequency (immersive context)
- https://pure.skku.edu/en/publications/estimating-vr-sickness-caused-by-camera-shake-in-vr-videography/ — sickness estimation keyed to changes in direction and speed (immersive context)
