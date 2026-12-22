# Track 04 Call to Action: Civic Kaleidoscope & Zero-LLM Verification for Political Science & Public Administration

**Document Status:** Standalone Attached Call-to-Action Note (Track 04 Political Science & Policy, `2026-12-20`)  
**Author:** William Tatum (`Atlas3DSS`, UNLV Interdisciplinary Master's Thesis Archive)  
**Primary Evidence:** `att-065ddf2a` (`MF-P1` live out-of-sample South African FY 2024 municipal audit: `63/68 = 92.65%` bulk-electricity arrears missed by loan-only screen, exact Manski lower bound `54.55%` / `68.75%`); `att-2b4c77b2` (`H7` local verification restoring `96.94%` precision / `98.01%` honest recall vs `27.70%` unverified and `0.0%` blanket cutoff); `att-3aecfa91` (`4/11 FAIL` cross-era curvature + `1.62x` Kaleidoscope gain).  
**Epistemic Boundary:** `certifies_zero_unknowns: false`.

---

## 1. Lead Result: National Dashboards Miss `54.55%-92.65%` of Local Defaults

Real administrative records exhibit the exact same projection erasure observed in our four-era silicon dip-stick:

- **Out-of-sample municipal credit-screen failure (`MF-P1 PASS`, `att-065ddf2a`):** Across `255` untouched South African National Treasury FY 2024 municipalities, `68` carried material `>90d` bulk-electricity arrears (`>= 1%` annual purchases), yet **`63/68` (`92.65%`) showed zero `>90d` loan arrears** (worst-case Manski lower bounds `[54.55%, 92.65%]` strict `0390` and `[68.75%, 92.65%]` broad `0390/0210`). Looking only at loan repayment averages hides municipal utility insolvency inside `ker(Pi)`.
- **Dual-Tunnel administrative trap (`H7`, `att-2b4c77b2`):** Trusting unverified self-reports (`Tunnel B`) collapsed precision to `27.70%`; imposing a centralized blanket cutoff (`Tunnel A`) drove honest citizen recall to `0.0%`. Adding local physical/ledger verification restored **`96.94%` precision and `98.01%` honest recall**.
- **Cross-stratum linear extrapolation failure (`att-3aecfa91`):** Linear transfer across disjoint strata collapsed to `23.1%-27.6%`, while orthogonal multi-witness calibration improved unseen transfer `1.62x`.

---

## 2. Mechanism: Civic Kaleidoscope + Zero-LLM Constituent Feedback

Effective public administration sits past the phase transition from expressive human preference (Track 01) into accounting and conservation math ("math has few preferences"): when a municipal utility ledger or regulatory balance sheet has an unexplained hole, either the reporting pipeline dropped the seam (`ker(Pi)`) or someone cheated. Within the empirical fuzz, the hole itself does not prescribe one ideological fix: it tells you that **something** in the equilibrium must change across five non-ideological options (**better policy**, **less policy**, **better independent auditors**, **fewer/leaner auditors** where bloated oversight creates capture or Braess friction, or a grounded combination), tested directly against the physical ledger rather than assumed in advance. Effective oversight therefore requires rotating orthogonal local ledgers instead of trusting one centralized dashboard or replacing human oversight with sycophantic LLMs:

1. **Six-tier federated FERM verification:** `Citizens -> High schools -> Community colleges -> Universities -> Legislatures -> Regional bodies -> National bodies`, carrying SHA-256 pointers and non-cancelable local exception flags (so an overdue bulk electricity bill can never be averaged away by a green national loan dashboard).
2. **Deterministic zero-LLM civic exit interviews:** Applying the exact Track 01 wearable Mouth+Ears+classical-NLP pattern ([`FERM_ZERO_LLM_VOICE_EXIT_INTERVIEW_PROTOCOL.md`](../01_anthropology_linguistics/FERM_ZERO_LLM_VOICE_EXIT_INTERVIEW_PROTOCOL.md)) to public hearings, municipal service audits, and constituent feedback removes BOTH bureaucratic/interviewer leading bias AND generative LLM hallucination/rewriting of citizen testimony.
3. **Paid local civic verification as a `4-8` bit variance pump:** Commercial crawlers cannot inspect local utility ledgers, physical water/air meters, or municipal bylaws. Funding local high schools, community colleges, civic auditors, and citizen scientists to verify local ground truth creates durable, high-value civic work that counters both administrative blindness and passive disengagement.

---

## 3. Direct Call to Action for Political Science & Public Administration

We need political scientists, public-finance auditors, municipal treasurers, statutory lawyers, community-college educators, and IRB/civic-ethics specialists:

| Missing Civic Stratum | Specialist Needed | Concrete Deliverable Under FERM |
|---|---|---|
| **Reconciled sub-national primary accounts** | Public-finance scholars, municipal treasurers, state auditors | Open out-of-sample replication tests extending `MF-P1` across US counties, special districts, water utilities, and pension ledgers. |
| **Physical & regulatory inspection ground truth** | Public-administration researchers, environmental/safety engineers | Pre-registered false-pass bounds comparing archived raw inspection logs against agency summary scores (`Tunnel A` vs `Tunnel B`). |
| **Statutory branch-cut & federalism mapping** | Constitutional/administrative law scholars, policy analysts | Formal inventories of explicit municipal/provincial carve-outs and sunset clauses (`H^1 != 0` institutional branch cuts). |
| **Zero-LLM constituent & citizen-science capture** | Community colleges, high-school civics programs, IRB boards | Offline `Atlas Ears` + classical NLP local constituent testimony & bidirectional civic glossaries returning technical budgets in plain local language. |

## 4. Consent & Privacy Boundary

Citizen testimony and local civic audits require full institutional IRB governance (including UNLV Cayuse review prior to any human-subjects collection), absolute refusal/deletion rights (`consent=False -> 0` extracted bits), and offline local custody before any anonymized summary flag moves up a tier.

- `certifies_zero_unknowns: false`
