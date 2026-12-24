/* hpst_masks.h — HPSS soft masks + band envelope helpers (C11). */
#ifndef HPST_MASKS_H
#define HPST_MASKS_H

#include <stddef.h>

typedef struct MirMag MirMag;

/* HPSS: H = time-median (KT), P = freq-median (KF), soft masks margin 1.0.
 * harm/perc are caller-allocated nframes x NBINS. S (mg) left untouched. */
void hpst_masks(const MirMag *mg, double *harm, double *perc);

/* Envelope: harmonic power summed over bin range [b_lo,b_hi] per frame. */
double *hpst_band_power(const double *harm, size_t nframes, int b_lo, int b_hi);

/* 99th percentile of v (copies internally). */
double hpst_percentile99(const double *v, size_t n);

#endif /* HPST_MASKS_H */