CC?=cc
CFLAGS=-O2 -std=c11 -Wall -Wextra
all: syl_warp take_sync lint_cast splice_plan duplicate_audit overlap_matrix kinetic_ass scene_inventory smoothness_gate taste_gate timeline_frames smoothness_gate taste_gate timeline_frames timeline_frames
syl_warp: syl_warp.c
	$(CC) $(CFLAGS) -o $@ $< -lm
take_sync: take_sync.c
	$(CC) $(CFLAGS) -o $@ $< -lm
lint_cast: lint_cast.c
	$(CC) $(CFLAGS) -o $@ $<
splice_plan: splice_plan.c
	$(CC) $(CFLAGS) -o $@ $< -lm
test: all
	printf '0,0,a\n0.5,0.5,b\n1,1,c\n' > /tmp/anchors.csv
	./syl_warp /tmp/anchors.csv --out /tmp/framemap.csv | grep -q 'warp usable'
	./lint_cast /dev/null; test $$? -ne 2
	printf '0,0,a\n0.1,1,b\n' | ./syl_warp - --strict >/dev/null; test $$? -eq 4
	printf 'nan,0,x\n0,0,a\n1,1,b\n' | ./syl_warp - | grep -q 'anchors 2'
	./syl_warp --help | grep -q usage; ./take_sync --help | grep -q take_sync; ./lint_cast --help | grep -q lint_cast
	printf '## CAST\n- ALICE -- desc\n## SCENE 1 -- title\nSINGER: ALICE\nCAST LIMIT: ALICE\nALICE sings.\n' | ./lint_cast /dev/stdin >/dev/null; test $$? -eq 0
	./syl_warp /tmp/anchors.csv --fps 0 2>/dev/null; test $$? -eq 2
	python3 test_take_sync.py
	python3 test_syl_warp.py
	python3 test_syllable_sync.py
	python3 test_forced_align.py
	python3 test_phoneme.py
	python3 test_singing_gate.py
	python3 test_assemble_mv.py
	python3 test_code_quality.py
	python3 test_lint_prompt.py
	python3 test_fix_whole_mv.py
	python3 test_stutter_metrics.py
	python3 test_overlap_matrix.py
	python3 test_splice_plan.py
	@if command -v ffmpeg >/dev/null; then python3 test_render_retime.py; else echo 'render_retime: skipped (no ffmpeg)'; fi
	@echo TESTS-OK
clean:
	rm -f syl_warp take_sync lint_cast splice_plan duplicate_audit overlap_matrix kinetic_ass scene_inventory smoothness_gate taste_gate timeline_frames
sanitize: all
	python3 test_take_sync.py >/dev/null
	$(CC) -O1 -g -std=c11 -Wall -Wextra -fsanitize=address,undefined -o /tmp/syl_warp_san syl_warp.c -lm
	$(CC) -O1 -g -std=c11 -Wall -Wextra -fsanitize=address,undefined -o /tmp/lint_cast_san lint_cast.c
	$(CC) -O1 -g -std=c11 -Wall -Wextra -fsanitize=address,undefined -o /tmp/take_sync_san take_sync.c -lm
	$(CC) -O1 -g -std=c11 -Wall -Wextra -fsanitize=address,undefined -o /tmp/splice_plan_san splice_plan.c -lm
	/tmp/take_sync_san /tmp/ts_take.wav /tmp/ts_song.wav --find-start --json >/dev/null
	printf '0,0,a\n0.5,0.5,b\n1,1,c\n' | /tmp/syl_warp_san - --out /tmp/fm.csv >/dev/null
	/tmp/lint_cast_san /dev/null >/dev/null; test $$? -ne 2
	printf '## CAST\n- ALICE -- desc\n## SCENE 1 -- title\nSINGER: ALICE\nCAST LIMIT: ALICE\nALICE sings.\n' | /tmp/lint_cast_san /dev/stdin >/dev/null; test $$? -eq 0
	printf '0.0,0.9,0.1,1.3,beautiful\n0.9,1.2,1.3,1.7,glue\n' | /tmp/syl_warp_san --lyrics - >/dev/null
	printf '0.0,0.2,0.0,0.42,a\n0.2,0.7,0.78,1.28,b\n' | /tmp/syl_warp_san --lyrics - | grep -q '0.780,0.320,b'
	printf '0,0,a\n0.25,1.0,b\n1.15,1.3,c\n1.4,2.3,d\n' | /tmp/syl_warp_san - --strict --peak-refuse >/dev/null; test $$? -eq 4
	printf '0,0.0\n0.1,0.5\n0.2,0.0\n0.3,0.5\n0.4,0.0\n' > /tmp/dtw_a.csv
	printf '0,0.0\n0.1,0.4\n0.2,0.0\n0.3,0.4\n0.4,0.0\n0.5,0.4\n' > /tmp/dtw_b.csv
	/tmp/syl_warp_san --dtw /tmp/dtw_a.csv /tmp/dtw_b.csv --out /tmp/dtw_out.csv >/dev/null
	rm -f /tmp/dtw_a.csv /tmp/dtw_b.csv /tmp/dtw_out.csv
	/tmp/take_sync_san /tmp/ts2_take.wav /tmp/ts2_song.wav --song-start 10 --envelope --json --anchors-out /tmp/ts2_anchors.csv >/dev/null
	printf '0,0,a,gapp\n1,1,b\n' | /tmp/syl_warp_san - 2>/dev/null; test $$? -eq 2
	printf '0,0,a\n100000000,100000000,b\n' | /tmp/syl_warp_san - --fps 240 --out /tmp/huge.map 2>/dev/null; test $$? -eq 2
	/tmp/take_sync_san /tmp/ts_take.wav /tmp/ts_song.wav --song-start inf 2>/dev/null; test $$? -eq 2
	printf '## CAST\n- X -- d\n- ALICE -- d\n## SCENE 1 -- t\nSINGER: ALICE\nCAST LIMIT: ALICE\nX sings.\n' | /tmp/lint_cast_san /dev/stdin >/dev/null; test $$? -eq 1
	@echo SANITIZE-OK
bench: syl_warp
	python3 -c "print('\\n'.join(f'{i*0.1:.2f},{i*0.1:.2f},s{i}' for i in range(2000)))" > /tmp/big.csv
	@python3 -c "import pathlib, subprocess, time; t=time.perf_counter(); o=subprocess.run(['./syl_warp','/tmp/big.csv','--out','/tmp/bigmap.csv'], capture_output=True, text=True, check=True).stdout; pathlib.Path('/tmp/big.out').write_text(o); print('bench %d ms' % ((time.perf_counter()-t)*1000))"
	tail -2 /tmp/big.out
.PHONY: all test clean sanitize bench

duplicate_audit: duplicate_audit.c
	$(CC) $(CFLAGS) -o $@ $<
overlap_matrix: overlap_matrix.c
	$(CC) $(CFLAGS) -o $@ $<
kinetic_ass: kinetic_ass.c
	$(CC) $(CFLAGS) -o $@ $<
scene_inventory: scene_inventory.c
	$(CC) $(CFLAGS) -o $@ $<

smoothness_gate: smoothness_gate.c
	$(CC) $(CFLAGS) -o $@ $<

taste_gate: taste_gate.c
	$(CC) $(CFLAGS) -o $@ $<

timeline_frames: timeline_frames.c
	$(CC) $(CFLAGS) -o $@ $<
