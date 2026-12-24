/* flow_farneback.c — c11_flow Farneback driver (C11). Opaque img_t/poly_t
 * (heap handles) + accessors; reuses flow_filter (gaussian_blur/resize_bilinear)
 * and flow_poly (poly_expand/lsq_prepare/sample_plane/poly_plane). The iterative
 * update_matrices/update_flow_blur/pyramid_level are static (self-contained core). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

#include "flow_img.h"
#include "flow_filter.h"
#include "flow_poly.h"
#include "flow_farneback.h"

static img_t *pyramid_level(const img_t *f, double scale)
{
    double sigma = (1.0 / scale - 1.0) * 0.5;
    int smooth_sz = (int)lround(sigma * 5.0) | 1;
    if (smooth_sz < 3) smooth_sz = 3;
    img_t *blur = img_alloc(img_w(f), img_h(f));
    gaussian_blur(f, smooth_sz, sigma, blur);
    int w = (int)lround((double)img_w(f) * scale);
    int h = (int)lround((double)img_h(f) * scale);
    if (w < 1) w = 1;
    if (h < 1) h = 1;
    img_t *out = img_alloc(w, h);
    resize_bilinear(img_data(blur), img_w(blur), img_h(blur), 1, img_data(out), w, h);
    img_free(blur);
    return out;
}

static void update_matrices(const poly_t *p1, const poly_t *p2,
                            const float *flow, float *M)
{
    const int w = poly_w(p1), h = poly_h(p1);
    const img_t *P0 = poly_plane(p1, 0), *P1 = poly_plane(p1, 1);
    const img_t *P2 = poly_plane(p1, 2), *P3 = poly_plane(p1, 3), *P4 = poly_plane(p1, 4);
    const img_t *Q0 = poly_plane(p2, 0), *Q1 = poly_plane(p2, 1);
    const img_t *Q2 = poly_plane(p2, 2), *Q3 = poly_plane(p2, 3), *Q4 = poly_plane(p2, 4);
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            size_t fi = ((size_t)y * w + x) * 2;
            double dx = (double)flow[fi + 0];
            double dy = (double)flow[fi + 1];
            double fx = (double)x + dx, fy = (double)y + dy;
            size_t i = (size_t)y * w + x;
            double r2, r3, r4, r5, r6;
            int ok;
            double w2 = (double)sample_plane(Q0, fx, fy, &ok);
            if (!ok) {
                r2 = 0.0; r3 = 0.0;
                r4 = (double)img_data(P2)[i];
                r5 = (double)img_data(P3)[i];
                r6 = (double)img_data(P4)[i] * 0.5;
            } else {
                double w3 = (double)sample_plane(Q1, fx, fy, &ok);
                double w4 = (double)sample_plane(Q2, fx, fy, &ok);
                double w5 = (double)sample_plane(Q3, fx, fy, &ok);
                double w6 = (double)sample_plane(Q4, fx, fy, &ok);
                r4 = ((double)img_data(P2)[i] + w4) * 0.5;
                r5 = ((double)img_data(P3)[i] + w5) * 0.5;
                r6 = ((double)img_data(P4)[i] + w6) * 0.25;
                r2 = ((double)img_data(P0)[i] - w2) * 0.5;
                r3 = ((double)img_data(P1)[i] - w3) * 0.5;
                r2 += r4 * dy + r6 * dx;
                r3 += r6 * dy + r5 * dx;
            }
            if (x < 5 || x >= w - 5 || y < 5 || y >= h - 5) {
                static const double bord[5] = {0.14, 0.14, 0.4472, 0.4472, 0.4472};
                double s = (x < 5 ? bord[x] : 1.0) *
                           (x >= w - 5 ? bord[w - x - 1] : 1.0) *
                           (y < 5 ? bord[y] : 1.0) *
                           (y >= h - 5 ? bord[h - y - 1] : 1.0);
                r2 *= s; r3 *= s; r4 *= s; r5 *= s; r6 *= s;
            }
            size_t mi = i * 5;
            M[mi + 0] = (float)(r5 * r5 + r6 * r6);
            M[mi + 1] = (float)((r4 + r5) * r6);
            M[mi + 2] = (float)(r4 * r4 + r6 * r6);
            M[mi + 3] = (float)(r5 * r3 + r6 * r2);
            M[mi + 4] = (float)(r6 * r3 + r4 * r2);
        }
    }
}

static void update_flow_blur(const float *M, int w, int h, int winsize,
                             float *flow)
{
    const int m = winsize / 2;
    const double scale = 1.0 / ((double)winsize * (double)winsize);
    size_t npix = (size_t)w * (size_t)h;
    float *tmp = (float *)malloc(npix * 5 * sizeof(float));
    float *blur = (float *)malloc(npix * 5 * sizeof(float));
    if (!tmp || !blur) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    for (int x = 0; x < w; ++x) {
        double acc[5] = {0, 0, 0, 0, 0};
        for (int k = -m; k <= m; ++k) {
            size_t si = (size_t)clampi(k, h) * w + x;
            for (int c = 0; c < 5; ++c) acc[c] += (double)M[si * 5 + c];
        }
        for (int y = 0; y < h; ++y) {
            size_t oi = (size_t)y * w + x;
            for (int c = 0; c < 5; ++c) tmp[oi * 5 + c] = (float)acc[c];
            size_t add = (size_t)clampi(y + 1 + m, h) * w + x;
            size_t sub = (size_t)clampi(y - m, h) * w + x;
            for (int c = 0; c < 5; ++c)
                acc[c] += (double)M[add * 5 + c] - (double)M[sub * 5 + c];
        }
    }
    for (int y = 0; y < h; ++y) {
        double acc[5] = {0, 0, 0, 0, 0};
        for (int k = -m; k <= m; ++k) {
            size_t si = (size_t)y * w + clampi(k, w);
            for (int c = 0; c < 5; ++c) acc[c] += (double)tmp[si * 5 + c];
        }
        for (int x = 0; x < w; ++x) {
            size_t oi = (size_t)y * w + x;
            for (int c = 0; c < 5; ++c) blur[oi * 5 + c] = (float)acc[c];
            size_t add = (size_t)y * w + clampi(x + 1 + m, w);
            size_t sub = (size_t)y * w + clampi(x - m, w);
            for (int c = 0; c < 5; ++c)
                acc[c] += (double)tmp[add * 5 + c] - (double)tmp[sub * 5 + c];
        }
    }
    free(tmp);
    for (size_t i = 0; i < npix; ++i) {
        double g11 = (double)blur[i * 5 + 0] * scale;
        double g12 = (double)blur[i * 5 + 1] * scale;
        double g22 = (double)blur[i * 5 + 2] * scale;
        double h1 = (double)blur[i * 5 + 3] * scale;
        double h2 = (double)blur[i * 5 + 4] * scale;
        double idet = 1.0 / (g11 * g22 - g12 * g12 + 1e-3);
        flow[i * 2 + 0] = (float)((g22 * h1 - g12 * h2) * idet);
        flow[i * 2 + 1] = (float)((g11 * h2 - g12 * h1) * idet);
    }
    free(blur);
}

void farneback(const img_t *f1, const img_t *f2,
               const params_t *par, float *flow_out)
{
    const int min_size = 32;
    int levels = par->levels;
    {
        double scale = 1.0;
        int k;
        for (k = 0; k < levels; ++k) {
            scale *= 0.5;
            if ((double)img_w(f1) * scale < min_size ||
                (double)img_h(f1) * scale < min_size)
                break;
        }
        levels = k;
    }

    lsq_t *lsq = lsq_prepare(par->poly_n, par->poly_sigma);

    float *flow = NULL;
    int fw = 0, fh = 0;
    for (int l = levels; l >= 0; --l) {
        double scale = 1.0;
        for (int i = 0; i < l; ++i) scale *= 0.5;
        img_t *l1 = pyramid_level(f1, scale);
        img_t *l2 = pyramid_level(f2, scale);
        int w = img_w(l1), h = img_h(l1);
        float *lvl_flow = (float *)calloc((size_t)w * (size_t)h * 2,
                                          sizeof(float));
        if (!lvl_flow) {
            fprintf(stderr, "c11_flow: out of memory\n");
            exit(1);
        }
        if (flow) {
            resize_bilinear(flow, fw, fh, 2, lvl_flow, w, h);
            for (size_t i = 0; i < (size_t)w * (size_t)h * 2; ++i)
                lvl_flow[i] *= 2.0f;
            free(flow);
        }
        flow = lvl_flow;
        fw = w;
        fh = h;
        poly_t *p1 = poly_expand(l1, lsq);
        poly_t *p2 = poly_expand(l2, lsq);
        size_t npix = (size_t)w * (size_t)h;
        float *M = (float *)malloc(npix * 5 * sizeof(float));
        if (!M) {
            fprintf(stderr, "c11_flow: out of memory\n");
            exit(1);
        }
        for (int it = 0; it < par->iterations; ++it) {
            update_matrices(p1, p2, flow, M);
            update_flow_blur(M, w, h, par->winsize, flow);
        }
        free(M);
        poly_free(p1);
        poly_free(p2);
        img_free(l1);
        img_free(l2);
    }
    memcpy(flow_out, flow, (size_t)fw * (size_t)fh * 2 * sizeof(float));
    free(flow);
    lsq_free(lsq);
}