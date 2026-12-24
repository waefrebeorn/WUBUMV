/* voice_wav.h — mono float view over the shared mir_wav int16 reader (C11).
 * c11_voice needs float mono; mir_wav provides int16 mono/stereo (downmixed). */
#ifndef VOICE_WAV_H
#define VOICE_WAV_H

#include <stdint.h>
#include <stddef.h>

typedef struct MirWav MirWav;

MirWav *mir_wav_read(const char *path);
void mir_wav_free(MirWav *w);
size_t mir_wav_n(const MirWav *w);
int mir_wav_sr(const MirWav *w);
const int16_t *mir_wav_pcm(const MirWav *w);

#endif /* VOICE_WAV_H */