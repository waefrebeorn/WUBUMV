/* take_sync.c — measure a take's sound against the song, in C11.
 *
 * A from-scratch C11 implementation of the windowed cross-correlation
 * method in the Slop Cannon kit's take-sound-sync.mjs (thresholds are
 * theirs, measured on delivered takes), paired with the wiki's sync
 * diagnosis rule: classify the error's shape — fixed offset, growing
 * drift, or in sync — before anyone reaches for a global nudge.
 *
 * Method: both files are decoded (16-bit PCM WAV), mixed to mono and
 * decimated to 8 kHz. The take is compared against the song window by
 * window (1.0 s windows, 0.25 s hop, ±1.6 s search) using normalized
 * cross-correlation. A window counts at correlation >= 0.35. Offsets
 * under 80 ms are in sync (a healthy take reads 0 or about +21 ms).
 *
 * Build: cc -O2 -std=c11 -Wall -o take_sync take_sync.c -lm
 * Usage: ./take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope]
 *                    [--find-start] [--anchors-out FILE] [--json]
 *   --song-start: where the take's slice begins in the song (default 0)
 *   --find-start: locate the take in the song first (envelope scan at
 *                 100 Hz, implies --envelope); repeated choruses can
 *                 alias, so a near-equal second peak is flagged.
 *   --anchors-out: write kept windows as take_s,song_rel_s,label rows
 *                 for syl_warp (song time relative to slice start),
 *                 headed by a # confidence comment syl_warp skips.
 * Envelope mode is beat-alias aware: the whole-take lag reports its
 * rival peak one beat away (margin), windows keep up to 3 lag
 * hypotheses each, and the continuity (RANSAC) line chooses among
 * them with a penalty for lags sitting exactly k beats from the
 * global lag. Confidence is a scored grade (high/medium/low +
 * 0..1 score), capped when peaks are ambiguous -- a near-tie alias
 * can never read "high" however many windows agree with it.
 * Exit: 0 = measured (verdict on stdout), 2 = usage/IO error.
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TARGET_SR 8000
#define WIN (TARGET_SR)            /* 1.0 s */
#define HOP (TARGET_SR / 4)        /* 0.25 s */
#define SEARCH (TARGET_SR * 16 / 10) /* ±1.6 s */
#define MIN_CORR 0.35
#define IN_SYNC_MS 80.0

typedef struct { float *x; long n; int sr; } Audio;

static uint16_t rd16(const unsigned char *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const unsigned char *p) { return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24); }

static int load_wav(const char *path, Audio *a) {
    FILE *f = fopen(path, "rb");
    if (!f) return -1;
    if (fseek(f, 0, SEEK_END) != 0) { fclose(f); return -1; }
    long sz = ftell(f);
    if (sz < 44 || sz > 2000000000L) { fclose(f); return -1; }
    fseek(f, 0, SEEK_SET);
    unsigned char *buf = malloc((size_t)sz);
    if (!buf || fread(buf, 1, (size_t)sz, f) != (size_t)sz) { fclose(f); free(buf); return -1; }
    fclose(f);
    if (sz < 44 || memcmp(buf, "RIFF", 4) != 0 || memcmp(buf + 8, "WAVE", 4) != 0) { free(buf); return -1; }
    int channels = 0, sr = 0, bits = 0, format = 0;
    const unsigned char *data = NULL;
    long data_len = 0;
    for (long off = 12; off + 8 <= sz;) {
        uint32_t csize = rd32(buf + off + 4);
        if (off + 8 + (long)csize > sz) csize = (uint32_t)(sz - off - 8); /* truncated chunk: clamp, never read past EOF */
        if (memcmp(buf + off, "fmt ", 4) == 0 && csize >= 16) {
            format = rd16(buf + off + 8);
            channels = rd16(buf + off + 10);
            sr = (int)rd32(buf + off + 12);
            bits = rd16(buf + off + 22);
        } else if (memcmp(buf + off, "data", 4) == 0) {
            data = buf + off + 8;
            data_len = csize;
        }
        off += 8 + (long)csize + (csize & 1);
    }
    if (!data || channels < 1 || channels > 64 || sr < 1000 || sr > 384000 || !((format == 1 && (bits == 16 || bits == 24 || bits == 32)) || (format == 3 && bits == 32))) { free(buf); return -1; }
    int bytes = bits / 8;
    long frames = data_len / (bytes * channels);
    if (frames < TARGET_SR / 10) { free(buf); return -1; }
    float *mono = malloc(sizeof(float) * (size_t)frames);
    if (!mono) { free(buf); return -1; }
    for (long i = 0; i < frames; i++) {
        double s = 0;
        for (int c = 0; c < channels; c++) {
            const unsigned char *q = data + (i * channels + c) * bytes;
            double v;
            if (format == 3) { float fv; memcpy(&fv, q, 4); v = isfinite(fv) ? fv : 0.0; }
            else if (bits == 16) v = (int16_t)rd16(q) / 32768.0;
            else if (bits == 24) { int32_t iv = q[0] | (q[1] << 8) | (q[2] << 16); if (iv & 0x800000) iv -= 0x1000000; v = iv / 8388608.0; }
            else v = (int32_t)rd32(q) / 2147483648.0;
            s += v;
        }
        mono[i] = (float)(s / channels);
    }
    free(buf);
    /* Resample to exactly TARGET_SR by fractional box averaging.
     * Integer decimation (sr/8000) silently skews the time axis at
     * 44.1/22.05 kHz (44100/5 = 8820 Hz labelled 8000: lags read
     * ~10% too large) — measured on the testbed, fixed here. */
    long out_n = (long)((double)frames * TARGET_SR / sr);
    if (out_n < 1) { free(mono); return -1; }
    float *out = malloc(sizeof(float) * (size_t)out_n);
    if (!out) { free(mono); return -1; }
    double ratio = (double)sr / TARGET_SR; /* input samples per output */
    for (long i = 0; i < out_n; i++) {
        double lo_t = i * ratio, b = lo_t + ratio;
        long ia = (long)lo_t, ib = (long)b;
        if (ia >= frames) ia = frames - 1;
        if (ia < 0) ia = 0;
        if (ib >= frames) ib = frames - 1;
        double s = 0, w = 0;
        for (long k = ia; k <= ib; k++) {
            double lo = k > lo_t ? k : lo_t, hi = k + 1 < b ? k + 1 : b;
            if (hi > lo) { s += mono[k] * (hi - lo); w += hi - lo; }
        }
        out[i] = (float)(w > 0 ? s / w : mono[ia]);
    }
    free(mono);
    a->x = out; a->n = out_n; a->sr = TARGET_SR;
    return 0;
}

static int cmp_double(const void *p, const void *q) {
    double a = *(const double *)p, b = *(const double *)q;
    return (a > b) - (a < b);
}
static double median(double *v, int n) {
    if (n <= 0) return 0;
    qsort(v, (size_t)n, sizeof(double), cmp_double);
    return (n % 2) ? v[n / 2] : (v[n / 2 - 1] + v[n / 2]) / 2.0;
}
static double clamp01(double v) { return v < 0 ? 0 : (v > 1 ? 1 : v); }
static double map01(double v, double lo, double hi) {
    return clamp01((v - lo) / (hi - lo));
}

/* 100 Hz mean series (envelope is already rectified/smoothed). */
static double *env100(const Audio *a, long *n_out) {
    const int DS = TARGET_SR / 100;
    long n = a->n / DS;
    *n_out = n;
    if (n < 1) return NULL;
    double *o = malloc(sizeof(double) * (size_t)n);
    if (!o) return NULL;
    for (long i = 0; i < n; i++) {
        double acc = 0;
        for (int k = 0; k < DS; k++) acc += a->x[i * DS + k];
        o[i] = acc / DS;
    }
    return o;
}

typedef struct { double x_ms, corr; } Peak;
static int cmp_peak_desc(const void *p, const void *q) {
    double a = ((const Peak *)p)->corr, b = ((const Peak *)q)->corr;
    return (a < b) - (a > b);
}
/* Local maxima of a correlation curve, strongest first, greedily
 * separated by min_sep_ms. Shoulders of one broad peak are not
 * peaks: a rival must actually crest, or every smooth envelope
 * would read ambiguous. Invalid curve points carry corr = -2. */
static int pick_peaks(const double *curve, long n, double x0_ms,
                      double step_ms, int halfwin, double min_sep_ms,
                      int max_out, Peak *out) {
    if (n <= 0 || max_out <= 0) return 0;
    Peak *cand = malloc(sizeof(Peak) * (size_t)n);
    if (!cand) return 0;
    int nc = 0;
    for (long i = 0; i < n; i++) {
        if (curve[i] <= -1.5) continue;
        int is_max = 1;
        for (long k = i - halfwin; k <= i + halfwin; k++) {
            if (k < 0 || k >= n || k == i) continue;
            if (curve[k] > curve[i]) { is_max = 0; break; }
        }
        if (is_max) { cand[nc].x_ms = x0_ms + i * step_ms; cand[nc].corr = curve[i]; nc++; }
    }
    qsort(cand, (size_t)nc, sizeof(Peak), cmp_peak_desc);
    int kept = 0;
    for (int i = 0; i < nc && kept < max_out; i++) {
        int far = 1;
        for (int j = 0; j < kept; j++)
            if (fabs(cand[i].x_ms - out[j].x_ms) < min_sep_ms) far = 0;
        if (far) out[kept++] = cand[i];
    }
    free(cand);
    return kept;
}

/* Beat period from envelope autocorrelation, 250-1200 ms. Smallest
 * lag whose peak reaches 90% of the best peak wins, so the period
 * itself beats its multiples; 0 when periodicity is weak. */
static double beat_period_ms(const double *x, long n) {
    if (n < 300) return 0;
    double curve[121];
    for (int lag = 0; lag <= 120; lag++) curve[lag] = -2;
    for (int lag = 25; lag <= 120 && lag < n / 2; lag++) {
        long m = n - lag;
        double ma = 0, mb = 0;
        for (long i = 0; i < m; i++) { ma += x[i]; mb += x[i + lag]; }
        ma /= m; mb /= m;
        double num = 0, va = 0, vb = 0;
        for (long i = 0; i < m; i++) {
            num += (x[i] - ma) * (x[i + lag] - mb);
            va += (x[i] - ma) * (x[i] - ma);
            vb += (x[i + lag] - mb) * (x[i + lag] - mb);
        }
        if (va > 1e-12 && vb > 1e-12) curve[lag] = num / sqrt(va * vb);
    }
    Peak peaks[16];
    int np = pick_peaks(curve + 25, 96, 250.0, 10.0, 3, 100.0, 16, peaks);
    if (np < 1 || peaks[0].corr < 0.30) return 0;
    double best = peaks[0].corr, period = peaks[0].x_ms;
    for (int i = 0; i < np; i++)
        if (peaks[i].corr >= 0.90 * best && peaks[i].x_ms < period)
            period = peaks[i].x_ms;
    return period;
}


/* Locate take envelope inside song envelope: 100 Hz series, normalized
 * correlation at every 10 ms offset. Returns start seconds or -1.
 * *second_out = strongest rival local peak >=250 ms away (a beat or a
 * repeated chorus); *ambig = rival reached >=95% of best. The old
 * >2 s separation hid beat aliases sitting one beat from the truth. */
static double find_start(const Audio *take, const Audio *song,
                         double *corr_out, double *second_out, int *ambig) {
    long tn, sn;
    double *t = env100(take, &tn), *g = env100(song, &sn);
    if (!t || !g || tn < 100 || sn <= tn) { free(t); free(g); return -1; }
    double *pre = malloc(sizeof(double) * (size_t)(sn + 1));
    double *pre2 = malloc(sizeof(double) * (size_t)(sn + 1));
    long noff = sn - tn + 1;
    double *curve = malloc(sizeof(double) * (size_t)noff);
    if (!pre || !pre2 || !curve) { free(t); free(g); free(pre); free(pre2); free(curve); return -1; }
    pre[0] = pre2[0] = 0;
    for (long i = 0; i < sn; i++) { pre[i+1] = pre[i] + g[i]; pre2[i+1] = pre2[i] + g[i]*g[i]; }
    double tm = 0; for (long i = 0; i < tn; i++) tm += t[i]; tm /= tn;
    double tv = 0; for (long i = 0; i < tn; i++) tv += (t[i]-tm)*(t[i]-tm);
    if (tv < 1e-12) { free(t); free(g); free(pre); free(pre2); free(curve); return -1; }
    long best = -1; double best_c = -2;
    for (long off = 0; off < noff; off++) {
        double gm = (pre[off+tn] - pre[off]) / tn;
        double gv = (pre2[off+tn] - pre2[off]) - tn * gm * gm;
        if (gv < 1e-12) { curve[off] = -2; continue; }
        double num = 0;
        for (long i = 0; i < tn; i++) num += (t[i]-tm) * (g[off+i]-gm);
        curve[off] = num / sqrt(tv * gv);
        if (curve[off] > best_c) { best_c = curve[off]; best = off; }
    }
    free(t); free(g); free(pre); free(pre2);
    if (best < 0) { free(curve); return -1; }
    Peak peaks[8];
    int np = pick_peaks(curve, noff, 0.0, 10.0, 5, 250.0, 8, peaks);
    double second_c = -2;
    for (int i = 0; i < np; i++)
        if (fabs(peaks[i].x_ms - best * 10.0) >= 250.0 && peaks[i].corr > second_c)
            second_c = peaks[i].corr;
    free(curve);
    *corr_out = best_c;
    *second_out = second_c;
    *ambig = (best_c > 0 && second_c >= 0.95 * best_c);
    return best / 100.0;
}

typedef struct {
    double ms, corr;          /* chosen lag (0 when no usable peak) */
    double second_ms, second_corr; /* strongest rival peak */
    double alias_corr;        /* corr one beat either side of chosen */
    double margin;            /* corr minus strongest rival/alias */
    double beat_ms;           /* estimated beat period, 0 = weak */
    double peak_ms[3], peak_corr[3];
    int npeaks, edge;         /* edge: best sits at search boundary */
} GlobalLag;

/* Whole-take envelope lag around song_start: 1 s windows alias by one
 * beat, the full 8-10 s envelope shape mostly does not -- but "mostly"
 * is measured, not assumed. Near-tie peaks (within 0.03 corr of the
 * best) are broken toward the asserted slice start, charged per beat
 * of distance, so an alias one beat out must win on evidence, not by
 * a hair. Rival/alias margins feed the confidence caps. */
static void global_lag(const Audio *take, const Audio *song,
                       double song_start_s, GlobalLag *G) {
    memset(G, 0, sizeof *G);
    G->second_corr = -2; G->alias_corr = -2; G->second_ms = 0;
    long tn, sn;
    double *t = env100(take, &tn), *g = env100(song, &sn);
    if (!t || !g || tn < 100) { free(t); free(g); return; }
    long base = (long)(song_start_s * 100);
    /* beat period from the song span the take should occupy */
    long seg0 = base - 160 < 0 ? 0 : base - 160;
    long seg1 = base + tn + 160 > sn ? sn : base + tn + 160;
    if (seg1 - seg0 >= 300) G->beat_ms = beat_period_ms(g + seg0, seg1 - seg0);
    double tm = 0; for (long i = 0; i < tn; i++) tm += t[i]; tm /= tn;
    double tv = 0; for (long i = 0; i < tn; i++) tv += (t[i]-tm)*(t[i]-tm);
    double curve[321];
    for (int i = 0; i < 321; i++) curve[i] = -2;
    double max_c = -2;
    if (tv > 1e-12) for (long off = base - 160; off <= base + 160; off++) {
        if (off < 0 || off + tn > sn) continue;
        double gm = 0; for (long i = 0; i < tn; i++) gm += g[off+i]; gm /= tn;
        double gv = 0, num = 0;
        for (long i = 0; i < tn; i++) { gv += (g[off+i]-gm)*(g[off+i]-gm); num += (t[i]-tm)*(g[off+i]-gm); }
        if (gv < 1e-12) continue;
        curve[off - (base - 160)] = num / sqrt(tv * gv);
        if (curve[off - (base - 160)] > max_c) max_c = curve[off - (base - 160)];
    }
    free(t); free(g);
    if (max_c <= -1.5) return;
    /* near-tie break: among points within 0.03 of max, prefer the one
     * fewest beats from the asserted start (0.012 corr per beat). */
    double unit = G->beat_ms > 0 ? G->beat_ms : 500.0;
    int best_i = -1; double best_score = -1e9;
    for (int i = 0; i < 321; i++) {
        if (curve[i] < max_c - 0.03) continue;
        double lag_ms = (i - 160) * 10.0;
        double score = curve[i] - 0.012 * fabs(lag_ms) / unit;
        if (score > best_score) { best_score = score; best_i = i; }
    }
    G->corr = curve[best_i];
    G->edge = (best_i == 0 || best_i == 320);
    double chosen_ms = (best_i - 160) * 10.0;
    Peak peaks[8];
    double sep = G->beat_ms > 0 ? 0.6 * G->beat_ms : 200.0;
    if (sep < 150.0) sep = 150.0;
    int np = pick_peaks(curve, 321, -1600.0, 10.0, 5, sep, 8, peaks);
    for (int i = 0; i < np; i++) {
        if (G->npeaks < 3) {
            G->peak_ms[G->npeaks] = peaks[i].x_ms;
            G->peak_corr[G->npeaks] = peaks[i].corr;
            G->npeaks++;
        }
        if (fabs(peaks[i].x_ms - chosen_ms) >= sep && peaks[i].corr > G->second_corr) {
            G->second_corr = peaks[i].corr;
            G->second_ms = peaks[i].x_ms;
        }
    }
    if (G->beat_ms > 0) {
        for (int sgn = -1; sgn <= 1; sgn += 2) {
            int idx = best_i + (int)lround(sgn * G->beat_ms / 10.0);
            if (idx >= 0 && idx < 321 && curve[idx] > G->alias_corr)
                G->alias_corr = curve[idx];
        }
    }
    double rival = G->second_corr > G->alias_corr ? G->second_corr : G->alias_corr;
    G->margin = rival <= -1.5 ? 0.25 : G->corr - rival;
    G->ms = G->corr > 0.1 ? chosen_ms : 0; /* no usable peak: lag 0, corr kept */
}

/* Penalty for a window lag sitting exactly k beats from the global
 * lag: that is precisely where an alias would sit, so it must win on
 * correlation evidence, not tie-breaks. Small (0.04/beat, capped)
 * so a genuinely better branch still flips the line. */
static double alias_penalty(double lag_ms, const GlobalLag *G) {
    if (G->beat_ms <= 0 || G->corr <= 0.1) return 0;
    double d = lag_ms - G->ms;
    double k = round(d / G->beat_ms);
    if (k != 0 && fabs(d - k * G->beat_ms) <= 90.0) {
        double ak = fabs(k) > 2 ? 2 : fabs(k);
        return 0.04 * ak;
    }
    double far = fabs(d) / G->beat_ms;
    return 0.005 * (far > 2 ? 2 : far);
}

static int write_anchors(const char *path, const double *lags,
                         const double *wtimes, int nw, double dur,
                         const char *grade, double score) {
    if (nw < 1) return -1;
    FILE *af = fopen(path, "w");
    if (!af) return -1;
    fprintf(af, "# take_sync confidence=%s score=%.2f windows=%d"
                " -- verify before warp if not high\n", grade, score, nw);
    double *tmp = malloc(sizeof(double) * (size_t)nw);
    if (!tmp) { fclose(af); return -1; }
    memcpy(tmp, lags, sizeof(double) * (size_t)nw);
    double med0 = median(tmp, nw); free(tmp);
    double last_song = -1e9, last_take = -1e9;
    int wrote = 0;
    /* Full-span endpoints at median lag: inlier windows often cover
     * only the tail, and a 2 s framemap cannot retime a 10 s take.
     * Negative lag: song 0 sits at take time -lag, anchor that. */
    if (med0 < 0 && -med0 / 1000.0 > 0.03) {
        fprintf(af, "%.3f,0.000,start\n", -med0 / 1000.0);
        last_take = -med0 / 1000.0; last_song = 0; wrote++;
    } else if (med0 >= 0 && wtimes[0] > 0.25) {
        fprintf(af, "0.000,%.3f,start\n", med0 / 1000.0);
        last_take = 0; last_song = med0 / 1000.0; wrote++;
    }
    for (int i = 0; i < nw; i++) {
        double rel = wtimes[i] + lags[i] / 1000.0; /* song time rel. slice */
        if (rel < 0 || rel <= last_song + 0.25 || wtimes[i] <= last_take + 0.1) continue;
        fprintf(af, "%.3f,%.3f,w%d\n", wtimes[i], rel, i);
        last_song = rel; last_take = wtimes[i]; wrote++;
    }
    if (wtimes[nw-1] < dur - 0.25 && dur + med0 / 1000.0 > last_song + 0.25
        && dur > last_take + 0.1) {
        fprintf(af, "%.3f,%.3f,end\n", dur, dur + med0 / 1000.0);
        wrote++;
    }
    if (fclose(af) != 0) return -1;
    return wrote;
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "--help")) { printf("take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope] [--find-start] [--anchors-out FILE] [--json]\n"); return 0; }
    if (argc < 3) {
        fprintf(stderr, "usage: take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope] [--find-start] [--anchors-out FILE] [--json]\n");
        return 2;
    }
    double song_start_s = 0.0; int json = 0, envelope = 0, find = 0;
    const char *anchors_path = NULL;
    for (int i = 3; i < argc; i++) {
        if (strcmp(argv[i], "--song-start") == 0) {
            if (i + 1 >= argc) { fprintf(stderr, "--song-start needs a value\n"); return 2; }
            char *end = NULL;
            song_start_s = strtod(argv[++i], &end);
            if (end == argv[i] || *end != '\0') {
                fprintf(stderr, "--song-start: not a number: %s\n", argv[i]); return 2;
            }
        }
        else if (strcmp(argv[i], "--json") == 0) json = 1;
        else if (strcmp(argv[i], "--envelope") == 0) envelope = 1;
        else if (strcmp(argv[i], "--find-start") == 0) { find = 1; envelope = 1; }
        else if (strcmp(argv[i], "--anchors-out") == 0) {
            if (i + 1 >= argc) { fprintf(stderr, "--anchors-out needs a value\n"); return 2; }
            anchors_path = argv[++i];
        }
        else { fprintf(stderr, "unknown option: %s\n", argv[i]); return 2; }
    }
    if (!isfinite(song_start_s) || song_start_s < 0 || song_start_s > 86400.0) {
        fprintf(stderr, "invalid --song-start (want finite seconds 0..86400)\n"); return 2;
    }

    Audio take, song;
    if (load_wav(argv[1], &take) != 0) { fprintf(stderr, "cannot read take WAV (16/24/32-bit PCM or float32 expected): %s\n", argv[1]); return 2; }
    if (load_wav(argv[2], &song) != 0) { fprintf(stderr, "cannot read song WAV (16/24/32-bit PCM or float32 expected): %s\n", argv[2]); free(take.x); return 2; }

    if (envelope) { /* regenerated singing: timbre differs, envelope survives */
        Audio *both[2] = { &take, &song };
        for (int b = 0; b < 2; b++) { float *x = both[b]->x; long n = both[b]->n;
            double acc = 0; float *y = malloc(sizeof(float)*(size_t)n);
            if (!y) { fprintf(stderr, "out of memory\n"); free(take.x); free(song.x); return 2; }
            for (long i = 0; i < n; i++) { acc += fabs(x[i]); if (i >= 80) acc -= fabs(x[i-80]);
                y[i] = (float)(acc / (i < 80 ? i+1 : 80)); }
            /* remove DC so correlation sees shape, not loudness */
            double mean = 0; for (long i = 0; i < n; i++) mean += y[i]; mean /= n;
            for (long i = 0; i < n; i++) y[i] = (float)(y[i] - mean);
            free(x); both[b]->x = y; }
    }
    double find_corr = 0, find_second = -2; int find_ambig = 0;
    if (find) {
        double fs = find_start(&take, &song, &find_corr, &find_second, &find_ambig);
        if (fs < 0) { fprintf(stderr, "find-start failed: take too short/silent or longer than song\n"); free(take.x); free(song.x); return 2; }
        song_start_s = fs;
        if (!json) printf("found start: %.2f s (envelope corr %.3f, second %.3f%s%s)\n", fs, find_corr, find_second,
                          find_ambig ? ", AMBIGUOUS second peak - repeated section or beat alias" : "",
                          find_corr < 0.5 ? ", LOW CONFIDENCE" : "");
    }
    GlobalLag G;
    memset(&G, 0, sizeof G); G.second_corr = -2; G.alias_corr = -2;
    if (envelope) {
        global_lag(&take, &song, song_start_s, &G);
        if (!json) printf("global envelope lag: %+.0f ms (corr %.3f, rival %+.0f ms/%.3f, "
                          "alias corr %.3f, margin %.3f, beat %.0f ms%s)\n",
                          G.ms, G.corr, G.second_ms, G.second_corr,
                          G.alias_corr, G.margin, G.beat_ms,
                          G.edge ? ", AT SEARCH EDGE" : "");
    }
    long song_off = (long)(song_start_s * TARGET_SR);
    int max_win = (int)(take.n / HOP) + 1;
    double *lags = malloc(sizeof(double) * (size_t)max_win);
    double *corrs = malloc(sizeof(double) * (size_t)max_win);
    double *wtimes = malloc(sizeof(double) * (size_t)max_win);
    /* per-window lag hypotheses: envelope windows keep their top 3
     * crests so the continuity line, not a per-window argmax that
     * may sit one beat off, decides which branch is real. The old
     * hard +/-250 ms restriction around the global lag made a
     * globally-aliased lag self-confirming; the global lag is now
     * a prior (alias penalty), not a fence. */
    int max_hyp = max_win * 3;
    double *hlag = malloc(sizeof(double) * (size_t)max_hyp);
    double *hcorr = malloc(sizeof(double) * (size_t)max_hyp);
    double *htime = malloc(sizeof(double) * (size_t)max_hyp);
    int *hwin = malloc(sizeof(int) * (size_t)max_hyp);
    const int nlag = 2 * SEARCH / 40 + 1; /* 641 lags, 5 ms steps */
    double *curve = malloc(sizeof(double) * (size_t)nlag);
    if (!lags || !corrs || !wtimes || !hlag || !hcorr || !htime || !hwin || !curve) {
        fprintf(stderr, "out of memory\n"); return 2;
    }
    int nh = 0, attempted = 0, trusted = 0;

    for (long start = 0; start + WIN <= take.n; start += HOP) {
        double et = 0;
        for (long i = 0; i < WIN; i++) et += (double)take.x[start + i] * take.x[start + i];
        if (et < 1e-6) continue;
        int win_id = attempted++;
        /* long takes: full +/-1.6 s search per window is quadratic
         * pain; global +/-600 ms still spans a beat either way */
        int li_lo = 0, li_hi = nlag - 1;
        if (envelope && G.corr > 0.1 && max_win > 240) {
            li_lo = (int)((G.ms - 600 + 1600) / 5); if (li_lo < 0) li_lo = 0;
            li_hi = (int)((G.ms + 600 + 1600) / 5); if (li_hi > nlag - 1) li_hi = nlag - 1;
        }
        for (int li = li_lo; li <= li_hi; li++) {
            long lag = -SEARCH + (long)li * 40;
            long s0 = song_off + start + lag;
            curve[li] = -2;
            if (s0 < 0 || s0 + WIN > song.n) continue;
            double num = 0, es = 0;
            for (long i = 0; i < WIN; i += 2) { /* half-density for speed */
                num += (double)take.x[start + i] * song.x[s0 + i];
                es += (double)song.x[s0 + i] * song.x[s0 + i];
            }
            if (es < 1e-9) continue;
            /* num and es are half-density sums; et/2 matches that density */
            curve[li] = num / sqrt((et / 2.0) * es);
        }
        Peak peaks[3];
        int np = pick_peaks(curve + li_lo, li_hi - li_lo + 1,
                            -1600.0 + li_lo * 5.0, 5.0, 5, 120.0,
                            envelope ? 3 : 1, peaks);
        int kept_hyp = 0;
        for (int k = 0; k < np; k++) {
            if (peaks[k].corr < MIN_CORR) continue;
            double lag_ms = peaks[k].x_ms;
            /* parabolic refinement on the curve (5 ms grid -> sub-ms) */
            int idx = (int)lround((lag_ms + 1600.0) / 5.0);
            if (idx > li_lo && idx < li_hi && curve[idx-1] > -1.5 && curve[idx+1] > -1.5) {
                double den = curve[idx-1] - 2 * curve[idx] + curve[idx+1];
                if (fabs(den) > 1e-12) {
                    double off = 0.5 * (curve[idx-1] - curve[idx+1]) / den;
                    if (off > -1 && off < 1) lag_ms += off * 5.0;
                }
            }
            hlag[nh] = lag_ms; hcorr[nh] = peaks[k].corr;
            htime[nh] = start / (double)TARGET_SR; hwin[nh] = win_id;
            nh++; kept_hyp++;
        }
        if (kept_hyp) {
            trusted++;
            if (!json) printf("window %5.2fs  lag %+8.1f ms  corr %.2f%s\n",
                              start / (double)TARGET_SR, hlag[nh - kept_hyp],
                              hcorr[nh - kept_hyp],
                              kept_hyp > 1 ? "  (+alias hypotheses)" : "");
        }
    }
    free(curve);

    int nw = 0;
    double inlier_fraction = trusted ? 1.0 : 0;
    if (envelope && trusted >= 3) { /* RANSAC line over hypotheses:
                                     * 100 ms inliers, slope cap
                                     * 80 ms/s, alias-penalized corr */
        double *wbest = malloc(sizeof(double) * (size_t)(attempted > 0 ? attempted : 1));
        int *touched = malloc(sizeof(int) * (size_t)(attempted > 0 ? attempted : 1));
        if (!wbest || !touched) { fprintf(stderr, "out of memory\n"); return 2; }
        for (int i = 0; i < attempted; i++) wbest[i] = -1e9;
        double best_score = -1, best_a = G.ms, best_b = 0;
        /* candidate lines: global peaks (multi-hypothesis lags) and
         * hypothesis pairs from different windows. Pair candidates
         * are strided on long takes so scoring stays bounded. */
        int pair_step = nh > 240 ? (nh + 239) / 240 : 1;
        for (int cand = -3; cand < nh; cand += (cand < 0 ? 1 : pair_step)) {
            for (int j0 = cand < 0 ? -1 : cand + pair_step; j0 < nh; j0 += pair_step) {
            double a, b;
            if (cand < 0) {
                int k = cand + 3;
                if (k >= G.npeaks || G.peak_corr[k] <= 0.1) break;
                a = G.peak_ms[k]; b = 0;
            } else {
                int i = cand, j = j0;
                if (hwin[i] == hwin[j]) continue;
                b = htime[j] > htime[i]
                  ? (hlag[j] - hlag[i]) / (htime[j] - htime[i]) : 0;
                if (fabs(b) > 80.0) continue; /* >80 ms/s is alias, not drift */
                a = hlag[i] - b * htime[i];
            }
            int nt = 0;
            double score = 0;
            for (int k = 0; k < nh; k++) {
                if (fabs(hlag[k] - (a + b * htime[k])) > 100.0) continue;
                double adj = hcorr[k] - alias_penalty(hlag[k], &G);
                if (wbest[hwin[k]] <= -1e8) touched[nt++] = hwin[k];
                if (adj > wbest[hwin[k]]) wbest[hwin[k]] = adj;
            }
            for (int k = 0; k < nt; k++) { score += 1.0 + wbest[touched[k]]; wbest[touched[k]] = -1e9; }
            if (score > best_score + 1e-9 ||
                (fabs(score - best_score) <= 1e-9 && fabs(a - G.ms) < fabs(best_a - G.ms))) {
                best_score = score; best_a = a; best_b = b;
            }
            if (cand < 0) break;
            }
        }
        for (int w = 0; w < attempted; w++) {
            int best_k = -1; double best_adj = -1e9;
            for (int k = 0; k < nh; k++) {
                if (hwin[k] != w) continue;
                if (fabs(hlag[k] - (best_a + best_b * htime[k])) > 100.0) continue;
                double adj = hcorr[k] - alias_penalty(hlag[k], &G);
                if (adj > best_adj) { best_adj = adj; best_k = k; }
            }
            if (best_k >= 0) {
                lags[nw] = hlag[best_k]; corrs[nw] = hcorr[best_k];
                wtimes[nw] = htime[best_k]; nw++;
            }
        }
        free(wbest); free(touched);
        inlier_fraction = trusted ? (double)nw / trusted : 0;
        if (!json) printf("continuity filter: %d of %d trusted windows kept "
                          "(%d hypotheses)\n", nw, trusted, nh);
    } else {
        for (int k = 0; k < nh; k++) {
            if (nw && hwin[k] == hwin[k-1]) continue; /* strongest only */
            lags[nw] = hlag[k]; corrs[nw] = hcorr[k]; wtimes[nw] = htime[k]; nw++;
        }
    }
    free(hlag); free(hcorr); free(htime); free(hwin);
    double take_dur = take.n / (double)TARGET_SR;

    if (nw < 3) {
        if (anchors_path && nw >= 2) {
            int wrote = write_anchors(anchors_path, lags, wtimes, nw, take_dur, "low", 0);
            if (wrote < 0) { fprintf(stderr, "cannot write anchors: %s\n", anchors_path); return 2; }
        }
        if (json) printf("{\"windows\":%d,\"windows_total\":%d,\"windows_trusted\":%d,"
                         "\"song_start_s\":%.2f,\"find_corr\":%.3f,\"find_second\":%.3f,"
                         "\"ambiguous\":%d,\"global_lag_ms\":%.1f,\"global_corr\":%.3f,"
                         "\"global_margin\":%.3f,\"beat_period_ms\":%.0f,"
                         "\"verdict\":\"UNMEASURED\",\"confidence\":\"low\","
                         "\"confidence_score\":0.00}\n",
                         nw, attempted, trusted, song_start_s, find_corr, find_second,
                         find_ambig, G.ms, G.corr, G.margin, G.beat_ms);
        else printf("verdict: UNMEASURED — only %d trusted window(s); the take may be the wrong passage, or too quiet to correlate\n", nw);
        free(take.x); free(song.x); free(lags); free(corrs); free(wtimes);
        return 0;
    }
    double *all = malloc(sizeof(double) * (size_t)nw);
    memcpy(all, lags, sizeof(double) * (size_t)nw);
    double med = median(all, nw);
    int third = nw / 3;
    double *head = malloc(sizeof(double) * (size_t)(third > 0 ? third : 1));
    memcpy(head, lags, sizeof(double) * (size_t)(third > 0 ? third : 1));
    double first_med = median(head, third > 0 ? third : 1);
    double *tail = malloc(sizeof(double) * (size_t)(nw - 2 * third));
    memcpy(tail, lags + 2 * third, sizeof(double) * (size_t)(nw - 2 * third));
    double last_med = median(tail, nw - 2 * third);
    double drift = last_med - first_med, slope = 0;
    { /* robust drift: median pairwise slope (Theil-Sen) x time span;
       * thirds medians flip on one outlier window (MV-2 testbed) */
        /* cap pairs: full Theil-Sen is O(nw^2) memory/time on long takes;
         * stride-sample windows deterministically past ~400 */
        int stride = nw > 400 ? (nw + 399) / 400 : 1;
        long np = 0;
        for (int i = 0; i < nw; i += stride) np += (nw - 1 - i) / stride + 1;
        double *slopes = malloc(sizeof(double) * (size_t)(np > 0 ? np : 1));
        if (!slopes) { fprintf(stderr, "out of memory\n"); free(take.x); free(song.x); free(lags); free(corrs); free(wtimes); free(all); free(head); free(tail); return 2; }
        int k = 0;
        for (int i = 0; i < nw; i += stride) for (int j = i + stride; j < nw; j += stride)
            if (wtimes[j] > wtimes[i]) slopes[k++] = (lags[j] - lags[i]) / (wtimes[j] - wtimes[i]);
        if (k > 0 && wtimes[nw-1] > wtimes[0]) {
            slope = median(slopes, k);
            drift = slope * (wtimes[nw-1] - wtimes[0]);
        }
        free(slopes);
    }
    /* residual scatter around the robust line + median window corr */
    double *resid = malloc(sizeof(double) * (size_t)nw);
    double *ccopy = malloc(sizeof(double) * (size_t)nw);
    memcpy(ccopy, corrs, sizeof(double) * (size_t)nw);
    double median_corr = median(ccopy, nw); free(ccopy);
    for (int i = 0; i < nw; i++) resid[i] = lags[i] - slope * wtimes[i];
    double intercept = median(resid, nw); /* resid now sorted; reuse */
    for (int i = 0; i < nw; i++) resid[i] = fabs(lags[i] - (intercept + slope * wtimes[i]));
    double resid_mad = median(resid, nw); free(resid);

    /* Confidence: scored from independent evidence, then capped by
     * the failure modes that make agreement meaningless. In find
     * mode the global lag re-measures the found start, so it is not
     * counted again -- find corr/margin stand in for it. Raw
     * waveform mode has no global lag; window corr stands in (the
     * old code read global_corr=0 there and called everything low). */
    double yield_f = attempted ? clamp01(((double)nw / attempted) / 0.6) : 0;
    double corr_f = map01(median_corr, 0.35, 0.75);
    double resid_f = 1.0 - map01(resid_mad, 20.0, 100.0);
    double span_f = take_dur > 0
        ? clamp01(((wtimes[nw-1] - wtimes[0]) / take_dur) / 0.8) : 0;
    double global_f;
    if (find) {
        double fm = find_second <= -1.5 ? 0.25 : find_corr - find_second;
        global_f = 0.6 * map01(find_corr, 0.30, 0.60) + 0.4 * map01(fm, 0.0, 0.08);
    } else if (envelope) {
        global_f = 0.6 * map01(G.corr, 0.10, 0.45) + 0.4 * map01(G.margin, 0.0, 0.06);
    } else global_f = corr_f;
    double score = 0.20 * yield_f + 0.20 * corr_f + 0.20 * inlier_fraction
                 + 0.15 * resid_f + 0.15 * global_f + 0.10 * span_f;
    if (find_ambig) score = score > 0.39 ? 0.39 : score;
    if (envelope && !find && G.corr <= 0.1) score = score > 0.39 ? 0.39 : score;
    if (envelope && !find && G.beat_ms > 0 && G.margin < 0.01)
        score = score > 0.49 ? 0.49 : score; /* alias near-tie */
    if (G.edge) score = score > 0.49 ? 0.49 : score;
    if (nw < 5 || median_corr < 0.40) score = score > 0.49 ? 0.49 : score;
    if (attempted && (double)nw / attempted < 0.15) score = score > 0.39 ? 0.39 : score;
    const char *grade = score >= 0.65 ? "high" : (score >= 0.45 ? "medium" : "low");

    const char *verdict = fabs(drift) > IN_SYNC_MS ? "GROWING DRIFT"
                        : fabs(med) <= IN_SYNC_MS ? "IN SYNC" : "FIXED OFFSET";
    int anchors_wrote = -1;
    if (anchors_path) {
        anchors_wrote = write_anchors(anchors_path, lags, wtimes, nw, take_dur, grade, score);
        if (anchors_wrote < 0) { fprintf(stderr, "cannot write anchors: %s\n", anchors_path); return 2; }
    }
    if (json) {
        printf("{\"windows\":%d,\"windows_total\":%d,\"windows_trusted\":%d,"
               "\"song_start_s\":%.2f,\"find_corr\":%.3f,\"find_second\":%.3f,"
               "\"ambiguous\":%d,\"global_lag_ms\":%.1f,\"global_corr\":%.3f,"
               "\"global_second_ms\":%.1f,\"global_second_corr\":%.3f,"
               "\"alias_corr\":%.3f,\"global_margin\":%.3f,\"beat_period_ms\":%.0f,"
               "\"median_lag_ms\":%.2f,\"first_ms\":%.2f,\"last_ms\":%.2f,"
               "\"drift_ms\":%.2f,\"median_corr\":%.3f,\"residual_mad_ms\":%.1f,"
               "\"inlier_fraction\":%.3f,\"verdict\":\"%s\","
               "\"confidence\":\"%s\",\"confidence_score\":%.3f}\n",
               nw, attempted, trusted, song_start_s, find_corr, find_second,
               find_ambig, G.ms, G.corr, G.second_ms, G.second_corr,
               G.alias_corr, G.margin, G.beat_ms, med, first_med, last_med,
               drift, median_corr, resid_mad, inlier_fraction, verdict,
               grade, score);
        free(take.x); free(song.x); free(lags); free(corrs); free(wtimes);
        free(all); free(head); free(tail);
        return 0;
    }
    printf("windows trusted: %d of %d (%d kept after continuity)\n", trusted, attempted, nw);
    printf("median lag: %+.1f ms | first-third %+.1f ms | last-third %+.1f ms | drift %+.1f ms\n",
           med, first_med, last_med, drift);
    printf("confidence: %s (score %.2f, median corr %.2f, residual MAD %.0f ms, "
           "inliers %.0f%%)\n", grade, score, median_corr, resid_mad,
           inlier_fraction * 100.0);
    if (anchors_wrote >= 0) printf("anchors written: %d to %s\n", anchors_wrote, anchors_path);
    if (fabs(drift) > IN_SYNC_MS)
        printf("verdict: GROWING DRIFT — do not apply a global nudge; the timing interpretation or the join is wrong\n");
    else if (fabs(med) <= IN_SYNC_MS)
        printf("verdict: IN SYNC — offset within %.0f ms, leave it alone\n", IN_SYNC_MS);
    else
        printf("verdict: FIXED OFFSET %+.1f ms — a single shift of the take's sound by %+.1f ms aligns it\n", med, -med);
    free(take.x); free(song.x); free(lags); free(corrs); free(wtimes);
    free(all); free(head); free(tail);
    return 0;
}
