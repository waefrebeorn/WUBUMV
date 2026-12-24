/* mvspawn.h — run an external process and capture its stdout to a file.
 *
 * popen() is unavailable in this toolchain (every command returns "Access is
 * denied."), so this is CreateProcessW with an inheritable stdout handle. It is
 * used ONLY for TLS transport that the site accepts; no pipeline logic leaves C11.
 */
#ifndef MVSPAWN_H
#define MVSPAWN_H

/* Run `cmdline` (full command line, no quoting help), capture stdout into
 * `out_path`. Returns the child's exit code, or -1 on spawn failure. */
int mv_run_capture(const char *cmdline, const char *out_path);

#endif
