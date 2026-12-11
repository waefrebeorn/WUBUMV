# Study — @devgetsit, status 2128231169065943394

## What this is

A 19.4-second horizontal clip of a fake home video: at a Miami hotel pool party at night, filmed on a phone with the flash on, a giant woman's head floats face-up in the pool — only her face above the water, no body — and party guests take turns running down a diving board and jumping onto her enormous lips, which work like a trampoline. The post is openly a tool test: the text says it was made to try Seedance 2.5, and the post prints the maker's full generation prompt, including a timed beat sheet, underneath a short deadpan caption.

- Views: 50,854 · Likes: 297 · Bookmarks: 224 · Retweets: 20 [PUBLISHED, via FxTwitter]
- Duration: 19.37 s · 1920×1080 (landscape, 16:9) · 30 fps [MEASURED]
- Artifact: video.mp4, md5 `898474596ea448f5ed46db0472c31085`
- Post text: a three-line caption plus the full prompt [PUBLISHED]

## The premise, and how fast it is priced

The caption prices the premise before the video is even played. It is written as flat status updates from the scene itself: the man in the Hawaiian shirt "went off that board 20 minutes ago. We're still waiting." / "She didn't even wake up." / "Lifeguard says it's technically not against the rules." / "Who's going next?" So the joke — people bounce off a sleeping giant's lips, and the heaviest man has been launched into the sky and has not come down — is fully stated in text, in the present tense, as if it were still happening. The video then plays as the evidence. Inside the video, the premise needs no setup either: the first frame already has the giant face in the pool, the diving board over her lips, a crowd watching, and the first jumper in the air.

## Beat by beat

The post publishes its own beat sheet [PUBLISHED]; the sampled frames (every 5 s) confirm the setup, a mid-clip jumper landing at her cheek (~5 s), the big man's leap (~10 s) and his landing on her lips (~15 s) [MEASURED].

1. **0–2.5 s — jumper 1.** A man in orange trunks lands feet-first on her lips; they press down and spring him high across the pool into a far splash. She opens one eye.
2. **2.5–5 s — jumper 2.** A skinny man cannonballs onto the lips and is bounced straight back up, landing standing on the diving board where he started, looking confused. The crowd screams.
3. **5–8 s — jumper 3.** A man in a backwards cap backflips, overshoots the lips, lands on her nose and slides off into the water. She scrunches her nose.
4. **8–11 s — jumpers 4 and 5.** Two friends in matching striped trunks jump together, land side by side on the lips, and the bounce throws them into each other mid-air; they fall into the water on opposite sides of her face.
5. **11–14.5 s — the big guy.** A large man in a Hawaiian shirt lands heavily; the lips press deep, ripples ring out across the whole pool, and he is launched straight up out of the top of the frame. The whole crowd tilts its heads up and films the sky. She looks up too.
6. **14.5 s–end — the wait.** Silence. Everyone stares at the sky. She turns her eyes to the camera and blinks. Then he falls back down, lands feet-first on her lips again, and is bounced straight back out of frame. She calmly closes her eyes.

## What carries the count

There is no number on screen. The count is the jumpers: five entrances, each one changing a single variable — first a clean bounce, then a bounce that returns the man to the board, then a miss onto the nose, then two at once, then the heaviest man. The score at the end is hang time: the last beat is several seconds of an empty sky and a waiting crowd, and the payoff is not a new trick but the same landing happening a second time.

## Speech

The Checkpoint B ASR pass (distil-large-v3, single pass) returned **6 words**: "Goh! Oh! Goh!" in the first 2.3 seconds, and "Getty! Thank you." squeezed into the final 0.1 seconds. Flagged, not fixed: the first three are crowd shouts as the first jumper lands, not dialogue; the last two sit on the very edge of the clip over crowd noise and read as the recogniser guessing at sound, not as words anyone says. There is no spoken dialogue in the video — the track is party chatter, gasps, splashes and board noise (mean volume −25.6 dB [MEASURED]). Speech rate as transcribed: 6 words over 19.37 s, about 19 wpm nominal, effectively zero. No burned-in captions appear in any sampled frame, so there was nothing to cross-check the fragments against.

## Things worth copying

1. **Write the caption as an incident report from inside the scene.** Flat, present-tense updates ("still waiting", "technically not against the rules") state the whole joke and its stakes before the first frame, and the video becomes proof of the report.
2. **One gag, escalated by one variable at a time.** Solo, solo, a miss, a double, the heaviest man. Nothing else changes — same board, same face, same camera — so each entrance is easy to compare with the last.
3. **Hold the wait.** The strongest beat is the empty sky: several seconds of nobody moving, everyone looking up. The payoff is the same landing repeated, which only works because the wait was held.
4. **Ban the easy reactions.** The published prompt forbids laughter from everyone and forbids her mouth from ever opening; her whole performance is blinks, eye moves and one nose scrunch. That restraint is what makes an impossible thing read as real phone footage.
5. **If the post is a tool test, print the recipe.** The full prompt is in the post, and the saves reflect it: 224 bookmarks against only 297 likes. People bookmarked the method, not just the clip [INFERRED — from the bookmark-to-like ratio; the post itself does not say why people saved it].

## What is new here, against the earlier studies

- **The maker publishes the full prompt.** Earlier studies in this intake had to infer how a clip was made. Here the recipe is printed in the post — locked layout, per-jumper casting, a timed beat sheet, and explicit bans ("nobody laughs", "her lips are always closed") — so the plan can be compared against the delivered frames directly. The delivered clip runs 19.37 s against the sheet's 18 s, and the sampled frames land where the sheet says they should.
- **The caption does the pricing in character.** Other posts in this intake price a premise inside the video or in a plain descriptive caption. This one prices it in deadpan in-world updates, including a cost stated as elapsed time: a man has been missing in the sky for 20 minutes.
- **Bookmarks nearly equal likes.** 224 saves on 297 likes (and only 0.6% likes per view) is a different shape from the story clips in this intake; the thing being saved is plausibly the prompt.
- **Horizontal, on purpose.** The prompt asks for horizontal phone video, and the post runs 16:9 in a mostly vertical intake — the wide frame is part of the home-video disguise, since it holds the face, the board and the crowd in one locked composition for the whole clip.

## Scope note — what could not be verified

- Beats 1–4 are taken from the maker's own published beat sheet; the 5-second frame grid directly confirms the opening setup, the ~5 s cheek landing, the ~10 s leap and the ~15 s landing, but not every sub-beat between samples (for example jumper 2 landing back on the board).
- The ASR fragments are crowd noise, not speech; nothing in this study treats them as dialogue. Finer crowd sounds the prompt asks for (a falling whistle, the board's twang) cannot be confirmed from a transcript pass.
- Whether the clip was generated in one pass or several, and whether the posted prompt is the exact prompt used, cannot be verified from the post; the post states it was a Seedance 2.5 test, and that claim is the maker's own [PUBLISHED].
- Engagement figures are as FxTwitter reported them at fetch time (2026-12-04).
