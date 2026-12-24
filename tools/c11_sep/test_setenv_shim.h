/* test_setenv_shim.h — mingw has no setenv; provide the POSIX prototype so
 * the driver's --threads handling compiles and links identically for mono and
 * split. The definition lives in test_setenv_shim.c (via putenv). */
#ifndef TEST_SETENV_SHIM_H
#define TEST_SETENV_SHIM_H
int setenv(const char *name, const char *value, int overwrite);
#endif