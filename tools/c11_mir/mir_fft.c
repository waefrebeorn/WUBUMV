/* mir_fft.c — iterative radix-2 Cooley-Tukey FFT/IFFT (C11). */
#include <math.h>
#include <complex.h>

#include "mir_fft.h"

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

void mir_fft(double complex *x, int n)
{
    for (int i = 1, j = 0; i < n; i++) {
        int bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) { double complex t = x[i]; x[i] = x[j]; x[j] = t; }
    }
    for (int len = 2; len <= n; len <<= 1) {
        double ang = -2.0 * M_PI / len;
        double complex wlen = cos(ang) + I * sin(ang);
        for (int i = 0; i < n; i += len) {
            double complex w = 1.0;
            for (int k = 0; k < len / 2; k++) {
                double complex u = x[i + k], v = x[i + k + len / 2] * w;
                x[i + k] = u + v;
                x[i + k + len / 2] = u - v;
                w *= wlen;
            }
        }
    }
}

void mir_ifft(double complex *x, int n)
{
    for (int i = 0; i < n; i++) x[i] = conj(x[i]);
    mir_fft(x, n);
    for (int i = 0; i < n; i++) x[i] = conj(x[i]) / n;
}