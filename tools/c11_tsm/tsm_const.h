/* tsm_const.h — c11_tsm TSM constants (constants only). */
#ifndef TSM_CONST_H
#define TSM_CONST_H

#define SR_EXPECT 16000
#define GUARD_S 0.025          /* hit window half-width, seconds */
#define LOOKBACK_S 0.050       /* hit-tail lookback for PV phase carry */
#define HPSS_N 1024
#define HPSS_HOP 256
#define HPSS_ELL 5             /* median half-length: kernel 2*5+1 = 11 */
#define PV_N 4096
#define PV_HOP 1024
#define OLA_N 256
#define OLA_HA 64

#endif /* TSM_CONST_H */