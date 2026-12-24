# c11_sep — C11 separation runner (MDX-Net, torch-free)
# Blade: 1.5 shared CPUs / 6 GB, AVX512 available (AMD EPYC 9D25).
# -march=native: binary is blade-only by design.
CC = gcc
CFLAGS = -O3 -march=native -std=c11 -Wall -Wextra -fopenmp -ffast-math
LDFLAGS = -fopenmp -lm
OMP_THREADS = 2

LEGO = wubu_fft.c wubu_audio_parse.c wubu_audio_read.c wubu_audio_write.c wubu_audio_resample.c wubu_audio_util.c
CORE = sep_stft.c

test_stft: test_stft.c $(CORE) sep_fft.c sep_fft64.c $(LEGO) sep_stft.h wubu_fft.h wubu_audioio.h sep_fft.h sep_fft64.h
	$(CC) $(CFLAGS) -o $@ test_stft.c $(CORE) sep_fft.c sep_fft64.c $(LEGO) $(LDFLAGS)

check-stft: test_stft
	OMP_NUM_THREADS=$(OMP_THREADS) ./test_stft .

test_block1: test_block1.c sep_ops.c sep_ops.h
	$(CC) $(CFLAGS) -o $@ test_block1.c sep_ops.c $(LDFLAGS)

check-block1: test_block1
	OMP_NUM_THREADS=$(OMP_THREADS) ./test_block1 .

test_interp: test_interp.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_interp.h sep_ops.c sep_gemm.c
	$(CC) $(CFLAGS) -o $@ test_interp.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c sep_gemm.c $(LDFLAGS)

# sep_interp_mono — original monolithic sep_interp.c (348), parity reference.
sep_interp_mono: sep_interp_mono.c sep_interp.h sep_ops.c sep_gemm.c
	$(CC) $(CFLAGS) -o $@ sep_interp_mono.c sep_ops.c sep_gemm.c $(LDFLAGS)

# Synthetic-prog parity (works on non-AVX512 hosts via test_gemm_scalar.c;
# exercises conv_gemm 3x3/2x2-s2 + convtranspose2x2 + relu/bn/transpose_hw).
test_interp_synth: test_interp_synth.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c test_gemm_scalar.c
	$(CC) $(CFLAGS) -o $@ test_interp_synth.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c test_gemm_scalar.c $(LDFLAGS)

# Synthetic-prog parity against the MONO reference (original 348).
test_interp_synth_mono: test_interp_synth.c sep_interp_mono.c sep_ops.c test_gemm_scalar.c
	$(CC) $(CFLAGS) -o $@ test_interp_synth.c sep_interp_mono.c sep_ops.c test_gemm_scalar.c $(LDFLAGS)

check-interp: test_interp
	OMP_NUM_THREADS=$(OMP_THREADS) ./test_interp .

# sep_main — split: thin facade (sep_main.c) + cli/io/pipeline + split interp
# (core/conv/step) + stft/fft + wubu_audioio modules. Uses the real AVX512
# GEMM (sep_gemm.c) on the build host (-march=native).
sep_main: sep_main.c sep_cli.c sep_io.c sep_pipeline.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_interp.h sep_ops.c sep_gemm.c sep_stft.c sep_fft.c sep_fft64.c $(LEGO)
	$(CC) $(CFLAGS) -o $@ sep_main.c sep_cli.c sep_io.c sep_pipeline.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c sep_gemm.c sep_stft.c sep_fft.c sep_fft64.c $(LEGO) $(LDFLAGS)

# sep_main_mono — original monolithic sep_main.c (288), parity reference.
sep_main_mono: sep_main_mono.c sep_interp_mono.c sep_interp.h sep_ops.c sep_gemm.c sep_stft.c sep_fft.c sep_fft64.c $(LEGO)
	$(CC) $(CFLAGS) -o $@ sep_main_mono.c sep_interp_mono.c sep_ops.c sep_gemm.c sep_stft.c sep_fft.c sep_fft64.c $(LEGO) $(LDFLAGS)

# sep_main_synth — synthetic full-pipeline parity (scalar GEMM, works on
# non-AVX512 hosts; exercises cli/io/pipeline/facade vs the mono 288).
sep_main_synth: sep_main.c sep_cli.c sep_io.c sep_pipeline.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c test_gemm_scalar.c sep_stft.c sep_fft.c sep_fft64.c wubu_fft.c $(LEGO) test_setenv_shim.c
	$(CC) $(CFLAGS) -o $@ sep_main.c sep_cli.c sep_io.c sep_pipeline.c sep_interp_core.c sep_interp_conv.c sep_interp_step.c sep_ops.c test_gemm_scalar.c sep_stft.c sep_fft.c sep_fft64.c wubu_fft.c $(LEGO) test_setenv_shim.c $(LDFLAGS)

# Full-track run on MV-14 (37 chunks). Writes c11_vocals.wav + c11_inst.wav.
run-mv14: sep_main
	OMP_NUM_THREADS=$(OMP_THREADS) ./sep_main /home/hatch/workspace/wubuwizard-cpu-sep/mv14_44k.wav c11_vocals.wav --out-inst c11_inst.wav

clean:
	rm -f test_stft test_block1 test_gemm test_interp sep_main

.PHONY: check-stft clean

# wubu_audioio_mono — original monolithic wubu_audioio.c (279), kept as parity reference.
wubu_audioio_mono: wubu_audioio_mono.c wubu_audioio.h | $(BIN)
	$(CC) $(CFLAGS) -o $@ wubu_audioio_mono.c $(LDFLAGS) $(LDLIBS)
