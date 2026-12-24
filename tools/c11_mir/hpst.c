/* hpst.c — c11_hpss split logic: HPSS masks + RMS-VAD + selftest (C11).
 * Reuses the shared mir_* STFT/Wav/util core (no duplicated FFT/STFT/Wav reader). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_wav.h"
#include "mir_stft.h"
#include "hpst_const.h"
#include "hpst_median.h"
#include "hpst_masks.h"
#include "hpst_vad.h"
#include "hpst_json.h"
#include "hpst.h"

static int hpst_selftest_median(void)
{
    const int N = 500, K = 31, h = K / 2;
    double in[N], out[N];
    uint32_t s = 12345;
    for (int i = 0; i < N; i++) {
        s = s * 1664525u + 1013904223u;
        in[i] = (double)((s >> 16) % 7); /* values 0..6: many duplicates */
    }
    hpst_sliding_median(in, N, K, out);
    for (int i = 0; i < N; i++) {
        double win[K];
        for (int j = 0; j < K; j++) {
            int idx = i + j - h;
            if (idx < 0) idx = -idx;
            if (idx >= N) idx = 2 * N - 2 - idx;
            win[j] = in[idx];
        }
        qsort(win, (size_t)K, sizeof(double), mir_cmp_double);
        if (out[i] != win[K / 2]) {
            printf("MEDIAN SELFTEST FAIL at i=%d: got %g want %g\n",
                   i, out[i], win[K / 2]);
            return 1;
        }
    }
    printf("MEDIAN SELFTEST PASS (%d values, K=%d)\n", N, K);
    return 0;
}

int hpst_run(int argc, char **argv)
{
    if (argc == 2 && strcmp(argv[1], "--selftest-median") == 0)
        return hpst_selftest_median();
    if (argc < 3) {
        fprintf(stderr, "usage: %s <wav16k-mono> <out.json> [--dump-env env.txt] [--dump-harm harm.bin]\n", argv[0]);
        return 1;
    }
    const char *wav_path = argv[1];
    const char *out_path = argv[2];
    const char *env_path = NULL;
    const char *harm_path = NULL;
    for (int i = 3; i < argc; i++) {
        if (!strcmp(argv[i], "--dump-env") && i + 1 < argc) env_path = argv[++i];
        else if (!strcmp(argv[i], "--dump-harm") && i + 1 < argc) harm_path = argv[++i];
        else { fprintf(stderr, "c11_hpss: unknown option %s\n", argv[i]); return 1; }
    }
    clock_t t0 = clock();

    MirWav *w = mir_wav_read(wav_path);
    if (mir_wav_sr(w) != SR_EXPECT) { fprintf(stderr, "c11_hpss: expected %d Hz, got %d Hz\n", SR_EXPECT, mir_wav_sr(w)); return 1; }
    double dur = (double)mir_wav_n(w) / mir_wav_sr(w);
    fprintf(stderr, "wav: %zu samples, %.2fs @ %d Hz\n", mir_wav_n(w), dur, mir_wav_sr(w));

    double hop_s;
    MirMag *mg = mir_stft_mag(w, &hop_s);
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    fprintf(stderr, "stft: %zu frames, hop %.4fs\n", nframes, hop_s);

    double *harm = malloc(nframes * NBINS * sizeof(double));
    double *perc = malloc(nframes * NBINS * sizeof(double));
    if (!harm || !perc) mir_die("oom");
    clock_t t1 = clock();
    hpst_masks(mg, harm, perc);
    double hpss_s = (double)(clock() - t1) / CLOCKS_PER_SEC;
    fprintf(stderr, "hpss: %.2fs\n", hpss_s);

    double tot = 0.0, th = 0.0;
    for (size_t i = 0; i < nframes * NBINS; i++) {
        tot += mag[i] * mag[i];
        th += harm[i] * harm[i];
    }
    double harm_share = (tot > 0.0) ? th / tot : 0.0;
    fprintf(stderr, "harmonic share: %.4f\n", harm_share);

    int b_lo = (int)ceil(VOC_LO_HZ / ((double)mir_wav_sr(w) / FRAME));
    int b_hi = (int)floor(VOC_HI_HZ / ((double)mir_wav_sr(w) / FRAME));
    if (b_lo < 0) b_lo = 0;
    if (b_hi >= NBINS) b_hi = NBINS - 1;
    double *env_voc = hpst_band_power(harm, nframes, b_lo, b_hi);
    double *env_full = hpst_band_power(harm, nframes, 0, NBINS - 1);
    fprintf(stderr, "vocal band: bins %d..%d (%.0f-%.0f Hz)\n", b_lo, b_hi, VOC_LO_HZ, VOC_HI_HZ);

    if (harm_path) {
        FILE *f = fopen(harm_path, "wb");
        if (!f) mir_die("cannot write harm dump");
        if (fwrite(harm, sizeof(double), nframes * NBINS, f) != nframes * NBINS)
            mir_die("short harm write");
        fclose(f);
        fprintf(stderr, "harmonic mag dumped to %s (%zu frames x %d bins)\n",
                harm_path, nframes, NBINS);
    }

    if (env_path) {
        FILE *f = fopen(env_path, "w");
        if (!f) mir_die("cannot write env dump");
        for (size_t t = 0; t < nframes; t++)
            fprintf(f, "%.4f %.6e %.6e\n", t * hop_s, env_voc[t], env_full[t]);
        fclose(f);
        fprintf(stderr, "envelope dumped to %s\n", env_path);
    }

    size_t cap = nframes + 2;
    Segment *segs_voc = malloc(cap * sizeof(Segment));
    Segment *segs_full = malloc(cap * sizeof(Segment));
    if (!segs_voc || !segs_full) mir_die("oom");
    size_t n_voc = hpst_rms_vad(env_voc, nframes, hop_s, dur, segs_voc, cap);
    size_t n_full = hpst_rms_vad(env_full, nframes, hop_s, dur, segs_full, cap);
    fprintf(stderr, "segments: vocal-band %zu, full-band %zu\n", n_voc, n_full);

    double total_s = (double)(clock() - t0) / CLOCKS_PER_SEC;
    fprintf(stderr, "total: %.2fs\n", total_s);

    FILE *o = fopen(out_path, "w");
    if (!o) mir_die("cannot write output json");
    fprintf(o, "{\n  \"tool\": \"c11_hpss (SLERM, C11 HPSS + RMS-VAD segmenter)\",\n");
    fprintf(o, "  \"input\": \"%s\",\n  \"sample_rate\": %d, \"duration_s\": %.3f,\n", wav_path, mir_wav_sr(w), dur);
    fprintf(o, "  \"hop_s\": %.4f, \"n_frames\": %zu,\n", hop_s, nframes);
    fprintf(o, "  \"hpss_kernel_time_frames\": %d, \"hpss_kernel_freq_bins\": %d,\n", KT, KF);
    fprintf(o, "  \"vocal_band_hz\": [%.0f, %.0f], \"vocal_bins\": [%d, %d],\n", VOC_LO_HZ, VOC_HI_HZ, b_lo, b_hi);
    fprintf(o, "  \"vad\": {\"thr_frac_p99\": %.2f, \"min_silence_s\": %.1f, \"max_len_s\": %.1f, \"min_len_s\": %.1f, \"pad_s\": %.1f},\n",
            VAD_THR_FRAC, VAD_MIN_SIL, VAD_MAX_LEN, VAD_MIN_LEN, VAD_PAD);
    fprintf(o, "  \"harmonic_share\": %.4f,\n", harm_share);
    fprintf(o, "  \"hpss_s\": %.2f, \"total_s\": %.2f,\n", hpss_s, total_s);
    fprintf(o, "  \"n_segments_vocal\": %zu,\n  \"segments_vocal\": ", n_voc);
    hpst_json_segments(o, segs_voc, n_voc);
    fprintf(o, ",\n  \"n_segments_full\": %zu,\n  \"segments_full\": ", n_full);
    hpst_json_segments(o, segs_full, n_full);
    fputs("\n}\n", o);
    fclose(o);
    fprintf(stderr, "wrote %s\n", out_path);
    free(harm); free(perc);
    free(env_voc); free(env_full);
    free(segs_voc); free(segs_full);
    mir_mag_free(mg);
    mir_wav_free(w);
    return 0;
}