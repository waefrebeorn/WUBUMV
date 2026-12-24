/* sep_const.h — UVR demix recipe constants (C11). Single source for the
 * chunk-loop/io/pipeline modules (no god header; just the constants). */
#ifndef SEP_CONST_H
#define SEP_CONST_H

#define N_FFT 6144
#define HOP 1024
#define DIM_F 3072
#define DIM_T 256
#define CHUNK_SIZE 261120
#define TRIM 3072
#define GEN_SIZE 254976
#define OVERLAP_Q 0.25
#define COMPENSATE 1.01f

#endif /* SEP_CONST_H */