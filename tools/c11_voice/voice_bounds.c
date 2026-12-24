/* voice_bounds.c — c11_voice VAD bounds (C11). */
#include <stdlib.h>
#include <math.h>

#include "voice_const.h"
#include "voice_util.h"
#include "voice_bounds.h"

static void split_long(double start, double end, const double *voicing_curve,
                       seg_t *segs, int *n, int max_segs) {
    if (end - start <= SEG_MAX_LEN_S) {
        if (*n < max_segs) {
            segs[*n].start = start;
            segs[*n].end = end;
            segs[*n].confidence = 0.0;
            (*n)++;
        }
        return;
    }
    int a = (int)(start * SR / VOICE_HOP);
    int b = (int)(end * SR / VOICE_HOP);
    int q = a;
    for (int i = a + 1; i < b; i++)
        if (voicing_curve[i] < voicing_curve[q]) q = i;
    double mid = (double)q * VOICE_HOP / SR;
    if (mid - start < SEG_SPLIT_EDGE_S || end - mid < SEG_SPLIT_EDGE_S)
        mid = (start + end) / 2.0;
    split_long(start, mid, voicing_curve, segs, n, max_segs);
    split_long(mid, end, voicing_curve, segs, n, max_segs);
}

int make_bounds(const uint8_t *voiced, const double *voicing_curve,
                int n_frames, double track_len, seg_t *segs, int max_segs) {
    int (*runs)[2] = malloc(sizeof(int[2]) * (size_t)(n_frames + 1));
    if (!runs) voice_die("oom");
    int n_runs = 0;
    int t = 0;
    while (t < n_frames) {
        if (!voiced[t]) { t++; continue; }
        int s = t;
        while (t < n_frames && voiced[t]) t++;
        runs[n_runs][0] = s;
        runs[n_runs][1] = t;
        n_runs++;
    }
    int n_merged = 0;
    for (int i = 0; i < n_runs; i++) {
        if (n_merged > 0 &&
            (runs[i][0] - runs[n_merged - 1][1]) * (double)VOICE_HOP / SR < SEG_MERGE_GAP_S) {
            runs[n_merged - 1][1] = runs[i][1];
        } else {
            runs[n_merged][0] = runs[i][0];
            runs[n_merged][1] = runs[i][1];
            n_merged++;
        }
    }
    int n = 0;
    for (int i = 0; i < n_merged; i++) {
        double start = runs[i][0] * (double)VOICE_HOP / SR;
        double end = runs[i][1] * (double)VOICE_HOP / SR;
        if (end - start < SEG_MIN_LEN_S) continue;
        split_long(start, end, voicing_curve, segs, &n, max_segs);
    }
    free(runs);
    for (int i = 0; i < n; i++) {
        double s2 = segs[i].start - SEG_PAD_S;
        double e2 = segs[i].end + SEG_PAD_S;
        if (s2 < 0.0) s2 = 0.0;
        if (e2 > track_len) e2 = track_len;
        segs[i].start = floor(s2 * 100.0 + 0.5) / 100.0;
        segs[i].end = floor(e2 * 100.0 + 0.5) / 100.0;
        int fs = (int)(segs[i].start * SR / VOICE_HOP);
        int fe = (int)(segs[i].end * SR / VOICE_HOP);
        if (fe > n_frames) fe = n_frames;
        double sum = 0.0;
        int cnt = 0;
        for (int k = fs; k < fe; k++) { sum += voicing_curve[k]; cnt++; }
        segs[i].confidence = cnt > 0 ? sum / cnt : 0.0;
    }
    return n;
}