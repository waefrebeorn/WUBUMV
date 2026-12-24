/* wubu_audio_read.c — WAV read paths (C11).
 * wubu_audio_read (mono, first channel), wubu_audio_read_stereo (interleaved,
 * mono duplicated), wubu_audio_free. Verbatim logic from the monolithic
 * wubu_audioio.c. */
#include <stdio.h>
#include <stdlib.h>

#include "wubu_audioio.h"
#include "wubu_audio_parse.h"

WuBuAudio *wubu_audio_read(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long fsize = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (fsize < 12) { fclose(f); return NULL; }
    unsigned char *d = (unsigned char *)malloc((size_t)fsize);
    if (!d) { fclose(f); return NULL; }
    if (fread(d, 1, (size_t)fsize, f) != (size_t)fsize) { free(d); fclose(f); return NULL; }
    fclose(f);

    float *buf = NULL;
    int n = 0, sr = 0;
    int ch = wav_parse(d, fsize, &buf, &n, &sr);
    free(d);
    if (ch <= 0 || !buf) return NULL;
    WuBuAudio *a = (WuBuAudio *)calloc(1, sizeof(WuBuAudio));
    if (!a) { free(buf); return NULL; }
    a->n = n;
    a->sr = sr;
    a->data = buf; /* interleaved ch */
    if (ch == 2) {
        /* take left channel */
        float *mono = (float *)malloc((size_t)n * sizeof(float));
        if (!mono) { free(buf); free(a); return NULL; }
        for (int i = 0; i < n; i++) mono[i] = buf[i * 2];
        free(buf);
        a->data = mono;
    }
    return a;
}

void wubu_audio_free(WuBuAudio *a) {
    if (!a) return;
    free(a->data);
    free(a);
}

WuBuAudio *wubu_audio_read_stereo(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long fsize = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (fsize < 12) { fclose(f); return NULL; }
    unsigned char *d = (unsigned char *)malloc((size_t)fsize);
    if (!d) { fclose(f); return NULL; }
    if (fread(d, 1, (size_t)fsize, f) != (size_t)fsize) { free(d); fclose(f); return NULL; }
    fclose(f);

    float *buf = NULL;
    int n = 0, sr = 0;
    int ch = wav_parse(d, fsize, &buf, &n, &sr);
    free(d);
    if (ch <= 0 || !buf) return NULL;
    WuBuAudio *a = (WuBuAudio *)calloc(1, sizeof(WuBuAudio));
    if (!a) { free(buf); return NULL; }
    a->n = n;
    a->sr = sr;
    if (ch == 1) {
        float *st = (float *)malloc((size_t)n * 2 * sizeof(float));
        if (!st) { free(buf); free(a); return NULL; }
        for (int i = 0; i < n; i++) { st[i * 2] = buf[i]; st[i * 2 + 1] = buf[i]; }
        free(buf);
        a->data = st;
    } else {
        a->data = buf;
    }
    return a;
}