/* hpst_const.h — hpss-specific tunables (constants only, not a god header). */
#ifndef HPST_CONST_H
#define HPST_CONST_H

#define KT 31              /* time-median kernel (frames) ~ 0.5 s */
#define KF 31              /* frequency-median kernel (bins) ~ 484 Hz */
#define VOC_LO_HZ 300.0
#define VOC_HI_HZ 3400.0
#define VAD_THR_FRAC 0.10  /* threshold = 0.1 x p99(envelope) */
#define VAD_MIN_SIL 1.0    /* merge runs separated by < 1.0 s */
#define VAD_MIN_LEN 0.5    /* drop runs shorter than 0.5 s */
#define VAD_MAX_LEN 30.0   /* split runs longer than 30 s */
#define VAD_PAD 0.3        /* pad each side for transcription context */
#define VAD_EDGE_GUARD 2.0 /* don't split within 2 s of a run edge */

#endif /* HPST_CONST_H */