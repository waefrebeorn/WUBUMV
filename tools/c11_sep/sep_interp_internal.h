/* sep_interp_internal.h — INTERNAL implementation struct for the c11_sep
 * interpreter (not public API). The public handle stays opaque in
 * sep_interp.h; this holds the layout the core/conv/step modules share.
 * Declared here (not a god header) so the three modules agree on layout. */
#ifndef SEP_INTERP_INTERNAL_H
#define SEP_INTERP_INTERNAL_H

#include "sep_prog.h"

struct SepInterp {
    SepProgHeader hdr;
    SepSlot *slots;
    SepInstr *instrs;
    float *weights;
    size_t weights_len;
    float *arena;
    double *timings;
    double total_time;
    /* scratch (sized by max conv shapes in create) */
    float *im2col;
    float *w2;
    float *outT;
    float *inT;
    float *temp;
};

#endif /* SEP_INTERP_INTERNAL_H */