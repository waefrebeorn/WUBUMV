/* sep_util.h — shared driver helpers (C11). */
#ifndef SEP_UTIL_H
#define SEP_UTIL_H

#include <time.h>
#include <math.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static inline double sep_now_s(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

/* np.hanning(M): symmetric Hann, w[n] = 0.5 - 0.5*cos(2*pi*n/(M-1)). */
static inline void sep_hanning(float *w, int M) {
    if (M <= 1) { if (M == 1) w[0] = 1.0f; return; }
    for (int n = 0; n < M; n++)
        w[n] = 0.5f - 0.5f * (float)cos(2.0 * M_PI * n / (M - 1));
}

#endif /* SEP_UTIL_H */