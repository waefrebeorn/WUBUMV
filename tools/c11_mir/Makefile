# c11_mir — C11 MIR core (modular, split). Modes: beats | features | snap.
# JSON is split into json_parse/json_value/json_serialize/json_validate (+json_internal.h).
CC = gcc
CFLAGS = -std=c11 -O2 -Wall -Wextra
LDLIBS = -lm

# modular objects (one per self-contained module, opaque structs + minimal includes)
OBJS = mir_util.o mir_wav.o mir_fft.o mir_stft.o mir_onset.o mir_beat.o \
       mir_features.o mir_json.o mir_run.o mir_snap.o
JSONSPLIT = json_parse.o json_value.o json_serialize.o json_validate.o

c11_mir: $(OBJS) c11_mir.o $(JSONSPLIT) json.h
	$(CC) $(CFLAGS) -o $@ $(OBJS) c11_mir.o $(JSONSPLIT) $(LDLIBS)

# beat_tracker alias for old callers (beats mode)
beat_tracker: $(OBJS) c11_mir.o $(JSONSPLIT) json.h
	$(CC) $(CFLAGS) -o $@ $(OBJS) c11_mir.o $(JSONSPLIT) $(LDLIBS)

# monolithic-json reference build (original json.c) for parity
c11_mir_mono: $(OBJS) c11_mir.o json_mono.o json.h
	$(CC) $(CFLAGS) -o $@ $(OBJS) c11_mir.o json_mono.o $(LDLIBS)

%.o: %.c
	$(CC) $(CFLAGS) -c -o $@ $<

clean:
	rm -f c11_mir beat_tracker c11_mir_mono *.o

.PHONY: all clean
all: c11_mir beat_tracker c11_mir_mono