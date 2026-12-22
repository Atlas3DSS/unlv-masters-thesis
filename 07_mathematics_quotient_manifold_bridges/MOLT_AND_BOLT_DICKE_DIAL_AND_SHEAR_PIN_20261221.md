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

## 3. Falsifiable Silicon Test Protocol
Evaluated on `quincy` V100 (`3.000 bpw` `6-gon` QAT/STE on `enwik8`, matched `1,200` batches, unseen `95M..97M`) comparing:
1. `baseline_8L` (`8` blocks, `8L` eff),
2. `dial_6plus1_sym2tap` (`7` blocks, `8L` eff),
3. `dial_7plus1_compound_3_2` (`8` blocks, `9L` eff + shear-pin residual norm ratio across the `3|2` seam),
4. `dial_8plus1_sym3tap` (`9` blocks, `11L` eff, `3` private RMSNorm slots, exact `Toggle-OFF = 0.0`),
5. `ceiling_12L` (`12` blocks, `12L` eff).
