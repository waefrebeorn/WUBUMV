/* superflux_odf.h — c11_superflux SuperFlux + complex ODFs (C11). */
#ifndef SUPERFLUX_ODF_H
#define SUPERFLUX_ODF_H

#include <stddef.h>
#include "superflux_mel.h"

/* SuperFlux (librosa onset_strength: log-power mel, top_db 80, max-filter 3
 * along mel, half-wave rectified lag-1, mean over bands, centre shift). */
void superflux_odf(const double *mag, size_t nframes, int nbins,
                  int nfft, int hop, const MelBank *bank, double *out_sf);

/* Rectified complex-domain ODF (Duxbury/Dixon): predict current frame from
 * previous magnitude + twice-advanced phase; count |X-Xhat| where mag grew. */
void complex_odf(const double *mag, const double *re, const double *im,
                 size_t nframes, int nbins, double *out_cd);

#endif /* SUPERFLUX_ODF_H */