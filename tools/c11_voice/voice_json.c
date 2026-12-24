/* voice_json.c — c11_voice JSON writers (C11). Reuses the LEGO'd json.h
 * (json_escape_string) for string escaping. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "json.h"
#include "voice_const.h"
#include "voice_util.h"
#include "voice_bounds.h"
#include "voice_json.h"

const char *voice_base_name(const char *path) {
    const char *b = strrchr(path, '/');
    return b ? b + 1 : path;
}

static void fprint_json_str(FILE *f, const char *s) {
    char *e = json_escape_string(s);
    if (e) { fputs(e, f); free(e); }
    else fputs("\"", f);
}

void write_curve(const char *path, const char *wav_base, int n_frames,
                 const double *t, const double *f0, const double *f0_yin,
                 const double *voicing, const double *cpp,
                 const double *hnr, const uint8_t *voiced,
                 const uint8_t *pyin_voiced, const double *voiced_prob,
                 double thr_v, double thr_c, double thr_h) {
    FILE *f = fopen(path, "w");
    if (!f) voice_die("cannot write %s", path);
    fprintf(f, "{\n  \"tool\": \"c11_voice (sprint 8)\",\n");
    fprintf(f, "  \"wav\": ");
    fprint_json_str(f, wav_base);
    fprintf(f, ",\n  \"sr\": %d,\n  \"hop_s\": %.3f,\n  \"frame_s\": %.4f,\n",
            SR, (double)VOICE_HOP / SR, (double)FRAME_LEN / SR);
    fprintf(f, "  \"fmin_hz\": %.1f,\n  \"fmax_hz\": %.1f,\n  \"n_frames\": %d,\n",
            FMIN, FMAX, n_frames);
    fprintf(f, "  \"thresholds\": {\"voicing\": %.3f, \"cpp_db\": %.3f, \"hnr_db\": %.3f},\n",
            thr_v, thr_c, thr_h);
    fprintf(f, "  \"frames\": [\n");
    for (int i = 0; i < n_frames; i++) {
        fprintf(f, "    {\"t\": %.3f, \"f0_hz\": %.3f, \"f0_yin\": %.3f, "
                   "\"voicing\": %.4f, \"cpp_db\": %.3f, \"hnr_db\": %.3f, "
                   "\"voiced\": %s, \"pyin_voiced\": %s, \"voiced_prob\": %.4f}%s\n",
                t[i], f0[i], f0_yin[i], voicing[i], cpp[i], hnr[i],
                voiced[i] ? "true" : "false",
                pyin_voiced[i] ? "true" : "false", voiced_prob[i],
                i + 1 < n_frames ? "," : "");
    }
    fprintf(f, "  ]\n}\n");
    fclose(f);
}

void write_bounds(const char *path, const char *wav_base, const seg_t *segs,
                  int n_segs, double thr_v, double thr_c, double thr_h) {
    FILE *f = fopen(path, "w");
    if (!f) voice_die("cannot write %s", path);
    fprintf(f, "{\n  \"tool\": \"c11_voice (sprint 8)\",\n");
    fprintf(f, "  \"wav\": ");
    fprint_json_str(f, wav_base);
    fprintf(f, ",\n  \"thresholds\": {\"voicing\": %.3f, \"cpp_db\": %.3f, \"hnr_db\": %.3f},\n",
            thr_v, thr_c, thr_h);
    fprintf(f, "  \"n_segments\": %d,\n  \"segments\": [\n", n_segs);
    for (int i = 0; i < n_segs; i++) {
        fprintf(f, "    {\"start\": %.2f, \"end\": %.2f, \"confidence\": %.4f}%s\n",
                segs[i].start, segs[i].end, segs[i].confidence,
                i + 1 < n_segs ? "," : "");
    }
    fprintf(f, "  ]\n}\n");
    fclose(f);
}