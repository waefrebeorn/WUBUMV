/* superflux_util.h — c11_superflux util: die/usage/write_odf + wav read via mir_wav (C11). */
#ifndef SUPERFLUX_UTIL_H
#define SUPERFLUX_UTIL_H

#include <stddef.h>
#include "mir_wav.h"

void sf_die(const char *msg);
void sf_usage(const char *prog);
void sf_write_odf(const char *dir, const char *name, const double *v, size_t n);

/* Read a 16k wav via the shared mir_wav; aborts on failure. Returns MirWav*. */
MirWav *sf_read_wav(const char *path);

#endif /* SUPERFLUX_UTIL_H */