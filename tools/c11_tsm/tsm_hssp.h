/* tsm_hssp.h — c11_tsm HPSS binary masks (C11). */
#ifndef TSM_HSSP_H
#define TSM_HSSP_H

#include <stddef.h>

/* D = stft(y, HPSS_N, HPSS_HOP); Yh = time-median(11), Yp = freq-median(11);
 * Mh = (Yh >= Yp); yh = istft(D*Mh), yp = istft(D*(1-Mh)). */
void hpss_binary(const double *y, size_t n, double **yh_out, double **yp_out);

#endif /* TSM_HSSP_H */