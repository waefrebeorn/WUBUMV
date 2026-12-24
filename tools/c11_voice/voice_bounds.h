/* voice_bounds.h — c11_voice VAD bounds (C11). */
#ifndef VOICE_BOUNDS_H
#define VOICE_BOUNDS_H

#include <stddef.h>
#include <stdint.h>

typedef struct {
    double start, end, confidence;
} seg_t;

/* voiced[t] -> segments with the reference two-pass rules (merge gaps < 1.0 s,
 * drop < 0.5 s, split > 30 s at min-voicing frame w/ 2 s edge guard, pad
 * 0.3 s, clamp, round 0.01, confidence = mean voicing). Returns count. */
int make_bounds(const uint8_t *voiced, const double *voicing_curve,
                int n_frames, double track_len, seg_t *segs, int max_segs);

#endif /* VOICE_BOUNDS_H */