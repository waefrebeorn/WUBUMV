/* tsm_pv.c — c11_tsm phase vocoder stretch (C11). Uses tsm_stft (stft_c/
 * istft_c); pv_stretch_spec is librosa 1.0.0 phase_vocoder verbatim. */
#include <stdlib.h>
#include <math.h>
#include <complex.h>

#include "tsm_const.h"
#include "tsm_util.h"
#include "tsm_stft.h"
#include "tsm_pv.h"

static double mag_interp_at(const double *mag, size_t nframes, double x)
{
    if (nframes == 1) return mag[0];
    if (x <= (double)(nframes - 1)) {
        long i0 = (long)floor(x);
        double f = x - (double)i0;
        long i1 = i0 + 1 < (long)nframes ? i0 + 1 : (long)nframes - 1;
        if (i1 == i0) return mag[i0];
        return (1.0 - f) * mag[i0] + f * mag[i1];
    }
    double slope = mag[nframes - 1] - mag[nframes - 2];
    return mag[nframes - 1] + (x - (double)(nframes - 1)) * slope;
}

static Spec pv_stretch_spec(const Spec *sp, double alpha)
{
    int nbins = sp->n_fft / 2 + 1;
    double rate = 1.0 / alpha;
    size_t n_out = (size_t)ceil((double)sp->nframes / rate);
    if (n_out < 1) n_out = 1;
    double complex *d2 = calloc(n_out * (size_t)nbins, sizeof(double complex));
    if (!d2) tsm_die("oom");
    double *mag = malloc(sp->nframes * sizeof(double));
    if (!mag) tsm_die("oom");
    for (int b = 0; b < nbins; b++) {
        for (size_t t = 0; t < sp->nframes; t++)
            mag[t] = cabs(sp->d[t * (size_t)nbins + b]);
        double phase = atan2(cimag(sp->d[b]), creal(sp->d[b]));
        double m0 = mag_interp_at(mag, sp->nframes, 0.0);
        d2[b] = m0 * (cos(phase) + I * sin(phase));
        for (size_t t = 1; t < n_out; t++) {
            double x_prev = (double)(t - 1) * rate;
            long i0 = (long)floor(x_prev);
            long i1 = i0 + 1 < (long)sp->nframes ? i0 + 1 : (long)sp->nframes - 1;
            double a1 = atan2(cimag(sp->d[(size_t)i1 * nbins + b]), creal(sp->d[(size_t)i1 * nbins + b]));
            double a0 = atan2(cimag(sp->d[(size_t)i0 * nbins + b]), creal(sp->d[(size_t)i0 * nbins + b]));
            phase += a1 - a0;
            double m = mag_interp_at(mag, sp->nframes, (double)t * rate);
            d2[t * (size_t)nbins + b] = m * (cos(phase) + I * sin(phase));
        }
    }
    free(mag);
    Spec out = { d2, n_out, sp->n_fft, sp->hop };
    return out;
}

double *pv_stretch(const double *y, size_t n, double alpha, size_t *out_len)
{
    Spec sp = stft_c(y, n, PV_N, PV_HOP);
    Spec d2 = pv_stretch_spec(&sp, alpha);
    long want = py_round_l((double)n * alpha);
    double *out = istft_c(&d2, want, out_len);
    free(sp.d);
    free(d2.d);
    return out;
}