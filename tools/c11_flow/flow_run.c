/* flow_run.c — c11_flow run driver (C11): CLI parse, read frames via flow_img,
 * compute via flow_farneback, stats/write output. Opaque img_t handles. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#include "flow_img.h"
#include "flow_farneback.h"
#include "flow_run.h"

static void usage(void)
{
    fprintf(stderr,
            "usage: c11_flow flow|mag f1.raw f2.raw W H [out.flow]\n"
            "       [--levels N] [--winsize N] [--iterations N]\n"
            "       [--poly-n N] [--poly-sigma S]\n"
            "  f1/f2: raw uint8 gray frames, W*H bytes each.\n"
            "  flow: writes W*H*2 float32 (u,v) to out.flow, prints stats.\n"
            "  mag:  prints only the mean flow magnitude.\n"
            "  --levels N: pyramid levels above the base (default 3),\n"
            "    cropped while the level stays >= 32 px, like cv2.\n");
    exit(2);
}

int flow_run(int argc, char **argv)
{
    if (argc < 6) usage();
    int is_mag = 0;
    if (strcmp(argv[1], "mag") == 0) is_mag = 1;
    else if (strcmp(argv[1], "flow") != 0) usage();

    const char *f1path = argv[2];
    const char *f2path = argv[3];
    int W = atoi(argv[4]);
    int H = atoi(argv[5]);
    const char *outpath = is_mag ? NULL : (argc > 6 ? argv[6] : NULL);
    if (!is_mag && !outpath) usage();

    params_t par = {.levels = 3, .winsize = 15, .iterations = 3,
                    .poly_n = 5, .poly_sigma = 1.1};
    int ai = is_mag ? 6 : 7;
    for (int i = ai; i < argc; ++i) {
        if (strcmp(argv[i], "--levels") == 0 && i + 1 < argc) par.levels = atoi(argv[++i]);
        else if (strcmp(argv[i], "--winsize") == 0 && i + 1 < argc) par.winsize = atoi(argv[++i]);
        else if (strcmp(argv[i], "--iterations") == 0 && i + 1 < argc) par.iterations = atoi(argv[++i]);
        else if (strcmp(argv[i], "--poly-n") == 0 && i + 1 < argc) par.poly_n = atoi(argv[++i]);
        else if (strcmp(argv[i], "--poly-sigma") == 0 && i + 1 < argc) par.poly_sigma = atof(argv[++i]);
        else { fprintf(stderr, "c11_flow: unknown arg %s\n", argv[i]); usage(); }
    }
    if (W < 8 || H < 8 || par.levels < 0 || par.winsize < 3 ||
        (par.winsize % 2) == 0 || par.poly_n < 1) {
        fprintf(stderr, "c11_flow: bad dims/params\n");
        return 2;
    }

    img_t *f1 = read_raw(f1path, W, H);
    img_t *f2 = read_raw(f2path, W, H);
    float *flow = (float *)malloc((size_t)W * (size_t)H * 2 * sizeof(float));
    if (!flow) {
        fprintf(stderr, "c11_flow: out of memory\n");
        return 1;
    }
    farneback(f1, f2, &par, flow);

    double sum_mag = 0.0, sum_u = 0.0, sum_v = 0.0;
    for (int i = 0; i < W * H; ++i) {
        double u = (double)flow[i * 2 + 0];
        double v = (double)flow[i * 2 + 1];
        sum_mag += sqrt(u * u + v * v);
        sum_u += u;
        sum_v += v;
    }
    double n = (double)(W * H);
    if (is_mag) {
        printf("mean_mag=%.6f\n", sum_mag / n);
    } else {
        FILE *fp = fopen(outpath, "wb");
        if (!fp) {
            fprintf(stderr, "c11_flow: cannot open %s\n", outpath);
            return 1;
        }
        if (fwrite(flow, sizeof(float), (size_t)W * (size_t)H * 2, fp) !=
            (size_t)W * (size_t)H * 2) {
            fprintf(stderr, "c11_flow: short write %s\n", outpath);
            return 1;
        }
        fclose(fp);
        printf("mean_mag=%.6f mean_u=%.6f mean_v=%.6f\n", sum_mag / n,
               sum_u / n, sum_v / n);
    }
    free(flow);
    img_free(f1);
    img_free(f2);
    return 0;
}