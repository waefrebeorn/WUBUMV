/* flow_filter.h — c11_flow spatial filters/resize (C11). */
#ifndef FLOW_FILTER_H
#define FLOW_FILTER_H

#include "flow_img.h"

/* Clamp index for replicate borders. */
int clampi(int x, int n);

/* Reflect-101 border: -1 -> 1, -2 -> 2, n -> n-2, n+1 -> n-3 ... */
int reflect101(int x, int n);

/* Separable convolution (horizontal then vertical), replicate borders.
 * kx/ky size nk. out must not alias src. */
void sep_conv(const img_t *src, const float *kx, const float *ky,
              int nk, img_t *out);

/* Gaussian blur (OpenCV getGaussianKernel + GaussianBlur, BORDER_REFLECT_101). */
void gaussian_blur(const img_t *src, int n, double sigma, img_t *out);

/* Bilinear resize (0.5-offset, OpenCV INTER_LINEAR), ch channels. */
void resize_bilinear(const float *src, int w0, int h0, int ch,
                     float *dst, int w1, int h1);

#endif /* FLOW_FILTER_H */