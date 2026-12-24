/* mir_stft.c — magnitude STFT (centred, periodic Hann) + power spectrum (C11). */
#include <math.h>
#include <complex.h>
#include <stdlib.h>

#include "mir_const.h"
#include "mir_fft.h"
#include "mir_util.h"
#include "mir_wav.h"
#include "mir_stft.h"

struct MirMag { double *m; size_t nframes; };

void mir_hann_periodic(double *win, int n)
{
    for (int i = 0; i < n; i++)
        win[i] = 0.5 * (1.0 - cos(2.0 * M_PI * i / n));
}

void mir_hann_symmetric(double *win, int n)
{
    for (int i = 0; i < n; i++)
        win[i] = 0.5 * (1.0 - cos(2.0 * M_PI * i / (n - 1)));
}

MirMag *mir_stft_mag(const MirWav *w, double *hop_s_out)
{
    int sr = mir_wav_sr(w);
    const int16_t *pcm = mir_wav_pcm(w);
    size_t n = mir_wav_n(w);
    double hop_s = (double)HOP / sr;
    size_t nframes = 1 + (n + HOP - 1) / HOP; /* ceil(n/hop)+1 covers tail */
    while (nframes > 1 && (nframes - 1) * (size_t)HOP > n + FRAME / 2) nframes--;
    double *m = malloc(nframes * NBINS * sizeof(double));
    if (!m) mir_die("oom");
    double win[FRAME];
    mir_hann_periodic(win, FRAME);
    double complex spec[FRAME];
    for (size_t fi = 0; fi < nframes; fi++) {
        long centre = (long)fi * HOP;
        for (int i = 0; i < FRAME; i++) {
            long s = centre - FRAME / 2 + i;
            double v = (s >= 0 && (size_t)s < n) ? pcm[s] / 32768.0 : 0.0;
            spec[i] = v * win[i];
        }
        mir_fft(spec, FRAME);
        for (int b = 0; b < NBINS; b++) m[fi * NBINS + b] = cabs(spec[b]);
    }
    *hop_s_out = hop_s;
    MirMag *mg = malloc(sizeof *mg);
    if (!mg) mir_die("oom");
    mg->m = m; mg->nframes = nframes;
    return mg;
}

void mir_mag_free(MirMag *mg) { if (mg) { free(mg->m); free(mg); } }
size_t mir_mag_frames(const MirMag *mg) { return mg->nframes; }
const double *mir_mag_data(const MirMag *mg) { return mg->m; }

double *mir_power_spec(const MirMag *mg)
{
    size_t n = mg->nframes * NBINS;
    double *p = malloc(n * sizeof(double));
    if (!p) mir_die("oom");
    for (size_t i = 0; i < n; i++) p[i] = mg->m[i] * mg->m[i];
    return p;
}