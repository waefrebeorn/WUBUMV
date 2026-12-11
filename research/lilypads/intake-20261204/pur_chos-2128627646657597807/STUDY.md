# STUDY — @pur_chos post 2128627646657597807: "The Experiment" (one girl never gains, one girl always does)

Lean lilypad study, user-sent 2026-12-04. Claim classes: **[PUBLISHED]** post/account data, **[MEASURED]** from the artefact on disk, **[INFERRED]** reading, stated as such.

## Who / the work in numbers

- **@Pur_chos** ("Ai TrendPlay", 10,394 followers at fetch) **[PUBLISHED]**. Second post studied from this account (same day as the 150-kilo test melodrama); like that one, the post carries **no caption text** — the video is the whole post **[PUBLISHED]**.
- Posted 2026-12-03 23:09:13 UTC; at fetch (~11 h later): **49,722 views / 235 likes / 104 bookmarks** — bookmark:like 0.44, again save-heavy **[PUBLISHED]**.
- Artefact `video.mp4`: md5 `9d5e31655b1650a189eb46c08cb461f0`, 13,645,731 B, **720×1280, 30 fps, 73.93 s**, integrated loudness ≈ −14.3 LUFS **[MEASURED]**.
- Authorship: **"Made with TrendStory.io"** watermark throughout — same app-story factory as the companion post **[MEASURED]**.
- Speech: single-checkpoint ASR (distil-large-v3, `asr_one.json`), 21 segments, **232 words ≈ 188 wpm** — a mix of one narrator-experimenter voice and in-scene dialogue, cross-checked against the burned-in word-by-word captions in the frame grid **[MEASURED]**.

## What happens (beat by beat, from ASR + grid)

1. **0–7 s — the law, stated in full by its author.** A muscular yellow sloth-like creature in a gold "67" chain, at a table heaped with burgers: *"This girl is going to eat everything and never gain weight. And this other one, everything she eats is going to make her even fatter. Let my experiment begin!"* Both rules, both bodies, one breath — and the law's author stays on screen as a character for the whole piece.
2. **7–17 s — the law demonstrated as a snack.** The thin blonde girl asks for Doritos, gets them; the creature pronounces the heavy girl's sentence: *"You're doomed to be fat!"*
3. **17–26 s — parallel breakfast #1 (the thin girl).** Deadpan: *"For breakfast I like to eat light, so I only have cake, Coke, cereal, and eggs with bacon. And whatever's left I give to my cat, because he's super skinny, poor thing."* The table in frame agrees: cake, bacon, cereal bowl, Coke bottle, a hairless cat.
4. **26–38 s — parallel breakfast #2 (the heavy girl).** Same slot, opposite ledger: *"For breakfast, I only drink water, then I eat a few ice cubes, and finally I grab a straw and breathe in a little air. And I still end up gaining weight."* In frame: a plate of ice cubes, a glass of water, a straw, a fat orange cat as her mirror.
5. **38–55 s — the rigged gifts.** The creature brings the thin girl a giant tub labelled HYPERCALORIC GAINER ("to see if you put on some weight" — she hugs it in bed); for the heavy girl on a treadmill, his gift is a bucket of **iced popcorn**: *"At least it'll cool me down a little."* Midway through this stretch the piece runs its ~4 s in-story ad for the tool (same fixture as the companion post).
6. **55–62 s — the cruelty line + the question.** The thin girl, walking with an ice-cream tower: *"No matter what you do, nothing will ever make you as skinny as me."* The heavy girl, alone at the lockers: *"Am I going to be fat forever?"*
7. **62–74 s — the planted prop + the re-arm.** She finds a **weight-loss pen** left in her cabinet: *"What's this? A weight loss pen? Who left this here?"* Cut to the creature on a rooftop with binoculars, watching the campus: *"Now my experiment begins. She must have found the surprise I left in the cabinet by now."* — the whole episode was the setup; the experiment he announced at 0 s only actually starts in the final line. Tool end card closes it.

**Joints:** the middle is pure therefore (law → demonstration → parallel proof → rigged gifts), and the ending is a but: everything shown was prologue *but* the real experiment starts now.

## Craft mechanics worth stealing

- **The law has an author, and the author is cast.** The premise isn't narration from nowhere — its inventor announces it, enforces it (the rigged gifts), and closes the episode still running it. A rule with a face can be blamed, which gives the victims' suffering an address.
- **Parallel plates: one slot, two ledgers.** The breakfast diptych is the whole argument made edible — identical meal-slot, opposite contents, opposite outcomes. No explanation is needed after the second plate; the contrast IS the exposition.
- **Gifts as rigging.** The experimenter never argues with his subjects; he hands them objects (gainer tub, iced popcorn, the pen) and the objects run the plot. Every transfer is a move the recipient must answer.
- **The episode is a plant, and says so at the end.** The final line retroactively re-labels everything before it as setup and converts a found prop into next episode's engine — the same re-arm trick as the companion post, executed with a prop instead of a verdict.
- **Format chassis (shared with post 2128403298403381365):** ~74 s, word-by-word burned captions, ~4 s mid-roll self-ad for the tool at the midpoint, cliffhanger re-arm, tool end card. Two different story engines (disguise test / law-and-experimenter) poured into one production mould.

## Transplants (rules for our slate)

1. **CAST THE LAW'S AUTHOR:** when an episode runs on a premise-law, give the law an inventor who stays in frame, enforces it with objects, and can be blamed for it — a rule with a face beats a rule in narration.
2. **PARALLEL PLATES:** prove an unfair law with a diptych — the same slot (meal, payment, morning) shown on two bodies with opposite ledgers; let the second plate be the exposition, no commentary after it.
3. **GIFTS ARE MOVES:** an authority figure advances the plot only by handing over objects whose contents are rigged; the recipient's answer to the object is the scene.
4. **THE PLANTED PROP FINALE:** end an episode by planting one unexplained object in the victim's private space and closing on its planter confirming the plant — the object, not a speech, is the cliffhanger.
5. **NAME THE EXPERIMENT LATE:** let the final line re-label the episode ("now my experiment begins") so the audience re-reads everything they just saw as setup — a cheap, honest way to make a first instalment feel like chapter one of something rigged.

## Honest scope

Transcript of record = single ASR checkpoint (distil-large-v3): the dual-checkpoint runner was OOM-killed on the companion post under VM memory contention, so this post was run single-checkpoint from the start and cross-validated against the burned-in word captions at every grid point. Minor ASR noise flagged, not resolved: "Siz" (7.3 s) reads as "Sis"; one mid segment (32–38 s) merges two speakers. The creature's exact species (sloth-like) and the "dad" relationship in two lines are **[INFERRED]** from staging and address terms. No prompt layer exists in the artefact; none is claimed. Frame evidence = 15-frame grid at 5 s intervals plus per-5 s stills in `frames/`.
