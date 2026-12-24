/* c11_voice.c — C11 voicing gate entry point (thin dispatcher; logic in
 * voice_run.c: pipeline + selftest). */
#include <stdio.h>

int voice_run(int argc, char **argv);

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: %s <wav> <curve.json> <bounds.json> "
                        "[--cpp-thr X] [--hnr-thr X] [--voicing-thr X] [--selftest]\n",
                argv[0]);
        return 1;
    }
    return voice_run(argc, argv);
}