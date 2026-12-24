/* tsm_ola.c — c11_tsm OLA stretch (C11). Reuses mir_hann_symmetric
 * (np.hanning — OLA leg). Verbatim original ola_stretch. */
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "mir_stft.h"
#include "tsm_const.h"
#include "tsm_util.h"
#include "tsm_ola.h"

double *ola_stretch(const double *y, size_t n, double alpha, size_t *out_len)
{
    int N = OLA_N, Ha = OLA_HA;
    long Hs = py_round_l((double)Ha * alpha);
    if (Hs < 1) Hs = 1;
    long n_out = py_round_l((double)n * alpha);
    double *out = calloc((size_t)(n_out + N), sizeof(double));
    double *env = calloc((size_t)(n_out + N), sizeof(double));
    double *win = malloc((size_t)N * sizeof(double));
    if (!out || !env || !win) tsm_die("oom");
    mir_hann_symmetric(win, N);
    long pos_in = 0, pos_out = 0;
    while (pos_in + N <= (long)n && pos_out + N <= n_out + N) {
        for (int i = 0; i < N; i++) {
            out[pos_out + i] += y[pos_in + i] * win[i];
            env[pos_out + i] += win[i];
        }
        pos_in += Ha;
        pos_out += Hs;
    }
    for (long i = 0; i < n_out + N; i++)
        if (env[i] > 1e-8) out[i] /= env[i];
    free(env);
    free(win);
    *out_len = (size_t)n_out;
    return out;
}