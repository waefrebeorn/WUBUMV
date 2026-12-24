/* tsm_stft.h — c11_tsm complex STFT/ISTFT (Spec) (C11). Reuses the shared
 * mir_fft/mir_ifft/mir_hann_periodic (bit-identical) for the per-frame
 * transforms; Spec/framing/ISTFT-OLA are c11_tsm-specific (phase vocoder). */
#ifndef TSM_STFT_H
#define TSM_STFT_H

#include <stddef.h>
#include <complex.h>

typedef struct { double complex *d; size_t nframes; int n_fft, hop; } Spec; /* [frame][bin] */

Spec stft_c(const double *y, size_t n, int n_fft, int hop);
double *istft_c(const Spec *sp, long length, size_t *out_len);

#endif /* TSM_STFT_H */