/* voice_viterbi.c — c11_voice Viterbi (C11). */
#include <math.h>
#include <float.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "voice_const.h"
#include "voice_util.h"
#include "voice_frame.h"
#include "voice_viterbi.h"

void vit_init(vit_t *v) {
    for (int i = 0; i < N_PITCH_BINS; i++) {
        double rs = 0.0;
        for (int j = i - TRANS_HALF; j <= i + TRANS_HALF; j++) {
            if (j < 0 || j >= N_PITCH_BINS) continue;
            rs += 1.0 - (double)abs(i - j) / (TRANS_HALF + 1);
        }
        v->log_rowsum[i] = log(rs);
    }
    v->log_sw[0][0] = log(1.0 - SWITCH_PROB);
    v->log_sw[0][1] = log(SWITCH_PROB);
    v->log_sw[1][0] = log(SWITCH_PROB);
    v->log_sw[1][1] = log(1.0 - SWITCH_PROB);
    for (int d = 0; d <= TRANS_HALF; d++)
        v->log_kernel[d] = log(1.0 - (double)d / (TRANS_HALF + 1));
    v->log_eps = log(DBL_MIN);
    v->log_thr = log(TRANS_MIN_PROB);
    v->log_p_init = log(1.0 / N_STATES);
}

void vit_obs(const cand_t *c, double *log_obs, const vit_t *v) {
    for (int s = 0; s < N_STATES; s++) log_obs[s] = v->log_eps;
    for (int i = 0; i < c->n_cand; i++) {
        double p = c->prob[i];
        log_obs[c->bin[i]] = p > 0.0 ? log(p + DBL_MIN) : v->log_eps;
    }
    double pu = (1.0 - c->voiced_prob) / N_PITCH_BINS;
    double lu = pu > 0.0 ? log(pu + DBL_MIN) : v->log_eps;
    for (int b = 0; b < N_PITCH_BINS; b++) log_obs[N_PITCH_BINS + b] = lu;
}

int *vit_run(const cand_t *cands, int n_frames, const vit_t *v,
             uint16_t *backptr, double *stage_s) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);
    double *dp_prev = malloc(sizeof(double) * N_STATES);
    double *dp_cur = malloc(sizeof(double) * N_STATES);
    double *log_obs = malloc(sizeof(double) * N_STATES);
    if (!dp_prev || !dp_cur || !log_obs) voice_die("oom");
    vit_obs(&cands[0], log_obs, v);
    for (int s = 0; s < N_STATES; s++)
        dp_prev[s] = log_obs[s] + v->log_p_init;
    uint8_t active[N_PITCH_BINS];
    for (int t = 1; t < n_frames; t++) {
        vit_obs(&cands[t], log_obs, v);
        const double *lo = log_obs;
        memset(active, 0, sizeof(active));
        for (int s = 0; s < N_PITCH_BINS; s++)
            if (lo[s] > v->log_eps + 1.0) active[s] = 1;
        for (int s = 0; s < N_STATES; s++) {
            int cur_v = s / N_PITCH_BINS;
            int cur_b = s % N_PITCH_BINS;
            double best = -INFINITY;
            int best_pred = -1;
            int lo_b = cur_b - TRANS_HALF;
            int hi_b = cur_b + TRANS_HALF;
            if (lo_b < 0) lo_b = 0;
            if (hi_b > N_PITCH_BINS - 1) hi_b = N_PITCH_BINS - 1;
            for (int pv = 0; pv < 2; pv++) {
                double lsw = v->log_sw[pv][cur_v];
                for (int pb = lo_b; pb <= hi_b; pb++) {
                    if (pv == 0 && !active[pb]) continue;
                    int d = abs(cur_b - pb);
                    double lt = lsw + v->log_kernel[d] - v->log_rowsum[pb];
                    if (lt < v->log_thr) continue;
                    double cst = dp_prev[pv * N_PITCH_BINS + pb] + lt;
                    if (cst > best) {
                        best = cst;
                        best_pred = pv * N_PITCH_BINS + pb;
                    }
                }
            }
            dp_cur[s] = lo[s] + best;
            backptr[(size_t)t * N_STATES + s] = (uint16_t)best_pred;
        }
        double *tmp = dp_prev;
        dp_prev = dp_cur;
        dp_cur = tmp;
    }
    int *states = malloc(sizeof(int) * (size_t)n_frames);
    if (!states) voice_die("oom");
    int best_s = 0;
    for (int s = 1; s < N_STATES; s++)
        if (dp_prev[s] > dp_prev[best_s]) best_s = s;
    states[n_frames - 1] = best_s;
    for (int t = n_frames - 2; t >= 0; t--)
        states[t] = backptr[(size_t)(t + 1) * N_STATES + states[t + 1]];
    free(dp_prev);
    free(dp_cur);
    free(log_obs);
    clock_gettime(CLOCK_MONOTONIC, &t1);
    *stage_s = (t1.tv_sec - t0.tv_sec) + (t1.tv_nsec - t0.tv_nsec) / 1e9;
    return states;
}