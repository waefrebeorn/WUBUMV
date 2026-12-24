/* mir_wav.h — 16-bit PCM WAV reader (mono/stereo downmixed), opaque handle (C11). */
#ifndef MIR_WAV_H
#define MIR_WAV_H

#include <stddef.h>
#include <stdint.h>

typedef struct MirWav MirWav;

/* Read a 16-bit PCM wav (mono or stereo -> downmixed mono). Returns NULL on
 * failure? No: aborts via mir_die. Caller frees with mir_wav_free. */
MirWav *mir_wav_read(const char *path);
void mir_wav_free(MirWav *w);

size_t mir_wav_n(const MirWav *w);          /* frames (samples, mono) */
int mir_wav_sr(const MirWav *w);            /* sample rate */
const int16_t *mir_wav_pcm(const MirWav *w); /* interleaved/downmixed mono pcm */

#endif /* MIR_WAV_H */