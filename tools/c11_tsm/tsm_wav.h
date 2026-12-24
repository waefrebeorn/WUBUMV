/* tsm_wav.h — c11_tsm WAV output writer (C11). Reads via shared mir_wav;
 * write_wav is the tool's 16-bit mono deliverable writer. */
#ifndef TSM_WAV_H
#define TSM_WAV_H

#include <stddef.h>

void write_wav(const char *path, const double *y, size_t n, int sr);

#endif /* TSM_WAV_H */