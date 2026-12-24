/* wubu_audio_parse.h — internal WAV chunk walker + PCM decoding (C11).
 * Not part of the public API; used by wubu_audio_read/read_stereo. */
#ifndef WUBU_AUDIO_PARSE_H
#define WUBU_AUDIO_PARSE_H

#include <stddef.h>

/* Parse one WAV buffer into interleaved float32 (mono/stereo).
 * Returns channels (1/2) or 0 on failure. Sets *n_out (frames) and *sr_out. */
int wav_parse(const unsigned char *d, long dlen,
              float **out, int *n_out, int *sr_out);

#endif /* WUBU_AUDIO_PARSE_H */