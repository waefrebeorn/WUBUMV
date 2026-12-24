/* superflux_main.c — c11_superflux driver (C11): two grids, mel bank, ODFS,
 * harm/f0-gated flux, summary. Reuses superflux_stft/mel/odf/flux/util. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "mir_wav.h"
#include "superflux_util.h"
#include "superflux_stft.h"
#include "superflux_mel.h"
#include "superflux_flux.h"
#include "superflux_odf.h"
#include "superflux_const.h"
#include "superflux_main.h"

int superflux_run(int argc, char **argv)
{
    if (argc != 5) sf_usage(argv[0]);
    const char *wav_path = argv[1], *f0_path = argv[2], *harm_path = argv[3], *out_dir = argv[4];

    MirWav *w = sf_read_wav(wav_path);
    size_t n = mir_wav_n(w);
    int sr = mir_wav_sr(w);
    double dur_s = (double)n / sr;

    /* ===== Grid L: librosa defaults 2048/512 (32 ms hop) ===== */
    const int L_NFFT = 2048, L_HOP = 512, L_BINS = L_NFFT / 2 + 1;
    double *Lre, *Lim;
    size_t Lnf;
    stft_complex(w, L_NFFT, L_HOP, &Lre, &Lim, &Lnf);
    double *Lmag = malloc(Lnf * (size_t)L_BINS * sizeof(double));
    if (!Lmag) sf_die("oom");
    for (size_t i = 0; i < Lnf * (size_t)L_BINS; i++)
        Lmag[i] = hypot(Lre[i], Lim[i]);

    MelBank bank = mel_bank(sr, 0.0, sr / 2.0, L_NFFT);
    double *sf = malloc(Lnf * sizeof(double));
    if (!sf) sf_die("oom");
    superflux_odf(Lmag, Lnf, L_BINS, L_NFFT, L_HOP, &bank, sf);
    sf_write_odf(out_dir, "odf_superflux_raw.txt", sf, Lnf);
    free_mel_bank(&bank);
    free(sf);

    double *cd = malloc(Lnf * sizeof(double));
    if (!cd) sf_die("oom");
    complex_odf(Lmag, Lre, Lim, Lnf, L_BINS, cd);
    sf_write_odf(out_dir, "odf_complex_raw.txt", cd, Lnf);
    free(Lre); free(Lim); free(Lmag);
    free(cd);

    /* ===== Grid S: c11_mir 1024/256 (16 ms hop) ===== */
    const int S_NFFT = 1024, S_HOP = 256, S_BINS = S_NFFT / 2 + 1;
    double *Sre, *Sim;
    size_t Snf;
    stft_complex(w, S_NFFT, S_HOP, &Sre, &Sim, &Snf);
    double *Smag = malloc(Snf * (size_t)S_BINS * sizeof(double));
    if (!Smag) sf_die("oom");
    for (size_t i = 0; i < Snf * (size_t)S_BINS; i++)
        Smag[i] = hypot(Sre[i], Sim[i]);
    free(Sre); free(Sim);

    double *fl = onset_flux(Smag, Snf, S_BINS);
    sf_write_odf(out_dir, "odf_flux_raw.txt", fl, Snf);
    free(fl);

    /* HPSS harmonic-magnitude flux */
    {
        FILE *f = fopen(harm_path, "rb");
        if (!f) sf_die("cannot open harm.bin");
        fseek(f, 0, SEEK_END);
        long hsz = ftell(f);
        fseek(f, 0, SEEK_SET);
        if (hsz % (long)(S_BINS * sizeof(double))) sf_die("harm.bin size not a multiple of 513 doubles");
        size_t hnf = (size_t)hsz / (S_BINS * sizeof(double));
        double *harm = malloc((size_t)hsz);
        if (!harm) sf_die("oom");
        if (fread(harm, 1, (size_t)hsz, f) != (size_t)hsz) sf_die("short read harm.bin");
        fclose(f);
        if (hnf != Snf)
            fprintf(stderr, "c11_superflux: WARNING harm frames %zu != stft frames %zu\n", hnf, Snf);
        double *hf = harm_flux(harm, hnf, S_BINS, Snf);
        sf_write_odf(out_dir, "odf_hpss_raw.txt", hf, Snf);
        free(harm); free(hf);
    }

    /* F0-gated flux */
    {
        FILE *f = fopen(f0_path, "r");
        if (!f) sf_die("cannot open f0 track");
        size_t cap = 1 << 15, nf0 = 0;
        double *f0 = malloc(cap * sizeof(double));
        int *voiced = malloc(cap * sizeof(int));
        if (!f0 || !voiced) sf_die("oom");
        double fv; int vv;
        while (fscanf(f, "%lf %d", &fv, &vv) == 2) {
            if (nf0 == cap) {
                cap *= 2;
                f0 = realloc(f0, cap * sizeof(double));
                voiced = realloc(voiced, cap * sizeof(int));
                if (!f0 || !voiced) sf_die("oom");
            }
            f0[nf0] = fv;
            voiced[nf0] = vv;
            nf0++;
        }
        fclose(f);
        double bin_hz = (double)sr / S_NFFT;
        double *gf = f0gated_flux(Smag, Snf, S_BINS, f0, voiced, nf0, bin_hz, sr, S_HOP);
        sf_write_odf(out_dir, "odf_f0gated_raw.txt", gf, Snf);
        free(f0); free(voiced); free(gf);
    }

    /* summary */
    {
        char path[1024];
        snprintf(path, sizeof path, "%s/summary.json", out_dir);
        FILE *f = fopen(path, "w");
        if (!f) sf_die("cannot write summary");
        fprintf(f, "{\n \"tool\": \"c11_superflux\",\n \"wav\": \"%s\",\n \"sr\": %d,\n \"n_samples\": %zu,\n \"duration_s\": %.4f,\n",
                wav_path, sr, n, dur_s);
        fprintf(f, " \"grid_librosa\": {\"n_fft\": %d, \"hop\": %d, \"hop_s\": %.6f, \"n_frames\": %zu},\n",
                L_NFFT, L_HOP, (double)L_HOP / sr, Lnf);
        fprintf(f, " \"grid_mir\": {\"n_fft\": %d, \"hop\": %d, \"hop_s\": %.6f, \"n_frames\": %zu}\n}\n",
                S_NFFT, S_HOP, (double)S_HOP / sr, Snf);
        fclose(f);
    }
    free(Smag);
    mir_wav_free(w);
    fprintf(stderr, "c11_superflux: grid L %zu frames, grid S %zu frames, %.2f s\n", Lnf, Snf, dur_s);
    return 0;
}