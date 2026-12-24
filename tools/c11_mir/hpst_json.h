/* hpst_json.h — segment JSON writer (C11). */
#ifndef HPST_JSON_H
#define HPST_JSON_H

#include <stdio.h>

#include "hpst_vad.h"   /* defines Segment */

void hpst_json_segments(FILE *o, const Segment *segs, size_t n);

#endif /* HPST_JSON_H */