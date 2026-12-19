# 06 — Falsification Ledger, Prior-Update Log, and Scholarly Lineage

This directory is the epistemic core of the thesis. Rather than curating only surviving results, we maintain a permanent public record of hypotheses that broke under hostile testing, confounds we caught in our own strongest initial numbers, and explicit attribution to upstream literature across every discipline.

## Why Lead With Failures

In fast human–AI research loops, confirmation bias is effortless. The only reliable signal that an empirical methodology has teeth is whether it **kills attractive hypotheses cleanly and updates priors on the record**.

Three concrete examples documented in full inside [`PRIOR_UPDATE_LOG.md`](PRIOR_UPDATE_LOG.md):
1. **Confound Kill (`AUROC 1.000 → 0.502`):** Read-only `144 B` active-tile bitmask probes initially hit `AUROC = 0.986–1.000` separating confident lies from truth (beating logit entropy `0.6025`). Suspecting a prompt-template confound, we built a `240`-item strictly identical-template, identical-operator multiplication test (`3d × 3d`); bitmask AUROC collapsed to **`0.502–0.514` (chance)** while logit entropy held `0.657–0.783`. Hypothesis killed cleanly.
2. **Hostile Zero-Oracle Kill (`+3.27 nats → 0.0%` recovery):** In-layer Anti-Hebbian repulsion (`-η · TO_bad ⊗ FROM^T`) passed `7/7` gates on easy margin widening, then **failed (`0.0%`)** on `40/40` hard zero-oracle override failures while causing lethal same-token collateral damage (`95% → 67.5%`), trailing both trivial logit-ban (`12.5%`) and verbal verifier rejection (`87.5%`).
3. **Architecture Prior Update (MoE → Dense → Dense + Cleaved MoE Dyad):** Started with cleaved MoE, dropped it when dense stability outperformed early MoE baselines, and returned strictly to a head-to-head Dense + Cleaved MoE dyad only when `3/3` bit-exact LRU parity (`8.85 GiB` VRAM, `-0.1104 bpb` vs `4B`) earned re-entry empirically.

## Contents

- [Chronological Prior-Update & Falsification Log](PRIOR_UPDATE_LOG.md)
- [Prior-Art & Scholarly Attribution Lineage](PRIOR_ART_AND_LINEAGE.md)
- External consolidated archive: [`Atlas3DSS/atlas-falsification-ledger`](https://github.com/Atlas3DSS/atlas-falsification-ledger)

<details>
<summary><strong>Non-Negotiable Reporting Invariant</strong></summary>

Every experiment is pre-registered before execution, locked read-only (`0444/0555`) with `SHA256SUMS.txt` upon completion, and logged whether the outcome is `WIN`, `FALSE`, or `NOGOOD`. Superseded or failed runs remain preserved in immutable vaults rather than overwritten.

</details>
