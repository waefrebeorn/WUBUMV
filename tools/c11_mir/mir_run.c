/* mir_run.c — c11_mir beats/features mode driver (C11). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mir_const.h"
#include "mir_util.h"
#include "mir_wav.h"
#include "mir_stft.h"
#include "mir_onset.h"
#include "mir_beat.h"
#include "mir_features.h"
#include "mir_json.h"
#include "mir_run.h"

int mir_run_beats_features(int argc, char **argv, int argi)
{
    const char *prog = argv[0];
    int mode_features = 0;
    if (argi < argc && (!strcmp(argv[argi], "beats") || !strcmp(argv[argi], "features"))) {
        mode_features = !strcmp(argv[argi], "features");
        argi++;
    }
    if (argc - argi < 2) {
        fprintf(stderr, "usage: %s [beats|features] <wav16k-mono> <out.json> "
                        "[--dump-flux flux.txt] [--dump-mag mag.bin]\n"
                        "       [--floor frac] [--dump-tempogram temp.bin]\n"
                        "       %s snap <wav16k-mono> <words.json> <out.json> "
                        "[--window 0.4] [--lambda 2.0] [--flux mix|vocal] "
                        "[--dump-flux flux.txt]\n", prog, prog);
        return 1;
    }
    const char *wav_path = argv[argi++];
    const char *out_path = argv[argi++];
    const char *flux_path = NULL, *mag_path = NULL, *temp_path = NULL;
    double floor_frac = 0.0;
    for (; argi < argc; argi++) {
        if (!strcmp(argv[argi], "--dump-flux") && argi + 1 < argc) flux_path = argv[++argi];
        else if (!strcmp(argv[argi], "--dump-mag") && argi + 1 < argc) mag_path = argv[++argi];
        else if (!strcmp(argv[argi], "--dump-tempogram") && argi + 1 < argc) temp_path = argv[++argi];
        else if (!strcmp(argv[argi], "--floor") && argi + 1 < argc) floor_frac = atof(argv[++argi]);
        else { fprintf(stderr, "c11_mir: unknown option %s\n", argv[argi]); return 1; }
    }

    MirWav *w = mir_wav_read(wav_path);
    if (mir_wav_sr(w) != SR_EXPECT) {
        fprintf(stderr, "c11_mir: expected %d Hz, got %d Hz\n", SR_EXPECT, mir_wav_sr(w));
        return 1;
    }
    double dur = (double)mir_wav_n(w) / mir_wav_sr(w);
    fprintf(stderr, "wav: %zu samples, %.2fs @ %d Hz\n", mir_wav_n(w), dur, mir_wav_sr(w));

    double hop_s;
    MirMag *mg = mir_stft_mag(w, &hop_s);
    size_t nframes = mir_mag_frames(mg);
    const double *mag = mir_mag_data(mg);
    fprintf(stderr, "stft: %zu frames, hop %.4fs\n", nframes, hop_s);
    double *flux = mir_onset_flux(mg);
    if (flux_path) {
        FILE *ff = fopen(flux_path, "w");
        if (!ff) mir_die("cannot write flux dump");
        for (size_t i = 0; i < nframes; i++) fprintf(ff, "%.6f\n", flux[i]);
        fclose(ff);
        fprintf(stderr, "flux dumped to %s\n", flux_path);
    }
    if (mag_path) {
        mir_write_bin(mag_path, mag, nframes * NBINS);
        fprintf(stderr, "mag dumped to %s (%zu frames x %d bins)\n", mag_path, nframes, NBINS);
    }

    double bpm, ac;
    mir_tempo_ac(flux, nframes, hop_s, &bpm, &ac);
    double period = 60.0 / bpm;
    double phase = mir_grid_phase(flux, nframes, hop_s, period, dur);
    fprintf(stderr, "tempo: %.1f BPM (ac %.3f) period %.4fs phase %.3fs\n", bpm, ac, period, phase);

    size_t dropped = 0;
    double *beats;
    size_t nbeats = mir_dp_beats(flux, nframes, hop_s, period, floor_frac, &dropped, &beats);
    fprintf(stderr, "DP beats: %zu (floor %.2f dropped %zu), first %.3fs last %.3fs\n",
            nbeats, floor_frac, dropped, nbeats ? beats[0] : 0.0,
            nbeats ? beats[nbeats - 1] : 0.0);

    FILE *o = fopen(out_path, "w");
    if (!o) mir_die("cannot write output json");
    fprintf(o, "{\n  \"tool\": \"c11_mir (SLERM, C11 MIR core)\",\n");
    fprintf(o, "  \"mode\": \"%s\",\n", mode_features ? "features" : "beats");
    fprintf(o, "  \"input\": \"%s\",\n  \"sample_rate\": %d, \"duration_s\": %.3f,\n",
            wav_path, mir_wav_sr(w), dur);
    fprintf(o, "  \"hop_s\": %.4f, \"n_frames\": %zu,\n", hop_s, nframes);
    fprintf(o, "  \"tempo_bpm\": %.1f, \"tempo_ac\": %.4f, \"period_s\": %.4f, \"phase_s\": %.3f,\n",
            bpm, ac, period, phase);
    fprintf(o, "  \"floor_frac\": %.3f, \"beats_dropped_by_floor\": %zu,\n", floor_frac, dropped);
    fprintf(o, "  \"n_beats\": %zu,\n  \"beats_s\": [", nbeats);
    for (size_t i = 0; i < nbeats; i++) fprintf(o, "%s%.3f", i ? ", " : "", beats[i]);
    fputs("]", o);

    if (mode_features) {
        double *powspec = mir_power_spec(mg);
        double *rms = mir_rms_env(w, nframes);
        double *mfcc = mir_mfcc_feat(mg, (double)mir_wav_sr(w));
        double *chroma = mir_chroma_feat(mg, (double)mir_wav_sr(w));
        double *cent = malloc(nframes * sizeof(double));
        double *roll = malloc(nframes * sizeof(double));
        if (!cent || !roll) mir_die("oom");
        mir_centroid_rolloff(mg, (double)mir_wav_sr(w), cent, roll);
        double *contrast = mir_contrast_feat(mg, (double)mir_wav_sr(w));
        double *loud = malloc((size_t)N_LOUD_BANDS * (nbeats ? nbeats : 1) * sizeof(double));
        double *beat_rms = malloc((nbeats ? nbeats : 1) * sizeof(double));
        if (!loud || !beat_rms) mir_die("oom");
        mir_per_beat_features(mg, powspec, rms, beats, nbeats, hop_s, (double)mir_wav_sr(w), loud, beat_rms);
        double *tempo = mir_tempogram_feat(flux, nframes);
        if (temp_path) {
            mir_write_bin(temp_path, tempo, (size_t)TEMP_WIN * nframes);
            fprintf(stderr, "tempogram dumped to %s (%d lags x %zu frames)\n",
                    temp_path, TEMP_WIN, nframes);
        }
        double *tempo_mean = malloc(TEMP_WIN * sizeof(double));
        if (!tempo_mean) mir_die("oom");
        for (int lag = 0; lag < TEMP_WIN; lag++) {
            double s = 0.0;
            for (size_t t = 0; t < nframes; t++) s += tempo[(size_t)lag * nframes + t];
            tempo_mean[lag] = s / (double)nframes;
        }
        fputs(",\n  \"rms\": ", o); mir_write_double_array(o, rms, nframes);
        fputs(",\n  \"spectral_centroid_hz\": ", o); mir_write_double_array(o, cent, nframes);
        fputs(",\n  \"spectral_rolloff_hz\": ", o); mir_write_double_array(o, roll, nframes);
        fputs(",\n  \"mfcc\": ", o); mir_json_2d(o, mfcc, N_MFCC, nframes);
        fputs(",\n  \"chroma\": ", o); mir_json_2d(o, chroma, N_CHROMA, nframes);
        fputs(",\n  \"spectral_contrast_db\": ", o); mir_json_2d(o, contrast, N_CONTRAST_BANDS + 1, nframes);
        fputs(",\n  \"per_beat_rms\": ", o); mir_write_double_array(o, beat_rms, nbeats);
        fputs(",\n  \"per_beat_loudness_db\": ", o); mir_json_2d(o, loud, N_LOUD_BANDS, nbeats);
        fputs(",\n  \"tempogram_mean\": ", o); mir_write_double_array(o, tempo_mean, TEMP_WIN);
        fputs(",\n  \"loudness_bands\": [\"whole\", \"20-150\", \"150-400\", \"400-3200\", \"3200-7000\", \"7000-22000\"]", o);
        if (temp_path) fprintf(o, ",\n  \"tempogram_bin\": \"%s\"", temp_path);
        free(powspec); free(rms); free(mfcc); free(chroma); free(cent); free(roll);
        free(contrast); free(loud); free(beat_rms); free(tempo); free(tempo_mean);
    }
    fputs("\n}\n", o);
    fclose(o);
    fprintf(stderr, "wrote %s\n", out_path);
    mir_mag_free(mg);
    free(flux); free(beats); mir_wav_free(w);
    return 0;
}