/* superflux_stft.h — c11_superflux complex STFT (C11). Reuses the shared
 * mir_hann_periodic + mir_fft (bit-identical to the monolithic copies). */
#ifndef SUPERFLUX_STFT_H
#define SUPERFLUX_STFT_H

#include <stddef.h>
#include "mir_wav.h"

/* Centred complex STFT, framing identical to c11_mir stft_mag (frame i
 * centred at sample i*hop, zero padding outside [0,n)). Returns re/im
 * arrays [nframes][nbins]; *nframes_out set. Uses mir_hann_periodic/mir_fft. */
void stft_complex(const MirWav *w, int nfft, int hop,
                  double **re_out, double **im_out, size_t *nframes_out);

#endif /* SUPERFLUX_STFT_H */