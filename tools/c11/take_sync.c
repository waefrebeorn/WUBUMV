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
 * Usage: ./take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope] [--json]
 *   --song-start: where the take's slice begins in the song (default 0)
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
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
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
        if (memcmp(buf + off, "fmt ", 4) == 0) {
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
    if (!data || channels < 1 || sr <= 0 || !((format == 1 && (bits == 16 || bits == 24 || bits == 32)) || (format == 3 && bits == 32))) { free(buf); return -1; }
    int bytes = bits / 8;
    long frames = data_len / (bytes * channels);
    float *mono = malloc(sizeof(float) * (size_t)frames);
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
    /* decimate to TARGET_SR by block averaging */
    int step = sr / TARGET_SR;
    if (step < 1) step = 1;
    long out_n = frames / step;
    float *out = malloc(sizeof(float) * (size_t)out_n);
    for (long i = 0; i < out_n; i++) {
        double s = 0;
        for (int k = 0; k < step; k++) s += mono[i * step + k];
        out[i] = (float)(s / step);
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

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "--help")) { printf("take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope] [--json]\n"); return 0; }
    if (argc < 3) {
        fprintf(stderr, "usage: take_sync TAKE.wav SONG.wav [--song-start SECONDS] [--envelope] [--json]\n");
        return 2;
    }
    double song_start_s = 0.0; int json = 0, envelope = 0;
    for (int i = 3; i < argc; i++) {
        if (strcmp(argv[i], "--song-start") == 0 && i + 1 < argc) song_start_s = atof(argv[++i]);
        else if (strcmp(argv[i], "--json") == 0) json = 1;
        else if (strcmp(argv[i], "--envelope") == 0) envelope = 1;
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
            for (long i = 0; i < n; i++) { acc += fabs(x[i]); if (i >= 80) acc -= fabs(x[i-80]);
                y[i] = (float)(acc / (i < 80 ? i+1 : 80)); }
            /* remove DC so correlation sees shape, not loudness */
            double mean = 0; for (long i = 0; i < n; i++) mean += y[i]; mean /= n;
            for (long i = 0; i < n; i++) y[i] = (float)(y[i] - mean);
            free(x); both[b]->x = y; }
    }
    long song_off = (long)(song_start_s * TARGET_SR);
    int max_win = (int)(take.n / HOP) + 1;
    double *lags = malloc(sizeof(double) * (size_t)max_win);
    double *corrs = malloc(sizeof(double) * (size_t)max_win);
    int nw = 0;

    for (long start = 0; start + WIN <= take.n; start += HOP) {
        /* energy of the take window; skip near-silence */
        double et = 0;
        for (long i = 0; i < WIN; i++) et += (double)take.x[start + i] * take.x[start + i];
        if (et < 1e-6) continue;
        double best_corr = -2, best_lag = 0;
        for (long lag = -SEARCH; lag <= SEARCH; lag += 40) { /* 5 ms steps */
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
            printf("window %5.2fs  lag %+8.1f ms  corr %.2f\n",
                   start / (double)TARGET_SR, lags[nw], best_corr);
            nw++;
        }
    }
    if (envelope && nw >= 3) { /* beat periodicity aliases lags; largest cluster wins */
        int best_i = 0, best_c = 0;
        for (int i = 0; i < nw; i++) { int c = 0;
            for (int j = 0; j < nw; j++) if (fabs(lags[j] - lags[i]) <= 350.0) c++;
            if (c > best_c) { best_c = c; best_i = i; } }
        double ref = lags[best_i]; int kept = 0;
        for (int i = 0; i < nw; i++) if (fabs(lags[i] - ref) <= 350.0) {
            lags[kept] = lags[i]; corrs[kept] = corrs[i]; kept++; }
        printf("continuity filter: %d of %d windows kept\n", kept, nw); nw = kept;
    }
    if (nw < 3) {
        printf("verdict: UNMEASURED — only %d trusted window(s); the take may be the wrong passage, or too quiet to correlate\n", nw);
        return 0;
    }
    double *all = malloc(sizeof(double) * (size_t)nw);
    memcpy(all, lags, sizeof(double) * (size_t)nw);
    double med = median(all, nw);
    int third = nw / 3;
    double first_med = median(lags, third > 0 ? third : 1);
    double *tail = malloc(sizeof(double) * (size_t)(nw - 2 * third));
    memcpy(tail, lags + 2 * third, sizeof(double) * (size_t)(nw - 2 * third));
    double last_med = median(tail, nw - 2 * third);
    double drift = last_med - first_med;
    if (json) printf("{\"windows\":%d,\"median_lag_ms\":%.2f,\"drift_ms\":%.2f}\n", nw, med, drift);
    printf("windows trusted: %d of %d\n", nw, (int)(take.n / HOP));
    printf("median lag: %+.1f ms | first-third %+.1f ms | last-third %+.1f ms | drift %+.1f ms\n",
           med, first_med, last_med, drift);
    if (fabs(drift) > IN_SYNC_MS)
        printf("verdict: GROWING DRIFT — do not apply a global nudge; the timing interpretation or the join is wrong\n");
    else if (fabs(med) <= IN_SYNC_MS)
        printf("verdict: IN SYNC — offset within %.0f ms, leave it alone\n", IN_SYNC_MS);
    else
        printf("verdict: FIXED OFFSET %+.1f ms — a single shift of the take's sound by %+.1f ms aligns it\n", med, -med);
    return 0;
}
