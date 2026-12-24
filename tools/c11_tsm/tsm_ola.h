/* tsm_ola.h — c11_tsm OLA stretch (C11). */
#ifndef TSM_OLA_H
#define TSM_OLA_H

#include <stddef.h>

double *ola_stretch(const double *y, size_t n, double alpha, size_t *out_len);

#endif /* TSM_OLA_H */