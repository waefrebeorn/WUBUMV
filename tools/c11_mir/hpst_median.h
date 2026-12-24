/* hpst_median.h — reflect-padded sliding-window median (C11). */
#ifndef HPST_MEDIAN_H
#define HPST_MEDIAN_H

#include <stddef.h>

/* Sliding-window median with reflect padding (scipy.ndimage median_filter
 * mode="reflect" parity — the same filter librosa.decompose.hpss uses).
 * O(K) memmoves per step; sorted window. Reuses mir_cmp_double for qsort. */
void hpst_sliding_median(const double *in, size_t n, int K, double *out);

#endif /* HPST_MEDIAN_H */