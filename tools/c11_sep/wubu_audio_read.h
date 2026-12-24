/* wubu_audio_read.h — WAV read paths (C11). */
#ifndef WUBU_AUDIO_READ_H
#define WUBU_AUDIO_READ_H

#include "wubu_audioio.h"

WuBuAudio *wubu_audio_read(const char *path);
void wubu_audio_free(WuBuAudio *a);
WuBuAudio *wubu_audio_read_stereo(const char *path);

#endif /* WUBU_AUDIO_READ_H */