[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)

# Q3 Layer 5 — Forensic Appendix (Machine-Auditable Evidence)

## 1. Primary-Source Bibliography (Verified, 1–12)

1. Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90.
2. Dawson, P., Bearman, M., Dollinger, M., & Boud, D. (2024). Validity matters more than cheating. *Assessment & Evaluation in Higher Education*, 49(7), 1005–1016.
3. DeLong, E. R., DeLong, D. M., & Clarke-Pearson, D. L. (1988). Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach. *Biometrics*, 44(3), 837–845.
4. Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
5. Krippendorff, K. (2004). Reliability in Content Analysis: Some Common Misconceptions and Recommendations. *Human Communication Research*, 30(3), 411–433; and (2011) *Computing Krippendorff's Alpha-Reliability*.
6. Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, 4(7), 100779.
7. McCroskey, J. C. (1982). *An Introduction to Rhetorical Communication* (4th ed., PRCA-24 Personal Report of Communication Apprehension). Englewood Cliffs, NJ: Prentice-Hall.
8. Obuchowski, N. A. (1997). Nonparametric analysis of clustered ROC curve data. *Biometrics*, 53(2), 567–578.
9. Sotiriadou, P., Logan, D., Daly, A., & Guest, R. (2020). The Role of Authentic Assessment to Preserve Academic Integrity and Promote Skill Development and Employability. *Studies in Higher Education*, 45(11), 2132–2148.
10. Strathern, M. (1997). 'Improving ratings': audit in the British University system. *European Review*, 5(3), 305–321.
11. Ward, M., O'Riordan, F., Logan-Fleming, D., Cooke, D., Concannon-Gibney, T., Efthymiou, M., & Watkins, N. (2024). Interactive oral assessment case studies: An innovative, academically rigorous, authentic assessment approach. *Innovations in Education and Teaching International*, 61(5), 930–947.
12. Weber-Wulff, D., Anohina-Naumeca, A., Bjelobaba, S., Foltýnek, T., Guerrero-Dib, J., Popoola, O., Šigut, P., & Waddington, L. (2023). Testing of detection tools for AI-generated text. *International Journal for Educational Integrity*, 19(1), 26.

## 2. Exact UNLV ORI-HS, 45 CFR 46, and FERPA Regulatory Clauses

- **Why Live Graded Classroom Deployment Was Killed:** `45 CFR 46.104(d)(1)` disqualifies educational research likely to adversely impact learning or educator assessment; `FERPA (20 U.S.C. § 1232g; 34 CFR Part 99)` protects personally identifiable student records; `45 CFR 46.104(d)(2)(ii)` disqualifies exemption when disclosure threatens educational standing/reputation; UNLV own-student policies bar coercive instructor recruitment and require neutral recruiting, instructor blinding until grades post, and equivalent non-research extra-credit alternatives.
- **Primary IRB Pathway — 45 CFR 46.110 Expedited Categories 6 & 7:** Category 6 (voice/digital recordings for research) and Category 7 (perception, cognition, language, communication, human factors). Elevated to primary because a `60–75 minute` multi-memo + two-defense workshop with voice recording may exceed UNLV ORI-HS's informal brevity threshold for Exempt Category 3.
- **Secondary IRB Pathway — 45 CFR 46.104(d)(3)(i)(C) + 45 CFR 46.111(a)(7):** Exempt Category 3 with Limited IRB Review if ORI-HS determines the `60–75 minute` non-graded adult workshop qualifies as a brief benign behavioral intervention with verified confidentiality safeguards.
- **UNLV PI Eligibility & Funding Rules:** Active PI-eligible permanent `>= 50%` FTE UNLV faculty advisor (Anthropology or Educational Psychology; non-automatic appointments require written exception via `PIE@unlv.edu`) serves as PI in **Cayuse IRB**; student is Student Investigator; `3-year` CITI current. UNLV GPSA Sponsorship Operating Policy bars direct cash and gift-card participant incentives; stipends (`$20`/subject for `60–75 min`, zero Prolific fee since run live on campus/Zoom) use departmental/Graduate College/faculty startup funds (`$3,440` full paid; `$1,720` with `50%` non-owned course extra-credit alternatives; `$0` if `100%` non-coercive course credit / SONA).

## 3. Session Timing Breakdown (`60–75 min`, Eliminating EAL Time-Crunch)

- `10 min`: Informed consent confirmation + baseline PRCA-24 questionnaire (`24` items) + brief instructions.
- `20 min`: Genuine Human-Written analytical memo (`300–400` words, No-AI browser lock; sufficient drafting margin for EAL writers).
- `15 min`: Assigned LLM-Outsourced memo (`300–400` words; Goodhart arm explicitly provided the static weak-seam rubric + LLM prompt coaching).
- `15 min`: Two `5-minute` blinded No-AI oral/whiteboard defenses (one per memo, counterbalanced order) plus `5 min` transition/whiteboard capture.
- `5–10 min`: Debriefing and compensation sign-off. Total: `65–70 min` (`60–75 min` window).

## 4. Exact Step-by-Step Power Arithmetic & Clustered ROC / Exact Fisher Proof (Pure Python)

- **Design:** Mixed `2 x 2` randomized ground-truth protocol (`N = 144` completers: `72` L1-English, `72` EAL; `N_enroll = 172` [`43`/stratum, `16.28%` attrition buffer]). Between-subjects (`1:1`, stratified by L1/EAL and PRCA-24 tertile): `Rubric-Unexposed` (`n = 72`: `36` L1, `36` EAL) vs. `Rubric-Exposed Goodhart-Gamed` (`n = 72`: `36` L1, `36` EAL). Within-subjects (counterbalanced across `2` prompts): every subject authors `1 Human Memo` (`n_neg = 72`/arm; `144` total = `72` L1 + `72` EAL) and `1 Assigned LLM Memo` (`n_pos = 72`/arm).
- **Multiplicity:** `4` primary tests under Holm–Bonferroni (1979) at familywise $\alpha = 0.05$ (`two-sided` step-1 floor $\alpha_{\min} = 0.05 / 4 = 0.0125$, `z_crit = 2.4977`), plus unadjusted one-sided exact Fisher safety parity gate ($\alpha = 0.05$).
- **Primary ROC Estimator (Participant-Clustered):** Because each subject contributes both a positive (LLM) and negative (Human) memo, primary AUC inference uses **Obuchowski (1997)** nonparametric clustered ROC variance paired with `10,000`-resample participant-cluster bootstrap. Asymptotic Hanley-McNeil variance is used strictly as a conservative planning upper bound when within-speaker correlation `rho_within >= 0` (since positive pairing reduces `Var(S_pos - S_neg)`).
- **Asymptotic Hanley-McNeil Planning Formulas (`Q1 = A/(2-A)`, `Q2 = 2*A^2/(1+A)`):**
  - *Primary `n_arm = 72` (`N = 144`):* `Var(0.85) = 0.001055`, `Var(0.65) = 0.002079`.
  - *Test 1 & Test 2 (Goodhart-arm correlated AUC, `72/72`, `r = 0.40`, $\alpha = 0.0125$):* `0.85 vs. 0.65` -> `SE_diff = 0.04415`, `z = 4.530`, **asymptotic power `= 0.9789`**. Tighter sensitivity `0.82 vs. 0.65` -> `SE_diff = 0.04515`, `z = 3.765`, **asymptotic power `= 0.8976`**.
  - *Test 3 (Independent Unexposed vs. Exposed Goodhart decay, `72/72` vs. `72/72`, `r = 0`, $\alpha = 0.0125$):* `0.85 -> 0.65` -> `SE_ind = 0.05598`, `z = 3.573`, **asymptotic power `= 0.8588`**.
  - *Reference `n_arm = 64` (`N = 128`) benchmark check:* `Var(0.85) = 0.001188`, `Var(0.65) = 0.002341`, `SE_corr(0.85 vs. 0.65) = 0.04685` (asymptotic power `= 0.9617`), `SE_ind = 0.05941` (asymptotic power `= 0.8076`).
- **Test 4 (Exact Hypergeometric Fisher's Exact Test across all `144` human memos: `72` L1 vs. `72` EAL):**
  - Exact bivariate binomial sum over all `(k_L1, k_EAL)` in `{0..72}^2` (pure Python, zero normal approximation):
  - Power to detect a `20 pp` penalty (`p_L1 = 0.10` vs. `p_EAL = 0.30`): **one-sided $\alpha = 0.05$ = `0.8924`**, **two-sided $\alpha = 0.05$ = `0.8261`**, two-sided Holm $\alpha = 0.0125$ = **`0.6440`**.
  - Power to detect a `10 pp` penalty (`0.10` vs. `0.20`, one-sided $\alpha = 0.05$): **`0.4277`** (explicitly acknowledged as lower-powered for small `10 pp` gaps, which is why the point-estimate guard `> 10 pp` accompanies Fisher).
  - Exact Null False-Kill Rate of compound rule (`(p_hat_EAL - p_hat_L1) > 0.10 OR one-sided Fisher p < 0.05`): under `H0: p_L1 = p_EAL = 0.10`, compound null kill rate = **`0.0311`** (`Fisher-only = 0.0304`); under `H0: p_L1 = p_EAL = 0.15`, compound null kill rate = **`0.0413`** (`Fisher-only = 0.0306`). Both remain strictly below `5%`.
  - *(For comparison at smaller `n_g = 64`: exact Fisher `0.10 vs. 0.30` is `0.8589` one-sided $\alpha = 0.05$, `0.7668` two-sided $\alpha = 0.05$, `0.5718` Holm `0.0125`; `10 pp` gap `0.3969`; compound null kill rate `0.0327` at `p = 0.10` and `0.0536` at `p = 0.15` — motivating the upgrade to `N = 144`.)*

## 5. Timeline Reconciliation (`9–12 Months`, Explicit Overlap)

- Months `1–2` (`2.0 mo`): Freeze deterministic weak-seam extractor, rubric bank, and matched prompts; prepare Cayuse Expedited packet.
- Months `2.5–4` (`1.5–2.0 mo`): UNLV ORI-HS Expedited Cat 6 & 7 review and research-assistant blinding rehearsal.
- Months `4.5–9.5` (`4.5–5.5 mo`): Run `172` enrolled `60–75 min` sessions (`~7–9` sessions/week); **concurrent** verbatim de-identified transcription, audio destruction (`<= 7` days/session), and blinded dual rating (`Krippendorff's alpha >= 0.80`) begin in Month `5`.
- Months `9.5–12` (`1.0–2.5 mo`): Independent pre-unblinding audit, Obuchowski clustered ROC + exact Fisher analysis, and thesis chapter defense. Total calendar span: **`9–12` months**.
- **Boundary Flag:** `certifies_zero_unknowns: false`.

[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)
