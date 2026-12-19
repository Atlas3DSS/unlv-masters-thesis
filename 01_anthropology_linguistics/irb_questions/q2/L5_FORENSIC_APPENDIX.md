[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)

# Q2 Layer 5 — Forensic Appendix (Machine-Auditable Evidence)

## 1. Primary-Source Bibliography (Verified, 1–14)

1. Burling, R. (1964). Cognition and Componential Analysis: God's Truth or Hocus-Pocus? *American Anthropologist*, 66(1), 20–28 (discussion and rejoinder 116–122).
2. Eckert, P. (2000). *Linguistic Variation as Social Practice: The Linguistic Construction of Identity in Belten High*. Malden, MA: Blackwell.
3. Ghrist, R., & Riess, H. (2022). Cellular Sheaves of Lattices and the Tarski Laplacian. *Homology, Homotopy and Applications*, 24(1), 325–345.
4. Hansen, J., & Ghrist, R. (2021). Opinion Dynamics on Discourse Sheaves. *SIAM Journal on Applied Mathematics*, 81(5), 2033–2060. DOI: `10.1137/20M1341088`.
5. Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
6. Krippendorff, K. (2004). Reliability in Content Analysis: Some Common Misconceptions and Recommendations. *Human Communication Research*, 30(3), 411–433; and (2011) *Computing Krippendorff's Alpha-Reliability*.
7. Labov, W. (2001). *Principles of Linguistic Change, Volume 2: Social Factors*. Malden, MA: Blackwell.
8. Lury, C., Parisi, L., & Terranova, T. (2012). Introduction: The Becoming Topological of Culture. *Theory, Culture & Society*, 29(4–5), 3–35.
9. Nickel, M., & Kiela, D. (2017). Poincaré Embeddings for Learning Hierarchical Representations. *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, 6338–6347.
10. Obuchowski, N. A. (1998). On the comparison of correlated proportions for clustered data. *Statistics in Medicine*, 17(13), 1495–1507.
11. Oravecz, Z., Vandekerckhove, J., & Batchelder, W. H. (2014). Bayesian Cultural Consensus Theory. *Field Methods*, 26(3), 207–222.
12. Robinson, M. (2017). Sheaves are the canonical data structure for sensor integration. *Information Fusion*, 36, 208–224 (and 2020 pseudometric consistency filtrations).
13. Romney, A. K., Weller, S. C., & Batchelder, W. H. (1986). Culture as Consensus: A Theory of Culture and Informant Accuracy. *American Anthropologist*, 88(2), 313–338.
14. Tagliamonte, S. A., & D'Arcy, A. (2009). Peaks Beyond Phonology: Adolescence, Incrementation, and Language Change. *Language*, 85(1), 58–108.

## 2. Exact UNLV ORI-HS and 45 CFR 46 Regulatory Clauses

- **45 CFR 46.104(d)(2)(i)–(ii) (Exempt Category 2 — Primary Web Arm):** Interactions limited to educational tests, surveys, or interviews where `(i)` identities cannot readily be ascertained, or `(ii)` disclosure outside research poses no reasonable criminal, civil, financial, employment, educational, or reputational harm.
- **45 CFR 46.104(d)(3)(i)(A)–(B) (Exempt Category 3 — Alternative Classification):** If UNLV ORI-HS classifies rotated perspective-taking prompts as a brief benign behavioral intervention rather than a standard survey, the identical anonymous adult web protocol qualifies under Exempt Category 3.
- **45 CFR 46.104(d)(2)(iii) + 45 CFR 46.111(a)(7) (Limited IRB Review — Optional Audio Sub-Arm) / 45 CFR 46.110 (Expedited Categories 6 & 7):** Voice is a biometric identifier; optional audio recording requires Limited IRB Review (privacy/confidentiality verification) or Expedited Cat 6 (voice recordings) + Cat 7 (language, communication, cultural practices), with encrypted UNLV storage, prompt de-identified transcription, and raw audio destruction.
- **Distinction — UNLV Excluded/NHSR vs. Exempt Category 4 (`45 CFR 46.104(d)(4)`):** For secondary archive replay (`BNC Spoken`, `Santa Barbara Corpus`, `D-PLACE`), fully public/de-identified datasets not meeting the federal definition of human subjects research may follow UNLV's one-page **Excluded / Not Human Subjects Research (NHSR)** determination route, whereas **Exempt Category 4 (`45 CFR 46.104(d)(4)`)** applies to secondary research still under human-subjects oversight (requiring Cayuse submission, CITI training, and a PI-eligible faculty advisor).
- **45 CFR 46.104(b)(3) & Subpart D (§§ 46.401–46.409) & 45 CFR 46.111(b) (Excluded):** Surveys/interviews with minors (`< 18`) are ineligible for Exempt Cat 2 and Cat 3; incapacitated/cognitively impaired `85+` adults require capacity assessments, Legally Authorized Representatives (LARs), and heightened/Full Board scrutiny. Both are excluded from Phase 1 M.A. scope.
- **UNLV PI Eligibility, OLLI, and Funding Rules (verified live on `unlv.edu` & `prolific.com`):**
  - Permanent, prospective long-term UNLV faculty at `>= 50%` FTE (or emeritus) hold automatic PI status; students cannot serve as PI; non-automatic titles require formal exception via `PIE@unlv.edu`.
  - Recruiting members of **OLLI at UNLV** (`50+` members) requires prior written UNLV IRB approval in Cayuse IRB **plus** separate OLLI administrative authorization.
  - UNLV GPSA Sponsorship Operating Policy prohibits direct cash and gift-card incentives for research participants (confirm any prepaid vendor invoice in writing with `gpsavp@unlv.edu`). Funding uses departmental/Graduate College/faculty startup grants.
  - Prolific verified academic accounts add a mandatory `33.3%` (`1/3`) service fee: `100%` Prolific (`190 x $8 x 4/3`) = **`$2,027`** (`$1,520` rewards + `$507` fee); hybrid (`100` Prolific `= $800 + $267 = $1,067`, plus `90` campus/OLLI unpaid volunteers or `$720` departmental stipends) = **`$1,067–$1,787`**.

## 3. Exact Step-by-Step Power Arithmetic & Clustering Audit (Pure Python)

- **Why Both Global `>2-sigma` Alone AND Asymmetric `M_flat`-Selected Worst-`k` Fail:** Across `24` vignettes per speaker, a global top-`5%` cutoff leaves `(0.95)^24 = 29.20%` of speakers with zero outliers at `ICC = 0` (`54.2%–65.9%` at `ICC = 0.10–0.20`), collapsing paired power to `0.36–0.74`. Conversely, selecting `k = 3` vignettes solely by `M_flat`'s worst held-out residuals and evaluating `|r_flat| - |r_curved|` on that `M_flat`-selected slice suffers catastrophic regression-to-the-mean (`100.0%` empirical FPR under the exact null across `rho in {0.0, 0.5, 0.8, 0.9}`).
- **Fixed Primary Estimand (Symmetric Per-Speaker Upper-Tail `87.5%` Conditional Value-at-Risk [CVaR] / Top-3 Mean Paired Contrast):** For every speaker `i in {1..160}` inside their held-out fold (`10-fold` participant-grouped CV), evaluate each model on its **own** `k = 3` largest held-out absolute residuals across the `24` vignettes: `Delta_i = Mean(top-3 of |r_flat,i|) - Mean(top-3 of |r_curved,i|)` (guaranteeing `100%` speaker retention, `df = 159`, and exact null exchangeability `E[Delta_i] = 0`). Full-`24` speaker mean absolute error (MAE) and ICC-adjusted global `>2-sigma` tails are co-reported as secondary checks.
- **Pure-Python Null Type I Error Proof (`N = 160`, `m = 24`, `k = 3`, two-sided $\alpha = 0.0125$, `t_crit = 2.5264`, `4,000` bivariate-normal trials per `rho`, single `random.Random(20261214)` stream):**
  - `rho = 0.0`: Symmetric Top-3 CVaR Type I `= 0.0118` (nominal `0.0125`, MC SE `0.0018`) vs. Asymmetric `M_flat`-selected FPR `= 1.0000`.
  - `rho = 0.5`: Symmetric Top-3 CVaR Type I `= 0.0127` vs. Asymmetric FPR `= 1.0000`.
  - `rho = 0.8`: Symmetric Top-3 CVaR Type I `= 0.0095` vs. Asymmetric FPR `= 1.0000`.
  - `rho = 0.9`: Symmetric Top-3 CVaR Type I `= 0.0100` vs. Asymmetric FPR `= 1.0000`.
- **Multiplicity:** `4` primary tests under Holm–Bonferroni (1979) at familywise $\alpha = 0.05$ (`two-sided` step-1 floor $\alpha_{\min} = 0.05 / 4 = 0.0125$).
- **Exact Noncentral-$t$ Power (pure-Python Owen quadrature verified `5.55e-16`):**
  - *Symmetric per-speaker `top-3` upper-tail (`87.5%` CVaR) paired contrast (`M_curved` vs. matched-MDL `M_flat` and vs. `M_flat_plus`):* Minimum $N$ for `0.80` power at $d_z = 0.30$, $\alpha = 0.0125$ is `128` (`df = 127`, `t_crit = 2.5338`, exact power `= 0.8036`). At chosen **$N = 160$** (`df = 159`, `t_crit = 2.5264`, `ncp = 0.30*sqrt(160) = 3.7947`), **exact power `= 0.8961`** (`0.9703` at $d_z = 0.35$).
  - *Apparent-time boundary-pole separation (`18–24` vs. `65+`, two-sample):* Minimum `n = 76`/cohort (`df = 150`, `t_crit = 2.5282`, exact power `= 0.8044`). At chosen **$n = 80$/cohort** (`df = 158`, `t_crit = 2.5266`, `ncp = 0.55*sqrt(40) = 3.4785`), **exact power `= 0.8280`**.
  - *Symmetric Participant-Clustered McNemar (Obuchowski 1998) across all `3,840` triples:* Define symmetric discordant cells `b = count(M_flat residual > 2-sigma AND M_curved residual < 1.5-sigma)` and `c = count(M_flat residual < 1.5-sigma AND M_curved residual > 2-sigma)`, with symmetric null `H0: p_disc = b / (b + c) = 0.50`. Unclustered exact binomial power for `p_disc = 0.70` vs. `0.50` at $\alpha = 0.0125$ needs effective discordant pairs `D_eff >= 70` (exact power `= 0.8201`). Under Obuchowski (1998) cluster variance inflation (`DEFF = 1 + (m_disc_active - 1)*ICC` with conservative active discordant items per contributing speaker `m_disc_active = 3`): `ICC = 0.10` -> `DEFF = 1.20` (`D >= 84`), `ICC = 0.20` -> `DEFF = 1.40` (`D >= 98`), `ICC = 0.30` -> `DEFF = 1.60` (`D >= 112`). Primary p-values use Obuchowski's clustered variance estimator cross-checked with `10,000`-resample participant-cluster block bootstrap.
  - *Attrition enrollment:* `ceil(160 / 0.85) = 189`, rounded to even **$N_{\text{enroll}} = 190$** (`95`/cohort; `15.79%` buffer).

## 4. Matched-MDL, Burling Invariance, and Migration Sensitivity Rules

- **MDL Matching Rule:** Every model's free parameter count and quantized bit length `L(theta)` are logged prior to held-out evaluation; `M_curved` may never exceed `M_flat_plus` (`+1` Euclidean axis or `V = 2` flat Bayesian CCT mixture) in effective parameters or MDL bits.
- **Burling Equivalence Permutation Guard:** Run `1,000` meaning-preserving feature-basis relabelings of the elicited lexical stalk coding table; if `> 5%` collapse `M_curved`'s symmetric per-speaker `top-3` upper-tail (`87.5%` CVaR) lift below `M_flat_plus`, the geometric claim is **KILLED**.
- **Las Vegas Migration Check:** Fit `consistency_radius ~ Cohort + Site(Local vs Prolific) + DialectRegion + L1 + Education + Cohort:Site`; if `Cohort` vanishes after covariate adjustment or reverses across sites, the apparent-time pole claim is **KILLED**.
- **Boundary Flag:** `certifies_zero_unknowns: false`.

[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)
