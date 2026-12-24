/* mir_onset.c — spectral-flux onset envelope + band energy/flux (C11). */
#include <math.h>
#include <string.h>
#include <stdlib.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_stft.h"
#include "mir_onset.h"

double *mir_onset_flux(const MirMag *mg)
{
    size_t nframes = mir_mag_frames(mg);
    const double *m = mir_mag_data(mg);
    double *flux = calloc(nframes, sizeof(double));
    if (!flux) mir_die("oom");
    double prev_mag[NBINS];
    memset(prev_mag, 0, sizeof prev_mag);
    for (size_t fi = 0; fi < nframes; fi++) {
        double f = 0.0;
        for (int b = 0; b < NBINS; b++) {
            double v = m[fi * NBINS + b];
            double d = v - prev_mag[b];
            if (d > 0) f += d;
            prev_mag[b] = v;
        }
        flux[fi] = f;
    }
    double mx = 0.0;
    for (size_t i = 0; i < nframes; i++) if (flux[i] > mx) mx = flux[i];
    if (mx > 0) for (size_t i = 0; i < nframes; i++) flux[i] /= mx;
    return flux;
}

double *mir_band_flux(const MirMag *mg, double sr, double fmin, double fmax)
{
    size_t nframes = mir_mag_frames(mg);
    const double *m = mir_mag_data(mg);
    double *flux = calloc(nframes, sizeof(double));
    if (!flux) mir_die("oom");
    int bin_lo = (int)ceil(fmin / sr * FRAME);
    int bin_hi = (int)floor(fmax / sr * FRAME);
    if (bin_lo < 0) bin_lo = 0;
    if (bin_hi >= NBINS) bin_hi = NBINS - 1;
    double prev_mag[NBINS];
    memset(prev_mag, 0, sizeof prev_mag);
    for (size_t fi = 0; fi < nframes; fi++) {
        double f = 0.0;
        for (int b = bin_lo; b <= bin_hi; b++) {
            double v = m[fi * NBINS + b];
            double d = v - prev_mag[b];
            if (d > 0) f += d;
            prev_mag[b] = v;
        }
        flux[fi] = f;
    }
    double mx = 0.0;
    for (size_t i = 0; i < nframes; i++) if (flux[i] > mx) mx = flux[i];
    if (mx > 0) for (size_t i = 0; i < nframes; i++) flux[i] /= mx;
    return flux;
}

double *mir_band_energy(const MirMag *mg, double sr, double fmin, double fmax)
{
    size_t nframes = mir_mag_frames(mg);
    const double *m = mir_mag_data(mg);
    double *en = calloc(nframes, sizeof(double));
    if (!en) mir_die("oom");
    int bin_lo = (int)ceil(fmin / sr * FRAME);
    int bin_hi = (int)floor(fmax / sr * FRAME);
    if (bin_lo < 0) bin_lo = 0;
    if (bin_hi >= NBINS) bin_hi = NBINS - 1;
    for (size_t fi = 0; fi < nframes; fi++) {
        double s = 0.0;
        for (int b = bin_lo; b <= bin_hi; b++) {
            double v = m[fi * NBINS + b];
            s += v * v;
        }
        en[fi] = s;
    }
    double mx = 0.0;
    for (size_t i = 0; i < nframes; i++) if (en[i] > mx) mx = en[i];
    if (mx > 0) for (size_t i = 0; i < nframes; i++) en[i] /= mx;
    return en;
}