CC?=cc
CFLAGS=-O2 -std=c11 -Wall -Wextra
all: syl_warp take_sync lint_cast
syl_warp: syl_warp.c
	$(CC) $(CFLAGS) -o $@ $< -lm
take_sync: take_sync.c
	$(CC) $(CFLAGS) -o $@ $< -lm
lint_cast: lint_cast.c
	$(CC) $(CFLAGS) -o $@ $<
test: all
	printf '0,0,a\n0.5,0.5,b\n1,1,c\n' > /tmp/anchors.csv
	./syl_warp /tmp/anchors.csv --out /tmp/framemap.csv | grep -q 'warp usable'
	./lint_cast /dev/null; test $$? -ne 2
	@echo TESTS-OK
clean:
	rm -f syl_warp take_sync lint_cast
.PHONY: all test clean
