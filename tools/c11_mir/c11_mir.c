/* c11_mir.c — C11 MIR core entry point (thin dispatcher).
 * Modes: `beats` (default) | `features` | `snap`.
 * The logic lives in mir_run.c / mir_snap.c; this is the entry only. */
#include <stdio.h>
#include <string.h>

#include "mir_run.h"
#include "mir_snap.h"

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: %s [beats|features] <wav16k-mono> <out.json> "
                        "[--dump-flux flux.txt] [--dump-mag mag.bin]\n"
                        "       [--floor frac] [--dump-tempogram temp.bin]\n"
                        "       %s snap <wav16k-mono> <words.json> <out.json> "
                        "[--window 0.4] [--lambda 2.0] [--flux mix|vocal] "
                        "[--dump-flux flux.txt]\n", argv[0], argv[0]);
        return 1;
    }
    if (!strcmp(argv[1], "snap")) return mir_snap_run(argc, argv, 2);
    return mir_run_beats_features(argc, argv, 1);
}