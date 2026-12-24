/* mir_snap.h — c11_mir `snap` mode driver (C11). */
#ifndef MIR_SNAP_H
#define MIR_SNAP_H

/* Runs the `snap` mode (word-time snapper). argi points past the "snap"
 * token (caller passes 2); then <wav16k> <words.json> <out.json> plus
 * options. Returns 0 on success, 1 on usage/error. */
int mir_snap_run(int argc, char **argv, int argi);

#endif /* MIR_SNAP_H */