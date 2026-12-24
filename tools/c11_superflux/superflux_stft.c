/* superflux_stft.c — c11_superflux complex STFT (C11). Reuses the shared
 * mir_hann_periodic + mir_fft (bit-identical to the monolithic copies); the
 * centred framing/zero-pad is superflux-specific (needs re/im for the complex
 * ODF). */
#include <stdlib.h>
#include <complex.h>

#include "mir_fft.h"
#include "mir_stft.h"
#include "mir_wav.h"
#include "superflux_util.h"
#include "superflux_stft.h"

void stft_complex(const MirWav *w, int nfft, int hop,
                  double **re_out, double **im_out, size_t *nframes_out)
{
    const int nbins = nfft / 2 + 1;
    const size_t n = mir_wav_n(w);
    const int16_t *pcm = mir_wav_pcm(w);
    size_t nframes = 1 + (n + (size_t)hop - 1) / (size_t)hop;
    while (nframes > 1 && (nframes - 1) * (size_t)hop > n + (size_t)nfft / 2)
        nframes--;
    double *re = malloc(nframes * (size_t)nbins * sizeof(double));
    double *im = malloc(nframes * (size_t)nbins * sizeof(double));
    if (!re || !im) sf_die("oom");
    double *win = malloc((size_t)nfft * sizeof(double));
    double complex *spec = malloc((size_t)nfft * sizeof(double complex));
    if (!win || !spec) sf_die("oom");
    mir_hann_periodic(win, nfft);
    for (size_t fi = 0; fi < nframes; fi++) {
        long centre = (long)fi * hop;
        for (int i = 0; i < nfft; i++) {
            long s = centre - nfft / 2 + i;
            double v = (s >= 0 && (size_t)s < n) ? pcm[s] / 32768.0 : 0.0;
            spec[i] = v * win[i];
        }
        mir_fft(spec, nfft);
        for (int b = 0; b < nbins; b++) {
            re[fi * (size_t)nbins + b] = creal(spec[b]);
            im[fi * (size_t)nbins + b] = cimag(spec[b]);
        }
    }
    free(win);
    free(spec);
    *re_out = re;
    *im_out = im;
    *nframes_out = nframes;
}