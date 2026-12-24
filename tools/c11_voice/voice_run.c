/* voice_run.c — c11_voice driver: arg parsing, full pipeline, selftest (C11).
 * Reads the wav via the shared mir_wav (int16 mono/stereo -> float frames),
 * reuses voice_frame/voice_viterbi/voice_bounds/voice_json. Reuses the
 * shared mir_* core; no duplicated WAV reader/FFT. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "mir_const.h"
#include "mir_stft.h"
#include "voice_const.h"
#include "voice_util.h"
#include "voice_wav.h"
#include "voice_frame.h"
#include "voice_viterbi.h"
#include "voice_bounds.h"
#include "voice_json.h"
#include "voice_selftest.h"
#include "voice_run.h"

int voice_run(int argc, char **argv) {
    double thr_v = DEF_VOICING_THR, thr_c = DEF_CPP_THR, thr_h = DEF_HNR_THR;
    int do_selftest = 0;
    const char *wav_path = NULL, *curve_path = NULL, *bounds_path = NULL;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--selftest")) do_selftest = 1;
        else if (!strcmp(argv[i], "--cpp-thr") && i + 1 < argc) thr_c = atof(argv[++i]);
        else if (!strcmp(argv[i], "--hnr-thr") && i + 1 < argc) thr_h = atof(argv[++i]);
        else if (!strcmp(argv[i], "--voicing-thr") && i + 1 < argc) thr_v = atof(argv[++i]);
        else if (!wav_path) wav_path = argv[i];
        else if (!curve_path) curve_path = argv[i];
        else if (!bounds_path) bounds_path = argv[i];
        else voice_die("unexpected argument: %s", argv[i]);
    }
    if (do_selftest) return voice_selftest(thr_v, thr_c, thr_h);
    if (!wav_path || !curve_path || !bounds_path)
        voice_die("usage: c11_voice <wav> <curve.json> <bounds.json> "
                  "[--cpp-thr X] [--hnr-thr X] [--voicing-thr X] [--selftest]");

    double t_start = voice_wall_now();
    MirWav *w = mir_wav_read(wav_path);
    if (mir_wav_sr(w) != SR)
        voice_die("wav sr must be %d, got %d (resample: ffmpeg -ar %d -ac 1)",
                  SR, mir_wav_sr(w), SR);
    int n = (int)mir_wav_n(w);
    int n_frames = 1 + n / VOICE_HOP;
    double track_len = (double)n / SR;
    const int16_t *pcm = mir_wav_pcm(w);
    double *tt = malloc(sizeof(double) * (size_t)n_frames);
    double *f0 = malloc(sizeof(double) * (size_t)n_frames);
    double *f0_yin = malloc(sizeof(double) * (size_t)n_frames);
    double *voicing = malloc(sizeof(double) * (size_t)n_frames);
    double *cpp = malloc(sizeof(double) * (size_t)n_frames);
    double *cpp_s = malloc(sizeof(double) * (size_t)n_frames);
    double *hnr = malloc(sizeof(double) * (size_t)n_frames);
    double *voiced_prob = malloc(sizeof(double) * (size_t)n_frames);
    uint8_t *voiced = malloc((size_t)n_frames);
    uint8_t *pyin_voiced = malloc((size_t)n_frames);
    cand_t *cands = malloc(sizeof(cand_t) * (size_t)n_frames);
    if (!tt || !f0 || !f0_yin || !voicing || !cpp || !cpp_s || !hnr ||
        !voiced_prob || !voiced || !pyin_voiced || !cands)
        voice_die("oom");
    double hann[FRAME_LEN];
    mir_hann_periodic(hann, FRAME_LEN);
    vit_t vit;
    vit_init(&vit);
    double t_frames = voice_wall_now();
    float fr[FRAME_LEN];
    double r[NFFT_AC], cumE[FRAME_LEN], cmndf[N_LAG];
    frame_t frm;
    cand_t cand;
    for (int i = 0; i < n_frames; i++) {
        int c = i * VOICE_HOP;
        for (int j = 0; j < FRAME_LEN; j++) {
            int idx = c - FRAME_LEN / 2 + j;
            fr[j] = (idx >= 0 && idx < n) ? (float)pcm[idx] / 32768.0f : 0.0f;
        }
        frame_autocorr(fr, r, cumE);
        yin_frame(r, cumE, cmndf, &frm);
        cpp[i] = cpp_frame(fr, hann);
        hnr[i] = hnr_frame(r, cumE, frm.tau_int);
        f0_yin[i] = frm.f0_yin;
        voicing[i] = frm.voicing;
        pyin_candidates(&frm, &cand);
        voiced_prob[i] = cand.voiced_prob;
        cands[i] = cand;
        tt[i] = (double)i * VOICE_HOP / SR;
    }
    double t_frames_s = voice_wall_now() - t_frames;
    for (int i = 0; i < n_frames; i++) {
        int a = i - 2 < 0 ? 0 : i - 2;
        int b = i + 2 >= n_frames ? n_frames - 1 : i + 2;
        double s = 0.0;
        for (int k = a; k <= b; k++) s += cpp[k];
        cpp_s[i] = s / (b - a + 1);
    }
    uint16_t *backptr = malloc(sizeof(uint16_t) * (size_t)n_frames * N_STATES);
    if (!backptr) voice_die("oom");
    double vit_s = 0.0;
    int *states = vit_run(cands, n_frames, &vit, backptr, &vit_s);
    for (int i = 0; i < n_frames; i++) {
        pyin_voiced[i] = states[i] < N_PITCH_BINS ? 1 : 0;
        f0[i] = pyin_voiced[i]
                    ? FMIN * pow(2.0, (states[i] % N_PITCH_BINS) / 120.0)
                    : 0.0;
        voiced[i] = (voicing[i] >= thr_v && cpp_s[i] >= thr_c &&
                     hnr[i] >= thr_h) ? 1 : 0;
    }
    double t_gate = voice_wall_now();
    seg_t *segs = malloc(sizeof(seg_t) * (size_t)(n_frames + 1));
    if (!segs) voice_die("oom");
    int n_segs = make_bounds(voiced, voicing, n_frames, track_len, segs,
                             n_frames + 1);
    write_curve(curve_path, voice_base_name(wav_path), n_frames, tt, f0, f0_yin,
                voicing, cpp_s, hnr, voiced, pyin_voiced, voiced_prob,
                thr_v, thr_c, thr_h);
    write_bounds(bounds_path, voice_base_name(wav_path), segs, n_segs,
                 thr_v, thr_c, thr_h);
    double wall = voice_wall_now() - t_start;
    fprintf(stderr,
            "c11_voice: %d frames, %d segments, %.2fs wall "
            "(frames %.2fs, viterbi %.2fs, gate+write %.2fs)\n",
            n_frames, n_segs, wall, t_frames_s, vit_s, voice_wall_now() - t_gate);
    free(tt); free(f0); free(f0_yin); free(voicing); free(cpp); free(cpp_s);
    free(hnr); free(voiced_prob); free(voiced); free(pyin_voiced); free(cands);
    free(backptr); free(states); free(segs);
    mir_wav_free(w);
    return 0;
}