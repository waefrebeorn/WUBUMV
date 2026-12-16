# WuBuHIVE / WuBuTiling / wubu-register-stacking on this shard (2026-12-16)

Correction: these are existing user repositories, not new names.
- WuBuHIVE: stable-address storage, O(1) erase, linked fixed blocks + skipfield + freelist. C11, 23,620 adversarial checks.
- WuBuTiling: quadtree/Z-order GEMM tile-grid traversal as a swept, measured tuning parameter.
- wubu-register-stacking: f16 16-bit cell, bit-exact precision ladder, lane packing counts (f16 32/512b).

Shard: AMD EPYC 9D64 Zen 5, AVX-512 F/BW/DQ/VL/VNNI/BF16/VBMI2, 4 vCPU (~1.5 quota), 7 GiB, no GPU/accelerators.
Research angles here: HIVE skipfield scan vectorized with AVX-512BW/VBMI2; Tiling sweep re-run on Zen 5
(2x512 FMA/cycle, 4-cycle latency, 12 accumulators full rate, 8x32 register tile); Register stacking
counts at 512-bit (f16 32/zmm, int8 VNNI VPDPBUSD, BF16 dot) measured, not asserted.
