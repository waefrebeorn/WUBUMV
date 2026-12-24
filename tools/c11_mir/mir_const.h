/* mir_const.h — shared DSP constants for the c11_mir modules (C11).
 * Constants only (no types, no prototypes) so it is not a god header. */
#ifndef MIR_CONST_H
#define MIR_CONST_H

#define FRAME 1024          /* STFT frame size (samples) */
#define HOP 256             /* STFT hop (samples) -> 16 ms @ 16 kHz */
#define NBINS (FRAME / 2 + 1)
#define SR_EXPECT 16000
#define BPM_MIN 60.0
#define BPM_MAX 200.0
#define BPM_STEP 0.5
#define DP_SIGMA 0.1        /* log-Gaussian width (natural log) */
#define DP_ALPHA 1.0        /* onset vs tempo-consistency balance */
#define N_MELS 128
#define N_MFCC 13
#define N_CHROMA 12
#define N_CONTRAST_BANDS 6  /* -> 7 contrast rows */
#define TEMP_WIN 384        /* tempogram window (onset-envelope frames) */
#define TEMP_NFFT 1024      /* FFT size for tempogram autocorrelation */

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

#endif /* MIR_CONST_H */