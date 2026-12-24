/* tsm_run.c — c11_tsm run driver (C11). Parses opts (tsm_util), reads the wav
 * via the shared mir_wav (int16 -> double), dispatches ola/hp/pv/m7, writes via
 * tsm_wav write_wav (the deliverable 16-bit writer), prints stats. The DSP is
 * in tsm_pv/tsm_ola/tsm_tsm/tsm_m7, reusing the shared mir_fft, mir_hann windows, and mir_wav. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mir_const.h"
#include "mir_wav.h"
#include "tsm_const.h"
#include "tsm_util.h"
#include "tsm_wav.h"
#include "tsm_ola.h"
#include "tsm_tsm.h"
#include "tsm_pv.h"
#include "tsm_m7.h"
#include "tsm_run.h"

int tsm_run(int argc, char **argv)
{
    if (argc < 2) usage();
    const char *mode = argv[1];
    const char *in_path = opt_val(argc, argv, "--in");
    const char *out_path = opt_val(argc, argv, "--out");
    const char *alpha_s = opt_val(argc, argv, "--alpha");
    if (!in_path || !out_path || !alpha_s) usage();
    double alpha = strtod(alpha_s, NULL);
    if (alpha <= 0.0) tsm_die("alpha must be > 0");
    double t0 = now_s();

    MirWav *w = mir_wav_read(in_path);
    if (mir_wav_sr(w) != SR_EXPECT)
        tsm_die("wav sr must be %d, got %d", SR_EXPECT, mir_wav_sr(w));
    size_t n = mir_wav_n(w);
    int sr = mir_wav_sr(w);
    const int16_t *pcm = mir_wav_pcm(w);
    double *y = malloc(n * sizeof(double));
    if (!y) tsm_die("oom");
    for (size_t i = 0; i < n; i++) y[i] = (double)pcm[i] / 32768.0;

    if (strcmp(mode, "ola") == 0) {
        size_t ol;
        double *out = ola_stretch(y, n, alpha, &ol);
        write_wav(out_path, out, ol, sr);
        fprintf(stderr, "ola: in %zu (%.3fs) alpha %.4g -> out %zu (%.3fs) in %.2fs\n",
                n, (double)n / sr, alpha, ol, (double)ol / sr, now_s() - t0);
        free(out);
    } else if (strcmp(mode, "hp") == 0) {
        size_t ol;
        double *out = hp_tsm(y, n, alpha, &ol);
        write_wav(out_path, out, ol, sr);
        fprintf(stderr, "hp: in %zu (%.3fs) alpha %.4g -> out %zu (%.3fs) in %.2fs\n",
                n, (double)n / sr, alpha, ol, (double)ol / sr, now_s() - t0);
        free(out);
    } else if (strcmp(mode, "pv") == 0) {
        size_t ol;
        double *out = pv_stretch(y, n, alpha, &ol);
        write_wav(out_path, out, ol, sr);
        fprintf(stderr, "pv: in %zu (%.3fs) alpha %.4g -> out %zu (%.3fs) in %.2fs\n",
                n, (double)n / sr, alpha, ol, (double)ol / sr, now_s() - t0);
        free(out);
    } else if (strcmp(mode, "m7") == 0) {
        const char *hits_s = opt_val(argc, argv, "--hits");
        const char *song_s = opt_val(argc, argv, "--song");
        if (!hits_s || !song_s) usage();
        double hits[128], song[128];
        int nh = parse_list(hits_s, hits, 128);
        int ns = parse_list(song_s, song, 128);
        if (nh < 1 || ns != nh) tsm_die("hits and song must be non-empty lists of equal length");
        double song_rel[128];
        for (int i = 0; i < nh; i++) song_rel[i] = song[i] - song[0];
        double guard = 0.5, opguard = 0.7;
        const char *g = opt_val(argc, argv, "--guard");
        const char *og = opt_val(argc, argv, "--opguard");
        if (g) guard = strtod(g, NULL);
        if (og) opguard = strtod(og, NULL);
        int guard_on = !opt_flag(argc, argv, "--no-guard");
        char **words = NULL;
        int nwords = parse_words(opt_val(argc, argv, "--words"), &words);
        const char *take = opt_val(argc, argv, "--take");
        if (!take) take = "take";
        M7Result r = m7_run(y, n, hits, nh, song_rel, alpha, sr,
                            guard, opguard, guard_on);
        write_wav(out_path, r.out, r.out_n, sr);
        double secs = now_s() - t0;
        fprintf(stderr, "m7: in %zu (%.3fs) alpha %.4g -> out %zu (%.3fs) "
                        "gaps [", n, (double)n / sr, alpha,
                r.out_n, (double)r.out_n / sr);
        for (int i = 0; i < r.ngaps; i++)
            fprintf(stderr, "%s%.3f%s", i ? ", " : "", r.gaps[i].alpha3,
                    r.gaps[i].flag == 2 ? "!" : r.gaps[i].flag == 1 ? "?" : "");
        fprintf(stderr, "] hit_id %.2g in %.2fs\n", r.hit_max_abs_diff, secs);
        for (int i = 0; i < r.ngaps; i++)
            if (r.gaps[i].flag) {
                fprintf(stderr, "  FLAG %s gap %d alpha %.3f in [%.3f, %.3f]s word %d%s%s",
                        r.gaps[i].flag == 2 ? "HARD" : "WARN", r.gaps[i].gap_no,
                        r.gaps[i].alpha3,
                        (double)r.gaps[i].in_a / sr, (double)r.gaps[i].in_b / sr,
                        r.gaps[i].word_idx,
                        (words && r.gaps[i].word_idx >= 0 && r.gaps[i].word_idx < nwords) ? " '" : "",
                        (words && r.gaps[i].word_idx >= 0 && r.gaps[i].word_idx < nwords) ? words[r.gaps[i].word_idx] : "");
                if (words && r.gaps[i].word_idx >= 0 && r.gaps[i].word_idx < nwords)
                    fprintf(stderr, "'\n");
                else
                    fprintf(stderr, "\n");
            }
        const char *json_path = opt_val(argc, argv, "--json");
        if (json_path)
            write_m7_json(json_path, &r, take, alpha, sr, guard, opguard,
                          guard_on, words, nwords, secs);
        free(r.out);
        free(r.gaps);
        free(r.centre_err_s);
        for (int i = 0; i < nwords; i++) free(words[i]);
        free(words);
    } else {
        usage();
    }
    free(y);
    mir_wav_free(w);
    return 0;
}