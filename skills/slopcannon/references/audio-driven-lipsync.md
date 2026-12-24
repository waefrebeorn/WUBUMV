# Audio-driven lipsync — the rejected route, and the two real sync sources

A generated i2v take's mouth articulates the model's own audio, not the song. Cutting or
retiming cannot make it phoneme-true on its own.

**MASKED-MOUTH REPAINT IS A REJECTED ROUTE. IT NEVER WORKED.** The masked-mouth replacement pass (an ONNX mouth crop pasted back over the
lower face) was proposed as a fix, produced smeared mouths, and was ruled out
by the user on 2026-12-14 — it never worked and was a hallucinated route. The
whole recipe was deleted with it.
Do not rebuild it, do not re-propose it under a new name, and do not put the
words in a plan as a fallback. If a plan needs it, the plan is wrong.
The route keeps coming back under library names — Wav2Lip (ONNX or torch),
"audio-driven lipsync", any face-crop -> redraw-mouth -> paste-back pass — and
the ruling is the same for all of them. Permanent ban (user, 2026-12-15): the
model files and every script built from it were deleted; never re-download.
Quick way to see such a model is not doing what its name claims: feed one
fixed frame the silence mel and the speech mel, then measure the pixel
difference in the mouth band; if it is near zero the model is just reproducing
the input face.

Two genuine sync sources remain:

1. a generator that accepts the song as input (audio-conditioned generation), and
2. **picture time-warp onto the song's own word onsets** — the repo's sanctioned
   method: `references/time-warping-to-song.md`.

Anything else is approximation and must be labelled as such.
