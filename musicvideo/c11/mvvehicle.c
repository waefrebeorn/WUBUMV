/* mvvehicle.c — the vehicle builder, C11.
 *
 * Encodes the measured rules from references/loremotion.md and
 * references/singing-takes.md, which the prompt must obey:
 *
 *  1. i2v prompts describe MOTION ONLY. The plate already carries the face, the
 *     wardrobe, the light and the room; re-describing them invites a re-render
 *     and is where identity drifts (IMAGE_REF_PLAYBOOK, identity-across-shots).
 *  2. NEVER use stillness vocabulary. "steady camera", "locked-off", "holds
 *     still", "head movement restrained" suppress the performance itself and a
 *     take can say the line with a shut mouth. Write slow drift plus head and
 *     shoulders moving with the line.
 *  3. NEVER write a settle, exit or second beat into a 5 s vehicle. The whole
 *     clip is the performance window; "then ..." eats the mouth's window.
 *  4. Name mouth mechanics: jaw drop, teeth on the syllable, open on every
 *     syllable, chest rising with the breath. "sings" alone does not open it.
 *  5. Quote the exact lyric line twice, verbatim.
 *  6. ~8 words per 5 s. Report when the line is over budget instead of cramming.
 *  7. Duration and aspect in words, every call.
 *
 *   mvvehicle --jobs jobs.json --mode i2v > prompts.txt
 *   mvvehicle --line "..." --mode t2v          (one-off, identity block included)
 */
#include "mvjson.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char *IDENT =
    "A middle-aged Black American man, completely bald with a smooth shaved scalp and no hair "
    "on top, thick black mustache, round head, heavy build, white short-sleeve t-shirt, green "
    "trousers, brown shoes.";

static const char *MOUTH =
    "Clear open mouth shapes on every syllable, visible jaw drop, teeth showing on the syllable, "
    "lips forming distinct shapes, chest rising with the breath, no still mouth.";

static const char *MOTION =
    "His head and shoulders move with the line, he leans in on the big word and rocks back on the "
    "next, the camera drifting slowly to the left over the whole shot.";

static const char *LOOK =
    "Flat 2D hand-drawn TV anime, clean ink outlines, flat colour fills, one hard shadow tone, "
    "painted background, warm gold light.";

static const char *FOOT =
    "No text, no logos, no watermarks, no extra limbs, no morphing.";

static int word_count(const char *s) {
    int n = 0, in = 0;
    for (; *s; s++) {
        int sep = (*s == ' ' || *s == '\t' || *s == '\n');
        if (!sep && !in) { n++; in = 1; }
        if (sep) in = 0;
    }
    return n;
}

/* Strip apostrophes and parentheses so the quoted lyric cannot nest its own
 * quotation marks ("glowin'" inside '...' produces "glowin''"), which the model
 * reads as punctuation noise instead of a word. */
static void sanitize(const char *in, char *out, size_t cap) {
    size_t n = 0;
    for (; *in && n + 1 < cap; in++) {
        char c = *in;
        if (c == '\'' || c == '"' || c == '(' || c == ')') continue;
        if (c == ' ' && n && out[n - 1] == ' ') continue;
        out[n++] = c;
    }
    while (n && out[n - 1] == ' ') n--;
    out[n] = '\0';
}

/* One vehicle. mode "i2v" omits all appearance description; "t2v" carries the block. */
static void emit(const char *name, const char *line_in, const char *mode, const char *setting,
                 int seconds, FILE *out) {
    char line[512];
    sanitize(line_in, line, sizeof line);
    int words = word_count(line);
    int budget = (seconds * 8) / 5;
    if (words > budget + 2)
        fprintf(stderr, "WARN %s: %d words in a %ds slot (budget ~%d) — split the line\n",
                name, words, seconds, budget);

    if (!strcmp(mode, "t2v") || !strcmp(mode, "plate")) fprintf(out, "%s ", IDENT);
    if (!strcmp(mode, "t2v") && setting && *setting) fprintf(out, "%s ", setting);

    if (!strcmp(mode, "plate")) {
        /* A plate-building vehicle: an on-model character with the mouth CLOSED, in
         * the room the next singing take needs. No line, no performance. The LOOK
         * string is load-bearing here: without it a text-only generation reverts to
         * photoreal and the whole downstream set inherits the wrong style. */
        fprintf(out,
            "%s Head and chest only, waist out of frame, no legs, no shoes, face forward, "
            "mouth remains closed and still throughout, eyes on camera, shoulders relaxing on "
            "the breath, the camera drifting slowly to the right. %s "
            "Exactly %d seconds, 16:9 landscape. %s\n",
            setting && *setting ? setting : "", LOOK, seconds, FOOT);
        return;
    }

    fprintf(out,
        "Head and chest only, waist out of frame, no legs, no shoes, face forward, mouth clear. "
        "He is already singing on the first frame. For the whole %d seconds he sings straight to "
        "camera, mouth opening and closing on the words '%s'. %s "
        "He sings the words '%s'. Nobody else sings. "
        "%s His lips settle closed after the last word. %s "
        "Exactly %d seconds, 16:9 landscape. %s\n",
        seconds, line, MOUTH, line, MOTION, LOOK, seconds, FOOT);
}

/* JSON string escaper for --emit-json */
static void json_escape_pub(const char *in, char *out, size_t cap) {
    size_t n = 0;
    for (; *in && n + 2 < cap; in++) {
        if (*in == '"' || *in == '\\') { out[n++] = '\\'; out[n++] = *in; }
        else if (*in == '\n') { out[n++] = '\\'; out[n++] = 'n'; }
        else out[n++] = *in;
    }
    out[n] = '\0';
}

int main(int argc, char **argv) {
    const char *jobs = NULL, *mode = "i2v", *line = NULL;
    int seconds = 5;
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--jobs") && i + 1 < argc) jobs = argv[++i];
        else if (!strcmp(argv[i], "--mode") && i + 1 < argc) mode = argv[++i];
        else if (!strcmp(argv[i], "--line") && i + 1 < argc) line = argv[++i];
        else if (!strcmp(argv[i], "--seconds") && i + 1 < argc) seconds = atoi(argv[++i]);
    }
    if (line) { emit("adhoc", line, mode, "", seconds, stdout); return 0; }
    if (!jobs) {
        fprintf(stderr, "usage: mvvehicle --jobs jobs.json [--mode i2v|t2v]\n"
                        "       mvvehicle --line \"...\" [--mode i2v|t2v] [--seconds 5]\n");
        return 2;
    }

    FILE *f = fopen(jobs, "rb");
    if (!f) { fprintf(stderr, "mvvehicle: cannot open %s\n", jobs); return 2; }
    fseek(f, 0, SEEK_END);
    long sz = ftell(f);
    fseek(f, 0, SEEK_SET);
    char *buf = (char *)malloc((size_t)sz + 1);
    size_t got = fread(buf, 1, (size_t)sz, f);
    buf[got] = '\0';
    fclose(f);

    jval *root = json_parse(buf);
    size_t n = json_len(root);
    int as_json = 0;
    for (int i = 1; i < argc; i++) if (!strcmp(argv[i], "--emit-json")) as_json = 1;
    if (as_json) printf("[");
    for (size_t i = 0; i < n; i++) {
        jval *j = json_at(root, i);
        const char *name = json_str(json_get(j, "name"));
        const char *l = json_str(json_get(j, "line"));
        const char *st = json_str(json_get(j, "setting"));
        const char *rf = json_str(json_get(j, "ref"));
        if (!as_json) { emit(name, l, mode, st, seconds, stdout); continue; }
        char line[512];
        sanitize(l, line, sizeof line);
        FILE *tf = tmpfile();
        if (!tf) return 2;
        emit(name, line, mode, st, seconds, tf);
        fseek(tf, 0, SEEK_END);
        long tsz = ftell(tf);
        fseek(tf, 0, SEEK_SET);
        char *tb = (char *)malloc((size_t)tsz + 1);
        size_t tg = fread(tb, 1, (size_t)tsz, tf);
        tb[tg] = '\0';
        fclose(tf);
        while (tg && (tb[tg - 1] == '\n' || tb[tg - 1] == '\r')) tb[--tg] = '\0';
        char esc[16384];
        json_escape_pub(tb, esc, sizeof esc);
        printf("%s{\"name\":\"%s\",\"prompt\":\"%s\",\"ref\":\"%s\"}", i ? "," : "", name, esc, rf);
        free(tb);
    }
    if (as_json) printf("]\n");
    return 0;
}
