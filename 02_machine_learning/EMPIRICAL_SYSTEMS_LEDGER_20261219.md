# Empirical Machine Learning & Systems Ledger (Verified through 2026-12-20)

Every measurement below comes from real weights, frozen post-cutoff or zero-contamination synthetic evaluation benchmarks, deterministic replay checks, and sealed read-only (`0444/0555`) SHA-256 vaults. Negative results and confound kills are listed alongside positive results at equal prominence.

---

## 1. Cross-Engine 3-Tier Determinism (`Qwen3.5` / `Qwen3.8` Dyad — Gate 0)

Evaluated on `57/57` frozen post-cutoff December 2026 `UncheatableEval` documents (`corpus sha256 = 3dbd7d9d360e9bc4`, tokenizer-invariant `bits/byte = (total_nll_nats / ln 2) / total_utf8_bytes`).

| Runtime & Model | Hardware | VRAM (GiB) | Speed (tok/s) | Dec 2026 `bpb` | Cross-Tier Parity |
|---|---|---:|---:|---:|---|
| PyTorch/HF `Qwen3.5-4B` BF16 (hot VRAM) | RTX 3090 (`sm_86`) | `9.24` | `22.34` | `1.206869` | Bit-exact across VRAM == Pinned RAM (`0.446 tok/s`) == NVMe mmap (`0.032 tok/s`), SHA `d5aa8819...` |
| Native `atlas-ingine` `Qwen3.5-4B` BF16 | Tesla V100 (`sm_70`) | `8.06` | `70.72` | `1.206895` | `|Δbpb| = 2.6×10⁻⁵` vs PyTorch; `96/96` bit-exact on `--kv-fp8`; `3.17×` faster than PyTorch 3090 |
| Native `atlas-ingine` `Qwen3.8-Flash-Next` (`512E` Cleaved MoE) | Tesla V100 (`sm_70`) | `8.85` – `17.0` | `6.18` – `8.33` | `1.096505` | 3/3 bit-exact LRU parity across `25.2G == 17.0G == 8.85G` (`sha=c1a968d0...`), `-0.1104 bpb` vs 4B |
| Native `atlas-ingine` `Qwen3.8-27B-NVFP4` (Dense) | Tesla V100 (`sm_70`) | `19.7` | `17.97` | `1.018387` | `-0.1885 bpb` vs 4B |

---

## 2. Gauge-Permuted Tile-Aligned MLP-`I` Neural-FPGA Sockets (Gate 1)

Profiled SwiGLU channel importance $s_{l,i} = \mathbb{E}[|\text{SiLU}(W_{\text{gate},l}[i]x)\cdot(W_{\text{up},l}[i]x)|]\cdot\|W_{\text{down},l}[:,i]\|_2$ on `16` disjoint calibration passages (`0` overlap with `57` Dec 2026 test docs), jointly permuted `(gate, up, down)` per layer, and physically truncated tail blocks aligned to `tile = 128` and `tile = 256` (`0` FLOP / `0` HBM on idle sockets).

### `Qwen3.5-4B` (`32` layers, `I = 9216 = 36×256`, FP32 on V100)

| Condition | `I_active` | Cleave % | Dec 2026 `bpb` | `Δbpb` vs Base | Finding |
|---|---:|---:|---:|---:|---|
| Unpermuted baseline | `9216` | `0.00%` | `1.206938` | `0.000000` | Reference |
| Exact SwiGLU gauge permutation | `9216` | `0.00%` | `1.206937` | `-0.000001` | `max_logit_diff = 1.65×10⁻⁵`, bit-exact greedy parity |
| Cold tail `tile=128`, `k=1` | `9088` | `1.39%` | `1.206025` | **`-0.000913`** | **Pruning 128 dead channels/layer improved held-out `bpb`** |
| Cold tail `tile=256`, `k=1` | `8960` | `2.78%` | `1.210311` | `+0.003373` | Physical slice matches zero-mask bit-for-bit |
| Cold tail `tile=256`, `k=2` (safe knee) | `8704` | `5.56%` | `1.220514` | `+0.013576` | Largest `tile=256` cleave within `<= 0.015 Δbpb` |
| Cold tail `tile=256`, `k=4` | `8192` | `11.11%` | `1.245047` | `+0.038109` | Beats 3-seed random null by **`-0.0832 bpb`** (`1.3282`) |
| Hot head drop `tile=256`, `k=4` | `8192` | `11.11%` | `3.123078` | `+1.916140` | Sanity upper bound (`+1.878 bpb` worse than cold tail) |

- **Cross-Engine Independent Native C++/CUDA Replication (`atlas-ingine`, `sm_70` V100 & `sm_89` RTX 4090):** Applying our exact `g1_mlp_i_socket_map_qwen35_4b.json` inside native C++/CUDA `Qwen38DenseBackend` (`8,252 MiB` VRAM, `0 B` overhead) reproduced every number independently: `base = 1.206895` vs `perm_k0 = 1.206897` (`96/96` exact SHA `c86aceffe6020018`), **`tile=128 k=1` (`I=9088`) `= 1.205996` (`-0.000899` improved, `70.76 tok/s`)**, safe knee `tile=256 k=2` (`I=8704`) physical slice `1.220509 == zero-mask 1.220509` (`0.000000` diff, `71.87 tok/s`), and `11.11%` collar `1.245046` vs 3-seed random `1.315361` (`+0.0703 bpb`) and hot `3.122991` (`+1.8779 bpb`). All `4` socket GPU CTest gates passed with **`32/32` `compute-sanitizer` (`memcheck/initcheck/synccheck/racecheck`) clean (`0` errors / `0` hazards)** and cross-arch `sm_70 == sm_89` `0-ULP` parity (SHA `2e19d682e7624b7d`).
- **Out-of-Distribution Multilingual Pruning Trap & Balanced / Half-DMA Remedy (`50/50` strict disjoint cal/eval across `english_prose`, `code_only`, `formal_math_logic`, `16`-language `multilingual_non_english`, plus `32/32` verbatim QA):**
  - *Trap exposed:* Pruning `5.56%` (`tile=256 k=2`) using English-only calibration remained safe on formal math (`+0.0144 bpb`) and rare-entity verbatim QA (`100.0%` `32/32` even at `11.11%` cleave), **but degraded non-English languages by `+0.0819 bpb` (`+0.1607` at `11.11%` — `4×`–`6×` worse!)**. Pairwise `4×4` domain Jaccard imaging directly exposed a **shared mid-layer skeleton (`L8–L23`, hottest Jaccard `0.38–0.61`)** flanked by **domain-local early/late charts (`L0–L7`, `L24–L31`; math-vs-multilingual coldest Jaccard `0.058`, hottest `0.158`)**.
  - *Remedy A (Static Balanced 4-Domain Max Calibration):* Cut multilingual OOD penalty **`3.54×`** at `5.56%` (`+0.0484 → +0.0137 bpb`) and **`2.65×`** at `11.11%` (`+0.1116 → +0.0422 bpb`) while keeping English identical (`+0.0105` vs `+0.0107`).
  - *Remedy B (Domain-Routed `11.11%` Hot-Swap Socket Cartridges at Matched `I_active = 8,192`):* Matched multilingual cartridge dropped penalty further to `+0.0340` (`-0.0152` vs mean mismatch); hot-swapping **ONLY `L0–L7` & `L24–L31` (`50%` less async DMA!)** beat full-32L swapping on `3/4` domains (`code +0.0288`, `english +0.0305`, `math +0.0324`) while capturing `95%` of the multilingual rescue (`+0.0375`).
  - *Drop-In V2 Multilingual-Balanced Socket Map Export (`att-5b6829a0`):* Exported a full drop-in `atlas_g1_mlp_i_socket_map/v1` JSON (`0-ULP` gauge parity: `base == perm = 1.206938`, bit-exact greedy SHA `77331aca82878fa7`) keeping `57/57` Dec 2026 `UncheatableEval` strictly within `<= 0.015` at `tile=256 k=2` (`+0.014722`) while cutting held-out 16-language multilingual penalty `3.0×` (`+0.0275` vs `+0.0819`, math `+0.0115`) and `tile=128 k=1` multilingual to `+0.0033` (`5.6×` better); 3-seed causal shuffle collar `+0.0781 bpb` (`+1.827` vs hot).
- **Quantization micro-audit (`gs = 16` 4-bit active MLP):** Deterministic `rtn` (`bpb = 1.228899`) beat single-shot inference `sr` (`1.242695`).
- **Scale-law boundary (`Qwen3.5-0.8B`, `I = 3584 = 14×256`):** Ordering held (`causal_shuffle_collar_drop = +0.188 bpb`), but even `k = 1` (`7.14%`) exceeded `0.015 Δbpb` (`status = fail`). Neural-FPGA tail cleaving requires `>= 4B` MLP width.

---

## 3. Tick-Tock Pre-RoPE NVMe KV-Cache Beaming on Hybrid 3:1 Models (`Qwen3.5-4B` & `0.8B`)

`Qwen3.5-4B` has `32` layers = `24` Gated DeltaNet (`linear_attention`, no KV-cache) + only `8` `full_attention` (`TOCK`) layers (`n_kv_heads = 4`, `head_dim = 256`). Offline pre-encoded facts stored **pre-RoPE** in 4-bit (`~82.5 KB / TOCK layer` for a ~`75`-token slab) are staged `NVMe → pinned RAM` ahead of time and DMA'd `pinned RAM → GPU` in `163–597 µs` — completely hidden inside the measured `4,555 µs` `3`-DeltaNet `TICK` compute window.

### 3.1 Unmemorized Synthetic Ledger Recall, Precision Cliff, and Minimal Layer Core (`N = 32`)

| Arm (`0` fact prefill FLOPs, `0` DeltaNet fact pass) | Exact Match | Mean Target NLL | Bytes / Slab | Notes |
|---|---:|---:|---:|---|
| `A0` No-context null | `0.0%` (`0/32`) | `34.409` | `0 B` | Proves zero pretraining leakage |
| `A9` Mismatched-fact KV null | `0.0%` (`0/32`) | `28.753` | `2.60 MB` | Wrong fact KV = `0%` |
| `A1` Exact text full prefill (ceiling) | `100.0%` (`32/32`) | `0.246` | `288 B` text | Pays full `32`-layer prefill (`119.6 ms`) |
| `A2` All-8 `TOCK` FP16 | `100.0%` (`32/32`) | `0.444` | `2.60 MB` | Prefill `80.9 ms` (`1.48×` faster) |
| `A3` All-8 `TOCK` Q8 | `100.0%` (`32/32`) | `0.456` | `1.31 MB` | Zero quantization loss |
| **`A3b` All-8 `TOCK` Q4** | **`100.0%` (`32/32`)** | **`0.345`** | **`659 KB`** | **Exact lossless precision floor (`79.2 ms`)** |
| **`K7` Top-7 `TOCK` (drop `L3`) Q4** | **`100.0%` (`32/32`)** | **`0.272`** | **`563 KB`** | **Lowest beamed NLL (`+0.026` vs full text)** |
| **`K5` Minimal core (`[L7,L11,L15,L19,L27]`) Q4** | **`100.0%` (`32/32`)** | **`0.480`** | **`402 KB`** | **`84.4%` of 32-layer model untouched** |
| `Q3` (3-bit) / `Q2` (2-bit) on all-8 | `58.3%` / `0.0%` | `1.711` / `83.28` | `498 KB` / `335 KB` | Sharp quantization cliff below 4-bit |

- **Cross-scale replication:** Identical **`100.0%` (`32/32`)** on `Qwen3.5-0.8B` (`A2`, `A3`, `A3b`, `K7`).
- **NoPE position-invariance radius (`Qwen3.5-4B` `75%` NoPE key dims):** `100.0%` exact match across offsets `0`, `512`, `4,096`, and **`32,768`**; `95.8%` at `131,072`; collapses to `8.3%` at `524,288`.

### 3.2 Multi-Hop Compositional Beaming, `1,000`-Fact Router, and Long-Slab Speedup Curve

- **Single-Chain Multi-Hop Composition (`N = 24` each, 1 unique `AuthCode`, `0` competing chains):** Forward & scrambled independent Q4 NVMe slabs hit `100.0%` across 2-hop (`[A,B] == [B,A]`), 3-hop (`[A,B,C] == [C,A,B]`), 4-hop (`NLL = 0.442`), and 5-hop (`NLL = 0.482–0.493`). **CRITICAL SELF-FALSIFICATION BELOW:** adding even ONE competing rival chain breaks `TOCK`-only beaming!
- **`1,000`-Entity SQLite `O(1)` NVMe Router (`N = 32` queries, `K = 1` pre-routed slab):** **`100.0%`** exact match; `82.8 µs` SQLite lookup, `1.91 ms` NVMe→Pinned, `3.28 ms` H2D, `77.99 ms` query prefill.
- **Long-Slab Speedup Crossover (`N = 12` per length, `K7-Q4 + 12-tok index bridge` vs Full Text Prefill):**
  - `L = 512` tokens: **`100.0%`** (`95.6 ms` vs `458.5 ms` = **`4.80×`** speedup; `all8_q4` alone `100%` at `77.9 ms` = `5.88×`)
  - `L = 1,024` tokens: **`100.0%`** (`99.1 ms` vs `814.3 ms` = **`8.22×`** speedup; `all8_q4` alone `100%` at `78.6 ms` = **`10.37×`**)
  - `L = 2,048` tokens: **`100.0%`** (`142.5 ms` vs `2,433.5 ms` = **`17.08×`** speedup; `all8_q4` alone `91.7%` at `117.5 ms` = **`20.72×`**)
- **Real Post-Cutoff Dec 2026 `UncheatableEval` Open-Domain Prose (`57/57` docs, 50% prefix beamed as Q4 `TOCK`-only slab, 0 DeltaNet state):**
  - `no_prefix = 1.296044 bpb` → `exact_text_full = 1.043023 bpb` (total context gain `-0.2530 bpb`).
  - `beam_q4_all8_tock = 1.171238 bpb` (**`49.33%`** of total context conditioning recovered; **0 loss vs FP16 `1.171663 = 49.16%`**; `beam_q4_5core = 1.216648 = 31.38%`). Per-domain Q4 all-8 recovery: `narrative_humanities 68.5%`, `code 49.1%`, `technical_spec 45.4%`, `ancient_translation 38.1%`.
- **Honest Mechanistic Falsification — Why `TOCK`-Only Fails Multi-Entity Competition (`2×2` Root-Cause Isolation):**
  - **Rival-Chain Anti-Shortcut Kill (`N = 24`, 2 competing chains & 2 competing `AuthCode`s):** While `exact_text` held **`100.0%`**, `indep_tock_q4` collapsed from `100%` to **`33.3%`** on Rival-2Hop (`58.3%` rival-code confusion) and **`45.8%`** on Rival-3Hop (`54.2%` rival-code confusion); `indep_tock_fp16` (`37.5% / 45.8%`) ruled out Q4 quantization. Even **`joint_tock_zero_deltanet`** (all slabs prefilled *jointly*, zeroing *only* query-time DeltaNet state!) dropped to `58.3% / 62.5%`.
  - **`K = 4` Parallel Distractor Smoking Gun:** `exact_text` scored **`100.0%`** (`[1.0, 1.0, 1.0, 1.0]` across slots 0..3). `joint_tock_zero_deltanet` scored **`25.0%`** with slot accuracy **`[1.0, 0.0, 0.0, 0.0]`** (`picked_slot0_rival_rate = 75.0%`, `other_non_code = 0.0%` — literally picking Slot 0 `24/24` times!). Distinct-schema independent slabs (`20.8%`), 512-tok RoPE gaps (`8.3%`), chat-marker stripping (`20.8%`), and single packed pages (`K=4: 45.8% → K=8: 25.0% → K=16: 12.5%`, vs `exact_text 100%`) proved that **`24` Gated DeltaNet recurrent states are load-bearing for multi-entity routing**.

### 3.3 Full Hybrid State Beaming (`Q4 TOCK KV + O(1) Q8 GDN Recurrent State` — Complete `2×2` Proof)

Because Gated DeltaNet's `24` recurrent + conv states are **fixed-size `O(1)` independent of sequence length $L$** (`12.75 MB` Q8 / `6.75 MB` Q4 on `Qwen3.5-4B`; `4.92 MB` Q8 on `Qwen3.5-0.8B`), beaming them alongside 4-bit `TOCK` KV caches at `0` prefix prefill FLOPs resolves the `TOCK`-only routing cliff completely:

| Benchmark (`Qwen3.5-4B`, `0` prefix prefill FLOPs) | GDN-Only (`FP16`) | `TOCK`-Only (`Q4`) | **Full Hybrid (`Q4 TOCK + Q8 GDN`)** | Full Exact Text |
|---|---:|---:|---:|---:|
| **`57/57` Post-Cutoff Dec 2026 Prose `bpb`** | `1.4026` (`-42.1%`) | `1.1565` (`55.1%`) | **`1.0458` (`98.90%` recovery!)** | `1.0430` (`100%`) |
| **Packed Page `K = 4` Competing Facts (`N = 24`)** | `0.0%` | `54.2%` | **`100.0%` (`4.23×` speedup)** | `100.0%` (`316.9 ms`) |
| **Packed Page `K = 8` Competing Facts (`N = 24`)** | `0.0%` | `20.8%` | **`100.0%` (`6.70×` speedup)** | `100.0%` (`506.9 ms`) |
| **Packed Page `K = 16` Competing Facts (`N = 24`)** | `0.0%` | `12.5%` | **`100.0%` (`12.23×`, `78.0 vs 953.6 ms`)** | `100.0%` (`953.6 ms`) |
| **Rival-2Hop (`2` competing chains/codes, `N = 24`)** | — | `33.3%` | **`100.0%` (`NLL = 0.164044`)** | `100.0%` (`0.164048`) |
| **Rival-3Hop (`2` competing chains/codes, `N = 24`)** | — | `45.8%` | **`100.0%` (`NLL = 0.2330`)** | `100.0%` (`0.1944`) |

- **GDN Layer-Subset Pareto Discovery (`att-dca49af5`):** Surprisingly, **`EARLY_12_GDN` (`L0–L15`, `6.375 MB` Q8 = half state!)** preserved **`100.0%` (`24/24`, `NLL = 0.3848 < all-24 0.3875`)** on Packed `K = 16` and `89.5%` prose `bpb`, whereas `LATE_12_GDN` (`L16–L31`) collapsed to `12.5%` and `UPPER_16_GDN` (`L8–L31`, missing ONLY `L0–L7`!) collapsed to `16.7%` — isolating multi-entity routing to the earliest GDN layers (`L0–L7`).
- **Long-Context Packed `K = 16` Speedup Curve (`att-dca49af5`):** At `L = 1,249` tok: **`100.0%`** (`13.65×` speedup); at `L = 2,031` tok: matched `exact_text` `58.3%` (`22.03×`); at **`L = 4,090` tokens**: **`100.0%` (`12/12`, `NLL = 0.5962 < exact_text 0.6010`) at `37.475×` prefill speedup (`89.1 ms` vs `3,339.7 ms`; `TOCK`-only `8.3%`)**.
- **Dynamic Live Fact Revision & `32,768` Position-Offset Shift Invariance (`att-a9142f2e`):** Appending a 28-token live revocation delta on top of a pre-baked `K = 16` Hybrid Slab achieved **`100.0%` (`16/16`) `NEW_CODE` (`0%` stale old) AND `100.0%` (`16/16`) unmodified-neighbor retention** on `Q4 TOCK + Q4 GDN` (`93.75%` on `Q8 GDN`, vs `68.75%` `TOCK`-only). Shifting the `K = 16` packed slab across RoPE offsets `0`, `512`, `4,096`, and **`32,768`** held **`100.0%` (`16/16`) with NLL invariant to `4×10⁻⁶` nats** (`0.361846` vs `0.361842`).
- **Cross-scale replication (`Qwen3.5-0.8B`):** Identical superadditive synergy on `57/57` Dec 2026 docs (`GDN-only = -39.0%`, `Q4 TOCK-only = 50.6%`, **`Q4 TOCK + Q8 GDN = 97.36%`**; `Q4 GDN = 59.6%`) and **`100.0%` (`24/24`)** on Packed `K = 4, 8, 16` (`4.19×` speedup).
- **Honest Algebraic Kill (Non-Abelian GDN State Composition):** Naively summing, averaging, or decay-weighting independently pre-encoded GDN states across `K = 4` separate slabs failed (`8.3%–25.0%` on `4B`, `20.8%–25.0%` on `0.8B`) because DeltaNet's delta-rule update $S_t = \alpha_t S_{t-1}(I - \beta_t k_t k_t^\top) + \beta_t v_t k_t^\top$ is non-commutative. Therefore, pre-baking **page- or document-level Hybrid NVMe Slabs** (not naive independent-state summation) is the exact lossless systems primitive.

### 3.4 Empirical Graph Isomorphism Symmetry-Breaking Audit (`12` Canonical Pairs, Zero Complexity Claims)

On `12` canonical pairs (`6` isomorphic relabelings + `6` `1-WL`-indistinguishable non-isomorphic pairs including Shrikhande vs $4\times 4$ Rook `SRG(16,6,2,2)`, $C_6$ vs $2K_3$, $Q_3$ vs Wagner $M_8$, Pentagonal Prism vs Petersen, and Octagonal Prism vs Möbius-Kantor): `1-WL` global color smoothing scored **`50.0%`** (`0.0%` hard non-iso separation), raw `Qwen3.5-4B` prompt-only scored **`66.7%`**, exact Individualization-Refinement + WL + sparse nogood pruning scored **`100.0%`** (`189` total nodes across all 12 pairs vs `714` unpruned nodes on `n <= 10` alone), and `Qwen3.5-4B` + Verified-Ledger certificate scored **`100.0%`** (`certifies_zero_unknowns = false`, zero worst-case complexity claims).

---

## 4. Batched Parallel Masks, Fast-Weight Repulsion, and Confound Kills

| Mechanism Tested | Verified Positive Behavior | Honest Falsification / Boundary |
|---|---|---|
| **`B = 4` Shared-HBM Parallel Tile Masks (`144–288 B`)** | **`3.767×`** speedup vs `4×` sequential on `4B` (`3.805×` on `0.8B`), `0.0` instant `M = 1` reset diff. | Unpermuted `{0,1}` & raw signed `{-1,0,+1,+2}` hurt unseen symbolic NLL (`5.97 → 9.18 / 13.80`); gentle `±6%` gains on G1-permuted tiles acted as generic regularizers (`5.71` vs mismatched-prose `5.39`). |
| **Schmidhuber 1991/1993 FWP `+A` vs Anti-Hebbian `-C` (`2×2` Array)** | `7/7` pass on easy capitals (`2.50×` `B=4` speedup, `|ρ_ab| = 0.260`, `C_wide` margin `7.92` vs base `4.66`, `+0.013` non-same-token neighbor delta). | **Killed under hostile zero-oracle Loop-2 testing (`40/40` hard override failures):** `-C` recovered **`0.0%`** (vs `12.5%` output logit-ban and `87.5%` verbal rejection) while cutting same-token innocent accuracy from `95.0% → 67.5%` at `c_max = 0.12`. |
| **Strictly Read-Only `144 B` Bitmask-`XOR` Bluff Probe** | Separated prompt-shifted confident lies from grounded prompts (`AUROC = 0.986 / 1.000` vs logit entropy `0.6025`). | **Killed under strict zero-confound identical-operator testing (`240` `3d × 3d` multiplications):** `144 B` XOR/ridge dropped to **`0.502–0.514` (chance)** while logit entropy retained `0.657` overall / `0.783` low-entropy. |
| **Hardware Fiducial Pins / Loop Dropout / ParaTTT / Theta AE** | 3-silicon (`SM70/SM86/SM89`) outlier/SwiGLU-margin pins `ρ >= 0.9935`; Loop Dropout `+49.4 pp` at `t=2`; ParaTTT `130×` CUDA speedup + Slotine brake; Theta gauge cosine `1.0000`. | Bulk isotropic KL fiducials failed (`p = 0.154`); Loop Dropout failed on continuous Euler ODEs (`0.0878` vs `0.1095`); Gated DeltaNet beat 2-layer ParaTTT by `+18.43 pp` on short-context recall; `2×` weight AE collapsed 4-bit parity to `2.08%`. |
| **Nogood Hypergraph Percolation (`PVFT-NOGOOD-HYPERGRAPH-SLIP-01`, `669` thesis-clean nogoods vs `R=200` rewired nulls)** | `86.4%` ternary+ (`w>=3`); logistic percolation `R² = 0.992` crushes linear (`ΔAIC = -129.4`) & exp (`-135.4`); 3-way motif repeat mass `z = +11.06` (canon) / `+52.40` (unsup), burstiness `z = +11.42`, primed `w=2` reservoir `z = +3.28` (`p = 0.00995`); `+87` EXP9 blind MTD edges (`+14.5%`) yielded `+39.9%` free kills (`2.74×`). | **Honest null split:** total random-order canonical free kills did NOT beat degree/width-preserving null (`17.03` vs `16.36 ± 0.70`, `z = +0.95, p = 0.388`), and global unsupervised free kills were *lower* (`z = -15.36`) with fewer `>=3`-layer spans (`z = -10.25`) — proving degree+ternary arity drives the S-curve while real topology concentrates failures into modular 3-way pockets. |

---

## 5. Manifold-Aware Tokenization (`Gutenberg's Manifold`), Blackwell KV Floor, and Pre-Registered Optical-Flea Molt (`2026-12-19` Evening)

| Experiment / Pre-Registration | Verified Silicon Result (or Pre-Registered Kill Gate) | Honest Falsification / Hard Boundary |
|---|---|---|
| **`PVFT-MANIFOLD-TOKENIZER-4SWITCH-02`** (`att-83cbaa8e`, `Atlas3DSS/gutenbergs-manifold`, real `uint8` 2xINT4 bit-packing + `504,752` verified OSS words on Blackwell) | `enwik8` lossless `H(Z|X)=0` bijection (`0` collisions): **`1.84514` vs `1.95488` (`-0.10974 bpb`, `281.0x` MDL ROI)**; tiled `BLOCK_T=64` **`Dense Uniform INT4` FlashDecoding hit `0.0371 ms` (`37.1 us`)** at `d_head=64, ctx=2048` (`0.0` parity err). | **`0/4` switches PASS (honest `FAIL`):** Two-Bucket zero-branch KV ran `0.64x` to `0.69x` slower (`0.05784 ms`) than `Dense Uniform INT4`; branchy partial masks ran `0.73x`; blind `t==0` parallel partial prediction leaked **`+0.2180 bpb`**. `Dense Uniform INT4` FlashDecoding locked as default. |
| **`PVFT-GUTENBERG-NANOGPT-124M-01`** (`att-251b0c30`, `Atlas3DSS/gutenbergs-manifold`, `124M` FineWeb-Edu `Muon+AdamW` twin on Blackwell, `1,995.9s`) | **`G2 PASS`:** held-out FineWeb-Edu BF16 **`1.21338` vs `1.29305` (`-0.07967 bpb`)**, 2-part MDL **`1.59171` vs `1.66881` (`-0.07710 bpb`, `30x` ROI)**, **`2.0x` wall-clock speedup** (`1.2755 @ 338.6s` beat Flat final `1.2778 @ 671.8s`); **`G5 PASS`:** real `uint8` `Dense INT4` KV **`1.21660` vs `1.29560` (`+0.00322` drop)**; **`t > 0` conditional micro-loop leak `0.00017 bpb`** (`660x` cleaner than `t==0`, `+4.6%` `B=1` `ms/tok`). | **`G1`, `G3`, `G4 FAIL`:** Chunk-isolated `either_bpe` left `nor=18.1%` (`4.74` vs `5.97 B/tok` in-domain -> `1.318x ms/B`, though OOD Dec 2026 `B/tok` beat Flat `+12.5%`: `2.69` vs `2.39`); Dec 2026 OOD beat Flat at `step 1500` (`2.7396` vs `2.7494`) then mild late-epoch overfit at `step 2000` (`2.7731` vs `2.7352`). |
| **`PVFT-GUTENBERG-EITHER-FIX-WALLCLOCK-AND-SUBSPACE-KNOB-01`** (`att-7d96b3a2`, `Atlas3DSS/gutenbergs-manifold`, `4` arms on `1`-epoch `240 MB` FineWeb-Edu stream, `2,399.1s` on Blackwell) | **`2/7` strict PASS:** `K6` (`arXiv:2612.15100`) **clean PASS** (static `<=16`-bit `0.1315 us`; unseeded deterministic collapsed `232x` to `p99=1014`; logged-seed Blake2b salted dynamic `O(1)` held `p99=7.0`, `0.872 us`, `1.000x` parity); `gutenberg_16k_pixel_dct` (`98.0M`, `-20.7%` params) beat `Flat 50K` (`123.6M`) on FineWeb (`1.25960` vs `1.30558`, `-0.0460 bpb`) and Dec 2026 OOD (`2.64197` vs `2.69647`, `-0.0545 bpb`) and beat random prior (`-0.03714 bpb` OOD); vanilla lossless `Leviathan 2023` `vec4` tree spec-decode lifted acceptance (`2.78% -> 4.68%` FineWeb, `47.14% -> 55.76%` Dec 2026, `TV <= 4.14e-7`). | **`5/7` FLOP + honest `K5` split:** `K1` `nor` dropped `4.9x` (`18.10% -> 3.72%`) but `5.302 B/tok = 0.888x` missed `>=0.98x`; `K2` unfused multi-head `B=1` decode lost `1.42x` (`2.130` vs `1.502 ms/UTF-8 B`); `K3` `8x8` pixel-DCT failed two-font audit (`13.25%` within-font, `89.16%` cross-font, `19.28%` cross-script) and raw `tok_emb` `CKA=0.0595..0.1120 < 0.20`; `K4` `CRUISE` `H<=1b` skip `3.72% < 15%`; `K5` script `PASS` reported as **SPLIT** (`1.000` morph toggle `24,000/24,000`, `-0.4843 b` knob, `0` null leaks, but `0/6` semantic target hits top-25 for both Grassmannian and 1D); `K7` heuristic `5->4` nogood draft pruning hurt Dec 2026 `-32.92 pp` (`55.76% -> 22.85%`). |
| **`PVFT-OPTICAL-FLEA-DIT-SUBPIXEL-POLARIZER-KILLGATE-01`** (`PRE_REGISTERED_UNRUN`, `Atlas3DSS/monkey-fleas`) | Pre-registers DiT/ViT/VAE/TE arb molt/bolt (`AREX-C`/`PHASE` bulk + `4x` factorized inverted-foveation subpixel micro-LED projections + 3-regime `M20`-ROC `Sonar -> Free-Bounce -> Sparse Jumpers` Interferometric Fleas with `Q16.32 EF` Fixed-Point Stability Anchors & decomposed `REINFORCE-K` KL-tethered ephemeral learning + `4x4` Mueller polarizer/gamut sink + `O(sqrt(N))` harmonic seam inpaint) across `K1` to `K6`. | `S=0 UNRUN`; bounded explicitly by `N-1=3` Bode null limit, `|delta_phi| < pi/3` amplification threshold (`|1+e^(i*phi)|>1`), `P^2=P` Malus idempotence, `M20` ROC kill, `4:2:0` sRGB GT ceiling, and `arXiv:2612.15100` dynamic randomness bound. |

- **Survivor-Gated Phase 0 / Phase 0.5 Sequence:** Only primitives passing the silicon kill-gates above advance into Phase 0 (`atlas-ingine` integration + non-monolithic manifold-aware quants + arb molt/bolt adapters across all served LLMs, TEs, DiTs, ViTs, VAEs, and Audio + end-to-end benchmarks including Kaggle rules-compliant runs) and Phase 0.5 (first-class Omni UX + progressive-disclosure READMEs, tutorials, and walkthroughs).

---

## 6. Systems results for 2026-12-20

### Gutenberg v3 fused tokenizer

On the RTX PRO 6000, both fused models improved held-out BF16 bits per byte (bpb, lower is better). **Only 2/4 gates passed** (`V3_K3` and `V3_K4`, `att-94ab93f1`). Build time measures tokenizer construction, separate from decoding.

| Model | Parameters | Build time | FineWeb-Edu bpb | Dec 2026 OOD bpb | Batch 1 ms/UTF-8 byte |
|---|---:|---:|---:|---:|---:|
| Flat50K | 123.6M | 261.75 s | 1.33561 | 2.93194 | 1.67361 |
| GUT16K | 97.8M | 10.78 s (24.3x faster) | 1.30187 | 2.75979 | 1.82425 |
| GUT50K (`n_or=8192`) | 123.8M | 8.70 s (30.1x faster) | 1.31366 | 2.90384 | 1.81146 |

GUT16K used `20.8%` fewer parameters than Flat50K. Its loss deltas were `-0.03374 bpb` in domain and `-0.17215 bpb` out of domain. GUT50K's INT4 KV penalty was `+0.00240 bpb`. **V3_K1 failed** with `nor=3.528%` against `<1%` and `5.7383 B/tok` (`96.1%` of Flat50K). **V3_K2 failed** because fusion reduced the batch-1 time ratio from `1.42x` to `1.08x`, still above `1.0x`.

Result SHA-256 for `PVFT-GUTENBERG-V3-BTOK-FUSED-SPEEDRUN-01` is `291da7fec58343d27be34e25528153c5cb597f980c3fa9efece1567dbf7e744f`.

### Single-CPU lossless compression

[1-bit-palooza](https://github.com/Atlas3DSS/1-bit-palooza/blob/96b4e167b342b48092024c4525ce50d21bad5fa3/evidence/pvft_1bit_palooza_1cpu_knee_01_results.json) passed `2/3` gates (`att-633bfd63`). The 32-bit rANS round trips matched SHA-256 exactly (zero differing bits). The Q16.32 error-feedback integer online mixer saved `0.12328 bpb` versus static coding with `9/9` bit-exact repeats. The UTF-8 DFA recorded `0` violations. **P4_2 failed** because pure order-2 Tier-0 screening skipped only `2.9%` to `10.2%` of expensive calls within the `0.05 bpb` budget.

### KV-cache configuration by architecture

The coefficient `alpha(t)` scales the adapter at token position `t`. Each win compares full-document loss against the corresponding floating-point reference. The [four-family results](https://github.com/Atlas3DSS/atlas-microfiche-fleas/tree/d8033313c944a5e888fcdbeaada9a786c9025159) support different settings by attention pattern.

| Model and context | Selected `alpha(t)` | Wins | Limit |
|---|---|---:|---|
| Qwen3.5 GDN hybrid, Llama-3 and Qwen2.5 GQA with full context | `exp(-t/300)` | `18/18` vs FP16 | Qwen3.5 missed hard cutoff gate LD2 (`att-2920ec1a`). [Dense GQA](https://github.com/Atlas3DSS/atlas-microfiche-fleas/blob/d8033313c944a5e888fcdbeaada9a786c9025159/evidence/pvft_xfamily_longctx_decay_law_07_results.json) missed short-context gate XL3 (`att-01546ca5`). |
| [Gemma-4](https://github.com/Atlas3DSS/atlas-microfiche-fleas/blob/d8033313c944a5e888fcdbeaada9a786c9025159/evidence/pvft_gemma4_int4_longctx_decay_06_results.json), 5:1 sliding window | Static `1.0` | `6/6` vs BF16 | Decay failed GL2. Even damped INT3-g32 reached `7.997` NLL and `+6.064` OOD tax. Retain INT4-g64 (`att-09c466ba`). |

### Afternoon live-silicon wave (`2026-12-20`, Track 07 companion vaults)

All 9 pre-registered study bundles (`19` arm runs across Alibaba, Meta, and Google models) are sealed in [`Atlas3DSS/quotient-manifold-bridges`](https://github.com/Atlas3DSS/quotient-manifold-bridges) (`f1d42d2`) and synthesized in [Track 07](../07_mathematics_quotient_manifold_bridges/README.md):

1. **Sliding-window KV exact exposure (`PVFT-SLIDING-WINDOW-KV-MINW-FIX-01`, `att-5937c7d4`, `3/3 PASS`, Blackwell `Gemma-4-E4B-it`):** Replacing naive `D_j / (L - j)` with `D_j / min(W, L - j)` across `35` `W=512` sliding layers (`12` FineWeb-Edu docs `L=1536+128`, `25%` KV retention) cut late-over-early skew from `2.7926x` to `1.4953x` (`-72.37%` skew error; early retained share `18.72% -> 41.09%`), improved held-out NLL from `5.84501` to `5.70031` (`-0.14471` nats, `10/12` doc wins vs random `6.14502`), and kept `0.000000` max diff on all `7` full-attention layers.
2. **Local-tangent `O(k)` Procrustes vs global collar kill (`att-cd293667`, `att-6ff712f3`, `att-9c11ce1f`):** Global Wikipedia Ridge collars failed `0/4` (`cos ~ 0.22-0.38`, `r=512` `1.41 MB` `83.3%`, blind residual `lm_head` injection `0/12` vs base). Calibrating local tangent `O(k)` Procrustes on 15 disjoint authors and zero-shot teleporting 12 unseen global authors across all 12 directed pairs among `Qwen3.5-0.8B`, `Llama-3-3B`, `Qwen3.5-4B`, and `Qwen2.5-7B` reached **`97.92%` (`141/144`, `12/12` both ways `q4<->l3`, `0` INT4 drop)** at `k=64` (`2.125 KB` INT4 core, `665x` smaller & `+14.6 pp` higher than the `1.41 MB` global collar), with chart-stability knee `N_k* = 128` (`p_cos = 0.7007 -> 0.8763`).
3. **6-model / 3-lab universality & `36/36` Centroid-Flattening Control + simplex conservation (`att-d13c0520`, `att-7faaebf2`, `att-9c11ce1f`):** Across `0.75B -> 8.19B` (`51,962` x 13 orthogonal languages), `6/6` models passed single-cell scaling and 13-language invariance, peaked in global marginal gain at exact `d=4`, and shifted leaf floor cleanly by 1 bit (`n_0 = 12.5` for `0.75B-4.21B`, `25.0` for `7.62B-8.19B`). Regularized `r=2` INT4 slides hit `30/30` single-word horizons `<= 4` and `36/36` diagonal wins across 3 families; Wall 5 proved unnormalized stacking explodes at `K=2..3` (`+12.63` nats) despite `erank=11.93/12`, while simplex conservation (`w_k = 1/K`) beat base `12/12` through `K=12` and improved over `K=1` at `K=2`.
4. **Meredith KV-cached speculative drafting (`PVFT-MEREDITH-KV-SPEC-DRAFT-01`, `att-d28ac80c`, `1/3 PASS`, V100 `Qwen3.5-4B`):** Zero-GPU `O(1)` disk Markov (`gamma=4`) beat naked KV-cached `4B` (`22.29` vs `20.18 tok/s` = `1.105x`, `alpha=0.6528`, `1.473` tok/tgt, `6/6` bit-exact). Python `0.8B` GPU drafting slowed wall-clock (`0.419x-0.548x`) and unilateral `0.8B` Flea adaptation lowered acceptance (`0.6248 -> 0.4728`).
5. **Wald mixed-precision audio (`PVFT-ATLAS-EARS-V3-MIXED-PREC-01`, `att-1f3dfbfe`, `1/3 PASS`, RTX 3090):** `0.125M` FP32 frontend/boundary heads + `44.89M` BF16 trunk achieved `181.03` vs `559.38 MB` (`0.3236x` Whisper VRAM), `9.47x` speedup (`18.67` vs `176.74 ms`), EN `g=0.9420`, `0.0000` drift, `0/80` nonempty CTC hallucinations (vs Whisper `80/80`), and honest `74/80` abstain (`92.5%` vs `95%`), isolating the remaining 6 misses inside the BF16 trunk.
6. **Blackwell fused `H(Z|X)=0` tokenizer & CUDA-Graph `B=1` (`PVFT-GUTENBERG-V4-FUSED-B1-KNEE-01`, `att-5d27a318`, `2/4 PASS`, RTX PRO 6000 Blackwell):** `GUT-V4 16K` (`97.8M` params) beat `Flat 50K` (`123.6M`) on FineWeb (`1.31918` vs `1.34251 bpb`), OOD (`2.76847` vs `2.89883 bpb` = `-0.1304 bpb`), INT4 drop (`0.00249 bpb`), and CUDA-Graph `B=1` per-token latency (`1.58665` vs `1.66325 ms/tok` = `630` vs `601 tok/s`, `match=True`); `GUT-V4 50K` hit `1.30861 bpb` (`-0.0339` FineWeb win, `98.58%` Flat `B/tok`, `0` bijection mismatches) while honestly missing `nor < 1.5%` (`2.804%`) and `ms/B` parity (`0.29248` vs `0.27857 ms/B`).
7. **Attack-Surface GPU Closure Wave (`A1/A2/A4/A5/A7/A8/A9`, `2026-12-20`, `4` pre-registered studies sealed in [`quotient-manifold-bridges`](https://github.com/Atlas3DSS/quotient-manifold-bridges) & spin-out repos):**
   - **`A1/A2` `O(M)` Hub & OOD Curvature (`att-6f531e65`, [`local-tangent-procrustes-hub`](https://github.com/Atlas3DSS/local-tangent-procrustes-hub)):** `GH2` **PASS** (`A->Hub->C` retains `97.1%` at `k=64` `2.125 KB` and `100.0%` at `k=128` `8.25 KB` across 4 models / 3 families); `GH3` honest `FAIL` (emotion->abstract OOD drops `91.0% -> 65.28%`, proving multi-chart atlases required).
   - **`A8` Audio Wald & LLM Intra-Layer FPGA Quant (`att-45ad48a3`):** `0.28%` FP32 audio heads (`181.0 MB`) match `100%` FP32 (`210.9 MB`) identically at `74/80` across all 12 Conformer blocks (`0%` BF16 trunk loss); naive `75%`-2-bit LLM tiles lose to uniform 3-bit on both `Qwen3.5-4B` & `Llama-3-3B`, while a `168 KB` `r=2` INT4 Flea repairs `53.2%` on `Llama-3-3B` and beats uniform 3-bit (`3.7799 < 3.8033`, `3.6891` at `3.5 bpw`).
   - **`A7` Paired-Flea + Entropy-Gated Meredith (`att-1a160369`, [`meredith-entropy-spec-draft`](https://github.com/Atlas3DSS/meredith-entropy-spec-draft)):** Paired `4B+0.8B` Fleas beat unilateral `6/6`; zero-GPU `O(1)` Markov beats naked KV `4B` `6/6` bit-exact across all 3 streams (`1.544x` low-H, `1.242x` prose, `1.821x` loop; `ME3` online entropy gate **PASS** `1.205x-1.637x`).
   - **`A4/A5/A9` Blackwell Triple Study (`att-12640f87`, [`sliding-window-kv-radon-nikodym`](https://github.com/Atlas3DSS/sliding-window-kv-radon-nikodym)):** `A4` finite-`tau` exponential decay `tau=32` hits `5.69835` NLL (`-0.04463` over uniform `min(W,L-j)` `5.74298`, `-0.16558` vs naive `5.86393`); `A5` high-rank simplex stays net-negative through `r=4` (`-0.0176` vs raw `+10.84`) and crosses zero at `r=8` (`+0.1727`) / `r=16` (`+0.4696` vs `K=1 +1.0977` & raw `+13.1338`); `A9` `Gemma-4-E4B` 5:1 sliding `<->` `Qwen3.5-4B` GatedDeltaNet hits symmetric `9/12` (`75%`, `0` INT4 drop) both ways at `k=128` (`8.25 KB`).

---

## 7. Systems Results for `2026-12-21` (`Hutter t == 0`, `3.000 bpw` Cold-HBM CUDA, Cube-Map Drop Tank, and `P2/P3/P4`)

Companion public repositories: [`Atlas3DSS/hutter-t0-eprocess-sheaf-blind-twin`](https://github.com/Atlas3DSS/hutter-t0-eprocess-sheaf-blind-twin) (`main @ 4810be0`, `att-a527756e`) and [`Atlas3DSS/dickes-switch`](https://github.com/Atlas3DSS/dickes-switch) (`main @ 53aa30f`, `att-817754a7`). Every claim is paired across Sensor + Roofline walls (`certifies_zero_unknowns: false`):

1. **PTQ vs. QAT/STE `3.000 bpw` Lattice Regime Inversion (`W10-2 Track C` + `W10-3` + `W10-5` on `100 MB enwik8`):**
   - **Frozen PTQ (`W10-2 Track C`):** 0-byte `8gon_matched_shells` beat flat `6-gon` (`4.7117` vs `5.1423 bpb`, `-0.431 bpb`) and `kmeans64` (`4.8936 bpb`, lowest L2 MSE `0.00764` yet worse KL — live `MSE != KL` proof).
   - **Trainable QAT/STE (`W10-3`, `11.41M`, `1,200` steps):** Collapsed the `3.000 bpw` KL gap vs BF16 from `+1.90 bpb` down to `+0.0088 bpb` (`99.5%` recovery) and inverted the winner (`kmeans64` #1 online `1.81606 bpb` / `232.90 MB`, `-13.54 MB` vs BF16; flat `6-gon` #1 `.xz S2` `-124.5 KB`).
   - **Flagship `45.92M` Scale-Up (`W10-5`, Blackwell PRO 6000, `784.5s`, `0 B` swap):** 0-byte flat **`6gon_46m_3bpw_qat`** flipped back to **#1** at `45.92M` scale (`s2_xz = 17.89 MB` vs `64.49 MB` BF16 and `18.34 MB` `kmeans64`; `proj_1GB_B4 = 212.32 MB`, **`-45.04 MB` net vs BF16**).
2. **Mustang Drop Tank (VL 3-Gram $\to$ Dense `6×8×8` Cube Map) + Async CPU Chinese-Typewriter Fixed-Lag Refuel (`W10-3B` + `W10-5`):**
   - `1,536 B` `6×8×8` Cube Map (`0.052 µs/hit`, exact O(1) jettison `jettison_exact_zero_drag: true`) cut `11.41M` `3.000 bpw` unseen `enwik8` `1.91286 -> 1.89944 bpb` (`-0.01342`, `3/3` UV seam dither seeds beat hard snap) and cut `45.92M` static `1.59319 -> 1.58545 bpb` (`-0.00774 bpb`) at **`99.84%` async CPU overlap (`0.709 ms` GPU bubble over `1,667.84 ms` GPU, `fixed_lag_det_sha256 = a247e20b9d28ee07`)**.
   - Dual-polarity Win-Close bolt (`tot >= 12 & purity >= 0.90`) reached **`96.936%` precision** (`11.4M`) and **`94.681%` precision** (`45.92M`, saving `25.25%` Step-2 compute).
3. **`P6 v2` 4-GPU Cold-HBM `3.000 bpw` CUDA Kernel (`1,082.13 MB` Ring > `96 MB` Blackwell L2, `4.92×` VRAM weight reduction, `0.0` dequant error):**
   - `M=1` fused `half2`-SHMEM GEMV vs cuBLAS FP16: **`2.017×`** RTX 4090 (`SM89`), **`1.918×`** Blackwell PRO 6000 (`SM120`), **`1.377×`** RTX 3090 (`SM86`), **`1.334×`** Tesla V100 (`SM70`).
   - `M=2048` prefill Layer Warmup-Buffer TC: **`0.905×–0.932×`** cuBLAS FP16 across all 4 architectures; on Blackwell (`96 MB` L2), a single L2-hot `90.2 MB` FP16 Layer Drop-Tank beat cold-HBM cuBLAS even via Tensor Cores at `M=1` (`1.044×`), `M=4` (`1.040×`), and `M=16` (`1.012×`).
4. **`P2/P3/P4` V100 Prefill Contracts (`1.16s`):** `P2` depth-ramp `2/8 -> 3/8 -> 4/8` KV rim cut deep-4L rel-L2 error `2.58×` vs flat `2/8` (`0.0790 -> 0.0306`, `cos = 0.9987`); `P3` canonical-prefix Radix split raised hit rate `0% -> 86.9%` (`2.93×` TTFT); `P4` `+log(k)` multiplicity-weighted pointer dedup hit `1.32e-6` rel-L2 invariance at `8.50×` KV vs `0.4865` naive corruption.
5. **Stage α1 Trained Middle-Loop Separate-RMSNorm Falsifier (`W10-6`, Blackwell PRO 6000, `337.1s`, `0 B` swap, `att-2144a319`):** `27.82M` `8L` looped-to-`12` effective layers (`10.55 MB` `.xz S2`, `-3.71 MB` / `-26%` weights vs `37.52M` `12L 1-pass` `14.26 MB`) with separate per-loop-depth RMSNorm slots (`+6.7 KB`) passed exact Toggle-OFF parity (`0.000000` max diff), flipped cold-loop regression (`+0.00041`) into a **`-0.00684 bpb`** trained loop-2 gain (`16.3%` stronger than shared RMSNorm), won net projected `1 GB` `S1+S2` (`219.58` vs `221.34 MB` `12L`), and with Win-Close early-exit (`19.12%` loop-2 compute saved, `94.52%` precision) + `1,536 B` Cube-Map async CPU refuel (`99.84%` overlap, `0.694 ms` GPU bubble) reached **`1.73638 bpb`**, beating `37.52M` `12L 1-pass` (`1.73757 bpb`).
6. **Wave-3 9-GPU Max-Parallel Falsification Blitz (`att-34ae52ac`, `att-6a51861f`, `att-1c6de667`, `7× V100` + `RTX 4090 SM89` + `Blackwell PRO 6000 SM120`):** Merged `1,231` deduplicated `2019–2026` Top-30 global university PhDs + `>=3`-cite conference papers + local corpus into `5` pools (`194` high-salience frontier, `1,001` deferred, `15` redundant, `12` brine, `9` mutex), ran a sealed `4×` cross-provider blind Flea-Bitten Twin array (`24` nogoods, `19` tensions, `16` 1-bit observables, `0` conclusions), and ran `9` simultaneous GPU falsifiers:
   - **`G1` (`Qwen3.5-4B` real needle recall):** `KVarN (2026)` variance-normalized 3-bit KV + Attention-Sink(8)+Recent(64) matched exact FP16 needle parity (`10/12`, `87.5%` digit acc, `100%` top-1, `KL=0.0182`) at **`4.527×` KV cut**, outperforming coarse `P2` channel-rim (`8.20 bits`, `1.951×`, `KL=0.0286`).
   - **`G2` vs `G3` (`Qwen3.5-4B` PTQ vs `enwik8` QAT/STE):** Offline `Hadamard WHT64` + 4-shell `8-gon` cut real `3.000 bpw` PTQ PPL `18.33 -> 9.05` (`KL 543.5 -> 185.1`, `-66%` at `0` extra bits, beating `1%` FP16 outlier rim `10.82`), whereas inside QAT/STE (`G3`) `WHT64` yielded `0` gain (`2.0666` vs `2.0662 bpb`)—cleanly partitioning PTQ vs QAT basis geometry.
   - **`G4` (Layer-region FFN skip & zero-sum calibration):** Early-layer `0..3` FFN skip collapsed `+0.700 bpb` (`2.5229`), late `4..7` `+0.220` (`2.0425`), confirming middle `2..5` (`+0.045`, `15.5×` safer) and calibrating exact `<= 1.000×` zero-sum compute (`rel_flops = 0.9954×` V100 / `0.9856×` Blackwell).
   - **`G5` (`7 MB` streaming `Q1..Q7`):** Non-parametric distant-copy `ville_eprocess` head (`1.80145 bpb`) beat frozen static (`1.88947`) and beat gradient Online TTT (`1.84451`) by `2.0×` with zero backprop and zero Radix prefix invalidation.
   - **`G7` + `G8v2` (`Qwen3.5-4B` + `RTX 4090 SM89`):** Draftless `TelescopingSeedSpreader {1,3,5,12}` + `Tail-Replay` achieved `0/640` mismatches, `0 MB` draft VRAM, `1.708×` wall-clock speedup on code (`75.0%` acceptance vs `50.5%` fixed-k8); fused `3.000 bpw` `half2`-SHMEM GEMV beat `cuBLAS FP16` across ALL `M=1..8` (`2.024×` at `M=1` down to `1.156×` at `M=8`) on a `1,082 MB` cold-HBM ring.
   - **`G9` (`W10-8` Blackwell `52.48M` converged 4-Stage flagship):** Set a new lab `1 GB` projected Hutter record of **`208.64 MB`** (`1.50997 bpb`, `S2 = 19.89 MB`, `rel_flops = 0.9856×`, `Toggle-OFF = 0.0`, `97.81%` async CPU overlap) BEFORE `B=4` Direct-RC.
