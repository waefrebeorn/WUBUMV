/* mir_wav.c — 16-bit PCM WAV reader (mono/stereo downmixed) (C11). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mir_util.h"
#include "mir_wav.h"

struct MirWav { int16_t *pcm; size_t n; int sr; };

static uint16_t rd_u16(const unsigned char *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd_u32(const unsigned char *p)
{
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

MirWav *mir_wav_read(const char *path)
{
    FILE *f = fopen(path, "rb");
    if (!f) mir_die("cannot open wav");
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    unsigned char *buf = malloc((size_t)sz);
    if (!buf) mir_die("oom");
    if (fread(buf, 1, (size_t)sz, f) != (size_t)sz) mir_die("short read");
    fclose(f);
    if (sz < 44 || memcmp(buf, "RIFF", 4) || memcmp(buf + 8, "WAVE", 4)) mir_die("not a RIFF/WAVE file");
    int fmt_found = 0, audio_fmt = 0, channels = 0, sr = 0, bits = 0;
    size_t data_off = 0, data_len = 0;
    size_t off = 12;
    while (off + 8 <= (size_t)sz) {
        uint32_t id = rd_u32(buf + off), len = rd_u32(buf + off + 4);
        if (off + 8 + len > (size_t)sz) break;
        if (id == 0x20746d66) { /* "fmt " */
            audio_fmt = rd_u16(buf + off + 8);
            channels = rd_u16(buf + off + 10);
            sr = (int)rd_u32(buf + off + 12);
            bits = rd_u16(buf + off + 22);
            fmt_found = 1;
        } else if (id == 0x61746164) { /* "data" */
            data_off = off + 8;
            data_len = len;
            break;
        }
        off += 8 + len + (len & 1);
    }
    if (!fmt_found || !data_off) mir_die("wav has no fmt/data chunk");
    if (audio_fmt != 1 || bits != 16) mir_die("wav must be 16-bit PCM");
    if (channels < 1 || channels > 2) mir_die("wav must be mono or stereo");
    size_t frames = data_len / (size_t)(2 * channels);
    int16_t *pcm = malloc(frames * sizeof(int16_t));
    if (!pcm) mir_die("oom");
    for (size_t i = 0; i < frames; i++) {
        int32_t s = (int32_t)(int16_t)rd_u16(buf + data_off + i * 2 * channels);
        if (channels == 2) s = (s + (int32_t)(int16_t)rd_u16(buf + data_off + i * 2 * channels + 2)) / 2;
        pcm[i] = (int16_t)s;
    }
    free(buf);
    MirWav *w = malloc(sizeof *w);
    if (!w) mir_die("oom");
    w->pcm = pcm; w->n = frames; w->sr = sr;
    return w;
}

void mir_wav_free(MirWav *w) { if (w) { free(w->pcm); free(w); } }
size_t mir_wav_n(const MirWav *w) { return w->n; }
int mir_wav_sr(const MirWav *w) { return w->sr; }
const int16_t *mir_wav_pcm(const MirWav *w) { return w->pcm; }