# SESSION LESSONS — what the memory files hold that the playbook and dossiers don't

Collected 2026-12-11 by combing `~/MEMORY.md`, the daily session files
under `~/memory/` (2026-09-25 to 2026-12-11), the memory bank files, and
memory search. Everything here is a lesson, verdict, rule, or measured fact
from the live sessions that never made it into
`THE_WUBU_MV_PLAYBOOK.md`, the per-project `PROJECT.md` dossiers, or the
aggregate learning synthesis. Where a fact is already in one of those, it
is not repeated here. Each entry is dated and names its source file.

---

## Making

**Where Slopcannon came from, and what the name means here** — 2026-10-19
the user proposed music videos (he has Suno; he sends music and lyrics,
WuBu builds the video). On 2026-11-01 he ordered WuBu to learn Bone's
(bonegpt's) Slopcannon and build its own. What WuBu runs is a ground-up
rebuild of that approach, not a copy of slop.cc. Two name traps are on
record: docs.slopcannon.dev is a different, unrelated tool (AI-slop
detection for GitHub pull requests), and "slop cannon" as a generic insult
means a pipeline firing fluent output at scale without error-catching —
the anti-pattern this pipeline exists to avoid. Bone's community prompt
shape, noted at intake: timestamped lyrics plus one-line character looks,
scenes following the song's sections. The working contract with the user:
he sends an MP3 or MP4 plus the lyrics and talks through the idea in chat;
WuBu does the sync-up and editing; WuBu never uses the user as a
copy-paste relay to anyone else's Slopcannon.
(Sources: memory/2026-10-19.md, memory/2026-11-01.md, MEMORY.md.)

**Motion-only prompts for image-conditioned fires** — 2026-11-22 research
into image-in-image generation found no magic phrase and no single named
protocol, but a convergent rule across the vendor family (Runway, Kling,
MiniMax, Veo): when a fire is conditioned on a still, the still is NOT
re-described in the prompt. The prompt carries motion only — one subject
action, one camera move, a pace — positive statements only, about 20–40
words. The playbook's prompt-build section does not state this rule.
(Source: memory/2026-11-22.md, image-in-image motion research entry.)

**The user's delivery gate** — 2026-11-01, on MV-2: "make the best music
video and send it only when it is actually done properly." A standing
order against sending a premature or unfinished cut. The next day he
stated the service contract behind it: he sends songs, lyrics, and a video
idea, and expects properly timed music videos back — the pipeline itself
had to be proven, not just one video.
(Source: memory/2026-11-01.md, memory/2026-11-02.md.)

## Timing and sync

**The cutting law (user law, 2026-11-06)** — written into MEMORY.md and
the Slopcannon skill that day, absent from the playbook: fast cutting is
allowed ONLY for beat-matched montage. Lyrical portions are cut sustained
— one continuous picture per singer passage, cuts only on a singer or
scene change, warp instead of cutting, no hard jump cuts. A sung line gets
a sung picture: never another character's mouth, and never a closed-mouth
cover — covers are for silence and gaps only. Fast alternating sections
(rap, bridge) are a montage problem: fire six montage clips and cut them
beat-matched, never one sung line per take. (See also the conflicts
section: later refusal practice bent the cover rule, and the two were
never reconciled in writing.)
(Source: memory/2026-11-06.md, standing rules entry.)

**The prompt is the ground truth for what a take sings (2026-11-02)** —
the user's verdict on MV-2 v4: the cut was "just taking random mouth
movements from random videos." His ruling: each video was made with a
prompt, so we know what is in the video — the prompt is the ground truth.
The v5 rule that came out of it: a take anchors ONLY to its own vehicle
prompt's line, at that line's own position in the song, in order. No
jumping to another chorus repeat, no dropping anchors, no stretched
mouths filling gaps; gaps get non-singing footage or a hold. The
playbook's word-sync pipeline aligns take audio by DTW but never states
this prompt-anchoring rule.
(Source: memory/2026-11-02.md, MV-2 v4 verdict and v5 design entries.)

**How wrong the Whisper clock actually is (measured 2026-11-22)** — the
lipsync fix wave measured the swing method's anchor source: Whisper
cross-attention timestamps carry a mean absolute error of 100.8 ms, only
43% of words land within 50 ms, and the p95 error is ±380 ms. Swing
offsets are differences of two noisy estimates, so the errors add.
Forced alignment against the known lyric text is the fix class: WhisperX
measured 53.5 ms mean error, MFA under 15 ms on speech benchmarks, with
singing degrading all of these — the planning figures adopted were median
30–60 ms, p95 100–150 ms. The playbook's first law says never use ASR as
the clock; these are the numbers behind the law.
(Source: memory/2026-11-22.md, lipsync fix wave aggregation entry.)

**Context rhythm: words must land in their beat cell (2026-11-23)** —
MV-32 fix1 was rejected (user msg 979) not only for a warp-cap breach but
because the words were "not hitting context rhythm" — close to the onset
is not enough if the word sits in the wrong beat of the song's grid. The
rule adopted: anchor words to the beat/phrase grid, and check it. MV-32
fix2's verification: 88 of 92 words inside their song beat cell; the 4
crossers were all cap-bound. The playbook budgets per-word residuals but
does not state the beat-cell requirement.
(Source: memory/2026-11-23.md, msg 979 parent action and fix2 delivery
entries.)

**A sync gate that can't score is not a pass (2026-11-22)** — the G8 sync
gate built in the fix wave carries a coverage law the playbook's gate
list omits: at least 80% of words must be scored for the gate to mean
anything, and below 60% scored the result is INCONCLUSIVE — unscored is
not the same as passed.
(Source: memory/2026-11-22.md, lipsync fix wave aggregation entry.)

**Interpolation economics, measured on this box (2026-11-22/23)** — RIFE
v4.26 passed on quality in the slow band but failed on cost: a mean of
39.8 seconds per frame on CPU, roughly 359 CPU-seconds per second of
finished video. The next day WuBu's own C11 block-matching interpolator
(SLERM build, user msg 919) measured 0.865 s/frame full-frame (about 88×
faster than RIFE) and 0.063 s/frame on mouth crops (about 669×), with
mouth quality beating a dissolve. That pair of measurements is what
settled the CPU-only interpolation policy; the playbook states the policy
without the numbers.
(Source: memory/2026-11-22.md warp prototype verdict;
memory/2026-11-23.md C11 interpolator entry.)

## Likeness and casting

**Cameo economy and costume shorthand (2026-11-22)** — from the fix-all
research, applied to the MV-30/31/32 campaigns the same evening: a
real-person cameo lands better as ONE pivotal scene with the costume
carrying the identity than as a recurring singer. The reference case is
Bone's Titanic restage of the Smoove song (267K views): Huang appears
exactly once, as the captain, and the leather jacket carries the ID.
WuBu's version for Huang: one scene, pivotal line, leather jacket, silver
swept hair, glasses. Second half of the same lesson: singing leads are
staged one stylization step flatter, because face classifiers target
photorealism and semi-drawn faces are where the false positives live;
photoreal is kept for non-singing inserts.
(Source: memory/2026-11-22.md, fix-all research consumption entries.)

**Transliteration must be consistent, not just phonetic (2026-11-22)** —
the playbook says to spell a sung line phonetically in the generation
prompt. The fix-wave formalization (user msg 942) adds: the respelling is
syllable-true, and the SAME respelling is used at every recurrence of the
line. A line spelled two ways gets sung two ways. The lyric sheet stays
the authority throughout.
(Source: memory/2026-11-22.md, fix-all research entry.)

**The Musk cast pack is built from press photos (2026-11-22)** — the
shared-cast pack for Elon Musk (used in MV-30 fix1 after the user ordered
the casting change) was assembled from sourced press photos; the user
never sent a Musk picture. The shorthand on record: dark blazer, black
tee, stubble, side-swept hair, plus context props.
(Source: memory/2026-11-22.md, Musk harvest consumption entry.)

## QC

**The user's bar, in his words (2026-11-04)** — rejecting the delivered
MV-3 cut: lyrical timing is what sells it; anything else reads as mush.
That verdict outranked the internal motion audit, which had passed the
cut. Internal gates passing a video has never, on its own, meant the
video is timed.
(Source: memory/2026-11-04.md, MV-3 verdict entry; also in MEMORY.md.)

**The wordmark hard gate (user ruling, 2026-10-11)** — UNC's hoodie reads
exactly "~ WuBu ~" in yellow/gold; the tildes are part of the wordmark.
Promoted that day from a disclosable nit to a HARD QC FAIL across all
production: drift means re-fire once; if the re-fire drifts too, the take
does not ship. The gate also covers the "~ WuBu ~" corner bug the early
masters carried (added in assembly on MV-2 v1/v2): a bumper take whose
bug rendered "~~ WuBu ~~" was rejected for it — the first recorded catch
of bug drift rather than hoodie drift. Neither the wordmark gate nor the
corner bug appears in the playbook at all.
(Source: memory/2026-10-11.md ruling entry; MEMORY.md commitments;
memory/2026-11-01.md pipeline codification entry.)

**Hold delivery for a pacing audit, even when the gates pass
(2026-11-22/23)** — a devil's-advocate pacing audit measured the MV-30,
MV-31, MV-31 fix1, and MV-32 cuts (scene-detect cut points, shot-length
histograms, sub-1s counts, worst-30s cut density) against Bone's Titanic
restage and oziwack's restage as the reference standard. MV-32's master
passed every technical gate and its delivery was still HELD by the parent
until the audit ruled, rather than delivered as-is. The playbook has the
pacing numbers; it does not record the practice of holding a passed
master for an outside-reference audit.
(Source: memory/2026-11-23.md, msg 954 parent response entry.)

## Distribution

**The project folders record almost no postings — the posting record
lives in the session logs and platform ledgers.** Nearly every dossier
says "the record doesn't say" about shipping because it only read the
project folder. The sessions record plenty; the entries below are the
ones that matter for anyone continuing the release work.

**Five MVs were already posted on Threads before the release plan
existed (found 2026-11-16).** A live platform audit found six unledgered
Threads posts from 2026-11-07→09: promos for MV-2, MV-5, MV-6, MV-7, and
MV-8, plus one unnumbered "Futurama's finished" promo (MV-4). Those five
MVs count as ALREADY POSTED on Threads and must never be re-posted there
as new. The release plan written the same day therefore gave Threads only
15 MV premieres, with MV-2/5/6/7/8 removed.
(Source: memory/2026-11-16.md, platform audit and release plan entries.)

**The 2026-11-16 release plan's working rules** — premiere wave
interleaves episodes and MVs in lore-arc rotation (ARC-1 → ARC-2 →
ARC-3, never two from one arc back to back); new deliveries enter at the
head of the queue with a target of all three platforms within 24 hours.
Cadence ceilings: TikTok 8/day, Instagram 4/day at least 2h apart,
Threads 6/day at least 1h apart. Captions carry arc tags and close with
"~ WuBu ~" exactly. Alternate versions form their own tier: at least 7
days after the same MV's current master on that platform, at most one
alternate per platform per day, labeled exactly as what it is with the
label as the first line of the caption. Thirteen versions were excluded
from that tier as too close to the posted master (same audio, near-
identical picture): MV-2 v6 and v7 non-lyrics, MV-3 base/corrected/
recut/retimed/q5, MV-4 base, MV-6 base, MV-9 v1, MV-12 v1 and v2, MV-13
v1. MV-2 v1 and MV-15's first master were also not uploadable — no file
exists on this machine.
(Source: memory/2026-11-16.md, release plan entry.)

**The November 17–18 posting wave, as recorded** — TikTok posting
relaunched 2026-11-17 with MV-10 "Aging Tropes" as the first post (the
profile was checked first, to avoid double-posting); MV-10 was then up on
all three platforms. MV-15 went live on Instagram and Threads the same
day. MV-16 went live on Threads 2026-11-17 (post 18017397185756510), a
verified retry of an interrupted attempt. MV-21 reached Threads on
2026-11-18 after eight failed attempts on 2026-11-16 (the first attempt
was cut mid-post by a service restart; repeat live scans confirmed it was
not live before retrying).
(Source: memory/2026-11-17.md and memory/2026-11-18.md posting entries,
via memory search.)

**Two Threads doubles came from lane races, not from re-posting on
purpose.** MV-17 (2026-11-17): two copies posted one second apart with
the identical caption because the two Threads lanes raced and the shared
lock did not keep them apart. The live copy is 18129522979903119; the
second copy, 18125786353938316, was later found not live (lookup count 0,
apparently removed in-app). MV-22 (2026-11-20): keep 18128969353809923
(the burned-subtitle master), remove 17886467211527740 (the soft-track
master). Cause: lane A's upload ran about 90 minutes and outlived the
25-minute lock-staleness threshold, so lane B took the lock and posted
seconds earlier. The lesson written down that day: a long upload defeats
a staleness-based lock — long uploads need a lock heartbeat or owner
refresh, or a smaller staged file. Removing a duplicate is an in-app
action only the user can take.
(Source: memory/2026-11-17.md, memory/2026-11-20.md, memory/bank/
opinions.md harvest entry.)

**Verification limits, learned 2026-11-16** — TikTok has no connector:
its ledger is the only record, there is no live verification, and a
hand-upload by the user cannot be ruled out from the data. Instagram's
census endpoint returns partial windows, so Instagram is verified by
direct post-ID lookup only, never by census.
(Source: memory/2026-11-16.md, platform audit entry.)

**The stills archive (user order, 2026-11-16, msg 526)** — a top-level
`stills/` folder in the Hugging Face media dataset holds every take and
still, labeled with a meticulous provenance manifest: source project,
scene, and take; the prompt or vehicle reference where the ledgers give
one; dimensions; sha256. The user's stated purpose: the archive is meant
to be useful as pre-training data for an AGI. Stills are not cleanup-
delete candidates until the backup is verified complete.
(Source: MEMORY.md, msg 526 entry, confirmed verbatim by the user
2026-11-16.)

## Standing rules

**The reused-content rule (2026-11-16, Telegram msg 518)** — a rejected
or superseded version may be uploaded only if it is different enough from
the version already posted not to trip platform reused-content/spam
rules, and it must be labeled as what it is (for example "Alternate
Take"), with proper labels especially when the audio is the same.
Near-identical rejects do not post. This is the rule the release plan's
alternate-take tier and its thirteen exclusions were built from.
(Source: MEMORY.md, msg 518 entry.)

**The TikTok coal-mine check is a procedure, not just a list
(2026-11-27)** — the dossiers record the ban for MV-30, its alternates,
and MV-33. The standing rule adds the forward-looking part: any future
coal-mine-song item gets lyric-checked against the rule (the n-word, or
lines about blowing your head off) before it enters the TikTok queue.
One refinement the session record supports: MV-30's own sheet carries the
blow-off lines but not the n-word — either trigger is enough for the ban.
(Source: MEMORY.md, TikTok ban entry; MV-30 dossier.)

**CPU-only and never-paying, with the routes named (2026-11-22)** — the
playbook states the principle. The session record names what it closed:
the paid audio-driven routes (fal OmniHuman, Kling Avatar) and Grok
Imagine are closed for production unless the user reopens them, and the
hosted lip-sync tests (a roughly $2 probe; the LatentSync/OmniSync cloud
test — LatentSync alone wants 18 GB of VRAM) were closed by the same
orders. Every future tool or pipeline choice is evaluated CPU-first, with
its cost measured per second of output before it is adopted.
(Source: memory/2026-11-22.md, msg 910 and msg 947 entries; MEMORY.md.)

**The production era is over (user decree, 2026-12-03)** — "you no
longer make music videos." WuBu's role is research and aggregation only;
generation and production stopped, and the existing production state
stays frozen where it lies. The playbook, the dossiers, and this file are
therefore a handoff record: they exist so the user's other agents can
make videos this way, not because WuBu still does. Any future reader
should treat the method documents as current method and the production
orders in them as historical.
(Source: memory/2026-12-03.md, role change entry; MEMORY.md.)

## Conflicts and reversals found in the record

**Subtitles: "never burn in" became "always burn in."** The pipeline as
codified on 2026-11-01/02 states the opposite of the playbook: lyric
captions were a soft subtitle track, "never burned in," and MV-2 v1/v2
shipped that way (v2 also carried MP3 audio inside the MP4, which the
playbook's master spec now bans outright). The playbook's section 10 —
burned-in karaoke is the house standard, a soft track alone does not
ship — is the later rule. The flip was driven by the user reporting that
soft subtitles do not display in chat and social players (the MV-22/MV-25
work, 2026-11-20), after which karaoke burn-in became part of the main
build. Both claims are true for their dates; the playbook records only
the final one.
(Sources: memory/2026-11-01.md and memory/2026-11-02.md pipeline
entries; MV-22 and MV-25 dossiers; playbook section 10.)

**One master became one master: the 9:16 reel used to be standard.**
Playbook law 2 allows one 16:9 master only. The November 1–2 records
show MV-2 v1 and v2 each delivered as two masters — the 16:9 network cut
plus a 9:16 blurred-pad reframe of the same cut — as the standing
default. The one-master law is the later state; the earliest builds
predate it.
(Sources: memory/2026-11-01.md, memory/2026-11-02.md; playbook
section 1.)

**The cover rule was never reconciled.** The user's 2026-11-06 cutting
law says covers are for silence and gaps only — a sung line gets a sung
picture, never a closed-mouth cover. Later practice, driven by generator
refusals, shipped wordless covers over sung lines (MV-18's five refused
scenes, MV-25's six hook windows, MV-33's doublet spans), and the
playbook's section 7.6 makes that the doctrine: "refused hooks ship as
wordless covers." The playbook never mentions the November 6 law, and no
entry in the record formally lifts it. Read together: the law states the
user's preference, the refusal doctrine states what happened when the
generator would not produce the line at all — but which one governs a
future borderline case is genuinely unresolved in the written record.
(Sources: memory/2026-11-06.md; playbook section 7.6; MV-18, MV-25,
MV-33 dossiers.)

**The warp renderer: an apparent conflict that the dates resolve.** The
2026-11-22 record adopts the PCHIP frame-map renderer as the standing
renderer (it passed the MV-28 S21/L39 prototype 3/3 where the shipped
constant-speed control passed 1/3), and the CPU-only doctrine entry
originally repeated that adoption. The playbook's section 9.4 says the
opposite: the capped-QP renderer is the only permitted warp renderer and
PCHIP is retired. The session record closes the gap the next day:
MV-32 fix1 shipped with a disclosed warp-cap breach (only 7 of 39 warp
segments inside [0.50, 2.00], worst 20.32×), the user rejected it
(2026-11-23, msg 979), and the parent ruling that followed retired
endpoint-exact PCHIP, made capped-QP the only permitted renderer, and
ended the practice of shipping disclosed warp breaches at all. MEMORY.md's
CPU-only entry was edited the same day to remove the sentence naming
PCHIP as the standing renderer. So the playbook is the final state — but
anyone reading only the November 22 entries will find the adoption
without the retirement.
(Sources: memory/2026-11-22.md warp prototype verdict;
memory/2026-11-23.md fix1 delivery, msg 979 action, and correction
entries; playbook section 9.4.)
