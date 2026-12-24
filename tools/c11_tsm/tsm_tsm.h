/* tsm_tsm.h — c11_tsm HP-TSM + per-gap stretch (C11). */
#ifndef TSM_TSM_H
#define TSM_TSM_H

#include <stddef.h>

double *hp_tsm(const double *y, size_t n, double alpha, size_t *out_len);
double *stretch_gap(const double *seg, size_t n_seg, double alpha,
                   const double *pre, size_t n_pre, size_t *out_len);

#endif /* TSM_TSM_H */