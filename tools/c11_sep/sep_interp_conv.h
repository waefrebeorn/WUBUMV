/* sep_interp_conv.h — conv kernels used by the interpreter step (C11).
 * conv_gemm (im2col-tiled SGEMM for 3x3 s1 / 2x2 s2) and
 * convtranspose2x2 (ConvTranspose 2x2 s2 via 4 GEMMs + scatter-add).
 * Internal to the interpreter; declared here for the step module. */
#ifndef SEP_INTERP_CONV_H
#define SEP_INTERP_CONV_H

#include "sep_interp_internal.h"
#include "sep_interp.h"   /* opaque SepInterp typedef */

void conv_gemm(SepInterp *it, int Cin, int Cout, int H, int W, const float *in,
               const float *Wt, const float *bias,
               int KH, int KW, int stride, int pad, float *out);
void convtranspose2x2(SepInterp *it, int Cin, int Cout, int H, int W,
                     const float *in, const float *Wt, const float *bias,
                     float *out);

#endif /* SEP_INTERP_CONV_H */