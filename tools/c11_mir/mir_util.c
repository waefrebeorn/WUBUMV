/* mir_util.c — shared tiny helpers (C11). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mir_util.h"

void mir_die(const char *msg) { fprintf(stderr, "c11_mir: %s\n", msg); exit(1); }

int mir_cmp_double(const void *a, const void *b)
{
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}

double mir_median_of(const double *v, size_t n)
{
    double *c = malloc(n * sizeof(double));
    if (!c) mir_die("oom");
    memcpy(c, v, n * sizeof(double));
    qsort(c, n, sizeof(double), mir_cmp_double);
    double med = (n % 2) ? c[n / 2] : 0.5 * (c[n / 2 - 1] + c[n / 2]);
    free(c);
    return med;
}