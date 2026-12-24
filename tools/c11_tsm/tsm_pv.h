/* tsm_pv.h — c11_tsm phase vocoder stretch (C11). */
#ifndef TSM_PV_H
#define TSM_PV_H

#include <stddef.h>
#include "tsm_stft.h"

double *pv_stretch(const double *y, size_t n, double alpha, size_t *out_len);

#endif /* TSM_PV_H */