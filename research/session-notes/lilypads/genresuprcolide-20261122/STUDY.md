# LILYPAD STUDY — @GenreSuprColide "Unrelated" feat. Claudia (2026-11-22)

User order (Telegram msg 921, 2026-11-22): "LEARN THIS — SHE IS A CHARACTER WE HAVE IN AND ALSO LEARN TO VIRAL VIDEO."

**Target:** https://x.com/genresuprcolide/status/2123849420743836157 — @GenreSuprColide (Genre SuperCollider, San Jose, CA), posted 2026-11-20 18:42 UTC.
**Post text (verbatim):** "This has been a crazy week of online and network outages. Why not make a song about it? / Song: Unrelated / Featuring @claudia_popstar / Made with Claude Code and @slopcannontv / #SlopCore"
**Metrics at retrieval (2026-11-22 ~13:03 UTC, FxTwitter):** 43,956 views · 1,196 likes · 240 RTs · 654 bookmarks · 43 replies · 42 quotes · author followers **587**. Views = **74.9× the author's follower count**. This single post has **24× the views of our entire 74-post relaunch (1,813 total, ≈24.5/post)**.
**Video file:** `genresuprcolide_unrelated_720p.mp4` (this dir), md5 `6f4204ff2bae498e60331a6d9dbc2129`, 24,045,583 B, 211.71 s, 1280×720 (source 2560×1440), 24 fps, h264 + AAC. Evidence in this dir: `transcript_novad.txt` / `.json` (faster-whisper large-v3-turbo, no-VAD, word timestamps — the VAD pass ate the song and is kept as `transcript.txt` for honesty), `cuts_low.txt` (scene cuts, threshold 0.22), `contact_segments.jpg` (all 37 segment midpoints), `contact_open.jpg` (0–3.0 s at 0.5 s steps), `frames/` (segment stills + full-res key frames + Claudia's avatar).

---

## 1. The "WE HAVE HER IN" verification — plain answer

**Claudia the character does not appear as cast anywhere in our world on disk.** Searched 2026-11-22:

- `~/workspace/wubutv-network/musicvideo/shared-cast/` — contains only `dario`, `jensen-huang`, `theo-von`. No Claudia pack.
- `~/memory/people/` — no `claudia.md`; the string "claudia" occurs once, in `anabology.md` line 12, naming **claudia.gallery** (a website).
- Whole `~/workspace/wubutv-network/` tree (ripgrep over .md/.txt/.json) — exactly two files mention "claudia": `musicvideo/visual-forms/SOURCES.md` (entry #67) and `musicvideo/visual-forms/LILYPAD_ROTATION.md` (the @anabology entry). Both refer to **claudia.gallery, the site that published anabology's "Escape Velocity" recipe**, which we crawled in full for the 2026-11-12 anabology lilypad study. The string "claudia_popstar" occurs nowhere on disk.

So the trace is real but it is **her home site, not her casting**: her creator's flagship film and full production write-up are already in our research base (SOURCES.md #67), and — the load-bearing fact — **Claudia is an explicitly open character**. Her site's header: "Every image of her, the films, and everything needed to make her yourself. **An open character: use her.**" Her X bio: "Create your own videos with me using the link below! 🧡" The video's own end card credits "**Featuring Claudia by @anabology**". GenreSuprColide's feature is not a licensing accident; it is the character working as designed. If the user wants her "in", the door is already open and the full canon kit (Section 3) is published for exactly that use.

## 2. The video — what it is

A 3:32 narrative music video for the Suno-style song "Unrelated" — a satire of corporate outage-speak, written as a **day-by-day diary of one bad week** (Thursday → Friday the 13th → Saturday → Monday → Tuesday). Claudia plays every role in the week: the citizen watching the news, the IT worker who lived it, the traveller grounded by it, the employee payroll forgot. A second character, **the Anchor** — a 1960s-style TV newsman in a grey suit — exists only on screens (CRT TVs, a wall of TVs, giant city billboards) and delivers the official lie the song argues with.

### 2.1 Lyric sheet (ASR, large-v3-turbo; full timed text in `transcript_novad.txt`)

- **Intro (1.6–13 s), the Anchor's lines:** "We're aware of an issue affecting some customers. / There is no evidence of malicious activity."
- **Chorus (×4: 12.9 s, 53.6 s, 99.3 s, 173.3 s):** "All those systems going down / (It's isolated) / But it's happening all over town / They say once is an accident and twice a coincidence / And seven in a week, my friend / You're just not making any sense / It's unrelated."
- **Refrain (×3: 46.6 s, 91.7 s, 166.7 s):** "They said it's isolated, patched and remediated / Root cause investigated / The conclusion? Unrelated."
- **Verse 1 — Thursday at work (32–46 s):** meeting's "just a spinning wheel", "Check the sound, reboot the hardware", "24 hours of downtime — can't happen again, or can it?"
- **Verse 2 — Friday the 13th (70–92 s):** grounded at the gate, "'cause a router swap in Arkansas managed to jam up every state", the ticket site offline while the train runs fine, the time clock/payroll eating an eight-hour shift "they'll never pay".
- **Verse 3 — Saturday, confessional (115–130 s):** "Saturday you looked at me and asked me, was it you? / If someone asks where the holes are, I'll find them — I always do / They patched the holes I found so fast, the fix knocked down the wall / Technically it's no one's fault, and technically it's all."
- **Instrumental dance break (130–145 s, ~15 s no vocal):** Claudia in a silver popstar outfit dancing on an airport tarmac at sunset.
- **Verse 4 — Monday (145–159 s):** the dinner check "your half is pending still", "They said it's not a cyber attack — he said, well, neither is the bill", jet bridge, "planes forget how much they weigh".
- **Verse 5 — Tuesday (159–166 s):** "They say it's unrelated, and I'm sure they're never lying."
- **Outro (194–198 s):** "Have you tried turning reality off and on again?" **Tag (208.9–210.2 s):** "We'll be right back."

The title word is sung **8+ times**; the hook sentence "once is an accident, twice a coincidence" lands in all four choruses. Every verse incident is specific enough to be *someone's* real week (Arkansas router, airline grounding, payroll) and generic enough to be everyone's.

### 2.2 Segmentation (ffmpeg scene detection, threshold 0.22; 0.35 gives 29 cuts — the 7 extra are soft cuts)

**36 cuts → 37 segments · 10.2 cuts/min · mean shot 5.7 s** (range 1.9–13.7 s; the 13.7 s tail is the end-card hold). Segment map (midpoint stills in `contact_segments.jpg`, in order):

| # | Span (s) | World / action | Sung line carried |
|---|---|---|---|
| 1 | 0–6.0 | Living room wide: Claudia on couch eating noodles, CRT news on | "We're aware of an issue affecting some customers" |
| 2 | 6.0–9.5 | CRT close-up: the Anchor | "There is no evid— evid— evidence of malicious activity" |
| 3 | 9.5–13 | Couch close-up, Claudia eating, watching | (same line) |
| 4 | 13–20.0 | City street, giant Anchor billboard | "(It's isolated)" |
| 5 | 20.0–26.4 | **Extreme close-up, hands raised to lens** | "They say once is an accident, and twice a coincidence" |
| 6 | 26.4–32 | Empty street, walking away from billboard | "You're just not making any sense" |
| 7 | 32–37.5 | Office: glasses + headset, at laptop | "Thursday… your meeting's just a spinning wheel" |
| 8 | 37.5–39.3 | Under the desk at the router | "Check the sound, reboot the hardware" |
| 9 | 39.3–46.5 | Office floor wide, standing among desks | "24 hours of downtime…" |
| 10 | 46.5–51.7 | Living room, hand raised to TV | "They said it's isolated, patched and remediated" |
| 11 | 51.7–53.8 | Living room wide | "The conclusion? Unrelated" |
| 12 | 53.8–60.4 | Server room (red/blue), folder in hand | "(It's isolated)" |
| 13 | 60.4–66.8 | **Server room close-up, counting on fingers to camera** | "They say once is an accident…" |
| 14 | 66.8–70.3 | Back to a wall of Anchor TVs | "You're just not making any sense" |
| 15 | 70.3–77.4 | Airport seating, on the phone | "A router swap in Arkansas…" |
| 16 | 77.4–85 | Subway platform, smiling at phone | (travel verse) |
| 17 | 85–92.2 | Utility room, singing with paper in hand | "…a shift they'll never pay" |
| 18 | 92.2–97.0 | Split frame: Anchor TV left, Claudia peace-sign right | "They said it's isolated, patched and remediated" |
| 19 | 97.0–99.5 | CRT close-up: the Anchor | "The conclusion? Unrelated" |
| 20 | 99.5–106 | Rooftop at dusk, billboard behind | "(It's isolated)" |
| 21 | 106–112.2 | **Night street extreme close-up, hands up** | "They say once is an accident…" |
| 22 | 112.2–115.8 | Rooftop wide, walking to billboard | "You're just not making any sense" |
| 23 | 115.8–119.2 | Barn interior, smiling at a post | "Saturday you looked at me and asked me, was it you?" |
| 24 | 119.2–122.9 | Barn doorway light | "If someone asks where the holes are, I'll find them" |
| 25 | 122.9–128.3 | Barn wide, Claudia small at far door | "They patched the holes I found so fast…" |
| 26 | 128.3–133 | Barn, hands on hips, plaid at waist | "Technically it's no one's fault…" |
| 27 | 133–137.0 | **Tarmac sunset: silver outfit, dancing** | (instrumental) |
| 28 | 137.0–144.7 | Tarmac, dancing, arm raised | (instrumental) |
| 29 | 144.7–152.0 | Restaurant dinner across from a man | "They said it's not a cyber attack… neither is the bill" |
| 30 | 152.0–159.1 | Airport jetway, glasses, smiling | "That's quite relatable, we've all enjoyed those days" |
| 31 | 159.1–166.6 | Living room, green satin + glasses | "They say it's unrelated and I'm sure they're never lying" |
| 32 | 166.6–173.7 | Living room, watching CRT | "Root cause investigated" |
| 33 | 173.7–180.2 | Wet night street, wall of small TVs | "(It's isolated)" |
| 34 | 180.2–186.9 | **Night close-up, face fills frame** | "They say once is an accident…" |
| 35 | 186.9–190.5 | Video wall: back to camera before a grid of Anchors | (outro) |
| 36 | 190.5–198 | Living room, silver outfit, profile to big CRT | "Have you tried turning reality off and on again?" |
| 37 | 198–211.7 | **Bookend wide**: the opening room; Claudia small at the window, CRT now shows the Genre Super-Collider logo; lower-third credit "Featuring Claudia by @anabology" | "We'll be right back" |

Form notes: the chorus is staged the same way all four times — **extreme close-up, direct to camera, hands in frame** (counting the accident/coincidence on her fingers in seg 13) — against verses staged as narrative scenes. Refrain lines are staged as Claudia-vs-TV confrontations. The Anchor never leaves a screen; Claudia never leaves the frame for long.

### 2.3 Production shape — the Slopcannon fingerprints

- **Volley-shaped shots:** 37 shots, mean 5.7 s, one location + one action + one lyric phrase per shot, no two shots sharing a frame or a world-angle — scene-volley production, consistent with the post's "Made with Claude Code and @slopcannontv".
- **Character consistency = written canon + signature triad** (Section 3), costumes change per world. This is the same method our 2026-11-12 anabology study measured on Escape Velocity ("identity lives in the prompt text, not reference images") — here executed by a *different* creator from the published kit, which is the proof the kit works.
- **Subtitles:** burned-in, white sans-serif, bottom-centre, one lyric line per phrase, present on effectively every sung shot — including performance-faithful detail: seg 2's caption renders the Anchor's stutter ("evid— evid— evidence"). No karaoke word-highlight; the caption is a transcript of the performance, not a sing-along track.
- **Hook placement:** hook *sentence* first at 20.2 s (chorus 1), title word first at ~30 s, then a hook or refrain every ≤25 s for the whole runtime. The front of the video is not the hook — the *topic* is (Section 4).
- **Credits are diegetic:** the artist logo appears on the CRT inside the bookend shot; the feature credit is a lower-third over the final frame. Matches the Bone A7 end-card standard we already adopted.
- **Aspect/format:** single 16:9 master, 24 fps — the same delivery shape as ours.

## 3. Character study — Claudia

**Canon (from claudia.gallery, her official site, crawled 2026-11-22):** "Claudia is the singer of ten music videos made with Claude from September to November 2026… She is an AI who looks like a person: a deadpan, curious pop singer with a black bob, one clay-orange streak, a star clip and, in most of her looks, a headset mic. **Her clothes change with every world; her head never does.**"

- **Hair:** glossy black blunt bob to the jaw, heavy straight bangs.
- **Streak:** ONE clay-orange streak, hex **#D97757**, through the bangs on her right side (viewer's left). "Never two, and no other orange on her."
- **Clip:** small flat clay-orange **eight-pointed star** hair clip, her left side above the ear.
- **Mic:** thin headset microphone at the cheek in most looks (in BLISS/AIRPLANE MODE a Y2K boom mic); the official sheet has none — "add it only when your look has one".
- **Face:** pale skin, light freckles across the nose, calm blue-grey eyes; "a grown woman in her late twenties, with an angular adult face, defined cheekbones and a strong jaw" — the site warns Midjourney drifts her young and forbids the word "young" in prompts.
- **Medium:** photographic only — film stills with grain and cinematic light; drawn face sheets exist but are references only.
- **Published identity block (close/medium shots):** "a 28-year-old Caucasian American woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange eight-pointed star hair clip, a thin headset microphone at her cheek".
- **Filmography (all anabology, Suno songs, Claude-directed):** ESCAPE VELOCITY (5:06), CLODYSSEY (3:11), BLISS (3:01), AIRPLANE MODE (2:36), DOWNFORCE (3:09), DON'T LET ME SCROLL (2:37), WHITEPLL/WHITEPILL (3:54), THE CAKE IS NOT A LIE (3:28), AERO (3:19), FABLE (4:03).
- **Her own channel (@claudia_popstar, FxTwitter 2026-11-22):** 9,121 followers (15.5× GenreSuprColide's), 127 tweets, 38 media, joined 2026-10-19. Bio: "Official account🧡 / Collaboration dm 📩 / Create your own videos with me using the link below! 🧡" → claudia.gallery. Her avatar (saved as `frames/claudia_avatar.jpg`) is a film-grain close-up: bob, streak, star clip, headset mic — the canon triad readable at thumbnail size. Her channel presents her as a working popstar who takes features, not as a tech demo.

**In this video:** Claudia is on screen in **36 of 37 segments (~97%)**; the only Claudia-free shot is the Anchor's solo CRT close-up (seg 19), and seg 2 is the Anchor with her shoulder in frame. Roughly a fifth of her shots are direct-sing close-ups (all four choruses + segs 17, 23); the rest is narrative presence — walking, working, watching, eating — while her recorded vocal carries the song. Her look in-video runs a *looser grade* of canon than anabology's own films (the streak reads orange-red in several shots; the clip reads as a simple star) and she is still unmistakable in every frame — the triad (bob + streak + clip, plus the cheek mic in most looks) is redundant enough to survive guest-grade conformance. Costumes: cream turtleneck (home), office shirt + glasses + headset (IT), white tank (server room), denim jacket (travel), plaid + tank (barn), **silver metallic popstar outfit** (tarmac dance + the bookend return — the "real her" revealed), green satin (finale at home).

## 4. Viral mechanics — why this travelled, in numbers

- **Overperformance:** 43,956 views on 587 followers = **74.9×**. Claudia's account is 15.5× the poster; @slopcannontv is credited in the text. The post was engineered so three audiences could carry it: his (tiny), hers (9.1K, character-loyal), and the Slopcannon scene's.
- **Save/share signature:** bookmarks 654 = **1.49% of views**, and **0.55 bookmarks per like** — people saved it at half the rate they liked it, the signature of "show this to someone / steal this method", not passive approval. Shares: 240 RT + **42 quotes (0.096% of views, ≈ replies at 43)** — a quote count equal to the reply count means viewers re-posted it with their own outage story attached. The song is a template for the viewer's own week.
- **Topic timing:** posted Friday 2026-11-20 at the end of a real, widely-lived outage week (the post text says so outright). Every verse incident is a recognisable genre of that week — airline grounding, payroll eating a shift, the ticket site down, the meeting that won't load. The audience didn't need to be found; they were already angry about the subject and searching for the joke. The song gives them the exact sentence for it: the title is a one-word verdict ("Unrelated") usable as a reply to any corporate statement.
- **The character is the distribution:** a recognisable, already-loved character with her own following fronting a *guest feature* imports an audience no cold account has, and her open-character design means the feature also advertises the kit — other creators bookmark to reuse her (654 bookmarks is partly a creator-toolbox save).
- **Craft as credibility:** 37 consistent photographic shots over 3:32 with zero visible identity drift reads as "real production", which is what makes the joke land as a song instead of a meme clip — and what makes it saveable.

**What this does that ours do not (honest comparison, our relaunch = 1,813 views / 74 posts):**
1. **It is about this week.** Our catalogue posts are back-catalogue episodes and bumpers with no live shared topic; nothing in them happened to the viewer yesterday.
2. **It borrows an audience on purpose.** A guest character with 15.5× the poster's following + a scene credit (@slopcannontv) means two other accounts' audiences were structurally notified. Our posts notify only our own (near-zero) follower base.
3. **The song is the share unit.** A quotable enumerated hook ("once is an accident, twice a coincidence, seven in a week") and a one-word title built to be quoted back at corporations. Our titles/hooks are internal (show names, wordmarks) — nothing a stranger can reuse as their own sentence.
4. **One face, start to finish.** A single signature character carries all 37 shots; our episode posts rotate casts and read as fragments of shows a cold viewer hasn't seen.
5. **It asks to be saved, not just watched.** A published method + an open character = bookmark value for creators. Our posts carry no reusable asset.

## 5. First 3 seconds — measured, and it breaks our rule

Frames in `contact_open.jpg` (0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0 s): **zero cuts** (first cut at 6.0 s), near-zero motion (Claudia lifts noodles to her mouth), no impact hit, no on-screen text until the first caption. First vocal at **1.64 s**. By our FIRST-3 BLAM gate this opening **fails** (no A1 onset, dead head, held wide). It travelled 75× anyway. What the opening does instead:

- **Frame 1 is the whole premise in one readable composition:** girl + couch + CRT news anchor + city window at dusk. Nothing moves because nothing needs to — the still is a finished poster of the video's argument (citizen vs official voice).
- **The first line is a sentence every viewer had already read that week** — "We're aware of an issue affecting some customers" — delivered by the TV. The hook is *recognition*, not impact: the viewer leans in because the video is about their week, in the corporation's own words.
- **The character's signature reads at frame 1** (bob + streak visible in profile) — identity before motion.

Honest read for the parent: BLAM remains the right default for our cold catalogue posts (no topic, no borrowed audience). This is the measured counter-case: when the topic is a live shared grievance and the first line is the audience's own sentence handed back to them, a recognition hook substitutes for an impact hook. It is a different gear, with preconditions (live topic + quoted sentence + known face) that bumpers and back-catalogue episodes don't have.

## 6. Banked forms (for WuBuTV / MV production)

**THE OPEN GUEST.** Build (or borrow) one character with a published canon kit — written identity block, signature triad, reference sheet — and license her to appear in other creators' videos with an in-frame "Featuring" credit. The guest spot imports the host's topic and audience; the credit imports yours back. Claudia's kit is public and she is explicitly open ("use her"), and her filmography shows the kit surviving a stranger's pipeline at a looser conformance grade while staying unmistakable. First application costs us nothing but a credit line: she can guest in a WuBu MV under her own published terms, and any WuBu-native character we want travelling needs the same one-page kit.

**THE OFFICIAL VOICE.** Give the song's antagonist a body that only exists on screens inside the world — a news anchor, a status page, a PA system — and let him speak first, in the institution's real sentences ("We're aware of an issue affecting some customers"). The singer never argues with a person; she argues with a broadcast, and every refrain is her answering it. The device carries exposition, gives the chorus something to rebut, and lets one actor play both sides of the week's argument. Any WuBu song about a system (the Algo is already our standing antagonist) can be staged this way: the Algo gets a face, a desk, and a teleprompter.

**THE WEEK ITSELF.** When a shared bad week happens (outages, a platform meltdown, a storm), write the song as a dated diary — Thursday, Friday the 13th, Saturday, Monday, Tuesday — with each verse a specific, checkable-feeling incident the audience also lived, and post it while the week is still the topic. Specificity is the share trigger: viewers quote the verse that happened to *them*. This is a standing rapid-response slot, not a catalogue item: topic first, song second, character third, inside 48 hours of the event.

**THE SIGNATURE THAT NEVER CHANGES.** Cast identity as a redundant triad that survives any costume and any pipeline: one hair shape, one coloured streak/clip in a fixed accent colour (#D97757 clay is hers — ours must be its own), one worn device (her cheek mic). "Her clothes change with every world; her head never does" is the whole method, and it is what lets a character be recognised in a thumbnail, a guest spot, and a looser-grade render. WuBu application: any recurring singer gets a triad written into her canon block verbatim, repeated in every vehicle, never redesigned per project.

**THE COUNTING CHORUS.** Stage every chorus identically: extreme close-up, direct to camera, hands in frame performing the hook's enumeration (one finger: accident; two: coincidence). Verses get worlds; the chorus gets a face and a gesture. The repetition makes the hook a physical meme a viewer can copy, and the identical staging across four choruses turns a 3:32 video into a loop of returns to the same intimate shot. Cheap to produce (one setup, four costumes) and it is where all four of this video's most-shared lines live.

**THE BOOKEND ROOM.** Open and close in the identical room and framing; the character returns *changed* (here: the silver popstar outfit, standing at the window instead of sitting with noodles) while the room is untouched, and put the credits inside the world (logo on the TV, feature credit as a lower-third). The bookend converts a sequence of volleys into a story with a before/after, and the final held wide (13.7 s) is where the tag line ("We'll be right back") lands. Directly compatible with our last-frame→first-frame continuity law: the last frame is the first frame, one production day later in story time.

---

*Method notes: X read via FxTwitter API only (Xitter down; no x.com scrape). FxTwitter exposes no reply/quote text — comment-theme claims are therefore drawn from the counts (quotes ≈ replies) and the post's own text, not from reading replies; flagged as inference where used. ASR is Checkpoint-A-class (large-v3-turbo) and is the timing/lyric source above except the seg-2 stutter, which is read off the burned caption. Claudia canon quotes are from claudia.gallery (crawled 2026-11-22). No generation calls, no spend.*
