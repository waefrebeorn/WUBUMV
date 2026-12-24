/* hpst_masks.c — HPSS soft masks + band envelope helpers (C11). */
#include <stdlib.h>
#include <string.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_stft.h"
#include "hpst_const.h"
#include "hpst_median.h"
#include "hpst_masks.h"

void hpst_masks(const MirMag *mg, double *harm, double *perc)
{
    size_t nframes = mir_mag_frames(mg);
    const double *m = mir_mag_data(mg);
    double *H = malloc(nframes * NBINS * sizeof(double));
    double *P = malloc(nframes * NBINS * sizeof(double));
    if (!H || !P) mir_die("oom");
    /* time median: per bin, slide over frames */
    double *col_in = malloc(nframes * sizeof(double));
    double *col_out = malloc(nframes * sizeof(double));
    if (!col_in || !col_out) mir_die("oom");
    for (int b = 0; b < NBINS; b++) {
        for (size_t t = 0; t < nframes; t++) col_in[t] = m[t * NBINS + b];
        hpst_sliding_median(col_in, nframes, KT, col_out);
        for (size_t t = 0; t < nframes; t++) H[t * NBINS + b] = col_out[t];
    }
    free(col_in);
    free(col_out);
    /* frequency median: per frame, slide over bins */
    double *row_out = malloc(NBINS * sizeof(double));
    if (!row_out) mir_die("oom");
    for (size_t t = 0; t < nframes; t++) {
        hpst_sliding_median(m + t * NBINS, NBINS, KF, row_out);
        memcpy(P + t * NBINS, row_out, NBINS * sizeof(double));
    }
    free(row_out);
    /* soft masks, margin 1.0; 0/0 -> both masks 0 (no energy there) */
    size_t n = nframes * NBINS;
    for (size_t i = 0; i < n; i++) {
        double h2 = H[i] * H[i], p2 = P[i] * P[i], d = h2 + p2;
        double mh = (d > 0.0) ? h2 / d : 0.0;
        double mp = (d > 0.0) ? p2 / d : 0.0;
        harm[i] = m[i] * mh;
        perc[i] = m[i] * mp;
    }
    free(H);
    free(P);
}

double *hpst_band_power(const double *harm, size_t nframes, int b_lo, int b_hi)
{
    double *env = malloc(nframes * sizeof(double));
    if (!env) mir_die("oom");
    for (size_t t = 0; t < nframes; t++) {
        double s = 0.0;
        const double *row = harm + t * NBINS;
        for (int b = b_lo; b <= b_hi; b++) s += row[b] * row[b];
        env[t] = s;
    }
    return env;
}

double hpst_percentile99(const double *v, size_t n)
{
    double *c = malloc(n * sizeof(double));
    if (!c) mir_die("oom");
    memcpy(c, v, n * sizeof(double));
    qsort(c, n, sizeof(double), mir_cmp_double);
    double p = c[(size_t)(0.99 * (n - 1))];
    free(c);
    return p;
}