/* tsm_util.c — c11_tsm helpers: die, py_round, now_s, CLI parse/usage (C11). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
#include <math.h>
#include <time.h>

#include "tsm_util.h"

void tsm_die(const char *fmt, ...)
{
    va_list ap;
    va_start(ap, fmt);
    fprintf(stderr, "c11_tsm: ");
    vfprintf(stderr, fmt, ap);
    fprintf(stderr, "\n");
    va_end(ap);
    exit(1);
}

double py_round(double x)
{
    double f = floor(x), d = x - f;
    if (d < 0.5) return f;
    if (d > 0.5) return f + 1.0;
    return (fmod(f, 2.0) == 0.0) ? f : f + 1.0;
}
long py_round_l(double x) { return (long)py_round(x); }

double now_s(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec / 1e9;
}

const char *opt_val(int argc, char **argv, const char *key)
{
    size_t kl = strlen(key);
    for (int i = 1; i < argc; i++) {
        if (strncmp(argv[i], key, kl) == 0 && argv[i][kl] == '=') return argv[i] + kl + 1;
        if (strcmp(argv[i], key) == 0 && i + 1 < argc) return argv[i + 1];
    }
    return NULL;
}

int opt_flag(int argc, char **argv, const char *key)
{
    for (int i = 1; i < argc; i++) if (strcmp(argv[i], key) == 0) return 1;
    return 0;
}

int parse_list(const char *s, double *out, int cap)
{
    if (!s) return 0;
    char *copy = strdup(s);
    if (!copy) tsm_die("oom");
    int n = 0;
    char *save = NULL;
    for (char *tok = strtok_r(copy, ",", &save); tok && n < cap; tok = strtok_r(NULL, ",", &save))
        out[n++] = strtod(tok, NULL);
    free(copy);
    return n;
}

int parse_words(const char *s, char ***out)
{
    if (!s) { *out = NULL; return 0; }
    char *copy = strdup(s);
    if (!copy) tsm_die("oom");
    int cap = 64, n = 0;
    char **w = malloc((size_t)cap * sizeof(char *));
    if (!w) tsm_die("oom");
    char *save = NULL;
    for (char *tok = strtok_r(copy, ",", &save); tok; tok = strtok_r(NULL, ",", &save)) {
        if (n >= cap) { cap *= 2; w = realloc(w, (size_t)cap * sizeof(char *)); if (!w) tsm_die("oom"); }
        w[n++] = strdup(tok);
    }
    free(copy);
    *out = w;
    return n;
}

void usage(void)
{
    fprintf(stderr,
        "usage:\n"
        "  c11_tsm m7  --in IN.wav --out OUT.wav --hits H0,H1,... --song S0,S1,...\n"
        "              --alpha A [--words W0,W1,...] [--guard 0.5] [--opguard 0.7]\n"
        "              [--no-guard] [--json report.json] [--take NAME]\n"
        "  c11_tsm ola --in IN.wav --out OUT.wav --alpha A\n"
        "  c11_tsm hp  --in IN.wav --out OUT.wav --alpha A\n"
        "  c11_tsm pv  --in IN.wav --out OUT.wav --alpha A\n");
    exit(2);
}