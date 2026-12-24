/* wubu_audio_util.h — small audio util ops (C11). */
#ifndef WUBU_AUDIO_UTIL_H
#define WUBU_AUDIO_UTIL_H

#include "wubu_audioio.h"

int wubu_audio_slice(const float *in, int n, int start, int len, float *out);
void wubu_audio_mix_pan(const float *src, int n, float gain, float pan,
                       float *l, float *r);

#endif /* WUBU_AUDIO_UTIL_H */