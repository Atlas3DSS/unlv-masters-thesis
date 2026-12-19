# 02 — Machine Learning, Stratified Representations, and Deterministic Systems

Formal CS/ML thesis-track portfolio, axiom-break addendum, and live reproducible GPU experiments (`2026-12-17` through `2026-12-19`) on `Qwen3.5-0.8B`, `Qwen3.5-4B`, `Qwen3.8-27B`, and `Qwen3.8-Flash-Next` (`512E` MoE).

## Headline Public Results

1. **3-Tier Bit-Exact Determinism (`Qwen3.5-4B`, `57/57` post-cutoff Dec 2026 `UncheatableEval`):** PyTorch/HF BF16 on RTX 3090 (`bpb = 1.206869`, `22.34 tok/s`, `9.46 GiB`) matches native C++/CUDA `atlas-ingine` on 2017 V100 `sm_70` (`bpb = 1.206895`, `|Δ| = 2.6×10⁻⁵`, `70.72 tok/s = 3.17×` faster in `8.25 GiB`) with bit-identical greedy token hashes across VRAM, pinned RAM, and NVMe mmap.
2. **Tile-Aligned MLP-`I` Neural-FPGA Sockets (`Qwen3.5-4B`, `I = 9216 = 36×256`):** Exact SwiGLU gauge permutation preserves greedy tokens bit-for-bit (`max_logit_diff = 1.65×10⁻⁵`). Physically slicing idle tail sockets yields `causal_shuffle_collar_drop = +0.0832 bpb` vs random removal (`+1.878 bpb` vs hot channels); pruning `1` cold `tile=128` block *improved* Dec 2026 `bpb` (`1.206938 → 1.206025`). At `0.8B` (`I = 3584`), even `k = 1` exceeds `0.015 Δbpb` (establishing a `>= 4B` width floor).
3. **Tick-Tock Pre-RoPE NVMe KV-Cache Beaming (`Qwen3.5-4B` Hybrid 3:1: `24` DeltaNet + `8` Full-Attn):** Beaming 4-bit KV slabs (`82.5 KB / TOCK`) into `5`–`7` full-attention layers — **0 fact prefill FLOPs, 0 DeltaNet fact pass** — hits **`100.0%` verbatim recall** on 1-hop (`32/32`), 2-hop (`24/24`), 3-hop (`24/24`), and a `1,000`-entity SQLite `O(1)` router (`82.8 µs`), achieving **`17.08×` prefill speedup at 2,048 tokens** (`142.5 ms` vs `2,433.5 ms`).
4. **Honest Falsifications:** Zero-oracle Anti-Hebbian repulsion failed hard overrides (`0.0%` vs `87.5%` verbal rejection) and hurt innocent recall (`95% → 67.5%`). `144 B` bitmask bluff probes fell to chance (`0.502`) under zero-confound testing. Identical-schema `K = 4/8` multi-slab recall (`33% / 4%`) was not rescued by pos-0 sink stripping.

## Contents

- [CS/ML Empirical Systems Ledger (`2026-12-19`)](EMPIRICAL_SYSTEMS_LEDGER_20261219.md)
- [CS/ML Track Portfolio (MD)](CS_ML_TRACK_PORTFOLIO.md) · [LaTeX](CS_ML_TRACK_PORTFOLIO.tex)
- [Formal Axiom-Break Addendum (MD)](CS_OOO_AXIOM_BREAKS_ADDENDUM.md) · [LaTeX](CS_OOO_AXIOM_BREAKS_ADDENDUM.tex)

<details>
<summary><strong>Blinded ML Evaluations Excluded From Public Numbers</strong></summary>

Strict `0`-bit blinding applies to bounded-airlock multi-arm evaluations (`Exp 4`, `Exp 5`, `Exp 6` FP32-4096 currently running on Blackwell PRO 6000) and `Exp 8` confirmation reserves. No unblinded evaluation metrics from those suites appear anywhere in this repository.

</details>
