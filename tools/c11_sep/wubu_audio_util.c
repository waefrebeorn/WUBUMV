/* wubu_audio_util.c — small audio util ops (C11).
 * wubu_audio_slice (trim/copy) + wubu_audio_mix_pan (stereo sum with pan).
 * Verbatim logic from the monolithic wubu_audioio.c. */
#include "wubu_audioio.h"
#include "wubu_audio_util.h"

int wubu_audio_slice(const float *in, int n, int start, int len, float *out) {
    if (!in || !out || start < 0) return 0;
    int copied = 0;
    for (int i = start; i < n && copied < len; i++) out[copied++] = in[i];
    return copied;
}

void wubu_audio_mix_pan(const float *src, int n, float gain, float pan,
                        float *l, float *r) {
    if (!src || !l || !r) return;
    if (pan < -1.0f) pan = -1.0f;
    if (pan > 1.0f) pan = 1.0f;
    float lg = (pan <= 0.0f) ? 1.0f : (1.0f - pan);
    float rg = (pan >= 0.0f) ? 1.0f : (1.0f + pan);
    for (int i = 0; i < n; i++) {
        l[i] += src[i] * gain * lg;
        r[i] += src[i] * gain * rg;
    }
}