[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)

# Q2 Layer 4 — Stats, Power, Cost, and Limits

**Primary Estimand and Matched-MDL Models:** Each adult rates `24` vignettes across `3` perspectives (`72` judgments/subject; `3,840` triples). Under `10-fold` speaker-grouped CV, models match parameters and Minimum Description Length (MDL) bits strictly: `M_flat` (Euclidean MDS/PCA), `M_flat_plus` (`+1` axis and two-culture Cultural Consensus Theory [CCT] mixture), and `M_curved` (cellular sheaf radius and hyperbolic model). Avoiding both empty-speaker drops (`29%–66%`) and asymmetric selection bias, the primary paired estimand is the **symmetric per-speaker upper-tail (`87.5%` Conditional Value-at-Risk / `top-3` mean) contrast**: `Delta_i = Mean(top-3 of |r_flat,i|) - Mean(top-3 of |r_curved,i|)`, scoring each model on its *own* `3` largest held-out absolute residuals (`100%` retention; full-`24` mean absolute error and intraclass-correlation [ICC]-adjusted global `>2-sigma` co-reported).

**Sample Size, Power, and Multiplicity:** Four primary tests — symmetric `top-3` tail contrast (1) `M_curved` vs. `M_flat` and (2) vs. `M_flat_plus`, (3) symmetric **speaker-clustered McNemar** (Obuchowski 1998) on discordant cells `b` and `c` across `3,840` triples, and (4) `18–24` vs. `65+` pole separation — use **Holm–Bonferroni** (Holm 1979) at familywise $\alpha = 0.05$ (`two-sided` floor $\alpha_{\min} = 0.0125$). At **$N = 160$ completers** (`80`/cohort; enroll **$N_{\text{enroll}} = 190$**, `15.8%` attrition):
- Symmetric `top-3` tail contrast ($d_z = 0.30$, `df = 159`, $t_{\text{crit}} = 2.5264$): **exact power `0.8961`** (null Type I `0.0095–0.0127` across $\rho \in [0, 0.9]$).
- Cohort separation (`18–24` vs. `65+`, $d = 0.55$, `df = 158`, $t_{\text{crit}} = 2.5266$): **exact power `0.8280`**.
- Clustered McNemar ($p_{\text{disc}} = 0.70$ vs. `0.50`, $\alpha = 0.0125$): needs effective `D_eff >= 70` (exact binomial power `0.8201`), i.e., `D >= 98` (`ICC = 0.20`, `design effect 1.40`) or `>= 112` (`ICC = 0.30`, `1.60`).

**Funding, Budget, and Timeline:**
- *Funding:* Student-association grants bar cash/gift-card stipends; use departmental/Graduate College/faculty funds (written `gpsavp@unlv.edu` check for prepaid vendor invoices).
- *Cost (`30 min`, `$8`):* `$1,520` rewards; **`$2,027`** (`100%` Prolific w/ `33.3%` fee); **`$1,067–$1,787`** hybrid (`100` Prolific + `90` campus/OLLI).
- *Timeline:* `8–12` mo (`2` mo archives, `1–2` mo Cayuse/OLLI, `3–4` mo collection, `2–4` mo audit); `~6–8` hrs committee load.

**What We Cannot Say:** Adult poles exclude the `13–17` adolescent peak (Tagliamonte & D'Arcy 2009); sheaves do not imply smooth curvature. `certifies_zero_unknowns: false`.
**Conditional maybe:** Passing all gates may justify future Subpart D grants; failure avoids wasted geometric complexity.

[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)
