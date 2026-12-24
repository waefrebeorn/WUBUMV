/* sep_cli.h — command-line parsing for the UVR driver (C11).
 * Internal to sep_main; the thin sep_main.c facade delegates here. */
#ifndef SEP_CLI_H
#define SEP_CLI_H

typedef struct {
    const char *in_wav;
    const char *out_voc;
    const char *out_inst;   /* NULL if not requested */
    const char *prog_dir;   /* default "." */
    const char *dump_dir;   /* NULL = in-memory OLA mode */
    int max_chunks;         /* -1 = all */
    int start_chunk;
} SepCli;

/* Parse argc/argv. Returns 0 on success, 2 on usage error. */
int sep_cli_parse(int argc, char **argv, SepCli *cli);

#endif /* SEP_CLI_H */