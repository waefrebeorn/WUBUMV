/* sep_interp.c — interpreter for a compiled c11_sep program (thin facade).
 *
 * Logic lives in sep_interp_core.c (lifecycle/accessors/run loop),
 * sep_interp_conv.c (conv_gemm / convtranspose2x2) and
 * sep_interp_step.c (op dispatch). The public API is in sep_interp.h; the
 * SepInterp layout is in sep_interp_internal.h. The original monolithic file
 * is kept as sep_interp_mono.c for parity. */
/* All functionality lives in the sibling modules; see those for behavior. */