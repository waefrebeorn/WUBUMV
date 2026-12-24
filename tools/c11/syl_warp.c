/* syl_warp.c — per-syllable timing spline warp for lip sync, C11.
 *
 * Kills the basic assumptions of global warp:
 *  - NOT one ratio for the take: anchors at every syllable onset.
 *  - NOT linear between anchors: monotone cubic (Fritsch-Carlson PCHIP,
 *    1980) so speed eases in/out of every syllable, never overshoots,
 *    never runs time backwards. Ordinary cubic splines ring; linear
 *    segments jerk the mouth at every join.
 *  - NOT "warp can fix anything": every segment's playback speed
 *    (take seconds per song second) is checked against the usable band
 *    25%-300%. Per-syllable anchors make the wide band usable because
 *    extreme speed is spent inside one syllable (a held vowel can run
 *    300%, a consonant cluster 25%) instead of smearing the whole line.
 *    Segments outside the band are flagged BAD-SYLLABLE: cut away to an
 *    action take for exactly that span (same law as c11_tsm BAD-WORD).
 *  - NOT assumed anchor timing: --dtw proposes anchors by aligning the
 *    take's mouth-openness series to the song's vocal envelope series
 *    (openness is the measured signal; frame-diff is invalid, MV-2).
 *
 * Usage:
 *   syl_warp anchors.csv [--fps 24] [--out framemap.csv]
 *            [--min 0.25] [--max 3.0] [--warn-lo 0.5] [--warn-hi 2.0]
 *   syl_warp --dtw take_open.csv song_env.csv [--band 2.0] [--out anchors.csv]
 *   syl_warp --lyrics lyrics.csv [--out anchors.csv] [--lyric-tail 0.4]
 * lyrics.csv rows: song_start,song_end,take_start,take_end,word[,syllables]
 *   or onset-only song_start,take_start,word[,syllables]; syllable
 *   onsets split evenly inside each word span (proposal anchors).
 * anchors.csv rows: take_s,song_s[,label]  (strictly increasing both)
 * openness csv rows: t_s,value             (any rate; resampled 100 Hz)
 * framemap.csv rows: song_s,take_s,speed_pct  one per output frame
 * Exit: 0 ok (flags on stdout), 2 usage/IO, 3 anchors not monotone.
 * Build: cc -O2 -std=c11 -Wall -Wextra -o syl_warp syl_warp.c -lm
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXA 8192

typedef struct { double x, y; char label[64]; } Anchor;

/* ---- Fritsch-Carlson monotone cubic (PCHIP) ---- */
typedef struct { int n; double *x, *y, *d; } Pchip;

static int pchip_build(Pchip *p, const double *x, const double *y, int n) {
    p->n = n;
    p->x = malloc(sizeof(double) * n); p->y = malloc(sizeof(double) * n);
    p->d = malloc(sizeof(double) * n);
    if (!p->x || !p->y || !p->d) return -1;
    memcpy(p->x, x, sizeof(double) * n); memcpy(p->y, y, sizeof(double) * n);
    double *h = malloc(sizeof(double) * (n - 1));
    double *s = malloc(sizeof(double) * (n - 1));
    for (int i = 0; i < n - 1; i++) { h[i] = x[i+1]-x[i]; s[i] = (y[i+1]-y[i])/h[i]; }
    /* Fritsch-Butland weighted harmonic mean interior slopes */
    p->d[0] = s[0]; p->d[n-1] = s[n-2];
    for (int i = 1; i < n - 1; i++) {
        if (s[i-1] * s[i] <= 0) p->d[i] = 0;
        else {
            double w1 = 2*h[i] + h[i-1], w2 = h[i] + 2*h[i-1];
            p->d[i] = (w1 + w2) / (w1 / s[i-1] + w2 / s[i]);
        }
    }
    /* Fritsch-Carlson: pull (d_i/s, d_{i+1}/s) into radius-3 disk */
    for (int i = 0; i < n - 1; i++) {
        if (s[i] == 0) { p->d[i] = 0; p->d[i+1] = 0; continue; }
        double a = p->d[i] / s[i], b = p->d[i+1] / s[i];
        double r = hypot(a, b);
        if (r > 3.0) { double t = 3.0 / r; p->d[i] *= t; p->d[i+1] *= t; }
    }
    free(h); free(s);
    return 0;
}
static int seg_of(const Pchip *p, double t) {
    if (t <= p->x[0]) return 0;
    if (t >= p->x[p->n-1]) return p->n - 2;
    int lo = 0, hi = p->n - 1;
    while (hi - lo > 1) { int mid = (lo + hi) / 2; if (p->x[mid] <= t) lo = mid; else hi = mid; }
    return lo;
}
static double pchip_eval(const Pchip *p, double t) {
    int i = seg_of(p, t); double h = p->x[i+1] - p->x[i];
    double u = (t - p->x[i]) / h; if (u < 0) u = 0; if (u > 1) u = 1;
    double u2 = u*u, u3 = u2*u;
    return (2*u3-3*u2+1)*p->y[i] + (u3-2*u2+u)*h*p->d[i]
         + (-2*u3+3*u2)*p->y[i+1] + (u3-u2)*h*p->d[i+1];
}
static double pchip_deriv(const Pchip *p, double t) { /* dy/dx = speed */
    int i = seg_of(p, t); double h = p->x[i+1] - p->x[i];
    double u = (t - p->x[i]) / h; if (u < 0) u = 0; if (u > 1) u = 1;
    double u2 = u*u;
    return ((6*u2-6*u)*p->y[i] + (3*u2-4*u+1)*h*p->d[i]
          + (-6*u2+6*u)*p->y[i+1] + (3*u2-2*u)*h*p->d[i+1]) / h;
}

/* ---- CSV ---- */
static int read_anchors(const char *path, Anchor *a) {
    FILE *f = !strcmp(path, "-") ? stdin : fopen(path, "r"); if (!f) return -1;
    char line[256]; int n = 0;
    while (fgets(line, sizeof line, f) && n < MAXA) {
        if (line[0] == '#') continue;
        double tx, sx; char lab[64] = "";
        if (sscanf(line, " %lf , %lf , %63[^\n]", &tx, &sx, lab) < 2) continue;
        if (!isfinite(tx) || !isfinite(sx) || tx < 0 || sx < 0) continue;
        a[n].x = sx; a[n].y = tx; /* x=song time, y=take time */
        size_t ll = strlen(lab); while (ll && (lab[ll-1] == '\r' || lab[ll-1] == '\n' || lab[ll-1] == ' ')) lab[--ll] = 0;
        snprintf(a[n].label, 64, "%s", lab[0] ? lab : "-"); n++;
    }
    if (f != stdin) fclose(f);
    return n;
}
static int read_series(const char *path, double **t, double **v) {
    FILE *f = fopen(path, "r"); if (!f) return -1;
    int cap = 65536, n = 0;
    *t = malloc(sizeof(double)*cap); *v = malloc(sizeof(double)*cap);
    char line[256];
    while (fgets(line, sizeof line, f)) {
        double tt, vv;
        if (sscanf(line, " %lf , %lf", &tt, &vv) < 2) continue;
        if (!isfinite(tt) || !isfinite(vv) || tt < 0) continue;
        if (n && tt <= (*t)[n-1]) continue; /* duplicate/unsorted time */
        if (n == cap) { cap *= 2; *t = realloc(*t, sizeof(double)*cap); *v = realloc(*v, sizeof(double)*cap); }
        (*t)[n] = tt; (*v)[n] = vv; n++;
    }
    fclose(f); return n;
}
/* resample to 100 Hz, z-normalize */
static double *resample(const double *t, const double *v, int n, double t1, int m) {
    double *o = malloc(sizeof(double)*m); int j = 0;
    for (int i = 0; i < m; i++) {
        double tt = t1 * i / (m - 1);
        while (j < n - 2 && t[j+1] < tt) j++;
        double f = (t[j+1] > t[j]) ? (tt - t[j]) / (t[j+1] - t[j]) : 0;
        f = f < 0 ? 0 : (f > 1 ? 1 : f);
        o[i] = v[j] + f * (v[j+1] - v[j]);
    }
    double mu = 0; for (int i = 0; i < m; i++) mu += o[i]; mu /= m;
    double sd = 0; for (int i = 0; i < m; i++) sd += (o[i]-mu)*(o[i]-mu);
    sd = sqrt(sd / m); if (sd < 1e-9) sd = 1;
    for (int i = 0; i < m; i++) o[i] = (o[i] - mu) / sd;
    return o;
}
/* Sakoe-Chiba banded DTW; emits anchor every ~0.25 s of song time */
static double g_spacing = 0.25;
static int dtw_mode(const char *pa, const char *pb, double band_s, const char *out) {
    double *ta = NULL, *va = NULL, *tb = NULL, *vb = NULL;
    int na = read_series(pa, &ta, &va);
    if (na < 0) { fprintf(stderr, "cannot read series: %s\n", pa); return 2; }
    int nb = read_series(pb, &tb, &vb);
    if (nb < 0) {
        fprintf(stderr, "cannot read series: %s\n", pb);
        free(ta); free(va);
        return 2;
    }
    if (na < 4 || nb < 4) {
        fprintf(stderr, "series too short\n");
        free(ta); free(va); free(tb); free(vb);
        return 2;
    }
    double dur_a = ta[na-1], dur_b = tb[nb-1];
    int ma = (int)(dur_a * 100) + 1, mb = (int)(dur_b * 100) + 1;
    if (ma < 2 || mb < 2) {
        fprintf(stderr, "series too short\n");
        free(ta); free(va); free(tb); free(vb);
        return 2;
    }
    /* cost rows over song (mb) x take (ma), banded on scaled diagonal */
    if ((double)mb * ma > 4e8) {
        fprintf(stderr, "dtw series too long for memory (%.0f cells); split the take\n", (double)mb*ma);
        free(ta); free(va); free(tb); free(vb);
        return 2;
    }
    double *A = resample(ta, va, na, dur_a, ma);
    double *B = resample(tb, vb, nb, dur_b, mb);
    int band = (int)(band_s * 100);
    float *cost = malloc(sizeof(float) * (size_t)mb * ma);
    signed char *step = malloc((size_t)mb * ma);
    if (!A || !B || !cost || !step) {
        fprintf(stderr, "dtw out of memory\n");
        free(ta); free(va); free(tb); free(vb); free(A); free(B); free(cost); free(step);
        return 2;
    }
    for (long i = 0; i < (long)mb * ma; i++) cost[i] = 1e30f;
    for (int i = 0; i < mb; i++) {
        int jc = (int)((double)i * (ma - 1) / (mb - 1));
        int j0 = jc - band < 0 ? 0 : jc - band, j1 = jc + band >= ma ? ma - 1 : jc + band;
        for (int j = j0; j <= j1; j++) {
            double c = (B[i] - A[j]) * (B[i] - A[j]);
            if (i == 0 && j == 0) { cost[0] = (float)c; step[0] = 0; continue; }
            float best = 1e30f; signed char bs = 0;
            if (i > 0 && j > 0 && cost[(long)(i-1)*ma+j-1] < best) { best = cost[(long)(i-1)*ma+j-1]; bs = 0; }
            if (i > 0 && cost[(long)(i-1)*ma+j] + 0.01f < best) { best = cost[(long)(i-1)*ma+j] + 0.01f; bs = 1; }
            if (j > 0 && cost[(long)i*ma+j-1] + 0.01f < best) { best = cost[(long)i*ma+j-1] + 0.01f; bs = 2; }
            cost[(long)i*ma+j] = best + (float)c; step[(long)i*ma+j] = bs;
        }
    }
    /* backtrack */
    int cap = mb + ma, np = 0;
    int *pi = malloc(sizeof(int)*cap), *pj = malloc(sizeof(int)*cap);
    if (!pi || !pj) {
        fprintf(stderr, "dtw out of memory\n");
        free(ta); free(va); free(tb); free(vb); free(A); free(B);
        free(cost); free(step); free(pi); free(pj);
        return 2;
    }
    int i = mb - 1, j = ma - 1;
    while (i > 0 || j > 0) {
        pi[np] = i; pj[np] = j; np++;
        signed char s = step[(long)i*ma+j];
        if (s == 0) { i--; j--; } else if (s == 1) i--; else j--;
        i = i < 0 ? 0 : i; j = j < 0 ? 0 : j;
    }
    pi[np] = 0; pj[np] = 0; np++;
    FILE *o = out ? fopen(out, "w") : stdout;
    if (!o) {
        free(ta); free(va); free(tb); free(vb); free(A); free(B);
        free(cost); free(step); free(pi); free(pj);
        return 2;
    }
    double last = -1, last_take = -1; int emitted = 0;
    for (int k = np - 1; k >= 0; k--) {
        double song = pi[k] / 100.0, take = pj[k] / 100.0;
        /* plateau in DTW path = mouth held; emitting it would break
         * strict monotonicity, so skip non-advancing take times */
        if ((k == np - 1 || k == 0 || song - last >= g_spacing) && take > last_take && song > last) {
            fprintf(o, "%.3f,%.3f,dtw\n", take, song); last = song; last_take = take; emitted++;
        }
    }
    if (out) fclose(o);
    double path_cost = cost[(long)(mb-1)*ma+ma-1];
    free(pi); free(pj); free(step); free(cost); free(A); free(B);
    free(ta); free(va); free(tb); free(vb);
    printf("dtw: %d anchors proposed (band %.2fs), path cost %.1f\n",
           emitted, band_s, path_cost);
    return 0;
}

/* ---- lyric anchors ----
 * Per-syllable anchors from lyric word timings, the input the
 * workflow always assumed but no tool produced. Two row forms:
 *   song_start,song_end,take_start,take_end,word[,syllables]
 *   song_start,take_start,word[,syllables]   (span = to next word;
 *                                             last word --lyric-tail)
 * Each word span is split into syllables (vowel-group heuristic,
 * silent-e and consonant+le handled; explicit count overrides) and
 * syllable onsets are spaced evenly inside the span in both song
 * and take time. Even spacing is a proposal, not a measurement:
 * consonant clusters steal time from the vowel. The output header
 * says so, and anchors closer than 30 ms are dropped and counted
 * rather than emitted as speed spikes. */
typedef struct {
    double s0, s1, t0, t1;
    char word[64];
    int syl_override, has_span;
} LyricWord;

static int is_vowel_at(const char *w, int i) {
    char c = w[i];
    if (c >= 'A' && c <= 'Z') c = (char)(c - 'A' + 'a');
    if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') return 1;
    if (c == 'y' && i > 0) { /* y is a vowel only after a consonant */
        char p = w[i-1];
        if (p >= 'A' && p <= 'Z') p = (char)(p - 'A' + 'a');
        return !(p == 'a' || p == 'e' || p == 'i' || p == 'o' || p == 'u' || p == 'y');
    }
    return 0;
}
static char lower_of(char c) { return (c >= 'A' && c <= 'Z') ? (char)(c - 'A' + 'a') : c; }

/* Split word into syllable strings; returns count (>=1). */
static int split_syllables(const char *word, char parts[][32], int max_parts) {
    int len = (int)strlen(word);
    if (len == 0) { snprintf(parts[0], 32, "-"); return 1; }
    int gstart[32], gend[32], ng = 0;
    for (int i = 0; i < len && ng < 32;) {
        if (!is_vowel_at(word, i)) { i++; continue; }
        int j = i;
        while (j + 1 < len && is_vowel_at(word, j + 1)) j++;
        gstart[ng] = i; gend[ng] = j; ng++;
        i = j + 1;
    }
    if (ng > 1) { /* silent final e, unless consonant+le ("syllable") */
        int last = ng - 1;
        int consonant_le = len >= 3 && lower_of(word[len-1]) == 'e'
            && lower_of(word[len-2]) == 'l' && !is_vowel_at(word, len - 3);
        if (gstart[last] == gend[last] && gend[last] == len - 1
            && lower_of(word[len-1]) == 'e' && !consonant_le)
            ng--;
    }
    if (ng <= 1) { snprintf(parts[0], 32, "%.31s", word); return 1; }
    if (ng > max_parts) ng = max_parts;
    int bounds[33];
    bounds[0] = 0; bounds[ng] = len;
    for (int k = 1; k < ng; k++) {
        int cs = gend[k-1] + 1, ce = gstart[k]; /* consonant span */
        int span = ce - cs, b;
        if (span <= 1) b = cs; /* onset of next syllable (or hiatus) */
        else {
            /* keep onset clusters together: beau-ti-ful, syl-la-ble */
            char c1 = lower_of(word[ce-2]), c2 = lower_of(word[ce-1]);
            int cluster = (c2 == 'l' || c2 == 'r')
                && strchr("bcdfgkpt", c1) != NULL;
            if (!cluster && span >= 2) {
                char d1 = lower_of(word[ce-2]);
                cluster = (d1 == 's' || d1 == 'c' || d1 == 't' || d1 == 'p' || d1 == 'w')
                    && c2 == 'h';
            }
            b = cluster ? ce - 2 : cs + 1;
        }
        bounds[k] = b;
    }
    for (int k = 0; k < ng; k++) {
        int n = bounds[k+1] - bounds[k];
        if (n > 31) n = 31;
        memcpy(parts[k], word + bounds[k], (size_t)n);
        parts[k][n] = 0;
        if (!parts[k][0]) snprintf(parts[k], 32, "%.27s#%d", word, (k + 1) % 100);
    }
    return ng;
}

static int lyrics_mode(const char *path, const char *out, double tail_s) {
    FILE *f = !strcmp(path, "-") ? stdin : fopen(path, "r");
    if (!f) { fprintf(stderr, "cannot read lyrics: %s\n", path); return 2; }
    int cap = 256, n = 0, skipped = 0;
    LyricWord *w = malloc(sizeof(LyricWord) * (size_t)cap);
    if (!w) return 2;
    char line[512];
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '#' || line[0] == '\n' || line[0] == '\r') continue;
        double a, b, c, d; char word[64] = ""; int syl = 0;
        int got = sscanf(line, " %lf , %lf , %lf , %lf , %63[^,\r\n] , %d",
                         &a, &b, &c, &d, word, &syl);
        LyricWord lw;
        memset(&lw, 0, sizeof lw);
        if (got >= 5) {
            lw.s0 = a; lw.s1 = b; lw.t0 = c; lw.t1 = d; lw.has_span = 1;
        } else {
            got = sscanf(line, " %lf , %lf , %63[^,\r\n] , %d", &a, &b, word, &syl);
            if (got < 3) { skipped++; continue; }
            lw.s0 = a; lw.t0 = b; lw.has_span = 0;
        }
        if (!isfinite(lw.s0) || !isfinite(lw.t0) || lw.s0 < 0 || lw.t0 < 0
            || (lw.has_span && (!isfinite(lw.s1) || !isfinite(lw.t1)
                                || lw.s1 <= lw.s0 || lw.t1 <= lw.t0))
            || syl < 0 || syl > 16) { skipped++; continue; }
        size_t wl = strlen(word);
        while (wl && (word[wl-1] == ' ' || word[wl-1] == '\r')) word[--wl] = 0;
        if (!word[0]) { skipped++; continue; }
        snprintf(lw.word, 64, "%s", word);
        lw.syl_override = syl;
        if (n == cap) {
            cap *= 2;
            LyricWord *nw2 = realloc(w, sizeof(LyricWord) * (size_t)cap);
            if (!nw2) { free(w); return 2; }
            w = nw2;
        }
        w[n++] = lw;
    }
    if (f != stdin) fclose(f);
    if (n < 1) { fprintf(stderr, "no lyric words parsed in %s\n", path); free(w); return 2; }
    int clamped = 0;
    for (int i = 0; i < n; i++) {
        if (i > 0 && (w[i].s0 <= w[i-1].s0 || w[i].t0 <= w[i-1].t0)) {
            fprintf(stderr, "lyric words not increasing at \"%s\": "
                            "time must not run backwards\n", w[i].word);
            free(w); return 3;
        }
        if (!w[i].has_span) {
            w[i].s1 = (i + 1 < n) ? w[i+1].s0 : w[i].s0 + tail_s;
            w[i].t1 = (i + 1 < n) ? w[i+1].t0 : w[i].t0 + tail_s;
        } else if (i + 1 < n && (w[i].s1 > w[i+1].s0 || w[i].t1 > w[i+1].t0)) {
            if (w[i].s1 > w[i+1].s0) w[i].s1 = w[i+1].s0;
            if (w[i].t1 > w[i+1].t0) w[i].t1 = w[i+1].t0;
            clamped++;
            if (w[i].s1 <= w[i].s0 || w[i].t1 <= w[i].t0) {
                fprintf(stderr, "lyric word \"%s\" span swallowed by next word\n", w[i].word);
                free(w); return 3;
            }
        }
    }
    FILE *o = out ? fopen(out, "w") : stdout;
    if (!o) { free(w); return 2; }
    fprintf(o, "# lyric anchors: even syllable split inside word spans"
               " -- proposal, verify against mouth/envelope\n");
    double last_song = -1e9, last_take = -1e9;
    int emitted = 0, dropped = 0, total_syl = 0;
    for (int i = 0; i < n; i++) {
        char parts[16][32];
        int k = split_syllables(w[i].word, parts, 16);
        if (w[i].syl_override > 0) k = w[i].syl_override;
        total_syl += k;
        for (int j = 0; j < k; j++) {
            double frac = (double)j / k;
            double song = w[i].s0 + (w[i].s1 - w[i].s0) * frac;
            double take = w[i].t0 + (w[i].t1 - w[i].t0) * frac;
            if (emitted && (song - last_song < 0.03 || take - last_take < 0.03)) {
                dropped++; continue;
            }
            char label[64];
            if (w[i].syl_override > 0 && k > 1)
                snprintf(label, 64, "%.59s#%d", w[i].word, (j + 1) % 100);
            else
                snprintf(label, 64, "%s", k > 1 ? parts[j] : w[i].word);
            fprintf(o, "%.3f,%.3f,%s\n", take, song, label);
            last_song = song; last_take = take; emitted++;
        }
    }
    if (w[n-1].s1 - last_song >= 0.03 && w[n-1].t1 - last_take >= 0.03) {
        fprintf(o, "%.3f,%.3f,end\n", w[n-1].t1, w[n-1].s1);
        emitted++;
    } else dropped++;
    if (out) fclose(o);
    fprintf(out ? stdout : stderr,
            "lyrics: %d words, %d syllables, %d anchors emitted, "
            "%d dropped (<30 ms spacing), %d skipped rows, %d clamped spans\n",
            n, total_syl, emitted, dropped, skipped, clamped);
    free(w);
    return emitted >= 2 ? 0 : 2;
}

int main(int argc, char **argv) {
    double fps = 24, vmin = 0.25, vmax = 3.0, wlo = 0.5, whi = 2.0, band = 2.0, lyric_tail = 0.4;
    const char *out = NULL, *in = NULL, *dtw_b = NULL; int dtw = 0, strict = 0, json = 0, lyrics = 0; const char *ff = NULL;
    for (int i = 1; i < argc; i++) {
        const char *arg = argv[i];
        if (!strcmp(arg, "--help")) {
            puts("usage: syl_warp anchors.csv [--fps N] [--min F] [--max F] [--warn-lo F] [--warn-hi F]\n"
                 "                    [--out map.csv] [--strict] [--json] [--ffmpeg FILE]\n"
                 "       syl_warp --dtw take_open.csv song_env.csv [--band S] [--spacing S] [--out anchors.csv]\n"
                 "       syl_warp --lyrics lyrics.csv [--out anchors.csv] [--lyric-tail S]\n"
                 "\n"
                 "options:\n"
                 "  --fps N        output frame rate, default 24 (0 < N <= 240)\n"
                 "  --min F        usable speed floor, default 0.25\n"
                 "  --max F        usable speed ceiling, default 3.0\n"
                 "  --warn-lo F    warn below this speed, default 0.5\n"
                 "  --warn-hi F    warn above this speed, default 2.0\n"
                 "  --out FILE     framemap.csv in anchors mode; anchors.csv with --dtw/--lyrics\n"
                 "  --strict       exit 4 if any BAD-SYLLABLE span is found\n"
                 "  --json         print one JSON summary object and nothing else\n"
                 "  --ffmpeg FILE  write setpts expression, take_s -> song_s (ffmpeg-ready)\n"
                 "  --dtw          propose anchors from openness + envelope series\n"
                 "  --band S       DTW Sakoe-Chiba band in seconds, default 2.0\n"
                 "  --spacing S    DTW anchor spacing in seconds, default 0.25\n"
                 "  --lyrics       build anchors from lyric word timings\n"
                 "  --lyric-tail S tail seconds for a final onset-only word, default 0.4\n"
                 "  --version      print version\n"
                 "exit: 0 ok, 2 usage/IO, 3 anchors not increasing, 4 --strict BAD-SYLLABLE");
            return 0;
        }
        else if (!strcmp(arg, "--version")) { printf("syl_warp 1.1\n"); return 0; }
        else if (!strcmp(arg, "--dtw")) dtw = 1;
        else if (!strcmp(arg, "--lyrics")) lyrics = 1;
        else if (!strcmp(arg, "--strict")) strict = 1;
        else if (!strcmp(arg, "--json")) json = 1;
        else if (!strcmp(arg, "--fps") || !strcmp(arg, "--min") || !strcmp(arg, "--max")
                 || !strcmp(arg, "--warn-lo") || !strcmp(arg, "--warn-hi")
                 || !strcmp(arg, "--band") || !strcmp(arg, "--spacing")
                 || !strcmp(arg, "--out") || !strcmp(arg, "--lyric-tail")
                 || !strcmp(arg, "--ffmpeg")) {
            if (i + 1 >= argc) { fprintf(stderr, "%s needs a value\n", arg); return 2; }
            const char *val = argv[++i];
            if (!strcmp(arg, "--fps")) fps = atof(val);
            else if (!strcmp(arg, "--min")) vmin = atof(val);
            else if (!strcmp(arg, "--max")) vmax = atof(val);
            else if (!strcmp(arg, "--warn-lo")) wlo = atof(val);
            else if (!strcmp(arg, "--warn-hi")) whi = atof(val);
            else if (!strcmp(arg, "--band")) band = atof(val);
            else if (!strcmp(arg, "--spacing")) g_spacing = atof(val);
            else if (!strcmp(arg, "--out")) out = val;
            else if (!strcmp(arg, "--lyric-tail")) lyric_tail = atof(val);
            else ff = val;
        }
        else if (arg[0] == '-' && arg[1]) { fprintf(stderr, "unknown option: %s\n", arg); return 2; }
        else if (!in) in = arg;
        else if (!dtw_b) dtw_b = arg;
        else { fprintf(stderr, "unexpected: %s\n", arg); return 2; }
    }
    if (!(lyric_tail > 0 && lyric_tail <= 5)) { fprintf(stderr, "invalid --lyric-tail\n"); return 2; }
    if (wlo < vmin) wlo = vmin;
    if (whi > vmax) whi = vmax;
    if (!isfinite(fps) || !(fps > 0 && fps <= 240)
        || !isfinite(vmin) || !isfinite(vmax) || !(vmin > 0 && vmin < vmax)
        || !isfinite(wlo) || !isfinite(whi) || !(wlo < whi)
        || !isfinite(band) || !(band > 0 && band <= 600)
        || !isfinite(g_spacing) || !(g_spacing > 0 && g_spacing <= 10))
        { fprintf(stderr, "invalid numeric option (fps/band/min/max/warn/spacing)\n"); return 2; }
    if (lyrics) {
        if (!in || dtw_b) { fprintf(stderr, "usage: syl_warp --lyrics lyrics.csv [--out anchors.csv]\n"); return 2; }
        return lyrics_mode(in, out, lyric_tail);
    }
    if (dtw) {
        if (!in || !dtw_b) { fprintf(stderr, "usage: syl_warp --dtw take_open.csv song_env.csv [--out anchors.csv]\n"); return 2; }
        return dtw_mode(in, dtw_b, band, out);
    }
    if (!in) { fprintf(stderr, "usage: syl_warp anchors.csv [--fps 24] [--out framemap.csv]\n"); return 2; }
    Anchor *a = malloc(sizeof(Anchor) * MAXA);
    int n = read_anchors(in, a);
    if (n < 2) { fprintf(stderr, "need >=2 anchors in %s\n", in); return 2; }
    for (int i = 1; i < n; i++)
        if (a[i].x <= a[i-1].x || a[i].y <= a[i-1].y) {
            fprintf(stderr, "anchors not strictly increasing at row %d (%s): time must not run backwards\n", i+1, a[i].label);
            return 3;
        }
    double *xs = malloc(sizeof(double)*n), *ys = malloc(sizeof(double)*n);
    for (int i = 0; i < n; i++) { xs[i] = a[i].x; ys[i] = a[i].y; }
    Pchip p; if (pchip_build(&p, xs, ys, n)) return 2;
    /* Band-limit node slopes: easing between a 300% syllable and a 25%
     * neighbour otherwise spikes instantaneous speed far outside the
     * band (measured 509% on the fixture). Clamp slopes into the band,
     * then shrink segment slopes until sampled derivative is in band
     * wherever the secant itself is in band. */
    for (int i = 0; i < n; i++) p.d[i] = p.d[i] < vmin ? vmin : (p.d[i] > vmax ? vmax : p.d[i]);
    for (int pass = 0; pass < 40; pass++) {
        int changed = 0;
        for (int i = 0; i < n - 1; i++) {
            double secant = (ys[i+1]-ys[i]) / (xs[i+1]-xs[i]);
            if (secant < vmin || secant > vmax) continue; /* BAD: flagged, not hidden */
            for (int k = 0; k <= 16; k++) {
                double d = pchip_deriv(&p, xs[i] + (xs[i+1]-xs[i]) * k / 16.0);
                if (d > vmax) { p.d[i] *= 0.9; p.d[i+1] *= 0.9; changed = 1; break; }
                if (d < vmin) { p.d[i] = p.d[i]*0.9 + secant*0.1; p.d[i+1] = p.d[i+1]*0.9 + secant*0.1; changed = 1; break; }
            }
        }
        if (!changed) break;
    }
    /* re-impose Fritsch-Carlson disk: band-limiting must never break
     * monotonicity (measured -10% speed before this pass) */
    for (int i = 0; i < n - 1; i++) {
        double secant = (ys[i+1]-ys[i]) / (xs[i+1]-xs[i]);
        double a = p.d[i]/secant, b = p.d[i+1]/secant, r = hypot(a,b);
        if (r > 3.0) { double t = 3.0/r; p.d[i] *= t; p.d[i+1] *= t; }
        if (p.d[i] < 0) p.d[i] = 0;
    }
    if (p.d[n-1] < 0) p.d[n-1] = 0;

    int bad = 0, warn = 0; double gmin = 1e9, gmax = 0;
    if (!json) printf("syllable  song_span        take_span        speed%%   verdict\n");
    for (int i = 0; i < n - 1; i++) {
        double secant = (ys[i+1]-ys[i]) / (xs[i+1]-xs[i]);
        /* exact extrema: derivative is quadratic in u; check ends + vertex */
        double lo = 1e9, hi = 0;
        double cand[3] = {0.0, 1.0, -1.0};
        { double h = xs[i+1]-xs[i], sec = (ys[i+1]-ys[i])/h;
          double A = 6*sec - 3*(p.d[i]+p.d[i+1]), B = -6*sec + 4*p.d[i] + 2*p.d[i+1];
          if (fabs(A) > 1e-12) { double u = -B/(2*A); if (u > 0 && u < 1) cand[2] = u; } }
        for (int k = 0; k < 3; k++) { if (cand[k] < 0) continue;
            double d = pchip_deriv(&p, xs[i] + (xs[i+1]-xs[i]) * cand[k]);
            lo = d < lo ? d : lo; hi = d > hi ? d : hi; }
        gmin = lo < gmin ? lo : gmin; gmax = hi > gmax ? hi : gmax;
        const char *v = "ok";
        if (secant < vmin || secant > vmax || lo < vmin*0.67 || hi > vmax*1.5) { v = "BAD-SYLLABLE cut away"; bad++; }
        else if (secant < wlo || secant > whi || lo < vmin || hi > vmax) { v = "warn: easing peak"; warn++; }
        if (!json) printf("%-9s %6.3f-%6.3f  %6.3f-%6.3f  %6.1f  [%5.1f..%5.1f] %s\n",
               a[i].label, xs[i], xs[i+1], ys[i], ys[i+1], secant*100, lo*100, hi*100, v);
    }
    if (!json) {
        printf("anchors %d | speed range %.1f%%..%.1f%% | warn %d | BAD-SYLLABLE %d\n",
               n, gmin*100, gmax*100, warn, bad);
        if (bad) printf("verdict: %d syllable(s) outside %.0f%%-%.0f%% — do not warp them; cut to action take for those spans\n",
                        bad, vmin*100, vmax*100);
        else printf("verdict: warp usable across %.0f%%-%.0f%% band with per-syllable easing\n", vmin*100, vmax*100);
    }

    if (json) printf("{\"anchors\":%d,\"speed_min_pct\":%.2f,\"speed_max_pct\":%.2f,\"warn\":%d,\"bad\":%d}\n", n, gmin*100, gmax*100, warn, bad);
    if (out) {
        FILE *o = fopen(out, "w"); if (!o) return 2;
        fprintf(o, "song_s,take_s,speed_pct\n");
        int frames = (int)((xs[n-1] - xs[0]) * fps) + 1;
        for (int f = 0; f < frames; f++) {
            double t = xs[0] + f / fps;
            fprintf(o, "%.4f,%.4f,%.2f\n", t, pchip_eval(&p, t), pchip_deriv(&p, t)*100);
        }
        fclose(o);
        if (!json) printf("framemap: %d frames at %.0f fps -> %s\n", frames, fps, out);
    }
    if (ff) { FILE *o = fopen(ff, "w"); if (!o) return 2;
        /* setpts maps input T (take_s) to output pts (song_s), which is
         * the inverse of the anchor spline. Emit the inverted piecewise
         * anchors only: ffmpeg has no comment syntax for expression files. */
        fprintf(o, "(if(lt(T,%.4f),%.4f,", ys[0], xs[0]);
        for (int i = 0; i < n - 1; i++)
            fprintf(o, "if(lt(T,%.4f),%.4f+(T-%.4f)*%.6f,",
                    ys[i+1], xs[i], ys[i], (xs[i+1]-xs[i])/(ys[i+1]-ys[i]));
        fprintf(o, "%.4f", xs[n-1]);
        for (int i = 0; i < n; i++) fprintf(o, ")");
        fprintf(o, ")/TB\n"); fclose(o);
        if (!json) printf("ffmpeg setpts expression (take_s -> song_s) -> %s\n", ff); }
    free(a); free(xs); free(ys); free(p.x); free(p.y); free(p.d);
    return (strict && bad) ? 4 : 0;
}
