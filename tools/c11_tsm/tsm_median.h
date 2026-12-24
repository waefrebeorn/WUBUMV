/* tsm_median.h — c11_tsm sliding-window median, scipy mode="nearest" (C11). */
#ifndef TSM_MEDIAN_H
#define TSM_MEDIAN_H

#include <stddef.h>

/* Sliding-window median with edge-repeat padding (scipy.ndimage median_filter
 * mode="nearest"). Distinct from hpst's reflect-padded median — the TSM HPSS
 * binary-mask prototype uses "nearest", so this variant stays local (uses the
 * shared mir_cmp_double for qsort). */
void sliding_median_nearest(const double *in, size_t n, int K, double *out);

#endif /* TSM_MEDIAN_H */