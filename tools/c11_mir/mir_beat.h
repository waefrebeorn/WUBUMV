/* mir_beat.h — tempo (autocorrelation), grid phase, Ellis DP beat tracker (C11). */
#ifndef MIR_BEAT_H
#define MIR_BEAT_H

#include <stddef.h>

/* Pearson-autocorrelation tempo, BPM 60..200. Outputs best bpm/ac. */
double mir_tempo_ac(const double *flux, size_t n, double hop_s,
                    double *top_bpm_out, double *top_ac_out);

/* Grid phase: maximise summed flux at grid points over the period. */
double mir_grid_phase(const double *flux, size_t n, double hop_s,
                      double period, double dur);

/* Ellis DP beat tracker with optional onset-strength floor.
 * Returns beat count; *beats_out is a malloc'd ascending array (caller frees);
 * *dropped_out = beats dropped by the floor (0 when floor_frac<=0). */
size_t mir_dp_beats(const double *flux, size_t n, double hop_s,
                    double tau_p, double floor_frac, size_t *dropped_out,
                    double **beats_out);

#endif /* MIR_BEAT_H */