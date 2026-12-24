/* hpst_vad.h — RMS-VAD segmentation (C11). */
#ifndef HPST_VAD_H
#define HPST_VAD_H

#include <stddef.h>

typedef struct { double start, end; } Segment;

/* RMS-VAD (ported from MV-11 test2_segment_transcribe.py): thr = VAD_THR_FRAC
 * x p99(env); merge runs < VAD_MIN_SIL; drop < VAD_MIN_LEN; split > VAD_MAX_LEN
 * at quietest point (recursive, VAD_EDGE_GUARD, else midpoint); pad VAD_PAD;
 * clamp to [0, dur]. Returns segment count; out is caller-allocated (cap). */
size_t hpst_rms_vad(const double *env, size_t nframes, double hop_s,
                   double dur, Segment *out, size_t cap);

#endif /* HPST_VAD_H */