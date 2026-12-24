/* sep_interp_core.c — interpreter lifecycle + accessors + run loop (C11).
 * Owns the SepInterp struct (via sep_interp_internal.h), the program/weights
 * loader, scratch sizing, and the run loop. Conv kernels live in
 * sep_interp_conv.c; the op dispatch in sep_interp_step.c.
 * Verbatim logic from the monolithic sep_interp.c (create/free/accessors/run). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "sep_interp.h"
#include "sep_interp_internal.h"
#include "sep_interp_step.h"

static float *read_file_f32(const char *path, size_t *n_out) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long n = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (n < 0 || (n % 4) != 0) { fclose(f); return NULL; }
    float *b = (float *)malloc((size_t)n);
    if (!b) { fclose(f); return NULL; }
    if (fread(b, 1, (size_t)n, f) != (size_t)n) { free(b); fclose(f); return NULL; }
    fclose(f);
    if (n_out) *n_out = (size_t)n / 4;
    return b;
}

SepInterp *sep_interp_create(const char *prog_path, const char *weights_path) {
    FILE *f = fopen(prog_path, "rb");
    if (!f) return NULL;
    SepInterp *it = (SepInterp *)calloc(1, sizeof(SepInterp));
    if (!it) { fclose(f); return NULL; }
    if (fread(&it->hdr, sizeof(SepProgHeader), 1, f) != 1) goto fail;
    if (memcmp(it->hdr.magic, SEP_PROG_MAGIC, SEP_PROG_MAGIC_LEN) != 0) goto fail;
    it->slots = (SepSlot *)malloc(it->hdr.n_slots * sizeof(SepSlot));
    it->instrs = (SepInstr *)malloc(it->hdr.n_instr * sizeof(SepInstr));
    if (!it->slots || !it->instrs) goto fail;
    if (fread(it->slots, sizeof(SepSlot), it->hdr.n_slots, f) != it->hdr.n_slots) goto fail;
    if (fread(it->instrs, sizeof(SepInstr), it->hdr.n_instr, f) != it->hdr.n_instr) goto fail;
    fclose(f);
    f = NULL;
    it->weights = read_file_f32(weights_path, &it->weights_len);
    if (!it->weights) goto fail;
    it->arena = (float *)calloc((size_t)it->hdr.arena_bytes / 4 + 1, sizeof(float));
    if (!it->arena) goto fail;
    it->timings = (double *)calloc(it->hdr.n_instr, sizeof(double));
    if (!it->timings) goto fail;
    /* scratch sizing: max over conv instructions */
    size_t im2col_cap = 0, w2_cap = 0, outT_cap = 0, inT_cap = 0, temp_cap = 0;
    for (uint32_t i = 0; i < it->hdr.n_instr; i++) {
        const SepInstr *in = &it->instrs[i];
        if (in->op == OP_CONV3X3 || in->op == OP_CONV2X2_S2) {
            int Cin, Cout, H, W, stride, pad, KH, KW;
            if (in->op == OP_CONV3X3) {
                Cin = Cout = (int)in->d0;
                H = (int)in->d1; W = (int)in->d2;
                KH = KW = 3; stride = 1; pad = 1;
            } else {
                Cin = (int)in->d0; Cout = (int)in->d1;
                H = (int)in->d2; W = (int)in->d3;
                KH = KW = 2; stride = 2; pad = 0;
            }
            int Hout = (H + 2 * pad - KH) / stride + 1;
            int Wout = (W + 2 * pad - KW) / stride + 1;
            size_t P = (size_t)Hout * Wout;
            size_t K = (size_t)Cin * KH * KW;
            if (1024 * K > im2col_cap) im2col_cap = 1024 * K;
            if (K * (size_t)Cout > w2_cap) w2_cap = K * (size_t)Cout;
            if (P * (size_t)Cout > outT_cap) outT_cap = P * (size_t)Cout;
        } else if (in->op == OP_CONVTRANSPOSE2X2) {
            int Cin = (int)in->d0, Cout = (int)in->d1;
            int H = (int)in->d2, W = (int)in->d3;
            size_t HW = (size_t)H * W;
            if (HW * (size_t)Cin > inT_cap) inT_cap = HW * (size_t)Cin;
            if (HW * (size_t)Cout > temp_cap) temp_cap = HW * (size_t)Cout;
        }
    }
    it->im2col = (float *)malloc((im2col_cap + 64) * sizeof(float));
    it->w2 = (float *)malloc((w2_cap + 64) * sizeof(float));
    it->outT = (float *)malloc((outT_cap + 64) * sizeof(float));
    it->inT = (float *)malloc((inT_cap + 64) * sizeof(float));
    it->temp = (float *)malloc((temp_cap + 64) * sizeof(float));
    if (!it->im2col || !it->w2 || !it->outT || !it->inT || !it->temp) goto fail;
    return it;
fail:
    if (f) fclose(f);
    sep_interp_free(it);
    return NULL;
}

void sep_interp_free(SepInterp *it) {
    if (!it) return;
    free(it->slots);
    free(it->instrs);
    free(it->weights);
    free(it->arena);
    free(it->timings);
    free(it->im2col);
    free(it->w2);
    free(it->outT);
    free(it->inT);
    free(it->temp);
    free(it);
}

float *sep_interp_slot(SepInterp *it, uint32_t slot) {
    if (!it || slot >= it->hdr.n_slots) return NULL;
    return it->arena + it->slots[slot].offset / 4;
}

uint32_t sep_interp_input_slot(SepInterp *it) { return it->hdr.input_slot; }
uint32_t sep_interp_output_slot(SepInterp *it) { return it->hdr.output_slot; }
uint32_t sep_interp_n_instr(SepInterp *it) { return it->hdr.n_instr; }
const SepInstr *sep_interp_instr(SepInterp *it, uint32_t idx) {
    return (idx < it->hdr.n_instr) ? &it->instrs[idx] : NULL;
}
double sep_interp_time(SepInterp *it, uint32_t idx) {
    return (idx < it->hdr.n_instr) ? it->timings[idx] : 0.0;
}
double sep_interp_total_time(SepInterp *it) { return it->total_time; }

int sep_interp_run(SepInterp *it) {
    if (!it) return 1;
    for (uint32_t i = 0; i < it->hdr.n_instr; i++) {
        int rc = sep_interp_step(it, i);
        if (rc) return rc;
    }
    return 0;
}