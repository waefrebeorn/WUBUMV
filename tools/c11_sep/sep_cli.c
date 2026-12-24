/* sep_cli.c — command-line parsing for the UVR driver (C11).
 * Verbatim logic from the monolithic sep_main.c (the argv loop + usage). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "sep_cli.h"

int sep_cli_parse(int argc, char **argv, SepCli *cli) {
    if (argc < 3) {
        fprintf(stderr, "usage: %s <input.wav> <out_vocals.wav> [--out-inst <p>] "
                "[--prog-dir <d>] [--threads N] [--chunks N] [--start-chunk K]\n", argv[0]);
        return 2;
    }
    cli->in_wav = argv[1];
    cli->out_voc = argv[2];
    cli->out_inst = NULL;
    cli->prog_dir = ".";
    cli->dump_dir = NULL;
    cli->max_chunks = -1;
    cli->start_chunk = 0;
    for (int i = 3; i < argc; i++) {
        if (!strcmp(argv[i], "--out-inst") && i + 1 < argc) cli->out_inst = argv[++i];
        else if (!strcmp(argv[i], "--prog-dir") && i + 1 < argc) cli->prog_dir = argv[++i];
        else if (!strcmp(argv[i], "--dump-dir") && i + 1 < argc) cli->dump_dir = argv[++i];
        else if (!strcmp(argv[i], "--threads") && i + 1 < argc) {
            char buf[16]; snprintf(buf, sizeof buf, "%s", argv[++i]);
            setenv("OMP_NUM_THREADS", buf, 1);
        } else if (!strcmp(argv[i], "--chunks") && i + 1 < argc) cli->max_chunks = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--start-chunk") && i + 1 < argc) cli->start_chunk = atoi(argv[++i]);
        else { fprintf(stderr, "unknown arg: %s\n", argv[i]); return 2; }
    }
    return 0;
}