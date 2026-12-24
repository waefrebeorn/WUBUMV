/* sep_interp_step.c — interpreter op dispatch (C11).
 * sep_interp_step runs one instruction (conv1x1/conv3x3/conv2x2_s2 via the
 * conv module, convtranspose2x2 via the conv module, matmul, relu, add/mul,
 * transpose_hw, bn), timing each. Verbatim logic from the monolithic
 * sep_interp.c. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "sep_interp_internal.h"
#include "sep_interp_step.h"
#include "sep_interp_conv.h"
#include "sep_ops.h"
#include "sep_gemm.h"

static double now_s(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int sep_interp_step(SepInterp *it, uint32_t idx) {
    if (!it || idx >= it->hdr.n_instr) return 1;
    const SepInstr *in = &it->instrs[idx];
    const float *w = in->w_len ? it->weights + in->w_off / 4 : NULL;
    const float *b = in->b_len ? it->weights + in->b_off / 4 : NULL;
    float *a = sep_interp_slot(it, in->in0);
    float *o = sep_interp_slot(it, in->out);
    double t0 = now_s();
    switch (in->op) {
    case OP_CONV1X1: {
        /* d0=Cin d1=Cout d2=H d3=W; W is [Cout][Cin]; in [Cin][HW]. */
        const int Cin = (int)in->d0, Cout = (int)in->d1;
        const int HW = (int)in->d2 * (int)in->d3;
        fill_bias_rows(o, Cout, HW, HW, b);
        sgemm_acc(Cout, HW, Cin, w, Cin, a, HW, o, HW);
        break;
    }
    case OP_CONV3X3: {
        /* d0=C d1=H d2=W (Cin == Cout). */
        conv_gemm(it, (int)in->d0, (int)in->d0, (int)in->d1, (int)in->d2, a, w, b, 3, 3, 1, 1, o);
        break;
    }
    case OP_CONV2X2_S2: {
        /* d0=Cin d1=Cout d2=H_in d3=W_in. */
        conv_gemm(it, (int)in->d0, (int)in->d1, (int)in->d2, (int)in->d3, a, w, b, 2, 2, 2, 0, o);
        break;
    }
    case OP_CONVTRANSPOSE2X2: {
        /* d0=Cin d1=Cout d2=H_in d3=W_in. */
        convtranspose2x2(it, (int)in->d0, (int)in->d1, (int)in->d2, (int)in->d3,
                         a, w, b, o);
        break;
    }
    case OP_MATMUL: {
        /* d0=C d1=H d2=K d3=M; in [C,H,K] rows (C*H) x K. */
        const int M = (int)in->d0 * (int)in->d1;
        const int K = (int)in->d2, Mout = (int)in->d3;
        if (b) fill_bias_cols(o, M, Mout, Mout, b);
        else memset(o, 0, (size_t)M * Mout * sizeof(float));
        sgemm_acc(M, Mout, K, a, K, w, Mout, o, Mout);
        break;
    }
    case OP_RELU: {
        /* Shape from the instruction dims (see OP_BN note). */
        Tensor t = {(int)in->d0, (int)in->d1, (int)in->d2, o};
        relu_inplace(&t);
        break;
    }
    case OP_ADD:
    case OP_MUL: {
        /* out may alias in0, in1, or be fresh. Shape from the instruction
         * dims (both inputs share the output shape). */
        float *bptr = sep_interp_slot(it, in->in1);
        const int is_add = (in->op == OP_ADD);
        if (o == a) {
            Tensor ta = {(int)in->d0, (int)in->d1, (int)in->d2, o};
            Tensor tb = {(int)in->d0, (int)in->d1, (int)in->d2, bptr};
            if (is_add) add_inplace(&ta, &tb); else mul_inplace(&ta, &tb);
        } else if (o == bptr) {
            Tensor ta = {(int)in->d0, (int)in->d1, (int)in->d2, o};
            Tensor tb = {(int)in->d0, (int)in->d1, (int)in->d2, a};
            if (is_add) add_inplace(&ta, &tb); else mul_inplace(&ta, &tb);
        } else {
            const size_t n = (size_t)in->d0 * in->d1 * in->d2;
            memcpy(o, a, n * sizeof(float));
            Tensor ta = {(int)in->d0, (int)in->d1, (int)in->d2, o};
            Tensor tb = {(int)in->d0, (int)in->d1, (int)in->d2, bptr};
            if (is_add) add_inplace(&ta, &tb); else mul_inplace(&ta, &tb);
        }
        break;
    }
    case OP_TRANSPOSE_HW: {
        /* Output shape from the instruction dims; input shape is the same
         * with H/W swapped (perm [0,1,3,2]). Shapes come from the
         * instruction, NOT the slot table (see OP_BN note). */
        Tensor tin = {(int)in->d0, (int)in->d2, (int)in->d1, a};
        Tensor tout = {(int)in->d0, (int)in->d1, (int)in->d2, o};
        transpose_hw(&tin, &tout);
        break;
    }
    case OP_BN: {
        /* w = s[C], b = shift[C]; y = x*s[c] + shift[c], in-place.
         * Shape comes from the INSTRUCTION dims (d0,d1,d2), NOT the slot
         * table: slots are reused across different shapes with the same
         * numel, and the static slots[] table only records the first shape. */
        Tensor t = {(int)in->d0, (int)in->d1, (int)in->d2, o};
        batchnorm_scale_shift_inplace(&t, w, b);
        break;
    }
    default:
        return 2;
    }
    double dt = now_s() - t0;
    it->timings[idx] += dt;
    it->total_time += dt;
    return 0;
}