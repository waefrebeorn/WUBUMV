/* sep_main.c — UVR driver: chunked MDX-Net separation (C11, thin facade).
 *
 * The original monolithic sep_main.c (288) is kept as sep_main_mono.c for
 * parity. This facade delegates to sep_cli_parse (args), sep_io_load (read
 * + mixture), and sep_pipeline_run (chunk loop + finalize + write). The
 * recipe constants live in sep_const.h; helpers in sep_util.h.
 *
 * Usage:
 *   sep_main <input.wav> <out_vocals.wav> [--out-inst <path>]
 *          [--prog-dir <d>] [--threads N] [--chunks N] [--start-chunk K]
 *          [--dump-dir <dir>]
 * prog-dir holds program.bin + prog_weights.bin (default ".").
 * --chunks/--start-chunk process a subset (debugging); the full output is
 * only correct when all chunks run (OLA needs every chunk). Default: all.
 * --dump-dir: resilient/batched mode (raw ISTFT per chunk; an assembler
 * does the Hann OLA + divide + trim + rescale).
 *
 * Recipe: n_fft 6144, hop 1024, dim_f 3072, dim_t 256, chunk 261120,
 * gen 254976, trim 3072, compensate 1.01, overlap 0.25, Hann OLA.
 * Peak-normalize the mix, zero bins 0-2, instrumental = mix - vocals*1.01.
 */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>

#include "sep_cli.h"
#include "sep_io.h"
#include "sep_pipeline.h"
#include "sep_interp.h"
#include "sep_stft.h"
#include "sep_const.h"

int main(int argc, char **argv) {
    SepCli cli;
    if (sep_cli_parse(argc, argv, &cli) != 0) return 2;

    double t_model = 0, t_stft = 0;
    SepMix m;
    if (sep_io_load(cli.in_wav, &m) != 0) return 1;
    printf("mix: %.2fs (%d samples), sr %d\n", (double)m.T / 44100, m.T, m.sr);
    printf("peak %.4f\n", m.peak);
    printf("mixture %d samples, step %d, chunks %d\n", m.Tmix, m.step, m.n_chunks);

    char prog_path[1024], w_path[1024];
    snprintf(prog_path, sizeof prog_path, "%s/program.bin", cli.prog_dir);
    snprintf(w_path, sizeof w_path, "%s/prog_weights.bin", cli.prog_dir);
    SepInterp *it = sep_interp_create(prog_path, w_path);
    if (!it) { fprintf(stderr, "cannot load program from %s\n", cli.prog_dir); sep_io_free(&m); return 1; }
    SepStft *st = sep_stft_create(N_FFT, HOP);
    if (!st) { sep_interp_free(it); sep_io_free(&m); return 1; }
    const int n_frames = sep_stft_n_frames(st, CHUNK_SIZE);
    if (n_frames != DIM_T) { fprintf(stderr, "chunk frames %d != %d\n", n_frames, DIM_T); sep_stft_free(st); sep_interp_free(it); sep_io_free(&m); return 1; }
    printf("input slot %u, output slot %u, %u instructions\n",
           sep_interp_input_slot(it), sep_interp_output_slot(it), sep_interp_n_instr(it));

    int chunk_end = cli.max_chunks < 0 ? m.n_chunks : cli.start_chunk + cli.max_chunks;
    if (chunk_end > m.n_chunks) chunk_end = m.n_chunks;

    int rc = sep_pipeline_run(it, st, &m, cli.out_voc, cli.out_inst, cli.dump_dir,
                             cli.start_chunk, chunk_end, m.n_chunks,
                             &t_model, &t_stft);
    sep_stft_free(st);
    sep_interp_free(it);
    sep_io_free(&m);
    return rc == 0 ? 0 : 1;
}