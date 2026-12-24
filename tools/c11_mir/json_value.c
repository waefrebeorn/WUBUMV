/* json_value.c — c11_mir JSON value API + shared alloc/oom helpers (C11).
 * Constructors, array/object ops, accessors, copy, free, and the graceful
 * OOM helpers (xmalloc/xrealloc/xstrdup/set_oom/oom_flag/json_oom_occurred)
 * shared by the parse/serialize/validate submodules. Verbatim logic from
 * the monolithic json.c. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

#include "json.h"
#include "json_internal.h"

bool oom_flag = false;

bool json_oom_occurred(void) { return oom_flag; }

void set_oom(void) { oom_flag = true; }

void *xmalloc(size_t sz) {
    if (oom_flag) return NULL;
    void *p = malloc(sz ? sz : 1);
    if (!p) { set_oom(); return NULL; }
    return p;
}

void *xrealloc(void *p, size_t sz) {
    if (oom_flag) return NULL;
    void *r = realloc(p, sz ? sz : 1);
    if (!r) { set_oom(); return NULL; }
    return r;
}

char *xstrdup(const char *s) {
    if (!s || oom_flag) return NULL;
    size_t n = strlen(s);
    char *d = (char *)xmalloc(n + 1);
    if (!d) return NULL;
    memcpy(d, s, n + 1);
    return d;
}

json_t *json_null(void) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_NULL;
    return n;
}

json_t *json_bool(bool val) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_BOOL;
    n->bool_val = val;
    return n;
}

json_t *json_number(double val) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_NUMBER;
    n->num_val = val;
    return n;
}

json_t *json_string(const char *val) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_STRING;
    n->str_val = xstrdup(val);
    return n;
}

json_t *json_array(void) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_ARRAY;
    n->c.items = NULL;
    n->c.keys = NULL;
    n->c.count = 0;
    return n;
}

json_t *json_object(void) {
    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_OBJECT;
    n->c.items = NULL;
    n->c.keys = NULL;
    n->c.count = 0;
    return n;
}

void json_append(json_t *arr, json_t *item) {
    if (!arr || !item || arr->type != JSON_ARRAY || oom_flag) return;
    size_t i = arr->c.count;
    json_t **ni = (json_t **)xrealloc(arr->c.items, (i + 1) * sizeof(json_t *));
    if (!ni) return;
    arr->c.items = ni;
    arr->c.items[i] = item;
    arr->c.count = i + 1;
}

json_t *json_get(const json_t *arr, size_t index) {
    if (!arr || arr->type != JSON_ARRAY || index >= arr->c.count) return NULL;
    return arr->c.items[index];
}

size_t json_len(const json_t *arr) {
    if (!arr || arr->type != JSON_ARRAY) return 0;
    return arr->c.count;
}

void json_set(json_t *obj, const char *key, json_t *val) {
    if (!obj || !key || !val || obj->type != JSON_OBJECT || oom_flag) return;
    for (size_t i = 0; i < obj->c.count; i++) {
        if (strcmp(obj->c.keys[i], key) == 0) {
            json_free(obj->c.items[i]);
            obj->c.items[i] = val;
            return;
        }
    }
    size_t i = obj->c.count;
    char **nk = (char **)xrealloc(obj->c.keys, (i + 1) * sizeof(char *));
    json_t **ni = (json_t **)xrealloc(obj->c.items, (i + 1) * sizeof(json_t *));
    if (!nk || !ni) return;
    obj->c.keys = nk;
    obj->c.items = ni;
    obj->c.keys[i] = xstrdup(key);
    obj->c.items[i] = val;
    obj->c.count = i + 1;
}

bool json_obj_del(json_t *obj, const char *key) {
    if (!obj || !key || obj->type != JSON_OBJECT) return false;
    for (size_t i = 0; i < obj->c.count; i++) {
        if (obj->c.keys[i] && strcmp(obj->c.keys[i], key) == 0) {
            free(obj->c.keys[i]);
            json_free(obj->c.items[i]);
            for (size_t j = i; j + 1 < obj->c.count; j++) {
                obj->c.keys[j] = obj->c.keys[j + 1];
                obj->c.items[j] = obj->c.items[j + 1];
            }
            obj->c.count--;
            return true;
        }
    }
    return false;
}

json_t *json_obj_get(const json_t *obj, const char *key) {
    if (!obj || !key || obj->type != JSON_OBJECT) return NULL;
    for (size_t i = 0; i < obj->c.count; i++)
        if (strcmp(obj->c.keys[i], key) == 0)
            return obj->c.items[i];
    return NULL;
}

const char *json_get_str(const json_t *obj, const char *key, const char *def) {
    json_t *v = json_obj_get(obj, key);
    if (!v || v->type != JSON_STRING) return def;
    return v->str_val;
}

double json_get_num(const json_t *obj, const char *key, double def) {
    json_t *v = json_obj_get(obj, key);
    if (!v) return def;
    if (v->type == JSON_NUMBER) return v->num_val;
    /* Coerce string to number (LLM often returns "42" instead of 42) */
    if (v->type == JSON_STRING && v->str_val) {
        char *end = NULL;
        double val = strtod(v->str_val, &end);
        if (end != v->str_val && *end == '\0')
            return val;
    }
    return def;
}

bool json_get_bool(const json_t *obj, const char *key, bool def) {
    json_t *v = json_obj_get(obj, key);
    if (!v) return def;
    if (v->type == JSON_BOOL) return v->bool_val;
    /* Coerce string "true"/"false" to bool (LLM often returns string literals) */
    if (v->type == JSON_STRING && v->str_val) {
        if (strcasecmp(v->str_val, "true") == 0) return true;
        if (strcasecmp(v->str_val, "false") == 0) return false;
    }
    return def;
}

json_t *json_copy(const json_t *node) {
    if (!node) return NULL;
    switch (node->type) {
        case JSON_NULL:  return json_null();
        case JSON_BOOL:  return json_bool(node->bool_val);
        case JSON_NUMBER: return json_number(node->num_val);
        case JSON_STRING: return json_string(node->str_val);
        case JSON_ARRAY: {
            json_t *c = json_array();
            if (!c) return NULL;
            for (size_t i = 0; i < node->c.count; i++)
                json_append(c, json_copy(node->c.items[i]));
            return c;
        }
        case JSON_OBJECT: {
            json_t *c = json_object();
            if (!c) return NULL;
            for (size_t i = 0; i < node->c.count; i++)
                json_set(c, node->c.keys[i], json_copy(node->c.items[i]));
            return c;
        }
        default: return json_null();
    }
}

void json_free(json_t *node) {
    if (!node) return;
    switch (node->type) {
        case JSON_STRING: free(node->str_val); break;
        case JSON_ARRAY:
            for (size_t i = 0; i < node->c.count; i++) json_free(node->c.items[i]);
            free(node->c.items);
            break;
        case JSON_OBJECT:
            for (size_t i = 0; i < node->c.count; i++) {
                free(node->c.keys[i]);
                json_free(node->c.items[i]);
            }
            free(node->c.keys);
            free(node->c.items);
            break;
        default: break;
    }
    free(node);
}