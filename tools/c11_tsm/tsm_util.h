/* tsm_util.h — c11_tsm helpers: die, py_round, now_s, CLI parse/usage (C11). */
#ifndef TSM_UTIL_H
#define TSM_UTIL_H

void tsm_die(const char *fmt, ...);
double py_round(double x);
long py_round_l(double x);
double now_s(void);
const char *opt_val(int argc, char **argv, const char *key);
int opt_flag(int argc, char **argv, const char *key);
int parse_list(const char *s, double *out, int cap);
int parse_words(const char *s, char ***out);
void usage(void);

#endif /* TSM_UTIL_H */