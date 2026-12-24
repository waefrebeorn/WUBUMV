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
