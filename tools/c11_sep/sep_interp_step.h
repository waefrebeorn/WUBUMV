/* sep_interp_step.h — interpreter op dispatch (C11).
 * sep_interp_step runs one instruction; sep_interp_run (core) loops over all.
 * Internal to the interpreter; declared here for the core module. */
#ifndef SEP_INTERP_STEP_H
#define SEP_INTERP_STEP_H

#include "sep_interp_internal.h"
#include "sep_interp.h"   /* opaque SepInterp typedef */

int sep_interp_step(SepInterp *it, uint32_t idx);

#endif /* SEP_INTERP_STEP_H */