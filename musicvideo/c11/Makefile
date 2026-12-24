# WuBu MV toolchain — C11
#
# The playbook's tooling, implemented once, in C11, no runtime dependencies.
# Media I/O shells out to ffmpeg/ffprobe (the box's own builds); every decision,
# every gate and every byte of logic lives in these binaries.

CC      ?= gcc
CFLAGS  ?= -std=c11 -O2 -Wall -Wextra -Wpedantic -Wshadow -Wconversion -D_FILE_OFFSET_BITS=64
LDFLAGS ?=
LDLIBS  ?= -lm

BIN := bin

all: $(BIN)/mvass $(BIN)/mvvehicle

$(BIN):
	mkdir -p $(BIN)

$(BIN)/mvass: mvass.c mvjson.c mvjson.h | $(BIN)
	$(CC) $(CFLAGS) -o $@ mvass.c mvjson.c $(LDFLAGS) $(LDLIBS)

$(BIN)/mvvehicle: mvvehicle.c mvjson.c mvjson.h | $(BIN)
	$(CC) $(CFLAGS) -o $@ mvvehicle.c mvjson.c $(LDFLAGS) $(LDLIBS)

clean:
	rm -rf $(BIN)

.PHONY: all clean
