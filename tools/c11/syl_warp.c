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
 * anchors.csv rows: take_s,song_s[,label[,type]]
 *   type = syllable (default) | gap | hold | cut, the segment STARTING
 *   at that anchor. Gap = breath/dead time between syllables, solved
 *   by TIME MORPHING ONLY (user verdicts 2026-12-24: jump cut "noooo",
 *   crossfade "FADE EWWW"): a smooth plateau speed ramp through
 *   the gap footage -- ease in near natural speed, fast (or slow)
 *   through the middle of the dead time, ease back out. No cut, no
 *   fade, no ghost, no freeze. Secant band 25%-200% default (peak
 *   ~243% mid-gap); planners borrow song time from the previous
 *   syllable's tail so a zero song gap still gets ramp room without
 *   moving any syllable onset, then (only if the tail is not
 *   enough) from the next syllable's head, capped at 120 ms
 *   because that delays its onset. In-band segments under
 *   --slow-floor (default 0.40) are flagged SLOW-SYLLABLE/SLOW-GAP
 *   (warn only, strict does not refuse: x0.25 feels too slow, user
 *   2026-12-24; render_retime synthesizes SLERM >=8x frames there,
 *   syllable_sync borrows neighbour take footage first). An easing
 *   trough under the floor with an in-floor secant is noted as
 *   slow-trough. --peak-refuse turns an easing
 *   peak past --max (default 300%) inside an in-band syllable from
 *   warn into BAD-SYLLABLE. Hold = song time on one take frame
 *   (dy=0, only when there is literally no dead footage, --hold-max).
 *   Cut = legacy jump cut: parsed, counted BAD-GAP, strict refuses;
 *   replan it as a time-morph gap. Syllable runs keep monotone-cubic
 *   easing; easing does not cross a gap/hold/cut boundary.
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

enum { SEG_SYLLABLE = 0, SEG_GAP = 1, SEG_HOLD = 2, SEG_CUT = 3 };
typedef struct { double x, y; char label[64]; int type; } Anchor;
static const char *seg_name(int t) {
    return t == SEG_GAP ? "gap" : t == SEG_HOLD ? "hold" :
           t == SEG_CUT ? "cut" : "syllable";
}

/* ---- Fritsch-Carlson monotone cubic (PCHIP) ---- */
typedef struct { int n; double *x, *y, *d; } Pchip;

static int pchip_build(Pchip *p, const double *x, const double *y, int n) {
    p->n = n; p->x = p->y = p->d = NULL;
    if (n < 2) return -1;
    p->x = malloc(sizeof(double) * (size_t)n);
    p->y = malloc(sizeof(double) * (size_t)n);
    p->d = malloc(sizeof(double) * (size_t)n);
    if (!p->x || !p->y || !p->d) { free(p->x); free(p->y); free(p->d); return -1; }
    memcpy(p->x, x, sizeof(double) * (size_t)n);
    memcpy(p->y, y, sizeof(double) * (size_t)n);
    double *h = malloc(sizeof(double) * (size_t)(n - 1));
    double *s = malloc(sizeof(double) * (size_t)(n - 1));
    if (!h || !s) { free(h); free(s); free(p->x); free(p->y); free(p->d); return -1; }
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
    while (fgets(line, sizeof line, f)) {
        size_t llen = strlen(line);
        if (llen && line[llen-1] != '\n' && !feof(f)) {
            int ch; while ((ch = fgetc(f)) != EOF && ch != '\n') {}
            fprintf(stderr, "anchor row too long, skipped\n"); continue;
        }
        if (line[0] == '#') continue;
        double tx, sx; char lab[64] = "", typ[16] = "";
        if (sscanf(line, " %lf , %lf , %63[^,\r\n] , %15[^,\r\n]",
                   &tx, &sx, lab, typ) < 2) continue;
        if (!isfinite(tx) || !isfinite(sx) || tx < 0 || sx < 0) continue;
        size_t tl = strlen(typ);
        while (tl && (typ[tl-1] == ' ' || typ[tl-1] == '\t')) typ[--tl] = 0;
        if (typ[0] && strcmp(typ, "gap") && strcmp(typ, "hold")
            && strcmp(typ, "cut") && strcmp(typ, "syllable")) {
            fprintf(stderr, "unknown segment type \"%s\" (want syllable|gap|hold|cut)\n", typ);
            if (f != stdin) fclose(f);
            return -2;
        }
        if (n >= MAXA) {
            fprintf(stderr, "too many anchors (>%d); split the take\n", MAXA);
            if (f != stdin) fclose(f);
            return -2;
        }
        a[n].x = sx; a[n].y = tx; /* x=song time, y=take time */
        a[n].type = !strcmp(typ, "gap") ? SEG_GAP :
                    !strcmp(typ, "hold") ? SEG_HOLD :
                    !strcmp(typ, "cut") ? SEG_CUT : SEG_SYLLABLE;
        size_t ll = strlen(lab); while (ll && (lab[ll-1] == '\r' || lab[ll-1] == '\n' || lab[ll-1] == ' ')) lab[--ll] = 0;
        snprintf(a[n].label, 64, "%s", lab[0] ? lab : "-"); n++;
    }
    if (f != stdin) fclose(f);
    return n;
}
static int read_series(const char *path, double **t, double **v) {
    FILE *f = !strcmp(path, "-") ? stdin : fopen(path, "r"); if (!f) return -1;
    int cap = 65536, n = 0;
    *t = malloc(sizeof(double)*(size_t)cap); *v = malloc(sizeof(double)*(size_t)cap);
    if (!*t || !*v) { free(*t); free(*v); *t = *v = NULL; if (f != stdin) fclose(f); return -1; }
    char line[256];
    while (fgets(line, sizeof line, f)) {
        double tt, vv;
        if (sscanf(line, " %lf , %lf", &tt, &vv) < 2) continue;
        if (!isfinite(tt) || !isfinite(vv) || tt < 0) continue;
        if (n && tt <= (*t)[n-1]) continue; /* duplicate/unsorted time */
        if (n == cap) {
            if (cap > (1 << 28)) { free(*t); free(*v); *t = *v = NULL; if (f != stdin) fclose(f); return -1; }
            cap *= 2;
            double *nt = realloc(*t, sizeof(double)*(size_t)cap);
            double *nv = realloc(*v, sizeof(double)*(size_t)cap);
            if (!nt || !nv) { free(nt ? nt : *t); free(nv ? nv : *v); *t = *v = NULL; if (f != stdin) fclose(f); return -1; }
            *t = nt; *v = nv;
        }
        (*t)[n] = tt; (*v)[n] = vv; n++;
    }
    if (f != stdin) fclose(f);
    return n;
}
/* resample to 100 Hz, z-normalize */
static double *resample(const double *t, const double *v, int n, double t1, int m) {
    double *o = malloc(sizeof(double)*(size_t)m); if (!o) return NULL; int j = 0;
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
    signed char *step = calloc((size_t)mb * ma, 1);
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
    if (cost[(long)(mb-1)*ma+ma-1] >= 1e29f) {
        fprintf(stderr, "dtw: no path inside band %.2fs (durations %.2fs vs %.2fs); widen --band\n",
                band_s, dur_a, dur_b);
        free(ta); free(va); free(tb); free(vb); free(A); free(B); free(cost); free(step);
        return 2;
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
    if (emitted < 2) { fprintf(stderr, "dtw: fewer than 2 anchors proposed; widen --band or lower --spacing\n"); return 2; }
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
    double pending_shift = 0; /* borrow-next delay for next onset */
    int emitted = 0, dropped = 0, total_syl = 0, force_next = 0, gaps = 0;
    for (int i = 0; i < n; i++) {
        char parts[16][32];
        int k = split_syllables(w[i].word, parts, 16);
        if (w[i].syl_override > 0) k = w[i].syl_override;
        total_syl += k;
        for (int j = 0; j < k; j++) {
            double frac = (double)j / k;
            double song = w[i].s0 + (w[i].s1 - w[i].s0) * frac
                        + (j == 0 ? pending_shift : 0);
            double take = w[i].t0 + (w[i].t1 - w[i].t0) * frac;
            if (!force_next && emitted && (song - last_song < 0.03 || take - last_take < 0.03)) {
                dropped++; continue;
            }
            force_next = 0;
            char label[64];
            if (w[i].syl_override > 0 && k > 1)
                snprintf(label, 64, "%.59s#%d", w[i].word, (j + 1) % 100);
            else
                snprintf(label, 64, "%s", k > 1 ? parts[j] : w[i].word);
            fprintf(o, "%.3f,%.3f,%s\n", take, song, label);
            last_song = song; last_take = take; emitted++;
        }
        pending_shift = 0;
        /* Gap/breath between words: TIME MORPHING ONLY. One gap
         * anchor spanning the whole take dead span; syl_warp ramps
         * speed through it (ease in, fast/slow middle, ease out).
         * If the song gap is too short for the 200% secant cap,
         * borrow song time from this word's last syllable tail
         * (compress it toward the 300% syllable cap, onsets never
         * move); only if the tail is not enough, borrow the rest
         * from the next syllable's head (same caps + 120 ms ceiling,
         * delays that onset -- parity with syllable_sync.py).
         * Nothing is cut, faded, or held. */
        if (i + 1 < n) {
            double sg = w[i+1].s0 - w[i].s1, tg = w[i+1].t0 - w[i].t1;
            if ((sg >= 0.12 || tg >= 0.12) && sg >= 0 && tg >= 0) {
                gaps++;
                double borrow = 0, borrow_next = 0;
                if (tg >= 0.01 && sg < tg / 2.0) {
                    double need = tg / 2.0 - sg;
                    double syl_song = (w[i].s1 - w[i].s0) / k;
                    double syl_take = (w[i].t1 - w[i].t0) / k;
                    double cap = syl_song - syl_take / 3.0;
                    if (cap > syl_song - 0.08) cap = syl_song - 0.08;
                    borrow = need < cap ? need : (cap > 0 ? cap : 0);
                    if (need > borrow) {
                        char np[16][32];
                        int nk = split_syllables(w[i+1].word, np, 16);
                        if (w[i+1].syl_override > 0) nk = w[i+1].syl_override;
                        double ns = (w[i+1].s1 - w[i+1].s0) / nk;
                        double nt = (w[i+1].t1 - w[i+1].t0) / nk;
                        double ncap = ns - nt / 3.0;
                        if (ncap > ns - 0.08) ncap = ns - 0.08;
                        if (ncap > 0.12) ncap = 0.12;
                        borrow_next = need - borrow;
                        if (borrow_next > ncap)
                            borrow_next = ncap > 0 ? ncap : 0;
                    }
                }
                /* neighbour-stretch parity (syllable_sync.py wave3):
                 * gap secant out of band / no dead footage, but prev
                 * syllable + dead span merged inside 25-300% -> no
                 * gap anchor; prev segment morphs over the breath. */
                double secant = (sg + borrow + borrow_next > 0.001)
                    ? tg / (sg + borrow + borrow_next) : 1e9;
                double ps = (w[i].s1 - w[i].s0) / k;
                double pt = (w[i].t1 - w[i].t0) / k;
                double merged = (ps + sg > 0.001) ? (pt + tg) / (ps + sg) : 1e9;
                if ((tg < 0.01 || secant < 0.25 || secant > 2.0) &&
                    merged >= 0.25 && merged <= 3.0) {
                    force_next = 1; /* next onset closes merged segment */
                    continue;
                }
                const char *wt = tg < 0.01 ? "hold" : "gap";
                if (w[i].s1 - borrow <= last_song || w[i].t1 <= last_take) {
                    dropped++; /* would run time backwards; next onset still forced */
                } else {
                    fprintf(o, "%.3f,%.3f,%s-end,%s\n", w[i].t1, w[i].s1 - borrow, w[i].word, wt);
                    last_song = w[i].s1 - borrow; last_take = w[i].t1; emitted++;
                    pending_shift = borrow_next;
                }
                force_next = 1; /* next onset closes the gap: never drop */
            }
        }
    }
    if (w[n-1].s1 - last_song >= 0.03 && w[n-1].t1 - last_take >= 0.03) {
        fprintf(o, "%.3f,%.3f,end\n", w[n-1].t1, w[n-1].s1);
        emitted++;
    } else dropped++;
    if (out) fclose(o);
    fprintf(out ? stdout : stderr,
            "lyrics: %d words, %d syllables, %d anchors emitted, "
            "%d dropped (<30 ms spacing), %d skipped rows, %d clamped spans, "
            "%d gaps (time-morph)\n",
            n, total_syl, emitted, dropped, skipped, clamped, gaps);
    free(w);
    return emitted >= 2 ? 0 : 2;
}


/* ---- typed-segment evaluation ----
 * Syllable segments: monotone cubic with node slopes d[] (built per
 * syllable run, so easing never crosses a gap/hold/cut boundary).
 * Gap segments: TIME MORPH -- plateau speed ramp
 *   v(u) = edge + (peak-edge)*bump(u),  peak = edge+(secant-edge)/0.7
 * so the mean speed is exactly the secant, both ends play at edge
 * speed (100% when speeding through dead time, eased toward natural
 * when stretching it), and the middle carries the extreme. Position
 * is the analytic integral; take time is continuous and monotone,
 * every output frame is a real take frame. No cut/fade/hold.
 * Hold: constant take frame. Cut: legacy jump, skipped in eval. */
static double gap_edge(double secant) {
    return secant >= 1.0 ? 1.0 : (1.6 * secant < 1.0 ? 1.6 * secant : 1.0);
}
/* Plateau bump: smootherstep up over w, flat, smootherstep down.
 * Integral = 1-w, so peak is far lower than a raised cosine's for
 * the same secant (243% vs 300% at secant 200%) -- less violent
 * fast-forward through the dead time, still C1 speed. */
#define GAP_RAMP_W 0.3
static double smootherstep(double t) {
    if (t <= 0) return 0;
    if (t >= 1) return 1;
    return t * t * t * (t * (t * 6 - 15) + 10);
}
static double smootherstep_int(double t) { /* integral 0..t */
    if (t <= 0) return 0;
    if (t >= 1) return 0.5;
    double t2 = t * t;
    return t2 * t2 * t2 - 3 * t2 * t2 * t + 2.5 * t2 * t2;
}
static double gap_bump(double u) {
    if (u < GAP_RAMP_W) return smootherstep(u / GAP_RAMP_W);
    if (u > 1 - GAP_RAMP_W) return smootherstep((1 - u) / GAP_RAMP_W);
    return 1.0;
}
static double gap_bump_int(double u) { /* integral 0..u */
    if (u <= 0) return 0;
    if (u >= 1) return 1 - GAP_RAMP_W;
    if (u < GAP_RAMP_W) return GAP_RAMP_W * smootherstep_int(u / GAP_RAMP_W);
    if (u > 1 - GAP_RAMP_W)
        return (1 - GAP_RAMP_W) - GAP_RAMP_W * smootherstep_int((1 - u) / GAP_RAMP_W);
    return GAP_RAMP_W * 0.5 + (u - GAP_RAMP_W);
}
static double gap_peak(double secant) {
    double edge = gap_edge(secant);
    return edge + (secant - edge) / (1 - GAP_RAMP_W);
}
static int seg_at(const Anchor *a, int n, double t) {
    int lo = 0, hi = n - 1;
    while (hi - lo > 1) { int mid = (lo + hi) / 2; if (a[mid].x <= t) lo = mid; else hi = mid; }
    int i = lo < n - 2 ? lo : n - 2;
    while (i < n - 2 && a[i + 1].x - a[i].x <= 0) i++; /* skip cuts */
    return i;
}
static int g_linear = 0; /* splice map: piecewise-linear segments between
                            phoneme ENDPOINT anchors (start+end, SAUCE/40);
                            linear so each phoneme duration maps exactly,
                            no cubic speed spike inside a phoneme */
static double seg_eval(const Anchor *a, const double *d, int n, double t) {
    int i = seg_at(a, n, t);
    double h = a[i+1].x - a[i].x;
    if (h <= 0) return a[i+1].y;
    double u = (t - a[i].x) / h; if (u < 0) u = 0; if (u > 1) u = 1;
    if (a[i].type == SEG_GAP) {
        double dy = a[i+1].y - a[i].y, secant = dy / h;
        double edge = gap_edge(secant), peak = gap_peak(secant);
        double shape = edge * u + (peak - edge) * gap_bump_int(u);
        return a[i].y + dy * shape / secant;
    }
    if (a[i].type != SEG_SYLLABLE || g_linear)
        return a[i].y + u * (a[i+1].y - a[i].y);
    double u2 = u*u, u3 = u2*u;
    return (2*u3-3*u2+1)*a[i].y + (u3-2*u2+u)*h*d[i]
         + (-2*u3+3*u2)*a[i+1].y + (u3-u2)*h*d[i+1];
}
static double seg_deriv(const Anchor *a, const double *d, int n, double t) {
    int i = seg_at(a, n, t);
    double h = a[i+1].x - a[i].x;
    if (h <= 0) return 0;
    double u = (t - a[i].x) / h; if (u < 0) u = 0; if (u > 1) u = 1;
    if (a[i].type == SEG_GAP) {
        double secant = (a[i+1].y - a[i].y) / h;
        double edge = gap_edge(secant), peak = gap_peak(secant);
        return edge + (peak - edge) * gap_bump(u);
    }
    if (a[i].type != SEG_SYLLABLE || g_linear) return (a[i+1].y - a[i].y) / h;
    double u2 = u*u;
    return ((6*u2-6*u)*a[i].y + (3*u2-4*u+1)*h*d[i]
          + (-6*u2+6*u)*a[i+1].y + (3*u2-2*u)*h*d[i+1]) / h;
}
/* PCHIP slopes for one syllable run, band-limited: easing between a
 * 300% syllable and a 25% neighbour otherwise spikes instantaneous
 * speed outside the band (measured 509%). Clamp, shrink until sampled
 * derivative is in band where the secant is, re-impose the
 * Fritsch-Carlson disk so monotonicity survives (measured -10%). */
static void run_slopes(const double *xs, const double *ys, int m,
                       double vmin, double vmax, double *dout) {
    Pchip p; if (pchip_build(&p, xs, ys, m)) { for (int i=0;i<m;i++) dout[i]=1; return; }
    for (int i = 0; i < m; i++)
        p.d[i] = p.d[i] < vmin ? vmin : (p.d[i] > vmax ? vmax : p.d[i]);
    for (int pass = 0; pass < 40; pass++) {
        int changed = 0;
        for (int i = 0; i < m - 1; i++) {
            double secant = (ys[i+1]-ys[i]) / (xs[i+1]-xs[i]);
            if (secant < vmin || secant > vmax) continue;
            for (int k = 0; k <= 16; k++) {
                double dv = pchip_deriv(&p, xs[i] + (xs[i+1]-xs[i]) * k / 16.0);
                if (dv > vmax) { p.d[i] *= 0.9; p.d[i+1] *= 0.9; changed = 1; break; }
                if (dv < vmin) { p.d[i] = p.d[i]*0.9 + secant*0.1;
                                 p.d[i+1] = p.d[i+1]*0.9 + secant*0.1; changed = 1; break; }
            }
        }
        if (!changed) break;
    }
    for (int i = 0; i < m - 1; i++) {
        double secant = (ys[i+1]-ys[i]) / (xs[i+1]-xs[i]);
        if (secant <= 0) { p.d[i] = 0; p.d[i+1] = 0; continue; }
        double aa = p.d[i]/secant, bb = p.d[i+1]/secant, r = hypot(aa, bb);
        if (r > 3.0) { double tt = 3.0/r; p.d[i] *= tt; p.d[i+1] *= tt; }
        if (p.d[i] < 0) p.d[i] = 0;
    }
    if (p.d[m-1] < 0) p.d[m-1] = 0;
    memcpy(dout, p.d, sizeof(double) * m);
    free(p.x); free(p.y); free(p.d);
}

static int parse_num(const char *val, double *dst) {
    char *end = NULL;
    double v = strtod(val, &end);
    if (end == val || *end != '\0') return -1;
    *dst = v; return 0;
}
int main(int argc, char **argv) {
    double fps = 24, vmin = 0.25, vmax = 3.0, wlo = 0.5, whi = 2.0, band = 2.0, lyric_tail = 0.4;
    double gap_min = 0.25, gap_max = 2.0, hold_max = 0.5, slow_floor = 0.40;
    const char *out = NULL, *in = NULL, *dtw_b = NULL; int dtw = 0, strict = 0, json = 0, lyrics = 0, peak_refuse = 0; const char *ff = NULL;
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
                 "  --peak-refuse  easing peak past --max is BAD-SYLLABLE, not warn\n"
                 "  --linear       piecewise-linear syllable segments (splice map:\n"
                 "                 dense phoneme anchors, no cubic speed spikes;\n"
                 "                 gaps keep their time-morph ramp)\n"
                 "  --json         print one JSON summary object and nothing else\n"
                 "  --ffmpeg FILE  write setpts expression, take_s -> song_s (ffmpeg-ready)\n"
                 "  --dtw          propose anchors from openness + envelope series\n"
                 "  --band S       DTW Sakoe-Chiba band in seconds, default 2.0\n"
                 "  --spacing S    DTW anchor spacing in seconds, default 0.25\n"
                 "  --lyrics       build anchors from lyric word timings\n"
                 "  --lyric-tail S tail seconds for a final onset-only word, default 0.4\n"
                 "  --gap-min F    gap time-morph secant floor, default 0.25\n"
                 "  --gap-max F    gap time-morph secant ceiling, default 2.0 (peak ~243%)\n"
                 "  --hold-max S   longest allowed frame hold in a gap, default 0.5\n"
                 "  --slow-floor F flag SLOW-SYLLABLE/GAP under this speed, default 0.40 (0 disables; warn only)\n"
                 "  --version      print version\n"
                 "exit: 0 ok, 2 usage/IO, 3 anchors not increasing, 4 --strict BAD-SYLLABLE");
            return 0;
        }
        else if (!strcmp(arg, "--version")) { printf("syl_warp 1.4\n"); return 0; }
        else if (!strcmp(arg, "--dtw")) dtw = 1;
        else if (!strcmp(arg, "--lyrics")) lyrics = 1;
        else if (!strcmp(arg, "--strict")) strict = 1;
        else if (!strcmp(arg, "--peak-refuse")) peak_refuse = 1;
        else if (!strcmp(arg, "--linear")) g_linear = 1;
        else if (!strcmp(arg, "--json")) json = 1;
        else if (!strcmp(arg, "--fps") || !strcmp(arg, "--min") || !strcmp(arg, "--max")
                 || !strcmp(arg, "--warn-lo") || !strcmp(arg, "--warn-hi")
                 || !strcmp(arg, "--band") || !strcmp(arg, "--spacing")
                 || !strcmp(arg, "--out") || !strcmp(arg, "--lyric-tail")
                 || !strcmp(arg, "--gap-min") || !strcmp(arg, "--gap-max")
                 || !strcmp(arg, "--hold-max") || !strcmp(arg, "--slow-floor")
                 || !strcmp(arg, "--ffmpeg")) {
            if (i + 1 >= argc) { fprintf(stderr, "%s needs a value\n", arg); return 2; }
            const char *val = argv[++i];
            double *dst = !strcmp(arg, "--fps") ? &fps :
                !strcmp(arg, "--min") ? &vmin : !strcmp(arg, "--max") ? &vmax :
                !strcmp(arg, "--warn-lo") ? &wlo : !strcmp(arg, "--warn-hi") ? &whi :
                !strcmp(arg, "--band") ? &band : !strcmp(arg, "--spacing") ? &g_spacing :
                !strcmp(arg, "--lyric-tail") ? &lyric_tail :
                !strcmp(arg, "--gap-min") ? &gap_min : !strcmp(arg, "--gap-max") ? &gap_max :
                !strcmp(arg, "--hold-max") ? &hold_max :
                !strcmp(arg, "--slow-floor") ? &slow_floor : NULL;
            if (dst) {
                if (parse_num(val, dst)) { fprintf(stderr, "%s: not a number: %s\n", arg, val); return 2; }
            }
            else if (!strcmp(arg, "--out")) out = val;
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
        || !isfinite(g_spacing) || !(g_spacing > 0 && g_spacing <= 10)
        || !isfinite(gap_min) || !isfinite(gap_max) || !(gap_min > 0 && gap_min < 1 && gap_max > 1 && gap_max <= 4)
        || !isfinite(hold_max) || !(hold_max >= 0 && hold_max <= 5)
        || !isfinite(slow_floor) || !(slow_floor >= 0 && slow_floor < 1))
        { fprintf(stderr, "invalid numeric option (fps/band/min/max/warn/spacing)\n"); return 2; }
    if ((lyrics || dtw) && (json || strict || ff || peak_refuse || slow_floor != 0.40)) {
        fprintf(stderr, "--json/--strict/--ffmpeg/--peak-refuse/--slow-floor only apply to anchors mode\n"); return 2;
    }
    if (lyrics && dtw) { fprintf(stderr, "--lyrics and --dtw are mutually exclusive\n"); return 2; }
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
    if (!a) { fprintf(stderr, "out of memory\n"); return 2; }
    int n = read_anchors(in, a);
    if (n < 2) { fprintf(stderr, "need >=2 anchors in %s\n", in); free(a); return 2; }
    for (int i = 1; i < n; i++) {
        double dx = a[i].x - a[i-1].x, dy = a[i].y - a[i-1].y;
        int t = a[i-1].type;
        if (dx < 0 || dy < 0 || (dx == 0 && dy == 0)
            || (dx == 0 && t != SEG_CUT) || (dy == 0 && t != SEG_HOLD)) {
            fprintf(stderr, "anchors not increasing at row %d (%s,%s): "
                            "time must not run backwards; dx=0 needs cut, "
                            "dy=0 needs hold\n", i+1, a[i].label, seg_name(t));
            free(a); return 3;
        }
    }
    double *xs = malloc(sizeof(double)*(size_t)n), *ys = malloc(sizeof(double)*(size_t)n);
    double *d = malloc(sizeof(double)*(size_t)n);
    if (!xs || !ys || !d) { fprintf(stderr, "out of memory\n"); free(a); free(xs); free(ys); free(d); return 2; }
    for (int i = 0; i < n; i++) { xs[i] = a[i].x; ys[i] = a[i].y; d[i] = 1.0; }
    /* slopes per syllable run; gap/hold/cut break runs so easing
     * never smears across dead time */
    for (int i = 0; i < n - 1;) {
        if (a[i].type != SEG_SYLLABLE) { i++; continue; }
        int j = i;
        while (j < n - 1 && a[j].type == SEG_SYLLABLE) j++;
        /* run = segments i..j-1, anchors i..j */
        if (j - i >= 1) run_slopes(xs + i, ys + i, j - i + 1, vmin, vmax, d + i);
        i = j;
    }

    int bad = 0, bad_gap = 0, warn = 0, gaps = 0, holds = 0, cuts = 0, slow = 0, slow_trough = 0;
    double gmin = 1e9, gmax = 0;
    if (!json) printf("segment   type     song_span        take_span        speed%%   verdict\n");
    for (int i = 0; i < n - 1; i++) {
        double dx = xs[i+1]-xs[i], dy = ys[i+1]-ys[i];
        double secant = dx > 0 ? dy / dx : 0;
        double lo = secant, hi = secant;
        const char *v = "ok";
        if (a[i].type == SEG_CUT) {
            cuts++; bad_gap++; v = "BAD-GAP jump cut: replan as time-morph gap";
            if (!json) printf("%-9s %-8s %6.3f-%6.3f  %6.3f-%6.3f  %6s  %s (%.3fs skipped)\n",
                   a[i].label, seg_name(a[i].type), xs[i], xs[i+1], ys[i], ys[i+1], "-", v, dy);
            continue;
        }
        if (a[i].type == SEG_HOLD) {
            holds++;
            if (dx > hold_max) { v = "BAD-GAP hold too long: cut away"; bad_gap++; }
            else v = "hold (last resort)";
            if (!json) printf("%-9s %-8s %6.3f-%6.3f  %6.3f-%6.3f  %6.1f  %s (%.3fs)\n",
                   a[i].label, seg_name(a[i].type), xs[i], xs[i+1], ys[i], ys[i+1], 0.0, v, dx);
            continue;
        }
        if (a[i].type == SEG_GAP) {
            gaps++;
            double edge = gap_edge(secant), peak = gap_peak(secant);
            lo = edge < peak ? edge : peak; hi = edge > peak ? edge : peak;
            if (secant < gap_min - 0.005 || secant > gap_max + 0.005 || hi > 3.0 || lo < 0.05)
                { v = "BAD-GAP time-morph peak/trough out of band: borrow more song time"; bad_gap++; }
            else if (secant < 0.85 || secant > 1.18) { v = "ok (time-morph ramp)"; }
        } else {
            /* exact extrema: derivative quadratic in u; ends + vertex */
            lo = 1e9; hi = 0;
            if (g_linear) { lo = hi = secant; }
            double cand[3] = {0.0, 1.0, -1.0};
            { double sec = secant;
              double A = 6*sec - 3*(d[i]+d[i+1]), B = -6*sec + 4*d[i] + 2*d[i+1];
              if (fabs(A) > 1e-12) { double u = -B/(2*A); if (u > 0 && u < 1) cand[2] = u; } }
            for (int k = 0; k < 3; k++) { if (g_linear || cand[k] < 0) continue;
                double u = cand[k], u2 = u*u;
                double dv = ((6*u2-6*u)*ys[i] + (3*u2-4*u+1)*dx*d[i]
                           + (-6*u2+6*u)*ys[i+1] + (3*u2-2*u)*dx*d[i+1]) / dx;
                lo = dv < lo ? dv : lo; hi = dv > hi ? dv : hi; }
            if (secant < vmin || secant > vmax || lo < vmin*0.67 || hi > vmax*1.5) { v = "BAD-SYLLABLE cut away"; bad++; }
            else if (peak_refuse && hi > vmax + 1e-9) {
                /* secant in band, easing peak past the ceiling:
                 * warn by default, refuse only when asked */
                static char vbuf[96];
                snprintf(vbuf, sizeof vbuf,
                         "BAD-SYLLABLE easing peak %.0f%% > %.0f%% (--peak-refuse)",
                         hi * 100, vmax * 100);
                v = vbuf; bad++;
            }
            else if (secant < wlo || secant > whi || lo < vmin || hi > vmax) { v = "warn: easing peak"; warn++; }
        }
        /* slow-floor flag: in-band but too slow to feel right.
         * Warn only -- BAD/strict semantics unchanged. */
        static char slowbuf[192];
        if (slow_floor > 0 && strncmp(v, "BAD", 3) != 0
            && secant < slow_floor - 1e-9) {
            slow++;
            snprintf(slowbuf, sizeof slowbuf,
                     "%s SLOW-%s under %.0f%% floor (SLERM render)",
                     v, a[i].type == SEG_GAP ? "GAP" : "SYLLABLE",
                     slow_floor * 100);
            v = slowbuf;
        } else if (slow_floor > 0 && strncmp(v, "BAD", 3) != 0
                   && lo < slow_floor - 1e-9) {
            slow_trough++;
            snprintf(slowbuf, sizeof slowbuf,
                     "%s slow-trough %.0f%% under %.0f%% floor (SLERM render)",
                     v, lo * 100, slow_floor * 100);
            v = slowbuf;
        }
        gmin = lo < gmin ? lo : gmin; gmax = hi > gmax ? hi : gmax;
        if (!json) printf("%-9s %-8s %6.3f-%6.3f  %6.3f-%6.3f  %6.1f  [%5.1f..%5.1f] %s\n",
               a[i].label, seg_name(a[i].type), xs[i], xs[i+1], ys[i], ys[i+1], secant*100, lo*100, hi*100, v);
    }
    if (gmin > gmax) { gmin = 0; gmax = 0; }
    if (!json) {
        printf("anchors %d | speed range %.1f%%..%.1f%% | warn %d | BAD-SYLLABLE %d | BAD-GAP %d | gaps %d holds %d cuts %d | SLOW %d slow-trough %d\n",
               n, gmin*100, gmax*100, warn, bad, bad_gap, gaps, holds, cuts, slow, slow_trough);
        if (slow || slow_trough)
            printf("verdict: %d segment(s) under %.0f%% slow floor (%d trough-only) -- SLERM >=8x in-between frames in render_retime; tempo unchanged, replan or cut away if still too slow\n",
                   slow, slow_floor*100, slow_trough);
        if (bad) printf("verdict: %d syllable(s) outside %.0f%%-%.0f%% — do not warp them; cut to action take for those spans\n",
                        bad, vmin*100, vmax*100);
        if (bad_gap) printf("verdict: %d gap(s) cannot time-morph in band — borrow song time from neighbour tails or cut away to action; never jump-cut/fade/hold\n",
                        bad_gap);
        if (!bad && !bad_gap) printf("verdict: warp usable across %.0f%%-%.0f%% band with per-syllable easing, gaps time-morphed\n", vmin*100, vmax*100);
    }

    if (json) printf("{\"anchors\":%d,\"speed_min_pct\":%.2f,\"speed_max_pct\":%.2f,\"warn\":%d,\"bad\":%d,\"bad_gap\":%d,\"gaps\":%d,\"holds\":%d,\"cuts\":%d,\"slow\":%d,\"slow_trough\":%d}\n", n, gmin*100, gmax*100, warn, bad, bad_gap, gaps, holds, cuts, slow, slow_trough);
    if (ff && (holds || cuts)) {
        fprintf(stderr, "--ffmpeg setpts cannot express hold/cut segments; use the framemap\n");
        free(a); free(xs); free(ys); free(d); return 2;
    }
    if (out) {
        double want = (xs[n-1] - xs[0]) * fps + 1;
        if (!isfinite(want) || want > 10000000.0) {
            fprintf(stderr, "framemap would be %.0f frames; split the take\n", want);
            free(a); free(xs); free(ys); free(d); return 2;
        }
        FILE *o = fopen(out, "w");
        if (!o) { free(a); free(xs); free(ys); free(d); return 2; }
        fprintf(o, "song_s,take_s,speed_pct\n");
        long frames = (long)want;
        for (long f = 0; f < frames; f++) {
            double t = xs[0] + f / fps;
            fprintf(o, "%.4f,%.4f,%.2f\n", t, seg_eval(a, d, n, t), seg_deriv(a, d, n, t)*100);
        }
        fclose(o);
        if (!json) printf("framemap: %ld frames at %.0f fps -> %s\n", frames, fps, out);
    }
    if (ff) { FILE *o = fopen(ff, "w"); if (!o) { free(a); free(xs); free(ys); free(d); return 2; }
        if (gaps) fprintf(stderr, "warning: setpts linearizes %d time-morph gap(s); use the framemap for the ramp\n", gaps);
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
    free(a); free(xs); free(ys); free(d);
    return (strict && (bad || bad_gap)) ? 4 : 0;
}
