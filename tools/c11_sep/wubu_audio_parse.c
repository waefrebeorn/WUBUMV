/* wubu_audio_parse.c — internal WAV chunk walker + PCM decoding (C11).
 * Handles PCM 16/24/32-int, IEEE float 32 (format 3), and extensible
 * (0xFFFE) with chunk walking. Verbatim logic from the monolithic
 * wubu_audioio.c (wav_parse, was static). */
#include <stdlib.h>
#include <string.h>

#include "wubu_audio_parse.h"

int wav_parse(const unsigned char *d, long dlen,
              float **out, int *n_out, int *sr_out) {
    if (dlen < 12 || memcmp(d, "RIFF", 4) != 0 || memcmp(d + 8, "WAVE", 4) != 0)
        return 0;
    long pos = 12;
    int fmt_tag = 0, ch = 0, sr = 0, bits = 0, data_off = -1, data_len = 0;
    while (pos + 8 <= dlen) {
        unsigned int sz = (unsigned int)(d[pos + 4] | (d[pos + 5] << 8) |
                                         (d[pos + 6] << 16) | (d[pos + 7] << 24));
        if (memcmp(d + pos, "fmt ", 4) == 0 && sz >= 16) {
            fmt_tag = d[pos + 8] | (d[pos + 9] << 8);
            ch = d[pos + 10] | (d[pos + 11] << 8);
            sr = (int)((unsigned int)(d[pos + 12] | (d[pos + 13] << 8) |
                                      (d[pos + 14] << 16) | (d[pos + 15] << 24)));
            bits = d[pos + 22] | (d[pos + 23] << 8);
        } else if (memcmp(d + pos, "data", 4) == 0) {
            data_off = (int)(pos + 8);
            data_len = (int)sz;
        }
        pos += 8 + sz + (sz & 1);
    }
    if (data_off < 0 || ch < 1 || ch > 2 || sr <= 0) return 0;
    if (fmt_tag == 0xFFFE) fmt_tag = 3; /* assume float; bits check below */

    long nf = data_len / (ch * (bits / 8));
    if (nf <= 0) return 0;
    float *buf = (float *)malloc((size_t)nf * ch * sizeof(float));
    if (!buf) return 0;

    if (fmt_tag == 3 && bits == 32) {
        for (long i = 0; i < nf * ch; i++) {
            const unsigned char *p = d + data_off + (size_t)i * 4;
            unsigned int u = (unsigned int)(p[0] | (p[1] << 8) | (p[2] << 16) | ((unsigned int)p[3] << 24));
            float f;
            memcpy(&f, &u, 4);
            buf[i] = f;
        }
    } else if (bits == 16) {
        for (long i = 0; i < nf * ch; i++) {
            const unsigned char *p = d + data_off + (size_t)i * 2;
            short s = (short)(p[0] | (p[1] << 8));
            buf[i] = (float)s / 32768.0f;
        }
    } else if (bits == 24) {
        for (long i = 0; i < nf * ch; i++) {
            const unsigned char *p = d + data_off + (size_t)i * 3;
            int v = p[0] | (p[1] << 8) | (p[2] << 16);
            if (v & 0x800000) v |= ~0xFFFFFF;
            buf[i] = (float)v / 8388608.0f;
        }
    } else if (bits == 32 && fmt_tag == 1) {
        for (long i = 0; i < nf * ch; i++) {
            const unsigned char *p = d + data_off + (size_t)i * 4;
            int v = (int)((unsigned int)(p[0] | (p[1] << 8) | (p[2] << 16) | ((unsigned int)p[3] << 24)));
            buf[i] = (float)v / 2147483648.0f;
        }
    } else {
        free(buf);
        return 0;
    }
    *out = buf;
    *n_out = (int)nf;
    *sr_out = sr;
    return ch;
}