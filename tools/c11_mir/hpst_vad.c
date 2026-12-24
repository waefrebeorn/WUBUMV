/* hpst_vad.c — RMS-VAD segmentation (C11). */
#include <stdlib.h>
#include <math.h>

#include "mir_util.h"
#include "hpst_const.h"
#include "hpst_masks.h"
#include "hpst_vad.h"

static void hpst_split_long(const double *env, double hop_s, double r0, double r1,
                           Segment *out, size_t *cnt, size_t cap)
{
    if (r1 - r0 <= VAD_MAX_LEN) {
        if (*cnt >= cap) mir_die("too many segments");
        out[(*cnt)++] = (Segment){ r0, r1 };
        return;
    }
    size_t a = (size_t)(r0 / hop_s), b = (size_t)(r1 / hop_s);
    size_t q = a;
    for (size_t i = a + 1; i < b; i++) if (env[i] < env[q]) q = i;
    double mid = q * hop_s;
    if (mid - r0 < VAD_EDGE_GUARD || r1 - mid < VAD_EDGE_GUARD)
        mid = (r0 + r1) / 2.0;
    hpst_split_long(env, hop_s, r0, mid, out, cnt, cap);
    hpst_split_long(env, hop_s, mid, r1, out, cnt, cap);
}

size_t hpst_rms_vad(const double *env, size_t nframes, double hop_s,
                   double dur, Segment *out, size_t cap)
{
    double thr = VAD_THR_FRAC * hpst_percentile99(env, nframes);
    size_t cnt = 0;
    size_t i = 0;
    Segment *merged = malloc((nframes + 1) * sizeof(Segment));
    if (!merged) mir_die("oom");
    size_t mcnt = 0;
    while (i < nframes) {
        if (env[i] > thr) {
            size_t j = i;
            while (j < nframes && env[j] > thr) j++;
            double s = i * hop_s, e = j * hop_s;
            if (mcnt && s - merged[mcnt - 1].end < VAD_MIN_SIL)
                merged[mcnt - 1].end = e;
            else
                merged[mcnt++] = (Segment){ s, e };
            i = j;
        } else i++;
    }
    for (size_t k = 0; k < mcnt; k++) {
        if (merged[k].end - merged[k].start < VAD_MIN_LEN) continue;
        size_t before = cnt;
        hpst_split_long(env, hop_s, merged[k].start, merged[k].end, out, &cnt, cap);
        for (size_t s = before; s < cnt; s++) {
            out[s].start = fmax(0.0, out[s].start - VAD_PAD);
            out[s].end = fmin(dur, out[s].end + VAD_PAD);
        }
    }
    free(merged);
    return cnt;
}