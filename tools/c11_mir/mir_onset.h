/* mir_onset.h — spectral-flux onset envelope + band energy/flux (C11). */
#ifndef MIR_ONSET_H
#define MIR_ONSET_H

#include <stddef.h>

typedef struct MirMag MirMag;

/* Full-band positive spectral flux, normalised to max 1. Caller frees. */
double *mir_onset_flux(const MirMag *mg);

/* Band-restricted positive flux [fmin,fmax] Hz, normalised to max 1. */
double *mir_band_flux(const MirMag *mg, double sr, double fmin, double fmax);

/* Per-frame band energy (mag^2 sum over [fmin,fmax]) normalised to max 1. */
double *mir_band_energy(const MirMag *mg, double sr, double fmin, double fmax);

#endif /* MIR_ONSET_H */