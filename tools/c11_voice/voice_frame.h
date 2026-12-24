/* voice_frame.h — c11_voice per-frame analysis (YIN/CPP/HNR + pYIN cands) (C11). */
#ifndef VOICE_FRAME_H
#define VOICE_FRAME_H

#include <stddef.h>

typedef struct {
    double f0_yin;   /* raw YIN estimate (Hz) */
    double voicing;  /* 1 - CMNDF at the YIN trough */
    double cpp;      /* raw cepstral peak prominence (dB) */
    double hnr;      /* harmonic-to-noise ratio (dB) */
    int tau_int;     /* integer YIN lag */
    int n_troughs;
    int trough_lag[N_LAG];   /* integer lag (TAU_MIN..TAU_MAX) per trough */
    double trough_h[N_LAG];  /* CMNDF height per trough */
    double trough_shift[N_LAG]; /* parabolic shift per trough */
} frame_t;

typedef struct {
    int n_cand;
    int bin[N_LAG];
    double prob[N_LAG];
    double voiced_prob;
} cand_t;

/* Autocorrelation of the frame via FFT (r[0..NFFT_AC-1]) + cumulative energy. */
void frame_autocorr(const float *fr, double *r, double *cumE);

/* CMNDF + YIN on one frame. Fills f->f0_yin/voicing/tau_int and the trough list. */
void yin_frame(const double *r, const double *cumE, double *cmndf, frame_t *f);

/* CPP (Hillenbrand): Hann-windowed frame -> FFT -> log -> IFFT -> cepstrum,
 * peak prominence over quefrency [TAU_MIN,TAU_MAX] vs LS regression line. */
double cpp_frame(const float *fr, const double *hann);

/* HNR (Boersma): normalized autocorrelation at the YIN lag, parabolic interp,
 * 10*log10(r/(1-r)), r clamped. Unwindowed (YIN front-end). */
double hnr_frame(const double *r, const double *cumE, int tau_int);

/* pYIN candidates (librosa 1.0.0 __pyin_helper, faithful). */
void pyin_candidates(const frame_t *f, cand_t *c);

#endif /* VOICE_FRAME_H */