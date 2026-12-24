/* mvjson.h — the smallest JSON reader that does this job, C11, no deps.
 *
 * Only what the pipeline needs: objects, arrays, strings, numbers, bool, null.
 * Allocates from malloc and never frees (CLI lifetime).
 */
#ifndef MVJSON_H
#define MVJSON_H

#include <stddef.h>

typedef enum { JNULL, JBOOL, JNUM, JSTR, JARR, JOBJ } jtype;

typedef struct jval {
    jtype t;
    double num;
    int b;
    char *str;          /* JSTR, NUL-terminated */
    struct jval **items;/* JARR / JOBJ values */
    char **keys;        /* JOBJ keys */
    size_t n;
} jval;

jval *json_parse(const char *text);
jval *json_get(const jval *o, const char *key);
jval *json_at(const jval *a, size_t i);
size_t json_len(const jval *v);
const char *json_str(const jval *v);
double json_num(const jval *v);
void json_free(jval *v);

#endif
