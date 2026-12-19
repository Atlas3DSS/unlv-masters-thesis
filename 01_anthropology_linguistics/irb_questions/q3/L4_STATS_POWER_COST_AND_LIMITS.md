[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)

# Q3 Layer 4 — Stats, Power, Cost, and Limits

**Pre-Registered Design and Estimators:** Mixed `2 x 2` ground-truth workshop (`60–75 min`) with **$N = 144$ completers** (`72` first-language [L1] English, `72` English-as-an-Additional-Language [EAL]; enroll **$N_{\text{enroll}} = 172$**, `16.3%` attrition). Between-subjects (`1:1`, stratified by L1/EAL and PRCA-24 tertile): `Rubric-Unexposed` (`n = 72`) vs. `Rubric-Exposed Goodhart-Gamed` (`n = 72`). Within-subjects: each adult writes `1 Human Memo` and `1 Assigned LLM Memo` across `2` prompts, defending each in a blinded `5-min` No-AI probe. Because subjects author both memos, primary ROC-AUC uses **participant-clustered nonparametric ROC variance** (Obuchowski 1997) plus `10,000`-resample cluster bootstrap (asymptotic Hanley-McNeil serves solely as a conservative planning bound).

**Power, Exact Hypergeometric Fisher, and Multiplicity:** Four primary tests — Goodhart correlated AUC (1) Rotating Probe vs. Static Oral Rubric and (2) vs. Text-Only Scorer, (3) Unexposed vs. Exposed AUC decay (`72/72` vs. `72/72`), and (4) EAL vs. L1 false-positive parity across `144` human memos — use **Holm–Bonferroni** (Holm 1979) at familywise $\alpha = 0.05$ (`two-sided` floor $\alpha_{\min} = 0.0125$, plus unadjusted one-sided $\alpha = 0.05$ exact Fisher alarm):
- Goodhart correlated AUC (`0.85 vs. 0.65`, $r = 0.40$, $\alpha = 0.0125$): asymptotic `SE = 0.0442`, **asymptotic power `0.9789`** (`0.8976` at `0.82 vs. 0.65`).
- Independent decay (`0.85 -> 0.65`, $\alpha = 0.0125$): asymptotic `SE = 0.0560`, **asymptotic power `0.8588`**.
- Exact hypergeometric Fisher (`72` vs. `72`, `10%` vs. `30%` FP): **exact power `0.8924`** (one-sided $\alpha = 0.05$), **`0.8261`** (two-sided $\alpha = 0.05$), `0.6440` (Holm `0.0125`), `0.4277` (`10 pp` gap); compound `>10 pp OR Fisher` null false-kill rate is **`3.11%`** ($p = 0.10$) and **`4.13%`** ($p = 0.15$).

**Funding, Budget, and Timeline:**
- *Cost (`60–75 min`, `$20`, zero Prolific fee):* **`$3,440`** via departmental/Graduate College/faculty funds (student-association funds bar cash/gift-card stipends), or **`$1,720`** with `50%` non-owned course credit (`$0` at `100%` credit).
- *Timeline (`9–12` mo w/ overlap):* `2` mo freeze, `1.5–2` mo Expedited review, `4.5–5.5` mo sessions (coding overlaps from mo `5`), `1–2.5` mo audit; `~6–8` hrs committee load.

**What We Cannot Say:** Assigned-role workshops omit real-grade cheating incentives; transcript scoring strips accent bias rather than measuring live unblinded examiner bias. `certifies_zero_unknowns: false`.
**Conditional maybe:** Clearing Goodhart and EAL gates may warrant an Exempt Cat 1 pilot; failure prevents biased rubrics.

[Top Page](../TOP_PAGE_SUMMARY.md) | [L1](L1_QUESTION_AND_STAKES.md) | [L2](L2_ADVERSARIAL_KILL_AND_SEAMS.md) | [L3](L3_UNLV_IRB_AND_BLIND_PROTOCOL.md) | [L4](L4_STATS_POWER_COST_AND_LIMITS.md) | [L5 Appendix](L5_FORENSIC_APPENDIX.md)
