/* hpst_median.c — reflect-padded sliding-window median (C11). */
#include <stdlib.h>
#include <string.h>

#include "mir_util.h"
#include "hpst_median.h"

void hpst_sliding_median(const double *in, size_t n, int K, double *out)
{
    int h = K / 2;
    size_t np = n + 2 * (size_t)h;
    double *pad = malloc(np * sizeof(double));
    if (!pad) mir_die("oom");
    /* reflect padding: left pad[j] = in[h-j]; right pad[h+n+j] = in[n-2-j] */
    for (int j = 0; j < h; j++) pad[j] = in[h - j];
    memcpy(pad + h, in, n * sizeof(double));
    for (int j = 0; j < h; j++) pad[h + n + j] = in[n - 2 - j];
    double *win = malloc((size_t)K * sizeof(double));
    if (!win) mir_die("oom");
    memcpy(win, pad, (size_t)K * sizeof(double));
    qsort(win, (size_t)K, sizeof(double), mir_cmp_double);
    for (size_t i = 0; i < n; i++) {
        out[i] = win[K / 2];
        if (i + 1 < n) {
            double rem = pad[i], add = pad[i + (size_t)K];
            int idx = -1;
            for (int j = 0; j < K; j++) if (win[j] == rem) { idx = j; break; }
            if (idx < 0) mir_die("sliding_median: outgoing value not in window");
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