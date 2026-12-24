/* c11_tsm.c — C11 TSM entry point (thin dispatcher; logic in tsm_run.c:
 * driver + tsm_pv/tsm_ola/tsm_tsm/tsm_m7 DSP, reusing mir_fft/mir_hann_*/
/* and mir_wav from the shared core). */
#include <stdio.h>

int tsm_run(int argc, char **argv);

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: %s <m7|ola|hp|pv> --in IN.wav --out OUT.wav --alpha A [opts]\n", argv[0]);
        return 2;
    }
    return tsm_run(argc, argv);
}