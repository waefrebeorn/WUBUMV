/* mir_json.h — JSON array/binary output helpers (C11). */
#ifndef MIR_JSON_H
#define MIR_JSON_H

#include <stddef.h>
#include <stdio.h>

/* Write a double array as "[a, b, c]" (%.6g). */
void mir_write_double_array(FILE *o, const double *v, size_t n);

/* Write a row-major 2D array as rows of arrays. */
void mir_json_2d(FILE *o, const double *v, int rows, size_t nframes);

/* Write raw doubles to a binary dump file. */
void mir_write_bin(const char *path, const double *v, size_t n);

#endif /* MIR_JSON_H */