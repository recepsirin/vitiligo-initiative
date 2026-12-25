# Pre-registration: Reversing IFN-γ–Induced Melanocyte Receptor Blindness (`TROPHIC_5g`) & Hairless/Acral Repigmentation Rescue (`Seal #33`)

**Protocol ID:** `PREREG-TROPHIC-RECEPTOR-RESCUE-ACRAL-2026-V1`  
**Status:** Locked and SHA-256 sealed prior to executing `scripts/repigmentation/validate_trophic_receptor_rescue.py`  
**License:** `Apache-2.0` (uses strictly public GEO cohorts and `ChEMBL 37` `CC BY-SA 3.0` pharmacology; zero `CC BY-NC` or `HAI-DEF` dependencies)  
**Causal Ladder Ceiling:** Perturbation RNA-seq analyses reach `perturbation_ex_vivo` / `perturbation_in_vitro` for tested agents (`GSE234070`, `GSE272551`, `GSE150954`, `GSE188603`, `GSE31641`); small-molecule combination candidates remain strictly `< perturbation_in_vitro` until tested in `VAL-NICHE-2026-V1`.

---

## 1. Scientific Rationale (Closing the Second Half of the Cure)

Seal #30 (`f3cc9c103221`) established that recombinant `IFN-γ` directly strips five core melanocyte trophic and epidermal-adhesion receptors (**`TROPHIC_5g`: `KIT`, `MET`, `EDNRB`, `FZD1`, `CDH1`**) across `4/4` primary human melanocyte donors (`GSE129921`, mean `Δ = −1.033 log2`), producing cell-autonomous **melanocyte receptor blindness** even when suction-blister growth ligands (`SCF`/`KITLG`, `HGF`) rise in lesional skin. Meanwhile, hairless acral skin (hands/feet) lacks a follicular melanocyte stem-cell (`McSC`) reservoir and shows the poorest clinical response to JAK monotherapy.

Before executing the *ex vivo* human skin cascade [`VAL-NICHE-2026-V1`](../durability/val-niche-sow-and-bom.md) (`MAVORIXAFOR` + `RUXOLITINIB`), we pre-register six falsifiable gates (`R1`–`R6`) testing:
1. Whether **`JAK1` knockdown alone** restores `TROPHIC_5g` in human skin explants (`R1`);
2. Whether **topical PDE4 inhibitors** (`Crisaborole`, `PF-07038124`) actively upregulate `TROPHIC_5g` in 3D pigmented human epidermis (`R2`);
3. Whether **clinical NB-UVB** selectively induces `TROPHIC_5g` in human follicular melanocyte precursors (`MCBG` vs. `KCBG`) and separates clinical NB-UVB responders from non-responders (`R3`);
4. Whether **hairless acral-like vitiligo skin** (`hk14SCF/HRM`) suffers `TROPHIC_5g` receptor collapse (`R4`);
5. How **`TROPHIC_5g`** responds across orthogonal intervention and chemical-stress controls (`Fluoxetine` vs. `NB-UVB`, `HCQ` negative control, and `4-TBP`/`MBEH` chemical phenols; `R5`); and
6. Which **FDA-approved / Phase >= 2, `Zero-Onc`, `KIT`-clean, passive-topical small molecules** (`ChEMBL 37` + `Potts–Guy`) qualify as immediate receptor-rescue add-on candidates for `VAL-NICHE-2026-V1` Stage 3 (`R6`).

---

## 2. Locked Gene Panels (Zero Post-Hoc Gene Selection)

Identical to Seal #30 and `VAL-NICHE-2026-V1`:
- **`TROPHIC_5g` (Primary Endpoint):** `KIT`, `MET`, `EDNRB`, `FZD1`, `CDH1` (mouse orthologs: `Kit`, `Met`, `Ednrb`, `Fzd1`, `Cdh1`).
- **`MEL_DIFF_5g` (Companion Pigment-Enzyme Panel):** `TYR`, `DCT`, `PMEL`, `MLANA`, `MITF` (mouse orthologs: `Tyr`, `Dct`, `Pmel`, `Mlana`, `Mitf`).
- **Scoring Rule:** Sample-level module score = unweighted arithmetic mean of `log2(norm_expr + 1)` across all detected panel genes (or mean `log2FC` where only pre-computed differential tables are deposited, as in `GSE150954`). No scaling weights or gene drops permitted.

---

## 3. Pre-Registered Quantitative Pass/Fail Gates (`R1`–`R6`)

| Gate | Cohort / Source | Test & Contrast | Locked Quantitative Pass Criterion | Interpretation if FAIL |
|---|---|---|---|---|
| **`R1`** | `GSE234070` (`28` *ex vivo* human skin explants) | `IFNG + JAK1 siRNA (si3033)` vs. `IFNG + NTC siRNA` on `TROPHIC_5g` | Mean `Δ TROPHIC_5g >= +0.30 log2`, one-sided Welch `p < 0.05`, and `>= 3/5` receptors moving positively | `JAK1` knockdown alone fails to restore melanocyte trophic receptors (`JAK1_ALONE_INSUFFICIENT_FOR_TROPHIC_RESCUE`), proving a paired receptor-rescuing partner is needed |
| **`R2`** | `GSE272551` (3D pigmented human epidermis `MEL-300-B`, `72 h`) | `Crisaborole vs DMSO` AND `PF-07038124 vs DMSO` on `TROPHIC_5g` (vs. `MEL_DIFF_5g`) | Both PDE4i arms yield `Δ TROPHIC_5g >= +0.20 log2` (`p < 0.05` two-sample/paired) and `>= 3/5` receptors up in BOTH drugs | Distinguishes pigment-enzyme induction (`MEL_DIFF_5g`) from true trophic-receptor restoration (`TROPHIC_5g`) |
| **`R3`** | `GSE150954` (NB-UVB human follicular `MCBG` vs `KCBG`) & `GSE256271` (NB-UVB responders vs non-responders) | `R3a`: `MCBG` NB-UVB vs untreated `TROPHIC_5g`; `R3b`: `GSE256271` responder vs non-responder `TROPHIC_5g` | `R3a`: `MCBG` mean `Δ TROPHIC_5g >= +0.25 log2` with `>= 3/5` receptors up AND exceeding `KCBG`; `R3b`: responder `TROPHIC_5g > non-responder` (`Δ > 0`) | Identifies whether NB-UVB acts via receptor upregulation vs. downstream `MITF`/migration, and whether receptor loss drives NB-UVB non-response |
| **`R4`** | `GSE302067` (hairless `hk14SCF/HRM` mouse vitiligo vs control) | Hairless vitiligo vs control `TROPHIC_5g` orthologs (`Kit/Met/Ednrb/Fzd1/Cdh1`) | Mean `Δ TROPHIC_5g <= -0.50 log2`, `AUROC >= 0.90`, and `>= 4/5` receptors down | Tests whether hairless/acral-like vitiligo shares the human `TROPHIC_5g` receptor-collapse phenotype |
| **`R5`** | `GSE188603` (`PIG3V` ± HCQ), `GSE344141` (`Fluoxetine` vs `NB-UVB`), `GSE31641` (`4-TBP`/`MBEH` phenols) | Specificity & non-immune perturbation matrix on `TROPHIC_5g` | `R5a` (negative control): `GSE188603` basal `HCQ` leaves `|Δ TROPHIC_5g| < 0.25 log2`; `R5b`/`R5c` (diagnostics): report exact `Δ TROPHIC_5g` and `MEL_DIFF_5g` for `Fluoxetine`, `NB-UVB`, and `4-TBP`/`MBEH` phenols without post-hoc threshold tuning | Establishes specificity (prevents false claims that generic drugs rescue `TROPHIC_5g`) and tests whether phenolic depigmentation bypasses `TROPHIC_5g` |
| **`R6`** | `ChEMBL 37` + `RDKit` (`Potts–Guy`) + `data/vitiligo.db` CT.gov safety | Topical receptor-rescue small molecules across 5 axes (`PDE4B/D`, `GSK3B`, `ROCK1/2`, `HTR1A`, `MC1R`) | `>= 2` distinct target axes yield `>= 1` approved/Phase>=2 non-oncology compound passing ALL 4 filters: (i) `MW <= 500 Da` & `Potts-Guy log10 Kp >= -3.0`, (ii) target `pChEMBL >= 7.0` (`<= 100 nM`), (iii) `KIT` clean (`KIT pChEMBL < 6.0` or no `KIT` hit), (iv) `0` posted CT.gov depigmentation AEs | Defines whether an immediately testable, passive-topical, `KIT`-clean dual add-on exists for `VAL-NICHE-2026-V1` Stage 3 |

---

## 4. Reporting Commitments

1. All six gates (`R1`–`R6`) and every individual gene (`KIT`, `MET`, `EDNRB`, `FZD1`, `CDH1` + `MEL_DIFF_5g`) will be reported verbatim in `docs/repigmentation/trophic-receptor-rescue-result.md` and `docs/repigmentation/data/trophic-receptor-rescue-validation.json`, including null and failing gates.
2. No `CC BY-NC` AlphaFold Kinome outputs or `HAI-DEF` EmbeddingGemma outputs will be mixed into this Apache-2.0 seal.
3. Any candidate shortlisted by `R6` remains strictly `< perturbation_in_vitro` until empirically tested in `VAL-NICHE-2026-V1`.

---

## Amendments

None yet.
