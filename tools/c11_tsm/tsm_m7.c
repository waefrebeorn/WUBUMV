/* tsm_m7.c — c11_tsm M7 gap-targeted time-stretch (C11). Uses tsm_tsm
 * (stretch_gap/hp_tsm). Verbatim original m7_run/write_m7_json. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "tsm_const.h"
#include "tsm_util.h"
#include "tsm_tsm.h"
#include "tsm_m7.h"

M7Result m7_run(const double *y, size_t n, const double *hits_s, int nhits,
               const double *song_rel_s, double alpha, int sr,
               double guard, double opguard, int guard_on)
{
    long g = (long)(GUARD_S * sr);
    long lookback = (long)(LOOKBACK_S * sr);
    HitWin *hw = malloc((size_t)(nhits ? nhits : 1) * sizeof(HitWin));
    if (!hw) tsm_die("oom");
    for (int i = 0; i < nhits; i++) {
        long hs = py_round_l(hits_s[i] * sr);
        long a = hs - g; if (a < 0) a = 0;
        long b = hs + g; if (b > (long)n) b = (long)n;
        hw[i] = (HitWin){ a, b, hs, i, i };
    }
    for (int i = 1; i < nhits; i++) {
        HitWin t = hw[i];
        int j = i - 1;
        while (j >= 0 && hw[j].a > t.a) { hw[j + 1] = hw[j]; j--; }
        hw[j + 1] = t;
    }
    HitWin *merged = malloc((size_t)(nhits ? nhits : 1) * sizeof(HitWin));
    if (!merged) tsm_die("oom");
    int nm = 0;
    for (int i = 0; i < nhits; i++) {
        if (nm > 0 && hw[i].a <= merged[nm - 1].b) {
            if (hw[i].b > merged[nm - 1].b) merged[nm - 1].b = hw[i].b;
            merged[nm - 1].last_idx = hw[i].last_idx;
        } else {
            merged[nm++] = hw[i];
        }
    }
    long target_len = py_round_l((double)n * alpha);
    double *out = calloc((size_t)(target_len ? target_len : 1), sizeof(double));
    if (!out) tsm_die("oom");
    long *placed_a = malloc((size_t)(nm ? nm : 1) * sizeof(long));
    long *placed_b = malloc((size_t)(nm ? nm : 1) * sizeof(long));
    if (!placed_a || !placed_b) tsm_die("oom");
    for (int k = 0; k < nm; k++) {
        long c = py_round_l(song_rel_s[merged[k].first_idx] * sr);
        long out_a = c - (merged[k].hs - merged[k].a);
        long out_b = out_a + (merged[k].b - merged[k].a);
        long sa = merged[k].a, sb = merged[k].b;
        if (out_a < 0) { sa += -out_a; out_a = 0; }
        if (out_b > target_len) { sb -= out_b - target_len; out_b = target_len; }
        if (out_b > out_a && sb > sa)
            memcpy(out + out_a, y + sa, (size_t)(sb - sa) * sizeof(double));
        placed_a[k] = out_a;
        placed_b[k] = out_b;
    }
    GapRec *gaps = malloc((size_t)(nm + 2) * sizeof(GapRec));
    if (!gaps) tsm_die("oom");
    int ng = 0;
    for (int k = 0; k <= nm; k++) {
        long in_a = (k == 0) ? 0 : merged[k - 1].b;
        long in_b = (k == nm) ? (long)n : merged[k].a;
        long out_a = (k == 0) ? 0 : placed_b[k - 1];
        long out_b = (k == nm) ? target_len : placed_a[k];
        if (in_b <= in_a || out_b <= out_a) continue;
        double ga = (double)(out_b - out_a) / (double)(in_b - in_a);
        int kind = (k == 0) ? 0 : (k == nm) ? 2 : 1;
        int word_idx = -1;
        if (kind == 1) word_idx = merged[k - 1].last_idx;
        else if (kind == 2) word_idx = merged[nm - 1].last_idx;
        int flag = 0;
        if (guard_on && kind != 0) {
            if (ga < guard) flag = 2;
            else if (ga < opguard) flag = 1;
        }
        if (flag == 2) {
            long slot = out_b - out_a;
            long avail = in_b - in_a;
            long take = slot < avail ? slot : avail;
            memcpy(out + out_a, y + in_a, (size_t)take * sizeof(double));
        } else {
            const double *pre = NULL;
            size_t n_pre = 0;
            double *pre_buf = NULL;
            if (in_a > 0) {
                long ps = in_a - lookback; if (ps < 0) ps = 0;
                n_pre = (size_t)(in_a - ps);
                pre_buf = malloc(n_pre * sizeof(double));
                if (!pre_buf) tsm_die("oom");
                memcpy(pre_buf, y + ps, n_pre * sizeof(double));
                pre = pre_buf;
            }
            size_t ls;
            double *seg = stretch_gap(y + in_a, (size_t)(in_b - in_a), ga, pre, n_pre, &ls);
            long slot = out_b - out_a;
            long take = (long)ls < slot ? (long)ls : slot;
            if (take > 0) memcpy(out + out_a, seg, (size_t)take * sizeof(double));
            free(seg);
            free(pre_buf);
        }
        gaps[ng++] = (GapRec){ ng, kind, ga, py_round(ga * 1000.0) / 1000.0,
                               in_a, in_b, out_a, out_b, flag, word_idx };
    }
    double worst = 0.0;
    double *cerr = malloc((size_t)(nhits ? nhits : 1) * sizeof(double));
    if (!cerr) tsm_die("oom");
    for (int i = 0; i < nhits; i++) {
        long hs = py_round_l(hits_s[i] * sr);
        long ws = hs - g; if (ws < 0) ws = 0;
        long we = hs + g; if (we > (long)n) we = (long)n;
        long c = py_round_l(song_rel_s[i] * sr);
        long os = c - (hs - ws);
        for (long j = ws; j < we; j++) {
            long oj = os + (j - ws);
            if (oj < 0 || oj >= target_len) continue;
            double d = fabs(out[oj] - y[j]);
            if (d > worst) worst = d;
        }
        cerr[i] = (double)c / sr - song_rel_s[i];
    }
    free(hw);
    free(merged);
    free(placed_a);
    free(placed_b);
    M7Result r = { out, (size_t)target_len, gaps, ng, worst, cerr, nhits };
    return r;
}

void write_m7_json(const char *path, const M7Result *r, const char *take,
                  double alpha, int sr, double guard, double opguard,
                  int guard_on, char **words, int nwords, double secs)
{
    FILE *f = fopen(path, "w");
    if (!f) tsm_die("cannot open json report");
    fprintf(f, "{\n \"take\": \"%s\", \"alpha\": %.6g, \"sr\": %d,\n", take, alpha, sr);
    fprintf(f, " \"guard_hard\": %.3g, \"guard_op\": %.3g, \"guard_on\": %s,\n",
            guard, opguard, guard_on ? "true" : "false");
    fprintf(f, " \"out_len\": %zu, \"out_len_s\": %.3f, \"runtime_s\": %.3f,\n",
            r->out_n, (double)r->out_n / sr, secs);
    fprintf(f, " \"hit_max_abs_diff\": %.6g,\n \"hit_centre_err_s\": [", r->hit_max_abs_diff);
    for (int i = 0; i < r->nhits; i++)
        fprintf(f, "%s%.3f", i ? ", " : "", r->centre_err_s[i]);
    fprintf(f, "],\n \"gap_alphas\": [");
    for (int i = 0; i < r->ngaps; i++)
        fprintf(f, "%s%.3f", i ? ", " : "", r->gaps[i].alpha3);
    fprintf(f, "],\n \"gaps\": [\n");
    for (int i = 0; i < r->ngaps; i++) {
        GapRec *gp = &r->gaps[i];
        const char *kind = gp->kind == 0 ? "head" : gp->kind == 1 ? "inter" : "tail";
        const char *flag = gp->flag == 2 ? "hard" : gp->flag == 1 ? "warn" : "none";
        fprintf(f, "  {\"gap\": %d, \"kind\": \"%s\", \"alpha\": %.3f, "
                   "\"in_s\": [%.3f, %.3f], \"out_s\": [%.3f, %.3f], "
                   "\"flag\": \"%s\", \"word_idx\": %d",
                gp->gap_no, kind, gp->alpha3,
                (double)gp->in_a / sr, (double)gp->in_b / sr,
                (double)gp->out_a / sr, (double)gp->out_b / sr,
                flag, gp->word_idx);
        if (words && gp->word_idx >= 0 && gp->word_idx < nwords)
            fprintf(f, ", \"word\": \"%s\"", words[gp->word_idx]);
        fprintf(f, "}%s\n", i + 1 < r->ngaps ? "," : "");
    }
    fprintf(f, " ]\n}\n");
    fclose(f);
}