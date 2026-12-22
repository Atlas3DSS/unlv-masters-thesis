# Research Taste Non-Identifiability, Closed-Oracle Projection, and the Scale-Inefficiency Category Error

**Thesis Track:** `02_machine_learning` (Cross-linked to `06_falsification_and_prior_updates` and `08_macroeconomics_monetary_efficiency`)  
**Primary Dataset Audited (Frozen Offline):** Przemysław Dębiak (`@FakePsyho`), *AtCoder Heuristic Contests · Model rankings*, [`https://fakepsyho.github.io/ahc-test/`](https://fakepsyho.github.io/ahc-test/) and [`https://x.com/FakePsyho/status/2134739210183532937`](https://x.com/FakePsyho/status/2134739210183532937) (captured `2026-12-22`, 18 frontier models $\times$ 4 contests = 72 runs, 150 shared test cases per contest; frozen verbatim in [`data/fakepsyho_ahc_snapshot_20261222.json`](data/fakepsyho_ahc_snapshot_20261222.json)).  
**Verification Harness:** `python3 -B experiments/verify_research_taste_identifiability.py` (pure Python standard library; wired into top-level `make verify`).  
**Scope Boundary:** `certifies_zero_unknowns: false`.

---

## 1. Executive Summary & Symmetric `S=0` Verdict

On December 20–22, 2026, competitive heuristic programmer Przemysław Dębiak (`@FakePsyho`) published an empirical evaluation of 18 frontier LLM configurations across 4 four-hour AtCoder Heuristic Contests (`AHC070`, `AHC071`, `AHC073`, `AHC075`), reporting that OpenAI's `Astra 6.3` placed `#1` on 3 of 4 contests (avg. placement `1.25`, avg. time to beat human winners `04:20`) and posted a `3.670x` geometric-mean pairwise wall-clock ratio over `Astra 6.2`. From these tables, Dębiak advanced three stronger claims:

1. That the benchmark measures **"research taste"** — defined in his follow-up reply as *"ability to correctly choose promising approaches."*
2. That `Astra 6.3` is *"4x more efficient with submits than Astra 6.2,"* which if transferred to ML implies *"a 4x speedup in AI capabilities research every two months (assuming compute is the only bottleneck)."*
3. That because the models outperform human contest winners, there is no copying confound and no epistemic obstruction to inferring "research taste" from final score trajectories.

In response, the thesis author (`@Orwelian84`) objected charitably that Dębiak had measured a real phenomenon, but **not** research taste — specifically arguing that without seeing the solvers' **falsification logs** one cannot know what generated the curve, while informally calling the measured behavior `"herding"` and arguing that frontier S-1 capital structures juxtaposed against DeepSeek's architectural optimization papers show **acceptance of inefficiency in order to scale**, not research taste.

Applying symmetric `S=0` verification directly to Dębiak's own raw embedded JSON (`data/fakepsyho_ahc_snapshot_20261222.json`) yields a clean, two-sided mathematical verdict:

| Party & Specific Claim | `S=0` Verification Verdict | Exact Mathematical / Empirical Basis |
|---|---|---|
| **Dębiak (`@FakePsyho`):** Frontier models outperform top human winners on 1h vs 4h closed-oracle AtCoder Heuristic Contests | **CONFIRMED** | `Astra 6.3` beats `#1` human winners by `+37.25%` (`AHC070`), `+33.14%` (`AHC075`), `+1.98%` (`AHC073`), `+0.032%` (`AHC071`). Real engineering capability. |
| **Dębiak (`@FakePsyho`):** Observed `3.670x` ratio measures *"4x efficiency with submits"* and tracks *"research taste"* $\implies$ `4x/2mo` ML research speedup | **FALSIFIED (`RT-T1..RT-T5`)** | Ratio is `3600 / t_cross` (wall-clock, NOT submits); `Astra 6.3` used **`1.323x` MORE checkpoints (`786` vs `594`)**, **`1.756x` MORE API spend (`$82.84` vs `$47.17`)**, and a **LOWER update hit-rate (`17.2%` vs `19.0%`)** than `Astra 6.2`. Exact $n=4$ 95% CI is **`[0.705x, 19.098x]` ($p = 0.0870 > 0.05$)**; 3-way harness throughput differs by **`5.2x–6.2x`**; AHC is a rank-1 closed-oracle projection ($\Delta_{\text{Goodhart}} \equiv 0$, $\dim \ker = 2$). |
| **Thesis Author (`@Orwelian84`):** Without falsification logs you cannot identify taste; benchmark measures a real thing, just not taste; conflating scale spend with taste is a category error | **CONFIRMED (`RT-T1, RT-T4, RT-T5`)** | Exact multiplicative non-identifiability $\Lambda = K \cdot p_\tau \cdot \eta$; Amdahl bound (`<= 1.57x` at $f_{\text{open}}=0.50$) + Goodhart amplification; Pareto frontier shows `Sol 6.2` (`#3`, `$13.11`) vs `Astra 6.3` (`#1`, `$82.84`, `6.32x` spend). |
| **Thesis Author (`@Orwelian84`):** Informal label `"herding"` in initial reply | **PARTIALLY IMPRECISE — LOGGED & CORRECTED** | Literal Banerjee (1992) human-consensus herding is ruled out by `+33%` to `+37%` wins over human champions. The precise failure modes are **falsification-log non-identifiability**, **harness checkpoint disparity**, **closed-oracle policy-basin concentration**, and **scale-for-score inefficiency**. |

![Research Taste Non-Identifiability 4-Panel Mathematical Proof](media/research_taste_identifiability_proof.png)

---

## 2. Dense Compact Proofs (`RT-T1` through `RT-T6`)

### Theorem `RT-T1`: Multiplicative Non-Identifiability Without Falsification Logs

Let an agent solve an optimization problem $P$ equipped with an exact, deterministic, noiseless local oracle $J: \mathcal{X} \to \mathbb{R}$. Between external score checkpoints, the agent samples $K \ge 1$ unobserved internal hypotheses, code edits, reasoning branches, and local 16-core test evaluations (the unobserved **falsification log** $\mathcal{F}$ with cardinality $|\mathcal{F}| = K$) from an approach prior $\pi_\tau$ parameterized by true approach-selection quality ("taste") $\tau$.

Define the single-draw approach hit-rate $p_\tau(\epsilon) := \mathbb{P}_{x \sim \pi_\tau}(J(x) \ge J^* - \epsilon)$. Because the exact local oracle $J$ allows keeping strictly the maximum of $K$ hidden draws ($S_K = \max_{1 \le k \le K} J(x_k)$), the exceedance probability satisfies:
$$P_{\text{hit}}(\epsilon;\, \tau, K) \;=\; 1 - \big(1 - p_\tau(\epsilon)\big)^K \;=\; 1 - \exp\!\Big(-K \cdot p_\tau(\epsilon) + O(K p_\tau^2)\Big).$$

**Identifiability Obstruction.** The observed score trajectory depends solely on the product invariant $\Lambda := K \cdot p_\tau(\epsilon) \cdot \eta$ (where $\eta$ is local harness execution/compilation throughput). Consequently, any observed pairwise wall-clock speedup ratio $R_{\text{obs}} = \Lambda_2 / \Lambda_1$ factors as:
$$R_{\text{obs}} \;=\; \underbrace{\frac{p_{\tau_2}(\epsilon)}{p_{\tau_1}(\epsilon)}}_{\text{True Taste } \Delta\tau} \;\times\; \underbrace{\frac{K_2}{K_1}}_{\substack{\text{Unseen Falsifications} \\ |\mathcal{F}_2| / |\mathcal{F}_1|}} \;\times\; \underbrace{\frac{\eta_2}{\eta_1}}_{\substack{\text{Harness \& Oracle} \\ \text{Throughput}}}.$$
One observed scalar ($R_{\text{obs}}$) cannot invert three unknowns. For concrete verification (`verify_research_taste_identifiability.py`): a high-taste agent $(p_\tau = 0.40,\; K = 5)$ and a $10\times$ lower-taste, $10\times$ brute-force agent $(p_\tau = 0.0498,\; K = 50)$ generate the **exact same** exceedance probability $P_{\text{hit}} = 0.922240$ (`gap < 1e-12`).

**Direct Empirical Verification in Dębiak's Own Data.** Dębiak's post claimed `Astra 6.3` was *"4x more efficient with submits than Astra 6.2."* Inspection of his own JavaScript (`compareContest`) reveals the matrix never divided by submit count (`runs`); it computed `3600 / t_cross` (wall-clock seconds to cross the opponent's final score). Inspecting his own recorded `runs` (*"Recorded checkpoints before the final evaluation"*), `curve` updates, and `cost` proves the opposite of submit efficiency:

| Metric (4-Contest Total) | `Astra 6.3` (`Codex`) | `Astra 6.2` (`Codex`) | Ratio (`6.3 / 6.2`) |
|---|---:|---:|---:|
| Recorded Checkpoints (`runs`) | **`786`** (`469, 47, 181, 89`) | `594` (`313, 54, 154, 73`) | **`1.323x` MORE runs** |
| Estimated API Spend (`cost`) | **`$82.84`** (`$25.00` on `AHC070`) | `$47.17` (`$9.33` on `AHC070`) | **`1.756x` MORE spend** (`2.68x` on `AHC070`) |
| Monotonic Best-Score Updates (`len(curve)`) | `135` | `113` | `1.195x` |
| **Update Hit Rate (`updates / runs`)** | **`17.18%`** | **`19.02%`** | **`0.903x` (LOWER hit rate)** |

`Astra 6.3` achieved higher final scores in less wall-clock time **while burning `32.3%` more recorded checkpoints, `75.6%` more API dollars, and posting a *lower* per-checkpoint improvement hit rate than `Astra 6.2`**. Without the full falsification logs (token counts, dead branches pruned, and local 16-core compile/eval calls per checkpoint), attributing the `3.670x` wall-clock ratio to "research taste" is mathematically unidentified.

---

### Theorem `RT-T2`: Three-Way Agent Harness Throughput Confound

Dębiak's benchmark did not evaluate the 18 models inside a common agent harness. Every model string in `fakepsyho.github.io/ahc-test/` explicitly encodes one of three provider-specific harnesses (`Codex`, `Claude Code`, `Antigravity`):

| Agent Harness | Models ($n$) | Mean Checkpoints (`runs`) | Mean Updates | Mean Update Hit Rate | Mean API Spend | Mean Avg. Placement |
|---|---:|---:|---:|---:|---:|---:|
| **`Codex`** (OpenAI) | 7 | **`942.3`** | `122.1` | `14.5%` | `$32.04` | `7.36` |
| **`Claude Code`** (Anthropic) | 7 | **`180.1`** (`5.23x` fewer) | `46.4` | `26.4%` | `$57.02` | `14.07` |
| **`Antigravity`** (Google) | 4 | **`152.2`** (`6.19x` fewer) | `46.0` | `31.3%` | `$111.76` | `7.75` |

Across all 18 models, `Corr(avg_placement, log(runs)) = -0.2678` (more checkpoints improve rank), whereas **`Corr(avg_placement, update_hit_rate) = +0.0604`** (higher per-checkpoint accuracy slightly *worsens* rank because slower harnesses emit fewer checkpoints per hour). Notably, `Antigravity · gemini-4-neon` achieved `#4` overall and beat the human winner on **4/4 contests using only `135` total checkpoints (`5.82x` fewer than `Astra 6.3`'s `786`)**, and `Claude Code · claude-fable-5-2` beat the `AHC070` human winner by `+17.8%` in **16 checkpoints (`29.3x` fewer than `Astra 6.3`'s `469`)**. Cross-lab comparisons in this table are structurally confounded by a `5.2x–6.2x` harness checkpoint throughput disparity.

---

### Theorem `RT-T3`: Small-Sample Non-Significance ($n=4$) and the `0.000188%` Discontinuity Cliff

Dębiak's headline `3.670x` (`Astra 6.3` vs `Astra 6.2`) is the geometric mean of 4 contest ratios:
$$r \;=\; \big[\, 6.8441\;(\text{AHC070}),\;\; 8.3527\;(\text{AHC071}),\;\; 0.8447\;(\text{AHC073}),\;\; 3.7578\;(\text{AHC075}) \,\big].$$

1. **Exact Student-$t$ Inference ($df = 3$):** Taking $\ell_i = \ln r_i$, we have $\bar{\ell} = 1.3003$, sample SD $s_\ell = 1.0365$, SE $= 0.5183$, giving $t_3 = 2.5089$ and **exact two-sided $p = 0.0870 > 0.05$**. With $t_{0.975,\,3} = 3.1824$, the **exact 95% confidence interval for the true speedup ratio is $[0.705\times,\; 19.098\times]$** — spanning unity (`1.0x`, zero speedup).
2. **Cost- and Run-Adjusted Ratios:** Dividing by `Astra 6.3`'s `1.7563x` API spend yields **`2.090x` (95% CI `[0.402x, 10.874x]`)**; dividing by its `1.3232x` checkpoint count yields `2.774x`.
3. **Step-Function Discontinuity on `AHC071`:** Psyho's ratio $R(A, B) = 3600 / t_{\text{cross}}$ is **discontinuous at a final-score tie**. On `AHC071`, `Astra 6.3` scored `1,593,996` vs `Astra 6.2`'s `1,593,993` — a margin of **3 points out of 1,593,996 (`+0.000188%`, 1.9 parts per million)**. Because `Astra 6.3` passed `1,593,993` at `t = 431 s` (`1,593,995`), a 1.9 ppm margin is magnified into an **`8.353x` ratio**. A single `-5` point perturbation (`-0.00031%`, one simulated-annealing seed fluctuation) flips `AHC071` from `8.353x` to `0.952x` (`3427 / 3600`) and collapses the entire 4-contest headline from **`3.670x` to `2.133x`** (even a `-2` point shift collapses it to `2.925x`).

---

### Theorem `RT-T4`: Closed-Oracle Rank-1 Projection, Amdahl's Bound, and Goodhart Amplification

Decompose open-world scientific and ML **research taste** into a 3-component direct sum (extending Blackwell 1953, Popper 1959, Kuhn 1962, and Goodhart 1975):
$$\mathcal{T}_{\text{research}} \;=\; \underbrace{\mathcal{T}_{\text{select}}}_{\substack{\text{Choosing non-trivial,} \\ \text{un-Goodharted problems} \\ \text{& representations}}} \;\oplus\; \underbrace{\mathcal{T}_{\text{falsify}}}_{\substack{\text{Designing minimal-cost} \\ \text{experiments to kill} \\ \text{confounds & bad priors}}} \;\oplus\; \underbrace{\mathcal{T}_{\text{exploit}}}_{\substack{\text{Optimizing a fixed, exact,} \\ \text{noiseless local objective } J}}.$$

An AtCoder Heuristic Contest provides a fixed specification, a fixed test distribution, and an exact millisecond 16-core local verifier. It enforces $\dim(\mathcal{T}_{\text{select}}) = 0$ and $\Delta_{\text{Goodhart}}(x) := J_{\text{true}}(x) - \hat{J}_{\text{proxy}}(x) \equiv 0$. Formally, the AHC benchmark is a **rank-1 linear projection** $\Pi_{\text{exploit}}: \mathcal{T}_{\text{research}} \to \mathcal{T}_{\text{exploit}}$ with **2-dimensional invisible kernel** $\ker(\Pi_{\text{exploit}}) = \mathcal{T}_{\text{select}} \oplus \mathcal{T}_{\text{falsify}}$.

Two immediate obstructions block Dębiak's extrapolation to *"a 4x speedup in AI capabilities research every two months"*:

1. **Amdahl's Law Obstruction (1967):** Let $f_{\text{open}} \in (0, 1)$ be the fraction of real ML/scientific research wall-time and failure-mass governed by problem framing, metric auditing, confound isolation, and slow/noisy validation (inside $\ker(\Pi_{\text{exploit}})$). Even granting an exact $S_{\text{exploit}} = 3.67\times$ (or $4.0\times$) gain on fixed-objective coding:
   $$S_{\text{total}} \;=\; \frac{1}{f_{\text{open}} + (1 - f_{\text{open}}) / S_{\text{exploit}}} \;<\; \frac{1}{f_{\text{open}}}.$$
   At $f_{\text{open}} = 0.50$, $S_{\text{total}} = \mathbf{1.57\times}$ (`1.60x` at `4.0x`, hard-capped at `2.00x` even at $S_{\text{exploit}} = \infty$). At $f_{\text{open}} = 0.70$, $S_{\text{total}} = \mathbf{1.28\times}$ (hard-capped at `1.43x`).
2. **Goodhart Amplification (Manheim & Garrabrant 2018; Skalse et al. 2022):** Whenever $\Delta_{\text{Goodhart}} \neq 0$ — as observed empirically in Track 06's `W10-21E v1` visual-QA catch where automated frequency metrics improved while checkerboard corruption appeared on the rendered image — accelerating $\mathcal{T}_{\text{exploit}}$ *without* advancing $\mathcal{T}_{\text{falsify}}$ strictly **increases** proxy-gaming error: $\partial \hat{J}/\partial k > 0$ while $\partial V_{\text{true}}/\partial k < 0$ beyond the Goodhart knee (Panel D).

---

### Theorem `RT-T5`: The Scale-Inefficiency Category Error (S-1 CapEx vs. DeepSeek Architectural Efficiency)

Linking directly to Track 08 (`08_macroeconomics_monetary_efficiency/FED_CENTURY_TINBERGEN_AND_COMPUTE_EFFICIENCY_SYNTHESIS.md`), juxtaposing Western frontier-lab S-1 capital and inference burn structures (CoreWeave S-1; Anthropic late-2026 S-1 capital intensity) against DeepSeek's architectural efficiency literature (DeepSeek-AI MLA, FP8 mixed-precision training, DualPipe, Native Sparse Attention) exposes a fundamental **category error** in calling closed-oracle score gains "research taste":

$$\text{Scale Exploitation:}\quad \max_x J(x) \;\;\text{by spending } C \uparrow \qquad \neq \qquad \text{Research Taste:}\quad \max_{a \in \mathcal{A}} \frac{\Delta V(a)}{\Delta \log C} \;\;\text{subject to } \Delta_{\text{Goodhart}} = 0.$$

Accepting higher compute, API spend, and checkpoint burn to climb a fixed objective is **scale-elastic exploitation**, not taste. Dębiak's own 18-model cost-rank Pareto frontier illustrates the exact tension:

| Pareto-Efficient Model | Avg. Placement | Total API Spend (`4` Contests) | Total Checkpoints (`runs`) | Marginal Spend per Rank Improved |
|---|---:|---:|---:|---:|
| `Codex · gpt-6.1-terra` | `16.75` | `$2.87` | `1,660` | — |
| `Codex · gpt-6.1-sol` | `8.25` | `$8.88` | `874` | `$0.71 / rank` |
| **`Codex · gpt-6.2-sol`** | **`3.50`** | **`$13.11`** | `610` | `$0.89 / rank` |
| `Codex · gpt-6.2-astra` | `1.75` | `$47.17` | `594` | `$19.46 / rank` |
| **`Codex · gpt-6.3-astra`** | **`1.25`** | **`$82.84`** | `786` | **`$71.34 / rank`** (`6.32x` total spend over `Sol 6.2`) |

Moving from `#3` (`Sol 6.2`, `$13.11`) to `#1` (`Astra 6.3`, `$82.84`) costs `$30.99` per placement gained overall and `$71.34` per placement on the final step from `6.2` to `6.3` (while `Neon 4` spends `$125.87` for `#4`). Genuine research taste — exemplified by architectural compression, lossless nullspace decompositions, or DeepSeek-style KV-cache and routing breakthroughs — shifts the *efficiency frontier* down in compute at fixed or higher validity, rather than paying exponentially higher inference burn to extract `0.000188%` to `9.9%` extra margin on a fixed closed-oracle scorer.

**Self-Goodharting "Taste" into Preference for Scale.** Formally, treating closed-oracle score climb as a measure of "research taste" Goodharts the evaluator itself: the benchmark rewards local optimization of a *preference for scale* (more checkpoints, faster harness throughput, steeper API spend) rather than genuine intelligence, representation discovery, or thermodynamic/algorithmic efficiency — the exact properties required for open-world general intelligence (`AGI`/`ASI`) under finite physical budgets.

---

### Theorem `RT-T6`: Unseparated Temporal Exposure Confound

Verified AtCoder dates for all four benchmarked contests are: `AHC070` (`2026-08-29`), `AHC071` (`2026-09-13`), `AHC073` (`2026-10-17`), and `AHC075` (`2026-11-29`). Comparing contest dates against Dębiak's own embedded `releases` table:

- `Astra 6.3` (`2026-12-11`) and `Helium 4` (`2026-12-18`) were released **after 4/4 contests were already public**.
- `Astra 6.2` (`2026-11-17`), `Sol 6.2` (`2026-11-17`), and `Neon 4` (`2026-11-18`) were released **after 3/4 contests** (`AHC075` followed by 11–12 days).
- The bottom three models (`Fable 5`, `Opus 5`, `Sonnet 5`, released June–July 2026) predated **0/4 contests**.
- Across all 18 models, **`Corr(avg_placement, n_contests_public_before_release) = -0.7532`**.

**Strict `S=0` Qualification:** Because model release date also tracks genuine capability improvements across 2026, `r = -0.7532` does **not** prove memorization or cheating. It proves an **unseparated temporal confound**: evaluating retrospectively on contests that predated the top model's release makes it impossible to distinguish out-of-distribution generalization from post-contest RL distribution exposure without prospective, post-release held-out contests.

---

## 3. Symmetric `S=0` Self-Audit & the Sociology of Scientific Embarrassment

In the anthropology of science (Merton 1942 *Organized Skepticism*; Popper 1959; Messick 1989 *Construct Validity*; Campbell 1979), pointing out a construct-validity failure — *"you measured a real thing, just not research taste"* — is neither adversarial nor unkind. It is the core protective norm of empirical discourse: it preserves the valid measurement (`Astra 6.3` dominates 1-hour closed-oracle heuristic coding) while pruning an unidentifiable extrapolation before capital allocation or public policy treats a rank-1 benchmark as a universal law.

Epistemic **embarrassment** arises asymmetrically when high domain authority converts into unqualified certainty outside the domain's identifiability boundary (*"then no, it's completely opposite... research taste = ability to correctly choose promising approaches"*) while overlooking five verifiable obstructions already present in the author's own published JSON (`runs`, `cost`, harness splits, $n=4$ CI crossing `1.0x`, and `0.000188%` cliff sensitivity).

Equally, `S=0` forbids one-sided audits. The thesis author's own initial reply (`@Orwelian84`) contained an imprecise word choice that is formally logged here:

1. **Error Logged:** Using `"herding"` without qualification invited Dębiak's valid narrow rebuttal under Banerjee's (1992) definition (copying popular human approaches). A solver exceeding the `#1` human winner by `+37.25%` (`AHC070`) and `+33.14%` (`AHC075`) is not copying the human winner's submission.
2. **Correction Applied:** Replace `"herding"` with the four verified mechanisms proven above: (i) **falsification-log non-identifiability (`RT-T1`)**, (ii) **harness checkpoint-bandwidth disparity (`RT-T2`)**, (iii) **closed-oracle policy-basin exploitation (`RT-T4`)**, and (iv) **scale-inefficiency category error (`RT-T5`)**.

Logging both the falsification of the external claim *and* the author's own terminological correction in the same permanent ledger removes embarrassment from error: error is treated as an ordinary calibration event rather than a status threat.

---

## 4. References

- Amdahl, G. M. (1967). *Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities*. AFIPS Conference Proceedings, 30, 483–485.
- Banerjee, A. V. (1992). *A Simple Model of Herd Behavior*. Quarterly Journal of Economics, 107(3), 797–817.
- Bikhchandani, S., Hirshleifer, D., & Welch, I. (1992). *A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades*. Journal of Political Economy, 100(5), 992–1026.
- Blackwell, D. (1953). *Equivalent Comparisons of Experiments*. Annals of Mathematical Statistics, 24(2), 265–272.
- Campbell, D. T. (1979). *Assessing the Impact of Planned Social Change*. Evaluation and Program Planning, 2(1), 67–90.
- Cronbach, L. J., & Meehl, P. E. (1955). *Construct Validity in Psychological Tests*. Psychological Bulletin, 52(4), 281–302.
- Dębiak, P. (`@FakePsyho`) (2026). *AtCoder Heuristic Contests · Model rankings*. `https://fakepsyho.github.io/ahc-test/` and `https://x.com/FakePsyho/status/2134739210183532937` (accessed `2026-12-22`).
- DeepSeek-AI (2024–2026). *DeepSeek-V2 / V3 / R1 / Native Sparse Attention Technical Reports* (MLA, FP8, DualPipe, hardware-aligned sparse routing).
- Goodhart, C. A. E. (1975). *Problems of Monetary Management: The U.K. Experience*. Papers in Monetary Economics, Reserve Bank of Australia.
- Kuhn, T. S. (1962). *The Structure of Scientific Revolutions*. University of Chicago Press.
- Manheim, D., & Garrabrant, S. (2018). *Categorizing Variants of Goodhart's Law*. arXiv:1803.04585.
- Merton, R. K. (1942). *A Note on Science and Democracy* (later *The Normative Structure of Science*). Journal of Legal and Political Sociology, 1, 115–126.
- Messick, S. (1989). *Validity*. In R. L. Linn (Ed.), *Educational Measurement* (3rd ed., pp. 13–103). Macmillan.
- Popper, K. R. (1959). *The Logic of Scientific Discovery*. Hutchinson.
- Skalse, J., Howe, N., Krasheninnikov, D., & Krueger, D. (2022). *Defining and Characterizing Reward Gaming*. NeurIPS 2022.
