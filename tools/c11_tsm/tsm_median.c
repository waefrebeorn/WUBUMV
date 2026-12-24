/* tsm_median.c — c11_tsm sliding-window median, scipy mode="nearest" (C11). */
#include <stdlib.h>
#include <string.h>

#include "mir_util.h"
#include "tsm_util.h"
#include "tsm_median.h"

void sliding_median_nearest(const double *in, size_t n, int K, double *out)
{
    int h = K / 2;
    size_t np = n + 2 * (size_t)h;
    double *pad = malloc(np * sizeof(double));
    if (!pad) tsm_die("oom");
    for (int j = 0; j < h; j++) pad[j] = in[0];
    memcpy(pad + h, in, n * sizeof(double));
    for (int j = 0; j < h; j++) pad[h + n + j] = in[n - 1];
    double *win = malloc((size_t)K * sizeof(double));
    if (!win) tsm_die("oom");
    memcpy(win, pad, (size_t)K * sizeof(double));
    qsort(win, (size_t)K, sizeof(double), mir_cmp_double);
    for (size_t i = 0; i < n; i++) {
        out[i] = win[K / 2];
        if (i + 1 < n) {
            double rem = pad[i], add = pad[i + (size_t)K];
            int idx = -1;
            for (int j = 0; j < K; j++) if (win[j] == rem) { idx = j; break; }
            if (idx < 0) tsm_die("sliding_median: outgoing value not in window");
            memmove(win + idx, win + idx + 1, (size_t)(K - idx - 1) * sizeof(double));
            int pos = 0;
            while (pos < K - 1 && win[pos] < add) pos++;
            memmove(win + pos + 1, win + pos, (size_t)(K - 1 - pos) * sizeof(double));
            win[pos] = add;
        }
    }
    free(pad);
    free(win);
}