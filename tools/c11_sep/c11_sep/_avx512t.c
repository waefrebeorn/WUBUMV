#include <immintrin.h>
#include <stdio.h>
int main(void){__m512f v=_mm512_set1_ps(1.0f); float r[16]; _mm512_storeu_ps(r,v); printf("AVX512_OK r0=%f\n", r[0]); return 0;}
