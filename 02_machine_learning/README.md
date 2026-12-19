# 02 — Machine Learning, Stratified Representations, and Deterministic Systems

Formal CS/ML thesis-track portfolio, axiom-break addendum, and live reproducible GPU experiments (`2026-12-17` through `2026-12-19`) on `Qwen3.5-0.8B`, `Qwen3.5-4B`, `Qwen3.8-27B`, and `Qwen3.8-Flash-Next` (`512E` MoE).

## Headline Public Results

1. **3-Tier Bit-Exact Determinism (`Qwen3.5-4B`, `57/57` post-cutoff Dec 2026 `UncheatableEval`):** PyTorch/HF BF16 on RTX 3090 (`bpb = 1.206869`, `22.34 tok/s`, `9.46 GiB`) matches native C++/CUDA `atlas-ingine` on 2017 V100 `sm_70` (`bpb = 1.206895`, `|Δ| = 2.6×10⁻⁵`, `70.72 tok/s = 3.17×` faster in `8.25 GiB`) with bit-identical greedy token hashes across VRAM, pinned RAM, and NVMe mmap.
2. **Tile-Aligned MLP-`I` Neural-FPGA Sockets (`Qwen3.5-4B`, `I = 9216 = 36×256`):** Independently verified in PyTorch & native CUDA `atlas-ingine` (`sm_70`/`sm_89` 0-ULP, `32/32` sanitizer clean; `tile=128 k=1` `-0.0009 bpb` improved). OOD audit exposed a `4–6×` multilingual penalty under English-only calibration (`+0.0819 bpb`); balanced 4-domain max calibration cut it `3.54×` (`+0.0137`), and Half-DMA `L0–L7 / L24–L31` socket swapping beat full-32L swapping on `3/4` domains.
3. **Full Hybrid NVMe State Beaming (`Q4 TOCK KV + O(1) Q8 GDN`, `0` Prefix FLOPs):** On `Qwen3.5-4B` (`12.75 MB` `O(1)` Q8 GDN), beaming both states achieves **`98.90%`** post-cutoff Dec 2026 prose `bpb` recovery (vs `-42.1%` GDN-only & `55.1%` TOCK-only), **`100.0%` (`24/24`)** on packed `K = 4, 8, 16` (`12.23×` speedup) and Rival-2/3Hop (`2`-hop `NLL = 0.164044` vs `0.164048`), replicated at `0.8B` (`97.36%`, `100%` `K=16`).
4. **Honest Falsifications:** Self-falsified `TOCK`-only multi-hop under rival chains (`33–46%`), naive linear GDN state summation (`8–25%`), zero-oracle `-C` (`0%`), `144 B` bluff probes (`0.502`), and ungrokked `POV-Loop V2` (`24.5%`).
5. **Nogood Hypergraph Percolation & Modular 3-Way Fault Pockets (`669` thesis-clean nogoods vs `R = 200` exact degree/width-preserving rewired nulls):** `86.4%` of canonical multi-primitive nogoods are ternary+ (`w >= 3`), following a logistic percolation S-curve (`R² = 0.992`, `ΔAIC = -129.4` vs linear, `-135.4` vs exp) with rising marginal slip (`0.00 -> 1.15` free kills/probe) and `2.74×` super-linear return from `+87` blind `EXP9` seam clauses (`+14.5%` edges -> `+39.9%` free kills). Against exact rewired nulls, real topology shows extreme 3-way motif clustering (`z = +9.72` canonical, `z = +52.40` unsupervised) and burstier local slips (`z = +11.42`) inside localized modular pockets (`>=3`-layer span `z = -10.25`; total canonical random free kills `z = +0.95` null not beaten).

## Contents

- [Nogood Hypergraph Percolation & Modular 3-Way Fault Pockets (`2026-12-19`)](NOGOOD_HYPERGRAPH_PERCOLATION_20261219.md) · Standalone repo: `https://github.com/Atlas3DSS/atlas-nogood-hypergraph`
- [CS/ML Empirical Systems Ledger (`2026-12-19`)](EMPIRICAL_SYSTEMS_LEDGER_20261219.md)
- [CS/ML Track Portfolio (MD)](CS_ML_TRACK_PORTFOLIO.md) · [LaTeX](CS_ML_TRACK_PORTFOLIO.tex)
- [Formal Axiom-Break Addendum (MD)](CS_OOO_AXIOM_BREAKS_ADDENDUM.md) · [LaTeX](CS_OOO_AXIOM_BREAKS_ADDENDUM.tex)

<details>
<summary><strong>Blinded ML Evaluations Excluded From Public Numbers</strong></summary>

Strict `0`-bit blinding applies to bounded-airlock multi-arm evaluations (`Exp 4`, `Exp 5`, `Exp 6` FP32-4096 currently running on Blackwell PRO 6000) and `Exp 8` confirmation reserves. No unblinded evaluation metrics from those suites appear anywhere in this repository.

</details>
