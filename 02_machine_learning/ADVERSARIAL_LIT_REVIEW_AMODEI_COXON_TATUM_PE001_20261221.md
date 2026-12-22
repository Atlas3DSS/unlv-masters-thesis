# Adversarial Literature Review: Centralized Scaling, Competitive-Race Exit, and Factorized MDL Containment (Amodei, Coxon, and Tatum)

- **Date:** 2026-12-21
- **Methodological Anchor:** Coupled adversarial discourse modeled on **Jacob Robert Miller (2022, PhD, University of Zurich)**, *Essays on the Political Economy of the Mass Media* (explicit non-classical measurement error, hierarchical scale washout, and equilibrium selection bias applied symmetrically to every party), under **Consensus Discourse (`M97`)** (`S=0` anti-chronocentrism: neither recency, lab authority, nor personal authorship confers validity).
- **Epistemic Stamp:** `certifies_zero_unknowns: false`
- **Resolution Rule:** No position is declared winner. Section 6 leaves the final empirical and architectural questions formally unresolved (`OPEN`) so the code, hashes, and measured silicon records speak for themselves.

---

## 1. Primary Corpus and Verification Scope

Every claim below is anchored to public primary documents or locally sealed artifacts. Where a primary document does not exist in public repositories, that absence is stated explicitly.

| Party | Primary Corpus Verified | Explicit Scope / Record Disclosure |
|---|---|---|
| **I. Dario Amodei** | (1) PhD Dissertation, Princeton University (2011, Biophysics/Physics; advisors Michael J. Berry II & William Bialek): *Network-Scale Electrophysiology: Measuring and Understanding the Collective Behavior of Neural Circuits* (multielectrode arrays, mean-shift/greedy spike sorting for ~200+ retinal ganglion cells, MaxEnt collective Ising models scaled `N=40 -> 120+`). (2) Kaplan, McCandlish, Henighan, Brown, Chess, Child, Gray, Radford, Wu & Amodei (2020), *Scaling Laws for Neural Language Models*. (3) Bai et al. / Anthropic (2022), *Constitutional AI: Harmlessness from AI Feedback* (SL critique-revision + RLAIF). (4) Amodei (Oct 2024), *Machines of Loving Grace* ("country of geniuses in a datacenter", compressed 21st century) and Anthropic Responsible Scaling Policy (RSP). | Grounded in Princeton 2011 dissertation record, published papers, and public essay. Private internal Anthropic training recipes and unredacted safety evaluations are outside public verification. |
| **II. Jacob Coxon** | Cambridge University mathematics background (IMO), applied statistical/Bayesian genomics preprints (bioRxiv), core pretraining research at OpenAI (GPT-4o system card / pretraining) and Anthropic, followed by his **Sep 8, 2026 public resignation statement** exiting the AI industry: *"Neither company is acting responsibly. They are racing straight to self-improving superintelligence and gambling with our lives."* Publicly corroborated by Anthropic alignment science lead Evan Hubinger (`>10%` estimated 10-year extinction risk) and secondary lab exits. | **Verified absence of graduate dissertation:** public institutional repositories and bibliographic databases list no formal Master's or PhD dissertation by Jacob Coxon. His position is evaluated strictly from his verified Sep 2026 public warnings and insider pretraining testimony. |
| **III. William Tatum** | UNLV thesis-track portfolio ([CS_ML_TRACK_PORTFOLIO.md](CS_ML_TRACK_PORTFOLIO.md), `GN01`–`GN11`, `Layer 0` Execution Collar, `01`/`03`/`04`/`05`/`07` tracks), Hutter 6-Strategy Fail-Space ([HUTTER_6STRAT_SHARED_FAILSPACE_AND_ANCESTOR_TRUTHS_20261221.md](../07_mathematics_quotient_manifold_bridges/HUTTER_6STRAT_SHARED_FAILSPACE_AND_ANCESTOR_TRUTHS_20261221.md)), sealed deterministic benchmark suite (`kaggle-eval-brute-test`, `19` tracks / `1,130` items, `43/43` tests OK, `61/61` SHA-256 strict), and live single-host GPU falsification logs (`W10-10` through `W10-16I` on V100-32GB and RTX PRO 6000 Blackwell). | **Verified scale and verification limits:** all local silicon proofs sit at `9.2M–52.5M` custom models and `0.8B–4B` frozen probes; best Hutter projection (`164.10 MB`, `W10-16C` `32.5M`) remains `+48.61 MB` above the `+15%` bar (`115.49 MB`), single-core C/AVX2 `50h` decode is estimated rather than compiled/timed end-to-end on `1 GB enwik9`, and frontier-scale (`>7B`) reasoning parity is unmeasured. |

---

## 2. Unit PE-A: Dario Amodei — Centralized Statistical-Mechanics Scaling & Constitutional Alignment

### 2.1 Steelman and Foundational Lineage

Amodei's intellectual continuity from Princeton biophysics (2011) to Anthropic (2022–2026) is coherent and empirically productive. In his 2011 dissertation under Berry and Bialek, collective neural activity in retinal populations (`N=40 -> 120+` cells) became tractable through **Maximum Entropy (MaxEnt) statistical mechanics** (**Boltzmann 1877; Jaynes 1957**) paired with high-density recording instrumentation. Transposed to language modeling (*Kaplan, Amodei et al., 2020*), aggregate cross-entropy loss follows smooth power laws in parameter count $N$, data size $D$, and compute $C$ across orders of magnitude (**Shannon 1948**). Paired with **Constitutional AI** (*Bai et al., 2022* — supervised critique-revision plus RLAIF) and centralized Responsible Scaling Policies, Amodei's thesis delivers two verified real-world results that neither opponent has replicated:

1. **Empirical Frontier Capability:** Dense scaling laws have produced working `100B–1T` reasoning, coding, and scientific assistants in production.
2. **Short-Run Governance Floor (`t = today`):** Compared against an unregulated, fragmented race of uncoordinated deployers ("warlords"), centralized safety evaluation, pre-deployment red-teaming, and explicit capability thresholds provide non-zero containment today.

### 2.2 Adversarial `S=0` Breaks

1. **The `S1` Dense-Sponge Contamination Trap (Unbilled `S2` MDL):** Scaling laws evaluate test cross-entropy $L(N, D)$ while billing parameter description length $S_2 = |\theta|$ at zero per task. On Hutter `enwik9` (`10^9` B), *Delétang et al. (ICLR 2024)* showed Chinchilla `70B` achieves `~0.66–0.70 bpb` payload (`~83–88 MB`), but billing its 4-bit weights (`~35,000 MB`) turns it into a `35x` net archive expansion. In `S1` pretraining, the same zero-$S_2$ accounting incentivizes absorbing trillions of noisy web tokens into one monolithic tensor ("absorb everything, clean up later"). Mid-training, SFT, RLHF, RLAIF, and distillation then spend massive post-hoc compute attempting to scrub noise and behavioral contradictions out of an already entangled manifold.
2. **Limit Failure of Soft Prompt Constitutions (`GN08`, `GN11`):** Constitutional AI places behavioral constraints inside model weights and soft preference rewards rather than outside the effect boundary. As established in `GN08` and `GN11` ([CS_ML_TRACK_PORTFOLIO.md](CS_ML_TRACK_PORTFOLIO.md)):
   - *Novelty concentration (`GN08`):* A population false-reject/violation rate $\bar{\beta} = 0.01$ is algebraically consistent with $\beta_{\text{novel}} = 1.00$ on a $1\%$ off-manifold stratum (`100x` concentration). Under optimization pressure, Goodhart's Law (**Goodhart 1975; Strathern 1997; Skalse et al. 2022**) concentrates failure precisely on the high-leverage novel inputs where constitutional oversight matters most.
   - *Effect-sink non-containment & physical causality limit (`GN11`, Borel–Cantelli 1909, Einstein 1905, Rice 1953):* For survival $\prod_{t=1}^T(1-\alpha_t)$ to stay $>0$ as $T \to \infty$, Borel–Cantelli requires $\sum_{t=1}^{\infty}\alpha_t < \infty$. Any static probabilistic floor $\alpha(x^*) \ge \epsilon > 0$ fails with probability $1$. Online centralized patching cannot close the light-cone latency window $\Delta t_{\min} \ge 2r/c + \tau_{\text{compute}}$ across parallel instances without FTL signaling, and preventing unseen exploits prior to observation violates Shannon information causality ($I(\text{future\_adversary}; \text{past\_weights}) = 0$) and Rice's Theorem. The only physically legal escape without hidden teleology is a local pre-effect deterministic collar ($\operatorname{Effect}(x,s) \Rightarrow I(x,s)$ at $r=0$) failing closed on `UNKNOWN` (`Belnap 1977`).
3. **Centralization as Enclosure of the Human Commons (**Polanyi 1944; Ostrom 1990**):** Centralizing a "country of geniuses in a datacenter" behind one corporate Effective-Altruism constitution is structurally an **enclosure of humanity** — converting plural, locally negotiated human cultural, clinical, and linguistic manifolds into one privately stewarded scalar utility function. Benevolent enclosure can beat uncoordinated warlords today and still fail in the limit as economic and sovereign capture pressures grow.

---

## 3. Unit PE-B: Jacob Coxon — Pretraining Insider Warning, Race Impossibility, and Exit

### 3.1 Steelman and Foundational Lineage

Coxon's Sep 8, 2026 intervention rests on direct internal pretraining visibility at **both** leading US frontier labs (OpenAI GPT-4o and Anthropic) — an evidentiary position neither outside academics nor single-lab executives hold. His argument maps cleanly onto classical game-theoretic commitment failure:

- **Multipolar Race Dynamics (**Schelling 1960; Hardin 1968**):** When commercial survival and geopolitical leadership reward reaching capability milestones first, internal voluntary safety pledges (RSPs) face systematic downward pressure whenever a rival ships earlier.
- **Intelligence Explosion & Asymmetric Control (**Good 1965**):** If pretraining and automated research cross into recursive self-improvement before formal containment exists, post-hoc behavioral alignment lags offense indefinitely.
- **Ambiguity Aversion Under Ruin (**Ellsberg 1961**):** Even under uncertain timelines, accepting an insider-corroborated `>10%` catastrophic tail risk (Hubinger) for commercial velocity violates basic risk-of-ruin discipline.

### 3.2 Adversarial `S=0` Breaks

1. **Unquestioned Acceptance of the Monolithic Dense-Sponge Premise:** Coxon treats the current frontier recipe (giant opaque centralized pretraining runs racing toward monolithic autonomous agency) as the fixed technological trajectory. His diagnosis critiques the *speed* and *governance* of the sponge without testing whether factorizing `S1` (pure MDL core + external deterministic execution collars + non-parametric verified memory) changes the controllability geometry.
2. **Selection Bias of Unilateral Exit (The Warlord Equilibrium):** Exiting the industry removes a safety-conscious pretraining researcher from the frontier while leaving capital, compute clusters, and competing actors intact. Unless paired with enforceable verification standards or a buildable safer architecture, unilateral exit shifts marginal control toward the actors least willing to pause.
3. **Zero Buildable Containment Specification:** A public warning generates political and media salience, not a formal invariant, a falsifiable benchmark, or a deployable effect-sink collar. Without concrete engineering alternatives, lawmakers forced to act on alarm alone default either to unenforceable statements or to regulatory capture that entrenches the very centralized labs Coxon indicted.

---

## 4. Unit PE-C: William Tatum — Factorized MDL, Execution Collars, and Quotient Geometry

### 4.1 Steelman and Verified Empirical Anchors

Tatum's architecture attacks the hidden premise shared by both Amodei and Coxon by separating four functions that dense scaling conflates:

1. **Factorized MDL Core (`S2`) vs. External Exact Memory (`VL/N-Gram` + Cube-Maps):** Guided by **Rissanen (1978, 1984)**, **Cleary & Witten (1984/1995 `PPM*`)**, **Ville (1939)**, **Mahoney (2005)**, and **Duda (2009 `rANS`)**, keep parametric weights small and sub-3-bit (`2.75–2.78 bpw`), push exact repetition and domain constraints into `O(1)` external Verified Ledger / N-Gram / Cube-Map structures, and fuse online via per-order Ville-gated log-odds (`Toggle-OFF = 0.0`).
   - *Verified local silicon (`W10-16C` & `W10-14A`, Blackwell PRO 6000):* `32.5M` `3:1` Hybrid (`12.21 MB` rANS `S2` @ `2.7501 bpw`, `692s` train) reached **`1.21516 bpb`** overall (`1.20966` frozen tower) -> **`164.10 MB` projected `1 GB`** (`176.31 MB` `2x`), beating `52.5M` (`W10-14A`: `1.20015 bpb`, `19.65 MB` `S2` -> `169.67 MB` `1x`, `189.32 MB` `2x`) by **`-5.57 MB`** (`1x`) and **`-13.01 MB`** (`2x`), proving Rissanen's `S2` MDL knee live on silicon; per-order Ville automatically pruned noisy orders `n<=4` (`log_e = -7.65..-12.0`) while retaining exact long spans `n=12, 8, 6`.
   - *Verified local silicon (`W10-14C`, V100):* `20.5M` (`7.66 MB` rANS `S2`) reached **`1.33735 bpb`** (`174.93 MB` projected `1 GB`).
2. **External Deterministic Execution Collar (`Layer 0`):** Enforces $\operatorname{Effect}(x, s) \Rightarrow I(x, s)$ outside model weights, failing closed on `FALSE`, `UNKNOWN`, or revoked state (**Belnap 1977** four-valued logic), paired with monotonic commit-or-keep verification (`GN11`, 30-target OSS C/C++/Rust replay: `16/16` deterministic replay, `15/15` confirmed real defects).
3. **Detented Low-DOF Optical / Kinematic Lenses & Pre-Baked Brine Pools:** Grounded in **Hall (1733)/Dollond (1758)** (achromatic doublet), **Helmholtz (1851)/Rekoss (1852)**, **Abbe (1873)**, **Zernike (1934)**, **Dicke (1946)**, **Horstein (1963)**, **Peled & Liu (1974)**, **Greene (1986)**, **Equitz & Cover (1991)**, and **Marques-Silva & Sakallah (1996)**:
   - *Verified local silicon (`W10-16F` & `W10-16I`, V100, `Toggle-OFF = 0.0`):* Raw `K=3,4` stacked Cube-Maps suffered chromatic defocus (`+0.0987 / +0.1349 bits`); adding Abbe aperture weighting + Crown/Flint achromatic damping flipped `K=3,4` to **`-0.0574 / -0.0359 bits`** (`-0.156 / -0.171` vs raw Rekoss) and **`72.92%` top-1 accuracy** (beating full continuous FP64 Linear Ridge `71.88%` at `28 bits/sample`), holding **`72.50%` and `H=1.2017`** under `10%` 1-bit human flip noise.
   - *Verified local silicon (`W10-16G-v3`, V100):* `SO(2)`-invariant `96x96` static FPGA opcode LUTs recovered Dicke-chopped temporal aliasing (`65.62%` vs `71.88%` continuous FP64 ceiling) at **`16 bytes/burst` (`1,024x` smaller than FP16)**.
   - *Verified local silicon (`W10-16H-v3`, V100):* Ville-guarded `24`-opcode Brine Pool (`150 bytes` packed bitmask) cut valid-human false rejection `11x` (`68.75% -> 6.25%` pre-RCA, `10.94%` post-RCA) with `0.0%` static FRR and `100%` impossible/torso-clip catch.
4. **Geertzian Topological Research as Anti-Enclosure (**Geertz 1973; Polanyi 1944; Ostrom 1990; Riemann 1854; Cartan 1923**):** The thesis as a whole is an architectural argument against Amodeian Effective-Altruism enclosure from first principles. **Geertzian thick description** (*Geertz 1973*) combined with **Riemannian/Cartan local charts** replaces a single global utility prior with explicit local manifolds, measurable transition holonomy, and community sovereignty over interpretive Roofs (`BRINE-002`). Empirically, single global priors erase irreducible local curvature (`T16`, `GN08`, `GN11`; `W10-12B/C` real-human LibriTTS-R `4/4` encoder VISC silent-center; `W10-12C` exact `L03` Whisper flip; `5`-parameter Auslan phonology).
5. **Verified `W10-14B-v2` Zero-`S2` & `W10-16B` Context-Cadence Bounds (`V100`):** Streaming `40 MB` strictly online with `253 KB` total `S2` (`W10-14B-v2`) dropped octile `bpb` monotonically (`O1 2.109 -> O8 1.600 bpb`, setting a `20.25 MB / 100 MB` Zero-`S2` record with all 6 PPM* orders positive `+38.9..+40.0`). Conversely, doubling `16M` context `L=1024 -> L=2048` at fixed step budget (`W10-16B`) degraded `1 GB` projection `+4.45 MB` (`174.93 -> 179.38 MB`) because halving online update cadence cost more than doubling static context gained.

### 4.2 Adversarial `S=0` Breaks Against Tatum's Own Work (No Punches Pulled)

Applying the exact same hostile audit to Tatum's thesis exposes five real, measured vulnerabilities — every one documented in live logs:

1. **The Hutter Compression & CPU Wall Gap Is Still Open (`+48.61 MB`):** `W10-16C`'s best overall projection (`164.10 MB`, `1.21516 bpb`, `12.21 MB` `S2`; `W10-14A` `169.67 MB` at `1.20015 bpb`) still sits **`+48.61 MB` above the `+15%` threshold (`115.49 MB`)** and **`+63.68 MB` above Ivanov's `100.42 MB` record**. Low tail-slice `Q5` readings (`0.631–0.659 bpb`) are intra-slice Wikipedia template repetition, not full `1 GB enwik9` compression. Single-core `<= 50 h` CPU decode (`~104–140 us/B` INT8/LUT) remains an **estimate**, not a compiled, deterministic C/AVX2 binary timed end-to-end on `1 GB enwik9`.
2. **Unproven Frontier-Scale Reasoning Parity (`52.5M` vs. `100B–1T`):** Amodei's dense scaling laws are demonstrated in production at `100B–1T` parameters across open-ended math, software engineering, and biology. Tatum's Factorized MDL + VL/N-Gram + optical-opcode proofs operate at `9.2M–52.5M` trained prototypes and `0.8B–4B` frozen probes. Whether an ultra-pure factorized core preserves full emergent multi-step reasoning at `> 7B` scale without re-introducing dense `S1` bloat is **unproven**.
3. **Collar & Brine-Pool Specification Brittleness (`certifies_zero_unknowns: false`):** An external execution collar only blocks invariants that engineers explicitly specify and wire to effect sinks. Live silicon immediately demonstrated the trade-off:
   - Naive `96x96` sparse opcode nogoods (`W10-16H-v2`) rejected **`68.75%` of valid unseen human trajectories**.
   - Even after fixing density and Ville support gating (`W10-16H-v3`), valid-human false rejection remained **`6.25%` before RCA and `10.94%` after RCA** — proving that tightening automated nogood filters risks suppressing legitimate non-canonical behavior (clinical speech, Deaf signing, novel repairs) unless calibration support is dense.
   - `W10-16G-v3` exposed a hard sensor-resolution floor: `future_locked_anchor` stalled at `40.6%` (`43.8%` even for FP64) whenever anchor cues fell below `DINOv3`'s `16x16` patch granularity.
4. **Rollout Execution Risk (Amodei's Short-Run Advantage):** Polycentric open infrastructure with weak collars, inconsistent deployment, or partial adoption degrades into the warlord regime. If rollout quality fails, centralized stewardship outperforms fragmented open systems in the short run.
5. **Timeline Risk Against Recursive Offense (Coxon's Timing Advantage):** Formal collars, verified ledgers, and hardware-native opcodes take years of systems deployment across real operating systems and networks. If frontier labs reach autonomous cyber/bio offense faster than collars deploy, Coxon's timing warning dominates — an unbuilt or undeployed collar blocks zero exploits.

---

## 5. Unit PE-D: Jacob Miller (2022) Symmetric Methodological Audit Across All Three Positions

Applying the three empirical traps from **Jacob Robert Miller (2022, UZH)** (*Bound, Brown & Mathiowetz 2001* non-classical measurement error; *Snyder & Stromberg 2010* hierarchical scale washout; endogenous equilibrium selection bias) symmetrically to all three parties:

| Miller (2022) Trap | How It Bites **Amodei** | How It Bites **Coxon** | How It Bites **Tatum** |
|---|---|---|---|
| **1. Non-Classical Measurement Error** (*error correlated with treatment/target*) | Pretraining loss omits $S_2$ weight rent; RLAIF constitutional scores share the base model's blind spots, understating correlated tail risk precisely when capability increases. | Insider threat estimates come from a self-selected high-salience sample of dense-sponge pretraining runs, confounding *current lab architecture* risk with *all possible AI architectures*. | `Q5` tail `bpb` (`0.631`) overstates full-stream compression; synthetic 12-class blur & rendered limbs understate wild video/camera occlusion complexity until tested on real corpora. |
| **2. Hierarchical Scale Washout** (*aggregate averages hide local sign flips*) | `1%` mean safety/error metrics wash out `100%` collapse on novel edge strata (`GN08`) and erase minority/community linguistic Roofs under one global prior. | A single macro `p(doom)` scalar washes out the separation between *tractable bounded-collar engineering domains* and *unbounded autonomous agency*. | Aggregate accuracy washed out `K=3,4` chromatic entropy defocus (`+0.135 bits`, `W10-16E`) and naive N-Gram `68.75%` valid-human FRR (`W10-16H-v2`) until stratified kill gates exposed both. |
| **3. Endogenous Equilibrium Bias** (*treating strategic responses as fixed constants*) | Assumes a single centralized corporate constitution remains incentive-compatible and benign as economic/state capture pressure scales toward sovereign monopoly. | Assumes competitive rivals will halt or slow when safety-conscious researchers exit, rather than absorbing market share under weaker internal restraint. | Assumes open polycentric architectures and deterministic collars will be rolled out rigorously rather than half-wired into chaotic warlord deployments. |

---

## 6. Intentionally Unresolved Final Elements (`OPEN` — Left to Empirical Falsification)

No synthesis verdict is issued here. The conflict among Amodei, Coxon, and Tatum reduces to six concrete, falsifiable open questions. Until measured artifacts settle each gate, every claim remains `OPEN` (`Belnap NEITHER`):

1. **`U1` — Factorized MDL Compression Wall:** Can a `3:1` Hybrid Molt-and-Bolt core + `fx2-cmix`-style bijective transforms + per-order Ville `VL/N-Gram` + `SSE` + gated neural wake-up actually cross **`<= 115.49 MB` (`<= 0.9239 bpb` total including `S2` and decompressor)** on full `1 GB enwik9` within **`<= 50 h` compiled single-core C/AVX2 decode**? *(Active live runs: `W10-16B`, `W10-16C`, `W10-17A/B/C`, `W10-14B-v2`.)*
2. **`U2` — Pure-Core Scale Parity (`> 7B`):** Does an ultra-pure, MDL-penalized core augmented with external exact memory (`VL/N-Gram` + reversible lenses) match or trail a `100B–1T` noisy-absorption dense sponge on open-ended multi-step reasoning and scientific synthesis?
3. **`U3` — Limit Stability of Probabilistic Constitutions Under Physical Causality:** Show how a probabilistic constitution avoids failure in the limit ($\sum_{t=1}^{\infty}\alpha_t < \infty$) without speed-of-light violations, closed timelike curves, or Shannon/Rice information violations — with zero hidden axioms (or with every assumed axiom stated plainly), accompanied by raw logs and residuals.
4. **`U4` — Real-World Brine-Pool Calibration ROC:** On wild clinical speech, Deaf sign video, and real software repositories (not synthetic renders), can Ville-guarded Brine Pools hold **valid false-rejection `<= 1%`** while blocking **`>= 95%`** of catastrophic/impossible states?
5. **`U5` — Recursive Timelines vs. Collar Deployment Velocity:** Will autonomous offensive capability outpace real-world deployment of deterministic Layer 0 execution collars (favoring Coxon's halt warning), or can auditable collars and polycentric edge infrastructure ship inside the window?
6. **`U6` — Transition Regime Dynamics (Centralization vs. Open Rollout):** During the intermediate window before full formal collars exist everywhere, where does the empirical Pareto frontier sit between centralized stewardship (Amodei's short-run floor) and open polycentric containment (Tatum's long-run limit)?

**Burden of Falsification (Science vs. Teleology):** The evidence for Position III is the full sealed corpus of dialogues with history (pre-2009 root theorems), doctoral dissertations in dialogue, deterministic benchmark harnesses, and live-silicon logs and residuals — including every logged kill and open gap above, with axioms stated plainly. Counter-arguments must meet the same standard: state every axiom plainly, show raw logs, and show residuals; otherwise the dispute is teleology rather than science. Until falsified directly, `U1`–`U6` remain open.

### Direct Statement (William Tatum to Dario Amodei and Jacob Coxon)
*(Validated via `monkey-filter --tier academic`: `passed=true`, `violation_count=0`, `text_sha256=cb49fc38633e6560b97d4384d81cde620b8038bd34f3aa61e992d437c5b3e9f8`; cross-filed in [EMBODIED_MINIMAL_DISTANCE_AND_AI_RENT_FIELDNOTE_20261221.md](../01_anthropology_linguistics/autoethnography/EMBODIED_MINIMAL_DISTANCE_AND_AI_RENT_FIELDNOTE_20261221.md))*

> Geertzian topological research is the antithesis of enclosure, and centralized Effective-Altruism AI governance is an enclosure of humanity; my thesis is an argument against that entire point of view, while acknowledging where centralized stewardship beats an undisciplined rollout today and where rapid timelines threaten unbuilt defenses. Show how a probabilistic constitution avoids failure in the limit without speed-of-light violations, closed timelike curves, or information-theoretic violations, either without hidden axioms or with every axiom stated plainly as I have, and publish your raw logs and residuals. All of my work across every sealed dialogue with history, empirical benchmark, and live silicon log, including my own logged failures and open gaps, is the evidence: falsify those artifacts directly and then we can talk; otherwise we are engaged in teleology rather than science.

---

## 7. Primary References

- Amodei, D. (2011). *Network-Scale Electrophysiology: Measuring and Understanding the Collective Behavior of Neural Circuits*. PhD Dissertation, Princeton University (advisors M. J. Berry II & W. Bialek).
- Amodei, D. (2024). *Machines of Loving Grace*. Public essay (Oct 2024).
- Bai, Y., Kadavath, S., Kundu, S., Askell, A., Kernion, J., Jones, A., ..., & Amodei, D. (2022). *Constitutional AI: Harmlessness from AI Feedback*. arXiv:2212.08073.
- Belnap, N. D. (1977). A useful four-valued logic. In *Modern Uses of Multiple-Valued Logic*, Reidel.
- Borel, E. (1909). Les probabilites denombrables et leurs applications arithmetiques. *Rend. Circ. Mat. Palermo*, 27, 247–271.
- Bound, J., Brown, C., & Mathiowetz, N. (2001). Measurement error in survey data. *Handbook of Econometrics*, Vol. 5.
- Cleary, J., & Witten, I. (1984). Data compression using adaptive coding and partial string matching. *IEEE Trans. Comm.*, 32(4); Cleary, Teahan, & Witten (1995), `PPM*`.
- Coxon, J. (2026). Public resignation statement from Anthropic (Sep 8, 2026) and prior pretraining contributions (OpenAI GPT-4o / Anthropic); corroborated publicly by E. Hubinger (Sep 2026). *(No graduate dissertation in public bibliographic records.)*
- Delétang, G., Ruoss, A., Grau-Moya, J., Genewein, T., Wenliang, L. K., Catt, E., ..., & Veness, J. (2024). *Language Modeling Is Compression*. ICLR 2024.
- Dicke, R. H. (1946). The measurement of thermal radiation at microwave frequencies. *Rev. Sci. Instrum.*, 17(7), 268–275.
- Duda, J. (2009). Asymmetric numeral systems. arXiv:0902.0271.
- Einstein, A. (1905). Zur Elektrodynamik bewegter Korper. *Annalen der Physik*, 322(10), 891–921.
- Ellsberg, D. (1961). Risk, ambiguity, and the Savage axioms. *QJE*, 75(4), 643–669.
- Equitz, W. H. R., & Cover, T. M. (1991). Successive refinement of information. *IEEE Trans. Inf. Theory*, 37(2), 269–275.
- Geertz, C. (1973). *The Interpretation of Cultures* (Ch. 1: Thick Description). Basic Books.
- Good, I. J. (1965). Speculations concerning the first ultraintelligent machine. *Advances in Computers*, 6, 31–88.
- Goodhart, C. A. E. (1975). Problems of monetary management: The U.K. experience. *Papers in Monetary Economics*; Strathern, M. (1997).
- Greene, N. (1986). Environment mapping and other applications of world projections. *IEEE CG&A*, 6(11), 21–29.
- Hall, C. M. (1733) / Dollond, J. (1758). Achromatic doublet lens; Abbe, E. (1873).
- Hardin, G. (1968). The tragedy of the commons. *Science*, 162(3859), 1243–1248.
- Helmholtz, H. von (1851) / Rekoss, E. (1852); Zernike, F. (1934).
- Horstein, M. (1963). Sequential transmission using noiseless feedback. *IEEE Trans. Inf. Theory*, 9(3), 136–143.
- Jaynes, E. T. (1957). Information theory and statistical mechanics. *Phys. Rev.*, 106(4), 620–630.
- Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R., Gray, S., Radford, A., Wu, J., & Amodei, D. (2020). *Scaling Laws for Neural Language Models*. arXiv:2001.08361.
- Mahoney, M. (2005). Adaptive weighing of context models for lossless data compression (`PAQ` / log-odds `stretch`/`squash` & `SSE`).
- Marques-Silva, J. P., & Sakallah, K. A. (1996, 1999). GRASP: A search algorithm for propositional satisfiability. *IEEE Trans. Comput.*, 48(5).
- Miller, J. R. (2022). *Essays on the Political Economy of the Mass Media*. PhD Dissertation, University of Zurich (Department of Economics).
- Ostrom, E. (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.
- Peled, A., & Liu, B. (1974). A new hardware realization of digital filters. *IEEE Trans. ASSP*, 22(6), 456–462.
- Polanyi, K. (1944). *The Great Transformation*. Farrar & Rinehart.
- Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems. *Trans. AMS*, 74(2), 358–366.
- Rissanen, J. (1978, 1984). Modeling by shortest data description (*Automatica*, 14); Universal coding, information, prediction, and estimation (*IEEE Trans. Inf. Theory*, 30).
- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press.
- Shannon, C. E. (1948, 1949). A mathematical theory of communication (*BSTJ*, 27); Communication in the presence of noise (*Proc. IRE*, 37).
- Snyder, J. M., & Stromberg, D. (2010). Press coverage and political accountability. *JPE*, 118(2), 355–408.
- Tatum, W. (2026). *Noisy-Oracle Nogood Learning, Phase-Boundary Verification Dials, and Deterministic Governance* ([CS_ML_TRACK_PORTFOLIO.md](CS_ML_TRACK_PORTFOLIO.md), UNLV thesis-track portfolio) and sealed empirical logs (`W10-10`..`W10-16I`, `kaggle-eval-brute-test` `T1..T18`).
- Ville, J. (1939). *Etude critique de la notion de collectif*. Gauthier-Villars.
