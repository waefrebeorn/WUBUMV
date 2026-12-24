/* hpst_json.c — segment JSON writer (C11). */
#include <stdio.h>

#include "hpst_vad.h"
#include "hpst_json.h"

void hpst_json_segments(FILE *o, const Segment *segs, size_t n)
{
    fputc('[', o);
    for (size_t i = 0; i < n; i++)
        fprintf(o, "%s{\"start\": %.2f, \"end\": %.2f}", i ? ", " : "", segs[i].start, segs[i].end);
    fputc(']', o);
}