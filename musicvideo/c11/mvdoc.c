/* mvdoc.c — corpus rule miner, C11.
 *
 * The repository is 2k+ markdown files. This walks a tree, pulls the lines that
 * state a rule (imperatives, prohibitions, measured numbers) and prints them with
 * their source, so doctrine can be extracted by machine instead of by memory.
 *
 *   mvdoc --scan <dir> [--filter <keyword>] [--limit N] [--out file]
 *   mvdoc --topics <file> --scan <dir>      one section per keyword
 */
#include <ctype.h>
#include <dirent.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

#define MAXLINE 8192

static int matches_ci(const char *hay, const char *needle) {
    if (!needle || !*needle) return 1;
    size_t nl = strlen(needle);
    for (const char *p = hay; *p; p++) {
        size_t i = 0;
        while (i < nl && p[i] && tolower((unsigned char)p[i]) == tolower((unsigned char)needle[i])) i++;
        if (i == nl) return 1;
    }
    return 0;
}

static int is_rule(const char *s) {
    static const char *keys[] = {
        "never", "always", "must", "do not", "don't", "dont", "banned", "ban ", "law",
        "required", "requires", "has to", "have to", "no more than", "at least",
        "cap ", "capped", "limit", "only", "instead", "reject", "fail", "breaks",
        "measured", "proved", "proven", "record", NULL
    };
    for (int i = 0; keys[i]; i++) if (matches_ci(s, keys[i])) return 1;
    /* a number with a unit is a measured rule too */
    for (const char *p = s; *p; p++) {
        if (isdigit((unsigned char)*p)) {
            if (matches_ci(p, " ms") || matches_ci(p, "ms ") || matches_ci(p, " fps") ||
                matches_ci(p, " db") || matches_ci(p, "%") || matches_ci(p, " x ") ||
                matches_ci(p, "s ") || matches_ci(p, "hz"))
                return 1;
        }
    }
    return 0;
}

static unsigned long hash_norm(const char *s) {
    unsigned long h = 5381UL;
    for (; *s; s++) {
        unsigned char c = (unsigned char)*s;
        if (!isalnum(c)) continue;
        h = ((h << 5) + h) + (unsigned long)tolower(c);
    }
    return h;
}

#define SEEN_BUCKETS 8192
static unsigned long seen[SEEN_BUCKETS];
static int have_seen[SEEN_BUCKETS];

static int is_dup(const char *line) {
    unsigned long h = hash_norm(line);
    unsigned long b = h % SEEN_BUCKETS;
    for (int probe = 0; probe < 16; probe++) {
        unsigned long i = (b + (unsigned long)probe) % SEEN_BUCKETS;
        if (!have_seen[i]) { have_seen[i] = 1; seen[i] = h; return 0; }
        if (seen[i] == h) return 1;
    }
    return 0;
}

static int emit_file(const char *path, const char *filter, FILE *out, int *count, int limit) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    char line[MAXLINE];
    int ln = 0, heading = 0;
    char last_head[256] = "";
    while (fgets(line, sizeof line, f)) {
        ln++;
        size_t L = strlen(line);
        while (L && (line[L - 1] == '\n' || line[L - 1] == '\r')) line[--L] = '\0';
        if (line[0] == '#' && line[1] == '#') {
            snprintf(last_head, sizeof last_head, "%.250s", line + 2);
            heading = 1;
            continue;
        }
        if (!line[0]) { heading = 0; continue; }
        if (!filter) { /* unfiltered: only rule lines */ }
        if (!matches_ci(line, filter)) continue;
        if (!is_rule(line) && !heading) continue;
        if (is_dup(line)) continue;
        if (*count >= limit) break;
        fprintf(out, "%s:%d\t%s\t%s\n", path, ln, last_head, line);
        (*count)++;
    }
    fclose(f);
    return 1;
}

static void walk(const char *dir, const char *filter, FILE *out, int *count, int limit) {
    DIR *d = opendir(dir);
    if (!d) return;
    struct dirent *e;
    while ((e = readdir(d)) != NULL && *count < limit) {
        if (!strcmp(e->d_name, ".") || !strcmp(e->d_name, "..")) continue;
        char path[4096];
        snprintf(path, sizeof path, "%s/%s", dir, e->d_name);
        struct stat st;
        if (stat(path, &st) != 0) continue;
        if (S_ISDIR(st.st_mode)) { walk(path, filter, out, count, limit); continue; }
        size_t n = strlen(e->d_name);
        if (n < 3 || strcmp(e->d_name + n - 3, ".md")) continue;
        emit_file(path, filter, out, count, limit);
    }
    closedir(d);
}

static char *slurp(const char *p, size_t *len) {
    FILE *f = fopen(p, "rb");
    if (!f) return NULL;
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *b = (char *)malloc((size_t)sz + 1);
    size_t g = fread(b, 1, (size_t)sz, f);
    b[g] = '\0';
    fclose(f);
    if (len) *len = g;
    return b;
}

int main(int argc, char **argv) {
    const char *scan = NULL, *filter = NULL, *outpath = NULL, *topics = NULL;
    int limit = 200;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--scan") && i + 1 < argc) scan = argv[++i];
        else if (!strcmp(argv[i], "--filter") && i + 1 < argc) filter = argv[++i];
        else if (!strcmp(argv[i], "--out") && i + 1 < argc) outpath = argv[++i];
        else if (!strcmp(argv[i], "--limit") && i + 1 < argc) limit = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--topics") && i + 1 < argc) topics = argv[++i];
    }
    if (!scan) { fprintf(stderr, "usage: mvdoc --scan <dir> [--filter k] [--limit n] [--out f] [--topics f]\n"); return 2; }
    FILE *out = outpath ? fopen(outpath, "wb") : stdout;
    if (!out) { fprintf(stderr, "mvdoc: cannot write %s\n", outpath); return 2; }

    if (topics) {
        size_t len = 0;
        char *tb = slurp(topics, &len);
        if (!tb) { fprintf(stderr, "mvdoc: cannot read %s\n", topics); return 2; }
        char *save = NULL;
        for (char *t = strtok_r(tb, "\r\n", &save); t; t = strtok_r(NULL, "\r\n", &save)) {
            if (!*t || t[0] == '#') continue;
            int count = 0;
            fprintf(out, "\n## %s\n", t);
            walk(scan, t, out, &count, 40);
            fprintf(out, "_(%d rule lines)_\n", count);
        }
        free(tb);
    } else {
        int count = 0;
        walk(scan, filter, out, &count, limit);
        fprintf(stderr, "mvdoc: %d rule lines\n", count);
    }
    if (outpath) fclose(out);
    return 0;
}
