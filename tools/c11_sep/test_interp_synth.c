/* test_interp_synth.c — synthetic SepProg builder + interpreter harness (C11).
 *
 * Builds a small valid program that exercises every conv/op path the split
 * implements (conv_gemm 3x3, conv_gemm 2x2-s2, convtranspose2x2, relu, bn,
 * transpose_hw), writes program.bin/prog_weights.bin/input_spek_f32.bin,
 * creates the interpreter (mono OR split via the linked impl), loads the
 * input into the input slot, runs, and dumps the output slot to out.bin.
 * Mono (sep_interp_mono.c) vs split (core/conv/step) must be byte-identical
 * on out.bin + checksum. The real UVR model isn't needed — this is synthetic.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "sep_interp.h"
#include "sep_prog.h"

static float *input_f32;      /* input tensor for slot0 */
static size_t input_n;

static void put_u32(unsigned char **p, uint32_t v) {
    (*p)[0] = (unsigned char)(v & 0xFF);
    (*p)[1] = (unsigned char)((v >> 8) & 0xFF);
    (*p)[2] = (unsigned char)((v >> 16) & 0xFF);
    (*p)[3] = (unsigned char)((v >> 24) & 0xFF);
    *p += 4;
}

/* Build the synthetic program in memory, write the three inputs, then run
 * the linked interpreter and dump the output slot. Returns 0 on success. */
int main(int argc, char **argv) {
    const char *dir = argc > 1 ? argv[1] : "synth";
    char prog[512], wgt[512], inp[512], out[512];
    snprintf(prog, sizeof prog, "%s/program.bin", dir);
    snprintf(wgt, sizeof wgt, "%s/prog_weights.bin", dir);
    snprintf(inp, sizeof inp, "%s/input_spek_f32.bin", dir);
    snprintf(out, sizeof out, "%s/out.bin", dir);

    /* ---- weights blob (floats) with byte offsets ---- */
    /* conv3x3 W [2][2][3][3]=36, bias[2]; conv2x2 W[3][2][2][2]=24,bias[3];
       convtranspose W[3][6][2][2]=72,bias[6]; BN s[6], shift[6]. */
    enum { W_CONV3 = 0, W_B3 = 36, W_CONV2 = 38, W_B2 = 62, W_CT = 65,
           W_BCT = 137, W_BNS = 143, W_BNSH = 149, W_LEN = 155 };
    float *w = (float *)calloc(W_LEN, sizeof(float));
    unsigned wrnd = 12345;
    for (int i = 0; i < W_LEN; i++) { wrnd = wrnd * 1103515245u + 12345u;
        w[i] = (float)((wrnd >> 8) & 0xFF) / 128.0f - 0.5f; }
    /* BN s ~ 1, shift ~ 0 (so BN is near-identity but still exercises the op) */
    for (int i = 0; i < 6; i++) { w[W_BNS + i] = 1.0f + 0.01f * i; w[W_BNSH + i] = 0.5f; }

    /* ---- slots (byte offsets into arena) ---- */
    enum { NSLOTS = 7 };
    /* slot0 in [2,8,8]=128f, slot1 conv3x3 out [2,8,8]=128, slot2 relu [2,8,8]=128,
       slot3 conv2x2s2 out [3,4,4]=48, slot4 convT out [6,8,8]=384,
       slot5 bn [6,8,8]=384, slot6 transpose [6,8,8]=384. */
    uint32_t slot_off[NSLOTS];
    slot_off[0] = 0;
    slot_off[1] = 128 * 4;
    slot_off[2] = 256 * 4;
    slot_off[3] = 384 * 4;
    slot_off[4] = 432 * 4;
    slot_off[5] = 816 * 4;
    slot_off[6] = 1200 * 4;
    uint32_t arena_bytes = slot_off[6] + 384 * 4;

    /* ---- build program.bin: header + slots + instrs ---- */
    size_t hdr_sz = sizeof(SepProgHeader);
    size_t prog_sz = hdr_sz + NSLOTS * sizeof(SepSlot) + 6 * sizeof(SepInstr);
    unsigned char *buf = (unsigned char *)malloc(prog_sz);
    unsigned char *p = buf;
    memcpy(p, SEP_PROG_MAGIC, SEP_PROG_MAGIC_LEN); p += SEP_PROG_MAGIC_LEN;
    put_u32(&p, 6);            /* n_instr */
    put_u32(&p, NSLOTS);       /* n_slots */
    put_u32(&p, arena_bytes);  /* arena_bytes (bytes) */
    put_u32(&p, 0);            /* input_slot */
    put_u32(&p, 6);            /* output_slot */
    put_u32(&p, 0); put_u32(&p, 0); /* reserved */
    /* slots */
    uint32_t sl[NSLOTS][4] = {
        {slot_off[0], 2, 8, 8}, {slot_off[1], 2, 8, 8}, {slot_off[2], 2, 8, 8},
        {slot_off[3], 3, 4, 4}, {slot_off[4], 6, 8, 8}, {slot_off[5], 6, 8, 8},
        {slot_off[6], 6, 8, 8}};
    for (int i = 0; i < NSLOTS; i++) for (int k = 0; k < 4; k++) put_u32(&p, sl[i][k]);
    /* instrs (SepInstr is exactly the 12 uint32 fields) */
    SepInstr I[6];
    memset(I, 0, sizeof I);
    /* 0: CONV3X3 2->2 [2,8,8] (Cin==Cout, d0=C d1=H d2=W) */
    I[0] = (SepInstr){OP_CONV3X3, 0, 0, 1, W_CONV3*4, 36*4, W_B3*4, 2*4, 2, 8, 8, 0};
    /* 1: RELU slot1->slot2 [2,8,8] */
    I[1] = (SepInstr){OP_RELU, 1, 0, 2, 0, 0, 0, 0, 2, 8, 8, 0};
    /* 2: CONV2X2_S2 2->3 [3,4,4] (d0=Cin d1=Cout d2=H d3=W) */
    I[2] = (SepInstr){OP_CONV2X2_S2, 2, 0, 3, W_CONV2*4, 24*4, W_B2*4, 3*4, 2, 3, 8, 8};
    /* 3: CONVTRANSPOSE2X2 3->6 [6,8,8] (d0=Cin d1=Cout d2=H d3=W) */
    I[3] = (SepInstr){OP_CONVTRANSPOSE2X2, 3, 0, 4, W_CT*4, 72*4, W_BCT*4, 6*4, 3, 6, 4, 4};
    /* 4: BN slot4->slot5 [6,8,8] (w=s[6], b=shift[6]) */
    I[4] = (SepInstr){OP_BN, 4, 0, 5, W_BNS*4, 6*4, W_BNSH*4, 6*4, 6, 8, 8, 0};
    /* 5: TRANSPOSE_HW slot5->slot6 [6,8,8] (H==W) */
    I[5] = (SepInstr){OP_TRANSPOSE_HW, 5, 0, 6, 0, 0, 0, 0, 6, 8, 8, 0};
    for (int i = 0; i < 6; i++) {
        uint32_t v[12] = {I[i].op, I[i].in0, I[i].in1, I[i].out, I[i].w_off, I[i].w_len,
                          I[i].b_off, I[i].b_len, I[i].d0, I[i].d1, I[i].d2, I[i].d3};
        for (int k = 0; k < 12; k++) put_u32(&p, v[k]);
    }
    FILE *f = fopen(prog, "wb");
    fwrite(buf, 1, prog_sz, f);
    fclose(f);
    free(buf);

    /* ---- prog_weights.bin ---- */
    f = fopen(wgt, "wb");
    fwrite(w, sizeof(float), W_LEN, f);
    fclose(f);

    /* ---- input_spek_f32.bin (slot0 [2,8,8], deterministic) ---- */
    input_n = 2 * 8 * 8;
    input_f32 = (float *)malloc(input_n * sizeof(float));
    unsigned irnd = 999;
    for (int i = 0; i < (int)input_n; i++) { irnd = irnd * 1103515245u + 12345u;
        input_f32[i] = (float)((irnd >> 8) & 0xFF) / 255.0f - 0.5f; }
    f = fopen(inp, "wb");
    fwrite(input_f32, sizeof(float), input_n, f);
    fclose(f);

    /* ---- run the linked interpreter ---- */
    SepInterp *it = sep_interp_create(prog, wgt);
    if (!it) { fprintf(stderr, "create failed\n"); return 1; }
    float *in = sep_interp_slot(it, 0);
    if (!in) { fprintf(stderr, "input slot NULL\n"); return 1; }
    memcpy(in, input_f32, input_n * sizeof(float));
    int rc = sep_interp_run(it);
    if (rc) { fprintf(stderr, "run failed rc=%d\n", rc); return 1; }
    float *o = sep_interp_slot(it, 6);
    if (!o) { fprintf(stderr, "output slot NULL\n"); return 1; }
    f = fopen(out, "wb");
    fwrite(o, sizeof(float), 384, f);
    fclose(f);
    double sum = 0;
    for (int i = 0; i < 384; i++) sum += (double)o[i];
    printf("SYNTH RUN rc=%d out_checksum=%.6f\n", rc, sum);
    sep_interp_free(it);
    free(w);
    free(input_f32);
    return 0;
}