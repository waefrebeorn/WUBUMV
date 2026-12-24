/* sep_pipeline.h — chunked separation loop + finalize (C11). */
#ifndef SEP_PIPELINE_H
#define SEP_PIPELINE_H

#include "sep_interp.h"
#include "sep_stft.h"
#include "sep_io.h"

/* Run the chunked separation: for each chunk, STFT both channels -> interp
 * input slot -> model forward -> ISTFT -> Hann OLA (or dump per chunk), then
 * finalize (divide by OLA divider, trim, truncate, rescale) and write the
 * vocals (+ optional instrumental). Returns 0 on success, -1 on failure.
 * Sets *t_model and *t_stft to the accumulated model/STFT time. */
int sep_pipeline_run(SepInterp *it, SepStft *st, const SepMix *m,
                    const char *out_voc, const char *out_inst,
                    const char *dump_dir, int start_chunk, int chunk_end,
                    int n_chunks, double *t_model, double *t_stft);

#endif /* SEP_PIPELINE_H */