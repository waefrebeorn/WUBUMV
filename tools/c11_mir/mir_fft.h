/* mir_fft.h — iterative radix-2 Cooley-Tukey FFT/IFFT (C11). */
#ifndef MIR_FFT_H
#define MIR_FFT_H

#include <complex.h>

void mir_fft(double complex *x, int n);
void mir_ifft(double complex *x, int n);

#endif /* MIR_FFT_H */