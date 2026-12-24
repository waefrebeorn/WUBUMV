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
    double *ta, *va, *tb, *vb;
    int na = read_series(pa, &ta, &va), nb = read_series(pb, &tb, &vb);
    if (na < 4 || nb < 4) { fprintf(stderr, "series too short\n"); return 2; }
    double dur_a = ta[na-1], dur_b = tb[nb-1];
    int ma = (int)(dur_a * 100) + 1, mb = (int)(dur_b * 100) + 1;
    double *A = resample(ta, va, na, dur_a, ma);
    double *B = resample(tb, vb, nb, dur_b, mb);
    int band = (int)(band_s * 100);
    /* cost rows over song (mb) x take (ma), banded on scaled diagonal */
    if ((double)mb * ma > 4e8) { fprintf(stderr, "dtw series too long for memory (%.0f cells); split the take\n", (double)mb*ma); return 2; }
    float *cost = malloc(sizeof(float) * (size_t)mb * ma);
    signed char *step = malloc((size_t)mb * ma);
    if (!cost || !step) { fprintf(stderr, "dtw out of memory\n"); return 2; }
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
    int i = mb - 1, j = ma - 1;
    while (i > 0 || j > 0) {
        pi[np] = i; pj[np] = j; np++;
        signed char s = step[(long)i*ma+j];
        if (s == 0) { i--; j--; } else if (s == 1) i--; else j--;
        i = i < 0 ? 0 : i; j = j < 0 ? 0 : j;
    }
    pi[np] = 0; pj[np] = 0; np++;
    FILE *o = out ? fopen(out, "w") : stdout;
    if (!o) return 2;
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
    printf("dtw: %d anchors proposed (band %.2fs), path cost %.1f\n",
           emitted, band_s, cost[(long)(mb-1)*ma+ma-1]);
    return 0;
}

int main(int argc, char **argv) {
    double fps = 24, vmin = 0.25, vmax = 3.0, wlo = 0.5, whi = 2.0, band = 2.0;
    const char *out = NULL, *in = NULL, *dtw_b = NULL; int dtw = 0, strict = 0, json = 0; const char *ff = NULL;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--help")) { printf("syl_warp anchors.csv [--fps N] [--min F] [--max F] [--out map.csv]\n       syl_warp --dtw take_open.csv song_env.csv [--band S] [--out anchors.csv]\n"); return 0; }
        else if (!strcmp(argv[i], "--version")) { printf("syl_warp 1.1\n"); return 0; }
        if (!strcmp(argv[i], "--fps") && i+1 < argc) fps = atof(argv[++i]);
        else if (!strcmp(argv[i], "--min") && i+1 < argc) vmin = atof(argv[++i]);
        else if (!strcmp(argv[i], "--max") && i+1 < argc) vmax = atof(argv[++i]);
        else if (!strcmp(argv[i], "--warn-lo") && i+1 < argc) wlo = atof(argv[++i]);
        else if (!strcmp(argv[i], "--warn-hi") && i+1 < argc) whi = atof(argv[++i]);
        else if (!strcmp(argv[i], "--band") && i+1 < argc) band = atof(argv[++i]);
        else if (!strcmp(argv[i], "--spacing") && i+1 < argc) g_spacing = atof(argv[++i]);
        else if (!strcmp(argv[i], "--out") && i+1 < argc) out = argv[++i];
        else if (!strcmp(argv[i], "--dtw")) dtw = 1;
        else if (!strcmp(argv[i], "--strict")) strict = 1;
        else if (!strcmp(argv[i], "--json")) json = 1;
        else if (!strcmp(argv[i], "--ffmpeg") && i+1 < argc) ff = argv[++i];
        else if (!in) in = argv[i];
        else if (!dtw_b) dtw_b = argv[i];
        else { fprintf(stderr, "unexpected: %s\n", argv[i]); return 2; }
    }
    if (!(fps > 0 && fps <= 240) || !(vmin > 0 && vmin < vmax) || !(wlo >= vmin && whi <= vmax && wlo < whi) || !(band > 0)) { fprintf(stderr, "invalid numeric option (fps/band/min/max/warn)\n"); return 2; }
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
    printf("syllable  song_span        take_span        speed%%   verdict\n");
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
        printf("%-9s %6.3f-%6.3f  %6.3f-%6.3f  %6.1f  [%5.1f..%5.1f] %s\n",
               a[i].label, xs[i], xs[i+1], ys[i], ys[i+1], secant*100, lo*100, hi*100, v);
    }
    printf("anchors %d | speed range %.1f%%..%.1f%% | warn %d | BAD-SYLLABLE %d\n",
           n, gmin*100, gmax*100, warn, bad);
    if (bad) printf("verdict: %d syllable(s) outside %.0f%%-%.0f%% — do not warp them; cut to action take for those spans\n",
                    bad, vmin*100, vmax*100);
    else printf("verdict: warp usable across %.0f%%-%.0f%% band with per-syllable easing\n", vmin*100, vmax*100);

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
        printf("framemap: %d frames at %.0f fps -> %s\n", frames, fps, out);
    }
    if (ff) { FILE *o = fopen(ff, "w"); if (!o) return 2;
        fprintf(o, "# setpts expression: take_time(song_time) piecewise over anchors\n");
        for (int i = 0; i < n - 1; i++) fprintf(o, "if(between(T,%.4f,%.4f),%.4f+(T-%.4f)*%.6f,", xs[i], xs[i+1], ys[i], xs[i], (ys[i+1]-ys[i])/(xs[i+1]-xs[i]));
        fprintf(o, "%.4f", ys[n-1]); for (int i = 0; i < n - 1; i++) fprintf(o, ")"); fprintf(o, "\n"); fclose(o);
        printf("ffmpeg setpts expression -> %s\n", ff); }
    free(a); free(xs); free(ys); free(p.x); free(p.y); free(p.d);
    return (strict && bad) ? 4 : 0;
}
