/* sep_interp_conv.c — conv kernels for the interpreter (C11).
 * conv_gemm (im2col-tiled SGEMM, 3x3 s1 p1 / 2x2 s2) and convtranspose2x2
 * (ConvTranspose 2x2 s2: transpose to [HW,Cin], 4 GEMMs into temp,
 * scatter-add into the bias-filled output). Verbatim logic from the
 * monolithic sep_interp.c. */
#include <stdlib.h>
#include <string.h>

#include <omp.h>

#include "sep_interp_internal.h"
#include "sep_interp_conv.h"
#include "sep_ops.h"
#include "sep_gemm.h"

#define IM2COL_TILE 1024

static inline int imin(int a, int b) { return a < b ? a : b; }

void conv_gemm(SepInterp *it, int Cin, int Cout, int H, int W, const float *in,
               const float *Wt, const float *bias,
               int KH, int KW, int stride, int pad, float *out) {
    const int Hout = (H + 2 * pad - KH) / stride + 1;
    const int Wout = (W + 2 * pad - KW) / stride + 1;
    const int P = Hout * Wout;
    const int K = Cin * KH * KW;
    float *W2 = it->w2;
    float *outT = it->outT;
    float *im2col = it->im2col;
    /* Rearrange W [Cout][Cin][KH][KW] -> W2 [K, Cout]: W2[col, oc] = Wt[oc, col]. */
    for (int ic = 0; ic < Cin; ic++)
        for (int kh = 0; kh < KH; kh++)
            for (int kw = 0; kw < KW; kw++) {
                const int col = (ic * KH + kh) * KW + kw;
                for (int oc = 0; oc < Cout; oc++)
                    W2[(size_t)col * Cout + oc] = Wt[(size_t)oc * K + col];
            }
    fill_bias_cols(outT, P, Cout, Cout, bias);
    for (int p0 = 0; p0 < P; p0 += IM2COL_TILE) {
        const int tile = imin(IM2COL_TILE, P - p0);
#pragma omp parallel for schedule(static)
        for (int r = 0; r < tile; r++) {
            const int p = p0 + r;
            const int h2 = p / Wout, w2 = p % Wout;
            float *row = im2col + (size_t)r * K;
            int col = 0;
            for (int ic = 0; ic < Cin; ic++) {
                const float *iplane = in + (size_t)ic * H * W;
                for (int kh = 0; kh < KH; kh++) {
                    const int sh = h2 * stride + kh - pad;
                    for (int kw = 0; kw < KW; kw++) {
                        const int sw = w2 * stride + kw - pad;
                        row[col++] = (sh >= 0 && sh < H && sw >= 0 && sw < W)
                                         ? iplane[(size_t)sh * W + sw] : 0.0f;
                    }
                }
            }
        }
        sgemm_acc(tile, Cout, K, im2col, K, W2, Cout, outT + (size_t)p0 * Cout, Cout);
    }
    transpose_hwC_to_Chw(outT, out, Hout, Wout, Cout);
}

void convtranspose2x2(SepInterp *it, int Cin, int Cout, int H, int W,
                     const float *in, const float *Wt, const float *bias,
                     float *out) {
    const int HW = H * W;
    const int H2 = 2 * H, W2o = 2 * W;
    float *inT = it->inT;
    float *temp = it->temp;
    float *w2buf = it->w2;
    transpose_Chw_to_hwC(in, inT, H, W, Cin);
    /* out pre-filled with the (folded) bias, one value per output channel. */
    fill_bias_rows(out, Cout, H2 * W2o, H2 * W2o, bias);
    for (int kh = 0; kh < 2; kh++) {
        for (int kw = 0; kw < 2; kw++) {
            /* W2[ic, oc] = Wt[ic, oc, kh, kw]; Wt is [Cin][Cout][2][2]. */
            for (int ic = 0; ic < Cin; ic++)
                for (int oc = 0; oc < Cout; oc++)
                    w2buf[(size_t)ic * Cout + oc] =
                        Wt[((size_t)ic * Cout + oc) * 4 + kh * 2 + kw];
            memset(temp, 0, (size_t)HW * Cout * sizeof(float));
            sgemm_acc(HW, Cout, Cin, inT, Cin, w2buf, Cout, temp, Cout);
            /* scatter-add: out[oc, 2h+kh, 2w+kw] += temp[h*W+w, oc] */
#pragma omp parallel for schedule(static)
            for (int oc = 0; oc < Cout; oc++) {
                float *orow = out + (size_t)oc * H2 * W2o + kh * W2o + kw;
                for (int h = 0; h < H; h++) {
                    const float *trow = temp + (size_t)h * W * Cout + oc;
                    float *orow_h = orow + (size_t)(2 * h) * W2o;
                    for (int w = 0; w < W; w++)
                        orow_h[2 * w] += trow[(size_t)w * Cout];
                }
            }
        }
    }
}