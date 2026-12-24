/* tsm_wav.c — c11_tsm WAV output writer (C11). 16-bit mono PCM, the
 * deliverable format (verbatim original write_wav). Reads use shared mir_wav. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>

#include "tsm_util.h"
#include "tsm_wav.h"

static void wr_u16(unsigned char *p, uint16_t v) { p[0] = (unsigned char)(v & 0xff); p[1] = (unsigned char)((v >> 8) & 0xff); }
static void wr_u32(unsigned char *p, uint32_t v) { p[0] = (unsigned char)(v & 0xff); p[1] = (unsigned char)((v >> 8) & 0xff); p[2] = (unsigned char)((v >> 16) & 0xff); p[3] = (unsigned char)((v >> 24) & 0xff); }

void write_wav(const char *path, const double *y, size_t n, int sr)
{
    FILE *f = fopen(path, "wb");
    if (!f) tsm_die("cannot open output wav");
    unsigned char hdr[44];
    memset(hdr, 0, sizeof hdr);
    memcpy(hdr, "RIFF", 4);
    wr_u32(hdr + 4, (uint32_t)(36 + 2 * n));
    memcpy(hdr + 8, "WAVE", 4);
    memcpy(hdr + 12, "fmt ", 4);
    wr_u32(hdr + 16, 16);
    wr_u16(hdr + 20, 1);
    wr_u16(hdr + 22, 1);
    wr_u32(hdr + 24, (uint32_t)sr);
    wr_u32(hdr + 28, (uint32_t)(sr * 2));
    wr_u16(hdr + 32, 2);
    wr_u16(hdr + 34, 16);
    memcpy(hdr + 36, "data", 4);
    wr_u32(hdr + 40, (uint32_t)(2 * n));
    if (fwrite(hdr, 1, 44, f) != 44) tsm_die("wav header write failed");
    for (size_t i = 0; i < n; i++) {
        double v = y[i];
        if (v > 32767.0 / 32768.0) v = 32767.0 / 32768.0;
        if (v < -1.0) v = -1.0;
        int16_t s = (int16_t)lrint(v * 32768.0);
        unsigned char b[2] = { (unsigned char)(s & 0xff), (unsigned char)((s >> 8) & 0xff) };
        if (fwrite(b, 1, 2, f) != 2) tsm_die("wav data write failed");
    }
    fclose(f);
}