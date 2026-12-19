# Nogood Hypergraph Percolation & Modular 3-Way Fault Pockets (`PVFT-NOGOOD-HYPERGRAPH-SLIP-01`)

**Date:** `2026-12-19` · **Standalone Public Repo:** `https://github.com/Atlas3DSS/atlas-nogood-hypergraph` · **Epistemic Stamp:** `certifies_zero_unknowns: false`

![Atlas Nogood Hypergraph vs 200 Exact Rewired Nulls](nogood_hypergraph_slip_chart.png)

## 1. Research Question & Link to CS/ML Portfolio

In [CS_ML_TRACK_PORTFOLIO.md](CS_ML_TRACK_PORTFOLIO.md), Glass Test 1 establishes that a scalar failure-decay dial $\lambda$ cannot summarize error persistence across binary verifiers. A second structural question arises when failure clauses accumulate across an entire multi-layer ML stack (`L0` silicon/quantization through `L5` modalities): **how does verified nogood pruning scale with stack depth?**

Three competing functional hypotheses were pre-registered and tested empirically against the real verified Atlas nogood corpus (`669` thesis-clean records = `610` rich structured nogoods including `+87` blind `EXP9` `2×2` Mirror Twin Darkly clauses + `59` low-bit fail flags; `5` isolation-flagged non-thesis records excluded before execution; `0` blind positive evaluation metrics accessed):
1. **Linear / Constant pruning:** each verified nogood removes a fixed independent fraction of candidates.
2. **Exponential pruning:** independent binary cuts multiply ($2^k$).
3. **CDCL Ternary Clause-Width Shrinkage ($3 \to 2 \to 1$) & Percolation Slip:** multi-layer nogoods behave as ternary+ hyperedges $\neg(v_1 \wedge v_2 \wedge \dots \wedge v_w)$; pinning shared interface primitives first *squishes* width-3+ knots into a primed width-2 reservoir (flat early regime), then triggers unit-propagation bursts ($w = 2 \to 1$) that kill dependent primitives and subsume upper cones with zero extra probes before saturating at the irreducible physical core.

## 2. Method & Exact Configuration-Model Null Control

To prevent ontology bias and hub-degree confounding, every hypergraph was built under **two orthogonal extractors** and tested against **`R = 200` exact bipartite Maslov-Sneppen rewired null hypergraphs** (`1,200/1,200` exact degree- and width-invariance checks passed):
- **Extractor A (Canonical 6-Layer Stack Ontology):** `48` explicit primitives across `L0_SILICON`, `L1_TRUNK`, `L2_MEMORY`, `L3_CONTROL`, `L4_EPISTEMIC`, and `L5_MODALITY`.
- **Extractor B (Blind Unsupervised Co-Occurrence):** top `120` technical content tokens (`df ∈ [5, 0.35·N]`), zero human curation.
- **Exact Rewired Null:** swaps `(hyperedge, node)` incidences while preserving EVERY node degree $d(v)$ and EVERY hyperedge width $|e|$ identically with zero parallel edges.

## 3. Empirical Results (`669` Thesis-Clean Records, `R = 200` Nulls × `40` Random Orders)

### 3.1 Growth Curve Fit (Linear vs Exponential vs Logistic Percolation)

- **Ternary Dominance:** `497 / 575` (`86.4%`) of canonical multi-primitive nogoods have width `w >= 3` (mean width `5.11`), and `94.1%` bridge `>= 2` stack layers (`63.7%` bridge `>= 3`).
- **AIC Model Selection:** Logistic percolation crushes both Linear and Exponential on every arm:
  - Canonical `w >= 2`: Logistic **`R² = 0.9916`** (`AIC = -42.4`) vs Linear (`R² = 0.456`, **`ΔAIC = -129.4`**) and Exponential (`R² = 0.383`, **`ΔAIC = -135.4`**).
  - Canonical `w >= 3` (ternary-only): Logistic **`R² = 0.9920`** (`ΔAIC = -64.2` vs Linear, `-74.9` vs Exponential).
  - Unsupervised `B` (`w >= 3`): Logistic **`R² = 0.9896`** (`ΔAIC = -225.7` vs Linear, `-118.3` vs Exponential).
- **Measured Rising Marginal Leverage ("Anti-Friction" Slip Peak, Canonical `w >= 3`):** Marginal free kills per probe begin at `0.00` (step 1; `6.60` clauses squish `3 -> 2`), climb through `0.25 -> 0.28 -> 0.53` as the primed `w = 2` reservoir peaks at `17.7` knots, surge to **`1.10–1.15` free kills/probe** at steps 5–7 (`3.70×` peak-to-initial), and free `35.5%–42.9%` of primitives under random order (`30/48 = 62.5%` under greedy hub order) before saturating.
- **Wave-to-Wave Super-Linear Leverage (`+87` Blind `EXP9` MTD Nogoods):** Adding `+14.5%` canonical multi-primitive edges (`502` pre-EXP9 -> `575` post-EXP9-MTD, prior to GPU unblinding) lifted random-order free kills by **`+39.9%`** (`14.73 -> 20.60`, **`2.74×`** marginal return), early-kill AUC by `+37.3%` (`0.223 -> 0.307`), and max single-step slip by `+39.1%` (`4.48 -> 6.23`).

### 3.2 Real Hypergraph vs `R = 200` Degree- & Width-Preserving Nulls (Honest Split)

| Metric | Real Atlas | Rewired Null (`R = 200`) | `z` | `p` (2-sided) | Outcome |
|---|---:|---:|---:|---:|---|
| **A (`w>=2`) 3-Way Motif Repeat Mass** | **`48,905`** | `32,922 ± 1,445` | **`+11.06`** | **`0.00995`** | **REAL >> NULL** |
| **A (`w>=3`) 3-Way Motif Repeat Mass** | **`48,905`** | `34,318 ± 1,501` | **`+9.72`** | **`0.00995`** | **REAL >> NULL** |
| **B (Unsup `w>=3`) 3-Way Motif Repeat Mass** | **`18,397`** | `6,351 ± 230` | **`+52.40`** | **`0.00995`** | **REAL >> NULL** |
| **A (`w>=3`) Edge Pairs Sharing `>=3` Nodes** | **`18,895`** | `16,483 ± 312` | **`+7.72`** | **`0.00995`** | **REAL >> NULL** |
| **A (`w>=2` full) Primed `w=2` Reservoir Peak** | **`66.35`** | `53.34 ± 3.97` | **`+3.28`** | **`0.00995`** | **REAL > NULL** |
| **A (`w>=2` full) Ternary-Origin Slips** | **`7.95`** | `5.43 ± 0.87` | **`+2.91`** | **`0.00995`** | **REAL > NULL** |
| **B (Unsup `w>=3`) Cascade Burstiness** | **`0.3409`** | `0.2365 ± 0.0091` | **`+11.42`** | **`0.00995`** | **REAL >> NULL** |
| **B (Unsup `w>=3`) Cascade Fano Factor** | **`1.4315`** | `1.3016 ± 0.0388` | **`+3.35`** | **`0.00995`** | **REAL > NULL** |
| **A (`w>=3`) Total Free Kills (random)** | `17.03` | `16.36 ± 0.70` | `+0.95` | `0.388` | **Null not beaten** |
| **B (Unsup `w>=3`) Total Free Kills (random)** | `30.40` | `39.31 ± 0.58` | **`-15.36`** | **`0.00995`** | **REAL < NULL (modular)** |
| **A (`w>=3`) `>=3`-Layer Span Fraction** | `63.7%` | `78.5% ± 1.5%` | **`-10.25`** | **`0.00995`** | **REAL < NULL (localized)** |

## 4. Mechanistic Conclusion & Honest Falsification

Comparing against exact degree- and width-preserving nulls falsifies the naive hypothesis that real cross-layer cascades globally out-prune random wiring, and separates the phenomenon into two clean components:
1. **Hub degree heterogeneity + high ternary arity (`86.4%` `w >= 3`) is sufficient** to generate the logistic percolation S-curve (`R² = 0.992`) and rising marginal free-kill peak (`0.00 -> 1.15` kills/probe).
2. **Real stack topology beyond degree/width concentrates failures into modular 3-way fault pockets (`z = +9.72` to `+52.40`)** anchored on `L4_EPISTEMIC` verification primitives coupled to `L2_MEMORY` and `L1_TRUNK`. Those pockets build larger primed `w = 2` reservoirs (`z = +3.28`) and release sharper local stick-slip avalanches (`burstiness z = +11.42`) without collapsing orthogonal domains into one entangled global graph (`>=3`-layer span `z = -10.25`, global unsupervised free kills `z = -15.36`).

## 5. Follow-Up 8-Primitive Falsification Gauntlet (`PVFT-GEOMECH-TOPO-PRIMITIVES-01`)

**Standalone Public Repo:** `https://github.com/Atlas3DSS/atlas-geomech-topo-primitives`

Eight geomechanics, materials-science, algebraic-topology, percolation, and order-theory primitives were pre-registered (with prospective priors logged prior to execution) and tested head-to-head against simpler baselines and `R = 100` rewired nulls on the `669`-record thesis-clean corpus (**4 SURVIVED · 4 FALSIFIED**):

| ID | Candidate Primitive | Measured Outcome | Verdict |
|---|---|---|---|
| **P6A** | **Sperner Minimal Antichain Core** (Birkhoff / Duquenne–Guigues) | **`575 -> 111` irreducible clauses (`5.18×` compression)** with **`100.0%` (`1.0000`) exact unit-prop retention** across 30 random orders (`<0.1 ms` pre-MTD2x2 gate). | **SURVIVED** |
| **P4** | **$k$-Core Corona `max w=2` Scheduler** (Dorogovtsev–Goltsev–Mendes) | **Unsup `B` (`w>=3`):** `AUC = 0.2806` (`17` probes to 50%) vs Dynamic Deg `0.1965` (`42`), Static Hub `0.1621` (`47`), Random `0.0912` (`60.4`) = **`2.76×` fewer probes than Static Hub, `3.55×` fewer than Random**. **Canon `A` (`w>=3`):** `0.4948` beats all baselines. | **SURVIVED** |
| **P3** | **Cook–Gordon Cross-Layer 1-Bit Airlock** | Under `10%` injected FP nogoods: cuts false kills **`15.10 -> 4.55` (`-69.9%`)** while lifting true kills **`12.00 -> 17.50` (`145.8%`)** (holds across `5%` & `20%` FP). | **SURVIVED** |
| **P7** | **Deborah Adaptive Throttle** (Little's Law) | Stationary: identical to fixed `cap=6`. Non-stationary latency spikes (`3 -> 16` ticks): **`0` false reconciles & `238` verified** vs `cap=6` (`50` false, `190` verified) & `cap=12` (`137` false, `139` verified). | **SURVIVED** |
| **P2** | **Terzaghi–Biot Gas/Pore Pressure** | Worse than pure `Corona w=2` across every $\gamma \in [0.01, 1.0]$ (`0.3650` vs `0.4948`, `-0.130` AUC). Dead weight. | **FALSIFIED** |
| **P5** | **$H_1$ Unfilled-Cycle Holdout** (`Pre-EXP9 -> EXP9`) | `3,169` hollow triangles hit `4.01%` vs random `4.16%` (`lift = 0.964×`) and degree-stratified null `133.8 ± 9.1` (`z = -0.75, p = 0.801`). | **FALSIFIED** |
| **P1** | **Dieterich–Ruina RSF Online Stickiness** | Beat fixed `λ=1.0` on *mean* (`65.15%` vs `62.22%`, `+2.93 pp`), failed pre-registered **minimax** gate (`61.43%` vs `61.78%`, `-0.352 pp` exploration tax on sticky). | **FALSIFIED** |
| **P6B** | **Flat-Map Inter-Layer Shear Faults** | 2D flat map loses `88.7%` variance (`z = +21.39` vs null) with severe `~0.61` shear *both* intra-layer (`0.619`) and inter-layer (`0.609`; contrast `z = -1.15, p = 0.822`). | **FALSIFIED** |


## 6. Traffic-Flow Physics 4-Primitive Gauntlet (`PVFT-TRAFFIC-FLOW-PRIMITIVES-01`, `att-1e21e646`)

**Standalone Public Repo:** `https://github.com/Atlas3DSS/atlas-traffic-flow-primitives`

Four traffic-flow physics primitives were tested against hard baselines (**1 SURVIVED · 3 FALSIFIED**):
- **T4 Braess Leave-One-Lane-Out (`LOLO`) Gate — SURVIVED:** `15/15` Wardrop Braess traps caught (`0/15` FPR) + `5/5` real attested Atlas GPU ablations (`Late_12_GDN`, `Mid_16L_DMA`, `Cold_Tile128_k1` closed; `EARLY_12_GDN` & `DFlash-2` retained).
- **T1 LWR Shockwave Mirror ($\hat{c} = \Delta q / \Delta \rho \le 0$) — FALSIFIED (`91.3% < 95%` throughput):** Cut p99 latency **`-75.7%`** (`21.63` vs `89.00` static util / `122.20` `fixed_8`) and jam fraction `75.0% -> 10.4%`, but memoryless 1-step probing oscillated continuously around $\rho_c$ (`101` flips, `-8.7%` throughput tax). Requires a crest deadband/cooldown before deployment as a Monkey Beaming / Parliamentarian sonar trigger.
- **T2 Stern 1-in-12 String Damper — FALSIFIED (`-15.1%` var cut vs `>=50%`):** Without physical no-passing conservation, 11 unconstrained software hops at $\alpha\tau = 1.36 \gg 0.5$ regenerate full-amplitude (`5.0`) waves before returning to stage 6 (MAE `2.314` vs global clamp `0.870`).
- **T3 Daganzo $O(N)$ Headway Anti-Bunching — FALSIFIED (`86.4% < 90%` of all-pairs on T3A):** Beat `i.i.d.` dramatically (`T3A` `+61.5%` modes, `pass@16: 40.3% -> 77.3%` at `4.2×` fewer ops; `T3B` `+82.4%` free kills `22 vs 12.06` at `3.0×` fewer ops), yet window `k=3` trailed $O(N^2)$ all-pairs (`86.4%`), and on hub-dominated CDCL probing (`T3B`) `Static Hub Top-12` (`25` kills) beat *both* diversity schedulers.

### 6.1 Targeted V2 Remakes & Final Standing Survivors (`PVFT-TRAFFIC-REMAKE-V2-01`, `att-ba6dde49`)

- **T2-V2 String-Stability Gain Switch — SURVIVED:** Online contraction check ($\hat{g} < 0.95 \to \text{M80}$, $\hat{g} \ge 0.95 \to \text{M81}$) solved **`95.75%`** (`100%` good wells, `91.5%` unstable wells) in `5.55` mean steps vs `66.25%` (`7.04` steps) best baseline (**`+29.5 pp`**).
- **T3-V2 $O(1)$ VL / N-Gram Hash Headway — SURVIVED on Decode/M81, CONFIRMED OFF on Prefill:** Reached **`100.0%`** of $O(N^2)$ all-pairs (`10.20` modes, `88.33% pass@16`) at **`8.65×`** fewer ops (`13,455` vs `116,343`), while confirming prefill diversity hurts vs hub targeting (`12` vs `25` free kills).
- **T1-V2 LWR Crest-Deadband Sonar — FALSIFIED (Brine Pool):** Lifted throughput **`+31.2%`** (`74.61` vs `56.88`), p50 (`14.0` vs `83.0`), and cut jams `75.0% -> 7.7%`, but linear `-1` backoff during abrupt `8 -> 3` drops held p99 cut vs `static_util` at `-58.0%` (`2.0 pp` short of `-60%` gate). Parked in Brine Pool pending multiplicative AIMD backoff.
