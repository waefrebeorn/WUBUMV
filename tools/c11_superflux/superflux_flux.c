/* superflux_flux.c — c11_superflux ODF primitives (C11). Verbatim logic from
 * the monolith (onset_flux = c11_mir onset_flux verbatim; harm_flux/f0gated_flux
 * extracted from main). */
#include <stdlib.h>
#include <math.h>
#include <stdbool.h>

#include "superflux_flux.h"
#include "superflux_util.h"

double *onset_flux(const double *mag, size_t nframes, int nbins)
{
    double *flux = calloc(nframes, sizeof(double));
    if (!flux) sf_die("oom");
    double *prev_mag = calloc((size_t)nbins, sizeof(double));
    if (!prev_mag) sf_die("oom");
    for (size_t fi = 0; fi < nframes; fi++) {
        double f = 0.0;
        for (int b = 0; b < nbins; b++) {
            double m = mag[fi * (size_t)nbins + b];
            double d = m - prev_mag[b];
            if (d > 0) f += d;
            prev_mag[b] = m;
        }
        flux[fi] = f;
    }
    free(prev_mag);
    double mx = 0.0;
    for (size_t i = 0; i < nframes; i++) if (flux[i] > mx) mx = flux[i];
    if (mx > 0) for (size_t i = 0; i < nframes; i++) flux[i] /= mx;
    return flux;
}

double *harm_flux(const double *harm, size_t nframes_harm, int nbins, size_t nframes_out)
{
    double *hf = calloc(nframes_out, sizeof(double));
    if (!hf) sf_die("oom");
    size_t n = nframes_harm < nframes_out ? nframes_harm : nframes_out;
    for (size_t t = 1; t < n; t++) {
        double acc = 0.0;
        for (int b = 0; b < nbins; b++) {
            double d = harm[t * (size_t)nbins + b] - harm[(t - 1) * (size_t)nbins + b];
            if (d > 0) acc += d;
        }
        hf[t] = acc;
    }
    return hf;
}

double *f0gated_flux(const double *Smag, size_t Snf, int S_BINS,
                     const double *f0, const int *voiced, size_t nf0,
                     double bin_hz, double sr, int S_HOP)
{
    double *gf = calloc(Snf, sizeof(double));
    if (!gf) sf_die("oom");
    for (size_t t = 1; t < Snf; t++) {
        double tsec = (double)t * S_HOP / sr;
        long fi = lround(tsec / 0.01);
        if (fi < 0) fi = 0;
        if ((size_t)fi >= nf0) fi = (long)nf0 - 1;
        if (!voiced[fi] || f0[fi] <= 0.0) continue;
        double f0v = f0[fi];
        double acc = 0.0;
        for (int b = 0; b < S_BINS; b++) {
            double fb = b * bin_hz;
            if (fb < f0v * 0.9) continue;
            bool keep = false;
            for (int k = 1; k <= 64; k++) {
                double h = k * f0v;
                if (h > 7900.0) break;
                if (fabs(fb - h) <= bin_hz) { keep = true; break; }
            }
            if (!keep) continue;
            double d = Smag[t * (size_t)S_BINS + b] - Smag[(t - 1) * (size_t)S_BINS + b];
            if (d > 0) acc += d;
        }
        gf[t] = acc;
    }
    return gf;
}