/* test_sep_main_synth.c — builds the sep_main parity inputs (C11):
 *  (1) a shaped synthetic program: CONV1X1 4->4 on the [4,3072,256] spectrogram
 *      planes (Lre/Lim/Rre/Rim) that sep_main feeds/reads — writes
 *      program.bin + prog_weights.bin.
 *  (2) a deterministic synthetic 44100 stereo PCM16 wav (in.wav).
 * Then run sep_main mono vs split on them and cmp the output wav.
 * The GEMM is the shared scalar test_gemm_scalar.c (not part of any split). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "sep_prog.h"

static void put_u32(unsigned char **p, uint32_t v) {
    (*p)[0]=(unsigned char)(v&0xFF); (*p)[1]=(unsigned char)((v>>8)&0xFF);
    (*p)[2]=(unsigned char)((v>>16)&0xFF); (*p)[3]=(unsigned char)((v>>24)&0xFF);
    *p+=4;
}

int main(int argc, char **argv) {
    const char *progdir = argc > 1 ? argv[1] : "_synth_prog";
    const char *wavpath = argc > 2 ? argv[2] : "_synth_in/in.wav";
    char prog[512], wgt[512];
    snprintf(prog, sizeof prog, "%s/program.bin", progdir);
    snprintf(wgt, sizeof wgt, "%s/prog_weights.bin", progdir);

    /* ---- shaped prog: CONV1X1 4->4 on [4,3072,256] ---- */
    enum { NSLOTS = 2 };
    uint32_t plane = 4 * 3072 * 256;           /* floats per plane */
    uint32_t slot_off[NSLOTS] = { 0, plane * 4 };  /* byte offsets */
    uint32_t arena_bytes = slot_off[1] + plane * 4;
    /* weights: W[4][4]=16 floats + bias[4]=4 floats = 20 floats */
    enum { W_LEN = 20 };
    float *w = (float *)calloc(W_LEN, sizeof(float));
    unsigned wrnd = 777;
    for (int i = 0; i < W_LEN; i++) { wrnd = wrnd*1103515245u+12345u;
        w[i] = (float)((wrnd>>8)&0xFF)/128.0f - 0.5f; }
    /* program.bin: header + 2 slots + 1 instr */
    size_t hdr_sz = sizeof(SepProgHeader);
    size_t prog_sz = hdr_sz + NSLOTS*sizeof(SepSlot) + sizeof(SepInstr);
    unsigned char *buf = (unsigned char *)malloc(prog_sz);
    unsigned char *p = buf;
    memcpy(p, SEP_PROG_MAGIC, SEP_PROG_MAGIC_LEN); p += SEP_PROG_MAGIC_LEN;
    put_u32(&p, 1);            /* n_instr */
    put_u32(&p, NSLOTS);       /* n_slots */
    put_u32(&p, arena_bytes);  /* arena_bytes (bytes) */
    put_u32(&p, 0);            /* input_slot */
    put_u32(&p, 1);            /* output_slot */
    put_u32(&p, 0); put_u32(&p, 0); /* reserved */
    uint32_t sl[NSLOTS][4] = { {slot_off[0],4,3072,256}, {slot_off[1],4,3072,256} };
    for (int i=0;i<NSLOTS;i++) for (int k=0;k<4;k++) put_u32(&p, sl[i][k]);
    SepInstr I;
    memset(&I,0,sizeof I);
    I.op = OP_CONV1X1; I.in0 = 0; I.out = 1;
    I.w_off = 0; I.w_len = 16*4; I.b_off = 16*4; I.b_len = 4*4;
    I.d0 = 4; I.d1 = 4; I.d2 = 3072; I.d3 = 256;   /* Cin, Cout, H, W */
    uint32_t v[12] = {I.op,I.in0,I.in1,I.out,I.w_off,I.w_len,I.b_off,I.b_len,I.d0,I.d1,I.d2,I.d3};
    for (int k=0;k<12;k++) put_u32(&p, v[k]);
    FILE *f = fopen(prog,"wb"); fwrite(buf,1,prog_sz,f); fclose(f); free(buf);
    f = fopen(wgt,"wb"); fwrite(w,sizeof(float),W_LEN,f); fclose(f); free(w);

    /* ---- synthetic 44100 stereo PCM16 wav (~300000 samples = 1-2 chunks) ---- */
    /* ensure dirs exist (best-effort) */
    FILE *fw = fopen(wavpath,"wb");
    if (!fw) { fprintf(stderr,"cannot write %s\n", wavpath); return 1; }
    int T = 300000;
    unsigned int data_bytes = (unsigned int)T * 2 * 2; /* stereo * 2 bytes */
    fwrite("RIFF",1,4,fw); unsigned riff=36+data_bytes; fwrite(&riff,4,1,fw);
    fwrite("WAVE",1,4,fw); fwrite("fmt ",1,4,fw); unsigned fmt_sz=16;
    unsigned short tag=1, nch=2; unsigned srate=44100, brate=44100*2*2;
    unsigned short balign=4, bbits=16;
    fwrite(&fmt_sz,4,1,fw); fwrite(&tag,2,1,fw); fwrite(&nch,2,1,fw);
    fwrite(&srate,4,1,fw); fwrite(&brate,4,1,fw); fwrite(&balign,2,1,fw); fwrite(&bbits,2,1,fw);
    fwrite("data",1,4,fw); fwrite(&data_bytes,4,1,fw);
    unsigned irnd = 4242;
    for (int t=0;t<T;t++){ irnd=irnd*1103515245u+12345u;
        float s = (float)((irnd>>8)&0xFF)/127.5f - 1.0f;
        short l=(short)(s*30000), r=(short)(s*25000);
        fwrite(&l,2,1,fw); fwrite(&r,2,1,fw); }
    fclose(fw);
    printf("BUILT prog=%s wav=%s (T=%d)\n", prog, wavpath, T);
    return 0;
}