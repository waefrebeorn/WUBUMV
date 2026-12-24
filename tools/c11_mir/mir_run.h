/* mir_run.h — c11_mir beats/features mode driver (C11). */
#ifndef MIR_RUN_H
#define MIR_RUN_H

/* Runs the `beats`/`features` mode. argi points past the program name
 * (caller passes 1); it consumes an optional leading "beats"/"features"
 * token, then <wav16k-mono> <out.json> plus options. Returns 0 on success,
 * 1 on usage/error. */
int mir_run_beats_features(int argc, char **argv, int argi);

#endif /* MIR_RUN_H */