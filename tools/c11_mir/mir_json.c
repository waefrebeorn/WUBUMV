/* mir_json.c — JSON array/binary output helpers (C11). */
#include <stdio.h>
#include <stdlib.h>

#include "mir_util.h"
#include "mir_json.h"

void mir_write_double_array(FILE *o, const double *v, size_t n)
{
    fputc('[', o);
    for (size_t i = 0; i < n; i++) fprintf(o, "%s%.6g", i ? ", " : "", v[i]);
    fputc(']', o);
}

void mir_json_2d(FILE *o, const double *v, int rows, size_t nframes)
{
    fputc('[', o);
    for (int r = 0; r < rows; r++) {
        if (r) fputs(", ", o);
        mir_write_double_array(o, v + (size_t)r * nframes, nframes);
    }
    fputc(']', o);
}

void mir_write_bin(const char *path, const double *v, size_t n)
{
    FILE *f = fopen(path, "wb");
    if (!f) mir_die("cannot write binary dump");
    if (n && fwrite(v, sizeof(double), n, f) != n) mir_die("short binary write");
    fclose(f);
}