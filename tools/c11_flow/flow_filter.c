/* flow_filter.c — c11_flow spatial filters/resize (C11). Uses img_t accessors. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

#include "flow_img.h"
#include "flow_filter.h"

int clampi(int x, int n)
{
    if (x < 0) return 0;
    if (x >= n) return n - 1;
    return x;
}

int reflect101(int x, int n)
{
    if (n <= 1) return 0;
    while (x < 0 || x >= n) {
        if (x < 0) x = -x;
        if (x >= n) x = 2 * n - 2 - x;
    }
    return x;
}

void sep_conv(const img_t *src, const float *kx, const float *ky,
              int nk, img_t *out)
{
    const int r = nk / 2;
    const int w = img_w(src), h = img_h(src);
    float *tmp = (float *)malloc((size_t)w * (size_t)h * sizeof(float));
    if (!tmp) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    const float *sd = img_data(src);
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            double acc = 0.0;
            for (int k = 0; k < nk; ++k) {
                int sx = clampi(x + k - r, w);
                acc += (double)kx[k] * (double)sd[(size_t)y * w + sx];
            }
            tmp[(size_t)y * w + x] = (float)acc;
        }
    }
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            double acc = 0.0;
            for (int k = 0; k < nk; ++k) {
                int sy = clampi(y + k - r, h);
                acc += (double)ky[k] * (double)tmp[(size_t)sy * w + x];
            }
            img_data(out)[(size_t)y * w + x] = (float)acc;
        }
    }
    free(tmp);
}

void gaussian_blur(const img_t *src, int n, double sigma, img_t *out)
{
    if (sigma <= 0.0)
        sigma = 0.3 * ((n - 1) * 0.5 - 1.0) + 0.8;
    float *k = (float *)malloc((size_t)n * sizeof(float));
    if (!k) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    const int r = n / 2;
    double sum = 0.0;
    for (int i = 0; i < n; ++i) {
        double x = (double)(i - r);
        double v = exp(-x * x / (2.0 * sigma * sigma));
        k[i] = (float)v;
        sum += v;
    }
    for (int i = 0; i < n; ++i)
        k[i] = (float)((double)k[i] / sum);
    const int w = img_w(src), h = img_h(src);
    const float *sd = img_data(src);
    float *tmp = (float *)malloc((size_t)w * (size_t)h * sizeof(float));
    if (!tmp) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            double acc = 0.0;
            for (int i = 0; i < n; ++i) {
                int sx = reflect101(x + i - r, w);
                acc += (double)k[i] * (double)sd[(size_t)y * w + sx];
            }
            tmp[(size_t)y * w + x] = (float)acc;
        }
    }
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            double acc = 0.0;
            for (int i = 0; i < n; ++i) {
                int sy = reflect101(y + i - r, h);
                acc += (double)k[i] * (double)tmp[(size_t)sy * w + x];
            }
            img_data(out)[(size_t)y * w + x] = (float)acc;
        }
    }
    free(tmp);
    free(k);
}

void resize_bilinear(const float *src, int w0, int h0, int ch,
                     float *dst, int w1, int h1)
{
    for (int y = 0; y < h1; ++y) {
        double sy = ((double)y + 0.5) * (double)h0 / (double)h1 - 0.5;
        int y0 = (int)floor(sy);
        double fy = sy - y0;
        if (y0 < 0) { y0 = 0; fy = 0.0; }
        if (y0 > h0 - 2) { y0 = h0 - 2; fy = 1.0; }
        if (h0 < 2) { y0 = 0; fy = 0.0; }
        for (int x = 0; x < w1; ++x) {
            double sx = ((double)x + 0.5) * (double)w0 / (double)w1 - 0.5;
            int x0 = (int)floor(sx);
            double fx = sx - x0;
            if (x0 < 0) { x0 = 0; fx = 0.0; }
            if (x0 > w0 - 2) { x0 = w0 - 2; fx = 1.0; }
            if (w0 < 2) { x0 = 0; fx = 0.0; }
            for (int c = 0; c < ch; ++c) {
                double v00 = src[((size_t)y0 * w0 + x0) * ch + c];
                double v01 = src[((size_t)y0 * w0 + x0 + 1) * ch + c];
                double v10 = src[((size_t)(y0 + 1) * w0 + x0) * ch + c];
                double v11 = src[((size_t)(y0 + 1) * w0 + x0 + 1) * ch + c];
                double top = v00 + (v01 - v00) * fx;
                double bot = v10 + (v11 - v10) * fx;
                dst[((size_t)y * w1 + x) * ch + c] =
                    (float)(top + (bot - top) * fy);
            }
        }
    }
}