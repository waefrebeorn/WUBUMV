/* wubu_audio_write.h — WAV write (C11). */
#ifndef WUBU_AUDIO_WRITE_H
#define WUBU_AUDIO_WRITE_H

#include "wubu_audioio.h"

int wubu_audio_write(const char *path, const float *data, int n, int sr, int stereo);

#endif /* WUBU_AUDIO_WRITE_H */