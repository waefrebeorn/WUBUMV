/* voice_util.c — c11_voice tiny helpers (variadic die, wall clock) (C11). */
#include <stdio.h>
#include <stdarg.h>
#include <stdlib.h>
#include <time.h>

#include "voice_util.h"

void voice_die(const char *fmt, ...)
{
    va_list ap;
    va_start(ap, fmt);
    fprintf(stderr, "c11_voice: ");
    vfprintf(stderr, fmt, ap);
    fprintf(stderr, "\n");
    va_end(ap);
    exit(1);
}

double voice_wall_now(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec / 1e9;
}