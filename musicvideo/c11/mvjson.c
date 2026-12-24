/* mvjson.c — recursive-descent JSON reader. C11, no dependencies. */
#include "mvjson.h"

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { const char *p; } cur_t;

static jval *val(cur_t *c);

static void ws(cur_t *c) {
    while (*c->p && (unsigned char)*c->p <= ' ') c->p++;
}

static jval *mk(jtype t) {
    jval *v = (jval *)calloc(1, sizeof *v);
    if (!v) { fprintf(stderr, "mvjson: out of memory\n"); exit(2); }
    v->t = t;
    return v;
}

static char *rd_str(cur_t *c) {
    if (*c->p != '"') return NULL;
    c->p++;
    size_t cap = 32, n = 0;
    char *s = (char *)malloc(cap);
    if (!s) exit(2);
    while (*c->p && *c->p != '"') {
        char ch = *c->p++;
        if (ch == '\\' && *c->p) {
            char e = *c->p++;
            switch (e) {
                case 'n': ch = '\n'; break;
                case 't': ch = '\t'; break;
                case 'r': ch = '\r'; break;
                case 'b': ch = '\b'; break;
                case 'f': ch = '\f'; break;
                case 'u': {
                    /* keep the pipeline ASCII: rewrite \uXXXX as '?' */
                    for (int i = 0; i < 4 && isxdigit((unsigned char)*c->p); i++) c->p++;
                    ch = '?';
                    break;
                }
                default: ch = e; break;
            }
        }
        if (n + 2 > cap) { cap *= 2; s = (char *)realloc(s, cap); if (!s) exit(2); }
        s[n++] = ch;
    }
    if (*c->p == '"') c->p++;
    s[n] = '\0';
    return s;
}

static jval *rd_num(cur_t *c) {
    char *end = NULL;
    double d = strtod(c->p, &end);
    if (end == c->p) return NULL;
    c->p = end;
    jval *v = mk(JNUM);
    v->num = d;
    return v;
}

static jval *rd_arr(cur_t *c) {
    c->p++; /* [ */
    jval *v = mk(JARR);
    ws(c);
    if (*c->p == ']') { c->p++; return v; }
    for (;;) {
        jval *e = val(c);
        if (!e) return v;
        v->items = (jval **)realloc(v->items, (v->n + 1) * sizeof *v->items);
        v->items[v->n++] = e;
        ws(c);
        if (*c->p == ',') { c->p++; ws(c); continue; }
        if (*c->p == ']') { c->p++; break; }
        break;
    }
    return v;
}

static jval *rd_obj(cur_t *c) {
    c->p++; /* { */
    jval *v = mk(JOBJ);
    ws(c);
    if (*c->p == '}') { c->p++; return v; }
    for (;;) {
        ws(c);
        char *k = rd_str(c);
        if (!k) break;
        ws(c);
        if (*c->p == ':') c->p++;
        ws(c);
        jval *e = val(c);
        v->items = (jval **)realloc(v->items, (v->n + 1) * sizeof *v->items);
        v->keys = (char **)realloc(v->keys, (v->n + 1) * sizeof *v->keys);
        v->items[v->n] = e;
        v->keys[v->n] = k;
        v->n++;
        ws(c);
        if (*c->p == ',') { c->p++; continue; }
        if (*c->p == '}') { c->p++; break; }
        break;
    }
    return v;
}

static jval *val(cur_t *c) {
    ws(c);
    switch (*c->p) {
        case '{': return rd_obj(c);
        case '[': return rd_arr(c);
        case '"': { jval *v = mk(JSTR); v->str = rd_str(c); return v; }
        case 't': if (!strncmp(c->p, "true", 4))  { c->p += 4; jval *v = mk(JBOOL); v->b = 1; return v; } break;
        case 'f': if (!strncmp(c->p, "false", 5)) { c->p += 5; jval *v = mk(JBOOL); v->b = 0; return v; } break;
        case 'n': if (!strncmp(c->p, "null", 4))  { c->p += 4; return mk(JNULL); } break;
        default: return rd_num(c);
    }
    return NULL;
}

jval *json_parse(const char *text) {
    cur_t c = { text };
    return val(&c);
}

jval *json_get(const jval *o, const char *key) {
    if (!o || o->t != JOBJ) return NULL;
    for (size_t i = 0; i < o->n; i++)
        if (!strcmp(o->keys[i], key)) return o->items[i];
    return NULL;
}

jval *json_at(const jval *a, size_t i) {
    if (!a || (a->t != JARR && a->t != JOBJ) || i >= a->n) return NULL;
    return a->items[i];
}

size_t json_len(const jval *v) { return v ? v->n : 0; }

const char *json_str(const jval *v) {
    return (v && v->t == JSTR && v->str) ? v->str : "";
}

double json_num(const jval *v) { return v ? v->num : 0.0; }

void json_free(jval *v) {
    if (!v) return;
    for (size_t i = 0; i < v->n; i++) { json_free(v->items[i]); if (v->keys) free(v->keys[i]); }
    free(v->items);
    free(v->keys);
    free(v->str);
    free(v);
}
