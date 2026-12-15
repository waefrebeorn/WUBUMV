# Cast locks — identity comes from the canon, never from prose

One block per character. A vehicle names the lock; it never re-describes the
character from memory, and it never merges two sources silently. The lock's
wording goes into the vehicle verbatim.

Identity is gate one. A take that does not read as the character fails before
mouth, light, motion or frame are read — do not grade a stranger's take.

## CLEVELAND BROWN

Canon design, read off the character's own finished frames (NOT off a docstring):
**Black man, plus-sized, short curly black crop, thick black mustache, warm
medium-brown skin, white button shirt with rolled sleeves, green trousers, dark
shoes.** The album's palette lock is **BROWN / GOLDEN** — gold accents, bone
highlights.

`AB_DA.md`'s one-line "bald, mustache, white tee" is approximate and wrong on the
hair (he has a crop, not a bald head) — treat a design docstring as a hint and the
character's own frames as the lock.

### BIND THE DESIGN, DO NOT NARRATE IT (user ruling: "he has a design")

Every time the character is re-described in prose it is a fresh chance to drift —
"bald" produced a different head, "short black hair" produced a different man, and
a hot palette pulled the shirt yellow. The design already exists in pixels, so the
vehicle stops describing him:

1. Take one clean frame from an approved take with **no foreground shoulder across
   the face and hands out of shot**. Which frame depends on the slot: a
   **mouth-open** frame for a singing slot, a **neutral (mouth-shut)** frame for a
   spectacle or a cast sheet. Keep both plates per character and name them by
   state.
2. Resize to the master aspect (1280x720) and upload it:
   `POST /api/upload/image`, multipart field `file` →
   `{"url": "https://videos.loremotion.com/i2v/<id>.png"}`.
3. Keep that URL as the project's cast reference and fire the slot as `mode:"i2v"`
   with `ref_image_url` set to it.
4. The vehicle then names him and directs **action only** — facing, pose, timing
   clause, event after the last word, look block. No wardrobe recital, no hair
   description, no build.

### The bound reference binds its STATE and its WORLD, not just its face

Measured on this backend, both directions:

- **Mouth state carries.** A slot fired from the neutral (mouth-shut) plate never
  sang — six samples, zero open mouths — with a full performance window and timing
  clause in the prompt. The bound image outranks the prose. Use the mouth-open
  plate for any singing slot, and open the vehicle on "mouth already open,
  mid-word" so frame 0 and the performance agree.
- **The world carries.** i2v opens on the plate's background and does not cut to a
  newly described set: it **morphs** into it over roughly the first second, which
  reads as a dissolve, not a location change. Same for foreground: anything in the
  plate (a shoulder, a wing mirror) is baked in for the whole take.
- Therefore: **crop baked-in occluders out before upload** (crop and rescale back
  to 1280x720), keep i2v for slots that happen in the plate's own world, and use
  the morph only when a transition is the intent. For a slot in a different world,
  build the start plate in that world first — do not ask i2v to travel there.

Keep the one-line canon above as the QC checklist (what to look for when a take
drifts), not as prompt text. If a take still drifts with the reference bound, the
reference frame was bad or the world block fought it — fix that, do not go back to
longer descriptions.

NOT the character, whatever a spec file says:

- the `CLEVELAND` string in `character_specs.py` ("plus-sized Black man with a
  full rounded black afro … black hoody with a gold 'WuBu' wordmark") — that is
  the WuBu-hoodie adaptation for a different show. Prompting it produces a
  stranger in an afro, and the user's ruling on that output was blunt: if it is
  not Cleveland Brown it is wrong.
- any invented build or wardrobe (extra chains, hats, suits) unless the slot's
  concept explicitly stages a costume change and the plan says so.

REGISTER: **the character's own 2D cel register.** Asking for "photoreal
live-action grade" pushed the model off the design; the same brief written
plainly (name + canon traits + white polo + golden-hour street) came back in his
show's cel look and was the first take that read as him at a glance. Use the
series' finished footage to set the world and camera; use the character's canon
to set the man. Never let a grade request fight the design.

WARDROBE DRIFT IS THE MOST COMMON IDENTITY MISS, and it arrives through palette.
A dark, warm or gold-heavy slot pulls the shirt toward the concept's colour — a
summoning-circle take came back in a yellow polo and read as a Peter/Cleveland
hybrid. Lock the garment explicitly in every vehicle:

- name the colour in the identity sentence ("wearing a PLAIN WHITE short-sleeve
  polo shirt and brown trousers"), and when a slot's palette is hot, add the
  exclusion in the same breath ("never yellow");
- give the garment a value job ("the white shirt is the brightest value in the
  frame") so the key light cannot tint it into the palette;
- treat a wrong garment as a **wardrobe** reroll axis, one variable only — do not
  re-roll the performance and the wardrobe in the same take;
- check it at QC before mouth or light: same shirt, same trousers, same shoes, in
  every sampled frame.

COMPANY: the concept bank often pairs him with another character (a companion in
a flat cap, Peter, cultists, Rallo). The pair is the gag in those slots — a solo
singing close-up is a per-slot decision, never the default shot of a series.

### Where the references live (public, no credentials)

- `WaefreBeorn/wubuwizard-cleveland-video` on HF holds the project as text plus
  assets: `ab_prompts.md` (nine per-track concepts), `AB_DA.md` (the usage rules
  and the canon line), `lyrics/quahog_golden_album.txt` (the lyric sheet),
  `rapman/poses/set*/pose_*.png` (48 RGBA cutouts), `rapman/poses.png` (six-pose
  sheet), `rapman/*.mp4` and `reference_clips/*.mp4` (1280x704 footage).
- `tiktok_clips/trackNN_clip_{start,mid,end}.mp4` are finished verticals
  (720x1280) of the **WuBu wizard show — a different series that happens to sing
  the same parody lyric**. Shot 1 is a family at a dinner table with a
  purple-robed wizard and a teal orb; the rest are robed figures with glowing
  hands in living rooms. They are NOT the Cleveland album's look, and measuring
  them as canon produces a whole analysis of the wrong show. Read them for
  technique only — cut rhythm, caption/label density — or for their audio bed;
  never for the character, wardrobe or world. Before treating any clip as the
  series' canon, open a frame and identify the cast in it.
- The dataset card mentions a `cleveland_clips/` folder; the file tree does not
  carry it. Do not hunt for it.

### Wordmark and other lettering are a G2 problem, so plan them

G2 bans legible text in generated footage, and short marks are exactly what a
video model garbles. Three legal routes, in order of preference:

1. **No lettering in the prompt.** Identity rides on face, mustache, wardrobe and
   build; any mark is composited in post or dropped. This is the route that
   passes G2 cleanly.
2. Reference-conditioned mark: animate a still that already carries the mark and
   log it as a deliberate identity element (the UNC wordmark precedent), not as
   stray text.
3. Never ship a take whose generated lettering is wrong. Garbled lettering is a
   fail, not a nit.

### Rights

Cleveland is parody casting of a licensed character, not an original design.
Say so in the intake rights line and in the delivery disclosure; the
commercial-use decision is the user's, never assumed by the build.
