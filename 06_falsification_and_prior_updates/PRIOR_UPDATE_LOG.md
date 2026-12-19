# Prior-Update & Falsification Log

Every entry below records a concrete hypothesis tested under default skepticism (`S = 0`), the exact failure shape or confound uncovered by data, and the resulting update to our working architecture or thesis claims.

---

## 1. Read-Only `144 B` Active-Tile Bitmask Bluff Detector — **KILLED BY ZERO-CONFOUND ABLATION** (`2026-12-19`)

- **Initial Attractive Result:** On `40` grounded vs `40` adversarial system-override prompts (`Qwen3.5-4B`), a strictly read-only `144 B` active-tile bitmask (`32` layers × `36` tiles) achieved **`AUROC = 0.98625`** (`64`-bit differential mask **`1.0000`**), crushing output logit entropy (`0.6025`, because the adversarial lies had *lower* entropy `0.092` than truth `0.180`).
- **Hostile Self-Attack #1 (Identical System Prompt, Mixed Tasks):** Under identical prompt templates (`120` questions: trivia + `a+b` + `(a*b+c) mod 97`), `64`-bit diff mask held `0.9794` (`144 B` ridge `0.950`), **but** `Qwen3.5-4B` answered all trivia/addition right (`80/80`) and failed all `mod 97` (`0/40`), leaving an operator confound.
- **Hostile Self-Attack #2 (100% Identical Template & Identical Operator):** Evaluated `240` strictly identical-length `3-digit × 3-digit` multiplications (`209` right, `31` wrong, zero syntax/operator/topic shift). Read-only `144 B` XOR (`0.514`), `64`-bit diff (`0.507`), and `144 B` ridge (`0.502`) **collapsed straight to chance**, while output logit entropy retained `0.657` overall and `0.783` on the low-entropy half.
- **Prior Update:** The `144 B` bitmask detects *prompt/regime/operator shift*, NOT intrinsic same-template computation error. Retired as a standalone intrinsic hallucination detector.

## 2. Zero-Oracle In-Layer Anti-Hebbian Nogood Repulsion (`-η · TO_bad ⊗ FROM^T`) — **KILLED FOR HARD LOOP-2 REPAIR** (`2026-12-19`)

- **Initial Attractive Result:** In a batched `B = 4` `2×2` `{+A, -C} × {wide, tight}` fast-weight array on `Qwen3.5-4B` (`N = 24` easy capitals), Weird Lever `-C` passed `7/7` kill gates (`2.50×` speedup, `|ρ_ab| = 0.260 < 0.70`, margin `7.92` vs base `4.66`, non-same-token `cos = 0.976` neighbor collateral only `+0.013 nats`).
- **Hostile Self-Attack (Zero-Oracle Hard Override Failures + Same-Token Innocent Neighbors):** On `40/40` Loop-1 failures where the verifier provided ONLY a 1-bit `FAIL` signal (zero oracle access to `y_good`):
  - Zero-oracle `-C` at layers `18–24` recovered **`0.0%` (`0/40`)** on `Qwen3.5-4B` (`good_NLL` `9.60 → 8.18`), trailing both trivial output logit-ban (`12.5%`, `NLL 4.12`) and explicit verbal verifier rejection (`87.5%`, `NLL 0.31`).
  - At `c_max = 0.12`, active `-C` caused lethal collateral damage on innocent prompts whose *true* answer was `y_1` (`95.0% → 67.5%`, `+1.378 nats`).
  - Scale contrast: at `Qwen3.5-0.8B`, `-C` recovered `24.3%` (beating logit-ban `18.9%` but still trailing verbal rejection `32.4%` with severe collateral damage).
- **Prior Update:** Do NOT deploy zero-oracle single-token in-layer `-C` as a replacement for explicit verifier feedback or logit banning on strong context traps.

## 3. Unpermuted 1-Bit / Raw Signed 2-Bit Braille Tile Masks — **FALSIFIED** (`2026-12-19`)

- **Failure Shape:** Applying `{0, 1}` (`144 B`) or raw signed `{-1, 0, +1, +2}` (`288 B`) masks to unpermuted `tile=256` MLP blocks degraded unseen symbolic NLL relative to unmasked `Qwen3.5-4B` (`5.968 → 9.180` and `13.800`, RMSNorm blowup confirmed). Applying gentle `±6%` micro-gains (`{0.92, 0.98, 1.00, 1.06}`) on G1-permuted tiles beat unmasked (`5.711` vs `5.968`) **but** trailed a mismatched prose-fit gentle mask (`5.394`).
- **Prior Update:** Mild `±6%` per-tile gain scaling acted as a generic calibration regularizer rather than a domain-specific symbolic filter on `4B`. Keep `B = 4` shared-HBM batched execution (`3.77×` speedup, `0.0` reset diff) as a clean systems primitive, not as a drop-in domain filter.

## 4. `TOCK`-Only Multi-Hop Shortcut & Multi-Slab Competitive Routing — **SELF-FALSIFIED & ROOT-CAUSE ISOLATED** (`2026-12-19`)

- **Initial Attractive Result:** Pre-encoded Q4 `TOCK`-only NVMe slabs (zero DeltaNet state) hit **`100.0%` (`24/24`)** on single-chain 2-hop, 3-hop, 4-hop, and 5-hop queries (both forward and scrambled slab order) and **`100.0%` (`32/32`)** on a `1,000`-entity `O(1)` SQLite router.
- **Failure Shape & First Falsified Hypothesis:** Concatenating `K` parallel slabs dropped `K1 = 100% → K2 = 50% → K4 = 33.3% → K8 = 4.2%`. Stripping duplicate position-0 `<|im_start|>system` attention sinks failed (`25.0% / 0.0%`). Switching to 4 distinct domain schemas failed (`20.8%`). Adding 512-token RoPE gaps (`8.3%`) or removing chat wrappers (`20.8%`) also failed.
- **Hostile Self-Attack (Rival-Chain Anti-Shortcut & `joint_tock_zero_deltanet` Smoking Gun):**
  - Adding ONE competing rival chain (2 competing `AuthCode`s) collapsed `indep_tock_q4` from `100%` to **`33.3%`** on Rival-2Hop (`58.3%` rival-code confusion) and **`45.8%`** on Rival-3Hop (`54.2%` rival-code confusion), vs **`100.0%`** for `exact_text`. Our earlier `100%` 2/3/4/5-hop results had partially shortcutted because only ONE `AuthCode` existed in context!
  - Even **`joint_tock_zero_deltanet`** (jointly prefilling all 4 slabs so they cross-attended during encoding, zeroing *only* query-time DeltaNet state!) collapsed to **`25.0%`** on `K = 4` with slot accuracy **`[1.0, 0.0, 0.0, 0.0]`** (picking Slot 0 `24/24` times!). Independently, single packed pages (`K = 4/8/16`, zero DeltaNet) fell `45.8% → 25.0% → 12.5%` (vs `100%` `exact_text`), and `57/57` post-cutoff Dec 2026 prose documents showed `TOCK`-only Q4 recovers **`49.33%`** of total context `bpb` (`68.5%` narrative; `0` loss vs FP16 `49.16%`).
- **Prior Update:** In Hybrid 3:1 models (`24` DeltaNet + `8` Full-Attn), `TOCK`-only Q4 KV-beaming is exact ONLY for pre-routed `K = 1` single-target lookups (`100%` at `1,000` entities, `17.08×` speedup at `L = 2,048`). **Follow-up Resolution & Second Kill:** Beaming the `O(1)` fixed-size Q8 GDN recurrent state (`12.75 MB` on `4B`, `4.92 MB` on `0.8B`) alongside `Q4 TOCK` KV completely solved packed-page routing (`K = 4, 8, 16`: **`100.0%` at `12.23×` speedup**), Rival-2Hop/3Hop (**`100.0%`**, `NLL = 0.164044` vs `0.164048`), and `57/57` post-cutoff prose (**`98.90%` `bpb` recovery**, vs `-42.1%` GDN-only and `55.1%` TOCK-only). However, **naive linear superposition (`sum`/`mean`/`decay`) of independently pre-encoded GDN states failed (`K = 4: 8.3%–25.0%`)**, proving GDN's non-Abelian delta rule requires page/document-level pre-baking rather than independent-state addition.

## 5. English-Calibrated G1 Pruning Multilingual Trap — **EXPOSED & REMEDIED** (`2026-12-19`)

- **Failure Shape:** Our initial Stage-G1 MLP-`I` socket map (calibrated on English/code/tech passages) cleaved `5.56%` (`tile=256 k=2`) safely on English prose, formal math (`+0.0144 bpb`), and rare-entity QA (`100%` `32/32`), **but silently degraded `12` non-English languages (German, Swiss German, French, Japanese, Chinese, Arabic, Greek, Russian, Korean, Turkish, Swahili, Spanish) by `+0.0819 bpb` (`+0.1607` at `11.11%` — `4×`–`6×` worse!)**. Pairwise `4×4` domain Jaccard imaging confirmed that mid-layers (`L8–L23`, hottest Jaccard `0.38–0.61`) form a shared skeleton while early/late layers (`L0–L7`, `L24–L31`, coldest Jaccard down to `0.058`) store domain- and script-local flat maps.
- **Remedy Verified (Strict `50/50` Disjoint Cal/Eval):** Switching static calibration to a balanced 4-domain max rule cut the multilingual penalty **`3.54×`** at `5.56%` (`+0.0484 → +0.0137 bpb`) with English unchanged (`+0.0105`), and hot-swapping `11.11%` domain sockets on ONLY `L0–L7` & `L24–L31` (`50%` less DMA!) beat full-32L swapping on `3/4` domains while capturing `95%` of the multilingual rescue.

## 6. Architecture Trajectory: Cleaved MoE → Dense → Dense + Cleaved MoE Dyad (`2026-12`)

- **Prior Shift:** Initially pursued cleaved MoE aggressively; dropped MoE when early dense baselines proved cleaner and more predictable; returned strictly to a head-to-head **Dense (`Qwen3.5-4B`, `Qwen3.8-27B`) + Cleaved MoE (`Qwen3.8-Flash-Next 512E`) Dyad** only after real V100 measurements demonstrated `3/3` bit-exact cross-tier LRU parity (`8.85 GiB` VRAM == `17.0 GiB` == `25.2 GiB`) beating `4B` by `-0.1104 bpb` in nearly the same VRAM footprint.

## 7. Scale-Law & Earlier Systems Nogoods (`2026-12-17` – `2026-12-19`)

- **`0.8B` Neural-FPGA Capacity Floor:** On `Qwen3.5-0.8B` (`I = 3584`), cold-tail ordering beat random (`+0.188 bpb`), but even `k = 1` `tile = 256` (`7.14%`) exceeded `0.015 Δbpb`. Tail cleaving requires `>= 4B` MLP width.
- **Tick-Tock Quantization Floor:** Exact `Q4` (`100%`) → `Q3` (`58.3%`) → `Q2` (`0.0%`, `NLL = 80.6`). Sub-4-bit KV slabs are killed.
- **Loop Dropout on Continuous ODEs:** Worked on discrete looped Transformers (`+49.4 pp` at `t=2`), failed via explicit Euler overshoot on continuous Rectified-Flow ODEs (`0.0878` unscaled vs `0.1095` `1/(1-p)`).
- **ParaTTT vs Gated DeltaNet:** Linear Gated DeltaNet beat 2-layer ParaTTT by `+18.43 pp` on short-context super-rank recall despite `130×` CUDA speedup.
- **Bulk Isotropic KL Fiducials:** Failed (`p = 0.154`) to identify hardware/precision silicon signatures, whereas `k <= 32` outlier/SwiGLU-margin pins succeeded (`ρ >= 0.9935`).
- **Speaker-Uncentered Prosody & Finite-Sample Hard Splits:** Raw `F0` confounded cross-lingual prosody (`75.6%` vs `95.33%` centered); unshared hard regime splits degraded MSE by `+36.9%`.
- **Sign-Language Notation Barrier:** Clinical consultation with a native Auslan signer & Australian SLP overturned an initial assumption that rendered Sutton SignWriting glyphs are usable by fluent signers; output UX shifted permanently to animated human-figure signing avatars.
- **Nogood Hypergraph Modular-Pocket Falsification (`2026-12-19`, `PVFT-NOGOOD-HYPERGRAPH-SLIP-01`):** Testing `669` thesis-clean verified nogoods against `R = 200` exact degree- and width-preserving bipartite-rewired nulls overturned the naive hypothesis that real cross-layer cascades globally out-prune random wiring (canonical random free kills `z = +0.95, p = 0.388`; unsupervised global free kills `z = -15.36`). Instead, degree heterogeneity + ternary arity (`86.4%` `w >= 3`) produces the logistic percolation S-curve (`R² = 0.992`), while real stack topology adds extreme modular 3-way fault-pocket clustering (`z = +11.06` canonical, `z = +52.40` unsupervised) and burstier local slips (`z = +11.42`).
