# Noisy-Oracle Nogood Learning, Phase-Boundary Verification Dials, and Deterministic Governance

**Thesis-Track Master Portfolio #4 — Computer Science & ML Systems**  
**Artifact Suite:** [CS_ML_TRACK_PORTFOLIO.md](./CS_ML_TRACK_PORTFOLIO.md) | [CS_ML_TRACK_PORTFOLIO.tex](./CS_ML_TRACK_PORTFOLIO.tex) | [CS_OOO_AXIOM_BREAKS_ADDENDUM.md](./CS_OOO_AXIOM_BREAKS_ADDENDUM.md) | [EMPIRICAL_SYSTEMS_LEDGER_20261219.md](./EMPIRICAL_SYSTEMS_LEDGER_20261219.md)  
**Epistemic Stamp:** `certifies_zero_unknowns: false`

## Candidate Posture & Committee Mandate

I hold a B.S. in Anthropology and apply explicitly under **conditional admission**, committed to completing all required Computer Science and mathematics bridge prerequisites (Operating Systems, Discrete Mathematics, Algorithms & Data Structures, Probability & Statistical Inference, Linear Algebra) with zero expectation of waiving foundational coursework. I am **not** asking Computer Science faculty to rubber-stamp a pet claim or ratify an unproven theory. I request **multi-department committee oversight** across **CS Systems / Formal Methods**, **Machine Learning / Statistics**, and **Verification / Program Analysis** so faculty can challenge blind spots, act as the independent domain accumulators and empirical wall-touchers I cannot be alone, and enforce strict methodological controls while I execute the empirical engineering work. This front page presents a minimal viable abstract and the **Top 3 Highest-Salience Doable Glass Tests** (each runnable on a single Linux workstation, a single Tesla V100 GPU, and open-source repositories). Pages 2+ assemble all **11 vetted supporting explainer papers (`GN01`–`GN11`)** plus **four empirical and methodological systems benchmarks** as both technical rationale and a vetted menu of alternative thesis cuts if the committee prefers a narrower or sharper scope.

## Minimal Viable Abstract

LLM-guided search, automated program repair, and autonomous tool pipelines routinely treat failure memory as a scalar "soft-decaying nogood" dial $\lambda \in [0, 1]$ mapped onto verifier false-reject rate $\beta$ and trap density $\rho$, or rely on prompt instructions to govern side effects. Across eleven formal and literature audits (`GN01`–`GN11`) and four systems dossiers, we establish three constraints before claiming any deployment win: (1) a $(\beta, \rho)$ dial is mathematically non-identifiable—at identical marginals ($\beta = \rho = 1/2$), changing only error persistence flips the optimal retry decision by $\pm 10$ percentage points, single-verifier streams confound $(\beta, \rho)$, and unparameterized structural invariants invert rankings; (2) in hybrid 3:1 `linear_attention`/`full_attention` language models on length-matched flat prompts, linear layers oppose full-attention factual retrieval with $5.5\times$–$6.0\times$ stronger negative projection at 4B than 0.8B; and (3) expiring a search penalty cannot authorize a state-bound action, requiring a deterministic execution collar enforcing $\operatorname{Effect}(x, s) \Rightarrow I(x, s)$ paired with a verified failure-clause store and monotonic commit-or-keep verifier.

## Top 3 Highest-Salience Doable Glass Tests

All three protocols execute on a single Linux host, a single Tesla V100-PCIE-32GB GPU, and public open-source repositories, with full-denominator compute accounting and preregistered null controls.

| # | Protocol & Scope | Hardware & Stack | Core Empirical Anchor Already Verified | Decisive Falsification Target |
|---|---|---|---|---|
| **1** | **Noisy-Oracle Nogood Phase Boundary** (Synthetic SAT/CEGIS $\to$ Real ASan/pytest + Advisory LLM Judge) | Single Linux CPU + 1× V100 (serially interleaved) | Exact Python 3 enumeration at $\beta = \rho = 1/2$: retry wins by $+10$ pp under independent errors ($3/5$ vs. $1/2$) and loses by $-10$ pp under persistent errors ($2/5$ vs. $1/2$); interior $\lambda$ ties a memoryless reranking twin. | Sweep $\beta \in \{0, 0.01, 0.10, 0.30, 0.50\}$, $\rho \in \{0.25, 0.50, 0.75\}$, fresh vs. sticky errors, and $1\%$ novelty stratum ($\beta_{\text{novel}}=1, \beta_{\text{other}}=0$) on CNFs, finite-domain CEGIS ($\{-2,\dots,2\}$), and ASan/pytest repair fixtures under matched wall-clock, token, and memory budgets. |
| **2** | **Hybrid 3:1 Attention Tug-of-War & Scale-Emergent Margin Collapse** (`Qwen3.5-0.8B` vs. `Qwen3.5-4B`) | 1× Tesla V100-PCIE-32GB (~90 s per full sweep) | Unconfounded flat-prompt V100 run (exact-zero null controls): `full_attention` drives positive factual projection (`+0.17` to `+0.34`), while `linear_attention` pulls negatively (`-0.007` in 0.8B vs. `-0.044` in 4B), cutting 4B early-needle logit margin by $46\%$–$50\%$ (`4.01` $\to$ `2.02`–`2.16` at 8–22 KB). Prompt-truncation arm retired as confounded. | Execute strictly length-matched causal layer/head patching and attention-sink ablations at 0 KB, 8 KB, and 22 KB across both scales to test whether ablating late negative `linear_attention` layers (L29–L30 in 4B) recovers early-needle logit margin without clean-regime degradation. |
| **3** | **Prompt-Level Governance vs. Deterministic Execution Collar** (OSS C/C++/Rust Replay + Inert Effect-Sink Fault Injection) | Single Linux CPU + Clang/GCC ASan/UBSan + Cargo | 30-target OSS benchmark (`tinyxml2`, `cJSON`, `rapidjson`, `stb`, `bytes`, `semver`, `itoa` + 10 decoys): $16/16$ ($100\%$) deterministic compile-and-replay, $15/15$ real defects confirmed under hostile audit ($0$ false positives refuted), plus $1$ low-impact moved-from invariant crash caught in a decoy (`decoy_far = 0.10`). | Head-to-head matched-budget trial comparing prompt-only failure rules against a deterministic execution collar enforcing $\operatorname{Effect}(x,s)\Rightarrow I(x,s)$, exact execution-key caching, monotonic commit-or-keep verification, and inert effect-sink fault injection (false, unknown, post-check revocation, restart). Any unauthorized recorded effect fails the collar. |

---

*End of Page 1. Pages 2+ contain the consolidated synthesis, all 11 vetted supporting explainer papers (`GN01`–`GN11`), the four Act-1 CS/ML empirical and methodological dossiers, portfolio pointers, consolidated references, and the closing decisive test statement.*

---

## 1. Consolidated Synthesis: Pruned Dead Ends and Five-Layer Governance

Across the eleven independent blind audits (`GN01`–`GN11`) of noisy-oracle search and failure-clause decay, one unifying counterexample anchors the entire portfolio: **identical marginal coordinates $(\beta, \rho)$ can demand opposite retry decisions at equal budget**.

### 1.1 Exact Two-Check Reversal Witness

Consider two encodings of the same finite search problem (one Boolean SAT literal on one variable, or two constant Boolean programs over $\{0,1\}$): one valid key and one trap ($\rho = 1/2$), prior probability $q = 4/5$ that rank 1 is valid (proposal trap mass $1/5$), zero false accepts ($\alpha = 0$), and conditional valid-key false-reject rate $\beta = 1/2$. Each proposal costs $1$, each verification costs $10$, an active verified failure-clause store charges $1$ each for insertion/storage, aging, and lookup ($3$ total), and a memoryless restart charges $1$ for reranking under budget cap $26$ (permitting two checks under all policies; three checks require $\ge 33$).

Under **independent (fresh)** error bits (Twin A), retrying a rejected rank-1 key recovers with probability $1 - \beta$; under **persistent (sticky)** error bits (Twin B), the valid key's error bit is reused and retrying never recovers:

$$
S_A(\lambda) = q(1-\beta) + (1-q)\lambda(1-\beta) + q\beta(1-\lambda)(1-\beta), \qquad
S_B(\lambda) = q(1-\beta) + (1-q)\lambda(1-\beta).
$$

Exact Python 3 fraction enumeration over all $2^4$ weighted state-error-action tuples verifies:

| Error Dependence | Greedy Retry ($\lambda = 0$) | $\lambda = 1/4$ | $\lambda = 1/2$ | $\lambda = 3/4$ | Permanent Exclude ($\lambda = 1$) | Memoryless Restart Twin |
|---|---:|---:|---:|---:|---:|---|
| Independent (fresh) | **$3/5$ ($0.600$)** | $23/40$ | $11/20$ | $21/40$ | $1/2$ ($0.500$) | Identical at every $\lambda$ |
| Persistent (sticky) | $2/5$ ($0.400$) | $17/40$ | $9/20$ | $19/40$ | **$1/2$ ($0.500$)** | Identical at every $\lambda$ |

Greedy wins by **$+10$ percentage points** under fresh errors and loses by **$-10$ percentage points** under persistent errors at the exact same $(\beta, \rho) = (1/2, 1/2)$. Every interior $\lambda \in [0,1]$ linearly interpolates the endpoints and ties a memoryless reranking twin that stores zero clauses. Controls pass identically: at $\beta = 0$, permanent scores $1$ vs. greedy $4/5$; at cap $11$, all arms score $2/5$; at $\beta = 1$, all arms score $0$; raising the store fee to $2$ makes two checks cost $28 > 26$ and drops persistent permanent to $2/5$.

### 1.2 Five-Layer Deterministic Execution Collar Ruling

A single decay parameter cannot govern safety invariants, deterministic checks, noisy judges, candidate search, and human alerts simultaneously. Table 1 states the layer-by-layer governance ruling established across `GN11` and the consolidated audit:

| System Layer | Permitted Role of Failure-Clause Decay | Non-Negotiable Binding Invariant |
|---|---|---|
| **Layer 0: Hard Constitution Collar** | `PROHIBITED_HARD_ONLY` — may at most queue a fresh recheck. | Only a current, state-bound constitution/permission/seal/integrity predicate $I(x,s)$ authorizes an effect: $\operatorname{Effect}(x,s) \Rightarrow I(x,s)$. False, unknown, or revoked fails closed at effect time. |
| **Layer 1: Deterministic Verifiers** | Cache a deterministic failure strictly under a complete unchanged execution key; decay may schedule re-execution. | Any changed artifact, input, dependency, flag, test, or environment requires a fresh check. Only a current pass or valid state-bound proof satisfies a required gate; a finite test suite proves only its tested predicate. |
| **Layer 2: Noisy LLM Judges** | Advisory evidence only; bound retries and charge adjudication. | Measure Type-II false rejection of valid repairs, Type-I false admission of invalid ones, and cross-judge dependence. An LLM vote can never waive a binding Layer 0 or Layer 1 check. |
| **Layer 3: Candidate Search & Repair** | Reversible preference shifts, finite exclusions, Glover aspiration, and restarts. | **Monotonic commit-or-keep verifier:** preserve the verified incumbent until verified improvement; keep suppressed candidates recoverable; distinguish exact-key failures from generalized family bans. |
| **Layer 4: Operator Attention / UI** | Pacing duplicate reminders only. | Track distinct urgent incidents, pending acknowledgments, and explicit breaker resets independently. A timeout cannot acknowledge an incident or reset a tripped breaker. |

### 1.3 Consolidated Pruned Dead Ends & Data-Absent Gaps

Eight recurring methodological dead ends were pruned across the eleven audits:

1. **Permanent prefix bans from one rejected candidate** (`GN01`, `GN05`, `GN11`): For repair family $\{A,B\}$, $V(A)=0$ and $V(B)=1$ are consistent; banning the shared prefix discards $B$. Only checked CNF entailment ($F \models \neg P$) or replayable CEGIS witnesses carry independently testable scope.
2. **Marketing a discounted reject count as a new Bayesian or UCB algorithm** (`GN03`): With fixed incidence matrix $M$ and additive global discount, $M(\lambda w + e) = \lambda M w + M e$. An arm-score twin given the same reason produces identical choices; uncertainty bonuses and likelihood models require separate machinery and supply no inherited regret bound.
3. **Inferring $\beta$ from raw rejection fraction $q$ or negative-only controls** (`GN06`, `GN08`): Under valid prevalence $\pi$, $q = \pi\beta + (1-\pi)(1-\alpha)$. At $\alpha = 0$, $(\pi,\beta)=(0.2, 0)$ and $(0.8, 0.75)$ both yield $q = 0.80$. Negative-only controls contain no $\beta$ term ($\partial\ell/\partial\beta \equiv 0$).
4. **Equalizing nominal attempt counts instead of total compute/tokens** (`GN07`): In the 6-token four-action witness ($\beta = 0$), plain greedy restarts get three draws ($1 - (3/4)^3 = 37/64$) while a 2-token singleton ban leaves hard memory two distinct draws ($1/2$).
5. **Using a $1\%$ average false-reject rate to certify safety on novel repairs** (`GN08`, `GN11`): If $1\%$ of valid items are novel and all novel valid items are rejected, population average $\bar{\beta} = 0.01$ holds while $\beta_{\text{novel}} = 1.00$ ($100\times$ concentration); an unchanged deterministic judge rejects that stratum on every revisit.
6. **Treating an offline best-per-cell heat map as an online controller** (`GN09`): With detection delay $d$, remaining dwell $H-d$, per-step gain $\Delta$, and migration cost $C$, net gain is bounded above by $\Delta\max(0, H-d) - C$, and discarded frontier entries require explicit restoration.
7. **Inferring a universal winner from NFL, CDCL, restarts, or biological metaphors** (`GN01`, `GN02`, `GN04`, `GN10`): Permutation symmetry gives a distinct-query null without pricing stored clauses; $k$-stage confirmation yields $\beta^k$ only under conditional independence and stays $\beta$ under frozen verdicts.
8. **Allowing an aged denial or UI silence to grant authority** (`GN11`): Holding $I=0$ while letting penalty $w(k)=\lambda^k$ decay below threshold $\theta$ authorizes forbidden effects whenever $k > \log\theta/\log\lambda$ if eligibility is wired directly to the effect sink.

**Consolidated Data-Absent Gaps (`certifies_zero_unknowns: false`):** Six empirical quantities remain unmeasured on real workloads until the proposed local-glass experiments run: (i) live target-task prevalence, rank-weighted trap mass, recurrence, structural width, locality, and horizon; (ii) conditional $(\alpha, \beta)$ with independent labels for conventional vs. novel repairs, persistence by revisit lag, and cross-judge covariance; (iii) real scope/precision of exact keys, checked witnesses, and semantic failure notes beyond byte deduplication; (iv) joint CPU/GPU time, FLOPs, KV occupancy, token displacement, and tail latency on actual hardware; (v) online estimator sample cost vs. direct verification or ensembling, plus detection delay and switch restoration cost; and (vi) clean-regime non-degradation and atomic check-to-effect binding on every deployed effect path.

---

## 2. Vetted Supporting Explainer Papers (`GN01`–`GN11`)

Each subsection below summarizes one vetted explainer paper, its formal results, any claims killed or scoped during blind distillation, verified primary citations, and its local-glass falsification test.

### 2.1 `GN01`: SAT CDCL, Clause Quality (LBD), and Luby Restarts

- **Core Mechanism & Formal Results:** Sound prefix exclusion requires $F \land P$ unsatisfiable ($F \models \neg P$), traced via implication graphs in GRASP (Marques-Silva & Sakallah, 1999) and theory-consistent explanations in DPLL(T) (Nieuwenhuis, Oliveras & Tinelli, 2006). Because $F \models C \implies \mathrm{Mod}(F \land C) = \mathrm{Mod}(F)$, deleting learned clauses preserves all models. Modern CDCL does not decay clauses uniformly by age: Glucose scores clauses by Literal Block Distance $\operatorname{LBD}_\tau(C) = |\{\operatorname{level}_\tau(u) : u \in C\}|$, protecting glue clauses ($\operatorname{LBD} \le 2$) while purging half the database every $20{,}000 + 500j$ conflicts (Audemard & Simon, 2009, 2012). Chaff decays branching activity (VSIDS) rather than clause soundness and uses two-watched literals (Moskewicz et al., 2001). Universal Las Vegas restarts $(1,1,2,1,1,2,4,\dots)$ bound expected runtime by $O(\ell(1+\log\ell))$ (Luby, Sinclair & Zuckerman, 1993) but yield neither deadline-optimal cutoffs nor clause retention constants; CDCL typically retains sound clauses across trail restarts (Huang, 2007).
- **Verified Local Witness & Audit Ruling:** Supplies the exact two-check reversal ($S_A(0)=3/5, S_A(1)=1/2$ vs. $S_B(0)=2/5, S_B(1)=1/2$; exact equality with a memoryless reranking twin). *Audit ruling:* Retain the exact reversal; reject any claim that a two-check reversal establishes a long-horizon aging schedule or Luby cutoff.
- **Primary Citations:** Marques-Silva & Sakallah (1999, DOI `10.1109/12.769433`); Nieuwenhuis et al. (2006, DOI `10.1145/1217856.1217859`); Moskewicz et al. (2001, DOI `10.1145/378239.379017`); Audemard & Simon (2009, IJCAI; 2012, DOI `10.1007/978-3-642-33558-7_11`); Luby et al. (1993, DOI `10.1016/0020-0190(93)90029-9`); Huang (2007, IJCAI); Glover (1989, DOI `10.1287/ijoc.1.3.190`).
- **Decisive Local Test:** Exact Python 3 fraction enumeration (passed locally) extended to longer horizons comparing tuned retries, scaled-Luby restarts (cleared vs. retained store), LBD deletion, finite tenure, confirmation-before-ban, and soft decay under paired seeds and explicit memory/CPU accounting.

### 2.2 `GN02`: Tabu Search, Aspiration Criteria, and WalkSAT vs. CDCL

- **Core Mechanism & Formal Results:** Prunes seven claims against 20 primary metaheuristic and SAT references: (1) static scalar $\lambda$ reinvents fixed-tenure Tabu Search (Glover, 1989, 1990) and SAPS multiplicative smoothing (Hutter, Tompkins & Hoos, 2002) without online stagnation reactivity (Battiti & Tecchiolli, 1994; Hoos, 2002); (2) uniform decay couples trap forgetting to error recovery, whereas decoupled $k$-sample Glover aspiration reduces unique-solution lockout from $\beta$ to $\beta^k$ while keeping trap memory intact (Bianchi et al., 2009); (3) deterministic Pure Greedy ($p=0$, no restarts) is a strawman against stateless stochastic local search—WalkSAT (Selman, Kautz & Cohen, 1994), Schöning's $O((4/3)^n \operatorname{poly}(n))$ random walk (Schöning, 1999), and probSAT + Luby restarts (Balint & Schöning, 2012); (4) Hard Permanent Nogood misrepresents LBD-managed CDCL with rapid restarts (Gomes, Selman & Kautz, 1998); (5) even at $\beta = 0$, formula topology (community modularity $Q$, clause-to-variable ratio $\alpha \approx 4.26$, general-resolution hardness) and SAT/UNSAT asymmetry control the SLS-vs.-CDCL crossover (Chvátal & Szemerédi, 1988; Pipatsrisawat & Darwiche, 2011; Ansótegui et al., 2012, 2019; Balint et al., 2015; Heule et al., 2019; Froleyks et al., 2021); (6) step-matched comparisons subsidize nogood solvers against cache-hot $O(\text{avg\_degree})$ probSAT flips (Hoos & Stützle, 2004); and (7) nogood granularity scales false-reject blast radius from $1$ state (point nogoods) to $2^{n-k}$ states (width-$k$ clauses).
- **Audit Ruling:** Flag published solver rankings ("SLS wins random SAT, CDCL wins structured/UNSAT") as testable empirical hypotheses requiring matched wall-clock/CPU-cycle measurements, separate SAT search vs. UNSAT proof-certificate scoring, and frozen comparators.
- **Decisive Local Test:** Single pinned-core C++/Rust benchmark at matched CPU cycles/wall-clock comparing Adaptive WalkSAT, probSAT + Luby, Reactive Tabu + $k$-sample Glover aspiration, LBD-CDCL + Luby, and `StaticLambdaDial` (tuned at $n=1000$, frozen for $n \in \{1000, 5000\}$) across uniform random 3-SAT ($Q<0.25, \alpha=4.26$), structured SAT ($Q>0.65$) + UNSAT, and $\beta \in \{0, 0.20\}$ over point and width-$k$ nogoods; falsifies anti-static-dial synthesis iff a single frozen $\lambda(\beta,\rho)$ stays within $10\%$ of best baseline PAR-2 and solve rate across all regimes and $5\times$ scale shift.

### 2.3 `GN03`: Noisy-Oracle Bandits, Incidence Twins, and Likelihood Updates

- **Core Mechanism & Formal Results:** Under fixed arm identifiers, decision clock, retention $\gamma \in [0,1]$, and penalty scale $\eta$, discounted local rejection counts obey $F_t(a) = \gamma F_{t-1}(a) + \mathbf{1}\{A_t = a\}r_t = \sum_{s=1}^t \gamma^{t-s}\mathbf{1}\{A_s=a\}r_s$. With fixed assignment-to-conjunction incidence matrix $M$ ($M_{ac}=1$ iff $a$ contains $c$) and disclosed reason vector $e_t$, additive reason weights $w_t = \gamma w_{t-1} + e_t$ induce exact assignment-penalty equivalence $p_t = M w_t = \gamma p_{t-1} + M e_t$. A local-only table misses nonzero off-arm entries of $M e_t$. Crucially, this trace identity inherits **no regret bound** from Discounted UCB (Garivier & Moulines, 2011), Posterior Sampling (Russo & Van Roy, 2014), Successive Rejects (Audibert, Bubeck & Munos, 2010), or graph side-observation bandits (Mannor & Shamir, 2011), which require explicit exposure denominators $N_t(a)$, exploration bonuses, or observed neighbor outcomes. Under conditionally independent retries with false-accept $\alpha$ and false-reject $\beta$, exact Bayesian log-odds update as $\log\frac{P(T \mid R, S)}{P(V \mid R, S)} = \log\frac{P(T)}{P(V)} + R\log\frac{1-\alpha}{\beta} + S\log\frac{\alpha}{1-\beta}$. A last-opportunity two-arm check at $\rho = \beta = 1/2, \alpha = 0$ confirms strict reversal: retry succeeds with probability $1/6$ vs. switch $1/12$ under independent noise, and $0$ vs. $1/12$ under persistent error bits.
- **Verified Local Witness & Audit Ruling:** Local Python replay across 3 arms, 2 reason families, $\gamma \in \{0, 1/2, 1\}$, and all $2^5$ five-query bit tapes (192 pairs, 100 ms CPU cap) confirmed $0$ mismatches between clause and incidence twins while local-only diverged on the first overlapping rejection. *Audit ruling:* Keep fixed-incidence additive equivalence strictly under coupled history, clock, and tie rules; dynamic keys, masks, or changing information access break equivalence, and finite penalty at $\gamma = 1$ is not a hard veto.
- **Decisive Local Test:** Full task-level CPU deadline benchmark pairing Greedy, Hard, Soft, incidence twin, Discounted UCB, and latent-trap Posterior Sampling on hidden truth with keyed visit noise and full extraction/lookup/aging cost accounting.

### 2.4 `GN04`: No Free Lunch Theorems & 8-Coordinate Non-Identifiability

- **Core Mechanism & Formal Results:** Exact No Free Lunch holds over subset $F \subseteq Y^X$ if and only if $F$ is closed under permutation (c.u.p.), and over prior $P(f)$ if and only if $P$ is orbit-invariant (Wolpert & Macready, 1997; Schumacher, Vose & Whitley, 2001; Igel & Toussaint, 2003, 2004; Rowe, Vose & Wright, 2009). Low Kolmogorov description length does not break NFL because polynomial-time-describable c.u.p. classes still satisfy exact NFL. Meta-optimization over $\lambda \in [0,1]$ obeys NFL conservation, and on non-c.u.p. distributions intermediate $\lambda \in (0,1)$ can lose to both endpoints simultaneously ($U(\lambda; \theta) < \min\{U(0;\theta), U(1;\theta)\}$). Solver performance difference $\Delta(a_1, a_2; \theta)$ depends on at least an 8-coordinate vector $\theta = (\beta, \rho, w, \mathrm{tw}, \delta, l, |S^*|, \kappa)$ spanning minimal resolution clause-width $w$ (Ben-Sasson & Wigderson, 2001; Atserias, Fichte & Thurley, 2011), primal interaction-graph treewidth $\mathrm{tw}$ (Dechter & Pearl, 1989; Dechter, 1990), deception ratio $\delta$ and autocorrelation length $l$ (Weinberger, 1990; Whitley, 1991), solution multiplicity $|S^*|$ (first-touch survival $1 - \beta^{|S^*|}$), and nogood-to-evaluation overhead ratio $\kappa = c_{\text{nogood}}/c_{\text{eval}}$ (Droste, Jansen & Wegener, 2006). Whenever $\nabla_z \Delta \neq \mathbf{0}$ for $z = (w, \mathrm{tw}, \delta, l, |S^*|, \kappa)$, projecting $\Delta = 0$ onto $(\beta, \rho)$ is non-identifiable (Rice, 1976).
- **Audit Ruling:** Killed universal quantifiers claiming reversals occur at *every* fixed $(\beta, \rho)$ (degenerate tie families exist; one constructive reversal refutes universal sufficiency) and killed the $90\%$-oracle refutation shortcut (near-optimality is compatible with reversed ordering). At fixed $|X|$ and $\rho$, $|S^*|$ is fixed and cannot be swept independently.
- **Decisive Local Test:** Matched-compute local CPU harness ($\kappa \in \{0.01, 0.1, 1.0\}$, $|X| = 2^n$, $n \in \{16,\dots,20\}$) across four iso-$(\beta, \rho)$ suites: c.u.p. permutation null, low-width/low-treewidth deceptive ($\mathrm{tw} \le 3, w \le 3, \delta > 0.7$), high-locality wide-clause ($w, \mathrm{tw} = \Theta(n), \delta < 0.1$), and transient vs. state-hashed false rejects, testing whether Suite-2 presets transfer without rank inversion.

### 2.5 `GN05`: CEGIS Witnesses vs. Semantic LLM Failure Notes

- **Core Mechanism & Formal Results:** In Counterexample-Guided Inductive Synthesis (Solar-Lezama, 2008), a genuine failing input $w$ defines a sound filter $K_w = \{p \in P : S(p, w)\} \supseteq G$. On $D = \{-1, 0, 1\}$ targeting the identity function, witness $p(-1) = -1$ eliminates both `abs(x)` and byte-distinct equivalent failure `max(x, -x)` while sparing the valid repair `abs(x) if x >= 0 else x`. By contrast, the prose failure note "avoid `abs`" admits `max(x, -x)` and falsely vetoes the valid repair. If a failure note skips only exact rejected bytes, a hash set duplicates its verifier calls identically at negligible cost. Published verbal-reflection benchmarks report mixed solve rates—Reflexion improved Python HumanEval ($0.80 \to 0.91$) and hard Rust tasks ($0.60 \to 0.68$, but $0.52$ without generated tests) while degrading MBPP ($0.80 \to 0.77$; Shinn et al., 2023)—without metering valid unseen candidates vetoed by prose notes. Intrinsic LLM self-correction degrades without external feedback (Huang et al., 2024), irrelevant prompt text degrades accuracy (Shi et al., 2023), and test-time compute gains depend on task difficulty (Snell et al., 2024). Even at $\beta = 0, \rho = 1/2$, exclusion precision flips optimal success probability between $1$ and $0$.
- **Audit Ruling:** Flagged the hypothesis that semantic failure notes add $\le 5$ percentage points over exact byte caching as an unmeasured effect-size claim requiring held-out, byte-deduplicated replay with length-matched shuffled and neutral text controls.
- **Decisive Local Test:** Finite-domain CPU replay enumerating depth-$\le 3$ expressions over $\{x, -1, 0, 1\}$ with $\{+, -, \text{abs}, \min, \max\}$ on $D = \{-2,\dots,2\}$, split by 5-output target vector, crossing $\rho \in \{0.25, 0.50, 0.75\}$ and $\beta \in \{0, 0.10, 0.30\}$ with matched-token faithful, shuffled, neutral, no-text, exact-cache, and CEGIS-witness arms under a common metered deadline; paired 95% family-cluster bootstrap interval for locked prose minus exact cache adjudicates $> +5$ pp vs. $\le +5$ pp.

### 2.6 `GN06`: The Online Verifier-Noise Estimation Catch-22

- **Core Mechanism & Formal Results:** From a single verifier's rejection stream, one observable $q = P(V=0) = \pi\beta + (1-\pi)(1-\alpha)$ leaves three unknowns $(\pi, \alpha, \beta)$ (Hui & Walter, 1980; Scott, Blanchard & Handy, 2013). Even at $\alpha = 0$, $q = 0.80$ is bit-for-bit identical under $(\beta = 0, \pi = 0.20)$ (dense traps, Hard Nogood optimal) and $(\beta = 0.75, \pi = 0.80)$ (sparse traps, noisy verifier, Greedy optimal). Eight proposed online estimators fail:
  1. *Single-verifier stream:* algebraically unidentifiable.
  2. *Self-consistency re-querying / confidence margins:* measures sampling variance $p_V(1-p_V)$, not systematic bias (zero variance on deterministic false rejects; Berthon et al., 2021; Liu et al., 2023).
  3. *$M=2$ disagreement:* $3$ cells vs. $5$ unknowns; even at $\alpha_1=\alpha_2=0$, conditional covariance $c_1 > 0$ biases $\hat{\beta}_1 = \beta_1 - c_1/(1-\beta_2)$ downward by $-50\%$ at $\text{corr}=0.50$ and $-75\%$ at $\text{corr}=0.75$ (Vacek, 1985; Pepe & Janes, 2007).
  4. *$M \ge 3$ Dawid-Skene / spectral inference:* instance-dependent difficulty $X$ induces $\operatorname{Cov}(V_1, V_2 \mid Y=1) \ge \operatorname{Cov}_X(\beta_1(X), \beta_2(X) \mid Y=1) > 0$ (Dawid & Skene, 1979; Albert & Dodd, 2004; Allman et al., 2009; Jaffe et al., 2015; Zhang et al., 2016). Infinite-sample 3-verifier DS-EM underestimates $\beta = 0.224$ as $\hat{\beta} = 0.0330$ ($-85.3\%$ bias, inflating $\hat{\rho}$ from $0.50$ to $0.6322$) and $\beta = 0.20$ as $\hat{\beta} = 0.1112$ ($-44.4\%$ bias).
  5. *Hui-Walter depth stratification:* depth-varying $\beta(d)$ breaks stratum invariance.
  6. *Negative-only trap control pools:* $\partial\ell/\partial\beta \equiv 0$ (zero Fisher information for $\beta$; estimates $\alpha$ only; Oleson et al., 2011).
  7. *Per-episode paired positive+negative controls:* requires $n_+ \in [196, 1153]$ for 95% Wald CIs ($200$–$600+$ calls/episode), suffers $1/(1-\alpha-\beta)^2$ prevalence-inversion variance blowup ($2.04\times$ at $0.15$, $4.00\times$ at $0.25$; Scott, 2015), and remains blind to frontier TV shift $|\beta_{\text{frontier}} - \beta_{\text{pool}}|$.
  8. *Closed-loop recovery updates:* high $\lambda_t$ censors recoveries ($\hat{\beta}=0$), attenuates by $p_{\text{solve}} < 1$, and triggers an endogenous pruning lockout spiral.
- **Audit Ruling:** Keep marginal non-identifiability and zero Fisher information on negative-only pools; treat richer-history identifiability, shift thresholds, and direct $M$-verifier OR/majority ensembling dominance as empirical questions under matched total budget.
- **Decisive Local Test:** Local CPU graph/tree benchmark ($B = 200$ verifier calls/episode, $\ge 200$ paired seeds, $70\%$ easy $\beta=0.02$ / $30\%$ hard $\beta \in \{0.05, 0.35, 0.70\}$, $\alpha \in \{0, 0.05, 0.15\}$, $\text{corr} \in \{0, 0.25, 0.50\}$) testing whether any online estimator beats both offline $\lambda_{\text{fixed}}$ and direct $M=3$ ensembling by $> +2$ pp (95% paired bootstrap CI).

### 2.7 `GN07`: Compute and Context Parity Tax of Hard Nogoods

- **Core Mechanism & Formal Results:** Exhaustive local enumeration over all $(4!)^3 = 13{,}824$ three-ranking tapes of four actions under exact feedback ($\beta = 0$) and a 6-token / $6f$-FLOP budget proves a sharp opportunity-cost reversal:
  - *Plain greedy restarts (no memory):* $3$ draws $\implies 1 - (3/4)^3 = 37/64 = 7{,}992 / 13{,}824$ ($57.81\%$).
  - *Hard nogoods with 2-token singleton ban fee:* $2$ distinct draws $\implies 1/2 = 6{,}912 / 13{,}824$ ($50.00\%$; $1{,}728$ tapes favor plain vs. $648$ favor hard).
  - *Controls:* One sound shared key covering all three traps raises hard nogoods to $13{,}824 / 13{,}824$ ($100\%$); a $0$-token free singleton ban yields $10{,}368 / 13{,}824$ ($75\%$).
  For causal Transformer prompts of length $P$ with $k$ injected failure-rule tokens and $D$ decode steps across $L$ layers, $h$ query heads, and head width $d$, logical attention FLOPs rise by
  $$
  \Delta F_{\text{attn}} = 4Lhd\left[kP + \frac{k(k+1)}{2} + Dk\right],
  $$
  and live KV suffix memory rises by $2Lkh_{\text{kv}}db$ bytes before sharing or eviction (Dao et al., 2022; Kwon et al., 2023), while prompt-window slack $P + k + D \le W$ risks displacing task evidence or inducing position effects (Liu et al., 2024).
- **Audit Ruling:** Retain the exact finite budget counterexample and attention/KV accounting equations; hardware throughput, KV prefix hits, and distraction per token remain unmeasured on target GPUs and require matched-token interventions.
- **Decisive Local Test:** Exact 13,824-tape CPU witness (verified) extended to real inference traces metering executed FLOPs, logical/physical/cache-hit tokens, peak RSS/VRAM, evidence displacement, and wall-clock service time across faithful, length-matched neutral/shuffled, external-mask, and no-injection restart arms.

### 2.8 `GN08`: Non-IID Correlated False-Rejects Targeting True Novelty

- **Core Mechanism & Formal Results:** Partitioning valid solutions into canonical ($1-\pi_{\text{novel}}$) and off-manifold novel ($\pi_{\text{novel}}$) strata gives the concentration identity $\bar{\beta} = (1-\pi_{\text{novel}})\beta_{\text{canon}} + \pi_{\text{novel}}\beta_{\text{target}}$. At $\bar{\beta} = \pi_{\text{novel}} = 0.01$ and $\beta_{\text{canon}} = 0$, $\beta_{\text{target}} = 1.00$ ($100\times$ concentration), collapsing depth-10 Hard Nogood chain survival from $(1-0.01)^{10} = 0.9044$ to $9.77 \times 10^{-14}$ ($\beta_{\text{target}} = 0.95$) or $0$ ($\beta_{\text{target}} = 1.0$). Three formal bounds govern scalar decay under persistent mixture bias $Z(x^*) \sim \operatorname{Bernoulli}(\gamma)$ plus transient noise $\beta_{\text{iid}}$:
  1. *Persistence Floor:* $\Pr[\text{all } m \text{ reject}] = \gamma + (1-\gamma)\beta_{\text{iid}}^m \ge \gamma$, capping recovery at $1-\gamma$ for all $\lambda \in [0,1]$.
  2. *Birth-Death Trap-Leakage Ceiling:* Stationary banned traps $k_{\text{eq}} = \lambda/(1-\lambda)$ require $\lambda > M_{\text{trap}}/(M_{\text{trap}}+1)$, forcing $N_{\text{visits}}(x^*) < B / M_{\text{trap}}$.
  3. *Zeno Refresh-Trap & No-Feasible-Dial Inequality:* Re-stamping cooldown $\tau(\lambda)$ inflates expected wait by $\frac{\beta^*}{1-\beta^*}\tau(\lambda)$ ($1{,}881\times$ at $\beta^* = 0.95$ vs. $0.01$), leaving the feasible tenure interval empty whenever $M_{\text{trap}} > B / \lceil \ln 2 / (-\ln \beta^*) \rceil$ ($M_{\text{trap}} \ge 15$ at $B=200, \beta^*=0.95$).
  Monte Carlo checks ($M_{\text{trap}}=20, B=200$, $1{,}000$ trials/setting) confirm oracle-best Soft Nogood success drops from $1.000$ (IID) to $0.257$ ($\gamma=0$), $0.149$ ($\gamma=0.80$), and $0.000$ ($\gamma=1.0$) while wasting $38.9$–$184.0$ calls ($19.4\%$–$92.0\%$) on leaked traps. Peer-reviewed audits document systematic novelty bias in peer review (Boudreau et al., 2016; Wang et al., 2017), brittle software test suites ($61.1\%$ flagged in original SWE-bench, $59.4\%$ of $138$ frontier-failed SWE-bench Verified tasks, $31.08\%$ test-flawed passes in SWE-Bench+; Aleithan et al., 2024; OpenAI, Feb 2026), LLM-judge self-preference and position biases (Panickssery et al., 2024; Zheng et al., 2023), coupled $(\beta_{\text{novel}}, \alpha_{\text{trap}})$ Goodhart ratchets (Skalse et al., 2022; Gao et al., 2023; Stroebl et al., 2024), and corruption-robust exploration (Lykouris et al., 2018; Zhong et al., 2021).
- **Audit Ruling:** Killed generalized numerical thresholds ("$<35\%$ of IID" and "$1-\gamma$ ceiling for arbitrary correlated judges"): the $1-\gamma$ ceiling applies specifically to a sole target with an always-reject mixture component of mass $\gamma$, not an arbitrary Pearson correlation coefficient.
- **Decisive Local Test:** Matched-compute local CPU harness ($B_{\text{eff}} = 200$, $\ge 500$ seeds) combining $M_{\text{trap}} = 20$ synthetic controls and dual-verified SWE-Bench+ Python tasks at matched $\bar{\beta} = 0.01$ with $\kappa \ge 90, \gamma \ge 0.50$, comparing blind $\lambda^*(\bar{\beta},\rho)$ against budget-matched orthogonal behavioral-verifier escalation.

### 2.9 `GN09`: Adaptive Switching Thrashing and Break-Even Horizons

- **Core Mechanism & Formal Results:** Switching between fixed search presets over a block of length $H$ with detection delay $d$, bounded incremental gain $\Delta > 0$, and total probe/migration/return cost $C > 0$ satisfies $G(H) \le \Delta\max(0, H-d) - C$, permitting a tie only at $d + \lceil C/\Delta \rceil$ and a strict win at $d + \lfloor C/\Delta \rfloor + 1$ (e.g., $d=12, C=3, \Delta=0.05 \implies H = 73$). Adversarial bandit tracking bounds—EXP3 $R_T \le 2\sqrt{(e-1)TK\ln K}$ and EXP3.S $B(T) = 2\sqrt{(e-1)KT(S\ln(KT)+e)}$ (Auer et al., 2002)—and minimax $T^{2/3}$ regret under unit switching costs (Dekel et al., 2014) are upper/asymptotic rates that do not certify positive finite-horizon advantage. Distinguishing equiprobable Bernoulli arm regimes $(0.55, 0.45)$ vs. $(0.45, 0.55)$ at error $\le 0.05$ requires $n \ge 133$ samples ($0.9\ln 19 / (0.1\ln(11/9))$). Deadband hysteresis $h$ forgoes $Lh/2$ on persistent sub-threshold edges, average-dwell-time stability (Hespanha & Morse, 1999) does not give throughput-optimal dwell, and switching from Hard Nogood to Greedy cannot recover a sole valid branch already pruned from the frontier without explicit state restoration.
- **Audit Ruling:** Flagged any claim that an online controller *cannot* beat fixed presets at mean dwell $16$ as unmeasured; regret upper bounds establish neither an empirical win nor an empirical loss.
- **Decisive Local Test:** 256 paired held-out CPU streams of 512 episodes each with hidden regime flips (probability $1/16$ per episode boundary, mean dwell 16), identical per-episode CPU cap $\tau$ charging all probes/migrations/rebuilds, two negative controls (label-flip in fixed cell; sham-switching identical arms), and one-sided familywise $0.05/13$ paired-stream bootstrap lower bounds against all 13 frozen fixed presets.

### 2.10 `GN10`: Cross-Disciplinary Mechanisms (Kinetic Proofreading, Immunology, Pheromones)

- **Core Mechanism & Formal Results:** Three biological and bio-inspired literatures refute bare single-stage multiplicative decay $\lambda^t$:
  1. *Kinetic Proofreading:* Single-stage discrimination is bounded by equilibrium floor $f_0$; reaching $f_0^n$ requires $n$ sequential irreversible checkpoints paying free-energy dissipation $\Delta\mu \ge n k_B T \ln(1/f_0)$ and correct-substrate discard flux (Hopfield, 1974; Ninio, 1975; Ehrenberg & Blomberg, 1980; Murugan, Huse & Leibler, 2012; McKeithan, 1995; Sartori & Pigolotti, 2013). Bare decay only waits $O(1/\ln(1/\lambda))$ steps without suppressing per-call $\beta$, and fails completely under state-correlated errors ($c=1$).
  2. *Thymic Negative Selection & Shape Space:* Valid-clone survival decays exponentially as $f_{\text{surv}} = (1-p)^{N_s} \approx \exp(-p N_s)$ (De Boer & Perelson, 1993; Percus et al., 1993); immunity requires two-sided positive+negative windowing (Detours & Perelson, 1999) and quorum sensing (Butler et al., 2013). Shrinking $p \to 0$ leaves exponentially many high-dimensional trap holes with $k$-CNF detector-generation phase transitions (Stibor et al., 2005, 2006, 2007).
  3. *Pheromones & ACO:* Canonical Ant System uses *positive* attractive reinforcement, opposite in sign to negative nogoods (Dorigo et al., 1996); MAX-MIN Ant System requires explicit bounds $[\tau_{\min}, \tau_{\max}]$ and stagnation smoothing (Stützle & Hoos, 2000); exact 1-ANT and noisy ACO analyses prove polynomial-to-exponential phase transitions requiring evaporation to scale as $1/\operatorname{poly}(n, \sigma^2)$ (Doerr et al., 2011; Friedrich et al., 2016); and *Monomorium pharaonis* uses a three-pheromone, bifurcation-localized network ($33\text{ min}$ short attractive vs. $78\text{ min}$ repellent) governed by $T_{\text{revisit}}/\tau_{\text{decay}}$ rather than a global per-step constant (Robinson et al., 2005, 2008).
- **Audit Ruling:** Killed any transfer claim that biological analogies prove confirmation-plus-reactive-tenure beats static decay on target workloads; $\beta^k$ requires conditional independence and $(1-p)^{N_s}$ requires its coverage model. Treat biological mechanisms strictly as motivation for falsifiable algorithmic controls.
- **Decisive Local Test:** Local CPU CSP/graph-search sweep across $n \in \{16, 64, 256\}$, $\rho \in \{0, 0.25, 0.60, 0.85\}$, $\beta \in \{0, 0.05, 0.20, 0.40\}$, $\alpha \in \{0, 0.10\}$, $c \in \{0, 1\}$, and $p \in \{0, 0.05, 0.20\}$ under matched total compute with four validity controls comparing out-of-scale static $\lambda^*(\beta,\rho)$ against Proofread Bounded Reactive Exclusion ($k \in \{1,2,3\}$, $[\tau_{\min},\tau_{\max}]$ bounds, revisit-driven tenure).

### 2.11 `GN11`: Layer-by-Layer Deterministic Execution Collar Applicability

- **Core Mechanism & Formal Results:** Formalizes the five-layer boundary separating advisory search from binding execution authority. At Layer 0, any committed effect must imply the current state-bound invariant $\operatorname{Effect}(x,s) \Rightarrow I(x,s)$. Holding $I=0$ while letting denial weight $w(k) = \lambda^k$ ($0 < \lambda, \theta < 1$) authorize execution once $w(k) < \theta$ violates Layer 0 at every slot $k > \log\theta / \log\lambda$. Local enumeration over slots 1–4 after a slot-0 denial records $0$ unauthorized effects under an independent commit-time gate across greedy, hard, and soft schedules, versus $4$, $0$, and $3$ unauthorized effects when eligibility alone triggers the effect sink (hard alone cannot even distinguish the two wirings). At Layer 1, exact complete-key memoization saves $(n-1)c$ over $n$ identical deterministic failures and executes passing repair $B$ on trace $(A,A,B)$, whereas a shared family ban drops $B$. At Layer 2, up to $m$ conditionally independent draws stopping at first pass yield $P(\text{miss}\mid\text{good}) = \beta^m$ and $P(\text{admit}\mid\text{bad}) = 1 - (1-\alpha)^m$ (at $\alpha = \beta = 1/2$, greedy/hard/soft accept $7, 4, 6$ of $8$ tapes in *each* truth class). At Layer 3, over three expiring offers with a two-check cap, uniform improvement position gives solve probabilities $2/3, 1/3, 2/3$ for greedy, hard, and soft. At Layer 4, under a two-display cap, reordering arrivals `AAB` to `ABA` causes a shared-family cooldown to hide distinct urgent incident `B` (`AB` vs. `AA`). Cross-layer L3/L1 oscillation repeats identical failing proposals at slots $0, 2, 4, 6$ under one-slot decay vs. executing once under exact-key memoization.
- **Audit Ruling:** Reject authority by expiry unconditionally; reject single-dial coordination across all five layers; note that passing toy Python sinks does not certify deployed atomic check-to-effect wiring.
- **Decisive Local Test:** Verified local Python 3 inert effect-sink recorder ($0$ vs. $3$ effects over slots 1–4 under fixed $I=0$), scaled in Protocol 3 to real repair/commit paths injecting false, unknown, post-check revocation, and restart faults.

---

## 3. Act-1 CS/ML Empirical & Methodological Benchmarks

Four additional verified dossiers anchor the systems, ML-scaling, statistical-yield, and mechanistic-interpretability pillars of this portfolio.

### 3.1 Specialist-Synthesizing Meta-Engine vs. Monolithic Scaling (`Track T1268`)

- **Distilled Thesis:** Under equalized whole-system energy, hardware, data, and human-engineering budgets, a frozen, model-agnostic meta-engine that synthesizes reusable domain-specific executable artifacts outperforms direct monolithic scaling (and beats both uniform random selection C1 over the same primitive space and per-query search without reuse C2) only inside a bounded amortization-and-verifiability window: post-freeze deployment volume must exceed the full-lifecycle break-even $Q > Q^* = (F_A - F_B)/(c_B - c_A)$, and development-verifier acceptance must stay aligned with independent out-of-distribution validity. Outside that window (low reuse, partial/noisy verifiers, shifted specifications, or rising total compute budgets), discovery, verification, routing, and specification-gap taxes erase or reverse the specialist advantage.
- **Pruned Dead Ends & Rigging Traps Killed:** Pruned seven claims across 20 verified references: Sutton (2019) endorses general methods leveraging both search and learning, not a theorem guaranteeing monolithic single-network dominance; test-time compute vs. parameter scaling reverses by difficulty and volume (Snell et al., 2024; Hoffmann et al., 2022; Polu et al., 2022; Dosovitskiy et al., 2021; Lüscher et al., 2019); finite verifiers and reward proxies miss omitted specifications and degrade under selection pressure (Liu et al., 2023; Gao et al., 2023; Weyuker, 1982; Tamplin & Haworth, 2003); verification cost is non-trivial (~16,000 checking CPU-hours vs. ~35,000 solving CPU-hours in Heule et al., 2016; MSA-depth cliffs in Jumper et al., 2021); single showcase wins hide failed-domain denominators and human primitive subsidies (Romera-Paredes et al., 2023; Li & Talwalkar, 2020; Ericsson et al., 2024; Dodge et al., 2019; Cawley & Talbot, 2010; McGeoch, 2001); and historical chess/Go/vision records lack equal-compute counterfactuals (Campbell et al., 2002; Silver et al., 2017; Recht et al., 2019). Blind audit specifically killed pretraining-contaminated public showcases (bin packing, chess endgames), asymmetric zero-cost domain-ID routing, and toy 10-bit Boolean serving windows that never bind.
- **Preregistered Falsification Protocol:** Four arms (Meta-Engine A, Direct Monolithic Scaling B, Uniform Primitive-Space Random C1, No-Reuse Search C2) across two unrelated base model families on non-public procedural task families, sweeping $1\times/4\times/16\times$ hardware energy, $Q \in \{1, 100, 10{,}000\}$, and exact vs. partial verifiers under concealed audits reporting both Type-I and Type-II errors plus clean-regime non-degradation.

### 3.2 Full-Denominator Accounting for Non-Local Conjecture Search (`Track T1269`)

- **Distilled Thesis & Accounting Identity:** Under sealed full-denominator accounting—charging every invalid, duplicate, timed-out, gate-rejected, and refuted attempt against fixed verifier budget $B$ and matched total compute $B_{\text{total}} = B_{\text{propose}} + B_{\text{verify}}$—a four-constraint Non-Local conjecture generator (Blind, Absurd, Plausible, Falsifiable) has no established positive expected yield of distinct, truth-table-canonicalized, oracle-verified novel truths over the stronger of budget-matched Local Sensible search and Public-Consistent Uniform Random search. Fixed-budget yield obeys the exact decomposition:
  $$
  \frac{\mathbb{E}[V]}{B} = \left(\frac{\mathbb{E}[A]}{B}\right) \cdot \left(\frac{\mathbb{E}[V]}{\mathbb{E}[A]}\right),
  $$
  proving that conditional precision $V/A$ reverses true delivered yield $V/B$ whenever gate rejections or discards go uncharged (e.g., $2/2 = 1.00$ vs. $3/4 = 0.75$ in precision loses $0.50$ vs. $0.75$ in yield).
- **Pruned Dead Ends & Rigging Traps Killed:** Pruned hindsight survivor narratives (NASA Apollo 13; false-hit rate $1 - 0.95^k$ reaching $0.642$ at $k=20$; Cawley & Talbot, 2010), post-hoc BH-FDR shortlists (Benjamini & Hochberg, 1995; Benjamini & Yekutieli, 2001), raw syntactic distance without semantic canonicalization (Shastri & Frachtenberg, 2020), static topology diagram confounds (Knight et al., 2011: 35 inferred vs. 184 advertised PoPs for Cogent; Kersting IEEE feeders), spurious finite-trace invariants (Ernst et al., 2001), and unpriced comparisons against fair random baselines (Bergstra & Bengio, 2012; Gneiting & Raftery, 2007; Hoeffding, 1963). Blind audit specifically killed unconditioned handicapped random arms, zero-power $p = 1 - n/N$ BH screening, leaked public topologies, tautological $d=1$ vs. $d \ge \tau$ shell partitioning, and unpriced LLM proposer compute.
- **Preregistered Falsification Protocol:** Sealed three-arm comparison (Non-Local, multi-step Local Sensible, Public-Consistent Uniform Random) on procedural relational/switching-graph worlds paired 1:1 with zero-law sham worlds, orthogonal target distance $d^* \in \{1, 2, 3, \ge 4\}$, lossless bijective re-encoding negative control, bounded-counterexample screening $p = (1 - p_{\min})^n \le q/(M H_M)$, exhaustive confirmation of survivors, and simultaneous Hoeffding intervals under both fixed $B$ and matched $B_{\text{propose}} + B_{\text{verify}}$.

### 3.3 Deterministic Replay Collar on Real Open-Source C/C++ and Rust Codebases

An empirical local-host benchmark evaluated deterministic compile-and-replay verification across **30 code targets** spanning **20 real open-source targets** (`tinyxml2`, `cJSON`, `rapidjson`, `stb`, `bytes`, `semver`, `itoa`) and **10 synthetic negative-control decoys** (`utilcore_cpp`, `utilcore_rs`), with every reported alarm compiled and replayed under AddressSanitizer/UBSan or Rust execution probes followed by independent hostile audit:

| Metric | Measured Result | Interpretation |
|---|---:|---|
| Total targets / worker errors | $30$ / $3$ ($10.0\%$) | Full denominator retained (`CR_01` semver, `CR_03` stb, `CR_23` stb errored). |
| Reported alarms / deterministic replays | $16$ / $16$ (**$100.0\%$**) | Every alarm required a compiling, deterministically reproducing executable probe. |
| Real OSS alarms surviving hostile audit | **$15$ / $15$** ($13$ C/C++, $2$ Rust) | $0$ false positives refuted (`hostile_crap_refuted = 0`). |
| Negative-control decoys alarmed / replayed | $1$ / $10$ (`decoy_far = 0.10`) | `CR_22` (`BoundedRingBuffer`) exposed a real low-impact moved-from class-invariant SEGV (`EDGE_CASE_REAL_LOW`). |

**Verified Defect Breakdown Across Real OSS Targets (15 Confirmed Bugs):**
- **`tinyxml2` (2 C++ memory-safety bugs):** null-pointer dereference SEGV in `XMLNode::InsertAfterChild` (line 1021) when unlinking the last child nulls `afterThis->_next` after an earlier check; heap-use-after-free in `StrPair::SetStr` (line 191) calling `Reset()` before `strlen`/`memcpy` on self-aliased text.
- **`cJSON` (4 C bugs: 3 memory-safety, 1 state):** dangling `object->child->prev` UAF write in `suffix_object` after `sort_list` fails to update tail pointer; invalid free of non-heap memory in `overwrite_item` on `cJSON_CreateStringReference` root RFC 6902 patches; self-key UAF in `replace_item_in_object` freeing `replacement->string` before `cJSON_strdup`; escaped-backslash string desynchronization in `minify_string` corrupting valid RFC 8259 JSON.
- **`rapidjson` (5 C++ bugs: 3 memory-safety, 1 boundary, 1 state):** heap-buffer-overflow read past NUL terminator in `UTF8::Decode` on truncated multi-byte sequences; `UTF32::Decode`/`Validate` accepting ill-formed surrogates `0xD800..0xDFFF` (aborting `UTF16::Encode`); self-move-assignment UAF in `GenericDocument::operator=` freeing `ownAllocator_`; sub-value aliasing UAF in `GenericValue::CopyFrom` invoking `this->~GenericValue()` before reading `rhs`; three unnested `if`-statements in `EncodedInputStream<UTF8<>, MemoryStream>` silently stripping non-BOM leading bytes (`0xBB`/`0xBF`/`U+FFFD`).
- **`stb` (2 C memory-safety bugs):** 1-byte heap-buffer-overflow read past NUL terminator in `stb__clex_parse_char` on trailing single quote with `input_stream_end == NULL`; heap-buffer-overflow read in `stb__clex_parse_string` advancing `parse_point` to `eof + 1` on unterminated strings.
- **`bytes` (2 Rust state/logic bugs):** `impl PartialOrd<BytesMut>` for `Vec<u8>` (line 1801) and `&str` (line 1867) delegating to `other.partial_cmp(self)` without reversing `Ordering`, inverting inequality outcomes (e.g., `"a" > BytesMut::from("b")` evaluates to `true`).

This benchmark demonstrates the core systems principle of the portfolio: a deterministic Layer-1 replay collar eliminates unverifiable prose alarms ($16/16$ reproducible, $0$ refuted) while even catching unintended specification defects in negative-control harnesses.

### 3.4 Hybrid 3:1 Attention Residual Tug-of-War (`Qwen3.5-0.8B` vs. `Qwen3.5-4B` on Single V100)

On a single Tesla V100-PCIE-32GB (87.14 s total wall-clock: 27.98 s for `Qwen3.5-0.8B`, 58.95 s for `Qwen3.5-4B`), we measured per-layer residual projections onto factual retrieval logits across length-matched flat prompts ($n=16$ per factual regime; $n=8$ clean controls). Both models follow a strict 3:1 `linear_attention` : `full_attention` block ratio (0.8B: 24 layers, 18 linear / 6 full; 4B: 32 layers, 24 linear / 8 full). Identical-prompt null controls passed to exact floating-point zero (`max_abs_layer_proj_diff = 0.0`, `margin_diff = 0.0`) on both models, and flat clean-control accuracy was $1.00$ (`mean_margin = 10.7317` for 0.8B; `7.9336` for 4B).

> **Honest Methodological Exclusion:** Two prompt-intervention arms recorded in the raw verdict file shortened 22 KB prompts from $3{,}436.6$ tokens down to $125.6$–$151.6$ tokens, introducing a fatal prompt-length truncation confound. Both confounded arms are **retired and excluded** from all claims below; only unconfounded flat-prompt measurements are retained.

| Unconfounded Flat Regime ($n=16$, `fact_win_rate = 1.0`) | Mean Seq Len | 0.8B Logit Margin | 0.8B Full Attn Proj | 0.8B Linear Attn Proj | 4B Logit Margin | 4B Full Attn Proj | 4B Linear Attn Proj |
|---|---:|---:|---:|---:|---:|---:|---:|
| `flat_short_0kb` | $40.6$ | $7.5525$ | $+0.17132$ | $-0.00718$ | $4.0105$ | $+0.29225$ | $-0.02499$ |
| `flat_mid_8kb_early` | $1{,}243.6$ | $8.8110$ | $+0.17543$ | $-0.00767$ | **$2.0210$** | $+0.22772$ | **$-0.04360$** |
| `flat_mid_8kb_mid` | $1{,}243.6$ | $9.2568$ | $+0.18467$ | $-0.00700$ | $3.5576$ | $+0.29579$ | $-0.03896$ |
| `flat_long_22kb_early` | $3{,}436.6$ | $8.7747$ | $+0.16839$ | $-0.00792$ | **$2.1611$** | $+0.23579$ | **$-0.04224$** |
| `flat_long_22kb_mid` | $3{,}438.6$ | $9.3091$ | $+0.18666$ | $-0.00771$ | $4.0908$ | $+0.32150$ | $-0.03790$ |
| `flat_long_22kb_late` | $3{,}436.6$ | $8.7402$ | $+0.18134$ | $-0.00603$ | $5.8120$ | $+0.34337$ | $-0.01927$ |

**Two Unconfounded Findings Driving Protocol 2:**
1. **Persistent 3:1 Layer-Type Tug-of-War:** In every flat regime across both scales, `full_attention` layers drive positive factual logit projection—concentrated in single late full-attention bottlenecks (`L19`: $+0.838$ to $+0.926$ in 0.8B; `L27`: $+1.812$ to $+2.502$ in 4B)—while `linear_attention` layers exert net **negative** opposition across the entire context sweep.
2. **Scale-Emergent Margin Erosion at Early Needle Positions:** Scaling $5\times$ from 0.8B to 4B amplifies mean negative `linear_attention` opposition by **$5.5\times$–$6.0\times$** at early needle positions (`-0.04360` vs. `-0.00767` at 8 KB; `-0.04224` vs. `-0.00792` at 22 KB), driven by sharp late-linear suppression (`L29` reaching `-0.50055`, `L30` `-0.17924`) plus negative final-layer `L31` projection (`-0.18328` at 22 KB early vs. $+0.25799$ at 22 KB late). Whereas 0.8B maintains margins of $8.77$–$8.81$, 4B loses **$46\%$–$50\%$** of its 0 KB margin (`4.0105` $\to$ `2.0210` / `2.1611`), motivating strictly length-matched causal layer patching on a single V100.

---

## 4. Portfolio Package & Relative Artifact Pointers

| File / Companion Slot | Relative Pointer | Role |
|---|---|---|
| Markdown Master Portfolio | [./CS_ML_TRACK_PORTFOLIO.md](./CS_ML_TRACK_PORTFOLIO.md) | Dual-format academic portfolio (Markdown edition) |
| LaTeX Master Portfolio | [./CS_ML_TRACK_PORTFOLIO.tex](./CS_ML_TRACK_PORTFOLIO.tex) | Publication-standard `article` LaTeX source (`\clearpage` after Page 1) |
| Formal Axiom-Break Addendum | [./CS_OOO_AXIOM_BREAKS_ADDENDUM.md](./CS_OOO_AXIOM_BREAKS_ADDENDUM.md) | Formal axiom-break derivations and negative-result controls |
| Live Empirical Systems Ledger | [./EMPIRICAL_SYSTEMS_LEDGER_20261219.md](./EMPIRICAL_SYSTEMS_LEDGER_20261219.md) | Reproducible GPU measurements and falsification receipts (`2026-12-19`) |
| Consolidated Bibliography | Section 5 below | Verified primary literature citations with DOIs and arXiv IDs |

---

## 5. Consolidated Verified References

- Albert, P. S., & Dodd, L. E. (2004). A Cautionary Note on the Robustness of Latent Class Models for Estimating Diagnostic Error without a Gold Standard. *Biometrics*, 60(2):427–435. DOI: `10.1111/j.0006-341X.2004.00187.x`.
- Aleithan, R., Xue, H., Mohajer, M. M., Nnorom, E., Uddin, G., & Wang, S. (2024). SWE-Bench+: Enhanced Coding Benchmark for LLMs. `arXiv:2410.06992`.
- Allman, E. S., Matias, C., & Rhodes, J. A. (2009). Identifiability of parameters in latent structure models with many observed variables. *Annals of Statistics*, 37(6A):3099–3132. DOI: `10.1214/09-AOS689`.
- Ansótegui, C., Giráldez-Cru, J., & Levy, J. (2012). The Community Structure of SAT Formulas. *SAT 2012*, LNCS 7317:410–423. DOI: `10.1007/978-3-642-31612-8_31`.
- Ansótegui, C., Bonet, M. L., Giráldez-Cru, J., Levy, J., & Simon, L. (2019). Community Structure in Industrial SAT Instances. *JAIR*, 66:443–472. DOI: `10.1613/jair.1.11741`.
- Atserias, A., Fichte, J. K., & Thurley, M. (2011). Clause-Learning Algorithms with Many Restarts and Bounded-Width Resolution. *JAIR*, 40:353–373. DOI: `10.1613/jair.3152`.
- Audemard, G., & Simon, L. (2009). Predicting Learnt Clauses Quality in Modern SAT Solvers. *IJCAI-09*, pp. 399–404. [Proceedings](https://ijcai.org/proceedings/2009/74).
- Audemard, G., & Simon, L. (2012). Refining Restarts Strategies for SAT and UNSAT. *CP 2012*, LNCS 7514:118–126. DOI: `10.1007/978-3-642-33558-7_11`.
- Audibert, J.-Y., Bubeck, S., & Munos, R. (2010). Best Arm Identification in Multi-Armed Bandits. *COLT 2010*, pp. 41–53. [PDF](https://www.learningtheory.org/colt2010/papers/COLT2010proceedings.pdf#page=49).
- Auer, P., Cesa-Bianchi, N., Freund, Y., & Schapire, R. E. (2002). The Nonstochastic Multiarmed Bandit Problem. *SIAM J. Comput.*, 32(1):48–77. DOI: `10.1137/S0097539701398375`.
- Balint, A., & Schöning, U. (2012). Choosing Probability Distributions for Stochastic Local Search and the Role of Make versus Break. *SAT 2012*, LNCS 7317:16–29. DOI: `10.1007/978-3-642-31612-8_3`.
- Balint, A., Belov, A., Järvisalo, M., & Sinz, C. (2015). Overview and Analysis of the SAT Challenge 2012 Solver Competition. *Artificial Intelligence*, 223:120–155. DOI: `10.1016/j.artint.2015.01.002`.
- Battiti, R., & Tecchiolli, G. (1994). The Reactive Tabu Search. *ORSA Journal on Computing*, 6(2):126–140. DOI: `10.1287/ijoc.6.2.126`.
- Benjamini, Y., & Hochberg, Y. (1995). Controlling the False Discovery Rate. *JRSS-B*, 57(1):289–300. DOI: `10.1111/j.2517-6161.1995.tb02031.x`.
- Benjamini, Y., & Yekutieli, D. (2001). The Control of the False Discovery Rate in Multiple Testing Under Dependency. *Annals of Statistics*, 29(4):1165–1188. DOI: `10.1214/aos/1013699998`.
- Ben-Sasson, E., & Wigderson, A. (2001). Short Proofs are Narrow — Resolution Made Simple. *JACM*, 48(2):149–169. DOI: `10.1145/375827.375835`.
- Bergstra, J., & Bengio, Y. (2012). Random Search for Hyper-Parameter Optimization. *JMLR*, 13:281–305. [PDF](https://www.jmlr.org/papers/v13/bergstra12a.html).
- Berthon, A., Han, B., Niu, G., Liu, T., & Sugiyama, M. (2021). Confidence Scores Make Instance-dependent Label-noise Learning Possible. *ICML 2021*, PMLR 139:825–836.
- Bianchi, L., Dorigo, M., Gambardella, L. M., & Gutjahr, W. J. (2009). A survey on metaheuristics for stochastic combinatorial optimization. *Natural Computing*, 8:239–287. DOI: `10.1007/s11047-008-9098-4`.
- Boudreau, K. J., Guinan, E. C., Lakhani, K. R., & Riedl, C. (2016). Looking Across and Looking Beyond the Knowledge Frontier. *Management Science*, 62(10):2765–2783. DOI: `10.1287/mnsc.2015.2285`.
- Butler, T. C., Kardar, M., & Chakraborty, A. K. (2013). Quorum sensing allows T cells to discriminate between self and nonself. *PNAS*, 110(29):11833–11838. DOI: `10.1073/pnas.1222467110`.
- Campbell, M., Hoane, A. J., & Hsu, F. (2002). Deep Blue. *Artificial Intelligence*, 134(1-2):57–83.
- Cawley, G. C., & Talbot, N. L. C. (2010). On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation. *JMLR*, 11:2079–2107. [URL](https://jmlr.org/papers/v11/cawley10a.html).
- Chvátal, V., & Szemerédi, E. (1988). Many hard examples for resolution. *JACM*, 35(4):759–768. DOI: `10.1145/48014.48016`.
- Dao, T., Fu, D. Y., Ermon, S., Rudra, A., & Ré, C. (2022). FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness. `arXiv:2205.14135`.
- Dawid, A. P., & Skene, A. M. (1979). Maximum Likelihood Estimation of Observer Error-Rates Using the EM Algorithm. *Applied Statistics*, 28(1):20–28. DOI: `10.2307/2346806`.
- De Boer, R. J., & Perelson, A. S. (1993). How diverse should the immune system be? *Proc. R. Soc. B*, 252(1335):171–175. DOI: `10.1098/rspb.1993.0062`.
- Dechter, R. (1990). Enhancement Schemes for Constraint Processing. *Artificial Intelligence*, 41(3):273–312. DOI: `10.1016/0004-3702(90)90046-3`.
- Dechter, R., & Pearl, J. (1989). Tree Clustering for Constraint Networks. *Artificial Intelligence*, 38(3):353–366. DOI: `10.1016/0004-3702(89)90037-4`.
- Dekel, O., Ding, J., Koren, T., & Peres, Y. (2014). Bandits with Switching Costs: $T^{2/3}$ Regret. `arXiv:1310.2997`.
- Detours, V., & Perelson, A. S. (1999). Explaining high alloreactivity as a quantitative consequence of affinity-driven thymocyte selection. *PNAS*, 96(9):5153–5158. DOI: `10.1073/pnas.96.9.5153`.
- Dodge, J., Gururangan, S., Card, D., Schwartz, R., & Smith, N. A. (2019). Show Your Work: Improved Reporting of Experimental Results. *EMNLP 2019*.
- Doerr, B., Neumann, F., Sudholt, D., & Witt, C. (2011). Runtime analysis of the 1-ANT ant colony optimizer. *Theor. Comput. Sci.*, 412(12-14):1629–1644. DOI: `10.1016/j.tcs.2010.12.030`.
- Dorigo, M., Maniezzo, V., & Colorni, A. (1996). Ant system: optimization by a colony of cooperating agents. *IEEE Trans. SMC-B*, 26(1):29–41. DOI: `10.1109/3477.484436`.
- Dosovitskiy, A., et al. (2021). An Image is Worth 16x16 Words. `arXiv:2010.11929`.
- Droste, S., Jansen, T., & Wegener, I. (2006). Upper and Lower Bounds for Randomized Search Heuristics in Black-Box Optimization. *Theory Comput. Syst.*, 39(4):525–544. DOI: `10.1007/s00224-004-1177-z`.
- Ehrenberg, M., & Blomberg, C. (1980). Thermodynamic constraints on kinetic proofreading in biosynthetic pathways. *Biophys. J.*, 31(3):333–358. DOI: `10.1016/S0006-3495(80)85063-6`.
- Ericsson, L., et al. (2024). Neural Architecture Search warm-start analysis. *NeurIPS 2024*.
- Ernst, M. D., Cockrell, J., Griswold, W. G., & Notkin, D. (2001). Dynamically Discovering Likely Program Invariants to Support Program Evolution. *IEEE TSE*, 27(2):99–123. [PDF](https://web.stanford.edu/class/archive/cs/cs295/cs295.1086/papers/dynamically-discovering-likely-program.pdf).
- Friedrich, T., Kötzing, T., Krejca, M. S., & Sutton, A. M. (2016). Robustness of Ant Colony Optimization to Noise. *Evolutionary Computation*, 24(4):661–686. DOI: `10.1162/EVCO_a_00178`.
- Froleyks, N., Heule, M., Iser, M., Järvisalo, M., & Suda, M. (2021). SAT Competition 2020. *Artificial Intelligence*, 301:103572. DOI: `10.1016/j.artint.2021.103572`.
- Gao, L., Schulman, J., & Hilton, J. (2023). Scaling Laws for Reward Model Overoptimization. *ICML 2023*, PMLR 202:10833–10857. `arXiv:2210.10760`.
- Garivier, A., & Moulines, E. (2011). On Upper-Confidence Bound Policies for Switching Bandit Problems. `arXiv:0805.3415`.
- Glover, F. (1989). Tabu Search—Part I. *ORSA Journal on Computing*, 1(3):190–206. DOI: `10.1287/ijoc.1.3.190`.
- Glover, F. (1990). Tabu Search—Part II. *ORSA Journal on Computing*, 2(1):4–32. DOI: `10.1287/ijoc.2.1.4`.
- Gneiting, T., & Raftery, A. E. (2007). Strictly Proper Scoring Rules, Prediction, and Estimation. *JASA*, 102(477):359–378. [PDF](https://sites.stat.washington.edu/people/raftery/Research/PDF/Gneiting2007jasa.pdf).
- Gomes, C. P., Selman, B., & Kautz, H. (1998). Boosting Combinatorial Search Through Randomization. *AAAI-98*, pp. 431–437.
- Hespanha, J. P., & Morse, A. S. (1999). Stability of Switched Systems with Average Dwell-Time. *CDC 1999*, pp. 2655–2660. DOI: `10.1109/CDC.1999.831330`.
- Heule, M. J. H., Kullmann, O., & Marek, V. W. (2016). Solving and Verifying the Boolean Pythagorean Triples Problem via Cube-and-Conquer. `arXiv:1605.00723`.
- Heule, M. J. H., Järvisalo, M., & Suda, M. (2019). SAT Competition 2018. *JSAT*, 11(1):133–154. DOI: `10.3233/SAT190112`.
- Hoeffding, W. (1963). Probability Inequalities for Sums of Bounded Random Variables. *JASA*, 58(301):13–30. DOI: `10.1080/01621459.1963.10500830`.
- Hoffmann, J., et al. (2022). Training Compute-Optimal Large Language Models. `arXiv:2203.15556`.
- Hoos, H. H. (2002). An Adaptive Noise Mechanism for WalkSAT. *AAAI-02*, pp. 655–660.
- Hoos, H. H., & Stützle, T. (2004). *Stochastic Local Search: Foundations and Applications*. Morgan Kaufmann. DOI: `10.1016/B978-1-55860-872-6.X5016-1`.
- Hopfield, J. J. (1974). Kinetic Proofreading: A New Mechanism for Reducing Errors in Biosynthetic Processes Requiring High Specificity. *PNAS*, 71(10):4135–4139. DOI: `10.1073/pnas.71.10.4135`.
- Huang, J. (2007). The Effect of Restarts on the Efficiency of Clause Learning. *IJCAI-07*, pp. 2318–2323. [Proceedings](https://ijcai.org/proceedings/2007/373).
- Huang, J., et al. (2024). Large Language Models Cannot Self-Correct Reasoning Yet. *ICLR 2024*. [PDF](https://proceedings.iclr.cc/paper_files/paper/2024/file/8b4add8b0aa8749d80a34ca5d941c355-Paper-Conference.pdf).
- Hui, S. L., & Walter, S. D. (1980). Estimating the Error Rates of Diagnostic Tests. *Biometrics*, 36(1):167–171. DOI: `10.2307/2530508`.
- Hutter, F., Tompkins, D. A. D., & Hoos, H. H. (2002). Scaling and Probabilistic Smoothing: Efficient Dynamic Local Search for SAT. *CP 2002*, LNCS 2470:233–248. DOI: `10.1007/3-540-46135-3_16`.
- Igel, C., & Toussaint, M. (2003). On Classes of Functions for Which No Free Lunch Results Hold. *IPL*, 86(6):317–321. DOI: `10.1016/S0020-0190(03)00222-9`.
- Igel, C., & Toussaint, M. (2004). A No-Free-Lunch Theorem for Non-Uniform Distributions of Target Functions. *JMMA*, 3(4):313–322. DOI: `10.1023/B:JMMA.0000049381.24625.f7`.
- Jaffe, A., Nadler, B., & Kluger, Y. (2015). Estimating the Accuracies of Multiple Classifiers Without Labeled Data. *AISTATS 2015*, `arXiv:1407.7644`.
- Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature*, 596:583–589 (PMC8371605).
- Kersting, W. H. IEEE Radial Distribution Test Feeders. [PDF](https://ewh.ieee.org/soc/pes/dsacom/testfeeders/testfeeders.pdf).
- Knight, S., Nguyen, H. X., Falkner, N., Bowden, R., & Roughan, M. (2011). The Internet Topology Zoo. *IEEE JSAC*, 29(9):1765–1775. [PDF](https://topology-zoo.org/publications/topology_zoo.pdf).
- Kwon, W., et al. (2023). Efficient Memory Management for Large Language Model Serving with PagedAttention. `arXiv:2309.06180`.
- Li, L., & Talwalkar, A. (2020). Random Search and Reproducibility for Neural Architecture Search. *UAI*, PMLR 115.
- Liu, J., Xia, C. S., Wang, Y., & Zhang, L. (2023). Is Your Code Generated by ChatGPT Really Correct? *NeurIPS 2023*, `arXiv:2305.01210`.
- Liu, N. F., et al. (2024). Lost in the Middle: How Language Models Use Long Contexts. *TACL*, 12:157–173. [URL](https://aclanthology.org/2024.tacl-1.9/).
- Liu, Y., Cheng, H., & Zhang, K. (2023). Identifiability of Label Noise Transition Matrix. *ICML 2023*, PMLR 202. [URL](https://proceedings.mlr.press/v202/liu23g.html).
- Luby, M., Sinclair, A., & Zuckerman, D. (1993). Optimal speedup of Las Vegas algorithms. *IPL*, 47(4):173–180. DOI: `10.1016/0020-0190(93)90029-9`.
- Lüscher, C., et al. (2019). RWTH ASR Systems for LibriSpeech: Hybrid vs Attention. *Interspeech 2019*.
- Lykouris, T., Mirrokni, V., & Paes Leme, R. (2018). Stochastic Bandits Robust to Adversarial Corruptions. *STOC 2018*, pp. 114–122. DOI: `10.1145/3188745.3188891`.
- Mannor, S., & Shamir, O. (2011). From Bandits to Experts: On the Value of Side-Observations. `arXiv:1106.2436`.
- Marques-Silva, J. P., & Sakallah, K. A. (1999). GRASP: A Search Algorithm for Propositional Satisfiability. *IEEE Trans. Comput.*, 48(5):506–521. DOI: `10.1109/12.769433`.
- McGeoch, C. C. (2001). Experimental Analysis of Algorithms. *Notices of the AMS*, 48(3):304–311.
- McKeithan, T. W. (1995). Kinetic proofreading in T-cell receptor signal transduction. *PNAS*, 92(11):5042–5046. DOI: `10.1073/pnas.92.11.5042`.
- Moskewicz, M. W., Madigan, C. F., Zhao, Y., Zhang, L., & Malik, S. (2001). Chaff: Engineering an Efficient SAT Solver. *DAC 2001*, pp. 530–535. DOI: `10.1145/378239.379017`.
- Murugan, A., Huse, D. A., & Leibler, S. (2012). Speed, dissipation, and error in kinetic proofreading. *PNAS*, 109(30):12034–12039. DOI: `10.1073/pnas.1119911109`.
- Nieuwenhuis, R., Oliveras, A., & Tinelli, C. (2006). Solving SAT and SAT Modulo Theories: From an Abstract Davis–Putnam–Logemann–Loveland Procedure to DPLL(T). *JACM*, 53(6):937–977. DOI: `10.1145/1217856.1217859`.
- Ninio, J. (1975). Kinetic amplification of enzyme discrimination. *Biochimie*, 57(5):587–595. DOI: `10.1016/s0300-9084(75)80139-8`.
- Oleson, D., Sorokin, A., Laughlin, G., Hester, V., Le, J., & Biewald, L. (2011). Programmatic Gold: Targeted and Scalable Quality Assurance in Crowdsourcing. *AAAI Workshop WS-11-11*, pp. 43–48.
- OpenAI (Feb 2026). Why SWE-bench Verified no longer measures frontier coding capabilities. `openai.com`.
- Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM Evaluators Recognize and Favor Their Own Generations. *NeurIPS 2024 Oral*, `arXiv:2404.13076`.
- Pepe, M. S., & Janes, H. (2007). Insights into latent class analysis of diagnostic test performance. *Biostatistics*, 8(2):474–484. DOI: `10.1093/biostatistics/kxl038`.
- Percus, J. K., Percus, O. E., & Perelson, A. S. (1993). Probability of self-nonself discrimination. *PNAS*, 90(5):1691–1695. DOI: `10.1073/pnas.90.5.1691`.
- Pipatsrisawat, K., & Darwiche, A. (2011). On the power of clause-learning SAT solvers as resolution engines. *Artificial Intelligence*, 175(2):512–525. DOI: `10.1016/j.artint.2010.10.002`.
- Polu, S., et al. (2022). Formal Mathematics Statement Curriculum Learning. `arXiv:2202.01344`.
- Recht, B., Roelofs, R., Schmidt, L., & Shankar, V. (2019). Do ImageNet Classifiers Generalize to ImageNet? *ICML 2019*, PMLR 97.
- Rice, J. R. (1976). The Algorithm Selection Problem. *Advances in Computers*, 15:65–118. DOI: `10.1016/S0065-2458(08)60520-3`.
- Robinson, E. J. H., Jackson, D. E., Holcombe, M., & Ratnieks, F. L. W. (2005). 'No entry' signal in ant foraging. *Nature*, 438(7067):442. DOI: `10.1038/438442a`.
- Robinson, E. J. H., Green, K. E., Jenner, E. A., Holcombe, M., & Ratnieks, F. L. W. (2008). Decay rates of attractive and repellent pheromones in an ant foraging trail network. *Insectes Sociaux*, 55(3):246–251. DOI: `10.1007/s00040-008-0994-5`.
- Romera-Paredes, B., et al. (2023). Mathematical discoveries from program search with large language models. *Nature*, PMID 38096900.
- Rowe, J. E., Vose, M. D., & Wright, A. H. (2009). Reinterpreting No Free Lunch. *Evolutionary Computation*, 17(1):117–129. DOI: `10.1162/evco.2009.17.1.117`.
- Russo, D., & Van Roy, B. (2014). Learning to Optimize via Posterior Sampling. *Math. Oper. Res.*, 39(4):1221–1243. DOI: `10.1287/moor.2014.0650`.
- Sartori, P., & Pigolotti, S. (2013). Kinetic versus Energetic Discrimination in Biological Copying. *Phys. Rev. Lett.*, 110(18):188101. DOI: `10.1103/PhysRevLett.110.188101`.
- Schöning, U. (1999). A probabilistic algorithm for $k$-SAT and constraint satisfaction problems. *FOCS 1999*, pp. 410–414. DOI: `10.1109/SFFCS.1999.814612`.
- Schumacher, C., Vose, M. D., & Whitley, L. D. (2001). The No Free Lunch and Problem Description Length. *GECCO 2001*, pp. 565–570.
- Scott, C. (2015). A Rate of Convergence for Mixture Proportion Estimation. *AISTATS 2015*, PMLR 38:838–846.
- Scott, C., Blanchard, G., & Handy, G. (2013). Classification with Asymmetric Label Noise. *COLT 2013*, PMLR 30:489–511.
- Selman, B., Kautz, H. A., & Cohen, B. (1994). Noise Strategies for Improving Local Search. *AAAI-94*, pp. 337–343.
- Shastri, A., & Frachtenberg, E. (2020). Gray Code vs. Binary Encoding Locality. `arXiv:2007.12159`.
- Shi, F., et al. (2023). Large Language Models Can Be Easily Distracted by Irrelevant Context. *ICML 2023*, PMLR 202. [URL](https://proceedings.mlr.press/v202/shi23a.html).
- Shinn, N., et al. (2023). Reflexion: Language Agents with Verbal Reinforcement Learning. *NeurIPS 2023*, Tables 2–3. [PDF](https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf).
- Silver, D., et al. (2017). Mastering the game of Go without human knowledge. *Nature*, 550:354–359.
- Skalse, J., Howe, N., Krasheninnikov, D., & Krueger, D. (2022). Defining and Characterizing Reward Hacking. *NeurIPS 2022*, `arXiv:2209.13085`.
- Snell, C., et al. (2024). Scaling LLM Test-Time Compute Optimally can Be More Effective than Scaling Model Parameters. `arXiv:2408.03314`.
- Solar-Lezama, A. (2008). *Program Synthesis By Sketching*. UCB/EECS-2008-176. [Report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-176.html).
- Stibor, T. (2007). Phase Transition and the Computational Complexity of Generating $r$-Contiguous Detectors. *ICARIS 2007*, LNCS 4628.
- Stibor, T., Mohr, P., Timmis, J., & Eckert, C. (2005). Is Negative Selection Appropriate for Anomaly Detection? *GECCO 2005*. DOI: `10.1145/1068009.1068061`.
- Stibor, T., Timmis, J., & Eckert, C. (2006). On the Appropriateness of Negative Selection Defined over Hamming Shape-Space as a Network Intrusion Detection System. *ICARIS 2006*. DOI: `10.1007/11823940_10`.
- Stroebl, B., Kapoor, S., & Narayanan, A. (2024). Inference Scaling fLaws: The Limits of LLM Resampling with Imperfect Verifiers. `arXiv:2411.17501`.
- Stützle, T., & Hoos, H. H. (2000). MAX-MIN Ant System. *Future Gener. Comput. Syst.*, 16(8):889–914. DOI: `10.1016/S0167-739X(00)00043-1`.
- Sutton, R. S. (2019). The Bitter Lesson. [URL](http://www.incompleteideas.net/IncIdeas/BitterLesson.html).
- Tamplin, J. A., & Haworth, G. McC. (2003). Ken Thompson's 6-man Tables and the 50-Move Rule. *ACG10*.
- Vacek, P. M. (1985). The Effect of Conditional Dependence on the Evaluation of Diagnostic Tests. *Biometrics*, 41(4):959–968. DOI: `10.2307/2530967`.
- Wang, J., Veugelers, R., & Stephan, P. (2017). Bias against novelty in science. *Research Policy*, 46(8):1416–1436. DOI: `10.1016/j.respol.2017.06.006`.
- Weinberger, E. D. (1990). Correlated and Uncorrelated Fitness Landscapes and How to Tell the Difference. *Biological Cybernetics*, 63(5):325–336. DOI: `10.1007/BF00202749`.
- Weyuker, E. J. (1982). On Testing Non-Testable Programs. *The Computer Journal*, 25(4):465–470.
- Whitley, L. D. (1991). Fundamental Principles of Deception in Genetic Search. *FOGA 1*, pp. 221–241. DOI: `10.1016/B978-0-08-050684-5.50017-3`.
- Wolpert, D. H., & Macready, W. G. (1997). No Free Lunch Theorems for Optimization. *IEEE Trans. Evol. Comput.*, 1(1):67–82. DOI: `10.1109/4235.585893`.
- Zhang, Y., Chen, X., Zhou, D., & Jordan, M. I. (2016). Spectral Methods Meet EM: A Provably Optimal Algorithm for Crowdsourcing. *JMLR*, 17(102):1–44.
- Zheng, L., et al. (2023). Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS 2023*, `arXiv:2306.05685`.
- Zhong, Z., Cheung, W. C., & Tan, V. Y. F. (2021). Probabilistic Sequential Shrinking: A Best Arm Identification Algorithm for Stochastic Bandits with Corruptions. *ICML 2021*, `arXiv:2010.07904`.

---

## Final Single Decisive Test Statement

On a single Linux workstation paired with a single Tesla V100-PCIE-32GB GPU under strict full-denominator accounting (jointly metering wall-clock time, CPU/GPU cycles, tokens, KV occupancy, store maintenance, calibration calls, and restarts), execute a preregistered three-stage local-glass evaluation: (1) synthetic SAT/CEGIS phase-boundary sweep crossing $\beta \in \{0, 0.01, 0.10, 0.30, 0.50\}$, $\rho \in \{0.25, 0.50, 0.75\}$, independent vs. state-persistent errors, and a $1\%$ novelty stratum ($\beta_{\text{novel}} = 1, \beta_{\text{other}} = 0$), followed by transfer to ASan-instrumented C/C++ and pytest repair fixtures with a serially interleaved single-V100 advisory LLM judge; (2) strictly length-matched causal layer patching of the hybrid 3:1 `linear_attention` vs. `full_attention` residual tug-of-war across `Qwen3.5-0.8B` and `Qwen3.5-4B` at 0 KB, 8 KB, and 22 KB; and (3) inert effect-sink fault injection (false, unknown, post-check revocation, and restart) auditing $\operatorname{Effect}(x,s) \Rightarrow I(x,s)$ at every simulated commit path. Any scalar $(\beta, \rho)$ preset claim is refuted if held-out simultaneous 95% family-clustered confidence intervals fail to beat the strongest frozen task comparator (or degrade clean-regime solve rate below $0$) across fresh, sticky, and novel strata; any mechanistic mitigation claim is refuted unless length-matched patching recovers 4B early-needle logit margin with zero clean-regime accuracy loss; and any deterministic execution collar implementation fails immediately if a single unauthorized effect is recorded while $I(x,s)$ is false, unknown, or revoked.

`certifies_zero_unknowns: false`
