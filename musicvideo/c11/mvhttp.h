/* mvhttp.h — HTTPS in C11 via WinHTTP. No curl, no shell, no subprocess.
 *
 * popen() from this standalone winlibs toolchain cannot spawn anything
 * ("Access is denied." even for `cmd /c curl`), so the pipeline talks HTTP
 * through the OS API instead of shelling out.
 */
#ifndef MVHTTP_H
#define MVHTTP_H

#include <stddef.h>

/* One request. `headers` is \r\n separated ("A: b\r\nC: d"). Body may be NULL.
 * On success returns 0 and fills *out (malloc'd, NUL-terminated) and *status. */
int mv_http(const char *url, const char *method, const char *headers,
            const char *body, size_t body_len, char **out, size_t *out_len, int *status);

/* Convenience: download a URL straight to a file. */
int mv_download(const char *url, const char *path);

/* multipart/form-data with a single file field, returns malloc'd body + length */
char *mv_multipart(const char *field, const char *filename, const char *file_data,
                   size_t file_len, const char *boundary, size_t *out_len);

/* Read a whole file. */
char *mv_read_file(const char *path, size_t *len);

#endif
