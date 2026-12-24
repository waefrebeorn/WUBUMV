/* superflux_mel.h — c11_superflux Slaney mel bank (C11). */
#ifndef SUPERFLUX_MEL_H
#define SUPERFLUX_MEL_H

#include "superflux_const.h"

typedef struct { int start; int count; double *w; } MelFilter;
typedef struct { MelFilter f[N_MELS]; } MelBank;

double hz_to_mel_slaney(double f);
double mel_to_hz_slaney(double m);
MelBank mel_bank(double sr, double fmin, double fmax, int nfft);
void free_mel_bank(MelBank *bank);

#endif /* SUPERFLUX_MEL_H */