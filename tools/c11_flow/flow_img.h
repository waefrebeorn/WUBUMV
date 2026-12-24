/* flow_img.h — c11_flow opaque image handle (C11). Opaque, heap handle. */
#ifndef FLOW_IMG_H
#define FLOW_IMG_H

#include <stddef.h>

typedef struct img_t img_t;   /* opaque: row-major float w*h */

img_t *img_alloc(int w, int h);
void img_free(img_t *im);
float *img_data(const img_t *im);
int img_w(const img_t *im);
int img_h(const img_t *im);

/* Load a raw uint8 gray frame (W*H bytes) into a heap float image. */
img_t *read_raw(const char *path, int w, int h);

#endif /* FLOW_IMG_H */