/* json_internal.h — c11_mir JSON library: shared internal alloc/oom helpers
 * (C11). Implemented in json_value.c; declared here for the parse/serialize/
 * validate submodules. Not part of the public API. */
#ifndef JSON_INTERNAL_H
#define JSON_INTERNAL_H

#include <stddef.h>
#include <stdbool.h>
#include "json.h"

extern bool oom_flag;

void *xmalloc(size_t sz);
void *xrealloc(void *p, size_t sz);
char *xstrdup(const char *s);
void set_oom(void);
bool json_oom_occurred(void);

#endif /* JSON_INTERNAL_H */