/* test_audioio.c — parity harness for wubu_audioio (C11).
 * Exercises the full API on an input wav and writes outputs + a checksum.
 * Mono build (wubu_audioio_mono.c) vs split build (modules) must be
 * byte-identical on every output. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "wubu_audioio.h"

static double checksum(const float *d, int n) {
    double s = 0;
    for (int i = 0; i < n; i++) s += (double)d[i];
    return s;
}

int main(int argc, char **argv) {
    setbuf(stdout, NULL);
    const char *in = argc > 1 ? argv[1] : "track03_16k.wav";
    const char *tag = argc > 2 ? argv[2] : "out";

    /* mono read + roundtrip write */
    WuBuAudio *m = wubu_audio_read(in);
    if (!m) { fprintf(stderr, "read mono failed\n"); return 1; }
    char p[512];
    snprintf(p, sizeof p, "%s_rt_mono.wav", tag);
    wubu_audio_write(p, m->data, m->n, m->sr, 0);
    printf("mono n=%d sr=%d checksum=%.6f\n", m->n, m->sr, checksum(m->data, m->n));
    wubu_audio_free(m);

    /* stereo read (mono dup) + write stereo */
    WuBuAudio *s = wubu_audio_read_stereo(in);
    if (!s) { fprintf(stderr, "read stereo failed\n"); return 1; }
    snprintf(p, sizeof p, "%s_stereo.wav", tag);
    wubu_audio_write(p, s->data, s->n, s->sr, 1);
    printf("stereo n=%d sr=%d checksum=%.6f\n", s->n, s->sr, checksum(s->data, s->n * 2));
    wubu_audio_free(s);

    /* linear resample 16k -> 44100 */
    int n44 = (int)((double)m->n * 44100.0 / m->sr);
    float *lin = (float *)malloc((size_t)n44 * sizeof(float));
    int rl = wubu_audio_resample(m->data, m->n, m->sr, 44100, lin);
    snprintf(p, sizeof p, "%s_linear.wav", tag);
    wubu_audio_write(p, lin, rl, 44100, 0);
    printf("linear n=%d checksum=%.6f\n", rl, checksum(lin, rl));
    free(lin);

    /* Kaiser-sinc resample 16k -> 44100 */
    float *sc = (float *)malloc((size_t)n44 * sizeof(float));
    int rs = wubu_audio_resample_sinc(m->data, m->n, m->sr, 44100, sc);
    snprintf(p, sizeof p, "%s_sinc.wav", tag);
    wubu_audio_write(p, sc, rs, 44100, 0);
    printf("sinc n=%d checksum=%.6f\n", rs, checksum(sc, rs));
    free(sc);

    /* slice [1000, 4000) and mix_pan into stereo L/R */
    float *sl = (float *)malloc(4000 * sizeof(float));
    int ns = wubu_audio_slice(m->data, m->n, 1000, 4000, sl);
    snprintf(p, sizeof p, "%s_slice.wav", tag);
    wubu_audio_write(p, sl, ns, m->sr, 0);
    printf("slice n=%d checksum=%.6f\n", ns, checksum(sl, ns));
    free(sl);

    float *L = (float *)calloc(m->n, sizeof(float));
    float *R = (float *)calloc(m->n, sizeof(float));
    wubu_audio_mix_pan(m->data, m->n, 0.5f, 0.25f, L, R);
    float *st = (float *)malloc((size_t)m->n * 2 * sizeof(float));
    for (int i = 0; i < m->n; i++) { st[i * 2] = L[i]; st[i * 2 + 1] = R[i]; }
    snprintf(p, sizeof p, "%s_mix.wav", tag);
    wubu_audio_write(p, st, m->n, m->sr, 1);
    printf("mix L+R checksum=%.6f\n", checksum(L, m->n) + checksum(R, m->n));
    free(L); free(R); free(st);

    printf("AUDIOIO DONE\n");
    return 0;
}