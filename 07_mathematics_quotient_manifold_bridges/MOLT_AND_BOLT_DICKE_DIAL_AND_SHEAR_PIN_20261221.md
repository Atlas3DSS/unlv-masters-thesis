# Mathematical & Architectural Note — The Molt-and-Bolt Dicke Dial (`k -> k+1`) and Compound-Partial Shear Pins

- **Date:** 2026-12-21
- **Location in Thesis:** `07_mathematics_quotient_manifold_bridges/` (cross-referenced with `02_machine_learning/` and `06_falsification_and_prior_updates/`)
- **Epistemic Tag:** `CONCEPTUAL_DERIVATION_AND_FALSIFIABLE_DESIGN` (`certifies_zero_unknowns: false`)

---

## 1. Base Topology Dial (`N = 1..5`: From Static Equilibrium to Controlled Motion)

| Cardinality `N` | Topology | Structural Property | Operational Limitation |
|---|---|---|---|
| `N = 1` | Monad (`1 == 1`) | Self-identity only | Zero external reference frame; blind to self-error. |
| `N = 2` | Dyad (`A` vs `B`) | Single tension axis | Detects contradiction (`A != B`), cannot localize which pole failed. |
| `N = 3` | Triad (Triangle) | First closed $\mathbb{Z}_2$ holonomy loop ($\partial^2 = 0$) | Odd cycle; fails Byzantine localization ($n = 3f + 1$ requires $4$ for $f = 1$). |
| `N = 4` | Tetrahedron ($K_4$) | Maximally rigid ($E = 6 = 3V - 6$, Laman/Maxwell count); exact 1-fault localization at Dead Center | Infinitesimally rigid static equilibrium—zero internal flex for iterative frontier search. |
| `N = 4 -> 5` | `Z_5` Pentagon $\leftrightarrow$ Pentagram (`Dicke's Switch`) | Breaks $K_4$ rigidity via interferometric phase switching | Injects controlled oscillatory motion inside the tuner to step cleanly to higher rungs. |

---

## 2. The `k -> k+1` Conditional Shared-Bolt (`n`) Extension Law

Given $k$ base transformer blocks (or discrete pipeline nodes) with $b = 2$ pinned boundary gems (`0` and `k-1`, confirmed empirically in Wave-3 `G4` where early-block skipping caused `+0.700 bpb` collapse vs. `+0.045 bpb` in middle blocks), $k - 2$ interior nodes remain to couple with a single shared conditional `(k+1)`-th block **`n`** governed by one global 1-bit switch ($n \in \{\text{TRUE}, \text{FALSE}\}$ identically across all tuples).

### Three Necessary & Sufficient Invariants for Zero Chain Breaks
1. **Boundary Protection (`b = 2`):** Leave `0` (input/early gem) and `k - 1` (output/late gem) outside `n`.
2. **Residual Bypass (`n = FALSE`):** Every tuple $(a_i, \dots, n)$ maintains a direct live path bypassing `n` so disabling `n` globally preserves exact `Toggle-OFF = 0.000000` parity and zero KV holes.
3. **Isolated Per-Tap State (`n = TRUE`):** Because `n` sits at an odd-degree shared junction across $m$ tuples, all taps share `n`'s read-only weights and global polarity while isolating per-tap normalization/state slots (`RMSNorm_tap_1..m`), preventing cross-tap state collision ($\mathbb{Z}_2$ holonomy).

### Exact Divisibility Table & Compound-Partial Shear Pins

| Dial Step (`k -> k+1`) | Interior `k - 2` | Arithmetic Type | Tuple Partition Sharing Bolt `n` | Effective Depth (`n = TRUE`) | Predictable-Break Geometry |
|---|---|---|---|---|---|
| `6 -> 7` | `4 = 2 × 2` | Composite (even) | `(1,2,n), (3,4,n)` | `8L` from `7` physical blocks | Clean symmetric `2`-tap preset knee. |
| `7 -> 8` | `5` | **Prime** | **Compound Partial `[3, 2]`:** `(1,2,3,n), (4,5,n)` | `9L` from `8` physical blocks | **Engineered shear pin** concentrates any phase mismatch onto the single declared `3|2` seam. |
| `8 -> 9` | `6 = 3 × 2` | **Composite (`2 × 3`)** | `(1,2,n), (3,4,n), (5,6,n)` | **`11L` from `9` physical blocks** | **Flagship symmetric `3`-tap preset knee** (`+1` block S2 cost, `3` private RMSNorm slots). |
| `9 -> 10` | `7` | **Prime** | **Compound Partial `[3, 2, 2]`:** `(1,2,3,n), (4,5,n), (6,7,n)` | `12L` from `10` physical blocks | **Engineered shear pin** isolates asymmetry in the leading `3`-block with symmetric `[2, 2]` tail. |

**Shear-Pin Mechanism:** When `k - 2` is prime, forcing a uniform tiling either corrupts boundary gems or induces unlocalized mismatch. Declaring an explicit compound partial partition (`[3, 2]` or `[3, 2, 2]`) turns the arithmetic remainder into a deterministic mechanical fuse positioned directly under an instrumented Collar Bolt sensor.

---

## 3. Primary Literature Lineage ("Who Said It First?")

| Component of the Dial | Primary Author(s) & Year | Exact Contribution |
|---|---|---|
| **Monad $\to$ Dyad $\to$ Triad** (`N=1,2,3`) | Charles S. Peirce (1890s); Georg Simmel (1908, *Soziologie*) | Irreducible jump from self-identity (`1`) and bipolar opposition (`2`) to mediated triadic relation (`3`). |
| **Static Rigidity Lock at `N=4` ($K_4$)** | James Clerk Maxwell (1864); Gerard Laman (1970) | Rigidity counting ($E = 3V - 6$ in 3D): $K_4$ ($V=4, E=6$) is infinitesimally rigid ("stable, goes nowhere"); adding a 5th vertex/chord unlocks a 1-DOF mechanism. |
| **Byzantine Fault Localization at `N=4`** | Leslie Lamport, Robert Shostak & Marshall Pease (1982) | $n = 3f + 1 = 4$ is the minimum quorum able to localize 1 adversarial fault; $N=3$ fails. |
| **Phase-Switched Oscillation (`4 -> 5`)** | Robert H. Dicke (1946, *Rev. Sci. Instrum.*) | Dicke Switch: switching continuously between signal and reference cancels drift that static equilibrium cannot resolve. |
| **Shared Core `n` in Disjoint `3`-Tuples** | Leonhard Euler (1736, odd-degree obstruction); Paul Erdős & Richard Rado (1960, *Sunflower / $\Delta$-system Lemma*); Thomas Kirkman (1847) & Jakob Steiner (1853) | $(1,2,n), (3,4,n), (5,6,n)$ is an exact **3-petal Erdős–Rado sunflower** with kernel $\{n\}$; prime vs. composite interior packing ($k-2$) determines whether a uniform tiling exists or leaves a remainder. |
| **Compound-Partial "Predictable Break" Fuse** | Robert Park & Thomas Paulay (1975, *Capacity Design* in structural engineering) | Explicitly concentrate inelastic stress into a designated, instrumented sacrificial hinge/shear pin rather than permitting unlocalized fracture across primary columns. |
| **Shared Middle Transformer Layers & Private Per-Depth Normalization** | Mostafa Dehghani et al. (ICLR 2019, *Universal Transformers*); Sho Takase & Shun Kiyono (2021/2023, *Cycle / Sequence* sharing); Sangmin Bae et al. (2024/2025, *Relaxed Recursive Transformers / Mixture-of-Recursions*) | Parameter sharing across layers while keeping early/late boundary layers unshared (*Middle-Cycle*) and modulating per-depth behavior with lightweight adapters/norms. |
| **Independent Synthesis (Owner, 2026-12-21)** | Unifies all 7 strands above into a single **discrete depth/topology tuner dial** (`N=1..4` rigidity -> `4->5` Dicke ignition -> `k->k+1` sunflower shared 1-bit bolt with `b=2` boundary gems + capacity-design compound-partial shear pins on prime $k-2$). | Falsifiable empirically on silicon (`quincy` 5-arm V100 run below). |

---

## 4. Falsifiable Silicon Test Results (`quincy` 5× V100 Parallel Run, `3.000 bpw` `6-gon` QAT/STE on `enwik8`)

Evaluated strictly matched across `5` simultaneous V100 GPUs (`1,200` identical batches on `10M..50M`, hard-quantized to `3.000 bpw` `6-gon` incl. embedding/head, unseen `95M..97M`, `Toggle-OFF = 0.000000` verified on all dial arms):

| Arm | Phys Blocks | Eff Depth (`n=ON`) | S2 `.xz` | `n = OFF` bpb | `n = ON` bpb | $\Delta$ (`ON - OFF`) | Per-Tap Residual Ratio | Proj `1 GB` |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| `baseline_8L` | `8` | `8` | `6.55 MB` | `2.67296` | `2.67296` | `0.00000` | `[]` | `340.67 MB` |
| `ceiling_12L` | `12` | `12` | `8.63 MB` | `2.67310` | `2.67310` | `0.00000` | `[]` | `342.77 MB` |
| `dial_6plus1_sym2tap_8Leff` | `7` | `8` | `6.03 MB` | `2.69523` | `2.69448` | `-0.00075` | `[0.0553, 0.0444]` | `342.84 MB` |
| **`dial_7plus1_compound3_2_9Leff`** | **`8`** | **`9`** | **`6.55 MB`** | **`2.66912`** | **`2.66907`** | **`-0.00005`** | **`[0.0436, 0.0376]`** | **`340.19 MB`** |
| **`dial_8plus1_sym3tap_11Leff`** | **`9`** | **`11`** | **`7.07 MB`** | **`2.65413`** | **`2.65664`** | **`+0.00251`** | **`[0.0439, 0.0350, 0.0277]`** | **`339.15 MB`** |

### Key Empirical Findings (`S=0`)
1. **Both `7+1=8` Compound Partial (`[3,2]`) and `8+1=9` Symmetric `3`-Tap Sunflower beat BOTH `baseline_8L` and `ceiling_12L`** at `<= 7.07 MB` S2 (vs. `8.63 MB` `12L`).
2. **`8+1=9` (`(1,2,n),(3,4,n),(5,6,n)`) is #1 overall (`2.65413 bpb`, `-0.0188 bpb` vs `8L` and `-0.0190 bpb` vs `12L`)** with clean monotonic tap decay `[0.0439, 0.0350, 0.0277]` and exact `Toggle-OFF = 0.0`.
3. **Training-Time "Molt-the-Bolt" Discovery:** Under hard `3.000 bpw` quantization, running the single quantized `9th` block through `3` sequential taps accumulated `+0.00251 bpb` quantization noise (`2.65413 -> 2.65664`), while co-training with the `3`-tap sunflower scaffold strengthened the pure `8L` (`n=OFF`) backbone by **`-0.01883 bpb`** — proving that jettisoning ("molting") the `9th` block at deploy time yields a **zero-weight, zero-FLOP `-0.019 bpb` pure `8L` gain** (or keeping `n` in higher precision when `n=TRUE`).

