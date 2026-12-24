/* mir_features.h — audio feature extraction (MFCC/chroma/centroid/rolloff/
 * contrast/per-beat loudness-RMS/tempogram), opaque Mag in (C11). */
#ifndef MIR_FEATURES_H
#define MIR_FEATURES_H

#include <stddef.h>

typedef struct MirWav MirWav;
typedef struct MirMag MirMag;

#define N_LOUD_BANDS 6 /* whole + 5 intervals (Essentia BeatsLoudness shape) */

/* RMS envelope (librosa.feature.rms, frame 1024/256, centred). Caller frees. */
double *mir_rms_env(const MirWav *w, size_t nframes);

/* MFCC (13, mel 128 Slaney, DCT-II ortho, power_to_db ref=1.0, top_db 80). */
double *mir_mfcc_feat(const MirMag *mg, double sr);

/* Chroma (12, HPCP filterbank, L-inf column norm, tuning=0). */
double *mir_chroma_feat(const MirMag *mg, double sr);

/* Spectral centroid + rolloff (0.85) from the magnitude spectrum. */
void mir_centroid_rolloff(const MirMag *mg, double sr, double *cent, double *roll);

/* Spectral contrast (6 bands + top, quantile 0.02, dB, top_db 80, ref 1.0). */
double *mir_contrast_feat(const MirMag *mg, double sr);

/* Per-beat band loudness [band][beat] + per-beat RMS (Essentia BeatsLoudness shape). */
void mir_per_beat_features(const MirMag *mg, const double *powspec,
                           const double *rms, const double *beats,
                           size_t nbeats, double hop_s, double sr,
                           double *loud, double *beat_rms);

/* Tempogram (384-lag autocorrelation of the onset envelope), [lag][frame]. */
double *mir_tempogram_feat(const double *flux, size_t nframes);

#endif /* MIR_FEATURES_H */