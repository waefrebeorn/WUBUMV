/* test_gemm_scalar.c — TEST-ONLY scalar sgemm_acc (row-major, accumulate).
 * Replaces sep_gemm.c's AVX512 sgemm_acc for parity testing on hosts without
 * AVX512. The GEMM is shared support (not part of the sep_interp split), so
 * mono and split both use this scalar kernel — the parity tests the interp
 * logic (core/conv/step), not the GEMM. Semantics: C[M][N] += A[M][K]*B[K][N],
 * row-major with leading dims lda/ldb/ldc. */
#include <stddef.h>

void sgemm_acc(int M, int N, int K, const float *A, int lda,
               const float *B, int ldb, float *C, int ldc) {
    for (int i = 0; i < M; i++)
        for (int j = 0; j < N; j++) {
            float acc = C[(size_t)i * ldc + j];
            for (int k = 0; k < K; k++)
                acc += A[(size_t)i * lda + k] * B[(size_t)k * ldb + j];
            C[(size_t)i * ldc + j] = acc;
        }
}