/* mir_beat.c — tempo (autocorrelation), grid phase, Ellis DP beat tracker (C11). */
#include <math.h>
#include <stdlib.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_beat.h"

double mir_tempo_ac(const double *flux, size_t n, double hop_s,
                    double *top_bpm_out, double *top_ac_out)
{
    double mean = 0.0;
    for (size_t i = 0; i < n; i++) mean += flux[i];
    mean /= (double)n;
    double best_ac = -2.0, best_bpm = 0.0;
    for (double bpm = BPM_MIN; bpm <= BPM_MAX + 1e-9; bpm += BPM_STEP) {
        int lag = (int)llround(60.0 / bpm / hop_s);
        if (lag < 5 || (size_t)lag >= n) continue;
        double sxy = 0.0, sxx = 0.0, syy = 0.0;
        size_t m = n - (size_t)lag;
        for (size_t i = 0; i < m; i++) {
            double a = flux[i] - mean, b = flux[i + lag] - mean;
            sxy += a * b; sxx += a * a; syy += b * b;
        }
        double ac = (sxx > 0 && syy > 0) ? sxy / sqrt(sxx * syy) : 0.0;
        if (ac > best_ac) { best_ac = ac; best_bpm = bpm; }
    }
    if (top_bpm_out) *top_bpm_out = best_bpm;
    if (top_ac_out) *top_ac_out = best_ac;
    return best_bpm;
}

double mir_grid_phase(const double *flux, size_t n, double hop_s,
                      double period, double dur)
{
    double best_ph = 0.0, best_s = -1.0;
    for (double ph = 0.0; ph < period; ph += 0.01) {
        double s = 0.0;
        for (double b = ph; b < dur; b += period) {
            size_t idx = (size_t)llround(b / hop_s);
            if (idx < n) s += flux[idx];
        }
        if (s > best_s) { best_s = s; best_ph = ph; }
    }
    return best_ph;
}

size_t mir_dp_beats(const double *flux, size_t n, double hop_s,
                    double tau_p, double floor_frac, size_t *dropped_out,
                    double **beats_out)
{
    double *score = malloc(n * sizeof(double));
    int *prev = malloc(n * sizeof(int));
    if (!score || !prev) mir_die("oom");
    int tau_f = (int)llround(tau_p / hop_s);
    int lo = tau_f / 2, hi = 2 * tau_f;
    for (size_t t = 0; t < n; t++) {
        double best = -1e100;
        int bestp = -1;
        long p0 = (long)t - hi;
        long p1 = (long)t - lo;
        if (p1 >= 0) {
            if (p0 < 0) p0 = 0;
            for (long p = p0; p <= p1; p++) {
                double d = (double)(t - (size_t)p) * hop_s;
                double lr = log(d / tau_p);
                double F = -(lr * lr) / (2.0 * DP_SIGMA * DP_SIGMA);
                double cand = DP_ALPHA * F + score[p];
                if (cand > best) { best = cand; bestp = (int)p; }
            }
        }
        score[t] = flux[t] + (bestp >= 0 ? best : 0.0);
        prev[t] = bestp;
    }
    size_t start = n - 1;
    double bs = score[n - 1];
    size_t lo_t = (n > (size_t)tau_f) ? n - (size_t)tau_f : 0;
    for (size_t t = lo_t; t < n; t++) if (score[t] > bs) { bs = score[t]; start = t; }
    size_t cap = n / (size_t)(tau_f / 2) + 2, cnt = 0;
    double *beats = malloc(cap * sizeof(double));
    if (!beats) mir_die("oom");
    long t = (long)start;
    while (t >= 0) {
        if (cnt >= cap) break;
        beats[cnt++] = (double)t * hop_s;
        t = prev[t];
    }
    for (size_t i = 0; i < cnt / 2; i++) {
        double tmp = beats[i]; beats[i] = beats[cnt - 1 - i]; beats[cnt - 1 - i] = tmp;
    }
    free(score); free(prev);
    size_t dropped = 0;
    if (floor_frac > 0.0) {
        double med = mir_median_of(flux, n);
        double thr = floor_frac * med;
        size_t kept = 0;
        for (size_t i = 0; i < cnt; i++) {
            size_t fi = (size_t)llround(beats[i] / hop_s);
            double peak = flux[fi];
            if (fi > 0 && flux[fi - 1] > peak) peak = flux[fi - 1];
            if (fi + 1 < n && flux[fi + 1] > peak) peak = flux[fi + 1];
            if (peak >= thr) beats[kept++] = beats[i];
            else dropped++;
        }
        cnt = kept;
    }
    if (dropped_out) *dropped_out = dropped;
    *beats_out = beats;
    return cnt;
}