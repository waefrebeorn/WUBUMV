# WuBuHive / WuBuTiling / WuBuRegister — AVX-512 design note (2026-12-16)

Shard facts (measured): AMD EPYC 9D64 Zen 5, x86_64, 4 vCPU visible (~1.5 quota), 7 GiB RAM,
AVX-512 F/BW/DQ/VL/VNNI/BF16/VBMI2, no GPU, no accelerators, no Vulkan hardware.

Three layers, named by the user, mapped to the proven Goto/BLIS hierarchy:

## WuBuRegister (innermost)
Register-blocked microkernel. Zen 5: 32 zmm registers, 2x 512-bit FMA/cycle, 4-cycle latency;
8 accumulators ~92% of peak, 12 reach full rate. Tile: 8 rows x 32 cols FP32/BF16
(16 accumulator zmm + 2 B-load zmm + broadcast), or VNNI int8 VPDPBUSD panels.
Never re-describe data layout inside the kernel; packed panels in, accumulators out.

## WuBuTiling (middle)
Cache blocking + packing. L1 48 KiB, L2 1 MiB/core. Pack A panels (Mc x Kc, L2-resident)
and B panels (Kc x Nc, L3) into contiguous strips; packing removes power-of-two
cache-set thrash (+8-18% AVX-512 measured). FlashAttention-style IO tiling for attention.

## WuBuHive (outer)
Work distribution across the 4 visible vCPUs under a ~1.5 CPU quota: hive = tile queue,
work-stealing, no oversubscription. Quota-aware: 2 workers max for compute-bound,
more only for IO-bound. Small-matrix path bypasses packing (direct kernel).

Rules: CPU SIMD first; Vulkan only via Lavapipe for portability testing, never throughput.
Measure every kernel (GFLOP/s vs 362 FP32 peak/core Zen 5 reference); no vibes.
