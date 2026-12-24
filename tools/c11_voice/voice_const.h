/* voice_const.h — c11_voice pYIN/analysis constants (constants only). */
#ifndef VOICE_CONST_H
#define VOICE_CONST_H

#define SR 16000
#define FRAME_LEN 1024
#define VOICE_HOP 160
#define FMIN 50.0
#define FMAX 800.0
#define TAU_MIN 20          /* SR / FMAX */
#define TAU_MAX 320         /* SR / FMIN */
#define N_LAG (TAU_MAX - TAU_MIN + 1)      /* 301 CMNDF bins */
#define NFFT_AC 2048        /* zero-pad for linear autocorr up to lag 320 */
#define NFFT_CP 1024        /* cepstrum FFT size == frame length */
#define N_THRESH 100        /* pYIN threshold grid, librosa default */
#define BETA_A 2.0
#define BETA_B 18.0
#define BOLTZ_LAMBDA 2.0
#define NO_TROUGH_PROB 0.01
#define SWITCH_PROB 0.01
#define MAX_TRANS_RATE 35.92 /* oct/s, librosa default */
#define N_BINS_PER_SEMI 10
#define N_PITCH_BINS 481   /* 12*10*log2(16)+1 */
#define N_STATES (2 * N_PITCH_BINS)         /* voiced + unvoiced */
#define TRANS_HALF 20      /* kernel half-width: 35.92 oct/s -> 4 semitones/frame */
#define TRANS_WIDTH (2 * TRANS_HALF + 1)    /* 41 */
#define TRANS_MIN_PROB 1e-4
#define SEG_MERGE_GAP_S 1.0
#define SEG_MIN_LEN_S 0.5
#define SEG_MAX_LEN_S 30.0
#define SEG_PAD_S 0.3
#define SEG_SPLIT_EDGE_S 2.0

/* Calibrated defaults (sprint 8 calibration sweep). */
#define DEF_VOICING_THR 0.7
#define DEF_CPP_THR 0.5
#define DEF_HNR_THR 8.0

#endif /* VOICE_CONST_H */