/* tsm_stft.c — c11_tsm complex STFT/ISTFT (Spec) (C11). Reuses the shared
 * mir_fft/mir_ifft/mir_hann_periodic (bit-identical); Spec/framing/ISTFT-OLA
 * are c11_tsm-specific (phase vocoder). */
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <complex.h>

#include "mir_fft.h"
#include "mir_stft.h"
#include "tsm_util.h"
#include "tsm_stft.h"

/* STFT: librosa centre=True, zero pad, periodic Hann. n_frames = 1 + n//hop. */
Spec stft_c(const double *y, size_t n, int n_fft, int hop)
{
    int nbins = n_fft / 2 + 1;
    size_t nf = 1 + n / (size_t)hop;
    double complex *d = malloc(nf * (size_t)nbins * sizeof(double complex));
    if (!d) tsm_die("oom");
    double *win = malloc((size_t)n_fft * sizeof(double));
    double complex *buf = malloc((size_t)n_fft * sizeof(double complex));
    if (!win || !buf) tsm_die("oom");
    mir_hann_periodic(win, n_fft);
    for (size_t t = 0; t < nf; t++) {
        for (int i = 0; i < n_fft; i++) {
            long s = (long)t * hop - n_fft / 2 + i;
            double v = (s >= 0 && (size_t)s < n) ? y[s] : 0.0;
            buf[i] = v * win[i];
        }
        mir_fft(buf, n_fft);
        for (int b = 0; b < nbins; b++) d[t * (size_t)nbins + b] = buf[b];
    }
    free(win);
    free(buf);
    Spec sp = { d, nf, n_fft, hop };
    return sp;
}

double *istft_c(const Spec *sp, long length, size_t *out_len)
{
    int n_fft = sp->n_fft, hop = sp->hop, nbins = n_fft / 2 + 1;
    size_t nf_eff = sp->nframes;
    size_t out_n;
    if (length > 0) {
        size_t need = (size_t)((length + n_fft + hop - 1) / hop);
        if (need < nf_eff) nf_eff = need;
        out_n = (size_t)length;
    } else {
        out_n = (size_t)hop * (nf_eff - 1);
    }
    size_t buf_n = (size_t)n_fft + (size_t)hop * (nf_eff - 1);
    double *buf = calloc(buf_n, sizeof(double));
    double *wsum = calloc(buf_n, sizeof(double));
    double *win = malloc((size_t)n_fft * sizeof(double));
    double complex *frame = malloc((size_t)n_fft * sizeof(double complex));
    if (!buf || !wsum || !win || !frame) tsm_die("oom");
    mir_hann_periodic(win, n_fft);
    for (size_t t = 0; t < nf_eff; t++) {
        const double complex *col = sp->d + t * (size_t)nbins;
        for (int b = 0; b < nbins; b++) frame[b] = col[b];
        for (int b = 1; b < nbins - 1; b++) frame[n_fft - b] = conj(col[b]);
        mir_ifft(frame, n_fft);
        size_t base = t * (size_t)hop;
        for (int i = 0; i < n_fft; i++) {
            buf[base + i] += creal(frame[i]) * win[i];
            wsum[base + i] += win[i] * win[i];
        }
    }
    double *y = calloc(out_n ? out_n : 1, sizeof(double));
    if (!y) tsm_die("oom");
    for (size_t i = 0; i < out_n; i++) {
        size_t s = (size_t)(n_fft / 2) + i;
        if (s < buf_n && wsum[s] > 0.0) y[i] = buf[s] / wsum[s];
    }
    free(buf);
    free(wsum);
    free(win);
    free(frame);
    *out_len = out_n;
    return y;
}