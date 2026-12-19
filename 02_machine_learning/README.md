# 02 — Machine Learning, Stratified Representations, and Deterministic Systems

Formal CS/ML thesis-track portfolio, axiom-break addendum, and live reproducible GPU experiments (`2026-12-17` through `2026-12-19`) on `Qwen3.5-0.8B`, `Qwen3.5-4B`, `Qwen3.8-27B`, and `Qwen3.8-Flash-Next` (`512E` MoE).

## Headline Public Results

1. **3-Tier Bit-Exact Determinism (`Qwen3.5-4B`, `57/57` post-cutoff Dec 2026 `UncheatableEval`):** PyTorch/HF BF16 on RTX 3090 (`bpb = 1.206869`, `22.34 tok/s`, `9.46 GiB`) matches native C++/CUDA `atlas-ingine` on 2017 V100 `sm_70` (`bpb = 1.206895`, `|Δ| = 2.6×10⁻⁵`, `70.72 tok/s = 3.17×` faster in `8.25 GiB`) with bit-identical greedy token hashes across VRAM, pinned RAM, and NVMe mmap.
2. **Tile-Aligned MLP-`I` Neural-FPGA Sockets (`Qwen3.5-4B`, `I = 9216 = 36×256`):** Independently reproduced in PyTorch (`sm_70`) AND native C++/CUDA `atlas-ingine` (`sm_70`/`sm_89` 0-ULP, `32/32` `compute-sanitizer` clean). `tile=128 k=1` (`I=9088`) *improved* Dec 2026 `bpb` (`-0.0009` in both engines); `tile=256 k=2` (`I=8704`) physical slice == zero-mask (`0.000000` diff, `71.87 tok/s`), beating random null by `+0.070`–`+0.083 bpb`. At `0.8B`, `k=1` fails (`>= 4B` width floor).
3. **Tick-Tock Pre-RoPE NVMe KV-Beaming (`Qwen3.5-4B` Hybrid 3:1):** 4-bit `TOCK` KV slabs (`82.5 KB/layer`, `0` fact FLOPs) hit **`100.0%`** on pre-routed `K=1` (`1,000`-entity SQLite router `82.8 µs`; `17.08×` speedup at `2,048` tok) and recover **`49.33%`** of post-cutoff Dec 2026 prose `bpb` (`0` loss vs FP16).
4. **Honest Self-Falsifications:** Adding 1 competing rival chain collapsed `TOCK`-only multi-hop from `100% → 33.3%/45.8%`, and `joint_tock_zero_deltanet` picked Slot 0 `24/24` times on `K=4` (`25%`; packed `K=4/8/16`: `45.8%/25%/12.5%`), proving the `24` `O(1)` DeltaNet states are load-bearing for multi-entity routing. Also killed zero-oracle `-C` (`0%`) and `144 B` bluff probes (`0.502`).

## Contents

- [CS/ML Empirical Systems Ledger (`2026-12-19`)](EMPIRICAL_SYSTEMS_LEDGER_20261219.md)
- [CS/ML Track Portfolio (MD)](CS_ML_TRACK_PORTFOLIO.md) · [LaTeX](CS_ML_TRACK_PORTFOLIO.tex)
- [Formal Axiom-Break Addendum (MD)](CS_OOO_AXIOM_BREAKS_ADDENDUM.md) · [LaTeX](CS_OOO_AXIOM_BREAKS_ADDENDUM.tex)

<details>
<summary><strong>Blinded ML Evaluations Excluded From Public Numbers</strong></summary>

Strict `0`-bit blinding applies to bounded-airlock multi-arm evaluations (`Exp 4`, `Exp 5`, `Exp 6` FP32-4096 currently running on Blackwell PRO 6000) and `Exp 8` confirmation reserves. No unblinded evaluation metrics from those suites appear anywhere in this repository.

</details>
