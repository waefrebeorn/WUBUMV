/* json_parse.c — c11_mir JSON parser (recursive descent) (C11).
 * parse_string/number/array/object/value/json_parse/json_parse_file/
 * json_pointer_get + the parser context/helpers. Verbatim logic from the
 * monolithic json.c; uses the shared alloc/oom helpers (json_internal.h). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>
#include <math.h>
#include <ctype.h>
#include <stdarg.h>

#include "json.h"
#include "json_internal.h"

typedef struct {
    const char *pos;
    const char *end;
    const char *start;
    char *err;
} parse_ctx;

static void set_error(parse_ctx *ctx, const char *fmt, ...) {
    if (ctx->err) return;
    char buf[256];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(buf, sizeof(buf), fmt, ap);
    va_end(ap);
    ctx->err = xstrdup(buf);
}

static void skip_ws(parse_ctx *ctx) {
    while (ctx->pos < ctx->end && (unsigned char)*ctx->pos <= ' ') ctx->pos++;
}

static bool match(parse_ctx *ctx, char c) {
    skip_ws(ctx);
    if (ctx->pos < ctx->end && *ctx->pos == c) { ctx->pos++; return true; }
    return false;
}

static json_t *parse_value(parse_ctx *ctx);

static json_t *parse_string(parse_ctx *ctx) {
    if (!match(ctx, '"')) { set_error(ctx, "Expected '\\\"'"); return NULL; }
    size_t cap = 64, len = 0;
    char *buf = (char *)xmalloc(cap);
    if (!buf) return NULL;

    while (ctx->pos < ctx->end && *ctx->pos != '"') {
        if (len >= cap - 1) {
            cap *= 2;
            char *nb = (char *)xrealloc(buf, cap);
            if (!nb) { free(buf); return NULL; }
            buf = nb;
        }
        if (*ctx->pos == '\\') {
            ctx->pos++;
            if (ctx->pos >= ctx->end) { free(buf); set_error(ctx, "Unexpected end in escape"); return NULL; }
            switch (*ctx->pos) {
                case '"':  buf[len++] = '"';  break;
                case '\\': buf[len++] = '\\'; break;
                case '/':  buf[len++] = '/';  break;
                case 'b':  buf[len++] = '\b'; break;
                case 'f':  buf[len++] = '\f'; break;
                case 'n':  buf[len++] = '\n'; break;
                case 'r':  buf[len++] = '\r'; break;
                case 't':  buf[len++] = '\t'; break;
                case 'u': {
                    /* Basic 4-digit unicode — store as raw bytes */
                    if (ctx->pos + 4 >= ctx->end) {
                        free(buf); set_error(ctx, "Truncated \\uXXXX"); return NULL;
                    }
                    char tmp[5] = {ctx->pos[1], ctx->pos[2], ctx->pos[3], ctx->pos[4], 0};
                    long cp = strtol(tmp, NULL, 16);
                    ctx->pos += 4;
                    /* Handle surrogate pairs (U+D800-U+DBFF high + U+DC00-U+DFFF low) */
                    if (cp >= 0xD800 && cp <= 0xDBFF) {
                        if (ctx->pos + 7 <= ctx->end && ctx->pos[1] == '\\' && ctx->pos[2] == 'u') {
                            char lo_tmp[5] = {ctx->pos[3], ctx->pos[4], ctx->pos[5], ctx->pos[6], 0};
                            long lo = strtol(lo_tmp, NULL, 16);
                            if (lo >= 0xDC00 && lo <= 0xDFFF) {
                                cp = 0x10000 + (cp - 0xD800) * 0x400 + (lo - 0xDC00);
                                ctx->pos += 6;
                                goto encode_cp;
                            }
                        }
                        cp = 0xFFFD;
                    } else if (cp >= 0xDC00 && cp <= 0xDFFF) {
                        cp = 0xFFFD;
                    }
                  encode_cp:
                    if (cp < 128) buf[len++] = (char)cp;
                    else if (cp < 0x800) {
                        buf[len++] = (char)(0xC0 | (cp >> 6));
                        buf[len++] = (char)(0x80 | (cp & 0x3F));
                    } else if (cp < 0x10000) {
                        buf[len++] = (char)(0xE0 | (cp >> 12));
                        buf[len++] = (char)(0x80 | ((cp >> 6) & 0x3F));
                        buf[len++] = (char)(0x80 | (cp & 0x3F));
                    } else {
                        buf[len++] = (char)(0xF0 | (cp >> 18));
                        buf[len++] = (char)(0x80 | ((cp >> 12) & 0x3F));
                        buf[len++] = (char)(0x80 | ((cp >> 6) & 0x3F));
                        buf[len++] = (char)(0x80 | (cp & 0x3F));
                    }
                    break;
                }
                default: buf[len++] = *ctx->pos; break;
            }
        } else {
            buf[len++] = *ctx->pos;
        }
        ctx->pos++;
    }
    buf[len] = '\0';
    if (!match(ctx, '"')) { free(buf); set_error(ctx, "Unterminated string"); return NULL; }

    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) { free(buf); return NULL; }
    n->type = JSON_STRING;
    n->str_val = buf;
    return n;
}

static json_t *parse_number(parse_ctx *ctx) {
    const char *start = ctx->pos;
    if (*ctx->pos == '-') ctx->pos++;
    while (ctx->pos < ctx->end && isdigit((unsigned char)*ctx->pos)) ctx->pos++;
    if (ctx->pos < ctx->end && *ctx->pos == '.') {
        ctx->pos++;
        while (ctx->pos < ctx->end && isdigit((unsigned char)*ctx->pos)) ctx->pos++;
    }
    if (ctx->pos < ctx->end && (*ctx->pos == 'e' || *ctx->pos == 'E')) {
        ctx->pos++;
        if (ctx->pos < ctx->end && (*ctx->pos == '+' || *ctx->pos == '-')) ctx->pos++;
        while (ctx->pos < ctx->end && isdigit((unsigned char)*ctx->pos)) ctx->pos++;
    }

    size_t len = (size_t)(ctx->pos - start);
    char tmp[128];
    if (len >= sizeof(tmp)) { set_error(ctx, "Number too long"); return NULL; }
    memcpy(tmp, start, len);
    tmp[len] = '\0';

    json_t *n = (json_t *)xmalloc(sizeof(json_t));
    if (!n) return NULL;
    n->type = JSON_NUMBER;
    n->num_val = strtod(tmp, NULL);
    return n;
}

static json_t *parse_array(parse_ctx *ctx) {
    json_t *arr = (json_t *)xmalloc(sizeof(json_t));
    if (!arr) return NULL;
    arr->type = JSON_ARRAY;
    arr->c.items = NULL;
    arr->c.keys = NULL;
    arr->c.count = 0;

    if (match(ctx, ']')) return arr;

    do {
        json_t *val = parse_value(ctx);
        if (!val) { json_free(arr); return NULL; }
        json_append(arr, val);
    } while (match(ctx, ','));

    if (!match(ctx, ']')) {
        set_error(ctx, "Expected ']' or ',' in array");
        json_free(arr);
        return NULL;
    }
    return arr;
}

static json_t *parse_object(parse_ctx *ctx) {
    json_t *obj = (json_t *)xmalloc(sizeof(json_t));
    if (!obj) return NULL;
    obj->type = JSON_OBJECT;
    obj->c.items = NULL;
    obj->c.keys = NULL;
    obj->c.count = 0;

    if (match(ctx, '}')) return obj;

    do {
        json_t *key = parse_string(ctx);
        if (!key) { json_free(obj); return NULL; }
        if (!match(ctx, ':')) {
            json_free(key); json_free(obj);
            set_error(ctx, "Expected ':' after object key");
            return NULL;
        }
        json_t *val = parse_value(ctx);
        if (!val) { json_free(key); json_free(obj); return NULL; }

        json_set(obj, key->str_val, val);
        json_free(key);
    } while (match(ctx, ','));

    if (!match(ctx, '}')) {
        set_error(ctx, "Expected '}' or ',' in object");
        json_free(obj);
        return NULL;
    }
    return obj;
}

static json_t *parse_value(parse_ctx *ctx) {
    skip_ws(ctx);
    if (ctx->pos >= ctx->end) { set_error(ctx, "Unexpected end of input"); return NULL; }
    switch (*ctx->pos) {
        case '"': return parse_string(ctx);
        case '{': ctx->pos++; return parse_object(ctx);
        case '[': ctx->pos++; return parse_array(ctx);
        case 't': case 'f': {
            json_t *n = (json_t *)xmalloc(sizeof(json_t));
            if (!n) return NULL;
            n->type = JSON_BOOL;
            if (strncmp(ctx->pos, "true", 4) == 0) { n->bool_val = true; ctx->pos += 4; }
            else if (strncmp(ctx->pos, "false", 5) == 0) { n->bool_val = false; ctx->pos += 5; }
            else { free(n); set_error(ctx, "Expected 'true' or 'false'"); return NULL; }
            return n;
        }
        case 'n': {
            json_t *n = (json_t *)xmalloc(sizeof(json_t));
            if (!n) return NULL;
            n->type = JSON_NULL;
            if (strncmp(ctx->pos, "null", 4) != 0) { free(n); set_error(ctx, "Expected 'null'"); return NULL; }
            ctx->pos += 4;
            return n;
        }
        default:
            if (*ctx->pos == '-' || isdigit((unsigned char)*ctx->pos)) return parse_number(ctx);
            set_error(ctx, "Unexpected character '%c'", *ctx->pos);
            return NULL;
    }
}

json_t *json_parse(const char *input, char **error_msg) {
    oom_flag = false;
    if (!input) { if (error_msg) *error_msg = xstrdup("NULL input"); return NULL; }
    parse_ctx ctx;
    ctx.pos = input;
    ctx.end = input + strlen(input);
    ctx.start = input;
    ctx.err = NULL;

    json_t *result = parse_value(&ctx);
    skip_ws(&ctx);

    if (ctx.err || ctx.pos < ctx.end) {
        if (!result && !ctx.err) set_error(&ctx, "Parse failed");
        if (result) { json_free(result); result = NULL; }
    }

    if (error_msg && ctx.err) *error_msg = ctx.err;
    else free(ctx.err);
    return result;
}

json_t *json_parse_file(const char *path, char **error_msg) {
    oom_flag = false;
    if (!path) { if (error_msg) *error_msg = xstrdup("NULL path"); return NULL; }
    FILE *f = fopen(path, "rb");
    if (!f) { if (error_msg) *error_msg = xstrdup("Cannot open file"); return NULL; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    if (sz < 0) { fclose(f); if (error_msg) *error_msg = xstrdup("Cannot stat file"); return NULL; }
    char *buf = (char *)xmalloc((size_t)sz + 1);
    if (!buf) { fclose(f); return NULL; }
    size_t n = fread(buf, 1, (size_t)sz, f);
    fclose(f);
    buf[n] = '\0';

    json_t *result = json_parse(buf, error_msg);
    free(buf);
    return result;
}

/* JSON Pointer (RFC 6901) */
static const char *unescape_token(const char *start, size_t len,
                                  char *buf, size_t cap) {
    size_t j = 0;
    for (size_t i = 0; i < len && j < cap - 1; i++) {
        if (start[i] == '~' && i + 1 < len) {
            if (start[i + 1] == '0') { buf[j++] = '~'; i++; }
            else if (start[i + 1] == '1') { buf[j++] = '/'; i++; }
            else { buf[j++] = '~'; }
        } else {
            buf[j++] = start[i];
        }
    }
    buf[j] = '\0';
    return buf;
}

json_t *json_pointer_get(const json_t *root, const char *path) {
    if (!root || !path) return NULL;
    if (*path == '\0') return (json_t *)root;
    if (*path != '/') return NULL;

    const json_t *cur = root;
    const char *p = path + 1;

    while (*p && cur) {
        const char *end = p;
        while (*end && *end != '/') end++;
        size_t tok_len = (size_t)(end - p);

        if (cur->type == JSON_OBJECT) {
            char key[256];
            unescape_token(p, tok_len, key, sizeof(key));
            cur = json_obj_get(cur, key);
        } else if (cur->type == JSON_ARRAY) {
            char idx_buf[32];
            size_t cp = tok_len < sizeof(idx_buf) - 1 ? tok_len : sizeof(idx_buf) - 1;
            memcpy(idx_buf, p, cp);
            idx_buf[cp] = '\0';
            char *endp = NULL;
            long idx = strtol(idx_buf, &endp, 10);
            if (endp == idx_buf || idx < 0 || (size_t)idx >= json_len(cur))
                return NULL;
            cur = json_get(cur, (size_t)idx);
        } else {
            return NULL;
        }

        p = end;
        if (*p == '/') p++;
    }

    return (json_t *)cur;
}