/* c11_superflux.c — C11 SuperFlux entry point (thin dispatcher; logic in
 * superflux_main.c + superflux_stft/mel/flux/odf/util modules, reusing the
 * shared mir_fft/mir_hann_periodic/mir_wav). */
#include <stdio.h>

int superflux_run(int argc, char **argv);

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: c11_superflux <wav16k> <f0_track.txt> <harm.bin> <out_dir>\n");
        return 2;
    }
    return superflux_run(argc, argv);
}