/* tsm_hssp.c — c11_tsm HPSS binary masks (C11). Uses tsm_stft (stft_c/istft_c)
 * and tsm_median (sliding_median_nearest). */
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "tsm_const.h"
#include "tsm_util.h"
#include "tsm_stft.h"
#include "tsm_median.h"
#include "tsm_hssp.h"

void hpss_binary(const double *y, size_t n, double **yh_out, double **yp_out)
{
    Spec sp = stft_c(y, n, HPSS_N, HPSS_HOP);
    int nbins = HPSS_N / 2 + 1;
    size_t nf = sp.nframes;
    double *Y = malloc(nf * (size_t)nbins * sizeof(double));
    double *Yh = malloc(nf * (size_t)nbins * sizeof(double));
    double *Yp = malloc(nf * (size_t)nbins * sizeof(double));
    if (!Y || !Yh || !Yp) tsm_die("oom");
    for (size_t i = 0; i < nf * (size_t)nbins; i++) Y[i] = cabs(sp.d[i]);
    double *col_in = malloc(nf * sizeof(double));
    double *col_out = malloc(nf * sizeof(double));
    if (!col_in || !col_out) tsm_die("oom");
    for (int b = 0; b < nbins; b++) {
        for (size_t t = 0; t < nf; t++) col_in[t] = Y[t * (size_t)nbins + b];
        sliding_median_nearest(col_in, nf, 2 * HPSS_ELL + 1, col_out);
        for (size_t t = 0; t < nf; t++) Yh[t * (size_t)nbins + b] = col_out[t];
    }
    free(col_in);
    free(col_out);
    double *row_out = malloc((size_t)nbins * sizeof(double));
    if (!row_out) tsm_die("oom");
    for (size_t t = 0; t < nf; t++) {
        sliding_median_nearest(Y + t * (size_t)nbins, (size_t)nbins, 2 * HPSS_ELL + 1, row_out);
        memcpy(Yp + t * (size_t)nbins, row_out, (size_t)nbins * sizeof(double));
    }
    free(row_out);
    Spec sh = { malloc(nf * (size_t)nbins * sizeof(double complex)), nf, HPSS_N, HPSS_HOP };
    Spec spt = { malloc(nf * (size_t)nbins * sizeof(double complex)), nf, HPSS_N, HPSS_HOP };
    if (!sh.d || !spt.d) tsm_die("oom");
    for (size_t i = 0; i < nf * (size_t)nbins; i++) {
        double complex v = sp.d[i];
        sh.d[i] = (Yh[i] >= Yp[i]) ? v : 0.0;
        spt.d[i] = (Yh[i] >= Yp[i]) ? 0.0 : v;
    }
    size_t lh, lp;
    *yh_out = istft_c(&sh, (long)n, &lh);
    *yp_out = istft_c(&spt, (long)n, &lp);
    free(sp.d);
    free(sh.d);
    free(spt.d);
    free(Y);
    free(Yh);
    free(Yp);
}