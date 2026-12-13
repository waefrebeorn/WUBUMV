# STUDY — @HisYTStory, "I Was His Present 😨" (first-person hunted-at-a-birthday story)

- **Post:** https://x.com/hisytstory/status/2126693094540148864 — posted 2026-11-28 15:02 UTC [PUBLISHED via FxTwitter]
- **Post text / title:** "I Was His Present 😨" [PUBLISHED]
- **Account:** @HisYTStory, 29,745 followers at fetch [PUBLISHED]. New to us. Metrics at fetch: 2,049 views / 36 likes [PUBLISHED] — small reach on this one despite the bigger account.
- **Artifact:** video.mp4 — 1080×1920, 30 fps, 84.22 s, 87,626,559 B, md5 `151e65e90d62f0946ecb2eb9a3731a1b` [MEASURED]
- **Form:** 3D game-engine-style animation (stylised human rigs, suburban house + woods). One first-person narrator tells the whole story in past tense; word-by-word burned-in captions; the pictures illustrate the narration, they don't act scenes [MEASURED, frame grid + ASR].

## What happens, beat by beat (narration transcript, Checkpoint B)

1. **0–6 s — the empty party.** "I was the only one who showed up to my new friend Ryan's birthday party and was confused because I assumed he had invited more people." One guest is the first wrong note.
2. **6–12 s — the planted warning.** Ryan's parent(?) sends him out back: "Make sure you have good running shoes on." The narrator flags it himself: "I tilted my head since that was a weird thing to say."
3. **12–19 s — the gift is refused.** Ryan is in the backyard in camo, holding a bow. The narrator hands over the present; "he just threw it on the ground." Both parents come out, each holding a bow too.
4. **22–27 s — the title lands as a line:** "No need for a present. You're my present. It's hunting season. And so I made sure to bring my own game."
5. **27–34 s — the countdown.** "You're going to have about 10 seconds to make it into the woods before we try and get you, okay?" Ryan counts down from 10 on screen; the narrator runs.
6. **34–47 s — chase escalation.** Trip on a vine; an arrow passes over his head ("Almost had him, I heard Ryan cry"); he climbs the tallest tree while the family shoots at him.
7. **50–62 s — the tool is built on screen.** The tree is covered in long vines; he rips and weaves them into "as big a net as I could" — the making is narrated step by step *before* the net is used.
8. **62–72 s — the net works.** He throws it down as Ryan climbs up; Ryan falls and tangles in it; the parents rush to Ryan, not to the narrator.
9. **72–81 s — escape.** He hops branch to branch deeper into the woods until it opens onto an interstate, flags down a car, gets home safe.
10. **81–84 s — consequence without closure.** "Later, the police showed up to Ryan's house, but he and his family were gone." End.

## Speech

- Checkpoint B (distil-large-v3, single-model) transcript: **370 words over 84.2 s ≈ 264 wpm** [MEASURED] — wall-to-wall narration, essentially no dead air and no dialogue scenes. Sentences are short, concrete, one action each ("I ripped the vines up." / "I threw the net down."). The density does the retention work; the animation is a picture book under it.

## Craft mechanics worth stealing

- **The title is the twist, compressed.** "I Was His Present" gives away the premise's darkest fact before frame 1 — the video then only has to explain *how*, and the same sentence is re-delivered as dialogue at the reveal (~24 s), so the title pays off twice.
- **One innocent line, planted early, turns sinister.** "Make sure you have good running shoes on" reads as small talk at 8 s and as a death sentence at 27 s. The narrator even underlines it ("that was a weird thing to say") so nobody misses the plant.
- **A spoken countdown the audience counts with.** The 10-second head start is a real timer inside the story — the viewer experiences the head start at the same speed as the prey.
- **The escape tool is manufactured on screen.** Vines → ripping → weaving → net: three narrated steps build the weapon before it fires, so the win feels earned instead of gifted.
- **Authorities arrive to an empty house.** Police come, the family is gone: the world registers the crime, nobody is punished, and the story ends sequel-shaped without a "part 2" card.

## Transplants (as rules)

1. **Compress the whole twist into the title,** then re-deliver that exact sentence as a line at the reveal.
2. **Plant one line of innocent dialogue in the first 10 seconds** that the audience will re-hear as a threat after the turn; have the narrator flag it as odd.
3. **Give any chase a spoken countdown** the audience can count along with — a shared timer is a free tension engine.
4. **Show the winning tool being built, step by step, before it is used** — manufacture first, payoff second.
5. **End with the consequence arriving too late** (police, parent, boss) to an empty room: closure for the viewer, freedom for the sequel.

## Honest scope

Single-checkpoint ASR only (Checkpoint B, distil-large-v3), run to an isolated path per the lean protocol; the transcript was clean and matched the burned-in captions on every sampled frame, so no fallback was needed. Speaker attribution of the early "running shoes" line (parent vs Ryan) is [INFERRED] — the transcript does not name the speaker and the frame at that timestamp is a close-up of the narrator. Beat timings are ASR segment boundaries cross-checked against a 5-second frame grid, not a shot list. View/like counts are at-fetch values. The account's wider catalogue was not surveyed — this is a one-post read.
