/* mir_stft.h — magnitude STFT (centred, periodic Hann) + power spectrum, opaque handle (C11). */
#ifndef MIR_STFT_H
#define MIR_STFT_H

#include <stddef.h>

typedef struct MirWav MirWav;
typedef struct MirMag MirMag;

/* Forward magnitude STFT (centred, periodic Hann, librosa convention).
 * Returns a heap MirMag (m row-major [frame][bin], nframes frames); *hop_s_out
 * set to the hop duration in seconds. Caller frees with mir_mag_free. */
MirMag *mir_stft_mag(const MirWav *w, double *hop_s_out);
void mir_mag_free(MirMag *mg);

size_t mir_mag_frames(const MirMag *mg);
const double *mir_mag_data(const MirMag *mg);

/* Power spectrum (mag^2), row-major [frame][bin]; caller frees. */
double *mir_power_spec(const MirMag *mg);

/* Periodic Hann window (in place), length n. */
void mir_hann_periodic(double *w, int n);

/* Symmetric Hann window (in place), length n (np.hanning — OLA leg). */
void mir_hann_symmetric(double *w, int n);

#endif /* MIR_STFT_H */