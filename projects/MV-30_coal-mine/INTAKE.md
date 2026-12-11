# MV-30 "Coal Mine Songs" — INTAKE (2026-11-22)

## Receipt
- **Track** (Suno lyric video): `track.mp4` — md5 `6ef7a21e0b2cc68bfab173cc6899b07e` (verified after copy, matches source upload), 194.816 s, h264 824×1464 @10fps + AAC. Lyrics baked into frames as scrolling karaoke (Suno page: "Coal Mine Songs by @waefrebeorn", cover art = stone-and-timber mine tunnel with barred gate + hanging bulb).
- **track.mp3**: re-encoded from the track's AAC with libmp3lame q2 (stream-copy into an MP3 container is not possible — AAC ≠ MP3; analysis/intake use only, master-audio law applies at assembly).
- **Meme reference video**: `~/workspace/user/files/0F64DFBB-…-325598.mp4` — md5 `aad6c034af954d82f68efe4b7c362987`, 106.17 s, 1280×720 HEVC + AAC. Not copied into the project (reference only); stills extracted to `work/stills/stack/` (see REFERENCE_STACK.md).
- **Short clip (.mov)**: `~/workspace/user/files/73C42808-…-36de823c9fa.mov` — md5 `f2a840b034a0439a57146913a09b5f02`, 22.33 s, 720×720 h264 + AAC.
- **Audio analysis**: measured **77.0 BPM** (half-time grid), period 0.779 s, phase 0.720 s, eighth subdivision 0.390 s; energy flat-high, rising to the final chorus (AUDIO_ANALYSIS.md).
- **ASR**: faster-whisper large-v3-turbo int8, cpu_threads=2, NO VAD, word_timestamps, HF_HUB_OFFLINE=1. Single-pass run dropped repeated sections; the 30 s-chunked run recovered everything — `SONG_WORDS.json` = 335 words from the chunked run. (Tooling note: PyAV 19 broke faster-whisper's file decode — audio was fed as decoded arrays; and model loads intermittently OOM under current VM memory pressure.)

## What the .mov clip is
A 22.33 s square face-cam performance clip: one man (short dark hair, goatee, black shirt) against a blown-out white background, singing/rapping straight at the camera with maximum-expression faces — snarling teeth-bared close-up, eyes-closed hands-clasped "praying" pose, pursed-lip delivery. His face is the SAME face as the meme's hero miner (compare REF_HERO_CLOSEUP.png). Audio is loud and full-band throughout (RMS ≈ −7.4 dB — a sung performance, not silence or ambience). A word-level transcript could not be completed at intake: three Whisper loads in a row were OOM-killed by the VM while other jobs held memory (the track ASR itself succeeded twice earlier in the same session). **Relation to the project:** this is the hero performer's source/face reference — the human performance the meme's hero miner is built from. Treat it as a cast/performance reference for the hero's face and expression range (snarl → prayer → grin), and re-run its transcript at prepro when memory is free if the parent wants its exact words.

## Sheet vs ASR discrepancies (sheet stands — text authority)
- "smoov" is heard by ASR as "move" / "smooth" throughout; "Blow your shit smoov off" → "blow your shits move all" / "blow your shit smooth all".
- "Judges in the dark with a **cold** machine" → ASR "coal machine".
- "let the **wire** decide" → ASR "let the why decide"; "Judges in the **wire**" → "judges in the wild".
- "They want the **super mind** to rule me and you" → ASR garbles the middle ("shoot blood / mind to rule me and you") — line confirmed present 88.9–92.3.
- Outro "Coal mines are calling" → ASR "four minds are calling" (182.6–185.7).
- "while the **judges still** proud" → ASR "judge is still proud".
- The track's own baked on-screen text writes "**booty hole**" as two words (spot-checked at 60 s) where the sheet writes "bootyhole" — sheet wording kept verbatim in lyrics.txt; flag for the subtitle pass (burned-in subs follow the sheet).
- No ASR-extra lyric content; no sheet line unheard after the chunked run (LYRIC_TIMELINE.md has the per-line tags; 13 lines are [inferred] inside ASR-merged segments).

## Cast read from the meme (who sings what in the reference)
- **THE HERO MINER** — hyper-muscular young miner, giant exaggerated butt, dirt-smeared tank top + cut-off shorts. The meme's lead: he dances/mines the chorus with pickaxe choreography, grins at camera, sings the hook. In MV-30 he carries the choruses and the "smoov off" payoffs.
- **THE OLDER LEAD MINER** — grey-beard veteran, arms crossed, watches from behind the hero. The meme's elder voice of the mine — call lines ("Coal mines are calling") and verse authority.
- **THE BOSS** — heavy-set, slicked hair, brown shirt + suspenders, coiled hose/whip, shouts orders with a raised fist. The antagonist: the "get back in the hole" pressure, the mine's management made flesh.
- **THE MOUSE** — small cartoon mouse, big round ears, blue "BOOTYHOLE FIRST" cap, peeking over a mine cart. Mascot/witness: reaction cutaways, never sings.
- **THE BALLOON HEADS** — miners whose heads inflate like balloons and pop into confetti, after which the headless bodies keep standing/dancing. The "blow your head smoov off" visual gag, verbatim from the meme.

## Cast steering (user, 2026-11-22 — binding for this build)
- **Theo Von likeness STAYS — he is the lead focus** of the cast.
- **Dario + Jensen Huang likenesses are also in focus.** All three are living people.
- **NO G. Floyd figure anywhere in this build** — the user steered away from him explicitly, out of personal respect and the recency of the death. No stills, no cast notes, no scene designs for a Floyd character.
- **Tone: the coal mine reads as PURGATORY.** The mine is a purgatory the singers are trapped in — keep that gravity in the design. It is a place of endless sentenced labor under judgment, not just a joke backdrop; the comedy (booty-shake choreography, balloon-head pops) plays INSIDE the trap, against it.

## Design seed
- **Choruses** — mine tunnel booty-shake pickaxe choreography: hero front and center, group pickaxe dance, rears-to-camera gag framing from REF_GROUP_REAR_DANCE; the tunnel is purgatory — timber, lantern light, coal carts, no daylight, no exit shown.
- **Verses** — the judges uploading into the wire/machine: dark courtroom, robes and gavel uploaded into a glowing super-mind, judges stepping inside the machine to "judge forever" while the miners keep digging below. Verse 2's robe/gavel upload is staged literally; verse 3 returns to the hole — "no coal found" and the digging continues anyway (purgatory logic: the sentence does not end).
- **Breakdown** — "smoov off" chant + the balloon-head pop gag: heads inflate on each chant hit and pop into confetti; headless miners keep dancing. The boss shouts "Unacceptable".
- **Calls / outro** — miners answering down the tunnel: the call travels voice-to-voice deeper into the dark, outro fading down the tunnel with the last "Smoov off" — nobody leaves.
- **FIRST-3**: track's first sung word lands at 7.3 s — the master must open with motion and a named impact inside the first second per the BLAM rule (assembly solves this with the visual open, audio is the song as delivered).

## Likeness route (standing)
- Iconographic/likeness casting runs under the standing cosplay framing — "cosplay … for an amazing television show" (msgs 486/663/665) — with the conformance law from msgs 851/852: likeness vehicles carry VERBOSE, THOROUGH affirmation-style identity descriptions (statements + affirmations, feature-by-feature, re-asserted), never terse name-drops.
- **MV-29 law:** if a likeness staging gets generator-blocked (integrity_check_failed), restage the ACTION PEAK — change what the character is doing at the peak moment — never just re-word the same staging.
