/* hpss.c — c11_hpss entry point (thin dispatcher; logic in hpst.c). */
#include <stdio.h>

int hpst_run(int argc, char **argv);

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: %s <wav16k-mono> <out.json> [--dump-env env.txt] [--dump-harm harm.bin]\n"
                        "       %s --selftest-median\n", argv[0], argv[0]);
        return 1;
    }
    return hpst_run(argc, argv);
}