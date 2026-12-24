/* flow_poly.h — c11_flow polynomial expansion (Farneback LSQ) (C11). Opaque
 * lsq_t/poly_t with heap handles + accessors. */
#ifndef FLOW_POLY_H
#define FLOW_POLY_H

#include <stddef.h>
#include "flow_img.h"

typedef struct lsq_t lsq_t;   /* opaque: Gram kernels + inverse entries */
typedef struct poly_t poly_t; /* opaque: 5 planes (b_y,b_x,A22,A11,A12) */

lsq_t *lsq_prepare(int n, double sigma);
void lsq_free(lsq_t *L);

poly_t *poly_alloc(int w, int h);
void poly_free(poly_t *p);
poly_t *poly_expand(const img_t *f, const lsq_t *L);

const img_t *poly_plane(const poly_t *p, int i);   /* accessor */
int poly_w(const poly_t *p);
int poly_h(const poly_t *p);

/* Bilinear sample of one float plane; *ok=0 when outside. */
float sample_plane(const img_t *im, double fx, double fy, int *ok);

#endif /* FLOW_POLY_H */