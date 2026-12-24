/* superflux_mel.c — c11_superflux Slaney mel bank (C11). Verbatim logic from
 * the monolith (LEGO c11_mir, n_fft parameterised). */
#include <stdlib.h>
#include <math.h>

#include "superflux_mel.h"
#include "superflux_util.h"

double hz_to_mel_slaney(double f)
{
    const double logstep = log(6.4) / 27.0;
    if (f < 1000.0) return f / (200.0 / 3.0);
    return 15.0 + log(f / 1000.0) / logstep;
}

double mel_to_hz_slaney(double m)
{
    const double logstep = log(6.4) / 27.0;
    if (m < 15.0) return m * (200.0 / 3.0);
    return 1000.0 * exp((m - 15.0) * logstep);
}

MelBank mel_bank(double sr, double fmin, double fmax, int nfft)
{
    MelBank bank;
    int nbins = nfft / 2 + 1;
    double mel_lo = hz_to_mel_slaney(fmin), mel_hi = hz_to_mel_slaney(fmax);
    double mel_f[N_MELS + 2];
    for (int i = 0; i < N_MELS + 2; i++)
        mel_f[i] = mel_to_hz_slaney(mel_lo + (mel_hi - mel_lo) * i / (N_MELS + 1));
    double bin_hz = sr / nfft;
    for (int m = 0; m < N_MELS; m++) {
        double lo = mel_f[m], mid = mel_f[m + 1], hi = mel_f[m + 2];
        double fdiff_lo = mid - lo, fdiff_hi = hi - mid;
        double enorm = 2.0 / (hi - lo); /* Slaney norm */
        int start = -1, end = -1;
        double *tmp = malloc((size_t)nbins * sizeof(double));
        if (!tmp) sf_die("oom");
        for (int b = 0; b < nbins; b++) {
            double f = b * bin_hz;
            double lower = (f - lo) / fdiff_lo;
            double upper = (hi - f) / fdiff_hi;
            double wgt = lower < upper ? lower : upper;
            if (wgt < 0.0) wgt = 0.0;
            wgt *= enorm;
            tmp[b] = wgt;
            if (wgt > 0.0) { if (start < 0) start = b; end = b; }
        }
        if (start < 0) { start = 0; end = -1; }
        bank.f[m].start = start;
        bank.f[m].count = (end >= start) ? end - start + 1 : 0;
        bank.f[m].w = malloc((size_t)(bank.f[m].count > 0 ? bank.f[m].count : 1) * sizeof(double));
        if (!bank.f[m].w) sf_die("oom");
        for (int i = 0; i < bank.f[m].count; i++) bank.f[m].w[i] = tmp[start + i];
        free(tmp);
    }
    return bank;
}

void free_mel_bank(MelBank *bank)
{
    for (int m = 0; m < N_MELS; m++) free(bank->f[m].w);
}