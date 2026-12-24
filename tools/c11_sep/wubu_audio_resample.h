/* wubu_audio_resample.h — resamplers (C11). */
#ifndef WUBU_AUDIO_RESAMPLE_H
#define WUBU_AUDIO_RESAMPLE_H

#include "wubu_audioio.h"

int wubu_audio_resample(const float *in, int n, int in_sr, int out_sr, float *out);
int wubu_audio_resample_sinc(const float *in, int n, int in_sr, int out_sr,
                            float *out);

#endif /* WUBU_AUDIO_RESAMPLE_H */