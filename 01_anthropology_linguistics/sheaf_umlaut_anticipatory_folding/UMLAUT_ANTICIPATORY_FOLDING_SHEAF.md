# Germanic i-Umlaut as Anticipatory Subspace Folding, Suffix Peeling, and Zero-Multiplier Hardware Switching

**Track:** UNLV Anthropology & Linguistics — Sub-Track `01A` (Linguistics & Textual Strata)  
**Scope:** Minor leaf paper, six-layer digest (`L0`–`L5`), verified PhD lineage, and executable formalization (`UM-T1..UM-T6`; `certifies_zero_unknowns = false`).  
**Verification Artifacts:**
- Verifier: [`experiments/verify_umlaut_folding_sheaf.py`](experiments/verify_umlaut_folding_sheaf.py)
- RTL & Exhaustive Testbench: [`rtl/flea_umlaut_fold_op.v`](rtl/flea_umlaut_fold_op.v) · [`rtl/tb_flea_umlaut_fold_op.v`](rtl/tb_flea_umlaut_fold_op.v)
- Machine-Readable Results: [`results/umlaut_folding_results.json`](results/umlaut_folding_results.json)

---

## 1. Headline Results (`UM-T1..UM-T6`)

Germanic `i`-Umlaut (*Haus -> Häuser*, *Maus -> Mäuse*, *laufen -> läuft*, *mouse -> mice*) is not an inserted infix. It is a two-stage channel transformation: (1) anticipatory coarticulation folds a downstream high-front boundary marker (`-i`, `-ir`, `-iz`) backward into an orthogonal internal vowel/diphthong trajectory (`au [aʊ] -> äu [ɔʏ]`), and (2) phonological erosion peels the trailing suffix to schwa or zero bytes once the internal shift carries the grammatical distinction alone. Formalizing that mechanism across fractionalized `SO(2)` subspaces, nested variable-density cube maps, and zero-multiplier combinational Verilog yields six verified gates and two hard failure walls.

| Gate | Domain Tested | Measured Result | Failure Wall / Guardrail | Pass |
|---|---|---|---|---|
| **`UM-T1`** | 24 attested Germanic paradigms (18 foldable back/diphthong, 6 saturated front) | English zero-suffix plurals carry 1 plural bit at **`-0.333` chars** mean length delta (`0` trailing suffix bytes); saturated German front stems (`Stein, Kind, Fisch, Tier, Berg, Weg`) require **`+1.167` chars** mean explicit suffix | Naive peel on saturated front stems yields **`100.0%` (`6/6`)** homophonic merger | `PASS` |
| **`UM-T2`** | Fractionalized `SO(2)` Givens folding (`200` trials, `d_flat=8`, `4` orthogonal diphthong pairs) | `4` peeled boundary bits recovered at **`100.0%`** with **`0`** trailing suffix tokens, **`0.00e+00`** RMSNorm bleed on `S_flat`, **`0.00e+00`** norm drift, **`Toggle-OFF = 0.0`** | Requires orthogonal fiber allocation (`F_⊥ ⊥ S_flat`); non-orthogonal folding corrupts stem coordinates | `PASS` |
| **`UM-T3`** | 6-face nested variable-density cube map (`1,536` patches: `1,152` foldable coarse + `384` saturated curved) | Cuts lens-pointer overhead from **`3,072` bits** to **`864` bits** (**`71.88%`** saved, `2,208` bits net) with **`0` bytes** duplicate trunk weights and **`0`** silent lens misswitches | Saturated high-curvature patches (`25%`) retain explicit 2-bit trailing lens pointers | `PASS` |
| **`UM-T4`** | `flea_umlaut_fold_op.v` exhaustive `512`-vector Icarus Verilog == Python + Yosys `0.33` | **`512/512`** bit-exact parity (`checksum = 502128`), **`0`** Toggle-OFF / stem-bleed / merger-escape violations; **`8 SB_LUT4`**, **`18` CMOS-2 gates**, **`0` flip-flops**, **`0` hardware multipliers** | Pure 1-cycle combinational opcode (`96` peels, `96` saturation guards, `48` opacity alarms) | `PASS` |
| **`UM-T5`** | **Failure Wall #1:** Fiber capacity cliff (`C = 6` bits forced into `k = 4` fiber capacity) | Naive peeling loses **`48/64` (`75.0%`)** states to unrecoverable pigeonhole collision | Fail-closed saturation guard holds explicit suffix whenever `C > k`: **`0`** silent mergers | `PASS` |
| **`UM-T6`** | **Failure Wall #2:** Diachronic opacity (Kiparsky 1968; Ohala 1981) on `6` zero-suffix English pairs | Surface-only flat rule learner recovers **`0/6` (`0.0%`)** of the eroded `-i` trigger | External Verified Ledger provenance (`PGmc *-iz`) recovers **`6/6` (`100.0%`)** | `PASS` |

---

## 2. Six-Layer Digest (`L0`–`L5`)

### `L0` — One-Sentence Mechanism
Germanic `i`-Umlaut is downstream boundary context folding backward into an internal vowel trajectory (`au -> äu`) so the original trailing suffix can peel off to zero bytes without altering the consonant stem—provided the vowel slot is not already saturated and external memory keeps the historical rule.

### `L1` — Plain Language
English speakers often perceive *Haus / Häuser* or *Maus / Mäuse* as if German spliced an infix inside the root. Historically, no morpheme was inserted into the middle of the word:
1. Old High German marked plurals and verbs with trailing suffixes containing a high front `/i/` (*huus-ir*, *muus-i*, *hloufit*, Proto-Germanic *\*muus-iz*, *\*foot-iz*).
2. Speakers anticipated the tongue position for that upcoming `/i/` early while pronouncing the root vowel, pulling back vowels and diphthongs forward (*a -> ä*, *o -> ö*, *u -> ü*, *au [aʊ] -> äu [ɔʏ]*).
3. Centuries later, unstressed final syllables wore down to schwa (`-e`) or disappeared completely (*mouse -> mice*, *foot -> feet*, *man -> men*). The internal vowel shift stayed behind and took over the grammatical job at zero extra suffix cost.
4. When the stem vowel was already fronted (*Stein / Steine*, *Fisch / Fische*, *Kind / Kinder*), no forward shift was available. Dropping the suffix there collapses singular and plural into the same word, so those stems had to keep explicit suffixes.

### `L2` — Linguistic Taxonomy (Separating Four Distinct Germanic Mechanisms)
Treating every root-internal alternation as one mechanism conflates four historically separate processes:
1. **Germanic `i`-Umlaut (regressive anticipatory folding + suffix peeling):** Phonologically triggered by a following `/i, j/` across the right boundary (*Haus/Häuser*, *Maus/Mäuse*, *laufen/läuft*, *mouse/mice*, *foot/feet*). Phonologized only when the conditioning suffix eroded (Twaddell 1938; Ohala 1981; Hyman 1976; Salmons 2012).
2. **Indo-European Ablaut / Apophony (strong-verb stem gradation):** Root-internal vowel and diphthong alternations (*beißen / biss / gebissen*, *fliegen / flog / geflogen*, *singen / sang / gesungen*) inherited from Proto-Indo-European pitch-accent shifts (Grimm 1819; Saussure 1879). Not caused by a lost `-i` suffix.
3. **German Compound Interfixes (*Fugenlaute*):** Linking elements (*-s-*, *-n-*, *-en-*, *-er-*) sitting *between* two roots (*Arbeitsplatz*, *Kinderbuch*, *Häuserblock*), descended from genitive or plural case endings rather than vowel infixes—though *-er-* triggers `i`-Umlaut on the left stem (*Haus -> Häuserblock*).
4. **True Infixes:** Actual morphemes spliced inside a root, such as the Proto-Indo-European nasal infix `*-n-` preserved in English *sta-n-d / stood* and Latin *vi-n-co / vici*, or active Austronesian syllable-internal infixes (Tagalog *-um-* in *sulat -> s-um-ulat*).

### `L3` — Formal Model: Holographic Subspace Folding, Fractionalized `SO(2)` Fibers, and Nested Cube Maps
Let a representation decompose as an orthogonal direct sum:
$$x = (x_{\mathrm{flat}},\, f_\perp) \in S_{\mathrm{flat}} \oplus F_\perp, \qquad S_{\mathrm{flat}} \perp F_\perp,$$
where $S_{\mathrm{flat}} \in \mathbb{R}^{d_{\mathrm{flat}}}$ carries the stem identity (consonant skeleton or base manifold coordinates) and $F_\perp = \bigoplus_{j=1}^{k} \mathbb{R}^2$ holds $k$ orthogonal 2D diphthong fibers initialized at unit carriers $(1, 0)$.

1. **Anticipatory `SO(2)` Fold Operator (`OP_UMLAUT_FOLD`):** Given a downstream boundary/lens tag $b = (b_1, \dots, b_k) \in \{0,1\}^k$ and saturation indicator $\sigma \in \{0,1\}$:
   - If $\sigma = 0$ and $b \neq 0$, apply a block-diagonal Givens rotation $R(\theta_j) \in SO(2)$ with $\theta_j = \frac{\pi}{2} b_j$ strictly inside $F_\perp$, leaving $x_{\mathrm{flat}}$ untouched, and emit `suffix_peeled = 1` (removing the trailing boundary token).
   - Because each $R(\theta_j)$ is orthogonal, $\|R(\theta_j) f_j\|_2^2 = \|f_j\|_2^2$ identically, so the global RMSNorm denominator $\mathrm{RMS}(x)$ is bit-invariant. In `UM-T2` (`200` trials, `d_flat=8`, `k=4`), maximum bleed onto normalized $S_{\mathrm{flat}}$ coordinates is **`0.00e+00`**, norm drift is **`0.00e+00`**, `Toggle-OFF` difference is **`0.0`**, and peeled-bit recovery is **`100.0%`** at **`0`** trailing tokens.
2. **Nested Variable-Density Cube Maps and Achromatic Lens Switching (`UM-T3`):**
   - In a 6-face nested cube map (`1,536` patches across 6 faces), each coarse face tile selects among four child-lens actions (`00=S_stay`, `01=M_zoom`, `10=L_deep`, `11=seam_cut`) without duplicating full multi-scale trunks.
   - Live silicon evidence on Hutter compression (`W10-24C`, 3-tier `S/M/L` Trifocal Cartologist on V100) showed that stacking unshared trunks (`S+M 3.98 MB`, `M+L 7.49 MB`, `S+M+L 8.75 MB`) lowered raw payload entropy to `1.15395 bpb` (`-1.92 MB`) yet **lost net MDL** (`150.80 / 151.74 / 153.10 MB` vs `150.63 MB` single-tier `M_d192`) because duplicate trunk weights cost `+4.77` to `+6.02 MB`.
   - Folding the 2-bit child-lens switch into the orthogonal tangent fiber of foldable coarse patches (`1,152 / 1,536 = 75%`) and retaining explicit 2-bit trailing pointers only on saturated high-curvature patches (`384 / 1,536 = 25%`) plus a 1-bit saturation flag per 16-patch tile (`96` bits) reduces pointer headers from **`3,072` bits** to **`864` bits** (**`71.88%` reduction**) at **`0` bytes** of duplicate trunk weights and **`0`** silent lens misswitches.

### `L4` — Runtime Ephemeral Compute: Zero-Multiplier Verilog Opcode & Pluto–Charon Dyad Integration
The combinational hardware block [`rtl/flea_umlaut_fold_op.v`](rtl/flea_umlaut_fold_op.v) implements `OP_UMLAUT_FOLD / OP_UMLAUT_PEEL` as a 1-cycle zero-multiplier gate:
- **Inputs:** `toggle_enable` (`1b`), `stem_code[3:0]` (`S_flat`), `stem_saturated` (`1b`), `suffix_tag[1:0]` (downstream boundary / lens tag), `vl_ledger_known` (`1b`, external Verified Ledger rule-provenance flag).
- **Outputs:** `out_stem[3:0]` (wired directly to `stem_code`, enforcing `0` bleed), `out_fiber[1:0]`, `suffix_peeled`, `keep_suffix`, `opacity_alarm`, and 2-bit `op_status` (`00=BYPASS/NO_SUFFIX`, `01=OPAQUE_PEEL_WARN`, `10=FOLDED_PEELED`, `11=SATURATED_MERGER_GUARD`).
- **Synthesis & Verification (`UM-T4`):** Exhaustive `512`-vector Icarus Verilog simulation matches Python (`checksum = 502128`, `0` Toggle-OFF violations, `0` stem-bleed violations, `0` merger escapes, `96` peels, `96` saturation guards, `48` opacity alarms). Yosys `0.33` synthesizes the unit to **`8 SB_LUT4`** (`0.15%` of a Lattice iCE40-UP5K), **`18` CMOS-2 gates**, **`0` flip-flops**, and **`0` hardware multipliers**.
- **Composition with Ephemeral Runtime Stacks (Pluto–Charon Dyad & Baton-Style Workflows):**
  - Ephemeral in-context or procedural rules (`Baton`-style task transitions, conditional focal-lens stacks, or `Cartographer–Drafter` projection choices) do not need to persist as trailing text headers on every step when an orthogonal fiber is free (`stem_saturated = 0`).
  - The opcode folds the rule bit into the active orthogonal fiber and emits `opacity_alarm = 1` whenever a peel executes without a backing row in the external **Verified Ledger** barycenter (`Pluto–Charon` architecture, `hubbles-imax` `exp21`), guaranteeing that compressed runtime state never loses audit provenance.

### `L5` — Honest `S=0` Failure Walls (Where Anticipatory Folding Breaks)
1. **Wall #1 — Channel-Capacity & Saturation Merger Cliff (`UM-T1`, `UM-T5`):**
   An orthogonal fiber of capacity $k$ bits can absorb at most $k$ downstream boundary bits. Attempting to peel $C = 6$ boundary bits into $k = 4$ fiber bits without a saturation guard collapses **`48 / 64` (`75.0%`)** of distinct states into unrecoverable homophonic collisions—the formal equivalent of dropping `-e` on already-fronted German stems (*Stein/Steine*, `100%` merger in `UM-T1`). The fail-closed Belnap `(1,1)` saturation guard refuses the peel and keeps the explicit trailing suffix (`0` silent mergers).
2. **Wall #2 — Diachronic Opacity (`UM-T6`, Kiparsky 1968; Ohala 1981):**
   Once `-i` erodes completely to `0` bytes (*mice, lice, feet, geese, teeth, men*), the historical conditioning environment vanishes from surface text. A surface-only flat rule learner observing only `(sg, pl)` recovers **`0 / 6` (`0.0%`)** of the triggering rule—the exact structural reason learners memorize *mouse/mice* as an irregular exception and why ephemeral runtime peeling requires an external Verified Ledger (`6 / 6 = 100.0%` provenance recovery) to stay reversible.
3. **Wall #3 — Unshared Multi-Scale Trunk Tax (`W10-24C`):**
   Folding focal pointers saves header bits (`71.88%` in `UM-T3`) only when child lenses share a single base trunk. Duplicating full model weights per focal level cancels pointer savings in net MDL.

---

## 3. Verified PhD Lineage & UNLV Faculty Roster

### 3.1 UNLV Faculty Pathway (Anthropology + World Languages & Cultures)
At UNLV, the Department of Anthropology centers on archaeology, bioanthropology, and sociocultural ethnography, whereas formal linguistics, German studies, historical linguistics, and phonology are housed in the **Department of World Languages & Cultures (WLC)**. Cross-unit committee supervision linking Anthropology (`FERM` Track `01`) with WLC covers both the ethnographic/methodological core and the formal German/phonological mechanics:

- **Matthew Childs, Ph.D.** (University of Washington) — UNLV WLC; German Studies, German cultural history, and AI applications in language pedagogy.
- **Kathleen Callahan, Ph.D.** (University of Virginia) — UNLV WLC; German language and literature.
- **Margarita Jara, Ph.D.** (University of Pittsburgh) — UNLV WLC; Hispanic linguistics, phonetics/phonology, sociolinguistics, and dialectology.
- **Deborah Arteaga, Ph.D.** (University of Washington) — UNLV WLC; historical linguistics, diachronic Romance syntax, and morphosyntactic change.
- **Germán Negrón Rivera, Ph.D.** (University of Pittsburgh) — UNLV WLC; linguistics and language ideologies.
- **Mayumi Ajioka, Ph.D.** (UCLA) — UNLV WLC; functional and applied linguistics.

### 3.2 Foundational Pre-2009 Ancestors (Prior Art First)
- **Jacob Grimm (1819, *Deutsche Grammatik*):** First systematic formulation of Germanic sound laws, *Umlaut*, and *Ablaut* as distinct diachronic mechanisms.
- **Ferdinand de Saussure (1879, *Mémoire sur le système primitif des voyelles dans les langues indo-européennes*):** Structural formalization of PIE vocalic alternation (*Ablaut*) and laryngeal coefficients.
- **Roman Jakobson (1931, *Prinzipien der historischen Phonologie*):** Structuralist framing of phonologization, transphonologization, and dephonologization across diachronic splits.
- **W. Freeman Twaddell (1938, *"A Note on Old High German Umlaut"*, *Monatshefte*):** Classic proof that Old High German `i`-Umlaut originated as sub-phonemic anticipatory allophony and became phonemic only when the conditioning `-i` suffix reduced or dropped.
- **Paul Kiparsky (1968, 1973, 2000; Stanford University, Ph.D. MIT):** Formalization of rule ordering, phonological **opacity** (counterbleeding / counterfeeding), secondary split, and stratal phonology explaining why eroded triggers leave opaque alternations behind.
- **Larry M. Hyman (1976, 2013; UC Berkeley, Ph.D. UCLA):** Formal theory of **phonologization**—how intrinsic phonetic coarticulation is reanalyzed as extrinsic phonological grammar.
- **John J. Ohala (1981, 1993; UC Berkeley, Ph.D. UCLA):** Listener-oriented theory of sound change showing how hypo-correction (failing to undo anticipatory coarticulation when a trigger weakens) drives permanent umlaut phonologization.
- **Joseph Salmons** (University of Wisconsin–Madison, Ph.D. UT Austin), **Gregory K. Iverson**, and **Robert B. Howell** (1994–2012, Wisconsin School of Germanic historical phonology): Gradual phonetic-to-phonological models of Germanic `i`-Umlaut and prosodic conditioning.
- **Richard Wiese** (Philipps-Universität Marburg; *The Phonology of German*, 1996): Comprehensive formal phonology of modern German umlaut, floating features, and *Fugenlaute* morphology.
- **John Goldsmith** (University of Chicago, Ph.D. MIT): Autosegmental phonology (1976 — floating vocalic features as orthogonal tiers) and Minimum Description Length (MDL) computational morphology (*Linguistica*, 2001).

### 3.3 Contemporary PhDs in Contrastive Hierarchy & Information-Theoretic Morphology
- **B. Elan Dresher** (University of Toronto, Ph.D. UMass Amherst): Contrastive Hierarchy Theory—why only contrastively active vowel features undergo or block phonological processes (directly mirroring the saturation bit `stem_saturated`).
- **Elizabeth Hume** (Ph.D. Cornell University): Information-theoretic models of predictability, entropy, and phonological change.
- **Ryan Cotterell** (ETH Zürich, Ph.D. Johns Hopkins University): Information-theoretic computational morphology, paradigm entropy, and inflectional complexity.
- **Richard Futrell** (UC Irvine, Ph.D. MIT): Information locality, dependency length minimization, and noisy-channel language processing.
- **Kyle Mahowald** (UT Austin, Ph.D. MIT): Efficient communication, morphological compression, and quantitative linguistics.

---

## 4. Offline Verification

```bash
python3 -B 01_anthropology_linguistics/sheaf_umlaut_anticipatory_folding/experiments/verify_umlaut_folding_sheaf.py
```

Or through the repository integrity target:

```bash
make verify-umlaut
make verify
```

*Scope notice:* `certifies_zero_unknowns = false`. Results are verified strictly on the pinned 24-paradigm Germanic table, the deterministic `200`-trial `SO(2)` Givens harness, the `1,536`-patch nested cube-map accounting test, and exhaustive `512`-vector Icarus Verilog + Yosys `0.33` synthesis. Empirical cross-language corpus scaling beyond Germanic requires dedicated pre-registered tests.
