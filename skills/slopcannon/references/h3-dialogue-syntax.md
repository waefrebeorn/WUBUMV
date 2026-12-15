# H3 dialogue syntax — the exact contract (researched 2026-12-04)

From MiniMax's own `VIDEO_PROMPT_WRITING_GUIDE_ref_en.md`, the ComfyUI H3 prompt guide,
and the vultr/mage write-ups of the official structure.

## The tag

- `<d>[Language] exact words.</d>` — **only** the language tag and the verbatim words go
  inside. Never a description, never a translation, never a summary.
- Speaker ID `(S1)`, `(S2)`, `(S1,S2)` for unison, written **right after the person** who
  speaks or sings. IDs index voices, not characters, and stay stable across shots.
- The verb and delivery stay **outside** the tag: `... (S1) sings: <d>[English]…</d>`.
- Voice identity is established **once, where the voice is first heard**, outside the tag:
  character type, age, gender, on/off screen, pitch, timbre, rate, accent.
  Good: `CLEVELAND, a middle-aged Black man with a warm, resonant mid-range voice (S1) sings:`
  Weak: `a warm mid-range male voice sings:` (no subject, no ID anchor).

## Tags that matter for a music video

| tag / phrase | meaning |
|---|---|
| `(S1)` | speaker id |
| `<d>[English] …</d>` | one sung/spoken line |
| `says in an off-screen voiceover:` | narration, plus "while his lips remain completely closed" if on screen |
| `<scenetrans>` | at both sides of a cut when one line carries across it |
| `<cutoff>` | speech that the clip's end cuts off |

## The two rules that decide whether the mouth works

1. **Fit the words to the shot.** A long speech in a short shot breaks lip sync. On a 5 s
   clip, one short line is the safe maximum — our hook line (5 words) is right at the limit.
2. **Rehearse the line where it sits.** `At 00:00.500, CLEVELAND (S1) sings: <d>…</d>` —
   the local onset is an instruction, and a take whose line starts at 0.50 s can be
   dropped into a song window that begins 0.50 s before the sung onset. Without an onset
   the line floats and the mouth lands wherever the model chose.

## Consequence for assembly

Because the onset is authored, a singing take is *portable*: its spoken span begins at a
known local time, so the slot can be cut to start that far before the song's word. That is
how the hooks get aligned (slots anchored at hook_onset − 0.50 s).


## Why the mouth stayed shut — three measured causes (2026-12-04)

From Phosphene's H3 documentation, the note.com ref2va write-up and the Hypernatural
lip-sync skill, all of which match what the takes did:

1. **Stillness words freeze the whole scene, mouth included.** "static", "holds still",
   "motionless", "camera completely still" stop the performance. Every singing vehicle I
   wrote said *stands still* and *camera completely still* — that is why a take could say
   the line and still not move its mouth. Write motion: head and shoulders moving with the
   line, camera on a slow drift.
2. **An open-mouth reference freezes open; a closed-mouth reference is the one that
   animates.** This is the opposite of the rule I had been following for singing slots.
   Bind a clean, face-forward, **mouth-closed** plate and let the prompt open the mouth.
3. **Budget ~8 words per 5 seconds, and say the mouth closes after the line** ("his mouth
   settles closed"), or it keeps working after the speech ends.

Additional rules that came with them:

- One face in frame while a line plays — every mouth in frame follows the voice.
- Longer than `~3 s` of silence invites invented speech; state "do not move the mouth"
  before and after a line.
- For true lip-sync H3 has a **Lip-sync / ref2va mode that takes the audio itself**
  ("it performs the track and keeps your audio exactly as it is"). LoreMotion does not
  expose that mode, so here the mouth can only be *plausible*, never phoneme-locked —
  and the take's own audio is discarded at assembly regardless.
- Words inside `<d>` and nowhere else; a line in quotes is not spoken.
