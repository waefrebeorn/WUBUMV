/* voice_selftest.c — c11_voice selftest (C11). 4 s synthetic: 2 s 220 Hz
 * sine, 1 s white noise (fixed-seed LCG), 1 s silence. Checks sine F0
 * within 1%, noise burst < 10% voiced, silence < 10% voiced. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#include "mir_const.h"
#include "mir_stft.h"
#include "voice_const.h"
#include "voice_util.h"
#include "voice_frame.h"
#include "voice_viterbi.h"
#include "voice_selftest.h"

int voice_selftest(double thr_v, double thr_c, double thr_h) {
    int n = 4 * SR;
    float *x = malloc(sizeof(float) * (size_t)n);
    if (!x) voice_die("oom");
    uint32_t seed = 12345;
    for (int i = 0; i < n; i++) {
        if (i < 2 * SR) {
            x[i] = 0.5f * (float)sin(2.0 * M_PI * 220.0 * i / SR);
        } else if (i < 3 * SR) {
            seed = seed * 1664525u + 1013904223u;
            x[i] = 0.5f * ((float)(seed >> 8) / 8388608.0f - 1.0f);
        } else {
            x[i] = 0.0f;
        }
    }
    int n_frames = 1 + n / VOICE_HOP;
    double *f0 = calloc((size_t)n_frames, sizeof(double));
    double *voicing = calloc((size_t)n_frames, sizeof(double));
    double *cpp = calloc((size_t)n_frames, sizeof(double));
    double *hnr = calloc((size_t)n_frames, sizeof(double));
    uint8_t *voiced = calloc((size_t)n_frames, 1);
    if (!f0 || !voicing || !cpp || !hnr || !voiced) voice_die("oom");
    double hann[FRAME_LEN];
    mir_hann_periodic(hann, FRAME_LEN);
    float fr[FRAME_LEN];
    double r[NFFT_AC], cumE[FRAME_LEN], cmndf[N_LAG];
    frame_t frm;
    cand_t cand;
    cand_t *cands = malloc(sizeof(cand_t) * (size_t)n_frames);
    if (!cands) voice_die("oom");
    vit_t vit;
    vit_init(&vit);
    for (int i = 0; i < n_frames; i++) {
        int c = i * VOICE_HOP;
        for (int j = 0; j < FRAME_LEN; j++) {
            int idx = c - FRAME_LEN / 2 + j;
            fr[j] = (idx >= 0 && idx < n) ? x[idx] : 0.0f;
        }
        frame_autocorr(fr, r, cumE);
        yin_frame(r, cumE, cmndf, &frm);
        cpp[i] = cpp_frame(fr, hann);
        hnr[i] = hnr_frame(r, cumE, frm.tau_int);
        voicing[i] = frm.voicing;
        pyin_candidates(&frm, &cand);
        cands[i] = cand;
    }
    double *cpp_s = malloc(sizeof(double) * (size_t)n_frames);
    if (!cpp_s) voice_die("oom");
    for (int i = 0; i < n_frames; i++) {
        int a = i - 2 < 0 ? 0 : i - 2;
        int b = i + 2 >= n_frames ? n_frames - 1 : i + 2;
        double s = 0.0;
        for (int k = a; k <= b; k++) s += cpp[k];
        cpp_s[i] = s / (b - a + 1);
    }
    uint16_t *bp = malloc(sizeof(uint16_t) * (size_t)n_frames * N_STATES);
    if (!bp) voice_die("oom");
    double vit_s = 0.0;
    int *states = vit_run(cands, n_frames, &vit, bp, &vit_s);
    int fails = 0;
    double sine_f0[512];
    int ns = 0;
    for (int i = 0; i < n_frames; i++) {
        double tt = (double)i * VOICE_HOP / SR;
        if (tt >= 0.2 && tt <= 1.8) {
            sine_f0[ns++] = states[i] < N_PITCH_BINS
                                ? FMIN * pow(2.0, (states[i] % N_PITCH_BINS) / 120.0)
                                : 0.0;
            (void)f0;
        }
    }
    for (int i = 0; i < ns; i++)
        for (int j = i + 1; j < ns; j++)
            if (sine_f0[j] < sine_f0[i]) {
                double tmp = sine_f0[i];
                sine_f0[i] = sine_f0[j];
                sine_f0[j] = tmp;
            }
    double med = ns > 0 ? sine_f0[ns / 2] : 0.0;
    double err = fabs(med - 220.0) / 220.0;
    printf("selftest: sine median f0 = %.2f Hz (err %.3f%%) %s\n", med, err * 100.0,
           err <= 0.01 ? "PASS" : "FAIL");
    if (err > 0.01) fails++;
    int n_noise = 0, v_noise = 0, n_sil = 0, v_sil = 0;
    for (int i = 0; i < n_frames; i++) {
        double tt = (double)i * VOICE_HOP / SR;
        int g = (voicing[i] >= thr_v && cpp_s[i] >= thr_c && hnr[i] >= thr_h);
        if (tt >= 2.1 && tt <= 2.9) { n_noise++; if (g) v_noise++; }
        if (tt >= 3.1 && tt <= 3.9) { n_sil++; if (g) v_sil++; }
        voiced[i] = (uint8_t)g;
    }
    double frac_noise = n_noise > 0 ? (double)v_noise / n_noise : 1.0;
    double frac_sil = n_sil > 0 ? (double)v_sil / n_sil : 1.0;
    printf("selftest: noise burst voiced fraction = %.3f %s\n", frac_noise,
           frac_noise < 0.10 ? "PASS" : "FAIL");
    printf("selftest: silence voiced fraction = %.3f %s\n", frac_sil,
           frac_sil < 0.10 ? "PASS" : "FAIL");
    if (frac_noise >= 0.10) fails++;
    if (frac_sil >= 0.10) fails++;
    free(x); free(f0); free(voicing); free(cpp); free(hnr); free(voiced);
    free(cpp_s); free(cands); free(bp); free(states);
    printf("selftest: %s\n", fails == 0 ? "ALL PASS" : "FAILURES PRESENT");
    return fails == 0 ? 0 : 1;
}