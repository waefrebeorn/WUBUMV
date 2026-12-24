/* sep_pipeline.c — chunked separation loop + finalize (C11).
 * Verbatim logic from the monolithic sep_main.c (the interp/STFT setup,
 * chunk loop: STFT -> interp -> ISTFT -> Hann OLA or dump, and the finalize:
 * divide by OLA divider, trim, truncate, rescale, write vocals/instrumental).
 * The read/mixture (sep_io) and arg parsing (sep_cli) are separate modules. */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "sep_pipeline.h"
#include "sep_const.h"
#include "sep_util.h"
#include "wubu_audioio.h"

int sep_pipeline_run(SepInterp *it, SepStft *st, const SepMix *m,
                    const char *out_voc, const char *out_inst,
                    const char *dump_dir, int start_chunk, int chunk_end,
                    int n_chunks, double *t_model, double *t_stft) {
    double t_all = sep_now_s();
    const int T = m->T;
    const int Tmix = m->Tmix;
    const int step = m->step;
    if (t_model) *t_model = 0;
    if (t_stft) *t_stft = 0;

    /* Chunk scratch. */
    float *part = (float *)malloc((size_t)CHUNK_SIZE * sizeof(float));
    float *re = (float *)malloc((size_t)(N_FFT / 2 + 1) * DIM_T * sizeof(float));
    float *im = (float *)malloc((size_t)(N_FFT / 2 + 1) * DIM_T * sizeof(float));
    float *pcm = (float *)malloc((size_t)((DIM_T - 1) * HOP + N_FFT) * sizeof(float));
    /* tar holds BOTH channels (tarL = tar, tarR = tar + CHUNK_SIZE). */
    float *tar = (float *)malloc((size_t)2 * CHUNK_SIZE * sizeof(float));
    float *win = (float *)malloc((size_t)CHUNK_SIZE * sizeof(float));
    if (!part || !re || !im || !pcm || !tar || !win) return -1;
    const int istft_len = (DIM_T - 1) * HOP + N_FFT;   /* 267264 */

    const uint32_t in_slot = sep_interp_input_slot(it);
    const uint32_t out_slot = sep_interp_output_slot(it);

    int n_dumped = 0, n_skipped = 0;
    for (int ci = start_chunk; ci < chunk_end; ci++) {
        const int start = ci * step;
        const int end = start + CHUNK_SIZE < Tmix ? start + CHUNK_SIZE : Tmix;
        const int actual = end - start;

        /* Dump mode: skip chunks already on disk (resume after a reboot). */
        char dump_path[1024];
        if (dump_dir) {
            snprintf(dump_path, sizeof dump_path, "%s/chunk_%03d.bin", dump_dir, ci);
            FILE *probe = fopen(dump_path, "rb");
            if (probe) {
                fclose(probe);
                n_skipped++;
                if ((ci + 1) % 5 == 0 || ci + 1 == chunk_end) {
                    printf("  chunk %d/%d (dump exists, skipped)  %.1fs\n",
                           ci + 1, n_chunks, sep_now_s() - t_all);
                    fflush(stdout);
                }
                continue;
            }
        }

        /* STFT both channels of the (zero-padded) chunk part. */
        float *slot_in = sep_interp_slot(it, in_slot);
        memset(slot_in, 0, (size_t)4 * DIM_F * DIM_T * sizeof(float));
        for (int ch = 0; ch < 2; ch++) {
            const float *mixch = ch == 0 ? m->mixLn : m->mixRn;
            memcpy(part, mixch + start, (size_t)actual * sizeof(float));
            if (actual < CHUNK_SIZE)
                memset(part + actual, 0, (size_t)(CHUNK_SIZE - actual) * sizeof(float));
            double ts = sep_now_s();
            if (sep_stft_forward(st, part, CHUNK_SIZE, re, im) != DIM_T) {
                fprintf(stderr, "chunk %d: STFT failed\n", ci); return -1;
            }
            if (t_stft) *t_stft += sep_now_s() - ts;
            /* Copy re then im for this channel (explicit, no aliasing tricks). */
            float *dst_re = slot_in + (size_t)(2 * ch + 0) * DIM_F * DIM_T;
            float *dst_im = slot_in + (size_t)(2 * ch + 1) * DIM_F * DIM_T;
            for (int b = 3; b < DIM_F; b++) {
                memcpy(dst_re + (size_t)b * DIM_T, re + (size_t)b * DIM_T, (size_t)DIM_T * sizeof(float));
                memcpy(dst_im + (size_t)b * DIM_T, im + (size_t)b * DIM_T, (size_t)DIM_T * sizeof(float));
            }
        }

        /* Model forward. */
        double tm = sep_now_s();
        if (sep_interp_run(it)) { fprintf(stderr, "chunk %d: model failed\n", ci); return -1; }
        if (t_model) *t_model += sep_now_s() - tm;

        /* ISTFT both channels; trim TRIM each end -> CHUNK_SIZE samples. */
        float *slot_out = sep_interp_slot(it, out_slot);
        for (int ch = 0; ch < 2; ch++) {
            const float *ore = slot_out + (size_t)(2 * ch + 0) * DIM_F * DIM_T;
            const float *oim = slot_out + (size_t)(2 * ch + 1) * DIM_F * DIM_T;
            double ts = sep_now_s();
            if (sep_istft(st, ore, oim, DIM_F, DIM_T, pcm) != istft_len) {
                fprintf(stderr, "chunk %d: ISTFT failed\n", ci); return -1;
            }
            if (t_stft) *t_stft += sep_now_s() - ts;
            float *tarch = tar + (size_t)ch * CHUNK_SIZE;
            memcpy(tarch, pcm + TRIM, (size_t)CHUNK_SIZE * sizeof(float));
            if (dump_dir) continue; /* OLA is the assembler's job */
            /* Hann OLA: window the chunk, add to result, accumulate divider. */
            sep_hanning(win, actual);
            float *res = ch == 0 ? m->resL : m->resR;
            float *div = ch == 0 ? m->divL : m->divR;
            for (int i = 0; i < actual; i++) {
                res[start + i] += tarch[i] * win[i];
                div[start + i] += win[i];
            }
        }
        if (dump_dir) {
            /* Write [start:int32, actual:int32, L(actual), R(actual)]. */
            FILE *f = fopen(dump_path, "wb");
            if (!f) { fprintf(stderr, "cannot write %s\n", dump_path); return -1; }
            int32_t hdr[2] = { start, actual };
            fwrite(hdr, sizeof(int32_t), 2, f);
            fwrite(tar, sizeof(float), (size_t)actual, f);
            fwrite(tar + CHUNK_SIZE, sizeof(float), (size_t)actual, f);
            fclose(f);
            n_dumped++;
        }
        if ((ci + 1) % 5 == 0 || ci + 1 == chunk_end) {
            printf("  chunk %d/%d  %.1fs (model %.1fs, stft %.1fs)\n",
                   ci + 1, n_chunks, sep_now_s() - t_all,
                   t_model ? *t_model : 0, t_stft ? *t_stft : 0);
            fflush(stdout);
        }
    }

    double wall = sep_now_s() - t_all;
    if (dump_dir) {
        printf("dump done: %d chunks written, %d skipped (already on disk), "
               "%.1fs wall; chunks %d-%d of %d\n",
               n_dumped, n_skipped, wall, start_chunk, chunk_end - 1, n_chunks);
        return 0;
    }

    /* Finalize: divide by the OLA divider, trim TRIM, truncate to T, rescale. */
    float *vocL = (float *)malloc((size_t)T * sizeof(float));
    float *vocR = (float *)malloc((size_t)T * sizeof(float));
    if (!vocL || !vocR) { free(vocL); free(vocR); return -1; }
    for (int t = 0; t < T; t++) {
        float d = m->divL[TRIM + t]; if (d < 1e-8f) d = 1e-8f;
        vocL[t] = m->resL[TRIM + t] / d * m->peak;
        d = m->divR[TRIM + t]; if (d < 1e-8f) d = 1e-8f;
        vocR[t] = m->resR[TRIM + t] / d * m->peak;
    }
    float *inter = (float *)malloc((size_t)T * 2 * sizeof(float));
    if (!inter) { free(vocL); free(vocR); return -1; }
    for (int t = 0; t < T; t++) {
        inter[2 * (size_t)t] = vocL[t];
        inter[2 * (size_t)t + 1] = vocR[t];
    }
    if (wubu_audio_write(out_voc, inter, T, 44100, 1)) {
        fprintf(stderr, "cannot write %s\n", out_voc); return -1;
    }
    printf("wrote %s\n", out_voc);
    if (out_inst) {
        for (int t = 0; t < T; t++) {
            inter[2 * (size_t)t] = m->mixL[t] - vocL[t] * COMPENSATE;
            inter[2 * (size_t)t + 1] = m->mixR[t] - vocR[t] * COMPENSATE;
        }
        if (wubu_audio_write(out_inst, inter, T, 44100, 1)) {
            fprintf(stderr, "cannot write %s\n", out_inst); return -1;
        }
        printf("wrote %s\n", out_inst);
    }
    wall = sep_now_s() - t_all;
    printf("demix done: %.1fs wall for %.1fs of audio (%.2fx realtime); "
           "model %.1fs, stft %.1fs; chunks %d-%d of %d\n",
           wall, (double)T / 44100, wall / ((double)T / 44100),
           t_model ? *t_model : 0, t_stft ? *t_stft : 0,
           start_chunk, chunk_end - 1, n_chunks);
    free(vocL); free(vocR); free(inter);
    free(part); free(re); free(im); free(pcm); free(tar); free(win);
    return 0;
}