[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)

# Q1 Layer 4 — Stats, Power, Cost, and Limits

**Pre-Registered Primary Metrics and Controls:** Two co-primary endpoints per brief (fixed `9-minute` clock per vignette; `3` ethnographic/policy vignettes + `8 min` onboarding/debrief = `35 min` total): (1) Hautus-corrected signal-detection sensitivity $d'$ across `8` seeded defects and `8` clean claims (`16` claims/brief; `48` total), and (2) verified errors caught per human-minute. Arm C (bundled `frm_review_budget.py` 5-layer brief) is tested against information-matched Arm A (Flat Prose) and Arm B (Uncapped Bullets).

**Exact Sample Size, Power, and Multiplicity:** Four primary paired contrasts (`C vs. A` and `C vs. B` on both endpoints) are controlled via **Holm–Bonferroni** (Holm 1979) at familywise $\alpha = 0.05$ (`two-sided` step-1 floor $\alpha_{\min} = 0.0125$). Exact noncentral-$t$ quadrature (`df = 131`, $t_{\text{crit}} = 2.5327$) shows **$N = 132$ completers** (`22` per each of `6` Williams sequences; minimum $N = 128$ rounded up to a multiple of `6`) yields **exact power `0.8180`** at $d_z = 0.30$ and **`0.9299`** at $d_z = 0.35$. Pure-Python Monte Carlo (`50,000` runs) confirms `8+8` claims avoids Hautus discretization collapse (`power = 0.9323` at true $\Delta d' = 0.35$, vs. `0.6400` at `4+4`). Enrolling **$N_{\text{enroll}} = 156$** (`26`/sequence) provides a `15.4%` attrition buffer. Carryover (`Format:Period`) is checked explicitly in a mixed model.

**Realistic Funding, Budget, and Timeline:**
- *Funding rule:* UNLV Graduate & Professional Student Association (GPSA) Operating Policy bars direct cash and gift-card participant incentives; funding therefore uses departmental/Graduate College/faculty startup grants, UNLV Psychology SONA credit (with Psychology co-investigator), or written `gpsavp@unlv.edu` verification before any prepaid vendor invoice.
- *Cost (`35 min` at `$10`, `$17.14/hr`):* `$1,560` direct rewards; **`$2,080`** on Prolific including mandatory `33.3%` (`1/3`) academic service fee (`$520` fee); **`$0`** participant cash on Psychology SONA credit.
- *Timeline:* `4–6` months (`1` mo stimuli/Cayuse, `1` mo Exempt review, `1` mo data collection, `1–3` mo blind audit/writing); `~3–4` hrs committee load.

**What We Cannot Say:**
- Results hold strictly for `35-minute` adult auditing of short seeded briefs, not clinical/legal/software audits or universal optimality of `max_facts <= 4`, and do not separate chunk caps from caveat headers within Arm C.
- `certifies_zero_unknowns: false`.

**Conditional maybe:** If Arm C clears all four Holm-adjusted contrasts without false-alarm inflation, it may justify component-ablation follow-ups; if killed, oversight design avoids ineffective formatting rules.

[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)
