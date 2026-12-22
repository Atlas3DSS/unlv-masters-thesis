# The Monetary Diphthong, Tinbergen's Rule, and One Century of Federal Reserve Governance (1923–2026)

**Track 08 Synthesis — UNLV Interdisciplinary Master's Thesis**  
**Author:** William Tatum (`Atlas3DSS`) | **Date:** `2026-12-22`  
**Epistemic Boundary:** `certifies_zero_unknowns: false`. Every quantitative claim is pinned to public statutory text, audited SEC Form S-1 disclosures, or executable offline verification (`experiments/run_macro_tinbergen_gpu_audit.py`). This monograph does not adjudicate private ledgers, non-public contracts, or legal intent.

---

## 1. Executive Summary: Why Macroeconomics Fails the Exact Same Way as Anthropology and ML

Across Tracks `01` through `07` of this thesis, a single structural failure recurs: global smoothers project heterogeneous local manifolds onto thin aggregate statistics, erasing the local transitions inside the projection kernel $\ker(\Pi)$:

- In **linguistics (`01A`)**, global formant averages erase local phonetic diphthongs (`/aI/`).
- In **visual art (`01B`)**, `336 MB–1.17 GB` production VAEs erase local pixel-space diphthongs inside $\ker(L_{\text{view}})$, forcing `3.81–4.70 bpd` just to close lossless residuals—worse than 1996 `LOCO-I` (`3.726 bpd`) or our `15M` bijective wavelet engine (`3.164 bpd`).
- In **RL belief geometry (`02`/`07`, `response-belief-geometry-layer0`)**, marginal-reward RL erases unrewarded state factors into $\ker(\Pi_R)$ and burns `2B` environment steps re-approximating 1965 Bayes' rule (`13.6 ns/tick` in pure C99).
- In **macroeconomics (`08`)**, aggregate monetary doctrine (`CPI`, `U-3`, short-term policy rate $i_t$) treats heterogeneous local production, silicon/energy physics, and household option value as a single representative agent—asserting universalism without local evidence and burying capital-allocation waste inside $\ker(\Pi_{\text{Fed}})$.

Testing our own macro hypothesis—that the Federal Reserve should expand from a dual mandate to a tripartite efficiency mandate plus a fourth Citizen Dividend mandate—under strict `S = 0` falsification yields a sharp split:

1. **The diagnosis survives:** Section 2A of the **1977 Federal Reserve Reform Act (Pub. L. 95-188)** already contains an explicit productive-capacity clause (*"commensurate with the economy's long run potential to increase production"*), and audited 2024–2026 SEC S-1 filings (`CoreWeave`, `Anthropic`) document acute capital-intensity, 6-year GPU depreciation extensions, customer concentration, and `$895B–$901B` non-cancelable compute commitments.
2. **The single-institution Fed quad-mandate FALSIFIES cold** under **Tinbergen's Rule (1952)** (`rank(J) = 1 < 4` or `2 < 4`), the **Article I monetary-vs-fiscal boundary**, **Goodhart's Law (1975)**, and **Solow's (1956)** real-TFP boundary.
3. **What survives is a 4-Instrument / 2-Institution Architecture** (`rank(J) = 4`, $\det(J) \neq 0$) anchored on a newly formalized 2×2 local primitive: **the Monetary Diphthong**.

---

## 2. The Monetary Diphthong: `(Market Value vs Local Utility) × (Preference vs No Preference)`

Just as a spoken diphthong is the directed transition between local vowel coordinates rather than a flat mean, monetary reality lives in the **transition** across two orthogonal tensions:

1. **Thin Global Exchange Value ($P_{\text{mkt}}$) vs Thick Local Use-Utility ($U_{\text{loc}}$):**
   - *Ancestors:* Richard Cantillon (1755, *Essai*), Adam Smith (1776, *Diamond-Water Paradox*), Carl Menger (1871), Friedrich Hayek (1945, *The Use of Knowledge in Society*).
   - A thin (`ee-nah`) global unit of account ($P_{\text{mkt}}$) is necessary for cross-community trade, exactly as a thin global sparse prior enables cross-cultural exchange in Track 01.
   - Real welfare and productive efficiency live in **local use-utility ($U_{\text{loc}}$)**. When new liquidity enters exclusively at financial asset nodes (Cantillon channel), $P_{\text{mkt}}$ detaches from $U_{\text{loc}}$: balance sheets inflate while physical energy/silicon waste multiplies.
2. **Active Revealed Preference ($\succ$) vs Unpenalized No-Preference / Option Value ($\perp_{\text{hold}}$):**
   - *Ancestors:* John Maynard Keynes (1936, *Liquidity Preference*), Amartya Sen (1977, *Rational Fools*), Avinash Dixit & Robert Pindyck (1994, *Investment Under Uncertainty*).
   - **"No preference" is not apathy—it is the economic right to hold cash, abstain from a bad trade, and wait for verified local signal.**
   - **Deflation Trap (`1930–1933`, Young/Meyer):** Real rates spike (`+9%`), making `no preference` (cash hoarding) dominate `U_loc` (`+3.5%`), starving real production.
   - **Stagflation / ZIRP-TINA Trap (`1970–1979` Burns/Miller; `2010–2021` Bernanke/Powell):** Negative real rates (`-1.8%` to `-4.0%`) **penalize `no preference`**, coercing savers out of neutral holding into speculative leveraged `P_mkt` loops ("There Is No Alternative").
   - **Balanced Regime (`r ≈ r*`, Wicksell 1898 + Prudential Haircuts):** `No preference` is unpenalized (`r_real = +2.0% >= 0`), speculative Cantillon spread collapses, and genuine local production (`U_loc = +3.5%`) wins on merit (`M-T5` PASS).

---

## 3. Empirical Anchor: Audited 2024–2026 SEC S-1 Filings & Layer-0 Tax Offloading (`M-T2`)

Public SEC registration statements supply verifiable accounting numbers without relying on rumor or private leaks:

- **CoreWeave Form S-1 (2024 audited disclosures):**
  - Revenue `$1.92B` (`+737% YoY`) vs GAAP net loss `$863.4M`, investing CapEx `$8.66B`, debt obligations `~$8.0B`, **`62%` revenue concentration in Microsoft** (also listed as a competitor), NVIDIA equity + exclusive GPU supply + circular supplier-customer relationships, and **6-year straight-line GPU depreciation** (extended from 5 years).
  - **S=0 Sensitivity (`M-T2`):** On an `$8.66B` GPU fleet addition, straight-line annual depreciation doubles from **`$1.443B/yr` (6y)** to **`$2.887B/yr` (3y)** or **`$3.464B/yr` (2.5y)**—an unrecognized annual economic gap of **`$1.443B–$2.021B/yr`**. At Year 3, 6-year book value (`$4.33B`, 50% of cost) overstates a 20%-salvage obsolete fleet (`$1.732B`) by **`2.50x`**, implying a **`60.0%` prudential collateral haircut** for lenders holding depreciating silicon as collateral.
- **Anthropic Form S-1 (late-2026 SEC filings):**
  - Revenue `$33.2B` (9M 2026; `$17.0B` Q3 2026), **`$9.86B` Q3 compute spend (`58.0%` of Q3 revenue)**, **`~$895B–$901B`** in non-cancelable multi-year cloud/compute commitments (`AWS $110B+`, `Google $111B+`, `Microsoft $31B+`), alongside `~85%` accounting gross margin and `$4.1B` 9M adjusted non-GAAP operating income (`$72B–$94B` non-cash GAAP mark-to-market derivative adjustments).
  - **Layer-0 Micro-to-Macro Link (`M-T2`):** Paying deterministic 1965–2009 taxes at Layer 0 (`13.6 ns` C99 belief filters, `3.16 bpd` lossless wavelets, `<60 KB` `6-gon` leaves) removes redundant inference/training compute burn: even a `15%–35%` Layer-0 offload on `$9.86B/qtr` saves **`$1.48B–$3.45B/quarter`** (`~$9.86B/yr` at 25%), freeing hyperscale power plants strictly for open frontier work rather than re-computing bottom-layer math.

---

## 4. `S = 0` Falsification of the Quad-Mandate Fed & The Surviving Architecture (`M-T1`, `M-T3`)

| Test | Hypothesis Tested | Measured Result (`run_macro_tinbergen_gpu_audit.py`) | Verdict |
|---|---|---|---|
| **`M-T1` Tinbergen Rank Proof** | Can the Fed hit 4 targets (`inflation`, `employment`, `GPU/CapEx waste`, `citizen dividend`) with `1` rate lever or `2` levers (`i_t + QE`)? | `1-lever`: `rank=1`, irreducible L2 residual **`2.2846`**; forcing `-2.0` GPU waste via `i_t` alone requires **`+5.714 pp`** rate hike, causing **`-3.429 pp`** employment shock. `2-lever`: `rank=2`, residual **`1.4490`**. **`4-instrument / 2-institution`**: `rank=4`, `det(J) = 0.087413`, residual **`0.0`**. | **FALSIFIED for Fed alone; PASS for 4-instrument split** |
| **`M-T2` S-1 Depreciation & Offload** | Does 6-year silicon depreciation materially overstate debt collateral? | `+$1.443B–$2.021B/yr` gap vs 3y/2.5y life; `2.50x` Yr-3 collateral overstatement => **`60.0%` prudential haircut**; `58.0%` Anthropic Q3 compute ratio (`$9.86B/yr` saved at 25% Layer-0 offload). | **CONFIRMED** |
| **`M-T3` Dividend Funding (40 yr)** | Can the Fed fund a Citizen Dividend via balance-sheet monetization without eroding real wages? | **Fed Monetized:** `+4.88%/yr` excess inflation, **`6.72x`** cumulative price level, Year-40 dollar worth **`$0.149`**. **Statutory Sovereign Permanent Fund (3.5% real rule):** **`0.0%`** monetary inflation, Year-40 real dividend **`1.692%` of GDP**, corpus **`46.65%` of GDP**. | **FALSIFIED for Fed printer; PASS for independent SWF** |
| **`M-T4` Century Chair Matrix** | Do all 15 Chairs (`1923–2026`, Crissinger → Warsh) have complete adversarial dossiers? | `15/15` chairs verified (`0` missing). | **PASS** |
| **`M-T5` Monetary Diphthong** | Does `r ≈ r*` + prudential haircut preserve unpenalized `no preference` and route capital to `U_loc`? | `1932` -> `no_preference_hoard`; `1974` & `ZIRP/TINA` -> penalize `no_preference` (`True`), `ZIRP/TINA` routes to `speculative_pmkt`; `Balanced r* + Haircut` -> `no_preference` unpenalized (`False`), routes cleanly to **`local_use_utility`**. | **PASS** |

### Surviving 4-Instrument / 2-Institution Separation (Layer-0 Constitutional Hygiene)
1. **Federal Reserve — Monetary (`i_t`):** Maintain price stability and maximum employment while enforcing Section 2A's *"long-run productive potential"* via non-ZIRP real-rate discipline ($r \approx r^* > 0$) so the `no preference` option state is never taxed into speculative bubbles.
2. **Federal Reserve / Bank Supervisors — Macroprudential (`h_col`):** Apply targeted risk weights and **`~60%` collateral haircuts** to debt backed by rapidly depreciating silicon or circular vendor financing—orthogonal to Main-Street mortgage/small-business rates.
3. **Congress & Treasury — Physical & Accounting Pricing (`tau_phys`):** Enforce marginal-cost grid/water/energy pricing, honest 2.5–3 year silicon tax/GAAP depreciation schedules, and open Layer-0 verification standards in federal procurement.
4. **Independent Statutory Sovereign Permanent Fund (`delta_swf`):** House any **Citizen Compute/Productivity Dividend** outside the Fed (Alaska Permanent Fund / Norway GPFG architecture), funded strictly by real physical/spectrum/excess-rent fiscal inflows with a statutory `3%–4%` real payout ceiling.

---

## 5. Strict `S = 0` Three-Way Institutional Failure Taxonomy (Non-Defamatory Audit Scope)

When multi-hundred-billion-dollar leverage loops, stretched 6-year depreciation schedules, and energy-intensive redundant compute persist in plain sight, external researchers cannot determine private intent from public filings (`certifies_zero_unknowns: false`). Strict scientific and legal discipline separates **three mutually distinct hypotheses** that only statutory authorities can adjudicate:

1. **Doctrinal / Analytical Blindspot (Epistemic Incompetence):** Central-bank DSGE models and standard GAAP schedules treat GPU obsolescence, grid externalities, and local micro-efficiency as exogenous $\ker(\Pi_{\text{Fed}})$ residuals.
2. **Supervisory Forbearance (Institutional Neglect):** Regulators possess existing authority (Section 2A monitoring, bank/shadow-bank leverage supervision, SEC depreciation disclosure review, FERC/PUC marginal-cost tariff enforcement) yet decline to exercise it during an equity boom.
3. **Unverified Incentive, Accounting, or Governance Misconduct (Requires Statutory Examination):** Circular supplier-equity-customer loops and debt-backed depreciation extensions create classic conflict-of-interest risks. External scholars **cannot assert wrongdoing or illegality without subpoenaed contracts and ledgers**; these exact public anomalies justify formal examination by the **SEC Division of Corporation Finance, PCAOB, Federal Reserve Supervision & Regulation, GAO, and Congressional oversight committees**.

---

## 6. One Century of Federal Reserve Chairs (`1923–2026`): Comparative Matrix

Full adversarial dialogues live in [`chairs/01_crissinger.md`](chairs/01_crissinger.md) through [`chairs/15_warsh.md`](chairs/15_warsh.md).

| # | Chair | Tenure | Core Revealed Regime | What Fell Into $\ker(\Pi_{\text{Fed}})$ | Diphthong / Tinbergen Lesson |
|---|---|---|---|---|---|
| 1 | [Daniel R. Crissinger](chairs/01_crissinger.md) | 1923–1927 | Real-Bills credit & international gold coordination | Speculative margin leverage detaching $P_{\text{mkt}}$ from $U_{\text{loc}}$ | Cheap credit without collateral haircuts seeds leverage fragility |
| 2 | [Roy A. Young](chairs/02_young.md) | 1927–1930 | Moral suasion hesitation -> 1929 crash | Non-bank call-money leverage & regional bank solvency | Moral suasion without binding collateral tools fails |
| 3 | [Eugene Meyer](chairs/03_meyer.md) | 1930–1933 | Gold-standard defense during Great Contraction | Local bank clearing & real-economy deflation trap | Extreme positive $r_{\text{real}}$ turns `no preference` into an absorbing black hole |
| 4 | [Eugene R. Black](chairs/04_black.md) | 1933–1934 | Emergency bank-holiday & New Deal transition | Monetary-fiscal institutional boundary | Crisis stabilization requires later re-separation |
| 5 | [Marriner S. Eccles](chairs/05_eccles.md) | 1934–1948 | Banking Act of 1935, WWII Treasury peg, countercyclical demand | Price stability under fiscal dominance | Subordinating the Fed to Treasury funding breaks monetary anchors |
| 6 | [Thomas B. McCabe](chairs/06_mccabe.md) | 1948–1951 | 1951 Treasury-Fed Accord | Transitional friction with executive branch | Monetary independence is prerequisite to credible real rates |
| 7 | [William McChesney Martin](chairs/07_martin.md) | 1951–1970 | "Lean against the wind" / punch-bowl discipline | Late-1960s guns-and-butter fiscal overload | Monetary discipline alone cannot offset unbounded fiscal deficits |
| 8 | [Arthur F. Burns](chairs/08_burns.md) | 1970–1978 | Political capture & cost-push rationalizations | Anchored inflation expectations & saver `no preference` | Politicized central banks destroy purchasing power (`1977 Act` passed in response) |
| 9 | [G. William Miller](chairs/09_miller.md) | 1978–1979 | Accommodating stagflation | Credibility of the nominal anchor | Hesitation against unanchored inflation compounds real-rate pain |
| 10 | [Paul A. Volcker](chairs/10_volcker.md) | 1979–1987 | Hard positive real-rate shock ($r > r^*$) | Severe short-run $U_{\text{loc}}$ / manufacturing unemployment | Positive $r$ purges malinvestment cleanly but proves bluntness of single lever `i_t` |
| 11 | [Alan Greenspan](chairs/11_greenspan.md) | 1987–2006 | Correct IT TFP call vs asymmetric "Greenspan Put" | Shadow-banking & subprime collateral leverage | Observing real TFP beats micromanaging it; ignoring collateral leverage causes 2008 |
| 12 | [Ben S. Bernanke](chairs/12_bernanke.md) | 2006–2014 | 2008 liquidity rescue -> prolonged ZIRP & QE | Cantillon asset inflation & destruction of saver `no preference` | Emergency lender-of-last-resort != permanent ZIRP subsidy |
| 13 | [Janet L. Yellen](chairs/13_yellen.md) | 2014–2018 | Granular labor-slack dashboard & gradual exit | Prolonged duration/venture-capital misallocation | Ultra-slow normalization entrenches TINA capital loops |
| 14 | [Jerome H. Powell](chairs/14_powell.md) | 2018–May 2026 | FAIT, COVID liquidity flood, post-2022 hike, AI CapEx boom | Circular GPU-backed debt, 6y depreciation & grid externalities | Dual-mandate CPI/U-3 blindspot misses industrial capital-efficiency distortion |
| 15 | [Kevin Warsh](chairs/15_warsh.md) | May 2026–present | Post-QE balance-sheet critique & AI productivity $r^*$ thesis | Live test: whether smaller balance sheet pairs with prudential silicon haircuts | Falsifiable in real time: shrinking reserves without collateral hygiene or real-rate discipline leaves $\ker(\Pi_{\text{Fed}})$ intact |

---

## 7. The Missing Behavioral Vector Field: Status, Spite, Embarrassment, Love, and Symmetric U.S. Policy Failures

Standard representative-agent macroeconomics models citizens as scalar consumption maximizers $U(c)$. Real human economies operate inside a thick Geertzian vector field spanning **positional status / relative income** (Veblen 1899; Duesenberry 1949; Hirsch 1976; Frank 1985), **spite and costly fairness punishment** (Güth et al. 1982; Fehr & Schmidt 1999), **embarrassment / reputational shame / surprise**, **greed / avarice**, and **love / kinship solidarity** (Adam Smith 1759 *Theory of Moral Sentiments*; Sen 1977 *Rational Fools*).

Ignoring these local operators inside $\ker(\Pi_{\text{Macro}})$ produces **symmetric empirical failures across both U.S. political poles**:

| Empirical Case (Verified Public Record) | Dominant Ignored Operator | Documented Real-World Cost / Outcome |
|---|---|---|
| **Florida 2011 TANF Drug Testing (HB 353, Gov. Rick Scott)** | **Spite & Moral-Status Policing** | Only **`108/4,086` (`2.6%`)** tested positive (vs `>8%` general population). Florida spent `>$118,000` reimbursing negative tests (net loss `>$45,000` before admin) plus **`>$1M` in legal fees** after the 11th Circuit struck down the law under the Fourth Amendment—spending more money than it saved strictly to purchase status/spite signaling. |
| **1980s Welfare Stigma & Regressive Sin Taxes Over Time** | **Shame, Status, & Fiscal Extraction** | Moralized outlier tropes drove punitive means-testing cliffs and surveillance overhead, while "Pigouvian" sin taxes (tobacco, alcohol, sugar, state lotteries) drifted into **Ramsey-regressive revenue addictions** borne disproportionately by lower-income local households. |
| **Oregon Health Plan (`OHP`) Prioritized List & 2003 `OHP Standard` Cuts (tracked by OSPIRG / OHSU / NIH) + Cover Oregon** | **Universalist Top-Down Flattening & Rationing** | Explicit condition-treatment rationing lines plus 2003 `OHP Standard` monthly premiums, `$50` ER copays, and 6-month lockouts caused **tens of thousands of the poorest, homeless, and mentally ill enrollees to drop off the rolls**, deterring early/preventive care and worsening delayed acute outcomes for vulnerable subgroups inside $\ker(\Pi_{\text{Universal}})$ (later compounded by the 2013 *Cover Oregon* exchange collapse). |
| **Rural Kentucky & Appalachia (Case & Deaton 2015; Rural Hospital Closures; *Stewart v. Azar* 2018)** | **Aggregate-Macro Erasure & Mutual Status Contempt** | National GDP/CPI and ZIRP-era coastal asset booms (`P_mkt`) hid rural industrial collapse, hospital closures, and *Deaths of Despair* (`U_loc` cratering) inside $\ker(\Pi_{\text{National}})$. Federal courts vacated Kentucky's 2018 `Kentucky HEALTH` waiver (*Stewart v. Azar*) after projecting **`~95,000` coverage losses**—illustrating communities simultaneously ignored by capital markets, burdened by red tape, and stigmatized in national status hierarchies. |
| **Purdue Pharma / Sackler Family Adjudicated Opioid Record (`2007` & `2020` DOJ Pleas; *Harrington v. Purdue Pharma*, U.S. Sup. Ct. 2024)** | **Privatized `P_mkt` Extraction + Socialized Mortality (The Causal Bridge From Rural KY to SF)** | **Adjudicated court record:** Purdue Frederick Co. pleaded guilty in **2007** to federal felony misbranding of OxyContin; Purdue Pharma pleaded guilty in **November 2020** (DOJ) to conspiring to defraud the DEA and violating anti-kickback statutes, while individual Sackler owners avoided criminal conviction despite extracting billions prior to Purdue's 2019 Chapter 11 filing. In **June 2024** (*Harrington v. Purdue Pharma L.P.*, 5–4), the U.S. Supreme Court struck down non-consensual third-party bankruptcy releases shielding the Sacklers from civil liability, leading to a revised **`$7.4B`** bipartisan state-AG settlement over 15 years. **Causal arc:** Wave-1 prescription opioid seeding in deindustrialized rural counties (Kentucky/Appalachia) transitioned directly into Wave-2 heroin and Wave-3 illicit synthetic fentanyl—connecting corporate profit extraction straight to both rural *Deaths of Despair* and San Francisco's **`806`** accidental overdose deaths in 2023. |
| **California / San Francisco Open-Air Fentanyl Crisis & Nov 2023 APEC Cleanup (SF DPH / OCME)** | **Permissive Abandonment vs International Embarrassment** | San Francisco recorded an all-time high of **`806` accidental drug overdose deaths in 2023** (`>80%` fentanyl, surpassing 2020's `726`), harming unhoused addicts, working residents, downtown commerce, and U.S. international standing. Ahead of November 2023 APEC (hosting President Xi Jinping and global media), state and city authorities deployed CHP, National Guard, and street-clearing operations overnight—demonstrating that enforcement capacity existed all along, triggered **only when external reputational embarrassment overrode domestic inertia**, followed by rapid reversion once international attention departed. |
| **Pahrump, Nye County, NV (`Nye County Bill No. 2026-11`, Aug 18, 2026) & Newton County, GA (`Stanton Springs`)** | **Ultimatum-Game Costly Rejection ("When the Bottom Feels Exploited, It Vetoes")** | In **Pahrump, NV (Hydrographic Basin 162, `20,000 AFA` perennial yield)**, residents mobilized against the 900-acre **`$18.4B` Manse Technology Campus**, whose developers proposed closed-loop cooling at **`<300 AFA` (`<1.5%` of basin yield)** using owned rights; Nye County Commissioners voted **5–0** to ban data centers permanently (triggering litigation). *Honest `S=0` water-comparison nuance:* three local high-desert golf courses consume roughly `~500–800 AFA` each (`~1,500–2,400 AFA/yr` total, ~`200–300 AF` in a single peak summer month), **but** both **Mountain Falls** (NDEP permits `NS2005509`/`NS2024516`) and **Lake View Executive** (2000 wastewater reuse agreement) irrigate heavily with **treated effluent** rather than raw potable pumping. Meanwhile, in **Newton County, GA**, homeowners near Meta's Stanton Springs campus (e.g., Beverly & Jeff Morris) brought jars of silt-laden well water to Congress and sued (causality disputed by Meta via groundwater studies), and elsewhere grassroots activists blocked data-center bids in favor of local amenities (e.g., pitching an indoor trampoline park). |

### Unifying Thesis Consequence: The Ultimatum Game of Infrastructure & Orthogonal Wedge Splitting
Scalar macroeconomics calls a low-income rural county rejecting an **`$18.4B`** capital buildout over `<1.5%` of basin yield "irrational." **Geertzian Topological Studies + Ultimatum-Game economics (`Güth et al. 1982`; `Fehr & Schmidt 1999`) show it is rational costly rejection:** when outside capital offers zero independently verifiable Layer-0 telemetry, zero enforceable groundwater/grid protection, and zero direct local equity/dividend while local residents absorb tail risk and cultural contempt, communities gladly destroy nominal surplus (`$18.4B`) rather than accept an asymmetric extraction deal.

Worse, classical political economy demonstrates why communities sharing the **exact same bottom-layer economic coordinate** (rural Nevada, rural Georgia, rural Appalachia, working-poor urban neighborhoods) rarely coalesce: **multidimensional issue bundling and positional-status wedges** (*W. E. B. Du Bois 1935* "psychological wage"; *John Roemer 1998* *Why the Poor Do Not Expropriate the Rich*; *Alesina, Baqir & Easterly 1999* *Public Goods and Ethnic Divisions*) project shared economic grievances onto orthogonal surface identity axes (`racial`, `regional`, `urban-vs-rural`, `red-vs-blue`), pitting structurally identical communities against one another over status and spite while leaving the underlying extraction manifold untouched.

Whether a regime fails through **unaccountable rent-extracting capitalism** (Purdue Pharma's privatized profits and socialized Wave 1–3 opioid/fentanyl mortality; circular debt-backed leverage shielded from loss), **centralized command collectivism** (socialist/communist central planning erasing Hayekian local knowledge and forcing catastrophic quota failure), **punitive spite** (Florida 2011), **top-down universalist rationing** (Oregon 2003), **aggregate-mean erasure** (rural Kentucky/Appalachia), **permissive neglect broken only by diplomatic embarrassment** (San Francisco APEC 2023), or **top-down infrastructure imposition triggering rural Ultimatum-Game vetoes** (Pahrump Basin 162 / Newton County GA), **every unaccountable `-ism` kills through the exact same mathematical defect across all eight tracks of this thesis: replacing thick local priors, verified bottom-layer physics, enforceable liability, and shared local stakes with thin global universalisms that carry zero local accountability.**

