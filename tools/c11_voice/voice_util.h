/* voice_util.h — c11_voice tiny helpers (variadic die, wall clock) (C11). */
#ifndef VOICE_UTIL_H
#define VOICE_UTIL_H

void voice_die(const char *fmt, ...);
double voice_wall_now(void);

#endif /* VOICE_UTIL_H */