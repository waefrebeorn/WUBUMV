/* test_setenv_shim.c — TEST-ONLY setenv shim (mingw lacks setenv).
 * Implemented via putenv so the driver's --threads sets OMP_NUM_THREADS the
 * same way for mono and split (parity). */
#include <stdio.h>
#include <stdlib.h>

int setenv(const char *name, const char *value, int overwrite) {
    (void)overwrite;
    char buf[512];
    snprintf(buf, sizeof buf, "%s=%s", name, value);
    return putenv(buf);
}