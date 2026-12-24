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
 *                 for syl_warp (song time relative to slice start).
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
    if (sz < 44) { fclose(f); return -1; }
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
            if (format == 3) { float fv; memcpy(&fv, q, 4); v = fv; }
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
        double a = i * ratio, b = a + ratio;
        long ia = (long)a, ib = (long)b;
        if (ib >= frames) ib = frames - 1;
        double s = 0, w = 0;
        for (long k = ia; k <= ib; k++) {
            double lo = k > a ? k : a, hi = k + 1 < b ? k + 1 : b;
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


/* Locate take envelope inside song envelope: 100 Hz series, normalized
 * correlation at every 10 ms offset. Returns start seconds or -1.
 * *corr_out = best correlation; *ambig = a second peak >2 s away
 * reached >=95% of best (repeated chorus aliasing). */
static double find_start(const Audio *take, const Audio *song,
                         double *corr_out, double *second_out, int *ambig) {
    const int DS = TARGET_SR / 100; /* 80 samples -> 100 Hz */
    long tn = take->n / DS, sn = song->n / DS;
    if (tn < 100 || sn <= tn) return -1;
    double *t = malloc(sizeof(double) * (size_t)tn);
    double *g = malloc(sizeof(double) * (size_t)sn);
    double *pre = malloc(sizeof(double) * (size_t)(sn + 1));
    double *pre2 = malloc(sizeof(double) * (size_t)(sn + 1));
    if (!t || !g || !pre || !pre2) { free(t); free(g); free(pre); free(pre2); return -1; }
    for (long i = 0; i < tn; i++) { double a = 0; for (int k = 0; k < DS; k++) a += take->x[i*DS+k]; t[i] = a / DS; }
    for (long i = 0; i < sn; i++) { double a = 0; for (int k = 0; k < DS; k++) a += song->x[i*DS+k]; g[i] = a / DS; }
    pre[0] = pre2[0] = 0;
    for (long i = 0; i < sn; i++) { pre[i+1] = pre[i] + g[i]; pre2[i+1] = pre2[i] + g[i]*g[i]; }
    double tm = 0; for (long i = 0; i < tn; i++) tm += t[i]; tm /= tn;
    double tv = 0; for (long i = 0; i < tn; i++) tv += (t[i]-tm)*(t[i]-tm);
    if (tv < 1e-12) { free(t); free(g); free(pre); free(pre2); return -1; }
    long best = -1; double best_c = -2, second_c = -2;
    for (long off = 0; off + tn <= sn; off++) {
        double gm = (pre[off+tn] - pre[off]) / tn;
        double gv = (pre2[off+tn] - pre2[off]) - tn * gm * gm;
        if (gv < 1e-12) continue;
        double num = 0;
        for (long i = 0; i < tn; i++) num += (t[i]-tm) * (g[off+i]-gm);
        double c = num / sqrt(tv * gv);
        if (c > best_c) {
            if (best >= 0 && labs(off - best) > 200) second_c = best_c > second_c ? best_c : second_c;
            best_c = c; best = off;
        } else if (best >= 0 && labs(off - best) > 200 && c > second_c) second_c = c;
    }
    free(t); free(g); free(pre); free(pre2);
    if (best < 0) return -1;
    *corr_out = best_c;
    *second_out = second_c;
    *ambig = (second_c >= 0.90 * best_c && best_c > 0);
    return best / 100.0;
}


/* Whole-take envelope lag around song_start: 1 s windows alias by one
 * beat, the full 8-10 s envelope shape does not. Window search is then
 * restricted to global +/- 250 ms. Returns lag ms, corr via out. */
static double global_lag(const Audio *take, const Audio *song,
                         double song_start_s, double *corr_out) {
    const int DS = TARGET_SR / 100;
    long tn = take->n / DS, sn = song->n / DS;
    *corr_out = 0;
    if (tn < 100) return 0;
    double *t = malloc(sizeof(double) * (size_t)tn);
    double *g = malloc(sizeof(double) * (size_t)sn);
    if (!t || !g) { free(t); free(g); return 0; }
    for (long i = 0; i < tn; i++) { double a = 0; for (int k = 0; k < DS; k++) a += take->x[i*DS+k]; t[i] = a / DS; }
    for (long i = 0; i < sn; i++) { double a = 0; for (int k = 0; k < DS; k++) a += song->x[i*DS+k]; g[i] = a / DS; }
    double tm = 0; for (long i = 0; i < tn; i++) tm += t[i]; tm /= tn;
    double tv = 0; for (long i = 0; i < tn; i++) tv += (t[i]-tm)*(t[i]-tm);
    long base = (long)(song_start_s * 100);
    double best_c = -2; long best = 0;
    if (tv > 1e-12) for (long off = base - 160; off <= base + 160; off++) {
        if (off < 0 || off + tn > sn) continue;
        double gm = 0; for (long i = 0; i < tn; i++) gm += g[off+i]; gm /= tn;
        double gv = 0, num = 0;
        for (long i = 0; i < tn; i++) { gv += (g[off+i]-gm)*(g[off+i]-gm); num += (t[i]-tm)*(g[off+i]-gm); }
        if (gv < 1e-12) continue;
        double c = num / sqrt(tv * gv);
        if (c > best_c) { best_c = c; best = off - base; }
    }
    free(t); free(g);
    if (best_c <= 0.1) { *corr_out = best_c; return 0; } /* no usable peak */
    *corr_out = best_c;
    return best * 10.0; /* 100 Hz steps -> ms */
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
        if (strcmp(argv[i], "--song-start") == 0 && i + 1 < argc) song_start_s = atof(argv[++i]);
        else if (strcmp(argv[i], "--json") == 0) json = 1;
        else if (strcmp(argv[i], "--envelope") == 0) envelope = 1;
        else if (strcmp(argv[i], "--find-start") == 0) { find = 1; envelope = 1; }
        else if (strcmp(argv[i], "--anchors-out") == 0 && i + 1 < argc) anchors_path = argv[++i];
        else { fprintf(stderr, "unknown option: %s\n", argv[i]); return 2; }
    }
    if (!(song_start_s >= 0)) { fprintf(stderr, "invalid --song-start\n"); return 2; }

    Audio take, song;
    if (load_wav(argv[1], &take) != 0) { fprintf(stderr, "cannot read take WAV (16-bit PCM expected): %s\n", argv[1]); return 2; }
    if (load_wav(argv[2], &song) != 0) { fprintf(stderr, "cannot read song WAV (16-bit PCM expected): %s\n", argv[2]); return 2; }

    if (envelope) { /* regenerated singing: timbre differs, envelope survives */
        Audio *both[2] = { &take, &song };
        for (int b = 0; b < 2; b++) { float *x = both[b]->x; long n = both[b]->n;
            double acc = 0; float *y = malloc(sizeof(float)*(size_t)n);
            if (!y) { fprintf(stderr, "out of memory\n"); return 2; }
            for (long i = 0; i < n; i++) { acc += fabs(x[i]); if (i >= 80) acc -= fabs(x[i-80]);
                y[i] = (float)(acc / (i < 80 ? i+1 : 80)); }
            /* remove DC so correlation sees shape, not loudness */
            double mean = 0; for (long i = 0; i < n; i++) mean += y[i]; mean /= n;
            for (long i = 0; i < n; i++) y[i] = (float)(y[i] - mean);
            free(x); both[b]->x = y; }
    }
    double find_corr = 0, find_second = 0; int find_ambig = 0;
    if (find) {
        double fs = find_start(&take, &song, &find_corr, &find_second, &find_ambig);
        if (fs < 0) { fprintf(stderr, "find-start failed: take too short/silent or longer than song\n"); return 2; }
        song_start_s = fs;
        if (!json) printf("found start: %.2f s (envelope corr %.3f, second %.3f%s%s)\n", fs, find_corr, find_second,
                          find_ambig ? ", AMBIGUOUS second peak - repeated section?" : "",
                          find_corr < 0.5 ? ", LOW CONFIDENCE" : "");
    }
    double global_corr = 0, global_ms = 0;
    if (envelope) {
        global_ms = global_lag(&take, &song, song_start_s, &global_corr);
        if (!json) printf("global envelope lag: %+.0f ms (corr %.3f), window search restricted to +/-250 ms around it\n",
                          global_ms, global_corr);
    }
    long song_off = (long)(song_start_s * TARGET_SR);
    int max_win = (int)(take.n / HOP) + 1;
    double *lags = malloc(sizeof(double) * (size_t)max_win);
    double *corrs = malloc(sizeof(double) * (size_t)max_win);
    double *wtimes = malloc(sizeof(double) * (size_t)max_win);
    if (!lags || !corrs || !wtimes) { fprintf(stderr, "out of memory\n"); return 2; }
    int nw = 0, attempted = 0;

    for (long start = 0; start + WIN <= take.n; start += HOP) {
        /* energy of the take window; skip near-silence */
        double et = 0;
        for (long i = 0; i < WIN; i++) et += (double)take.x[start + i] * take.x[start + i];
        if (et < 1e-6) continue;
        attempted++;
        double best_corr = -2, best_lag = 0;
        long lag_lo = -SEARCH, lag_hi = SEARCH;
        if (envelope && global_corr > 0.1) {
            long gc = (long)(global_ms * TARGET_SR / 1000.0);
            lag_lo = gc - TARGET_SR / 4; lag_hi = gc + TARGET_SR / 4;
            if (lag_lo < -SEARCH) lag_lo = -SEARCH;
            if (lag_hi > SEARCH) lag_hi = SEARCH;
        }
        for (long lag = lag_lo; lag <= lag_hi; lag += 40) { /* 5 ms steps */
            long s0 = song_off + start + lag;
            if (s0 < 0 || s0 + WIN > song.n) continue;
            double num = 0, es = 0;
            for (long i = 0; i < WIN; i += 2) { /* half-density for speed */
                num += (double)take.x[start + i] * song.x[s0 + i];
                es += (double)song.x[s0 + i] * song.x[s0 + i];
            }
            if (es < 1e-9) continue;
            /* num and es are half-density sums; et/2 matches that density */
            double corr = num / sqrt((et / 2.0) * es);
            if (corr > best_corr) { best_corr = corr; best_lag = (double)lag; }
        }
        if (best_corr >= MIN_CORR) {
            /* parabolic refinement around best lag (5ms grid -> sub-ms) */
            double cm = -2, cp = -2;
            for (int sgn = -1; sgn <= 1; sgn += 2) {
                long s0 = song_off + start + (long)best_lag + sgn * 40;
                if (s0 < 0 || s0 + WIN > song.n) continue;
                double num = 0, es = 0;
                for (long i = 0; i < WIN; i += 2) { num += (double)take.x[start+i]*song.x[s0+i]; es += (double)song.x[s0+i]*song.x[s0+i]; }
                if (es > 1e-9) { double c = num / sqrt((et/2.0)*es); if (sgn < 0) cm = c; else cp = c; }
            }
            if (cm > -1.5 && cp > -1.5) { double den = cm - 2*best_corr + cp;
                if (fabs(den) > 1e-12) { double off = 0.5*(cm-cp)/den; if (off > -1 && off < 1) best_lag += off * 40; } }
            lags[nw] = best_lag * 1000.0 / TARGET_SR;
            corrs[nw] = best_corr;
            wtimes[nw] = start / (double)TARGET_SR;
            if (!json) printf("window %5.2fs  lag %+8.1f ms  corr %.2f\n",
                   wtimes[nw], lags[nw], best_corr);
            nw++;
        }
    }
    if (envelope && nw >= 3) { /* beat aliases scatter; real lag follows
                                 * a line (offset + drift). RANSAC line fit,
                                 * 100 ms inliers, correlation-weighted.
                                 * A 350 ms cluster kept aliases (MV-2). */
        int *best_in = calloc((size_t)nw, sizeof(int));
        int *cur_in = calloc((size_t)nw, sizeof(int));
        double best_score = -1;
        for (int i = 0; i < nw; i++) for (int j = i; j < nw; j++) {
            double b = (j > i && wtimes[j] > wtimes[i])
                     ? (lags[j] - lags[i]) / (wtimes[j] - wtimes[i]) : 0;
            if (fabs(b) > 80.0) continue; /* >80 ms/s is alias, not drift */
            double a = lags[i] - b * wtimes[i];
            double score = 0;
            for (int k = 0; k < nw; k++) {
                cur_in[k] = fabs(lags[k] - (a + b * wtimes[k])) <= 100.0;
                if (cur_in[k]) score += 1.0 + corrs[k];
            }
            if (score > best_score) {
                best_score = score;
                memcpy(best_in, cur_in, sizeof(int) * (size_t)nw);
            }
        }
        int kept = 0;
        for (int i = 0; i < nw; i++) if (best_in[i]) {
            lags[kept] = lags[i]; corrs[kept] = corrs[i]; wtimes[kept] = wtimes[i]; kept++;
        }
        free(best_in); free(cur_in);
        if (!json) printf("continuity filter: %d of %d windows kept\n", kept, nw);
        nw = kept;
    }
    if (anchors_path && nw >= 2) {
        FILE *af = fopen(anchors_path, "w");
        if (!af) { fprintf(stderr, "cannot write anchors: %s\n", anchors_path); return 2; }
        double last_song = -1e9; int wrote = 0;
        /* full-span endpoints at median lag: inlier windows often cover
         * only the tail, and a 2 s framemap cannot retime a 10 s take */
        double *tmp = malloc(sizeof(double) * (size_t)nw);
        memcpy(tmp, lags, sizeof(double) * (size_t)nw);
        double med0 = median(tmp, nw); free(tmp);
        double dur = take.n / (double)TARGET_SR;
        if (med0 >= 0 && wtimes[0] > 0.25) {
            fprintf(af, "0.000,%.3f,start\n", med0 / 1000.0);
            last_song = med0 / 1000.0; wrote++;
        }
        for (int i = 0; i < nw; i++) {
            double rel = wtimes[i] + lags[i] / 1000.0; /* song time rel. slice */
            if (rel <= last_song + 0.25) continue; /* monotone + spacing */
            fprintf(af, "%.3f,%.3f,w%d\n", wtimes[i], rel, i);
            last_song = rel; wrote++;
        }
        if (wtimes[nw-1] < dur - 0.25 && dur + med0 / 1000.0 > last_song + 0.25) {
            fprintf(af, "%.3f,%.3f,end\n", dur, dur + med0 / 1000.0);
            wrote++;
        }
        fclose(af);
        if (!json) printf("anchors written: %d to %s\n", wrote, anchors_path);
    }
    if (nw < 3) {
        if (json) printf("{\"windows\":%d,\"song_start_s\":%.2f,\"find_corr\":%.3f,\"ambiguous\":%d,\"verdict\":\"UNMEASURED\"}\n",
                         nw, song_start_s, find_corr, find_ambig);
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
    double drift = last_med - first_med;
    { /* robust drift: median pairwise slope (Theil-Sen) x time span;
       * thirds medians flip on one outlier window (MV-2 testbed) */
        int np = nw * (nw - 1) / 2;
        double *slopes = malloc(sizeof(double) * (size_t)(np > 0 ? np : 1));
        int k = 0;
        for (int i = 0; i < nw; i++) for (int j = i + 1; j < nw; j++)
            if (wtimes[j] > wtimes[i]) slopes[k++] = (lags[j] - lags[i]) / (wtimes[j] - wtimes[i]);
        if (k > 0 && wtimes[nw-1] > wtimes[0])
            drift = median(slopes, k) * (wtimes[nw-1] - wtimes[0]);
        free(slopes);
    }
    const char *verdict = fabs(drift) > IN_SYNC_MS ? "GROWING DRIFT"
                        : fabs(med) <= IN_SYNC_MS ? "IN SYNC" : "FIXED OFFSET";
    if (json) {
        printf("{\"windows\":%d,\"windows_total\":%d,\"song_start_s\":%.2f,"
               "\"find_corr\":%.3f,\"find_second\":%.3f,\"ambiguous\":%d,"
               "\"global_lag_ms\":%.1f,\"global_corr\":%.3f,\"median_lag_ms\":%.2f,"
               "\"first_ms\":%.2f,\"last_ms\":%.2f,\"drift_ms\":%.2f,"
               "\"verdict\":\"%s\",\"confidence\":\"%s\"}\n",
               nw, attempted, song_start_s, find_corr, find_second, find_ambig,
               global_ms, global_corr,
               med, first_med, last_med, drift, verdict,
               (nw >= 8 && attempted > 0 && (double)nw / attempted >= 0.25 &&
                fabs(global_ms) <= 1400 && global_corr >= 0.12 &&
                (!find || find_corr >= 0.5)) ? "high" : "low");
        free(take.x); free(song.x); free(lags); free(corrs); free(wtimes);
        free(all); free(head); free(tail);
        return 0;
    }
    printf("windows trusted: %d of %d\n", nw, attempted);
    printf("median lag: %+.1f ms | first-third %+.1f ms | last-third %+.1f ms | drift %+.1f ms\n",
           med, first_med, last_med, drift);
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
