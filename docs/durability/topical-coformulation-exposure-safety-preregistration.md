# Pre-Registration: Topical Co-Formulation Flux, Viable-Epidermis Margin, Cutaneous Enzyme Expression & Real-World openFDA Safety Audit (`PREREG-TOPICAL-COFORMULATION-EXPOSURE-SAFETY-2026-V1`)

- **Protocol ID:** `PREREG-TOPICAL-COFORMULATION-EXPOSURE-SAFETY-2026-V1`
- **Seal Number:** 34
- **License:** Apache-2.0 (`ChEMBL 37` biochemical annotations carry `CC BY-SA 3.0` attribution; US FDA openFDA labels & FAERS counts are US Government public domain)
- **Causal-Ladder Ceiling:** Strictly below `perturbation_in_vitro` (computational biopharmaceutics, public human skin transcriptomics, and spontaneous pharmacovigilance; never clinical efficacy or validated formulation stability)
- **Date Sealed (UTC):** `2026-12-25`

---

## 1. Scientific Motivation

Seals #31–#33 and the `VAL-NICHE-2026-V1` wet-lab Statement of Work isolated FDA-approved, `KIT`-clean small-molecule add-on hypotheses intended to pair with a sub-maximal topical **`RUXOLITINIB`** (`JAK1/JAK2`) backbone:
- **Immune `JAK1`-escape leads (Seal #32):** **`MAVORIXAFOR`** (`CXCR4`, 22.9 nM, Tier A) and **`MARAVIROC`** (`CCR5`, 1.29 nM, Tier B).
- **Melanocyte `TROPHIC_5g` receptor-rescue leads (Seal #33):** **`ROFLUMILAST`** (`PDE4B/D`, 0.69 nM), **`NETARSUDIL`** (`ROCK1/2`, 17.8 nM), and **`VILAZODONE`** (`HTR1A`, 0.40 nM).

Before allocating Stage 2 (3D pigmented epidermis `MEL-300-B` LC-MS/MS permeation) or Stage 3 (*ex vivo* human skin explant) resources, three practical translational risks must be quantified under pre-registered gates:
1. **Unbound viable-epidermis target coverage ($C_{\text{u,epi}} / \text{IC}_{50}$):** Passive stratum-corneum permeability ($K_p$) alone does not guarantee pharmacologically active epidermal exposure if aqueous solubility ($S_{\text{aq}}$) or tissue protein binding ($f_{\text{u,epi}}$) caps steady-state free drug concentration below the human target $\text{IC}_{50}$.
2. **Co-formulation chemistry & cutaneous metabolism:** Polybasic amines (e.g., `MAVORIXAFOR`) ionize at skin acid-mantle pH (`4.5–5.5`), reducing unionized partitioning, whereas ester prodrugs (`NETARSUDIL`) require local epidermal carboxylesterase (`CES1`/`CES2`) bioactivation and risk hydrolytic incompatibility in aqueous cream emulsions. Furthermore, hepatic `CYP3A4` DDI warnings on oral labels may or may not apply inside human epidermis depending on actual cutaneous enzyme expression in vitiligo skin.
3. **Real-world human pharmacovigilance (`openFDA` FAERS & FDA Labels):** ClinicalTrials.gov v2 posted tables (Seal #31) capture clinical trial exposures; post-marketing FAERS provides orthogonal multi-year surveillance for both `KIT`-mediated hypopigmentation/vitiligo and topical application-site irritation.

---

## 2. Locked Compound Panels & Data Sources

### 2.1 Compound Panels (`19` compounds total across 4 locked roles)
1. **FDA-Approved Dermatology Topical Calibration Controls (`n = 8`, classic `<= 500 Da` creams/ointments/solutions):**
   `RUXOLITINIB`, `ROFLUMILAST`, `CRISABOROLE`, `DELGOCITINIB`, `TAPINAROF`, `CLOBETASOL PROPIONATE`, `TRETINOIN`, `MINOXIDIL`.
2. **High-MW / Non-Passive Negative Flux Controls (`n = 4`):**
   `TACROLIMUS` (`804 Da`), `PIMECROLIMUS` (`810 Da`), `AFAMELANOTIDE` (`1,647 Da` peptide), `PAZOPANIB` (oral multi-kinase TKI + `KIT` depigmentation positive control).
3. **Additional `KIT`-Inhibitor FAERS Positive Controls (`n = 3`; total `n = 4` with `PAZOPANIB`):**
   `IMATINIB`, `SUNITINIB`, `PEXIDARTINIB`.
4. **`VAL-NICHE` + Seal #33 Add-On Leads on `RUXOLITINIB` Backbone (`n = 5` primary + `1` downgraded comparator):**
   `MAVORIXAFOR` (`CXCR4`), `ROFLUMILAST` (`PDE4B/D`, shared with topical controls), `NETARSUDIL` (`ROCK1/2`), `VILAZODONE` (`HTR1A`), `MARAVIROC` (`CCR5`), plus `IGURATIMOD` (`MIF`, Seal #32 downgraded comparator).

### 2.2 Locked Data Sources
- **Molecular structures & target potency:** `ChEMBL 37` parent desalted canonical SMILES and human single-protein median $\text{IC}_{50}$ (reusing deterministic Seal #32/#33 cached queries + ChEMBL REST API for any uncached reference).
- **Human vitiligo skin cutaneous metabolism cohorts:**
  - `GSE311770` (`n = 105` human 1 mm vitiligo/control biopsies: `LS`, `PL`, `NL`, `HC`).
  - `GSE298871` (`24,634` ambient-purified QC single cells across 6 skin lineages in 17 human skin biopsies).
  - `GSE234070` (`n = 28` *ex vivo* human skin explants, `IFN-γ` ± `JAK1` siRNA).
- **US FDA Public APIs:** `https://api.fda.gov/drug/label.json` (approved excipients, boxed warnings, CYP DDI statements) and `https://api.fda.gov/drug/event.json` (all-time FAERS spontaneous report counts).

---

## 3. Locked Quantitative Models & Pass/Fail Gates (`5` Primary Gates: `F1–F5`)

### Arm 1 — Stratum-Corneum Flux ($J_{\max}$) & Viable-Epidermis Free Margin ($C_{\text{u,epi}} / \text{IC}_{50}$)
Computed deterministically on RDKit desalted parent SMILES:
- **Delaney ESOL aqueous solubility** (Delaney 2004, PMID 15154768):
  $$\log_{10} S_{\text{aq}}\;(\text{mol/L}) = 0.16 - 0.63\cdot \text{cLogP} - 0.0062\cdot \text{MW} + 0.066\cdot \text{RotBonds} - 0.74\cdot \text{AP}$$
- **Potts–Guy permeability** (1992, PMID 1608900):
  $$\log_{10} K_p\;(\text{cm/h}) = -2.72 + 0.71\cdot \text{cLogP} - 0.0061\cdot \text{MW}$$
- **Saturated maximum stratum-corneum flux:**
  $$J_{\max}\;(\mu\text{g}\cdot\text{cm}^{-2}\cdot\text{h}^{-1}) = K_p \cdot S_{\text{aq}}\cdot \text{MW}\cdot 10^{3}, \qquad J_{\max,\text{mol}}\;(\text{nmol}\cdot\text{cm}^{-2}\cdot\text{h}^{-1}) = K_p \cdot S_{\text{aq}}\cdot 10^{6}$$
- **Viable-epidermis unbound concentration** at canonical dermal capillary clearance $CL_{\text{cap}} = 0.10\;\text{cm/h}$ (sensitivity reported across `0.05–0.20 cm/h`) and lipophilic tissue binding $f_{\text{u,epi}} = \frac{1}{1 + 10^{0.5\cdot \max(\text{cLogP}, 0) - 0.7}}$:
  $$C_{\text{u,epi}}\;(\text{nM}) = \frac{J_{\max,\text{mol}}}{CL_{\text{cap}}} \cdot f_{\text{u,epi}} \cdot 10^{3}, \qquad \text{Margin} = \frac{C_{\text{u,epi}}}{\text{IC}_{50}}$$

- **Gate `F1` (Topical Flux Calibration):** Classic FDA-approved `<= 500 Da` topical controls (`n = 8`) achieve significantly higher $\log_{10} J_{\max}$ than non-passive/high-MW controls (`n = 4`) with one-sided Mann–Whitney $p < 0.05$ and $\text{AUROC} \ge 0.85$.
- **Gate `F2` (Lead Viable-Epidermis Coverage):** Backbone `RUXOLITINIB` clears $C_{\text{u,epi}} / \text{IC}_{50} \ge 10\times$ AND at least `>= 2` of the `5` add-on leads (`MAVORIXAFOR`, `ROFLUMILAST`, `NETARSUDIL`, `VILAZODONE`, `MARAVIROC`) clear $C_{\text{u,epi}} / \text{IC}_{50} \ge 10\times$ at $CL_{\text{cap}} = 0.10\;\text{cm/h}$.

### Arm 2 — Chemical Compatibility & Cutaneous Enzyme Expression (`12`-Gene Panel)
- **Locked `12`-gene cutaneous ADME panel:** `CES1`, `CES2` (esterase bioactivation); `CYP3A4`, `CYP3A5`, `CYP2C9`, `CYP2D6`, `CYP1A1`, `CYP1B1`, `CYP2E1` (cutaneous CYPs); `UGT1A1`, `ABCB1`, `ABCG2` (Phase II & efflux).
- **RDKit SMARTS chemical flags:** carboxylic/aromatic ester prodrug (`[CX3](=O)[OX2H0][#6]`), aliphatic basic amine (`[NX3;H2,H1,H0;!$(NC=O);!$(NS=O);!$(N=*);!$(n)]`) count (`>= 2` flags polybasic pH-5 ionization drag), phenolic/catechol oxidation alert.
- **Gate `F3` (Cutaneous Esterase vs. Hepatic `CYP3A4` Reality Check):** In `GSE311770` (`n = 105` human skin biopsies), cutaneous carboxylesterase expression (`max(CES1, CES2)` per biopsy) is significantly higher than `CYP3A4` (one-sided Wilcoxon signed-rank $p < 0.01$) with median `CES1` or `CES2` $\ge 5.0\;\text{CPM}$ across active `PL`/`LS` biopsies AND median `CYP3A4` $< 1.0\;\text{CPM}$, establishing whether human vitiligo epidermis expresses active esterase bioactivation (`NETARSUDIL` -> `AR-13503`) while lacking hepatic-level `CYP3A4`.

### Arm 3 — Live openFDA Labels & Real-World FAERS Disproportionality
- **Depigmentation MedDRA PT cluster:** `VITILIGO`, `SKIN DEPIGMENTATION`, `SKIN HYPOPIGMENTATION`, `LEUKODERMA`.
- **Topical irritation MedDRA PT cluster:** `APPLICATION SITE ERYTHEMA`, `APPLICATION SITE IRRITATION`, `APPLICATION SITE PAIN`, `APPLICATION SITE PRURITUS`, `DERMATITIS CONTACT`.
- For each drug, build the exact $2 \times 2$ FAERS table against total FAERS reports (`N_total`), computing Reporting Odds Ratio ($\text{ROR}$), 95% Wald CI, and one-sided Fisher exact $p$ (greater).
- **Gate `F4` (FAERS `KIT`-Depigmentation Positive-Control Calibration & Lead Cleanliness):**
  1. At least `>= 3/4` `KIT`-inhibitor positive controls (`PAZOPANIB`, `IMATINIB`, `SUNITINIB`, `PEXIDARTINIB`) achieve $\text{ROR} > 3.0$, lower 95% CI $> 1.5$, and one-sided Fisher $p < 10^{-4}$ for the depigmentation cluster; AND
  2. `0/5` `KIT`-clean `VAL-NICHE`/Seal #33 add-on leads (`MAVORIXAFOR`, `ROFLUMILAST`, `NETARSUDIL`, `MARAVIROC`, `VILAZODONE`) trigger a depigmentation safety signal ($\text{ROR} > 3.0$, `>= 5` reports, and $p < 10^{-3}$).

### Arm 4 — Unified Pre-Clinical Combination Co-Formulation Matrix
Each `RUXOLITINIB` + add-on pair is classified deterministically:
- `SINGLE_VEHICLE_COMPATIBLE_LEAD`: passive margin $\ge 10\times$, $\text{MW} \le 500\;\text{Da}$, `<= 1` aliphatic basic amine, no hydrolyzable ester prodrug conflict, and FAERS depigmentation clean.
- `SEQUENTIAL_OR_PH_TUNED_VEHICLE_NEEDED`: passive margin $\ge 10\times$ and FAERS clean, but carries either polybasic acid-mantle ionization drag (`>= 2` aliphatic basic amines) OR esterase prodrug hydrolytic sensitivity (`NETARSUDIL`) OR `MW > 500 Da` (`MARAVIROC`) requiring sequential application, non-aqueous vehicle, or pH-tuned/enhanced formulation.
- `LOW_EXPOSURE_OR_SAFETY_BLOCKED`: fails passive exposure margin ($< 10\times$) or triggers a FAERS depigmentation signal.
- **Gate `F5` (Actionable Pre-Clinical Co-Formulation Blueprint):** All `5` `RUXOLITINIB` add-on pairs receive complete deterministic flux, chemical-compatibility, cutaneous-enzyme, FDA-label, and FAERS cards, with `>= 1` `SINGLE_VEHICLE_COMPATIBLE_LEAD` AND explicit vehicle/dosing mitigation rules for every flagged pair.

---

## 4. Reporting Commitment

All 5 gates (`F1–F5`) will be reported verbatim whether passed or failed, including exact aqueous solubility limits, ionization penalties, esterase/CYP expression profiles, and FAERS report counts. Any post-seal bug fix (e.g., API query escaping or canonical symbol mapping) will be logged strictly under **Amendments** below without altering locked thresholds.

## Amendments

None yet.
