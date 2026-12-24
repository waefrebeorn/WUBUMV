/* sep_io.c — input loading + mixture construction (C11).
 * Verbatim logic from the monolithic sep_main.c (read stereo, de-interleave,
 * peak-normalize, build padded mixture + OLA accumulators). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#include "sep_io.h"
#include "wubu_audioio.h"
#include "sep_const.h"

int sep_io_load(const char *in_wav, SepMix *m) {
    WuBuAudio *a = wubu_audio_read_stereo(in_wav);
    if (!a) { fprintf(stderr, "cannot read %s\n", in_wav); return -1; }
    if (a->sr != 44100) { fprintf(stderr, "expected 44100 Hz, got %d\n", a->sr); wubu_audio_free(a); return -1; }
    const int T = a->n;
    const int sr = a->sr;   /* capture before free (avoid use-after-free) */
    /* De-interleave; peak-normalize (keep the original for instrumental). */
    float *mixL = (float *)malloc((size_t)T * sizeof(float));
    float *mixR = (float *)malloc((size_t)T * sizeof(float));
    if (!mixL || !mixR) { free(mixL); free(mixR); wubu_audio_free(a); return -1; }
    double peak = 0;
    for (int t = 0; t < T; t++) {
        mixL[t] = a->data[2 * (size_t)t];
        mixR[t] = a->data[2 * (size_t)t + 1];
        double ap = fabs((double)mixL[t]); if (ap > peak) peak = ap;
        ap = fabs((double)mixR[t]); if (ap > peak) peak = ap;
    }
    wubu_audio_free(a);
    const float inv_peak = peak > 0 ? (float)(1.0 / peak) : 1.0f;

    /* Mixture: [zeros TRIM, mix/peak, zeros pad]; pad = GEN+TRIM - T%GEN. */
    const int pad = GEN_SIZE + TRIM - (T % GEN_SIZE);
    const int Tmix = TRIM + T + pad;
    const int step = (int)((1.0 - OVERLAP_Q) * CHUNK_SIZE);   /* 195840 */
    const int n_chunks = (Tmix + step - 1) / step;

    float *mixLn = (float *)calloc((size_t)Tmix, sizeof(float));
    float *mixRn = (float *)calloc((size_t)Tmix, sizeof(float));
    float *resL = (float *)calloc((size_t)Tmix, sizeof(float));
    float *resR = (float *)calloc((size_t)Tmix, sizeof(float));
    float *divL = (float *)calloc((size_t)Tmix, sizeof(float));
    float *divR = (float *)calloc((size_t)Tmix, sizeof(float));
    if (!mixLn || !mixRn || !resL || !resR || !divL || !divR) {
        free(mixL); free(mixR); free(mixLn); free(mixRn); free(resL); free(resR); free(divL); free(divR);
        return -1;
    }
    for (int t = 0; t < T; t++) {
        mixLn[TRIM + t] = mixL[t] * inv_peak;
        mixRn[TRIM + t] = mixR[t] * inv_peak;
    }
    m->T = T; m->sr = sr; m->peak = (float)peak;
    m->Tmix = Tmix; m->step = step; m->n_chunks = n_chunks;
    m->mixL = mixL; m->mixR = mixR;
    m->mixLn = mixLn; m->mixRn = mixRn;
    m->resL = resL; m->resR = resR;
    m->divL = divL; m->divR = divR;
    return 0;
}

void sep_io_free(SepMix *m) {
    if (!m) return;
    free(m->mixL); free(m->mixR);
    free(m->mixLn); free(m->mixRn);
    free(m->resL); free(m->resR);
    free(m->divL); free(m->divR);
}