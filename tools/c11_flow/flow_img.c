/* flow_img.c — c11_flow opaque image handle (C11). Heap handles. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#include "flow_img.h"

struct img_t {
    float *d;   /* row-major, w*h */
    int w, h;
};

img_t *img_alloc(int w, int h)
{
    img_t *im = malloc(sizeof(*im));
    if (!im) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    im->w = w;
    im->h = h;
    im->d = (float *)calloc((size_t)w * (size_t)h, sizeof(float));
    if (!im->d) {
        fprintf(stderr, "c11_flow: out of memory\n");
        exit(1);
    }
    return im;
}

void img_free(img_t *im)
{
    if (!im) return;
    free(im->d);
    free(im);
}

float *img_data(const img_t *im) { return im->d; }
int img_w(const img_t *im) { return im->w; }
int img_h(const img_t *im) { return im->h; }

img_t *read_raw(const char *path, int w, int h)
{
    FILE *fp = fopen(path, "rb");
    if (!fp) {
        fprintf(stderr, "c11_flow: cannot open %s\n", path);
        exit(1);
    }
    size_t n = (size_t)w * (size_t)h;
    uint8_t *buf = (uint8_t *)malloc(n);
    if (!buf || fread(buf, 1, n, fp) != n) {
        fprintf(stderr, "c11_flow: short read %s\n", path);
        exit(1);
    }
    fclose(fp);
    img_t *im = img_alloc(w, h);
    for (size_t i = 0; i < n; ++i)
        im->d[i] = (float)buf[i];
    free(buf);
    return im;
}