/* wubu_audio_write.c — WAV write (C11).
 * Writes mono or interleaved-stereo float wav (PCM 16-bit). Verbatim logic
 * from the monolithic wubu_audioio.c. */
#include <stdio.h>

#include "wubu_audioio.h"

int wubu_audio_write(const char *path, const float *data, int n, int sr, int stereo) {
    if (!path || !data || n <= 0 || sr <= 0) return -1;
    int ch = stereo ? 2 : 1;
    unsigned int data_bytes = (unsigned int)n * ch * 2;
    FILE *f = fopen(path, "wb");
    if (!f) return -1;
    /* RIFF header (PCM 16) */
    fwrite("RIFF", 1, 4, f);
    unsigned int riff = 36 + data_bytes;
    fwrite(&riff, 4, 1, f);
    fwrite("WAVE", 1, 4, f);
    fwrite("fmt ", 1, 4, f);
    unsigned int fmt_sz = 16;
    unsigned short fmt_tag = 1, nch = (unsigned short)ch;
    unsigned int srate = (unsigned int)sr, brate = (unsigned int)sr * ch * 2;
    unsigned short balign = (unsigned short)(ch * 2), bbits = 16;
    fwrite(&fmt_sz, 4, 1, f);
    fwrite(&fmt_tag, 2, 1, f);
    fwrite(&nch, 2, 1, f);
    fwrite(&srate, 4, 1, f);
    fwrite(&brate, 4, 1, f);
    fwrite(&balign, 2, 1, f);
    fwrite(&bbits, 2, 1, f);
    fwrite("data", 1, 4, f);
    fwrite(&data_bytes, 4, 1, f);
    for (int i = 0; i < n * ch; i++) {
        float v = data[i];
        if (v > 1.0f) v = 1.0f;
        if (v < -1.0f) v = -1.0f;
        short s = (short)(v * 32767.0f);
        fwrite(&s, 2, 1, f);
    }
    fclose(f);
    return 0;
}