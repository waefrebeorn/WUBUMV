/* mir_snap.c — c11_mir `snap` mode: word-time snapper (C11).
 * Given faster-whisper word times (SONG_WORDS.json) and the flux onset
 * envelope from the same STFT front end, snap each word onset to the
 * nearest strong onset within +-window_s under a monotonicity constraint.
 * A small DP lattice (per-state cost + predecessor + backtrack), not a
 * copy of the beat tracker. No neural model.
 *
 * Build: see Makefile. Usage: c11_mir snap <wav16k> <words.json> <out.json>
 *        [--window 0.4] [--lambda 2.0] [--flux mix|vocal] [--dump-flux f.txt]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_wav.h"
#include "mir_stft.h"
#include "mir_onset.h"
#include "mir_json.h"
#include "mir_snap.h"
#include "json.h"   /* LEGO'd libjson (slermes lib/libjson) */

#define SNAP_PEAK_FLOOR 0.05   /* peak must reach 5% of track-max flux */
#define SNAP_STRONG_PEAK 0.20  /* flux at/above this = strong peak (cost 0) */
#define SNAP_WEAK_COST 0.5     /* weak-peak onset cost */
#define SNAP_OFFPEAK_COST 1.0  /* off-peak (stay off an onset) onset cost */
#define SNAP_GAP_ENERGY 0.05   /* 5-frame mean vocal-band energy below this = a gap */
#define SNAP_VOCAL_LO 300.0    /* vocal band for --flux vocal + gap test */
#define SNAP_VOCAL_HI 3400.0

typedef struct { char *word; double start, end, prob; int has_prob; } SnapWord;

typedef struct {
    double snapped;     /* snapped onset time (s) */
    long frame;         /* snapped frame */
    int on_peak;        /* snapped frame is a flux local maximum */
    double flux_at;     /* flux at snapped frame */
    double flux_asr;    /* flux at ASR frame */
    int gap_asr, gap_snap;
} SnapResult;

/* Read {"words": [{"word","start","end","prob"}, ...]} via the LEGO'd
 * libjson (slermes lib/libjson — user's own code). */
static SnapWord *read_words(const char *path, size_t *n_out)
{
    char *err = NULL;
    json_t *doc = json_parse_file(path, &err);
    if (!doc) { fprintf(stderr, "snap: cannot parse %s: %s\n", path, err ? err : "?"); free(err); exit(1); }
    json_t *arr = json_obj_get(doc, "words");
    if (!arr || arr->type != JSON_ARRAY) { fprintf(stderr, "snap: no \"words\" array in %s\n", path); exit(1); }
    size_t n = json_len(arr);
    SnapWord *ws = calloc(n ? n : 1, sizeof(SnapWord));
    if (!ws) mir_die("oom");
    for (size_t i = 0; i < n; i++) {
        json_t *o = json_get(arr, i);
        if (!o || o->type != JSON_OBJECT) { fprintf(stderr, "snap: word %zu is not an object\n", i); exit(1); }
        json_t *w = json_obj_get(o, "word");
        const char *s = (w && w->type == JSON_STRING && w->str_val) ? w->str_val : "?";
        ws[i].word = strdup(s);
        if (!ws[i].word) mir_die("oom");
        ws[i].start = json_get_num(o, "start", 0.0);
        ws[i].end = json_get_num(o, "end", 0.0);
        ws[i].has_prob = json_obj_get(o, "prob") != NULL;
        ws[i].prob = json_get_num(o, "prob", 0.0);
    }
    json_free(doc);
    *n_out = n;
    return ws;
}

/* Tiered onset cost for the DP: strong peak is free, weak peak half
 * price, off-peak full price. */
static double onset_cost(double f)
{
    if (f >= SNAP_STRONG_PEAK) return 0.0;
    if (f >= SNAP_PEAK_FLOOR) return SNAP_WEAK_COST;
    return SNAP_OFFPEAK_COST;
}

/* Gap test on the vocal-band ENERGY envelope: 5-frame mean energy
 * below SNAP_GAP_ENERGY means the voice is absent at that frame. */
static int in_gap(const double *en, size_t n, size_t fi)
{
    double s = 0.0; int cnt = 0;
    for (long k = (long)fi - 2; k <= (long)fi + 2; k++) {
        if (k >= 0 && (size_t)k < n) { s += en[k]; cnt++; }
    }
    return cnt > 0 && (s / cnt) < SNAP_GAP_ENERGY;
}

/* Candidate frames for one word: local maxima of flux inside
 * [asr - window, asr + window] at or above SNAP_PEAK_FLOOR, plus the
 * ASR frame itself. Returned ascending, deduped. */
static size_t word_candidates(const double *flux, size_t n, double hop_s,
                              double asr, double window_s, long *cands)
{
    long lo_f = (long)llround((asr - window_s) / hop_s);
    long hi_f = (long)llround((asr + window_s) / hop_s);
    if (lo_f < 0) lo_f = 0;
    if (hi_f > (long)n - 1) hi_f = (long)n - 1;
    long stay = (long)llround(asr / hop_s);
    if (stay < 0) stay = 0;
    if (stay > (long)n - 1) stay = (long)n - 1;
    size_t cnt = 0;
    for (long f = lo_f; f <= hi_f; f++) {
        if (f == stay) continue; /* stay inserted in order below */
        double v = flux[f];
        if (v < SNAP_PEAK_FLOOR) continue;
        double vl = (f > 0) ? flux[f - 1] : -1.0;
        double vr = (f + 1 < (long)n) ? flux[f + 1] : -1.0;
        if (v >= vl && v > vr) cands[cnt++] = f;
    }
    size_t pos = 0;
    while (pos < cnt && cands[pos] < stay) pos++;
    if (pos < cnt && cands[pos] == stay) return cnt; /* stay is already a peak */
    memmove(&cands[pos + 1], &cands[pos], (cnt - pos) * sizeof(long));
    cands[pos] = stay;
    return cnt + 1;
}

static void snap_words(const double *flux, const double *vocal_en, size_t n, double hop_s,
                       const SnapWord *ws, size_t nw,
                       double window_s, double lambda, SnapResult *res)
{
    long win_f = (long)llround(window_s / hop_s) + 2;
    size_t maxc = (size_t)(2 * win_f + 1);
    long *cand = malloc(nw * maxc * sizeof(long));
    size_t *ncand = malloc(nw * sizeof(size_t));
    double *cost = malloc(nw * maxc * sizeof(double));
    double *dp = malloc(nw * maxc * sizeof(double));
    int *prev = malloc(nw * maxc * sizeof(int));
    if (!cand || !ncand || !cost || !dp || !prev) mir_die("oom");
    for (size_t i = 0; i < nw; i++) {
        ncand[i] = word_candidates(flux, n, hop_s, ws[i].start, window_s, &cand[i * maxc]);
        for (size_t j = 0; j < ncand[i]; j++) {
            long f = cand[i * maxc + j];
            double t = (double)f * hop_s;
            cost[i * maxc + j] = lambda * fabs(t - ws[i].start) + onset_cost(flux[f]);
        }
    }
    for (size_t i = 0; i < nw; i++) {
        for (size_t j = 0; j < ncand[i]; j++) {
            double best = 1e100; int bestk = -1;
            if (i == 0) { best = 0.0; }
            else {
                for (size_t k = 0; k < ncand[i - 1]; k++) {
                    if (cand[(i - 1) * maxc + k] > cand[i * maxc + j]) break;
                    double v = dp[(i - 1) * maxc + k];
                    if (v < best) { best = v; bestk = (int)k; }
                }
            }
            dp[i * maxc + j] = cost[i * maxc + j] + best;
            prev[i * maxc + j] = bestk;
        }
    }
    size_t bj = 0;
    for (size_t j = 1; j < ncand[nw - 1]; j++)
        if (dp[(nw - 1) * maxc + j] < dp[(nw - 1) * maxc + bj]) bj = j;
    for (long i = (long)nw - 1; i >= 0; i--) {
        long f = cand[(size_t)i * maxc + bj];
        res[i].frame = f;
        res[i].snapped = (double)f * hop_s;
        res[i].flux_at = flux[f];
        long stay = (long)llround(ws[i].start / hop_s);
        if (stay < 0) stay = 0;
        if (stay > (long)n - 1) stay = (long)n - 1;
        double vl = (f > 0) ? flux[f - 1] : -1.0;
        double vr = (f + 1 < (long)n) ? flux[f + 1] : -1.0;
        res[i].on_peak = (flux[f] >= vl && flux[f] > vr);
        res[i].flux_asr = flux[stay];
        res[i].gap_asr = in_gap(vocal_en, n, (size_t)stay);
        res[i].gap_snap = in_gap(vocal_en, n, (size_t)f);
        bj = (size_t)prev[(size_t)i * maxc + bj];
    }
    free(cand); free(ncand); free(cost); free(dp); free(prev);
}

static void write_snap_json(const char *path, const SnapWord *ws, const SnapResult *res,
                            size_t nw, double window_s, double lambda, const char *flux_kind,
                            const char *wav_name, const char *words_name)
{
    FILE *f = fopen(path, "w");
    if (!f) mir_die("cannot open out json");
    size_t n_moved = 0, n_gap_before = 0, n_gap_after = 0, n_onpeak = 0;
    double *ac = malloc(nw * sizeof(double));
    if (!ac) mir_die("oom");
    for (size_t i = 0; i < nw; i++) {
        double c = fabs(res[i].snapped - ws[i].start);
        ac[i] = c;
        if (c > 0.008) n_moved++;
        if (res[i].gap_asr) n_gap_before++;
        if (res[i].gap_snap) n_gap_after++;
        if (res[i].on_peak) n_onpeak++;
    }
    qsort(ac, nw, sizeof(double), mir_cmp_double);
    double med = (nw % 2) ? ac[nw / 2] : 0.5 * (ac[nw / 2 - 1] + ac[nw / 2]);
    double mean = 0.0; for (size_t i = 0; i < nw; i++) mean += ac[i]; mean /= (double)nw;
    free(ac);
    fprintf(f, "{\n  \"tool\": \"c11_mir snap (sprint 5)\",\n");
    fprintf(f, "  \"wav\": \"%s\",\n  \"words_file\": \"%s\",\n", wav_name, words_name);
    fprintf(f, "  \"window_s\": %.3f,\n  \"lambda\": %.3f,\n  \"flux\": \"%s\",\n", window_s, lambda, flux_kind);
    fprintf(f, "  \"n_words\": %zu,\n  \"n_moved\": %zu,\n  \"median_abs_correction_s\": %.4f,\n  \"mean_abs_correction_s\": %.4f,\n", nw, n_moved, med, mean);
    fprintf(f, "  \"n_gap_asr\": %zu,\n  \"n_gap_snapped\": %zu,\n  \"n_on_peak\": %zu,\n", n_gap_before, n_gap_after, n_onpeak);
    fprintf(f, "  \"words\": [\n");
    for (size_t i = 0; i < nw; i++) {
        char *esc = json_escape_string(ws[i].word);
        fprintf(f, "    {\"word\": %s, \"asr_start\": %.3f, \"asr_end\": %.3f, \"prob\": %.3f, \"snapped_start\": %.3f, \"correction_s\": %.3f, \"moved\": %s, \"on_peak\": %s, \"flux_at_snapped\": %.4f, \"flux_at_asr\": %.4f, \"gap_asr\": %s, \"gap_snapped\": %s}%s\n",
                esc ? esc : "\"?\"",
                ws[i].start, ws[i].end, ws[i].prob, res[i].snapped, res[i].snapped - ws[i].start,
                (fabs(res[i].snapped - ws[i].start) > 0.008) ? "true" : "false",
                res[i].on_peak ? "true" : "false",
                res[i].flux_at, res[i].flux_asr,
                res[i].gap_asr ? "true" : "false",
                res[i].gap_snap ? "true" : "false",
                (i + 1 < nw) ? "," : "");
        free(esc);
    }
    fprintf(f, "  ]\n}\n");
    fclose(f);
}

int mir_snap_run(int argc, char **argv, int argi)
{
    if (argc - argi < 3) {
        fprintf(stderr, "usage: %s snap <wav16k-mono> <words.json> <out.json> "
                        "[--window 0.4] [--lambda 2.0] [--flux mix|vocal] "
                        "[--dump-flux flux.txt]\n", argv[0]);
        return 1;
    }
    const char *wav_path = argv[argi++];
    const char *words_path = argv[argi++];
    const char *out_path = argv[argi++];
    double window_s = 0.4, lambda = 2.0;
    const char *flux_kind = "mix";
    const char *flux_path = NULL;
    for (; argi < argc; argi++) {
        if (!strcmp(argv[argi], "--window") && argi + 1 < argc) window_s = atof(argv[++argi]);
        else if (!strcmp(argv[argi], "--lambda") && argi + 1 < argc) lambda = atof(argv[++argi]);
        else if (!strcmp(argv[argi], "--flux") && argi + 1 < argc) flux_kind = argv[++argi];
        else if (!strcmp(argv[argi], "--dump-flux") && argi + 1 < argc) flux_path = argv[++argi];
        else { fprintf(stderr, "c11_mir snap: unknown option %s\n", argv[argi]); return 1; }
    }
    if (strcmp(flux_kind, "mix") && strcmp(flux_kind, "vocal")) {
        fprintf(stderr, "c11_mir snap: --flux must be mix|vocal\n"); return 1;
    }
    MirWav *w = mir_wav_read(wav_path);
    if (mir_wav_sr(w) != SR_EXPECT) { fprintf(stderr, "c11_mir: expected %d Hz, got %d Hz\n", SR_EXPECT, mir_wav_sr(w)); return 1; }
    double hop_s;
    MirMag *mg = mir_stft_mag(w, &hop_s);
    size_t nframes = mir_mag_frames(mg);
    double *flux = !strcmp(flux_kind, "vocal")
        ? mir_band_flux(mg, (double)mir_wav_sr(w), SNAP_VOCAL_LO, SNAP_VOCAL_HI)
        : mir_onset_flux(mg);
    double *vocal_en = mir_band_energy(mg, (double)mir_wav_sr(w), SNAP_VOCAL_LO, SNAP_VOCAL_HI);
    size_t nw;
    SnapWord *ws = read_words(words_path, &nw);
    if (nw == 0) { fprintf(stderr, "snap: no words in %s\n", words_path); return 1; }
    SnapResult *res = calloc(nw, sizeof(SnapResult));
    if (!res) mir_die("oom");
    snap_words(flux, vocal_en, nframes, hop_s, ws, nw, window_s, lambda, res);
    write_snap_json(out_path, ws, res, nw, window_s, lambda, flux_kind, wav_path, words_path);
    if (flux_path) {
        FILE *f = fopen(flux_path, "w");
        if (!f) mir_die("cannot open flux dump");
        for (size_t i = 0; i < nframes; i++) fprintf(f, "%.6f\n", flux[i]);
        fclose(f);
    }
    size_t n_moved = 0, n_gap_before = 0, n_gap_after = 0;
    for (size_t i = 0; i < nw; i++) {
        if (fabs(res[i].snapped - ws[i].start) > 0.008) n_moved++;
        if (res[i].gap_asr) n_gap_before++;
        if (res[i].gap_snap) n_gap_after++;
    }
    fprintf(stderr, "snap: %zu words, %zu moved, gaps %zu -> %zu (flux %s, window %.2fs, lambda %.2f)\n",
            nw, n_moved, n_gap_before, n_gap_after, flux_kind, window_s, lambda);
    for (size_t i = 0; i < nw; i++) free(ws[i].word);
    free(ws);
    free(res);
    free(vocal_en);
    free(flux);
    mir_mag_free(mg);
    mir_wav_free(w);
    return 0;
}