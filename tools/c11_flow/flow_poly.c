/* flow_poly.c — c11_flow polynomial expansion (Farneback LSQ) (C11).
 * Opaque lsq_t/poly_t (heap handles) + accessors; uses img_t accessors +
 * flow_filter (sep_conv) for the moments. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#include "flow_img.h"
#include "flow_filter.h"
#include "flow_poly.h"

struct lsq_t {
    float *g, *xg, *xxg; /* length 2n+1, index 0 <=> offset -n */
    int n;               /* half-width: kernel spans 2n+1 taps */
    double ig11, ig03, ig33, ig55;
};

struct poly_t {
    img_t *p[5];
    int w, h;
};

static void mat6_inv(const double a[6][6], double inv[6][6])
{
    double m[6][12];
    for (int i = 0; i < 6; ++i) {
        for (int j = 0; j < 6; ++j) m[i][j] = a[i][j];
        for (int j = 0; j < 6; ++j) m[i][6 + j] = (i == j) ? 1.0 : 0.0;
    }
    for (int col = 0; col < 6; ++col) {
        int piv = col;
        for (int r = col + 1; r < 6; ++r)
            if (fabs(m[r][col]) > fabs(m[piv][col])) piv = r;
        if (piv != col)
            for (int j = 0; j < 12; ++j) {
                double t = m[col][j]; m[col][j] = m[piv][j]; m[piv][j] = t;
            }
        double d = m[col][col];
        if (fabs(d) < 1e-300) {
            fprintf(stderr, "c11_flow: singular Gram matrix\n");
            exit(1);
        }
        for (int j = 0; j < 12; ++j) m[col][j] /= d;
        for (int r = 0; r < 6; ++r) {
            if (r == col) continue;
            double f = m[r][col];
            if (f == 0.0) continue;
            for (int j = 0; j < 12; ++j) m[r][j] -= f * m[col][j];
        }
    }
    for (int i = 0; i < 6; ++i)
        for (int j = 0; j < 6; ++j) inv[i][j] = m[i][6 + j];
}

lsq_t *lsq_prepare(int n, double sigma)
{
    lsq_t *L = malloc(sizeof(*L));
    if (!L) { fprintf(stderr, "c11_flow: oom\n"); exit(1); }
    L->n = n;
    int nk = 2 * n + 1;
    L->g = (float *)malloc((size_t)nk * sizeof(float));
    L->xg = (float *)malloc((size_t)nk * sizeof(float));
    L->xxg = (float *)malloc((size_t)nk * sizeof(float));
    if (!L->g || !L->xg || !L->xxg) { fprintf(stderr, "c11_flow: oom\n"); exit(1); }
    if (sigma < 1e-9) sigma = n * 0.3;
    double sum = 0.0;
    for (int x = -n; x <= n; ++x) {
        double v = exp(-(double)x * (double)x / (2.0 * sigma * sigma));
        L->g[x + n] = (float)v;
        sum += v;
    }
    double inv_sum = 1.0 / sum;
    for (int x = -n; x <= n; ++x) {
        double g = (double)L->g[x + n] * inv_sum;
        L->g[x + n] = (float)g;
        L->xg[x + n] = (float)((double)x * g);
        L->xxg[x + n] = (float)((double)x * (double)x * g);
    }
    double ex2 = 0.0, ex4 = 0.0;
    for (int x = -n; x <= n; ++x) {
        double g = (double)L->g[x + n];
        ex2 += g * (double)x * (double)x;
        ex4 += g * (double)x * (double)x * (double)x * (double)x;
    }
    double G[6][6] = {{0}};
    G[0][0] = 1.0;
    G[1][1] = ex2;
    G[3][3] = ex4;
    G[5][5] = ex2 * ex2;
    G[2][2] = G[0][3] = G[0][4] = G[3][0] = G[4][0] = ex2;
    G[4][4] = ex4;
    G[3][4] = G[4][3] = ex2 * ex2;
    double inv[6][6];
    mat6_inv(G, inv);
    L->ig11 = inv[1][1];
    L->ig03 = inv[0][3];
    L->ig33 = inv[3][3];
    L->ig55 = inv[5][5];
    return L;
}

void lsq_free(lsq_t *L)
{
    if (!L) return;
    free(L->g);
    free(L->xg);
    free(L->xxg);
    free(L);
}

poly_t *poly_alloc(int w, int h)
{
    poly_t *p = malloc(sizeof(*p));
    if (!p) { fprintf(stderr, "c11_flow: oom\n"); exit(1); }
    p->w = w;
    p->h = h;
    for (int i = 0; i < 5; ++i) p->p[i] = img_alloc(w, h);
    return p;
}

void poly_free(poly_t *p)
{
    if (!p) return;
    for (int i = 0; i < 5; ++i) img_free(p->p[i]);
    free(p);
}

poly_t *poly_expand(const img_t *f, const lsq_t *L)
{
    const int w = img_w(f), h = img_h(f);
    const int nk = 2 * L->n + 1;
    img_t *m0 = img_alloc(w, h);  /* b1: smoothed signal */
    img_t *mx = img_alloc(w, h);  /* b2: x-moment */
    img_t *my = img_alloc(w, h);  /* b3: y-moment */
    img_t *mxx = img_alloc(w, h); /* b4: x^2-moment */
    img_t *myy = img_alloc(w, h); /* b5: y^2-moment */
    img_t *mxy = img_alloc(w, h); /* b6: xy-moment */
    sep_conv(f, L->g, L->g, nk, m0);
    sep_conv(f, L->xg, L->g, nk, mx);
    sep_conv(f, L->g, L->xg, nk, my);
    sep_conv(f, L->xxg, L->g, nk, mxx);
    sep_conv(f, L->g, L->xxg, nk, myy);
    sep_conv(f, L->xg, L->xg, nk, mxy);

    poly_t *p = poly_alloc(w, h);
    const size_t n = (size_t)w * (size_t)h;
    float *const planes[5] = { img_data(p->p[0]), img_data(p->p[1]),
                              img_data(p->p[2]), img_data(p->p[3]),
                              img_data(p->p[4]) };
    const float *const srcs[6] = { img_data(my), img_data(mx), img_data(m0),
                                  img_data(myy), img_data(mxx), img_data(mxy) };
    for (size_t i = 0; i < n; ++i) {
        planes[0][i] = (float)((double)srcs[0][i] * L->ig11);
        planes[1][i] = (float)((double)srcs[1][i] * L->ig11);
        planes[2][i] = (float)((double)srcs[2][i] * L->ig03 +
                             (double)srcs[3][i] * L->ig33);   /* A22 = m0*ig03 + myy*ig33 */
        planes[3][i] = (float)((double)srcs[2][i] * L->ig03 +
                             (double)srcs[4][i] * L->ig33);   /* A11 = m0*ig03 + mxx*ig33 */
        planes[4][i] = (float)((double)srcs[5][i] * L->ig55);
    }
    img_free(m0); img_free(mx); img_free(my);
    img_free(mxx); img_free(myy); img_free(mxy);
    return p;
}

const img_t *poly_plane(const poly_t *p, int i) { return p->p[i]; }
int poly_w(const poly_t *p) { return p->w; }
int poly_h(const poly_t *p) { return p->h; }

float sample_plane(const img_t *im, double fx, double fy, int *ok)
{
    int x1 = (int)floor(fx), y1 = (int)floor(fy);
    *ok = 0;
    if (x1 < 0 || y1 < 0 || x1 >= img_w(im) - 1 || y1 >= img_h(im) - 1)
        return 0.0f;
    double tx = fx - x1, ty = fy - y1;
    size_t i00 = (size_t)y1 * img_w(im) + x1;
    const float *d = img_data(im);
    double v00 = d[i00], v01 = d[i00 + 1];
    double v10 = d[i00 + img_w(im)], v11 = d[i00 + img_w(im) + 1];
    *ok = 1;
    return (float)((1.0 - tx) * (1.0 - ty) * v00 + tx * (1.0 - ty) * v01 +
                   (1.0 - tx) * ty * v10 + tx * ty * v11);
}