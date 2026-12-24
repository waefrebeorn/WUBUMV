CC = gcc
CFLAGS = -std=c11 -O2 -Wall -Wextra -I../c11_mir
LDLIBS = -lm
JSONSPLIT = ../c11_mir/json_parse.c ../c11_mir/json_value.c ../c11_mir/json_serialize.c ../c11_mir/json_validate.c
MIR = ../c11_mir/mir_util.c ../c11_mir/mir_fft.c ../c11_mir/mir_wav.c ../c11_mir/mir_stft.c
VOICE = c11_voice.c voice_util.c voice_frame.c voice_viterbi.c voice_bounds.c voice_json.c voice_selftest.c voice_run.c

all: c11_voice

c11_voice: $(VOICE) $(JSONSPLIT) $(MIR) ../c11_mir/json.h
	$(CC) $(CFLAGS) -o $@ $(VOICE) $(JSONSPLIT) $(MIR) $(LDLIBS)

test: c11_voice
	./c11_voice --selftest

# monolithic-json reference build (original json.c) for parity
c11_voice_mono: $(VOICE) $(MIR) ../c11_mir/json_mono.c ../c11_mir/json.h
	$(CC) $(CFLAGS) -o $@ $(VOICE) $(MIR) ../c11_mir/json_mono.c $(LDLIBS)

asan: $(VOICE) $(JSONSPLIT) $(MIR)
	$(CC) -std=c11 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer \
		-I../c11_mir -o c11_voice_asan $(VOICE) $(JSONSPLIT) $(MIR) $(LDLIBS)
	./c11_voice_asan --selftest

clean:
	rm -f c11_voice c11_voice_asan c11_voice_mono

.PHONY: all test asan clean