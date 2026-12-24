/* superflux_util.c — c11_superflux util (C11). WAV read via the shared mir_wav. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mir_wav.h"
#include "superflux_const.h"
#include "superflux_util.h"

void sf_die(const char *msg) { fprintf(stderr, "c11_superflux: %s\n", msg); exit(1); }

void sf_usage(const char *prog)
{
    fprintf(stderr,
            "usage: %s <wav16k> <f0_track.txt> <harm.bin> <out_dir>\n"
            "  f0_track.txt: one line per 10 ms frame: \"<f0_hz> <voiced 0/1>\".\n"
            "  harm.bin: raw doubles, row-major [frame][513], 1024/256 grid.\n", prog);
    exit(2);
}

void sf_write_odf(const char *dir, const char *name, const double *v, size_t n)
{
    char path[1024];
    snprintf(path, sizeof path, "%s/%s", dir, name);
    FILE *f = fopen(path, "w");
    if (!f) sf_die("cannot write odf");
    for (size_t i = 0; i < n; i++) fprintf(f, "%.17g\n", v[i]);
    fclose(f);
}

MirWav *sf_read_wav(const char *path)
{
    MirWav *w = mir_wav_read(path);
    if (!w) sf_die("cannot open wav");
    if (mir_wav_sr(w) != SR_EXPECT) sf_die("wav must be 16 kHz");
    return w;
}