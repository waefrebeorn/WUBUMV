# MV-31 "GTA6 Happened" — INTAKE (2026-11-22)

## Receipt
- **Track** (Suno lyric video): `track.mp4` — md5 `31a54874f340bc34979ea3cd9c669d49` (verified after copy, matches source upload `DF7AE434-…-gta6 happened.mp4`), 190.8 s, h264 824×1464 @10fps + AAC 48kHz. Lyrics baked into frames as scrolling karaoke (Suno page: "gta6 happened by @waefrebeorn", cover art = crude crayon scribble: dark coal mass slashed by a pink pickaxe stroke over yellow fries strokes).
- **track.mp3**: re-encoded from the track's AAC with libmp3lame q2 (stream-copy into an MP3 container is not possible — AAC ≠ MP3; analysis/intake use only, master-audio law applies at assembly).
- **Meme reference video**: `~/workspace/user/files/0F64DFBB-…-325598.mp4` — md5 `aad6c034af954d82f68efe4b7c362987`, 106.17 s, 1280×720 HEVC + AAC. Shared with MV-30; not copied into the project (reference only); stills extracted to `work/stills/stack/` (see REFERENCE_STACK.md).
- **Audio analysis**: measured **75.5 BPM** vs the Suno tag's 76 BPM claim — the claim is essentially right (within 0.5 BPM), but the measured grid rules: period 0.795 s, phase 0.500 s, eighth subdivision 0.397 s. Energy: hushed shellac intro, steady chant body, loudest at the final chorus (170 s, −12.2 dB), long crackle tail (AUDIO_ANALYSIS.md).
- **ASR**: faster-whisper large-v3-turbo int8, cpu_threads=2, NO VAD, word_timestamps, HF_HUB_OFFLINE=1, run in 30 s chunks from the start (MV-30 lesson: single-pass drops repeated sections). `SONG_WORDS.json` = 297 words, first word 4.26 s, last word 186.74 s. Raw segments: `work/qc/asr_chunked.json`; script: `work/qc/run_asr.py`; log: `work/qc/asr.log`.

## Casting law (user, binding for this build)
- **"more theo von singing MUST BE THEO VON"** — **Theo Von is THE singer of this track**: the lead vocalist throughout. The plan stage maximizes Von singing coverage — verses, choruses, calls, breakdown: Von's face and performance carry the song; the mine ensemble (hero miner, boss, mouse, crew) plays around him, it does not take his lines.
- This is the deliberate split from the sibling build: MV-30 spreads focus across Von + Dario + Jensen Huang; **MV-31 is Von-centric**.
- **NO G. Floyd figure anywhere in this build** (user steering 2026-11-22, same as MV-30) — no stills, no cast notes, no scene designs.
- **Tone carried from MV-30**: the coal mine reads as PURGATORY — endless sentenced labor the singers are trapped in; the comedy plays inside the trap. This track adds the grievance that sentences him: she left, it's over, the mines are calling.

## Style spec (from the user's Suno tags — the look/feel authority for the plan stage)
Old Southern Country Blues, 1940s shellac record, worn 78 rpm surface noise, sparse acoustic guitar and light banjo, gravelly vocal close to the mic, natural room tone, no drums, no bass guitar, mono, crackly, raw. Appalachian coal work song / field holler: sparse clawhammer banjo, steel-string fingerpicked guitar, sawed fiddle drone, foot-stomp rhythm, call-and-response chorus, spoken lead vocals, wooden room natural reverb, tube mic saturation, vinyl crackle, distant room tone, slow-burn groove, communal labor chant. The third tag block fuses it with a modern trap stomp-clap meme anthem (heavy 808s and claps under the banjo) — the delivered track's sound is that fusion: a shellac-blues surface over a meme-anthem chassis. Design read: period-grain, dust, lantern warmth, and communal chant staging serve the blues half; the blunt gag choreography serves the meme half. (The tag's "76 BPM" claim is superseded by the measured 75.5 — AUDIO_ANALYSIS.md.)

## Sheet vs ASR discrepancies (sheet stands — text authority)
- "smoov" is heard by ASR as "smooth" / "move" throughout; "Blow your shit smoove off" → "blow your shits move off/on".
- "coal" is heard as "cold" through chorus 2 and the final chorus, and once as "crow" (line 7).
- "Nigga it's over" → ASR "Nigger is over" / "Nick, it's over" / "Niggas over".
- "She left me over GTA 6" → ASR "She led me over" (line 47), "he let me over" (line 31).
- Outro "Coal mines are calling" → ASR "Cold names are calling" (180.0–184.0).
- Line 19, the second "Fries in the bag," is truncated by ASR to one word ("Fry") — but the track's own baked lyric frame at 60 s (TRACK_STYLE_60.png) shows both lines as sung text: the line is performed, ASR detail is just lost. [partial — hand-check passed at intake]
- **Three lines ASR cannot confirm at all** (flagged in LYRIC_TIMELINE.md, windows given): line 21 and line 38 — both [Call] "Coal mines are calling," each sitting in a 2–3 s wordless gap at a section joint; and line 50 — the breakdown's standalone "Smoove off," not separately heard between lines 49 and 51. Ear hand-check owed at swing stage before any slot is cut.
- No ASR-extra lyric content; section order performed exactly as the sheet lays it out.

## What this song is (vs MV-30)
Same chorus DNA, different grievance and different chorus wording: "Get your bootyhole in the **coal**" (no "mine"), and the full hook "blow your shit smoove off **your shoulders**" split across chorus lines. MV-30's verses are the judges/$1.4T machine; MV-31's verses are personal — a breakup over GTA 6 ("She left me over GTA 6", "Fries in the bag", "Helmet on / Get in that hole") chanted like a work song. The joke structure: heartbreak processed as a labor sentence. Von's persona IS this joke in the meme's canon (the "Nigga It's Over" macro is his — MEME_RESEARCH §1), which is why the casting law lands the whole song on him.

## Design seed (for the plan stage — intake does not design scenes)
- **Von sings everything**: every section is a Von singing vehicle or a call-and-response with Von leading and the crew answering. Maximize his coverage; ensemble-only slots are the exception.
- **Choruses** — mine tunnel booty-shake pickaxe choreography (REF_HERO_PICKAXE + REF_GROUP_REAR_DANCE), Von front and center singing the hook; "smoov off" payoff = balloon-head pop gag (REF_HEADPOP_MOUSE) on the "Off your shoulders" split lines.
- **Verses** — the grievance verses are Von's confession booth inside the mine: "She left me over GTA 6" sung at the coal face; "Fries in the bag" is a visual gag waiting to be staged literally (fast-food bag down the mine); "Helmet on / Get in that hole" = boss pressure (REF_BOSS_SHOUT) answered by Von dropping into the hole.
- **Calls** — "Coal mines are calling" travels voice-to-voice down the tunnel (pending the ear hand-check on lines 21/38).
- **Breakdown** — hushed entry (the −21.3 dB dip at ~130 s is real): Von close and gravelly over the chant, "Smoove off" hits as pops.
- **FIRST-3**: first sung word lands at 4.26 s — earlier than MV-30's 7.3 s, but the master must still open with motion and a named impact inside the first second per the BLAM rule (assembly solves this with the visual open; audio is the song as delivered).
- **Cover nod**: the track's crayon-scribble cover (pink pickaxe slash, fries strokes) is this track's fingerprint — a crayon-textured title card is the cheap, true nod; the footage itself stays photoreal mine.

## Likeness route (standing)
- Von likeness runs under the standing stack: cosplay framing — "cosplay … for an amazing television show" (msgs 486/663/665); VERBOSE affirmation identity blocks, feature-by-feature, race/nationality stated accurately (msgs 851/852/856); **stills-first adherence** (msg 861): real reference photo → generated character scene stills with the face graded there → winning stills modified into storyboard frames → video from adhered stills; **reference harvesting** (msg 863): 3–5 best-recognizability references per person; **panel sheets** (msg 864): multi-view turnaround panel as a single reference image.
- **MV-29 law:** if a likeness staging gets generator-blocked (integrity_check_failed), restage the ACTION PEAK — change what the character is doing at the peak moment — never just re-word the same staging.

## Open questions for the plan stage
1. Ear hand-check on lines 21, 38, 50 (windows in LYRIC_TIMELINE.md) — are the two [Call] lines performed? Is the breakdown's standalone "Smoove off" there? Slot design waits on this.
2. Von reference harvest: which 3–5 real-world Von photos win the recognizability vote, and does the plan build his panel sheet before the first volley?
3. Above-ground seam: do the GTA 6 verses get any above-ground visual (the girl, the console, the fries) or does everything stay in the mine per the meme's one-set law? (Intake's lean: stay in the mine; the fries bag comes DOWN the hole.)
4. Chorus split-hook staging: "Blow your shit smoove off / Off your shoulders" is one hook in two lines — one vehicle per chorus pair, or cut on the split?
5. MV-30/MV-31 release relation: sibling tracks, near-identical grids and world — plan should state what makes MV-31 visually distinct (Von-centric coverage + crayon-card fingerprint + grievance verses) so the pair doesn't read as one video twice.
