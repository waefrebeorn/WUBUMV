/* sep_io.h — input loading + mixture construction (C11). */
#ifndef SEP_IO_H
#define SEP_IO_H

#include <stddef.h>

/* The prepared mixture + scratch for the chunk loop. */
typedef struct {
    int T;            /* original samples (per channel) */
    int sr;           /* 44100 */
    float peak;       /* peak-normalization factor */
    int Tmix;         /* padded mixture length */
    int step;         /* OLA step (195840) */
    int n_chunks;
    /* original per-channel (for instrumental), padded mixture (for STFT), OLA accumulators */
    float *mixL, *mixR;        /* original, peak-scaled, length T */
    float *mixLn, *mixRn;      /* padded mixture (TRIM + T + pad), length Tmix */
    float *resL, *resR;        /* OLA result accumulators, length Tmix */
    float *divL, *divR;        /* OLA divider accumulators, length Tmix */
} SepMix;

/* Read the stereo wav, de-interleave, peak-normalize, build the padded
 * mixture + OLA accumulators. Returns 0 on success (allocs), -1 on failure. */
int sep_io_load(const char *in_wav, SepMix *m);
void sep_io_free(SepMix *m);

#endif /* SEP_IO_H */