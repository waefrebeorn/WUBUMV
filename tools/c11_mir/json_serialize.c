/* json_serialize.c — c11_mir JSON serializer + string escaper (C11).
 * ser_ctx/ser_putc/ser_puts/ser_put_escaped/ser_node/json_serialize/
 * json_serialize_pretty/json_escape_string. Verbatim logic from the
 * monolithic json.c. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "json.h"
#include "json_internal.h"

typedef struct {
    char *buf;
    size_t cap;
    size_t len;
    bool oom;
} ser_ctx;

static void ser_putc(ser_ctx *s, char c) {
    if (s->oom) return;
    if (s->len + 1 >= s->cap) {
        s->cap = s->cap ? s->cap * 2 : 256;
        char *nb = (char *)realloc(s->buf, s->cap);
        if (!nb) { s->oom = true; return; }
        s->buf = nb;
    }
    s->buf[s->len++] = c;
}

static void ser_puts(ser_ctx *s, const char *str) {
    if (s->oom || !str) return;
    while (*str) ser_putc(s, *str++);
}

static void ser_put_escaped(ser_ctx *s, const char *str) {
    ser_putc(s, '"');
    while (*str) {
        unsigned char c = (unsigned char)*str;
        switch (c) {
            case '"':  ser_puts(s, "\\\""); break;
            case '\\': ser_puts(s, "\\\\"); break;
            case '\b': ser_puts(s, "\\b");  break;
            case '\f': ser_puts(s, "\\f");  break;
            case '\n': ser_puts(s, "\\n");  break;
            case '\r': ser_puts(s, "\\r");  break;
            case '\t': ser_puts(s, "\\t");  break;
            default:
                if (c < 32) { char esc[8]; snprintf(esc, sizeof(esc), "\\u%04x", c); ser_puts(s, esc); }
                else ser_putc(s, (char)c);
                break;
        }
        str++;
    }
    ser_putc(s, '"');
}

static void ser_node(ser_ctx *s, const json_t *n, int depth, int indent) {
    if (!n) { ser_puts(s, "null"); return; }
    switch (n->type) {
        case JSON_NULL:  ser_puts(s, "null"); break;
        case JSON_BOOL:  ser_puts(s, n->bool_val ? "true" : "false"); break;
        case JSON_NUMBER: {
            char tmp[64];
            if (n->num_val == (double)(long long)n->num_val)
                snprintf(tmp, sizeof(tmp), "%.0f", n->num_val);
            else
                snprintf(tmp, sizeof(tmp), "%.17g", n->num_val);
            ser_puts(s, tmp);
            break;
        }
        case JSON_STRING: ser_put_escaped(s, n->str_val); break;
        case JSON_ARRAY: {
            ser_putc(s, '[');
            int new_indent = indent > 0 ? depth + 1 : 0;
            for (size_t i = 0; i < n->c.count; i++) {
                if (i > 0) ser_putc(s, ',');
                if (indent > 0) { ser_putc(s, '\n'); for (int j = 0; j < new_indent * indent; j++) ser_putc(s, ' '); }
                ser_node(s, n->c.items[i], depth + 1, indent);
            }
            if (indent > 0 && n->c.count > 0) { ser_putc(s, '\n'); for (int j = 0; j < depth * indent; j++) ser_putc(s, ' '); }
            ser_putc(s, ']');
            break;
        }
        case JSON_OBJECT: {
            ser_putc(s, '{');
            int new_indent = indent > 0 ? depth + 1 : 0;
            for (size_t i = 0; i < n->c.count; i++) {
                if (i > 0) ser_putc(s, ',');
                if (indent > 0) { ser_putc(s, '\n'); for (int j = 0; j < new_indent * indent; j++) ser_putc(s, ' '); }
                ser_put_escaped(s, n->c.keys[i]);
                ser_puts(s, indent > 0 ? ": " : ":");
                ser_node(s, n->c.items[i], depth + 1, indent);
            }
            if (indent > 0 && n->c.count > 0) { ser_putc(s, '\n'); for (int j = 0; j < depth * indent; j++) ser_putc(s, ' '); }
            ser_putc(s, '}');
            break;
        }
    }
}

char *json_serialize(const json_t *node) {
    ser_ctx s = {NULL, 0, 0, false};
    ser_node(&s, node, 0, 0);
    ser_putc(&s, '\0');
    if (s.oom) { free(s.buf); set_oom(); return xstrdup("null"); }
    return s.buf ? s.buf : xstrdup("null");
}

char *json_serialize_pretty(const json_t *node, int indent) {
    ser_ctx s = {NULL, 0, 0, false};
    ser_node(&s, node, 0, indent > 0 ? indent : 2);
    ser_putc(&s, '\0');
    if (s.oom) { free(s.buf); set_oom(); return xstrdup("null"); }
    return s.buf ? s.buf : xstrdup("null");
}

/* Public string escaping (shared by all ports) */
char *json_escape_string(const char *s)
{
    if (!s) s = "";
    size_t need = 2;
    for (const char *p = s; *p; p++) {
        unsigned char c = (unsigned char)*p;
        if (c == '"' || c == '\\') need += 2;
        else if (c == '\n') need += 2;
        else if (c == '\r') need += 2;
        else if (c == '\t') need += 2;
        else if (c < 0x20) need += 6;
        else need += 1;
    }
    char *out = (char *)malloc(need + 1);
    if (!out) return NULL;
    char *q = out;
    *q++ = '"';
    for (const char *p = s; *p; p++) {
        unsigned char c = (unsigned char)*p;
        if (c == '"')        { *q++ = '\\'; *q++ = '"'; }
        else if (c == '\\')  { *q++ = '\\'; *q++ = '\\'; }
        else if (c == '\n')  { *q++ = '\\'; *q++ = 'n'; }
        else if (c == '\r')  { *q++ = '\\'; *q++ = 'r'; }
        else if (c == '\t')  { *q++ = '\\'; *q++ = 't'; }
        else if (c < 0x20)   { q += snprintf(q, 7, "\\u%04x", c); }
        else *q++ = (char)c;
    }
    *q++ = '"';
    *q = '\0';
    return out;
}