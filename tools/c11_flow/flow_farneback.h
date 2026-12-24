/* flow_farneback.h — c11_flow Farneback driver + params (C11). */
#ifndef FLOW_FARNEBACK_H
#define FLOW_FARNEBACK_H

#include <stddef.h>
#include "flow_img.h"
#include "flow_poly.h"

typedef struct {
    int levels;      /* pyramid levels ABOVE the base, default 3 */
    int winsize;     /* window side, default 15 */
    int iterations;  /* per level, default 3 */
    int poly_n;      /* expansion kernel half-width, default 5 */
    double poly_sigma; /* expansion sigma, default 1.1 */
} params_t;

/* Compute dense flow between two gray float images. flow_out holds w*h*2 floats. */
void farneback(const img_t *f1, const img_t *f2, const params_t *par, float *flow_out);

#endif /* FLOW_FARNEBACK_H */