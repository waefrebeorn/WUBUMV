/* test_expand_split.c — poly_expand unit test against the split modules
 * (opaque lsq_t/poly_t, heap handles). Mirrors test_expand.c's check()/main
 * exactly (same 64x64 image, same coefficients, same interior margin, same
 * plane mapping) so residuals match the monolithic harness. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stddef.h>

#include "flow_img.h"
#include "flow_poly.h"

static void check(const char *name, const img_t *f, int n, double sigma)
{
    lsq_t *L = lsq_prepare(n, sigma);
    poly_t *p = poly_expand(f, L);
    int w = img_w(f), h = img_h(f);
    double a11_max = 0, a22_max = 0, a12_max = 0, bx_err = 0, by_err = 0;
    int cnt = 0;
    const float *d0 = img_data(poly_plane(p, 0)); /* by */
    const float *d1 = img_data(poly_plane(p, 1)); /* bx */
    const float *d2 = img_data(poly_plane(p, 2)); /* A22 */
    const float *d3 = img_data(poly_plane(p, 3)); /* A11 */
    const float *d4 = img_data(poly_plane(p, 4)); /* A12 */
    for (int y = 2 * n; y < h - 2 * n; ++y) {
        for (int x = 2 * n; x < w - 2 * n; ++x) {
            size_t i = (size_t)y * w + x;
            double ex = (double)(x - w / 2), ey = (double)(y - h / 2);
            double want_a11 = 0.05, want_a22 = 0.03, want_a12 = 0.02;
            double want_bx = 0.1 * ex + 0.02 * ey + 0.7;
            double want_by = 0.06 * ey + 0.02 * ex - 0.4;
            double a11 = d3[i], a22 = d2[i], a12 = d4[i];
            double bx = d1[i], by = d0[i];
            if (fabs(a11 - want_a11) > a11_max) a11_max = fabs(a11 - want_a11);
            if (fabs(a22 - want_a22) > a22_max) a22_max = fabs(a22 - want_a22);
            if (fabs(a12 - want_a12) > a12_max) a12_max = fabs(a12 - want_a12);
            if (fabs(bx - want_bx) > bx_err) bx_err = fabs(bx - want_bx);
            if (fabs(by - want_by) > by_err) by_err = fabs(by - want_by);
            ++cnt;
        }
    }
    printf("%s: n=%d sigma=%.2f npts=%d  max|A11-0.05|=%.2e  "
           "max|A22-0.03|=%.2e  max|A12-0.02|=%.2e  max|bx-want|=%.2e  "
           "max|by-want|=%.2e\n",
           name, n, sigma, cnt, a11_max, a22_max, a12_max, bx_err, by_err);
    poly_free(p);
    lsq_free(L);
}

int main(void)
{
    const int w = 64, h = 64;
    img_t *f = img_alloc(w, h);
    for (int y = 0; y < h; ++y)
        for (int x = 0; x < w; ++x) {
            double ex = (double)(x - w / 2), ey = (double)(y - h / 2);
            img_data(f)[(size_t)y * w + x] =
                (float)(0.05 * ex * ex + 0.03 * ey * ey +
                        0.02 * ex * ey + 0.7 * ex - 0.4 * ey + 128.0);
        }
    check("quadratic", f, 5, 1.1);
    check("quadratic-n3", f, 3, 1.0);
    for (size_t i = 0; i < (size_t)w * h; ++i) img_data(f)[i] = 128.0f;
    lsq_t *L = lsq_prepare(5, 1.1);
    poly_t *p = poly_expand(f, L);
    double worst = 0.0;
    for (size_t i = 0; i < (size_t)w * h; ++i)
        for (int c = 0; c < 5; ++c) {
            double v = fabs(img_data(poly_plane(p, c))[i]);
            if (v > worst) worst = v;
        }
    printf("flat-128: max |coeff| over all 5 planes = %.3e (want ~0)\n", worst);
    poly_free(p);
    lsq_free(L);
    img_free(f);
    return 0;
}