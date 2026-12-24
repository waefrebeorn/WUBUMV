/* superflux_odf.c — c11_superflux SuperFlux + complex ODFs (C11). Verbatim
 * logic from the monolith main. */
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "superflux_odf.h"
#include "superflux_util.h"

void superflux_odf(const double *mag, size_t nframes, int nbins,
                  int nfft, int hop, const MelBank *bank, double *out_sf)
{
    double *meldb = malloc((size_t)N_MELS * nframes * sizeof(double));
    if (!meldb) sf_die("oom");
    double dbmax = -1e30;
    for (int m = 0; m < N_MELS; m++) {
        const MelFilter *mf = &bank->f[m];
        for (size_t t = 0; t < nframes; t++) {
            double s = 0.0;
            for (int i = 0; i < mf->count; i++) {
                int b = mf->start + i;
                double p = mag[t * (size_t)nbins + b];
                s += mf->w[i] * p * p;
            }
            double db = 10.0 * log10(s > 1e-10 ? s : 1e-10);
            meldb[(size_t)m * nframes + t] = db;
            if (db > dbmax) dbmax = db;
        }
    }
    double dbfloor = dbmax - 80.0;
    for (size_t i = 0; i < (size_t)N_MELS * nframes; i++)
        if (meldb[i] < dbfloor) meldb[i] = dbfloor;
    double *sf = calloc(nframes, sizeof(double));
    if (!sf) sf_die("oom");
    const int shift = 1 + nfft / (2 * hop);
    for (size_t j = 0; j + 1 < nframes; j++) {
        double acc = 0.0;
        for (int m = 0; m < N_MELS; m++) {
            double cur = meldb[(size_t)m * nframes + (j + 1)];
            double c = meldb[(size_t)m * nframes + j];
            double l = (m > 0) ? meldb[(size_t)(m - 1) * nframes + j] : c;
            double r = (m < N_MELS - 1) ? meldb[(size_t)(m + 1) * nframes + j] : c;
            double ref = c;
            if (l > ref) ref = l;
            if (r > ref) ref = r;
            double d = cur - ref;
            if (d > 0) acc += d;
        }
        size_t idx = j + (size_t)shift;
        if (idx < nframes) sf[idx] = acc / N_MELS;
    }
    memcpy(out_sf, sf, nframes * sizeof(double));
    free(sf);
    free(meldb);
}

void complex_odf(const double *mag, const double *re, const double *im,
                 size_t nframes, int nbins, double *out_cd)
{
    double *cd = calloc(nframes, sizeof(double));
    if (!cd) sf_die("oom");
    for (size_t t = 2; t < nframes; t++) {
        double acc = 0.0;
        for (int b = 0; b < nbins; b++) {
            size_t i0 = (t - 2) * (size_t)nbins + b;
            size_t i1 = (t - 1) * (size_t)nbins + b;
            size_t i2 = t * (size_t)nbins + b;
            double m1 = mag[i1];
            if (mag[i2] <= m1) continue;
            double ph1 = atan2(im[i1], re[i1]);
            double ph0 = atan2(im[i0], re[i0]);
            double ph_hat = 2.0 * ph1 - ph0;
            double xr = m1 * cos(ph_hat), xi = m1 * sin(ph_hat);
            double dr = re[i2] - xr, di = im[i2] - xi;
            acc += hypot(dr, di);
        }
        cd[t] = acc;
    }
    memcpy(out_cd, cd, nframes * sizeof(double));
    free(cd);
}