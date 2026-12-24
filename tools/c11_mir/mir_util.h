/* mir_util.h — shared tiny helpers for the c11_mir modules (C11). */
#ifndef MIR_UTIL_H
#define MIR_UTIL_H

#include <stddef.h>

/* Abort the process with the canonical "c11_mir: <msg>" stderr line + exit(1). */
void mir_die(const char *msg);

/* qsort comparator for doubles (ascending). */
int mir_cmp_double(const void *a, const void *b);

/* Median of a double array (copies internally, does not modify v). */
double mir_median_of(const double *v, size_t n);

#endif /* MIR_UTIL_H */