/* mvass.c — karaoke subtitle builder and validator, C11.
 *
 * Text comes from the lyric sheet (already mapped into SONG_WORDS json by the
 * forced aligner). Timing comes from those measured word times. Spec from the
 * playbook §10 and Part 2 §7:
 *   CPS <= 20 (target 17), line <= 42 chars, cue 0.83-7.0 s, per-word \k highlight,
 *   highlight leads the voice by 50-100 ms (2-4 frames at 24 fps).
 *
 *   mvass build  <words.json> <out.ass> [lead_s]
 *   mvass check  <file.ass>
 */
#include "mvjson.h"

#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CPS_MAX 20.0
#define CPS_TARGET 17.0
#define CHARS_MAX 42
#define CUE_MIN 0.83
#define CUE_MAX 7.0
#define LEAD_DEFAULT 0.083
#define GAP_SPLIT 1.2

typedef struct { char *word; double start, end; int line; } word_t;
typedef struct { word_t **w; size_t n; } cue_t;

static char *slurp(const char *path, size_t *len) {
    FILE *f = fopen(path, "rb");
    if (!f) { fprintf(stderr, "mvass: cannot open %s\n", path); exit(2); }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = (char *)malloc((size_t)sz + 1);
    if (!buf) exit(2);
    size_t got = fread(buf, 1, (size_t)sz, f);
    buf[got] = '\0';
    fclose(f);
    if (len) *len = got;
    return buf;
}

static int cmp_word(const void *a, const void *b) {
    const word_t *x = *(const word_t *const *)a, *y = *(const word_t *const *)b;
    if (x->start < y->start) return -1;
    if (x->start > y->start) return 1;
    return 0;
}

static int cue_chars(cue_t *c) {
    int n = 0;
    for (size_t i = 0; i < c->n; i++) n += (int)strlen(c->w[i]->word) + (i ? 1 : 0);
    return n;
}

static double cue_dur(cue_t *c) {
    return (c->n == 0) ? 0.0 : c->w[c->n - 1]->end - c->w[0]->start;
}

static double cue_cps(cue_t *c) {
    double d = cue_dur(c);
    return (d < 0.06) ? cue_chars(c) / 0.06 : cue_chars(c) / d;
}

static void cue_push(cue_t *c, word_t *w) {
    c->w = (word_t **)realloc(c->w, (c->n + 1) * sizeof *c->w);
    c->w[c->n++] = w;
}

static void cues_push(cue_t ***arr, size_t *n, cue_t *c) {
    *arr = (cue_t **)realloc(*arr, (*n + 1) * sizeof **arr);
    (*arr)[(*n)++] = c;
}

static void ts(char *buf, size_t cap, double t) {
    int h = (int)(t / 3600.0);
    int m = (int)((t - h * 3600.0) / 60.0);
    double s = t - h * 3600.0 - m * 60.0;
    snprintf(buf, cap, "%d:%02d:%05.2f", h, m, s);
}

static int build(const char *words_path, const char *out_path, double lead) {
    size_t len = 0;
    char *text = slurp(words_path, &len);
    jval *root = json_parse(text);
    jval *arr = json_get(root, "words");
    size_t n = json_len(arr);
    if (!n) { fprintf(stderr, "mvass: no words\n"); return 2; }

    word_t **words = (word_t **)calloc(n, sizeof *words);
    for (size_t i = 0; i < n; i++) {
        jval *o = json_at(arr, i);
        word_t *w = (word_t *)calloc(1, sizeof *w);
        w->word = strdup(json_str(json_get(o, "word")));
        w->start = json_num(json_get(o, "start"));
        w->end = json_num(json_get(o, "end"));
        w->line = (int)json_num(json_get(o, "line"));
        words[i] = w;
    }
    qsort(words, n, sizeof *words, cmp_word);

    /* group into lines: a change of line id or a long gap ends a group */
    cue_t **groups = NULL; size_t ngroups = 0;
    cue_t *cur = (cue_t *)calloc(1, sizeof *cur);
    for (size_t i = 0; i < n; i++) {
        if (cur->n && (words[i]->line != cur->w[cur->n - 1]->line ||
                       words[i]->start - cur->w[cur->n - 1]->end >= GAP_SPLIT)) {
            cues_push(&groups, &ngroups, cur);
            cur = (cue_t *)calloc(1, sizeof *cur);
        }
        cue_push(cur, words[i]);
    }
    cues_push(&groups, &ngroups, cur);

    /* split each group to the reading-speed and length limits */
    cue_t **cues = NULL; size_t ncues = 0;
    for (size_t g = 0; g < ngroups; g++) {
        cue_t *grp = groups[g];
        cue_t *acc = (cue_t *)calloc(1, sizeof *acc);
        for (size_t i = 0; i < grp->n; i++) {
            cue_push(acc, grp->w[i]);
            if (acc->n >= 2 && (cue_chars(acc) > CHARS_MAX || cue_cps(acc) > CPS_MAX || cue_dur(acc) > CUE_MAX)) {
                word_t *last = acc->w[--acc->n];
                cues_push(&cues, &ncues, acc);
                acc = (cue_t *)calloc(1, sizeof *acc);
                cue_push(acc, last);
            }
        }
        cues_push(&cues, &ncues, acc);
    }

    /* second pass: halve any cue still above the hard CPS ceiling */
    int changed = 1;
    while (changed) {
        changed = 0;
        cue_t **out = NULL; size_t nout = 0;
        for (size_t i = 0; i < ncues; i++) {
            cue_t *c = cues[i];
            if (c->n >= 2 && cue_cps(c) > CPS_MAX) {
                size_t mid = c->n / 2;
                cue_t *a = (cue_t *)calloc(1, sizeof *a);
                cue_t *b = (cue_t *)calloc(1, sizeof *b);
                for (size_t k = 0; k < mid; k++) cue_push(a, c->w[k]);
                for (size_t k = mid; k < c->n; k++) cue_push(b, c->w[k]);
                cues_push(&out, &nout, a);
                cues_push(&out, &nout, b);
                changed = 1;
            } else {
                cues_push(&out, &nout, c);
            }
        }
        free(cues);
        cues = out; ncues = nout;
    }

    /* merge cues shorter than the minimum back into their neighbour when it fits */
    cue_t **merged = NULL; size_t nmerged = 0;
    for (size_t i = 0; i < ncues; i++) {
        cue_t *c = cues[i];
        if (nmerged && cue_dur(c) < CUE_MIN) {
            cue_t *prev = merged[nmerged - 1];
            cue_t *join = (cue_t *)calloc(1, sizeof *join);
            for (size_t k = 0; k < prev->n; k++) cue_push(join, prev->w[k]);
            for (size_t k = 0; k < c->n; k++) cue_push(join, c->w[k]);
            if (cue_chars(join) <= CHARS_MAX && cue_dur(join) <= CUE_MAX && cue_cps(join) <= CPS_MAX) {
                merged[nmerged - 1] = join;
                continue;
            }
        }
        cues_push(&merged, &nmerged, c);
    }

    FILE *f = fopen(out_path, "wb");
    if (!f) { fprintf(stderr, "mvass: cannot write %s\n", out_path); return 2; }
    fprintf(f,
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\nWrapStyle: 2\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        "Style: Cap,Noto Sans,40,&H00FFFFFF,&H0000D7FF,&H00141414,&H96000000,-1,0,0,0,100,100,0,0,1,4,2,2,80,80,40,1\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n");

    int emitted = 0; double max_cps = 0.0; int max_chars = 0;
    for (size_t i = 0; i < nmerged; i++) {
        cue_t *c = merged[i];
        double start = c->w[0]->start - lead;
        if (start < 0) start = 0;
        double end = c->w[c->n - 1]->end;
        if (end - start < CUE_MIN) end = start + CUE_MIN;
        if (end - start > CUE_MAX) end = start + CUE_MAX;
        char a[32], b[32];
        ts(a, sizeof a, start);
        ts(b, sizeof b, end);
        fprintf(f, "Dialogue: 0,%s,%s,Cap,,0,0,0,,{\\an2\\pos(640,648)}", a, b);
        for (size_t k = 0; k < c->n; k++) {
            double nxt = (k + 1 < c->n) ? c->w[k + 1]->start : c->w[k]->end;
            int cs = (int)lround((nxt - c->w[k]->start) * 100.0);
            if (cs < 1) cs = 1;
            fprintf(f, "%s{\\k%d}%s", k ? " " : "", cs, c->w[k]->word);
        }
        fprintf(f, "\n");
        emitted++;
        double cps = cue_chars(c) / (end - start);
        if (cps > max_cps) max_cps = cps;
        if (cue_chars(c) > max_chars) max_chars = cue_chars(c);
    }
    fclose(f);
    printf("wrote %s: %d cues, max_cps=%.1f, max_chars=%d\n", out_path, emitted, max_cps, max_chars);
    return 0;
}

static double secs_of(const char *s) {
    int h = 0, m = 0; double sec = 0;
    if (sscanf(s, "%d:%d:%lf", &h, &m, &sec) != 3) return 0.0;
    return h * 3600.0 + m * 60.0 + sec;
}

static int check(const char *ass_path) {
    FILE *f = fopen(ass_path, "rb");
    if (!f) { fprintf(stderr, "mvass: cannot open %s\n", ass_path); return 2; }
    char line[8192];
    int cues = 0, over_cps = 0, over_chars = 0, bad_dur = 0, missing_k = 0;
    while (fgets(line, sizeof line, f)) {
        if (strncmp(line, "Dialogue:", 9)) continue;
        /* Layer,Start,End,Style,Name,ML,MR,MV,Effect,Text — split on the first 9 commas */
        char *parts[10]; int np = 0; char *p = line;
        for (int i = 0; i < 9 && p; i++) {
            char *comma = strchr(p, ',');
            if (!comma) break;
            *comma = '\0';
            parts[np++] = p;
            p = comma + 1;
        }
        if (np < 9 || !p) continue;
        parts[np++] = p;
        cues++;
        double a = secs_of(parts[1]), b = secs_of(parts[2]);
        const char *text = parts[9];
        int chars = 0; int has_k = 0;
        for (const char *q = text; *q;) {
            if (*q == '{') { while (*q && *q != '}') { if (q[0] == '\\' && q[1] == 'k') has_k = 1; q++; } if (*q) q++; continue; }
            if (*q == '\\' && q[1] == 'N') { q += 2; continue; }
            if (*q != '\r' && *q != '\n') chars++;
            q++;
        }
        double dur = b - a;
        if (dur < 0.06) dur = 0.06;
        if (chars / dur > CPS_MAX) over_cps++;
        if (chars > CHARS_MAX) over_chars++;
        if (b - a < CUE_MIN - 0.02 || b - a > CUE_MAX + 0.02) bad_dur++;
        if (!has_k) missing_k++;
    }
    fclose(f);
    printf("cues=%d cps>20=%d chars>42=%d dur_out_of_range=%d karaoke_missing=%d\n",
           cues, over_cps, over_chars, bad_dur, missing_k);
    int bad = over_cps + over_chars + bad_dur + missing_k + (cues ? 0 : 1);
    printf("KARAOKE GATE: %s\n", bad ? "FAIL" : "PASS");
    return bad ? 1 : 0;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage:\n  mvass build <words.json> <out.ass> [lead_s]\n  mvass check <file.ass>\n");
        return 2;
    }
    if (!strcmp(argv[1], "build")) {
        double lead = (argc > 4) ? atof(argv[4]) : LEAD_DEFAULT;
        return build(argv[2], argv[3], lead);
    }
    if (!strcmp(argv[1], "check")) return check(argv[2]);
    fprintf(stderr, "mvass: unknown command %s\n", argv[1]);
    return 2;
}
