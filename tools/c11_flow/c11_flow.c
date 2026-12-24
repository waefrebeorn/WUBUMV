/* c11_flow.c — C11 Farneback flow entry point (thin dispatcher; logic in
 * flow_run.c + flow_img/flow_filter/flow_poly/flow_farneback modules). */
#include <stdio.h>

int flow_run(int argc, char **argv);

int main(int argc, char **argv)
{
    if (argc < 2) {
        fprintf(stderr, "usage: c11_flow flow|mag f1.raw f2.raw W H [out.flow] [opts]\n");
        return 2;
    }
    return flow_run(argc, argv);
}