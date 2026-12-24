/* voice_frame.c — c11_voice per-frame analysis (YIN/CPP/HNR + pYIN cands) (C11).
 * Reuses the shared mir_fft/mir_ifft FFT core (no duplicated FFT). */
#include <math.h>
#include <float.h>
#include <string.h>

#include "mir_const.h"
#include "mir_fft.h"
#include "mir_util.h"
#include "voice_const.h"
#include "voice_util.h"
#include "voice_frame.h"

/* ---------- pYIN prior helpers ---------- */
static double beta_cdf_2_18(double x) {
    if (x <= 0.0) return 0.0;
    if (x >= 1.0) return 1.0;
    double q = 1.0 - x;
    double q19 = pow(q, 19.0);
    double q18 = q19 / q;
    return 1.0 - q19 - 19.0 * x * q18;
}

static double boltzmann_pmf(int k, double lambda, int n) {
    if (n <= 1) return 1.0;
    double el = exp(-lambda);
    double num = exp(-lambda * k) * (1.0 - el);
    double den = 1.0 - pow(el, (double)n);
    return num / den;
}

static double pi_stencil(double xm1, double x0, double xp1) {
    double a = xp1 + xm1 - 2.0 * x0;
    double b = (xp1 - xm1) / 2.0;
    if (fabs(b) >= fabs(a)) return 0.0;
    if (a == 0.0) return 0.0;
    return -b / a;
}

static int is_trough(const double *c, int i, int n) {
    if (n == 1) return 1;
    if (i == 0) return c[0] < c[1];
    if (i == n - 1) return c[n - 1] < c[n - 2];
    return c[i] < c[i - 1] && c[i] <= c[i + 1];
}

/* ---------- per-frame analysis ---------- */
void frame_autocorr(const float *fr, double *r, double *cumE) {
    static complex double buf[NFFT_AC];
    for (int i = 0; i < FRAME_LEN; i++) buf[i] = (double)fr[i];
    for (int i = FRAME_LEN; i < NFFT_AC; i++) buf[i] = 0.0;
    mir_fft(buf, NFFT_AC);
    for (int i = 0; i < NFFT_AC; i++) buf[i] = buf[i] * conj(buf[i]);
    mir_ifft(buf, NFFT_AC);
    for (int i = 0; i < NFFT_AC; i++) r[i] = creal(buf[i]);
    cumE[0] = (double)fr[0] * fr[0];
    for (int i = 1; i < FRAME_LEN; i++)
        cumE[i] = cumE[i - 1] + (double)fr[i] * fr[i];
}

void yin_frame(const double *r, const double *cumE,
               double *cmndf, frame_t *f) {
    f->n_troughs = 0;
    if (r[0] <= 0.0) {
        f->tau_int = TAU_MIN;
        f->voicing = 0.0;
        f->f0_yin = 0.0;
        return;
    }
    double d[TAU_MAX + 1];
    d[1] = 2.0 * (r[0] - r[1]);
    if (d[1] < 0.0) d[1] = 0.0;
    for (int k = 2; k <= TAU_MAX; k++) {
        double dk = 2.0 * (r[0] - r[k]) - cumE[k - 1];
        d[k] = dk < 0.0 ? 0.0 : dk;
    }
    double run = 0.0;
    for (int k = 1; k < TAU_MIN; k++) run += d[k];
    for (int li = 0; li < N_LAG; li++) {
        int k = TAU_MIN + li;
        run += d[k];
        cmndf[li] = d[k] / (run / k + DBL_MIN);
    }
    double shift[N_LAG];
    for (int li = 0; li < N_LAG; li++) {
        if (li == 0 || li == N_LAG - 1) shift[li] = 0.0;
        else shift[li] = pi_stencil(cmndf[li - 1], cmndf[li], cmndf[li + 1]);
    }
    f->n_troughs = 0;
    for (int li = 0; li < N_LAG; li++) {
        if (is_trough(cmndf, li, N_LAG)) {
            f->trough_lag[f->n_troughs] = TAU_MIN + li;
            f->trough_h[f->n_troughs] = cmndf[li];
            f->trough_shift[f->n_troughs] = shift[li];
            f->n_troughs++;
        }
    }
    int best = -1;
    for (int m = 0; m < f->n_troughs; m++) {
        if (f->trough_h[m] < 0.1) { best = m; break; }
    }
    if (best < 0) {
        double mn = cmndf[0];
        int mi = 0;
        for (int li = 1; li < N_LAG; li++) {
            if (cmndf[li] < mn) { mn = cmndf[li]; mi = li; }
        }
        f->tau_int = TAU_MIN + mi;
        f->voicing = 1.0 - cmndf[mi];
        double tau = (double)f->tau_int + shift[mi];
        f->f0_yin = (double)SR / tau;
        return;
    }
    f->tau_int = f->trough_lag[best];
    f->voicing = 1.0 - f->trough_h[best];
    double tau = (double)f->tau_int + f->trough_shift[best];
    f->f0_yin = (double)SR / tau;
}

double cpp_frame(const float *fr, const double *hann) {
    static complex double buf[NFFT_CP];
    for (int i = 0; i < FRAME_LEN; i++) buf[i] = (double)fr[i] * hann[i];
    mir_fft(buf, NFFT_CP);
    for (int i = 0; i < NFFT_CP; i++)
        buf[i] = 20.0 * log10(cabs(buf[i]) + 1e-6);
    mir_ifft(buf, NFFT_CP);
    double n = (double)N_LAG;
    double sx = 0.0, sy = 0.0, sxx = 0.0, sxy = 0.0;
    for (int li = 0; li < N_LAG; li++) {
        double q = (double)(TAU_MIN + li);
        double y = creal(buf[TAU_MIN + li]);
        sx += q; sy += y; sxx += q * q; sxy += q * y;
    }
    double den = n * sxx - sx * sx;
    double a = 0.0, b = 0.0;
    if (den != 0.0) {
        b = (n * sxy - sx * sy) / den;
        a = (sy - b * sx) / n;
    }
    double cpp = -1e9;
    for (int li = 0; li < N_LAG; li++) {
        double q = (double)(TAU_MIN + li);
        double prom = creal(buf[TAU_MIN + li]) - (a + b * q);
        if (prom > cpp) cpp = prom;
    }
    return cpp;
}

double hnr_frame(const double *r, const double *cumE, int tau_int) {
    double rn[3];
    for (int off = -1; off <= 1; off++) {
        int k = tau_int + off;
        if (k < 1) k = 1;
        if (k > FRAME_LEN - 1) k = FRAME_LEN - 1;
        double e_left = cumE[FRAME_LEN - 1 - k];
        double e_right = cumE[FRAME_LEN - 1] - cumE[k - 1];
        double den = sqrt(e_left * e_right);
        rn[off + 1] = den > 0.0 ? r[k] / den : 0.0;
    }
    double a = rn[2] + rn[0] - 2.0 * rn[1];
    double b = (rn[2] - rn[0]) / 2.0;
    double rpeak = rn[1];
    if (a != 0.0 && fabs(b) < fabs(a)) {
        double vertex = -b / a;
        if (vertex >= -1.0 && vertex <= 1.0)
            rpeak = rn[1] - b * b / (2.0 * a);
    }
    if (rpeak < 0.001) rpeak = 0.001;
    if (rpeak > 0.999) rpeak = 0.999;
    return 10.0 * log10(rpeak / (1.0 - rpeak));
}

void pyin_candidates(const frame_t *f, cand_t *c) {
    static double beta_probs[N_THRESH];
    static int beta_init = 0;
    if (!beta_init) {
        for (int j = 0; j < N_THRESH; j++) {
            double hi = beta_cdf_2_18((j + 1) / 100.0);
            double lo = beta_cdf_2_18(j / 100.0);
            beta_probs[j] = hi - lo;
        }
        beta_init = 1;
    }
    c->n_cand = 0;
    c->voiced_prob = 0.0;
    if (f->n_troughs == 0) return;
    double probs[N_LAG];
    for (int m = 0; m < f->n_troughs; m++) probs[m] = 0.0;
    for (int j = 0; j < N_THRESH; j++) {
        double thresh = (j + 1) / 100.0;
        int n_sub = 0;
        for (int m = 0; m < f->n_troughs; m++)
            if (f->trough_h[m] < thresh) n_sub++;
        if (n_sub == 0) continue;
        int rank = 0;
        for (int m = 0; m < f->n_troughs; m++) {
            if (f->trough_h[m] >= thresh) continue;
            probs[m] += boltzmann_pmf(rank, BOLTZ_LAMBDA, n_sub) * beta_probs[j];
            rank++;
        }
    }
    int gm = 0;
    for (int m = 1; m < f->n_troughs; m++)
        if (f->trough_h[m] < f->trough_h[gm]) gm = m;
    int n_below = 0;
    for (int j = 0; j < N_THRESH; j++)
        if (f->trough_h[gm] >= (j + 1) / 100.0) n_below++;
    double beta_below = 0.0;
    for (int j = 0; j < n_below; j++) beta_below += beta_probs[j];
    probs[gm] += NO_TROUGH_PROB * beta_below;
    for (int m = 0; m < f->n_troughs; m++) {
        double tau = (double)f->trough_lag[m] + f->trough_shift[m];
        double f0 = (double)SR / tau;
        int bin = (int)lround(120.0 * log2(f0 / FMIN));
        if (bin < 0) bin = 0;
        if (bin > N_PITCH_BINS - 1) bin = N_PITCH_BINS - 1;
        c->bin[c->n_cand] = bin;
        c->prob[c->n_cand] = probs[m];
        c->n_cand++;
    }
    double vp = 0.0;
    for (int i = 0; i < c->n_cand; i++) vp += c->prob[i];
    if (vp > 1.0) vp = 1.0;
    if (vp < 0.0) vp = 0.0;
    c->voiced_prob = vp;
}