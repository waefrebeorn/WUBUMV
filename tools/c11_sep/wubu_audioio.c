/* wubu_audioio.c — robust WAV read/write + resample (C11, thin facade).
 *
 * The foundation module of the WuBuDesk audio production suite. Logic lives in
 * wubu_audio_parse.c (chunk walk + PCM decode), wubu_audio_read.c (read paths),
 * wubu_audio_write.c (PCM16 write), wubu_audio_resample.c (linear + Kaiser-sinc),
 * and wubu_audio_util.c (slice/mix_pan). This file only notes the split; the
 * public API is in wubu_audioio.h. The original monolithic file is kept as
 * wubu_audioio_mono.c for parity. */
/* All functionality lives in the sibling modules; see those for behavior. */