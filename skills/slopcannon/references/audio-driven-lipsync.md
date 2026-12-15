# Audio-driven lipsync (the only real sync)

A generated i2v take's mouth articulates the model's own audio, not the song. Cutting or retiming those takes cannot produce word-level lipsync; at best the mouth is open while a word sounds.

**DO NOT SHIP A MASKED MOUTH.** A Wav2Lip-class mouth replacement is rejected on sight however well it measures — the verdict was "whatever lip sync tool you were using to mask a mouth over it's completely rejected". The sanctioned sync path is the repo's own time warp: retime the take's own performance onto the song's word onsets (`references/time-warping-to-song.md`). This file is kept for the day a generator accepts audio as input, for diagnosing why unretimed takes never sync, and as a research tool — never as a delivery method.

Two genuine sync sources remain: a generator that accepts the song as input (Ref2VA / black-frame carry method), or picture time-warp. Anything else is approximation and must be labelled as such.

## Wav2Lip ONNX on CPU

Model `wav2lip_gan.onnx` from HF repo `bluefoxcreation/Wav2lip-Onnx` (~139 MB, direct download). Runtime onnxruntime CPU, deps librosa + soundfile.

- `vid` rank 4, 6 channels: concat([masked_face, ref_face]) at 96x96, /255, with `face[96//2:] = 0` as the mask.
- `mel` rank 4 `(1,1,80,16)`; a rank-3 mel raises `Invalid rank for input: mel Got: 3 Expected: 4` (reshape, model is fine).
- Output `(1,3,96,96)` in 0..1.

Mel from the vocal stem: librosa sr=16000, n_fft=800, hop_length=200, win_length=800, n_mels=80, log, scale to [-1,1]. Frame index = `song_start*80 + i*(80/fps)`; 80 mel frames per second, 16-frame window.

Per frame: YuNet face box, 96x96 crop, run, resize back, paste only the lower half (`blend[bh//2:] = gen[bh//2:]`) to keep eyes and identity. Frames go through an ffmpeg rawvideo pipe with the source as second input for audio. ~10-15 s per 5 s clip at 24 fps.

A line near the stem's end produces an empty mel window and numpy raises `can't extend empty axis 1
using modes other than 'constant' or 'empty'` — the final lyric line typically starts past the
padded region. Clamp before padding: if the slice has zero columns take the last `MEL_STEP` columns,
then pad with `mode="edge"`. Swallowing this leaves the last line with no synced clip and the tail
falls back to filler, which reads as the video ending early.

## Coverage: the mouth no longer belongs to the take

Because the mouth is regenerated, any likeness-approved performance take can carry any lyric line. Build one synced clip per line (`sync_Lnn.mp4`, mel offset = that line's start) and place it at that line's start with `src_in = 0`. All 65 lines covered in ~15 min of CPU. Cost: line-length shots (median ~1.9 s), tighter than the pacing law; state the trade.

Build the base pool as an explicit WHITELIST of motion prefixes (`mv37_sing_*`, `mv37_act2_*`, `mv37_vid_*`) plus a name ban for off-model takes (`blue`, `present`, `convertible`, `fries`, `mcd`, `letterman`, scene ids of present-day shots). A prefix blacklist leaks `still_*` and `phrase_*` plates into the pool — they pass every other filter, then produce both freeze events and a cut that looks like a slideshow with a moving mouth, and one leaked present-day take puts a stranger in a costume film. Rebuild the affected synced clips after fixing the pool; a synced clip carries its source's wardrobe and identity.

## Non-vocal spans carry no singing mouth

A per-line synced cut still has instrumental gaps (intro, breaks, outro). Filling them with
performance takes is the same defect one level up: lips move while nothing sounds, and the user reads
the opening as garbage. Restrict the gap pool to non-singing material — establishing exteriors,
working/action beats (brow-wipe, pickaxe, tired), hands, objects, dust — and let the first synced
line start exactly at its line time. Intro anatomy that reads: exterior → action beat → first sung
line. Keep the gap pool as an explicit list of names, not "any take", because every performance take
in the bank is a mouth moving.

A face-crop dark-interior meter is unreliable on punch-in frames (the same clip scored 52% then 44% when crops changed). Do not gate on it. Instead pull 12 consecutive frames at 6 fps inside one sung line: the mouth must change shape frame to frame while the karaoke highlight walks the same words.

## Stills are not motion

`freezedetect=n=0.003:d=0.4` counts stills as freezes: 97 events on a plate-built cut, 0 on the same plan from moving takes. Framing variety comes from crop variants of video takes (`var_<take>_<scale>`, 1.0/1.18/1.42/1.62/1.86), which also satisfy one-take-per-shot checkers.

## Per-word matching

Index each take's ASR words, then for every SONG word pick the take that says it at a known time and cut to that word's window; merge adjacent words from one take into runs and prefer the running take for continuity. With ~9 castable takes this gives ~127 fragments at median ~1.0 s, which is unwatchable: word-level matching needs a large take bank. With a small bank, use it for in-point choice inside a line-level cut.
