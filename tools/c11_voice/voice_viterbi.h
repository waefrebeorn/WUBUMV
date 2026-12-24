/* voice_viterbi.h — c11_voice Viterbi (C11). */
#ifndef VOICE_VITERBI_H
#define VOICE_VITERBI_H

#include <stdint.h>

typedef struct {
    double log_rowsum[N_PITCH_BINS];
    double log_sw[2][2];
    double log_kernel[TRANS_HALF + 1];
    double log_eps;
    double log_thr;
    double log_p_init;
} vit_t;

void vit_init(vit_t *v);
void vit_obs(const cand_t *c, double *log_obs, const vit_t *v);
/* Run the Viterbi over T frames. Returns decoded states (malloc'd, caller
 * frees); backptr is T x N_STATES uint16 (t=0 unused); *stage_s = viterbi secs. */
int *vit_run(const cand_t *cands, int n_frames, const vit_t *v,
             uint16_t *backptr, double *stage_s);

#endif /* VOICE_VITERBI_H */