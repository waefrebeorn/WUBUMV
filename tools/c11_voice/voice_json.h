/* voice_json.h — c11_voice JSON writers (C11). */
#ifndef VOICE_JSON_H
#define VOICE_JSON_H

#include <stdio.h>

#include "voice_bounds.h"   /* defines seg_t */

const char *voice_base_name(const char *path);

void write_curve(const char *path, const char *wav_base, int n_frames,
                 const double *t, const double *f0, const double *f0_yin,
                 const double *voicing, const double *cpp,
                 const double *hnr, const uint8_t *voiced,
                 const uint8_t *pyin_voiced, const double *voiced_prob,
                 double thr_v, double thr_c, double thr_h);

void write_bounds(const char *path, const char *wav_base, const seg_t *segs,
                  int n_segs, double thr_v, double thr_c, double thr_h);

#endif /* VOICE_JSON_H */