# 25 code passes (2026-12-24)

1. Makefile + make test fixture harness, zero warnings.
2. lint_cast zero-warning fix (bounded name printing).
3. syl_warp --help/--version
4. validate fps/band/speed options, reject nonsense
5. reject NaN/inf/negative anchors
6. CRLF-safe labels, # comment rows
7. --strict exits 4 on BAD-SYLLABLE for pipelines
8. anchors from stdin with -
9. --json machine-readable summary
10. --ffmpeg setpts expression output
11. exact analytic speed extrema (no sampling miss)
12. DTW memory guard with honest error
13. DTW diagonal preference kills plateau drift
14. DTW --spacing anchor density option
15. series input: finite, sorted, deduped
16. take_sync --help, unknown-option and range checks
17. take_sync --json summary
18. take_sync parabolic sub-step lag refinement
19. take_sync WAV chunk bounds clamped (no OOB read)
20. take_sync reads 16/24/32-bit PCM and float WAV
21. lint_cast --help and exact-arg check
22. edge-case tests: strict, NaN, help, bad fps
23. ASAN/UBSAN sanitize target + leak fixes, clean run
24. bench target: 2000-anchor warp timing
25. docs: SAUCE/20 tool upgrades + pass log complete
26. bench target fixed (portable timing, no time binary).

## Testbed sweep passes (2026-12-24, all old MVs)
- Exact resampling to 8 kHz (44.1 kHz integer decimation skewed lags ~10%)
- --find-start envelope scan + second-peak ambiguity + low-confidence flag
- --anchors-out for syl_warp, full-span endpoints at median lag
- Pure JSON in --json mode (was window lines + JSON), confidence field
- Global whole-take envelope lag restricts window search +/-250 ms (beat alias)
- RANSAC line continuity (100 ms inliers, slope cap 80 ms/s) replaces 350 ms cluster
- Robust Theil-Sen drift; WAV guards; test_take_sync.py known-answer tests
- testbed.py: all projects, stream-extract audio (masters fill /tmp), retime gate
