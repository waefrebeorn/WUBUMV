/* tsm_m7.h — c11_tsm M7 gap-targeted time-stretch result + engine decl (C11). */
#ifndef TSM_M7_H
#define TSM_M7_H

#include <stddef.h>

typedef struct {
    long a, b;          /* input window [a,b) */
    long hs;            /* hit sample */
    int first_idx;      /* first hit index in this merged window */
    int last_idx;       /* last hit index in this merged window */
} HitWin;

typedef struct {
    int gap_no;         /* index among recorded (non-skipped) gaps */
    int kind;           /* 0=head 1=inter 2=tail */
    double alpha;       /* full-precision gap alpha */
    double alpha3;      /* round(alpha,3), as recorded by the prototype */
    long in_a, in_b;    /* input span (samples) */
    long out_a, out_b;  /* output span (samples) */
    int flag;           /* 0=none 1=warn 2=hard */
    int word_idx;       /* word whose body lives in this gap, -1 if none */
} GapRec;

typedef struct {
    double *out;
    size_t out_n;
    GapRec *gaps;
    int ngaps;
    double hit_max_abs_diff;
    double *centre_err_s; /* per hit */
    int nhits;
} M7Result;

M7Result m7_run(const double *y, size_t n, const double *hits_s, int nhits,
               const double *song_rel_s, double alpha, int sr,
               double guard, double opguard, int guard_on);

void write_m7_json(const char *path, const M7Result *r, const char *take,
                  double alpha, int sr, double guard, double opguard,
                  int guard_on, char **words, int nwords, double secs);

#endif /* TSM_M7_H */