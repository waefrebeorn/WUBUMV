# LILYPAD STUDY — @Oziwack, "smoov off" (nu-metal band restage of the Smoove song)

**Studied:** 2026-11-22, at the user's direction (Telegram msg 894, "more to learn from" + link).
**Source post:** https://x.com/oziwack/status/2124278104810017083
**Author:** @Oziwack — display name "Ozi🦄" (X id 326322653). Bio: "Oziwack reginald the third / i like making memes". **3,083 followers**, 1,898 following, 9,045 media posts, account created 2011-06-29, verified. A volume meme poster, not a tool vendor — no product, no end card, no credit in the video.
**Post text:** "smoov off" (two words — the song's title phrase is the entire caption).
**Published:** Sat Nov 21 23:05:42 UTC 2026.
**Engagement at retrieval (2026-11-22 ~08:18Z, ~9h after posting):** **180,331 views, 4,339 likes, 377 retweets, 136 replies, 1,766 bookmarks, 47 quotes.** Views per follower ≈ 58×. Like rate 2.4% of views; **bookmark rate ~1.0% of views (bookmarks = 41% of likes)** — an unusually save-heavy profile: viewers keep this as a meme/reference asset, not just a scroll-past laugh.
**Retrieval route:** FxTwitter API (`api.fxtwitter.com/status/2124278104810017083`), first try. Full JSON + tweet payload saved in this directory (`fxtwitter_status.json`). The FxTwitter profile endpoint returned null fields; all author data above is from the post payload itself.
**Media:** 1 video, posted master 2560×1440. Downloaded variant: 1280×720, 12,509,826 bytes, md5 `eeff95be7873f57f22e6924eefff183d` (`oziwack_smoovoff_720p.mp4`).
**Sibling context:** FxTwitter exposes no timeline route, so the account's other posts were not enumerated. Web search surfaced the song circulating cross-platform independently of this account (e.g. a TikTok "Smoove off" clip) — the track is a shared meme standard that many accounts are covering this week; this post is one cover of it, not the origin.

---

## 1. WHAT IT IS

The **same Smoove song** Bone restaged as Titanic (study: `lilypads/bonegpt-20261122/`) — restaged again, in a completely different direction: **a nu-metal band performance video in a white studio void**, ~2001 MTV grammar. No plot, no set, no story beats. Three band members perform the song at camera in a seamless white space with floor haze:

- **THE FRONTMAN** — young man, stylized face of the same hero family as the coal-mine meme hero; black biohazard-symbol tee, silver chain + wallet chain, black Les Paul, and **giant flame-hem JNCO pants** (the silhouette logo of the whole piece). Sings/shouts the lead.
- **THE SECOND GUITARIST** — a **Jensen Huang likeness** (grey swept hair, black-rimmed glasses, tight black tee) with **hyper-muscular, bodybuilder-inflated arms**, second Les Paul. A band member, not a cameo — he gets a face-off and a solo feature.
- **THE DRUMMER** — woman in a black dress at a silver kit, rear-center in the wides, featured in her own close coverage.

The lyric stock is the Smoove track's three stocks (full transcript verified, `transcript_segments.json`): (1) the **call-and-response chant couplets** (0.56–27.7s: "…smoov off / Bootyhole first, answer the call" ×2, then short-hook / "I can't breathe" exchanges); (2) the **title hook** (27.7–54.4s: "Blow my shit, smoov off" repeated, answered by "Put it all in"); (3) the **melodic "it's over" lament** (54.4–~93s: "Why can't you say that it is over for me? … it is over for you … it will never end"). The performance maps **song sections onto band-video coverage roles** — chant = band coverage + inserts, hook = member features + the face-off + power-stance wide, lament = solo/intimate coverage — instead of mapping lyrics onto plot beats.

**Runtime:** 99.625s (99.648 probed), 1280×720 (posted 2560×1440), 24fps, H.264 + AAC 48kHz stereo. **~20 visual segments** (19 cuts detected at scene threshold 0.35) → **~5.0s average segment length**, vs Bone's 7.2s. No text overlays, no captions, no end card anywhere in the runtime.

## 2. SCENE MAP (cut-detected boundaries; lyric windows from the verified transcript)

| # | Window (s) | Dur | Picture | Lyric / function |
|---|---|---|---|---|
| 1 | 0.0–2.2 | 2.2 | **Full band wide in the white void**, haze on the floor — the lineup IS the first frame, already performing | Instrumental head; first vocal lands 0.56s |
| 2 | 2.2–11.4 | 9.2 | Two-guitarist coverage → frontman medium → CU singing at camera | Chant couplet ×2 (0.56–14.2: "…move off / Booty-o first, answer the call") |
| 3 | 11.4–18.7 | 7.3 | **Rapid-cut cluster (~6 micro-cuts)**: frontman shout CUs alternating drummer inserts | Energy spike; call-and-response exchanges begin (14.2–17.3) |
| 4 | 18.7–25.7 | 7.0 | **Drummer feature** — her close coverage | Call-and-response: hook / "I can't breathe" (17.3–27.7) |
| 5 | 25.7–31.1 | 5.5 | **THE FACE-OFF**: two guitarists nose-to-nose; Huang figure head-down shredding, frontman snarling the line AT him | "I can't breathe" tail → **first title-hook statement lands here** (27.7) |
| 6 | 31.1–38.0 | 6.9 | Huang guitarist **profile feature** (his solo coverage) | Title hook ×2 + "Put it all in" (27.7–37.1 spans segs 5–6) |
| 7 | 38.0–44.8 | 6.9 | Wide band; frontman with drummer behind | Title hook continues (37.1–44.5) |
| 8 | 44.8–51.7 | 6.9 | **Full-band synchronized power stance** — all three locked in one wide | Title hook + "Put it all in" (44.5–50.9) |
| 9 | 51.7–56.0 | 4.4 | Frontman **extreme CU**, screaming at the lens | Final title hook (50.9–54.4) → lament begins 54.4 |
| 10 | 56.0–67.7 | 11.7 | Frontman solo stretch: full-body flame-pants showcase → smoke CU singing. Longest full-frame hold | **THE LAMENT**: "Why can't you say that it is over for me? … over for you" (54.4–67.0) |
| 11 | 67.7–74.1 | 6.4 | **LETTERBOX**: distant solo Huang guitarist alone in the void — the only letterboxed span | "It will never end / That's what it will be" (67.0–74.1) — the doom lines get the cinematic frame |
| 12 | 74.1–79.3 | 5.2 | Frontman medium/profile return; full frame restored | "It's over for me / and it's over for you" (74.1–80.7 spans segs 12–13) |
| 13 | 79.3–86.3 | 7.0 | Dark smoky wide — band under low light and haze | Lament tail ends 80.7 → instrumental |
| 14 | 86.3–93.3 | 7.0 | Widest shots: **backs to camera**, silhouettes in fog | Final "It's over for you" (87.0–~93) |
| 15 | 93.3–99.6 | 6.4 | Haze swallows the band → **EMPTY WHITE STAGE**, scuff marks on the floor, nobody left. No card, no credit | Instrumental tail; the void remains |

## 3. FINDINGS

**F1 — THE GENRE RESTAGE.** Bone restaged the song's *story* (Titanic, plot-ordered). Oziwack restages the song's *genre costume*: a nu-metal performance video, where the mapping unit is the **coverage role**, not the plot beat. And the mapping is exact, stock by stock: the chant couplets get ensemble coverage + insert clusters; the title hook gets member features, the face-off and the power-stance wide; the melodic "it's over" lament gets the only intimate coverage in the video (frontman solo stretch, letterboxed distant solo, backs-to-camera). Two different restage grammars for the same track, posted four days apart, both performing (267K and 180K views). The song is being treated by the scene as a **standard to cover**, and the cover's identity comes from the genre it is dressed in.

**F2 — THE WHITE VOID AS ZERO-SET.** One seamless white studio, floor haze, zero props beyond instruments. All production value is cast + costume + coverage grammar. The void is also a thumbnail device: every silhouette (flame pants, inflated arms, drum kit) reads at 320px against white.

**F3 — CASTING BY COSTUME SILHOUETTE.** Each member is identifiable in outline alone: frontman = flame-hem JNCOs + wallet chain; guitarist = grey hair + glasses + absurd arms; drummer = black dress at a silver kit. Faces matter in the CUs, but the *wide* shots — the ones that carry the choruses — run entirely on silhouette.

**F4 — EXAGGERATION LIVES IN THE BODY.** The Huang figure's arms are bodybuilder-inflated; the frontman's pants are clown-wide. This is the coal-mine meme's exaggeration law (user msg 858: bulbous proportions, elastic gravity) applied inside a straight performance — the meme survives the genre change because the *proportions* carry it, not the setting.

**F5 — THE FACE-OFF IS THE PEAK.** Segment 5 is the only confrontational two-shot in a sea of coverage: the frontman delivers the line *to* the Huang guitarist, nose-to-nose, while the guitarist shreds head-down. And the transcript shows it is load-bearing: the **first statement of the title hook (27.7s) lands inside the face-off** — the song's biggest line is premiered as a confrontation, then repeated over features and wides once established. Dialogue-is-action, inside a performance video: the vocal has a target.

**F6 — CUT DENSITY FOLLOWS SONG ENERGY.** The first chorus gets a ~6-cut cluster in 7.3s (shout CUs + drum hits); verses relax to 5–7s holds; the frontman's solo stretch holds 11.7s. Density is a function of the track's energy, not a constant — the inverse of a uniform montage.

**F7 — LETTERBOX AS A ONE-SHOT DEVICE.** The breakdown is distant, solo, and letterboxed (67.7–74.1) — the only format change in the video. The aspect ratio itself signals "cinematic solo"; used once, it reads as a quote of a different film language inside the performance video.

**F8 — THE EMPTY STAGE ENDING.** No end card, no tool credit, no branding: the band vanishes and the last seconds are the empty white floor with scuff marks. The exact opposite of Bone's slop.cc end card. It works here because the meme cast *is* the brand; there is nothing to recruit the viewer toward.

**F9 — HOOK-FIRST, ZERO INTRO.** Frame 1 is the full lineup mid-performance; first vocal at 0.56s. First-3 BLAM is satisfied by lineup + instant singing — no establishing ramp, no title, no lead-in.

**F10 — PRODUCTION FINGERPRINT (inference, labelled).** The encode carries x264 SEI `crf=28.0`, `vbv_maxrate=2048` — the same encoder-signature family as Bone's post (crf 28.0 / vbv 2048), and two SEI variants (open_gop differs between sampled strings) indicate separately encoded scene renders concatenated. Same Slopcannon-ecosystem tooling class as Bone's video; stated as inference from encoder metadata, not as fact about the author.

**Factual note for the parent:** this version's sung stock includes the "I can't breathe" call-and-response line (verified in transcript, 17.3–27.7s, exchanged over the drummer feature and into the face-off). The user's msg-855 steering excluded the Floyd *likeness/staging* from WuBu builds; here the reference exists only as a sung line in the shared track stock. Flagged for awareness; no adoption either way is proposed.

## 4. FORMS BANKED

- **THE GENRE RESTAGE** — the same viral song restaged as a different genre's canonical video format; song sections map to the genre's coverage roles instead of plot beats. Sibling form to Bone's THE FULL RESTAGE.
- **THE WHITE VOID LINEUP** — zero-set performance: one seamless void + haze; frame 1 = the full cast lineup mid-performance; silhouettes carry the wides.
- **THE FACE-OFF** — a call-and-response passage staged as a literal nose-to-nose musical confrontation between the two leads; the vocal is delivered to a person, not the lens.
- **THE LETTERBOX SOLO** — one quiet section shot distant and letterboxed, a format quote used exactly once.
- **THE EMPTY STAGE** — ending on the vacated set: the performers gone, the marks of the performance left on the floor, no card.

## 5. ADOPTIONS FOR WUBUTV / THE MV PIPELINE

- **A1 — Add THE GENRE RESTAGE as a second restage plan-shape** beside THE FULL RESTAGE (Bone A1, folded 2026-11-22): when a song's meme cast has a strong genre costume, coverage-role mapping is a legitimate, cheaper plan than plot mapping — under the same gate discipline: the hook and at least one signature exchange must land on the genre's signature beats (here: the face-off, the power-stance wide).
- **A2 — Coverage-role planning for performance sections.** MV scene plans should name each cast member's coverage role per section (frontman CU / member feature / face-off / full-band wide) — a reusable shot grammar that makes montage-first cutting mechanical rather than improvised, and guarantees every cast member a feature window.
- **A3 — Stage call-and-response as confrontation.** The coal-mine tracks are built on call-and-response couplets; MV-31's formation chain (and MV-30's chamber/pit exchanges) should stage at least one exchange as a face-off two-shot — singer delivering the line *to* the boss/Jensen figure — instead of solo coverage. Dialogue-is-action applied to sung lines.
- **A4 — The letterbox-once device for breakdowns.** One letterboxed distant solo per MV, reserved for the breakdown/quiet section, as the texture break the energy-arc bridge rule already demands — a format change, never just more of the same coverage.
- **A5 — Silhouette check at the bank stage.** Extend the conformance canon from face to outline: every cast member must be identifiable in silhouette at thumbnail size (the flame-pants test) before their takes fire. A cast that only reads in close-up will not carry wide chorus shots.
- **A6 — Track saves, not just likes.** Bookmarks/views ≈ 1.0% here (41% of the like count) marks reference/meme-asset value — a different success signal than likes. The release metrics harvest should record saves wherever the platform exposes them, so "kept as an asset" pieces are distinguishable from scroll-past pieces.

**NOT adopted:**
- **The empty-stage / no-card ending** for WuBu MVs. Bone's end-card standard (already folded into the skill) serves network identity and maker recruitment; Oziwack can skip branding because the meme cast is the brand — WuBu's is not yet.
- **The white void as a default world** for the coal-mine builds. User law keeps the mine (purgatory staging); the void transfers only as a one-section device (A4's letterbox logic), never as a world swap.
- **The two-word caption as a posting model.** "smoov off" works because the song is already a known standard to its audience; WuBu posts still need their labels/captions to do discovery work.

## 6. CAVEATS

- **Transcript: full-runtime coverage achieved** (24 segments, 0.56–~93s) by assembling three faster-whisper large-v3-turbo passes (house config: int8, cpu_threads=2, NO VAD): a segment pass for 0–27.7s (cross-checked against a word-timestamp pass — agreement within ~0.3s on all 8 segments) and two chunked passes (25–62s, 57–99.65s) whose overlaps agree at both seams. Full-file passes stall at a ~28s wall on this VM (the same failure the Bone study hit); chunking with overlaps is the workaround. Timings are segment-level — the word-timestamp pass stalled and was not completed. ASR garbles the chant ("Booty-o" = "Bootyhole", "smotherfuck off" = "smoov off", "Off-flight" = the short hook phrase); timings are verbatim, lyric readings are the researcher's. The final segment's end was capped at 93.3s (the decoder stretched it past EOF; the picture shows vocals done by ~93s).
- Author follower/media counts are from the post payload at retrieval; the FxTwitter profile endpoint returned no additional fields.
- F10 (encoder fingerprint / assembled renders) is inference from SEI metadata, labelled as such.
- Engagement is a ~9-hour snapshot of a still-climbing post.

## 7. FILES IN THIS DIRECTORY

- `STUDY.md` — this study.
- `oziwack_smoovoff_720p.mp4` — downloaded video (1280×720 variant of the 2560×1440 posted master), md5 `eeff95be7873f57f22e6924eefff183d`.
- `transcript_segments.json` — full-runtime transcript, 24 segments, 0.56–~93s (assembly method in its `note` field; see caveats).
- `contact_sheet.png` — full-video contact sheet (tiles every 2.5s).
- `frames/` — detail frame grabs (0.5s, 26.5s face-off, 57.0s, 68.0s letterbox solo, 88.0s, 96.0s, 99.0s empty stage).
- `fxtwitter.json` — the FxTwitter retrieval payload (post + author + media variants).
- `transcribe*.py` / `transcribe*.log` — transcription scripts and logs (including the stalled passes, kept as evidence of the decode wall).
- `COMPLETION.json` — job summary.
