/* test_audioio_read.c — minimal read-only check (C11). */
#include <stdio.h>
#include <stdlib.h>
#include "wubu_audioio.h"
int main(int argc, char **argv) {
    const char *in = argc > 1 ? argv[1] : "x.wav";
    WuBuAudio *m = wubu_audio_read(in);
    if (!m) { printf("READ NULL\n"); return 1; }
    printf("READ ok n=%d sr=%d first=%f\n", m->n, m->sr, m->data[0]);
    wubu_audio_free(m);
    printf("READ DONE\n");
    return 0;
}