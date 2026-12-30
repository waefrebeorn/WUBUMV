/* splice_plan.c -- C11 core: per-word/per-syllable/per-phoneme
 * endpoint alignment planner + warp + hard gate.
 *
 * User 2026-12-26: "make it C11, programmatically every
 * scene/second/syllable/phoneme/beginning/endpoint, in code so
 * it cannot fail by hand. Core alignment/warp/gate logic in
 * C11, Python only glue for ASR/FA model inference.
 * Deterministic, tested."
 *
 * Input CSV (Python FA glue writes it; times in seconds, song
 * absolute, take relative):
 * word_idx,word,phoneme,grapheme,syllable,nucleus,vowel,
 * syllable_onset,song_start,song_end,take_start,take_end,
 * word_song_start,word_song_end,word_take_start,word_take_end
 *
 * Every phoneme beginning AND endpoint is anchored take->song.
 * Phoneme ends tile to the next phoneme onset; vowel-final word
 * sustain merges to the next onset; gaps are time-morph only
 * (plateau ramp, no cut/fade/hold past cap); long take pauses
 * borrow across the previous phrase; marginal segments shift
 * <=45ms. All shifts are phoneme error, gate-measured.
 * Hard gate thresholds SAUCE/38, unchanged.
 *
 * Outputs: anchors.csv, segments.csv, framemap.csv,
 * phoneme_errors.csv, gate.json in --out-dir.
 * Exit 0 PASS, 4 REJECTED, 2 usage/input error.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXP 8192
#define MAXA 16384
#define GAP_MIN 0.12
#define GAP_LO 0.25
#ifndef GAP_HI
#define GAP_HI 2.7 /* secant; plateau peak = 1+(2.7-1)/(1-0.15)
    = 300% cap, same peak gate as 2.4 at ramp width 0.3 --
    narrower ramp, peak unchanged (swept 2026-12-26) */
#endif
#define HOLD_MAX 0.5
#define SLOW_FLOOR 0.40
#ifndef NUC_W
#define NUC_W 20.0
#endif
#ifndef UPW
#define UPW 0.05
#endif
#ifndef UPW_CAP
#define UPW_CAP 5.0
#endif
#ifndef TRANS_HI
#define TRANS_HI 0.295 /* inside 0.30 verdict cap */
#endif
#ifndef MAND_W
#define MAND_W 8.0
#endif
#ifndef ROUNDS
#define ROUNDS 14
#endif
#ifndef HINGE_P
#define HINGE_P 2.0
#endif
#ifndef RHO_V
#define RHO_V 60.0
#endif

typedef struct {
    int word_idx, syllable, nucleus, vowel, syl_onset;
    char word[64], phoneme[16], grapheme[16];
    double ss, se, ts, te;          /* phoneme song/take start,end */
    double wss, wse, wts, wte;      /* word song/take start,end */
} Phon;

typedef struct {
    double take, song, target; /* target=true phoneme song time;
        song=initial guess (borrow-shifted); solver aims at target */
    char label[96];
    int type; /* 0 syllable 1 gap 2 hold 3 cut */
    char policy[96];
    int mandatory;
    int nucleus;
} Anchor;

static Phon P[MAXP];
static int NP;
static Anchor A[MAXA];
static int NA;
static double scene_start, scene_end, take_dur, align_frac = 1.0;
static int fps = 24;

static double clampd(double v, double lo, double hi) {
    return v < lo ? lo : v > hi ? hi : v;
}
static void die(const char *m) { fprintf(stderr, "splice_plan: %s\n", m); exit(2); }

static void add_anchor(double take, double song, const char *label,
                       int type, const char *policy, int mandatory) {
    if (NA >= MAXA) die("too many anchors");
    A[NA].take = take; A[NA].song = song; A[NA].target = song; A[NA].type = type;
    A[NA].mandatory = mandatory; A[NA].nucleus = 0;
    snprintf(A[NA].label, sizeof A[NA].label, "%s", label);
    snprintf(A[NA].policy, sizeof A[NA].policy, "%s", policy);
    NA++;
}

/* ---- gap planning: time morph only, tail + phrase borrow ---- */
static double borrow_cap(double syl_song, double syl_take) {
    double c = syl_song - syl_take / 3.0;
    double c2 = syl_song - 0.08;
    if (c2 < c) c = c2;
    return c > 0 ? c : 0;
}

/* Append gap-start anchor for dead span take0..take1 -> song0..song1.
 * Returns borrow_next (onset delay, capped 60ms). */
static double plan_gap(double take0, double song0, double take1,
                       double song1, const char *label,
                       double prev_syl_song, double prev_syl_take,
                       double next_syl_song, double next_syl_take) {
    double sg = song1 - song0, tg = take1 - take0;
    if (sg < GAP_MIN && tg < GAP_MIN) {
        double secant = sg > 0.001 ? tg / sg : 1e18;
        if (secant >= GAP_LO && secant <= GAP_HI) {
            add_anchor(take0, song0, label, 0, "transition", 1);
            return 0;
        }
    }
    double borrow = 0, borrow_next = 0, phrase = 0;
    if (tg >= 0.01 && sg < tg / GAP_HI) {
        double need = tg / GAP_HI - sg;
        /* phrase borrow: ramp-shift previous phrase anchors */
        int j = NA;
        while (j > 0 && NA - j < 24) {
            Anchor *prev = &A[j - 1];
            if (prev->type == 1 && j < NA &&
                (A[j].take - prev->take >= GAP_MIN ||
                 A[j].song - prev->song >= GAP_MIN)) break;
            j--;
        }
        int span = NA - j;
        if (span >= 3 && need > borrow_cap(prev_syl_song, prev_syl_take) + 0.02) {
            double phrase_dur = song0 - A[j].song;
            double cap = 0.30;
            if (phrase_dur > 0.01) {
                for (int k = j; k < NA; k++) {
                    double ta = A[k].take, sa = A[k].song;
                    double tb = (k + 1 < NA) ? A[k + 1].take : take0;
                    double sb = (k + 1 < NA) ? A[k + 1].song : song0;
                    if (sb - sa > 0.01) {
                        double head = phrase_dur *
                            (1.0 - (tb - ta) / (3.0 * (sb - sa)));
                        if (head < cap) cap = head;
                    }
                }
                if (cap < 0) cap = 0;
                phrase = need < cap ? need : cap;
                if (phrase >= 0.02) {
                    double base = A[j].song;
                    for (int k = j; k < NA; k++)
                        A[k].song -= phrase * (A[k].song - base) / phrase_dur;
                } else phrase = 0;
            }
        }
        double tail_cap = borrow_cap(prev_syl_song, prev_syl_take);
        if (phrase >= 0.02 && NA > 0) {
            double dx0 = song0 - A[NA - 1].song;
            double dy0 = take0 - A[NA - 1].take;
            double phrase_dur = song0 - A[j].song;
            if (phrase_dur > 0.01) {
                double rem = dx0 * (1.0 - phrase / phrase_dur) - dy0 / 3.0;
                if (rem < tail_cap) tail_cap = rem > 0 ? rem : 0;
            }
        }
        borrow = need - phrase;
        if (borrow > tail_cap) borrow = tail_cap;
        if (borrow < 0) borrow = 0;
        double ncap = borrow_cap(next_syl_song, next_syl_take);
        if (ncap > 0.06) ncap = 0.06;
        borrow_next = need - phrase - borrow;
        if (borrow_next > ncap) borrow_next = ncap;
        if (borrow_next < 0) borrow_next = 0;
        borrow += phrase;
    }
    double denom = sg + borrow + borrow_next;
    double secant = denom > 0.001 ? tg / denom : 1e18;
    /* neighbour-stretch: merged prev syllable + dead span in band */
    if (prev_syl_song > 0 && NA > 0 && A[NA - 1].type == 0 &&
        (sg > tg ? sg : tg) >= GAP_MIN &&
        (tg < 0.01 || secant < GAP_LO || secant > GAP_HI)) {
        /* merged span must be the segment the solver actually
         * sees (last anchor -> next onset), not syllable+gap:
         * syllable check swallowed 1.86s song gaps with no take
         * footage (MV-22 S25) and left no hold/gap anchor */
        double merged = ((take1 - A[NA - 1].take) /
                         (song1 - A[NA - 1].target));
        if (merged >= 0.25 && merged <= 3.0) {
            strncat(A[NA - 1].policy, "+neighbour-stretch",
                    sizeof A[NA - 1].policy - strlen(A[NA - 1].policy) - 1);
            return 0;
        }
    }
    if (tg < 0.01) {
        add_anchor(take0, song0, label, 2, "hold-no-footage", 1);
        return 0;
    }
    const char *policy = "direct";
    if (borrow > 0.001 && borrow_next > 0.001) policy = "morph-borrow-both";
    else if (borrow_next > 0.001) policy = "morph-borrow-next";
    else if (borrow > 0.001) policy = "morph-borrow";
    else if (secant > 1.18) policy = "morph-fast";
    else if (secant < 0.85) policy = "morph-slow";
    char pol[96];
    snprintf(pol, sizeof pol, "%s%s", policy,
             phrase >= 0.02 ? "+phrase-borrow" : "");
    if (denom <= 0.001) return 0; /* collapse: prev segment stretches */
    add_anchor(take0, song0 - borrow, label, 1, pol, 1);
    A[NA - 1].target = song0; /* borrow is a guess, not the truth */
    return borrow_next;
}


/* ---- constrained warp solver (fix-all, 2026-12-26) ----
 * Exact interpolation through every phoneme endpoint makes
 * speed spikes on tiny phonemes (20ms FA frame vs 80ms song
 * = 400% BAD) even when a warp exists that is in-band
 * everywhere AND within the phoneme error budget.  Solve:
 *   min sum w_i (x_i - target_i)^2
 *   s.t. lo_i <= x_{i+1}-x_i <= hi_i   (speed band per type)
 * x = anchor song positions, take positions fixed.  This
 * redistributes dead time / duration mismatch across the
 * WHOLE scene (phrase borrow is the special case), every
 * phoneme beginning+endpoint still anchored, shifts are
 * phoneme error and gate-measured below.  ADMM with a
 * tridiagonal solve; deterministic.  Infeasible scenes keep
 * residual BAD segments -- gate unchanged, never loosened. */
static double solver_max_shift_ms, solver_residual_ms;
static double nucleus_min_possible_ms; /* impossibility certificate */
static double budget_scale_min, nucleus_scale_min; /* min scale on gate budgets
    (nucleus 150ms, other syllable anchors 120ms) for which an
    in-band warp exists at all; >1 = proven impossible at gate
    budgets for the anchor set, <=1 = solver must find it */
/* exact chain feasibility: x_i in [t_i-B_i*scale, t_i+B_i*scale]
 * and lo_i <= x_{i+1}-x_i <= hi_i; fills tightened L/U */
static int box_feasible(const double *t, const double *lo,
                        const double *hi, int n, const double *B,
                        double scale, double *L, double *U) {
    int feas = 1;
    L[0] = U[0] = t[0];
    for (int i = 0; i + 1 < n; i++) {
        L[i + 1] = L[i] + lo[i]; U[i + 1] = U[i] + hi[i];
        double bl = t[i + 1] - B[i + 1] * scale;
        double bu = t[i + 1] + B[i + 1] * scale;
        if (bl > L[i + 1]) L[i + 1] = bl;
        if (bu < U[i + 1]) U[i + 1] = bu;
        if (L[i + 1] > U[i + 1] + 1e-12) feas = 0;
    }
    for (int i = n - 2; i >= 0; i--) {
        double nl = L[i + 1] - hi[i], nu = U[i + 1] - lo[i];
        if (nl > L[i]) L[i] = nl;
        if (nu < U[i]) U[i] = nu;
        if (L[i] > U[i] + 1e-12) feas = 0;
    }
    return feas;
}
static double box_scale(const double *t, const double *lo,
                        const double *hi, int n, const double *B,
                        double *L, double *U) {
    double lo_s = 0, hi_s = 20;
    for (int it = 0; it < 40; it++) {
        double mid = (lo_s + hi_s) / 2;
        if (box_feasible(t, lo, hi, n, B, mid, L, U)) hi_s = mid;
        else lo_s = mid;
    }
    return hi_s;
}
static void constrained_warp(void) {
    int n = NA, m = NA - 1;
    if (n < 3) return;
    static double t[MAXA], w[MAXA], x[MAXA], lo[MAXA], hi[MAXA];
    static double z[MAXA], u[MAXA];
    for (int i = 0; i < n; i++) {
        t[i] = A[i].target; x[i] = A[i].song;
        w[i] = (A[i].type == 1 || A[i].type == 2) ? 0.5 : A[i].nucleus ? NUC_W :
               A[i].mandatory ? MAND_W : 1.0;
    }
    w[0] = w[n - 1] = 1e6; /* scene boundaries fixed */
    for (int i = 0; i < m; i++) {
        double dy = A[i + 1].take - A[i].take;
        if (dy < 0) dy = 0;
        if (A[i].type == 1) { lo[i] = dy / GAP_HI; hi[i] = dy / GAP_LO; }
        else if (A[i].type == 2) { lo[i] = 0; hi[i] = HOLD_MAX - 0.005; }
        else if (A[i].type == 3) { lo[i] = 0; hi[i] = 1e9; }
        else { lo[i] = dy / 3.0; hi[i] = dy / 0.25; }
        /* tiny-take transition (word-final nucleus end -> gap
         * anchor, borrow-shifted): 0-20ms of footage over up to
         * 300ms is a slow transition (SLERM), not a syllable
         * speed -- syllable band made it BAD by construction */
        if (dy < 0.02 && A[i].type == 0) { lo[i] = 0; hi[i] = TRANS_HI; }
        if (hi[i] < lo[i]) hi[i] = lo[i];
        z[i] = clampd(t[i + 1] - t[i], lo[i], hi[i]);
        u[i] = 0;
    }
    /* Impossibility certificate: feasible interval per anchor
     * from speed-band segment bounds + fixed scene ends
     * (forward/backward propagation).  If a nucleus target lies
     * outside its interval, NO in-band warp can place it closer
     * than that distance -- take proven impossible for that
     * phoneme, measured, not asserted.  Alternate take or
     * coverage is then the only route (fix_whole_mv). */
    {
        static double L[MAXA], U[MAXA];
        L[0] = U[0] = t[0];
        for (int i = 0; i < m; i++) {
            L[i + 1] = L[i] + lo[i]; U[i + 1] = U[i] + hi[i];
        }
        double bl = t[n - 1], bu = t[n - 1];
        if (bl > L[n - 1]) L[n - 1] = bl;
        if (bu < U[n - 1]) U[n - 1] = bu;
        for (int i = m - 1; i >= 0; i--) {
            double nl = L[i + 1] - hi[i], nu = U[i + 1] - lo[i];
            if (nl > L[i]) L[i] = nl;
            if (nu < U[i]) U[i] = nu;
        }
        nucleus_min_possible_ms = 0;
        for (int i = 0; i < n; i++) if (A[i].nucleus) {
            double d = t[i] < L[i] ? L[i] - t[i] :
                       t[i] > U[i] ? t[i] - U[i] : 0;
            if (d * 1000 > nucleus_min_possible_ms)
                nucleus_min_possible_ms = d * 1000;
        }
    }
    const double rho = RHO_V;
    static double a_[MAXA], b_[MAXA], c_[MAXA], d_[MAXA], cp[MAXA], dp[MAXA];
    static double base_w[MAXA];
    for (int i = 0; i < n; i++) base_w[i] = w[i];
    /* Gate-aware minimax rounds (2026-12-26 fix-all): the hard
     * gate is MAX nucleus error + p90, so the old IRLS robust
     * down-weighting was exactly wrong -- it let one nucleus
     * absorb 240-660ms while p90 stayed 0 and the scene
     * rejected on that single sacrificed anchor.  Instead
     * UP-weight anchors by squared shift (p-norm/minimax
     * approximation): error spreads across neighbours within
     * the speed band until no nucleus exceeds budget or the
     * band proves it impossible (certificate below).  Nucleus
     * anchors carry 20x base weight; up-weighting is normalized
     * by gate budget (nucleus 150ms, other 120ms), cap 5x, and
     * gap/hold anchors never upweight (their shift is not
     * phoneme error).  Swept on cached MV-22/MV-24 splice
     * inputs 2026-12-26: stronger minimax regresses PASS. */
    for (int round = 0; round < ROUNDS; round++) {
    for (int it = 0; it < 8000; it++) {
        for (int i = 0; i < n; i++) {
            double diag = w[i] + rho * ((i > 0) + (i < m));
            double rhs = w[i] * t[i];
            if (i > 0) rhs += rho * (z[i - 1] - u[i - 1]);
            if (i < m) rhs -= rho * (z[i] - u[i]);
            a_[i] = i > 0 ? -rho : 0;
            b_[i] = diag;
            c_[i] = i < m ? -rho : 0;
            d_[i] = rhs;
        }
        /* Thomas algorithm */
        cp[0] = c_[0] / b_[0]; dp[0] = d_[0] / b_[0];
        for (int i = 1; i < n; i++) {
            double den = b_[i] - a_[i] * cp[i - 1];
            cp[i] = i < n - 1 ? c_[i] / den : 0;
            dp[i] = (d_[i] - a_[i] * dp[i - 1]) / den;
        }
        x[n - 1] = dp[n - 1];
        for (int i = n - 2; i >= 0; i--) x[i] = dp[i] - cp[i] * x[i + 1];
        double pres = 0;
        for (int i = 0; i < m; i++) {
            double dx = x[i + 1] - x[i];
            double zn = clampd(dx + u[i], lo[i], hi[i]);
            u[i] += dx - zn;
            if (fabs(dx - zn) > pres) pres = fabs(dx - zn);
            z[i] = zn;
        }
        if (pres < 1e-9) break;
    }
    for (int i = 1; i + 1 < n; i++) {
        if (A[i].type == 1 || A[i].type == 2) continue; /* gap/hold
            anchor shift is not phoneme error; never upweight */
        double sh = fabs(x[i] - t[i]);
        double budget = A[i].nucleus ? 0.15 : 0.12; /* gate budgets */
        double r = sh / budget;
        double mult = 1.0 + UPW * pow(r, HINGE_P);
        if (mult > UPW_CAP) mult = UPW_CAP;
        w[i] = base_w[i] * mult;
    }
    }
    /* Budget-box feasibility (certificate v2 + construction):
     * anchor boxes at gate budgets + segment bounds; interval
     * propagation on the chain is exact.  The old certificate
     * only asked if ONE nucleus could be exact ignoring every
     * other anchor, so it read 0 on scenes no warp can pass.
     * budget_scale_min: all syllable anchors in budget.
     * nucleus_scale_min: nucleus anchors only (gate is MAX
     * nucleus; p90 gives consonant slack) -- >1 proves no
     * in-band warp meets the nucleus budget on this anchor set.
     * If the nucleus box is feasible but LSQ violates it,
     * construct the feasible warp nearest the LSQ solution. */
    {
        static double L[MAXA], U[MAXA], B[MAXA], xc[MAXA];
        for (int i = 0; i < n; i++)
            B[i] = (i == 0 || i == n - 1) ? 0 :
                   (A[i].type == 1 || A[i].type == 2) ? 1e9 :
                   A[i].nucleus ? 0.148 : 0.118;
        budget_scale_min = box_scale(t, lo, hi, n, B, L, U);
        for (int i = 0; i < n; i++)
            if (!A[i].nucleus && i && i + 1 < n) B[i] = 1e9;
        nucleus_scale_min = box_scale(t, lo, hi, n, B, L, U);
        if (box_feasible(t, lo, hi, n, B, 1.0, L, U)) {
            xc[0] = t[0];
            for (int i = 1; i < n; i++) {
                double a = L[i] > xc[i-1]+lo[i-1] ? L[i] : xc[i-1]+lo[i-1];
                double b = U[i] < xc[i-1]+hi[i-1] ? U[i] : xc[i-1]+hi[i-1];
                xc[i] = clampd(x[i], a, b);
            }
            double nuc_old = 0, exc_old = 0, exc_new = 0;
            for (int i = 1; i + 1 < n; i++) {
                if (A[i].type == 1 || A[i].type == 2) continue;
                double bud = A[i].nucleus ? 0.148 : 0.118;
                double eo = fabs(x[i]-t[i]) - bud;
                double en = fabs(xc[i]-t[i]) - bud;
                if (A[i].nucleus && eo > nuc_old) nuc_old = eo;
                if (eo > 0) exc_old += eo;
                if (en > 0) exc_new += en;
            }
            if (nuc_old > 0 && exc_new <= exc_old)
                for (int i = 0; i < n; i++) x[i] = xc[i];
        }
    }
    solver_max_shift_ms = 0; solver_residual_ms = 0;
    for (int i = 0; i < n; i++) {
        double sh = fabs(x[i] - t[i]) * 1000;
        if (sh > solver_max_shift_ms) solver_max_shift_ms = sh;
        if (sh > 1.0 && A[i].type == 0)
            strncat(A[i].policy, "+solver",
                    sizeof A[i].policy - strlen(A[i].policy) - 1);
        A[i].song = x[i];
    }
    for (int i = 0; i < m; i++) {
        double dx = x[i + 1] - x[i];
        double r = dx < lo[i] ? lo[i] - dx : dx > hi[i] ? dx - hi[i] : 0;
        if (r * 1000 > solver_residual_ms) solver_residual_ms = r * 1000;
    }
}

/* marginal 300-345% syllable: <=45ms endpoint shift, gate-counted */
static double seg_speed(int i) {
    double dx = A[i + 1].song - A[i].song;
    double dy = A[i + 1].take - A[i].take;
    return dx > 0.001 ? dy / dx : 1e18;
}
static void marginal_shift(void) {
    for (int i = 0; i + 1 < NA; i++) {
        if (A[i].type != 0) continue;
        double sp = seg_speed(i);
        if (sp <= 3.0 || sp > 3.45) continue;
        double dy = A[i + 1].take - A[i].take;
        double dx = A[i + 1].song - A[i].song;
        double delta = ceil((dy / 3.0 - dx) * 1000.0) / 1000.0;
        if (delta <= 0.001 || delta > 0.045) continue;
        int moved = 0;
        if (i + 2 < NA) {
            double ndx = A[i + 2].song - (A[i + 1].song + delta);
            double ndy = A[i + 2].take - A[i + 1].take;
            double nsp = ndx > 0.005 ? ndy / ndx : 1e18;
            double lo = A[i + 1].type == 1 ? GAP_LO : 0.25;
            double hi = A[i + 1].type == 1 ? GAP_HI : 3.0;
            double osp = seg_speed(i + 1);
            int hold_ok = A[i + 1].type != 2 || ndx <= HOLD_MAX - 0.005;
            if (hold_ok && ((nsp >= lo && nsp <= hi) || osp < lo || osp > hi)) {
                A[i + 1].song += delta; moved = 1;
            }
        }
        if (!moved && i > 0) {
            double pdx = (A[i].song - delta) - A[i - 1].song;
            double pdy = A[i].take - A[i - 1].take;
            double psp = pdx > 0.005 ? pdy / pdx : 1e18;
            if (psp >= 0.25 && psp <= 3.0) { A[i].song -= delta; moved = 1; }
        }
        if (moved)
            strncat(A[i].policy, "+marginal-shift",
                    sizeof A[i].policy - strlen(A[i].policy) - 1);
    }
}

/* gap plateau ramp (same shape as syl_warp) */
static double smootherstep_int(double t) {
    if (t <= 0) return 0;
    if (t >= 1) return 0.5;
    double t2 = t * t;
    return t2 * t2 * t2 - 3 * t2 * t2 * t + 2.5 * t2 * t2;
}
#ifndef GAP_RAMP_W
#define GAP_RAMP_W 0.15 /* was 0.3; see GAP_HI peak note */
#endif
static double gap_bump_int(double u) {
    if (u <= 0) return 0;
    if (u >= 1) return 1 - GAP_RAMP_W;
    if (u < GAP_RAMP_W) return GAP_RAMP_W * smootherstep_int(u / GAP_RAMP_W);
    if (u > 1 - GAP_RAMP_W)
        return (1 - GAP_RAMP_W) - GAP_RAMP_W * smootherstep_int((1 - u) / GAP_RAMP_W);
    return GAP_RAMP_W * 0.5 + (u - GAP_RAMP_W);
}
/* Monotone cubic (Fritsch-Carlson) warp, 2026-12-26 jitter
 * verdict: piecewise-linear warp jumps velocity at EVERY
 * phoneme anchor (50%->300%->50% in adjacent segments) --
 * that velocity discontinuity IS the jitter, even with
 * unique interpolated frames. Cubic Hermite through the
 * same anchors (endpoints exact, sync unchanged) with
 * FC-limited node slopes: speed is continuous, warp stays
 * monotone (secants >= 0), gap segments keep their plateau
 * ramp shape blended to the cubic node slopes at the edges
 * via the same Hermite basis on the gap secant. Hold /
 * near-zero-secant segments (song gap, no take footage)
 * freeze by construction -- replaced with a time-morph
 * excursion: sin^2 bump into adjacent sustain footage and
 * back, derivative zero at both anchors, peak speed
 * pi*A/h <= ~50%, continuous position AND velocity, no
 * freeze, no jump, no fade, endpoints exact. */
static double node_slope[MAXA];
static double seg_alpha[MAXA]; /* cubic blend cap: peak speed */
static void compute_slopes(void) {
    static double d[MAXA];
    for (int i = 0; i + 1 < NA; i++) {
        double h = A[i + 1].song - A[i].song;
        d[i] = h > 1e-9 ? (A[i + 1].take - A[i].take) / h : 0;
        if (d[i] < 0) d[i] = 0;
    }
    node_slope[0] = NA > 1 ? d[0] : 0;
    node_slope[NA - 1] = NA > 1 ? d[NA - 2] : 0;
    for (int i = 1; i + 1 < NA; i++) {
        if (d[i - 1] <= 0 || d[i] <= 0) { node_slope[i] = 0; continue; }
        double h0 = A[i].song - A[i - 1].song;
        double h1 = A[i + 1].song - A[i].song;
        double w1 = 2 * h1 + h0, w2 = h1 + 2 * h0;
        node_slope[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
    }
    for (int i = 0; i < NA; i++)
        if (node_slope[i] > 3.0) node_slope[i] = 3.0;
    /* FC limiter: alpha,beta <= 3 keeps monotonicity */
    for (int i = 0; i + 1 < NA; i++) {
        if (d[i] <= 0) { node_slope[i] = 0; node_slope[i + 1] = 0; continue; }
        double a = node_slope[i] / d[i], b = node_slope[i + 1] / d[i];
        double q = a * a + b * b;
        if (q > 9) {
            double tau = 3 / sqrt(q);
            node_slope[i] *= tau; node_slope[i + 1] *= tau;
        }
    }
    /* Blend cubic toward linear per segment so instantaneous
     * speed never exceeds 315% (cubic overshoot on a 300%
     * secant with low node slopes peaks ~450%: frame-drop
     * pop) and never troughs under 55% of secant. Endpoints
     * exact at any alpha. */
    for (int i = 0; i + 1 < NA; i++) {
        double qmax = 0, qmin = 1e18;
        for (int k = 0; k <= 16; k++) {
            double u = k / 16.0;
            double q = 6 * u * (1 - u) * d[i]
                     + (3 * u * u - 4 * u + 1) * node_slope[i]
                     + (3 * u * u - 2 * u) * node_slope[i + 1];
            if (q > qmax) qmax = q;
            if (q < qmin) qmin = q;
        }
        double alpha = 1;
        if (qmax > 3.15 && qmax > d[i]) {
            double a2 = (3.15 - d[i]) / (qmax - d[i]);
            if (a2 < alpha) alpha = a2;
        }
        double floor_q = 0.55 * d[i];
        if (qmin < floor_q && d[i] > qmin) {
            double a2 = (d[i] - floor_q) / (d[i] - qmin);
            if (a2 < alpha) alpha = a2;
        }
        seg_alpha[i] = alpha < 0 ? 0 : alpha;
    }
}
static double warp_take_at(double song_t) {
    int i = 0;
    while (i + 2 < NA && A[i + 1].song <= song_t) i++;
    if (i + 1 >= NA) return A[NA - 1].take;
    double h = A[i + 1].song - A[i].song;
    if (h <= 0) return A[i + 1].take;
    double u = clampd((song_t - A[i].song) / h, 0, 1);
    double dy = A[i + 1].take - A[i].take;
    double secant = dy / h;
    if (A[i].type == 1 && secant > 0.10) {
        double edge = secant >= 1.0 ? 1.0 :
                      (1.6 * secant < 1.0 ? 1.6 * secant : 1.0);
        double peak = edge + (secant - edge) / (1 - GAP_RAMP_W);
        double shape = edge * u + (peak - edge) * gap_bump_int(u);
        return A[i].take + dy * shape / secant;
    }
    double u2 = u * u, u3 = u2 * u;
    double cubic = (2 * u3 - 3 * u2 + 1) * A[i].take
                + (u3 - 2 * u2 + u) * h * node_slope[i]
                + (-2 * u3 + 3 * u2) * A[i + 1].take
                + (u3 - u2) * h * node_slope[i + 1];
    double take = seg_alpha[i] * cubic
                + (1 - seg_alpha[i]) * (A[i].take + u * dy);
    if ((A[i].type == 2 || secant < 0.10) && h > 0.12) {
        /* hold excursion into sustain footage, back by anchor */
        double amp = 0.16 * h;
        if (amp > 0.09) amp = 0.09;
        double back = A[i].take, fwd = take_dur - A[i + 1].take;
        double dir = back >= amp ? -1 : (fwd >= amp ? 1 : 0);
        if (dir) {
            double sn = sin(3.141592653589793 * u);
            take += dir * amp * sn * sn;
        }
    }
    if (take < 0) take = 0;
    if (take > take_dur - 0.021) take = take_dur - 0.021;
    return take;
}
/* inverse: song time at which a take event appears (piecewise
 * linear over anchors; gap ramp inverted by bisection) */
static double song_at_take(double take_t) {
    int i = 0;
    while (i + 2 < NA && A[i + 1].take <= take_t) i++;
    if (i + 1 >= NA) return A[NA - 1].song;
    double lo = A[i].song, hi = A[i + 1].song;
    for (int it = 0; it < 60; it++) {
        double mid = (lo + hi) / 2;
        if (warp_take_at(mid) < take_t) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
}

static double endpoint_err_ms(double take_t, double target) {
    double lo = 1e18, hi = -1e18;
    for (int i = 0; i < NA; i++)
        if (fabs(A[i].take - take_t) < 0.0005) {
            if (A[i].song < lo) lo = A[i].song;
            if (A[i].song > hi) hi = A[i].song;
        }
    if (hi < lo) lo = hi = song_at_take(take_t);
    if (target < lo) return (lo - target) * 1000;
    if (target > hi) return (hi - target) * 1000;
    return 0;
}
static int cmp_double(const void *a, const void *b) {
    double x = *(const double *)a, y = *(const double *)b;
    return (x > y) - (x < y);
}
static double pct(double *v, int n, double q) {
    if (!n) return 0;
    qsort(v, n, sizeof(double), cmp_double);
    int k = (int)(q * n);
    if (k >= n) k = n - 1;
    return v[k];
}

int main(int argc, char **argv) {
    const char *in = NULL, *outdir = ".";
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--help")) {
            puts("usage: splice_plan phonemes.csv --song-start S --song-end E "
                 "--take-dur D [--align-frac F] [--fps N] --out-dir DIR");
            return 0;
        } else if (!strcmp(argv[i], "--song-start") && i + 1 < argc)
            scene_start = atof(argv[++i]);
        else if (!strcmp(argv[i], "--song-end") && i + 1 < argc)
            scene_end = atof(argv[++i]);
        else if (!strcmp(argv[i], "--take-dur") && i + 1 < argc)
            take_dur = atof(argv[++i]);
        else if (!strcmp(argv[i], "--align-frac") && i + 1 < argc)
            align_frac = atof(argv[++i]);
        else if (!strcmp(argv[i], "--fps") && i + 1 < argc)
            fps = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--out-dir") && i + 1 < argc)
            outdir = argv[++i];
        else if (argv[i][0] != '-') in = argv[i];
        else die("unknown option");
    }
    if (!in || scene_end <= scene_start || take_dur <= 0 ||
        fps < 1 || fps > 240) die("bad arguments (see --help)");
    FILE *f = fopen(in, "r");
    if (!f) die("cannot open input csv");
    char line[1024];
    if (!fgets(line, sizeof line, f)) die("empty input");
    while (fgets(line, sizeof line, f)) {
        if (line[0] == '\n' || line[0] == '#') continue;
        if (NP >= MAXP) die("too many phonemes");
        Phon *p = &P[NP];
        int got = sscanf(line,
            "%d,%63[^,],%15[^,],%15[^,],%d,%d,%d,%d,%lf,%lf,%lf,%lf,%lf,%lf,%lf,%lf",
            &p->word_idx, p->word, p->phoneme, p->grapheme, &p->syllable,
            &p->nucleus, &p->vowel, &p->syl_onset,
            &p->ss, &p->se, &p->ts, &p->te,
            &p->wss, &p->wse, &p->wts, &p->wte);
        if (got != 16) die("malformed phoneme row");
        if (!isfinite(p->ss + p->se + p->ts + p->te)) die("non-finite time");
        /* truncation clamp: context-pad FA can place endpoints
         * outside the scene window; clamp, never run backwards */
        p->ss = clampd(p->ss, scene_start, scene_end);
        p->se = clampd(p->se, scene_start, scene_end);
        p->wss = clampd(p->wss, scene_start, scene_end);
        p->wse = clampd(p->wse, scene_start, scene_end);
        p->ts = clampd(p->ts, 0, take_dur);
        p->te = clampd(p->te, 0, take_dur);
        p->wts = clampd(p->wts, 0, take_dur);
        p->wte = clampd(p->wte, 0, take_dur);
        NP++;
    }
    fclose(f);
    if (!NP) die("no phonemes");
    /* drop context words outside the scene window (FA context
     * pad hears the next scene's first word; anchoring it
     * collapses to zero duration at the boundary) */
    {
        int w = 0;
        for (int i = 0; i < NP; i++) {
            if (P[i].wss >= scene_end - 0.02 ||
                P[i].wse <= scene_start + 0.02) continue;
            P[w++] = P[i];
        }
        NP = w;
        if (!NP) die("no phonemes inside scene window");
    }
    /* endpoint tiling + sustain merge + final-nucleus floor */
    for (int i = 0; i < NP; i++) {
        if (i + 1 < NP && P[i + 1].word_idx == P[i].word_idx) {
            if (P[i + 1].ss > P[i].ss) P[i].se = P[i + 1].ss;
            if (P[i + 1].ts > P[i].ts) P[i].te = P[i + 1].ts;
        }
    }
    /* word list in order of first appearance */
    int words[MAXP], NW = 0;
    for (int i = 0; i < NP; i++)
        if (!i || P[i].word_idx != P[i - 1].word_idx) words[NW++] = i;
    for (int wi = 0; wi < NW; wi++) {
        int a = words[wi];
        int b = (wi + 1 < NW) ? words[wi + 1] : NP;
        /* word end never precedes last phoneme end */
        for (int i = a; i < b; i++) {
            if (P[i].se > P[a].wse) P[a].wse = P[i].se;
            if (P[i].te > P[a].wte) P[a].wte = P[i].te;
        }
        if (wi + 1 < NW) {
            int nxt = words[wi + 1];
            double sgap = P[nxt].wss - P[a].wse;
            double tgap = P[nxt].wts - P[a].wte;
            int vowel_final = strlen(P[a].word) <= 2 &&
                P[b - 1].vowel;
            /* symmetric sustain merge (keep in sync with
             * syllable_sync.merge_sustain_ends): long-gap merge
             * only when BOTH sides pause long at this boundary
             * (held vowel both sides).  One-sided long pause is
             * dead time; merging it faked a 1.04s take nucleus
             * vs 0.08s song nucleus (slopswap 2a 'No. First',
             * nucleus 489ms every reroll, solver wall). */
            int long_both = vowel_final &&
                sgap >= 0.30 && sgap <= 1.25 &&
                tgap >= 0.30 && tgap <= 1.25;
            if ((sgap > 0 && sgap < 0.30) || long_both) {
                P[a].wse = P[nxt].wss;
                P[b - 1].se = P[nxt].wss;
            }
            if ((tgap > 0 && tgap < 0.30) || long_both) {
                P[a].wte = P[nxt].wts;
                P[b - 1].te = P[nxt].wts;
            }
        }
        for (int i = a; i < b; i++) {
            P[i].wss = P[a].wss; P[i].wse = P[a].wse;
            P[i].wts = P[a].wts; P[i].wte = P[a].wte;
        }
    }
    /* ---- anchors ---- */
    double shift = 0;
    /* lead-in */
    {
        int a = words[0];
        double sg_lead = P[a].wss - scene_start;
        double lead_take0 = P[a].wts - sg_lead;
        if (lead_take0 < 0) lead_take0 = 0;
        if (sg_lead > 0.001 || P[a].wts - lead_take0 >= GAP_MIN) {
            double ns = 0, nt = 0;
            for (int i = a; i < NP && P[i].word_idx == P[a].word_idx; i++)
                if (P[i].syllable == 0) { ns = P[i].se; nt = P[i].te; }
            shift = plan_gap(lead_take0, scene_start, P[a].wts, P[a].wss,
                             "lead", 0, 0,
                             ns - P[a].wss, nt - P[a].wts);
        }
    }
    for (int wi = 0; wi < NW; wi++) {
        int a = words[wi];
        int b = (wi + 1 < NW) ? words[wi + 1] : NP;
        /* syllable onsets + phoneme endpoints, mandatory nucleus /
         * word-final; drop non-mandatory out-of-band endpoints */
        typedef struct { double take, song, target; char label[96]; int mand; int nuc; } Pt;
        Pt pts[256]; int npts = 0;
        int last_syl = -1;
        for (int i = a; i < b; i++) {
            if (P[i].syl_onset || P[i].syllable != last_syl) {
                last_syl = P[i].syllable;
                snprintf(pts[npts].label, 96, "%s", P[i].grapheme);
                pts[npts].take = P[i].ts;
                pts[npts].song = P[i].ss + (npts == 0 ? shift : 0);
                pts[npts].target = P[i].ss;
                pts[npts].mand = 1; pts[npts].nuc = P[i].nucleus; npts++;
            } else {
                snprintf(pts[npts].label, 96, "%s~%s",
                         P[i].grapheme, P[i].phoneme);
                pts[npts].take = P[i].ts; pts[npts].song = P[i].ss;
                pts[npts].target = P[i].ss;
                pts[npts].mand = P[i].nucleus; pts[npts].nuc = P[i].nucleus; npts++;
            }
            /* Word-final NUCLEUS endpoint anchored too (vowel-
             * final word): it previously relied on the gap
             * anchor, which borrow/neighbour-stretch can shift
             * or omit.  Consonant-final ends stay with the gap
             * anchor -- anchoring both creates a zero-take
             * segment the borrow shift makes BAD by construction
             * (measured: BAD 1-4/scene, PASS scenes regressed). */
            if (i != b - 1 || P[i].nucleus) {
                snprintf(pts[npts].label, 96, "%s~%s~end",
                         P[i].grapheme, P[i].phoneme);
                pts[npts].take = P[i].te; pts[npts].song = P[i].se;
                pts[npts].target = P[i].se;
                pts[npts].mand = P[i].nucleus;
                pts[npts].nuc = P[i].nucleus; npts++;
            }
            if (npts > 250) die("word too long");
        }
        /* spacing guard: endpoints >40ms from neighbours */
        Pt kept[256]; int nk = 0;
        for (int i = 0; i < npts; i++) {
            if (nk && (pts[i].take - kept[nk - 1].take <= 0.04 ||
                       pts[i].song - kept[nk - 1].song <= 0.04) &&
                !pts[i].mand)
                continue;
            kept[nk++] = pts[i];
        }
        /* drop non-mandatory endpoints with out-of-band segment */
        int changed = 1;
        while (changed) {
            changed = 0;
            for (int i = 0; i + 1 < nk; i++) {
                double dt = kept[i + 1].take - kept[i].take;
                double ds = kept[i + 1].song - kept[i].song;
                if (ds <= 0.001) continue;
                double sp = dt / ds;
                if (sp >= 0.30 && sp <= 2.6) continue;
                int drop = -1;
                if (!kept[i].mand) drop = i;
                else if (i + 1 < nk - 1 && !kept[i + 1].mand) drop = i + 1;
                if (drop >= 0) {
                    memmove(&kept[drop], &kept[drop + 1],
                            (nk - drop - 1) * sizeof(Pt));
                    nk--; changed = 1; break;
                }
            }
        }
        for (int i = 0; i < nk; i++) {
            add_anchor(kept[i].take, kept[i].song, kept[i].label,
                       0, "syllable", kept[i].mand);
            A[NA - 1].nucleus = kept[i].nuc;
            A[NA - 1].target = kept[i].target;
        }
        shift = 0;
        if (wi + 1 < NW) {
            int nxt = words[wi + 1];
            char lab[96];
            snprintf(lab, sizeof lab, "%s-end", P[a].word);
            /* prev/next syllable durations for borrow caps */
            double ps_s = 0, ps_t = 0, ns_s = 0, ns_t = 0;
            int last_syll = P[b - 1].syllable;
            for (int i = a; i < b; i++)
                if (P[i].syllable == last_syll && P[i].syl_onset) {
                    ps_s = P[a].wse - P[i].ss; ps_t = P[a].wte - P[i].ts;
                }
            int nb = (wi + 2 < NW) ? words[wi + 2] : NP;
            for (int i = nxt; i < nb; i++)
                if (P[i].syllable == 0) { ns_s = P[i].se; ns_t = P[i].te; }
            shift = plan_gap(P[a].wte, P[a].wse, P[nxt].wts, P[nxt].wss,
                             lab, ps_s, ps_t,
                             ns_s - P[nxt].wss, ns_t - P[nxt].wts);
        }
    }
    /* tail */
    {
        int a = words[NW - 1];
        double tail = scene_end - P[a].wse;
        double take_tail = take_dur - P[a].wte;
        if (take_tail < 0) take_tail = 0;
        double take1 = P[a].wte + (take_tail < tail * GAP_HI
                                   ? take_tail : tail * GAP_HI);
        if (tail >= GAP_MIN || take1 - P[a].wte >= GAP_MIN) {
            char lab[96];
            snprintf(lab, sizeof lab, "%s-end", P[a].word);
            plan_gap(P[a].wte, P[a].wse, take1, scene_end, lab,
                     P[a].wse - P[a].ss, P[a].wte - P[a].ts, 0, 0);
            add_anchor(take1, scene_end, "end", 0, "end", 1);
        } else {
            double end_take = P[a].wte;
            /* final sustain at natural speed from last onset */
            double natural = P[NP - 1].ts + (scene_end - P[NP - 1].ss);
            if (natural > end_take) end_take = natural;
            if (end_take > take_dur) end_take = take_dur;
            add_anchor(end_take, scene_end, "end", 0, "end", 1);
        }
    }
    /* dedupe exact duplicates; enforce monotonic (clamp, loudly) */
    {
        int w = 0;
        for (int i = 0; i < NA; i++) {
            if (w && fabs(A[i].take - A[w - 1].take) < 0.001 &&
                fabs(A[i].song - A[w - 1].song) < 0.001) {
                if (A[i].type == 0) {
                    /* merge, never drop nucleus/mandatory flag:
                     * word-final nucleus end coinciding with next
                     * onset lost its nucleus weight+box (S24) */
                    int nuc = A[w - 1].nucleus || A[i].nucleus;
                    int mand = A[w - 1].mandatory || A[i].mandatory;
                    double tgt = A[w - 1].nucleus && !A[i].nucleus
                                 ? A[w - 1].target : A[i].target;
                    A[w - 1] = A[i];
                    A[w - 1].nucleus = nuc; A[w - 1].mandatory = mand;
                    A[w - 1].target = tgt;
                }
                continue;
            }
            A[w++] = A[i];
        }
        NA = w;
        for (int i = 1; i < NA; i++) {
            if (A[i].song < A[i - 1].song) A[i].song = A[i - 1].song;
            if (A[i].take < A[i - 1].take) A[i].take = A[i - 1].take;
        }
    }
    constrained_warp();
    marginal_shift();
    /* last real take frame sits at take_dur-1/fps: anchors at
     * take_dur clamp-freeze the render tail (MV-22 S06 run 12) */
    for (int i = 0; i < NA; i++)
        if (A[i].take > take_dur - 0.021) A[i].take = take_dur - 0.021;
    compute_slopes();
    /* ---- segments + verdicts ---- */
    char path[1024];
    snprintf(path, sizeof path, "%s/anchors.csv", outdir);
    FILE *fa = fopen(path, "w"); if (!fa) die("cannot write anchors");
    fprintf(fa, "# take_s,song_s,label,type\n");
    for (int i = 0; i < NA; i++)
        fprintf(fa, "%.4f,%.4f,%s,%s\n", A[i].take, A[i].song,
                A[i].label,
                A[i].type == 1 ? "gap" : A[i].type == 2 ? "hold" :
                A[i].type == 3 ? "cut" : "syllable");
    fclose(fa);
    snprintf(path, sizeof path, "%s/segments.csv", outdir);
    FILE *fs = fopen(path, "w"); if (!fs) die("cannot write segments");
    fprintf(fs, "label,type,policy,song0,song1,take0,take1,speed_pct,verdict\n");
    int bad_syl = 0, bad_gap = 0;
    for (int i = 0; i + 1 < NA; i++) {
        double dx = A[i + 1].song - A[i].song;
        double dy = A[i + 1].take - A[i].take;
        double sp = dx > 0.001 ? dy / dx : 0;
        const char *verdict;
        if (A[i].type == 3) { verdict = "BAD-GAP jump cut"; bad_gap++; }
        else if (A[i].type == 2) {
            verdict = dx <= HOLD_MAX ? "ok" : "BAD-GAP hold>0.5s";
            if (dx > HOLD_MAX) bad_gap++;
        } else if (A[i].type == 1) {
            if (sp < GAP_LO - 0.005 || sp > GAP_HI + 0.005) {
                verdict = "BAD-GAP time-morph secant out of band"; bad_gap++;
            } else verdict = (sp >= 0.85 && sp <= 1.18) ? "ok" : "ok (time-morph)";
        } else {
            if (dy < 0.02 && dx <= 0.30) verdict = "ok (transition)";
            else {
                verdict = (sp >= 0.245 && sp <= 3.005) ? "ok" : "BAD-SYLLABLE";
                if (sp < 0.245 || sp > 3.005) bad_syl++;
            }
        }
        char slow[64] = "";
        if (sp > 0 && sp < SLOW_FLOOR && verdict[0] == 'o')
            snprintf(slow, sizeof slow, " SLOW-%s under 40%% floor (SLERM render)",
                     A[i].type == 0 ? "SYLLABLE" : "GAP");
        fprintf(fs, "%s,%s,%s,%.3f,%.3f,%.3f,%.3f,%.1f,%s%s\n",
                A[i].label,
                A[i].type == 1 ? "gap" : A[i].type == 2 ? "hold" :
                A[i].type == 3 ? "cut" : "syllable",
                A[i].policy, A[i].song, A[i + 1].song,
                A[i].take, A[i + 1].take, sp * 100, verdict, slow);
    }
    fclose(fs);
    /* ---- framemap ---- */
    snprintf(path, sizeof path, "%s/framemap.csv", outdir);
    FILE *fm = fopen(path, "w"); if (!fm) die("cannot write framemap");
    fprintf(fm, "# song_s,take_s,speed_pct\n");
    double prev_take = -1;
    int frames = (int)llround((scene_end - scene_start) * fps);
    for (int fr = 0; fr <= frames; fr++) {
        double song_t = scene_start + (double)fr / fps;
        if (song_t > scene_end) song_t = scene_end;
        double take_t = warp_take_at(song_t);
        double sp = prev_take < 0 ? 100.0
                    : (take_t - prev_take) * fps * 100.0;
        fprintf(fm, "%.4f,%.4f,%.1f\n", song_t, take_t, sp);
        prev_take = take_t;
    }
    fclose(fm);
    /* ---- phoneme endpoint errors + hard gate ---- */
    snprintf(path, sizeof path, "%s/phoneme_errors.csv", outdir);
    FILE *fe = fopen(path, "w"); if (!fe) die("cannot write errors");
    fprintf(fe, "word,phoneme,syllable,nucleus,song_start,song_end,"
                "take_start,take_end,start_err_ms,end_err_ms\n");
    static double errs[MAXP * 2], nuc[MAXP * 2];
    int ne = 0, nn = 0;
    for (int i = 0; i < NP; i++) {
        double e0 = endpoint_err_ms(P[i].ts, P[i].ss);
        double e1 = endpoint_err_ms(P[i].te, P[i].se);
        errs[ne++] = fabs(e0); errs[ne++] = fabs(e1);
        if (P[i].nucleus) { nuc[nn++] = fabs(e0); nuc[nn++] = fabs(e1); }
        fprintf(fe, "%s,%s,%d,%d,%.3f,%.3f,%.3f,%.3f,%+.0f,%+.0f\n",
                P[i].word, P[i].phoneme, P[i].syllable, P[i].nucleus,
                P[i].ss, P[i].se, P[i].ts, P[i].te, e0, e1);
    }
    fclose(fe);
    double med = pct(errs, ne, 0.5), p90 = pct(errs, ne, 0.9);
    double nuc_max = 0;
    for (int i = 0; i < nn; i++) if (nuc[i] > nuc_max) nuc_max = nuc[i];
    int bad = bad_syl + bad_gap;
    int pass = !bad && align_frac >= 0.80 && med <= 60 && p90 <= 120 &&
               nn > 0 && nuc_max <= 150;
    snprintf(path, sizeof path, "%s/gate.json", outdir);
    FILE *fg = fopen(path, "w"); if (!fg) die("cannot write gate");
    fprintf(fg, "{\"pass\": %s, \"bad_syllable\": %d, \"bad_gap\": %d, "
                "\"align_frac\": %.3f, \"phon_median_ms\": %.0f, "
                "\"phon_p90_ms\": %.0f, \"nucleus_max_ms\": %.0f, "
                "\"n_phonemes\": %d, \"anchors\": %d, "
                "\"solver_max_shift_ms\": %.0f, \"solver_residual_ms\": %.0f, "
                "\"nucleus_min_possible_ms\": %.0f, \"budget_scale_min\": %.3f, \"nucleus_scale_min\": %.3f}\n",
            pass ? "true" : "false", bad_syl, bad_gap, align_frac,
            med, p90, nuc_max, NP, NA,
            solver_max_shift_ms, solver_residual_ms,
            nucleus_min_possible_ms, budget_scale_min, nucleus_scale_min);
    fclose(fg);
    printf("splice_plan: phonemes %d anchors %d BAD-SYLLABLE %d "
           "BAD-GAP %d phoneme median %.0fms p90 %.0fms nucleus_max %.0fms\n",
           NP, NA, bad_syl, bad_gap, med, p90, nuc_max);
    printf("HARD-GATE %s\n", pass ? "PASS" : "REJECTED");
    return pass ? 0 : 4;
}
