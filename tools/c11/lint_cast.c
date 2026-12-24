/* lint_cast.c — the home-cannon cast and plan lint, in C11.
 *
 * A from-scratch C11 port of tools/lint_cast.py (same checks, same
 * recognised forms), after the Slop Cannon kit's lint_cast.py and
 * validate-timed-plan.mjs. Zero dependencies beyond libc.
 *
 * Checks, per scene block in a plan file:
 *   1. CAST LIMIT line present; every name in it is in the cast list.
 *   2. No cast name appears in the scene's prose unless it is in that
 *      scene's CAST LIMIT (a name in the prose is how an extra
 *      character gets rendered into the shot).
 *   3. When other characters are visible while someone sings, a
 *      recognised closed-mouth form must appear. Recognised ONLY:
 *      "mouth remains closed", "mouths stay closed", "closed-mouth",
 *      "remains silent", "stays vocally silent" (and close variants).
 *      "with mouth closed" is NOT recognised and is flagged.
 *   4. A visible-vocal verb (sings / raps / whispers / lip-syncs /
 *      performs the line) with a non-singer's name before it in the
 *      same sentence is flagged.
 *
 * Plan format:
 *   ## CAST
 *   - NAME — description
 *   ## SCENE 3 — title
 *   SINGER: NAME            (or SINGER: NONE)
 *   CAST LIMIT: A, B
 *   <prose...>
 *
 * Build: cc -O2 -std=c11 -Wall -o lint_cast lint_cast.c
 * Usage: ./lint_cast PLAN.md     (exit 0 = clean, 1 = findings)
 */
#define _POSIX_C_SOURCE 200809L /* strtok_r */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_CAST 64
#define MAX_NAME 48
#define MAX_SCENES 512

static char *read_all(const char *path, long *out_len) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    size_t cap = 65536, len = 0;
    char *buf = malloc(cap);
    if (!buf) { fclose(f); return NULL; }
    for (;;) {
        if (len + 1 >= cap) {
            size_t ncap = cap * 2;
            char *nb = realloc(buf, ncap);
            if (!nb) { free(buf); fclose(f); return NULL; }
            buf = nb;
            cap = ncap;
        }
        size_t got = fread(buf + len, 1, cap - len - 1, f);
        len += got;
        if (got == 0) {
            if (ferror(f)) { free(buf); fclose(f); return NULL; }
            break;
        }
    }
    buf[len] = '\0';
    fclose(f);
    if (out_len) *out_len = (long)len;
    return buf;
}

static void lower_copy(char *dst, const char *src, size_t cap) {
    size_t i = 0;
    for (; src[i] && i + 1 < cap; i++) dst[i] = (char)tolower((unsigned char)src[i]);
    dst[i] = '\0';
}

static int eq_ci(const char *a, const char *b) {
    while (*a && *b) {
        if (tolower((unsigned char)*a) != tolower((unsigned char)*b)) return 0;
        a++; b++;
    }
    return *a == *b;
}
/* case-insensitive prefix after optional indent; returns ptr past
   prefix or NULL */
static const char *prefix_ci(const char *line, const char *prefix) {
    while (*line == ' ' || *line == '\t') line++;
    size_t n = strlen(prefix);
    for (size_t i = 0; i < n; i++)
        if (tolower((unsigned char)line[i]) != tolower((unsigned char)prefix[i]))
            return NULL;
    return line + n;
}

/* word-boundary substring search on already-lowercased text;
   needle must be lowercase. Returns offset or -1. */
static long find_word(const char *hay, const char *needle) {
    size_t nl = strlen(needle);
    const char *p = hay;
    while ((p = strstr(p, needle)) != NULL) {
        int left_ok = (p == hay) || !isalnum((unsigned char)p[-1]);
        int right_ok = !isalnum((unsigned char)p[nl]);
        if (left_ok && right_ok) return (long)(p - hay);
        p += 1;
    }
    return -1;
}

static int contains_word(const char *hay, const char *needle) {
    return find_word(hay, needle) >= 0;
}

static const char *SILENT_FORMS[] = {
    "mouth remains closed", "mouths remain closed",
    "mouth stays closed", "mouths stay closed",
    "mouth kept closed", "mouths kept closed",
    "closed-mouth", "remains silent", "remain silent",
    "stays silent", "stay silent",
    "remains vocally silent", "stays vocally silent",
    NULL
};

static const char *VOCAL_VERBS[] = {
    "sings", "singing", "raps", "rapping", "whispers", "whispering",
    "lip-syncs", "lip syncs", "lip-syncing",
    "performs the line", "performs the lyric", "performs the vocal",
    NULL
};

static int has_silent_form(const char *prose_lower) {
    for (int i = 0; SILENT_FORMS[i]; i++)
        if (strstr(prose_lower, SILENT_FORMS[i])) return 1;
    return 0;
}

static long first_vocal_verb(const char *sent_lower) {
    long best = -1;
    for (int i = 0; VOCAL_VERBS[i]; i++) {
        long at = find_word(sent_lower, VOCAL_VERBS[i]);
        if (at >= 0 && (best < 0 || at < best)) best = at;
    }
    return best;
}

static void trim(char *s) {
    size_t n = strlen(s);
    while (n && isspace((unsigned char)s[n - 1])) s[--n] = '\0';
    memmove(s, s + strspn(s, " \t"), strlen(s) - strspn(s, " \t") + 1);
}

static int findings = 0;
static void report(const char *check, int scene, const char *msg) {
    if (scene > 0) printf("[%s] scene %d: %s\n", check, scene, msg);
    else printf("[%s] plan: %s\n", check, msg);
    findings++;
}

int main(int argc, char **argv) {
    if (argc >= 2 && !strcmp(argv[1], "--help")) { printf("lint_cast PLAN.md  (exit 0 clean, 1 findings, 2 usage/IO)\n"); return 0; }
    if (argc != 2) {
        fprintf(stderr, "usage: lint_cast PLAN.md\n");
        return 2;
    }
    long file_len = 0;
    char *text = read_all(argv[1], &file_len);
    if (!text) { fprintf(stderr, "cannot read %s\n", argv[1]); return 2; }
    if ((long)strlen(text) != file_len) {
        fprintf(stderr, "%s contains NUL bytes; not a text plan\n", argv[1]);
        free(text); return 2;
    }

    long tlen = (long)strlen(text);
    char *lower = malloc((size_t)tlen + 1);
    char *cast_view = malloc((size_t)tlen + 1);
    if (!lower || !cast_view) { free(lower); free(cast_view); free(text); return 2; }
    memcpy(cast_view, text, (size_t)tlen + 1);
    lower_copy(lower, text, (size_t)tlen + 1);

    /* ---- cast list: lines "- NAME — ..." under a "## CAST" heading ---- */
    char cast[MAX_CAST][MAX_NAME];
    int ncast = 0;
    int in_cast = 0;
    char *save = NULL;
    for (char *line = strtok_r(cast_view, "\n", &save); line; line = strtok_r(NULL, "\n", &save)) {
        const char *h = line;
        while (*h == ' ' || *h == '\t') h++;
        if (strncmp(h, "## ", 3) == 0) {
            /* "## CAST" heading, not "## CASTLE" / "## CAST LIMIT" prose */
            in_cast = (strncmp(h, "## CAST", 7) == 0 && !isalnum((unsigned char)h[7])
                       && strncmp(h, "## CAST LIMIT", 13) != 0);
            continue;
        }
        if (in_cast && (*h == '-' || *h == '*')) {
            line = (char *)h;
            char name[MAX_NAME];
            size_t i = 0;
            const char *p = line + 1;
            while (*p == ' ' || *p == '\t') p++;
            /* name runs to the em dash / double hyphen / end */
            while (*p && i + 1 < sizeof name) {
                if (p[0] == ' ' && (strncmp(p, " \xe2\x80\x94", 4) == 0 || strncmp(p, " --", 3) == 0)) break;
                name[i++] = *p++;
            }
            name[i] = '\0';
            trim(name);
            if (name[0] && ncast < MAX_CAST) {
                int dup = 0;
                for (int j = 0; j < ncast; j++) if (eq_ci(cast[j], name)) dup = 1;
                if (!dup) { strcpy(cast[ncast], name); ncast++; }
            }
        }
    }
    free(cast_view);
    if (ncast == 0) report("cast", 0, "no ## CAST list parsed — declare the cast first");

    /* ---- scenes: text and its lowercased twin are still intact ---- */
    const char *cursor = text;
    const char *lcursor = lower;
    int nscenes = 0;
    while (1) {
        const char *sh = NULL;
        for (const char *p = cursor; (p = strstr(p, "## SCENE ")) != NULL; p++) {
            if (p == text || p[-1] == '\n') { sh = p; break; }
        }
        if (!sh) break;
        if (++nscenes > MAX_SCENES) {
            report("plan", 0, "too many scenes; lint truncated");
            break;
        }
        int snum = atoi(sh + 9);
        const char *body = strchr(sh, '\n');
        if (!body) break;
        body++;
        const char *next = strstr(body, "\n## SCENE ");
        size_t blen = next ? (size_t)(next - body) : strlen(body);
        const char *lbody = lower + (body - text);
        char *bcopy = malloc(blen + 1);
        char *lbcopy = malloc(blen + 1);
        if (!bcopy || !lbcopy) { free(bcopy); free(lbcopy); free(lower); free(text); return 2; }
        memcpy(bcopy, body, blen); bcopy[blen] = '\0';
        memcpy(lbcopy, lbody, blen); lbcopy[blen] = '\0';

        /* SINGER: and CAST LIMIT: lines */
        char singer[MAX_NAME] = "";
        char limit[MAX_CAST][MAX_NAME];
        int nlimit = 0, has_limit = 0;
        char *lsave = NULL;
        for (char *ln = strtok_r(bcopy, "\n", &lsave); ln; ln = strtok_r(NULL, "\n", &lsave)) {
            const char *rest;
            if ((rest = prefix_ci(ln, "SINGER:")) != NULL) {
                strncpy(singer, rest, sizeof singer - 1);
                singer[sizeof singer - 1] = '\0';
                trim(singer);
            } else if ((rest = prefix_ci(ln, "CAST LIMIT:")) != NULL) {
                has_limit = 1;
                char *tok = strtok((char *)rest, ",");
                while (tok && nlimit < MAX_CAST) {
                    strncpy(limit[nlimit], tok, MAX_NAME - 1);
                    limit[nlimit][MAX_NAME - 1] = '\0';
                    trim(limit[nlimit]);
                    if (limit[nlimit][0]) nlimit++;
                    tok = strtok(NULL, ",");
                }
            }
        }
        if (!has_limit) report("cast-limit", snum, "scene has no CAST LIMIT line");
        for (int i = 0; i < nlimit; i++) {
            int known = 0;
            for (int j = 0; j < ncast; j++) if (eq_ci(limit[i], cast[j])) known = 1;
            if (ncast && !known) {
                char msg[160];
                snprintf(msg, sizeof msg, "CAST LIMIT names %.100s, not in the cast list", limit[i]);
                report("cast-limit", snum, msg);
            }
        }
        int singer_none = (singer[0] == '\0' || eq_ci(singer, "NONE"));
        if (!singer_none && has_limit) {
            int in = 0;
            for (int i = 0; i < nlimit; i++) if (eq_ci(limit[i], singer)) in = 1;
            if (!in) {
                char msg[160];
                snprintf(msg, sizeof msg, "SINGER %s is not in the CAST LIMIT", singer);
                report("singer", snum, msg);
            }
        }

        /* prose = body with the SINGER:/CAST LIMIT: header lines blanked */
        char *prose = malloc(blen + 1);
        if (!prose) { free(bcopy); free(lbcopy); free(lower); free(text); return 2; }
        strcpy(prose, lbcopy);
        for (char *p = prose; *p;) {
            char *eol = strchr(p, '\n');
            size_t ll = eol ? (size_t)(eol - p) : strlen(p);
            if (prefix_ci(p, "singer:") || prefix_ci(p, "cast limit:"))
                memset(p, ' ', ll);
            if (!eol) break;
            p = eol + 1;
        }

        /* check 2: cast leak */
        for (int j = 0; j < ncast; j++) {
            int allowed = 0;
            for (int i = 0; i < nlimit; i++) if (eq_ci(limit[i], cast[j])) allowed = 1;
            if (!singer_none && eq_ci(singer, cast[j])) allowed = 1;
            if (allowed) continue;
            char nlow[MAX_NAME];
            lower_copy(nlow, cast[j], sizeof nlow);
            if (contains_word(prose, nlow)) {
                char msg[224];
                snprintf(msg, sizeof msg, "%.100s is named in the prose but not in the CAST LIMIT — the model may render them into the shot", cast[j]);
                report("cast-leak", snum, msg);
            }
        }

        /* check 3a: unrecognised form */
        if (strstr(prose, "with mouth closed"))
            report("mouth-form", snum, "'with mouth closed' is not a recognised silent-mouth form");

        /* check 3b: others visible while someone sings, no recognised form.
           Runs BEFORE check 4, whose strtok_r writes NULs into the prose. */
        if (!singer_none && nlimit > 1 && !has_silent_form(prose))
            report("mouth-form", snum, "other characters are visible while someone sings, but no recognised closed-mouth form appears in the scene");

        /* check 4: vocal verb with a non-singer's name before it, per sentence */
        {
            char *psave = NULL;
            char *sent = strtok_r(prose, ".!?", &psave);
            while (sent) {
                long verb = first_vocal_verb(sent);
                if (verb >= 0) {
                    for (int i = 0; i < nlimit; i++) {
                        char nlow[MAX_NAME];
                        lower_copy(nlow, limit[i], sizeof nlow);
                        long at = find_word(sent, nlow);
                        if (at < 0 || at >= verb) continue;
                        /* "BOB never sings" is a silent form, not a vocal */
                        int negated = 0;
                        const char *negs[] = {"never", "not", "no longer", NULL};
                        for (int q = 0; negs[q]; q++) {
                            long na = find_word(sent, negs[q]);
                            if (na > at && na < verb) negated = 1;
                        }
                        if (negated) continue;
                        if (singer_none) {
                            char msg[256];
                            snprintf(msg, sizeof msg, "%.100s gets a vocal verb but SINGER is NONE", limit[i]);
                            report("vocal-verb", snum, msg);
                        } else if (!eq_ci(limit[i], singer)) {
                            char msg[256];
                            snprintf(msg, sizeof msg, "%.100s gets a vocal verb but is not the SINGER", limit[i]);
                            report("vocal-verb", snum, msg);
                        }
                    }
                }
                sent = strtok_r(NULL, ".!?", &psave);
            }
        }

        free(bcopy); free(lbcopy); free(prose);
        if (!next) break;
        cursor = next + 1;
        lcursor = lower + (cursor - text);
        (void)lcursor;
    }

    printf("%d finding(s)\n", findings);
    free(lower);
    free(text);
    return findings ? 1 : 0;
}
