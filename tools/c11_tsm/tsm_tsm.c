/* tsm_tsm.c — c11_tsm HP-TSM + per-gap stretch (C11). Uses tsm_hssp (hpss_binary),
 * tsm_pv (pv_stretch), tsm_ola (ola_stretch). Verbatim original hp_tsm/stretch_gap. */
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "tsm_util.h"
#include "tsm_hssp.h"
#include "tsm_pv.h"
#include "tsm_ola.h"
#include "tsm_tsm.h"

double *hp_tsm(const double *y, size_t n, double alpha, size_t *out_len)
{
    double *yh, *yp;
    hpss_binary(y, n, &yh, &yp);
    size_t lh, lp;
    double *a = pv_stretch(yh, n, alpha, &lh);
    double *b = ola_stretch(yp, n, alpha, &lp);
    size_t m = lh < lp ? lh : lp;
    double *out = malloc((m ? m : 1) * sizeof(double));
    if (!out) tsm_die("oom");
    for (size_t i = 0; i < m; i++) out[i] = a[i] + b[i];
    free(yh);
    free(yp);
    free(a);
    free(b);
    *out_len = m;
    return out;
}

double *stretch_gap(const double *seg, size_t n_seg, double alpha,
                   const double *pre, size_t n_pre, size_t *out_len)
{
    if (pre && n_pre > 256 && n_seg > 256) {
        size_t n_full = n_pre + n_seg;
        double *full = malloc(n_full * sizeof(double));
        if (!full) tsm_die("oom");
        memcpy(full, pre, n_pre * sizeof(double));
        memcpy(full + n_pre, seg, n_seg * sizeof(double));
        size_t lf;
        double *st = hp_tsm(full, n_full, alpha, &lf);
        free(full);
        long cut = py_round_l((double)n_pre * alpha);
        long want = py_round_l((double)n_seg * alpha);
        long avail = (long)lf - cut;
        if (avail < 0) avail = 0;
        long take = want < avail ? want : avail;
        double *out = calloc((size_t)(take ? take : 1), sizeof(double));
        if (!out) tsm_die("oom");
        if (take > 0) memcpy(out, st + cut, (size_t)take * sizeof(double));
        free(st);
        *out_len = (size_t)take;
        return out;
    }
    return hp_tsm(seg, n_seg, alpha, out_len);
}