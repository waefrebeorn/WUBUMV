/* superflux_flux.h — c11_superflux ODF primitives (C11). */
#ifndef SUPERFLUX_FLUX_H
#define SUPERFLUX_FLUX_H

#include <stddef.h>

/* Plain full-band spectral flux (LEGO c11_mir onset_flux verbatim), max-normalized. */
double *onset_flux(const double *mag, size_t nframes, int nbins);

/* HPSS harmonic-magnitude flux: per-frame positive bin diffs (no normalization). */
double *harm_flux(const double *harm, size_t nframes_harm, int nbins, size_t nframes_out);

/* F0-gated spectral flux on the 1024/256 magnitude grid, harmonics of f0. */
double *f0gated_flux(const double *Smag, size_t Snf, int S_BINS,
                     const double *f0, const int *voiced, size_t nf0,
                     double bin_hz, double sr, int S_HOP);

#endif /* SUPERFLUX_FLUX_H */