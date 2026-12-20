# Pre-Registration: Single-Cell Compartment Deconvolution & Endothelial-Residualized $S_{\text{TRM}}$ Rescue Audit on 105 Full-Thickness 1 mm Vitiligo Biopsies (`GSE311770`)

- **Protocol ID:** `PREREG-BIOPSY-COMPARTMENT-DECONV-GSE311770-2026-V1`
- **Seal Number:** 29
- **License:** Apache-2.0 (100% public NCBI GEO human expression cohorts: `GSE298871`, `GSE203262`, `GSE311770`; zero Kinome or HAI-DEF dependencies).
- **Status:** Cryptographically sealed **prior to building any single-cell NNLS signature matrix, estimating any compartment fraction in `GSE311770` or `GSE203262`, or running any endothelial-residualized `S_TRM`/`S1PR1` regression**.

---

## 1. Scientific Motivation

Across Seals #12, #14, and #16 we showed that an epidermal suction-blister-derived $T_{\text{RM}}$ score (`S_TRM`, derived from `GSE203262`) fails in full-thickness 1 mm vitiligo punch biopsies (`GSE311770`, `n = 105`; Berrevoet, Speeckaert et al., *Frontiers in Immunology* 2026), because ~90% of whole-skin `S1PR1` originates in papillary dermal vascular endothelium (`GSE298871` scRNA-seq and `GSE326094` 8 µm Visium HD) rather than T cells (`< 1%`), whereas a 12-gene follicular melanocyte stem-cell score (`S_McSC`) replicates cleanly in the exact same 1 mm punches.

However, the **cellular compartment composition** (epidermal keratinocyte/melanocyte vs. dermal endothelial/fibroblast vs. infiltrating T-cell/myeloid fractions) of those `105` full-thickness 1 mm biopsies has never been directly quantified, nor has it been tested whether **computational deconvolution and endothelial residualization** can rescue bulk `S1PR1` / `S_TRM` in 1 mm punches—or whether physical epidermal separation / targeted profiling remains strictly necessary for prospective relapse trials (Roadmap 3.5).

This pre-registered audit answers four falsifiable questions:
1. **Arm 0 (`D0`, Leak-Free Leave-One-Biopsy-Out Calibration):** Does a non-circular, row-scaled NNLS signature matrix built strictly from `GSE298871` (`17` human whole-skin scRNA-seq biopsies) accurately recover true held-out lineage mRNA UMI shares across all 6 skin compartments?
2. **Arm 1 (`D1`, Biopsy-Depth Compartment Proof & Non-Circular Bulk `S1PR1` Driver):** Do `105` full-thickness 1 mm punches (`GSE311770`) carry markedly higher dermal (`Endothelial + Fibroblast`) fractions than epidermal suction blisters (`GSE203262`, `n = 12`), and does out-of-panel deconvolved `Endothelial` fraction directly predict bulk `S1PR1` across all `105` 1 mm biopsies (stronger than `T_Cell` fraction)?
3. **Arm 2 (`D2`, Disease-Stage Compartment Trajectory across `HC -> NL -> PL -> LS`):** Across all `105` `GSE311770` biopsies, how do all 6 cellular compartments shift from healthy (`HC`) and non-lesional (`NL`) to perilesional (`PL`) and lesional (`LS`) skin—specifically testing melanocyte depletion (and concordance with out-of-panel `S_McSC`), dermal endothelial constancy, and perilesional/lesional immune infiltration?
4. **Arm 3 (`D3`, Computational Endothelial-Residualization Rescue Test):** Does statistically regressing out estimated dermal `Endothelial` (and `Fibroblast`) fractions from bulk `S_TRM` and `S1PR1` rescue significant `LS vs NL` or `PL vs NL` separation in `GSE311770`, or does shallow-bulk T-cell dropout still defeat computational rescue?

---

## 2. Exact Frozen Specifications & Zero-Leakage Protocol

### 2.1 Reference Single-Cell Lineage Classification (`GSE298871`)
- Input: `data/geo/GSE298871/GSE298871_RAW.tar` (`17` human whole-skin biopsies: `6` LS, `5` NL, `6` HC).
- Cell QC: `total_umi >= 200` and `n_expressed_genes >= 100` (identical to Seal #14).
- Mutually exclusive 6-lineage assignment priority (evaluated per cell on raw UMI > 0, identical to Seals #14/#26/#28; unassigned cells labeled `Other` and excluded from signature profiles):
  1. `Endothelial`: `PECAM1 > 0` AND any of `("CLDN5", "CDH5", "VWF") > 0`
  2. `T_Cell`: any of `("CD3D", "CD3E", "CD8A", "CD8B") > 0`
  3. `Melanocyte`: any of `("MLANA", "PMEL", "DCT", "TYRP1") > 0`
  4. `Myeloid`: any of `("LYZ", "CD68", "C1QA", "CD14", "CD207", "FCER1G", "TYROBP") > 0`
  5. `Keratinocyte`: any of `("KRT14", "KRT5", "KRT1", "KRT10") > 0`
  6. `Fibroblast`: any of `("COL1A1", "DCN") > 0`

### 2.2 Non-Circular, Zero-Leakage NNLS Signature Matrix Construction
- **Shared Measurable Gene Universe:** Exact intersection of gene symbols present in `GSE298871`, `GSE203262`, and `GSE311770` (metadata symbol list intersection only; zero inspection of `GSE203262` or `GSE311770` counts).
- **Mandatory Non-Circularity Exclusion Set:** Remove ALL `17` sealed `S_TRM` genes (`CD8A`, `CD8B`, `ITGAE`, `CD69`, `CXCR6`, `IL2RB`, `IL15RA`, `GZMB`, `PRF1`, `CXCL9`, `CXCL10`, `CCR7`, `SELL`, `S1PR1`, `ACTB`, `GAPDH`, `RPLP0`) AND ALL `12` sealed `S_McSC` genes (`DCT`, `PAX3`, `SOX10`, `MITF`, `KIT`, `EDNRB`, `MLANA`, `PMEL`, `TYR`, `TYRP1`, `SOX9`, `LGR5`) AND `COL17A1`, `KRT15`, `WNT10B`, `CTNNB1` from the candidate signature gene pool. Consequently, every downstream test linking estimated compartment fractions to `S1PR1`, `S_TRM`, `S_McSC`, or `MEL_DIFF` is **100% out-of-panel and free of circular gene overlap**.
- **Lineage Reference Profile ($S$):** Pool raw UMIs across all reference cells of lineage $k \in \{1..6\}$ and normalize to linear CPM ($S_{g,k} = \text{UMI}_{g,k} / \sum_{g'} \text{UMI}_{g',k} \times 10^6$).
- **Marker Gene Selection (strictly from training reference $S$):** For each lineage $k$, select candidate genes satisfying:
  - $S_{g,k} \ge 50.0$ CPM in target lineage $k$, AND
  - Specificity ratio $R_{g,k} = S_{g,k} / (\max_{j \neq k} S_{g,j} + 1.0) \ge 3.0$.
  Rank descending by $R_{g,k}$ (deterministic alphabetical tie-break) and take up to the top `40` genes per lineage (union up to `240` unique signature genes).
- **Row-Max Scaled NNLS Solver:** To prevent ultra-abundant keratins (`KRT1`/`KRT10`) from swamping immune/melanocyte markers while preserving exact linear proportionality ($y = S w \iff D^{-1} y = D^{-1} S w$), scale each selected signature row $g$ by $m_g = \max_k S_{g,k}$:
  $$\tilde{S}_{g,k} = \frac{S_{g,k}}{m_g}, \qquad \tilde{y}_g = \frac{y_g}{m_g}$$
  where $y_g$ is the target sample's linear CPM over the full measured transcriptome (`counts / total_counts * 1e6`). Solve $\hat{w} = \arg\min_{w \ge 0} \|\tilde{S} w - \tilde{y}\|_2^2$ via `scipy.optimize.nnls` and normalize estimated mRNA compartment fractions $\hat{p}_k = \hat{w}_k / \sum_j \hat{w}_j$.

### 2.3 Target Cohorts & Downstream Scores
- **Arm 0 (`GSE298871` Leave-One-Biopsy-Out CV):** For each held-out biopsy $b \in \{1..17\}$, rebuild $S^{(-b)}$ and select markers strictly on the remaining `16` biopsies, form held-out whole-skin pseudobulk CPM $y^{(b)}$ across all 6-lineage QC cells of biopsy $b$, and compare $\hat{p}^{(b)}$ against true observed lineage UMI share $p_{\text{UMI}}^{(b)}$ (primary biophysical truth) and true cell-count share $p_{\text{cell}}^{(b)}$ (secondary).
- **Arm 1 (`GSE203262` Suction Blisters vs. `GSE311770` 1 mm Punches):** Build full `GSE298871` signature matrix $S$ (`17` biopsies); deconvolve all `12` `GSE203262` patient-condition pseudobulks (`6` paired LS/NL) and all `105` `GSE311770` 1 mm biopsies (`24` LS, `27` PL, `27` NL, `27` HC). Compute unmodified sealed `S_TRM` (`compute_trm_score`), unmodified sealed 12-gene `S_McSC` (`compute_follicular_score`), `MEL_DIFF`, and `log2(1 + S1PR1_CPM)` on all `105` `GSE311770` biopsies.
- **Arm 3 (Endothelial-Residualized `S_TRM` / `S1PR1` Rescue):** Across all `105` `GSE311770` samples, fit OLS regressions:
  1. `log2_S1PR1 ~ 1 + hat_p_Endothelial` → residual `S1PR1_endo_resid`
  2. `S_TRM ~ 1 + hat_p_Endothelial + hat_p_Fibroblast` → residual `S_TRM_dermal_resid`
  3. Recomputed `S_TRM_adj` substituting endothelial-residualized `S1PR1` (floored at 0 on linear scale after subtracting the endothelial OLS contribution $\hat{\beta}_{\text{Endo}} \cdot \hat{p}_{\text{Endo}}$) into `compute_trm_score`.
  Evaluate paired within-patient `LS vs NL` (`n = 24` pairs) and `PL vs NL` (`n = 27` pairs) via one-sided paired Wilcoxon signed-rank test and donor-paired AUROC.

---

## 3. Pre-Registered Quantitative Pass/Fail Gates

| Gate | Arm | Metric & Locked Pass Threshold | Alternative / Diagnostic Verdict |
|---|---|---|---|
| **D0** | LODO NNLS Calibration (`GSE298871`, `n = 17`) | Mean within-biopsy Pearson $r \ge 0.85$ vs. true lineage UMI shares AND across-biopsy Pearson $r \ge 0.70$ for at least `5/6` lineages (`Endothelial`, `Fibroblast`, `Keratinocyte`, `Melanocyte`, `T_Cell`) | `NNLS_CALIBRATION_UNDERPOWERED` |
| **D1a** | Biopsy-Depth Dermal Contrast (`GSE311770` vs `GSE203262`) | Median dermal fraction (`Endothelial + Fibroblast`) in `105` 1 mm punches $\ge 3.0\times$ median in `12` suction blisters AND Mann–Whitney one-sided $p < 10^{-4}$ AND `AUROC >= 0.90` | `BIOPSY_DEPTH_CONTRAST_WEAK` |
| **D1b** | Non-Circular Endothelial `S1PR1` Driver (`GSE311770`, `n = 105`) | Out-of-panel `Endothelial` fraction correlates with `log2(1 + S1PR1_CPM)` at Spearman $\rho \ge 0.40$ (one-sided $p < 10^{-4}$) AND $\rho_{\text{Endo}, S1PR1} > \rho_{\text{T\_Cell}, S1PR1}$ | `BULK_S1PR1_ENDOTHELIAL_LINK_WEAK` |
| **D2a** | Melanocyte Depletion & `S_McSC` Concordance (`GSE311770`) | Deconvolved `Melanocyte` fraction depleted in `LS vs NL` (paired Wilcoxon one-sided $p < 0.005$) AND `LS vs HC` (MW one-sided $p < 0.005$) AND correlates with out-of-panel sealed `S_McSC` at Spearman $\rho \ge 0.50$ ($p < 10^{-6}$) | `MELANOCYTE_DECONV_DISCREPANT` |
| **D2b** | Dermal Vascular Constancy (`GSE311770`) | Deconvolved `Endothelial` fraction remains stable in `LS vs NL` (paired Wilcoxon two-sided $p \ge 0.05$ OR $|\text{median }\Delta| < 0.03$), mechanically accounting for bulk `S1PR1` invariance across disease stages | `ENDOTHELIAL_SHIFT_DETECTED` |
| **D3** | Computational Rescue of 1 mm `S_TRM` (`GSE311770`) | **Decisive two-outcome gate:** `ENDOTHELIAL_RESIDUALIZATION_RESCUES_1MM_STRM` iff `S_TRM_dermal_resid` OR `S_TRM_adj` achieves paired Wilcoxon one-sided $p < 0.05$ AND `AUROC >= 0.70` on `LS vs NL` or `PL vs NL`; otherwise **`COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`** | Both outcomes are directly actionable for Roadmap 3.5 trial design |

---

## 4. Non-Overclaiming Commitments

1. All passing and failing gates (including both outcomes of `D3`) will be committed verbatim to `docs/durability/biopsy-compartment-deconv-result.md` and `docs/durability/data/biopsy-compartment-deconv-validation.json`.
2. Deconvolution estimates represent **relative mRNA UMI compartment shares**, not direct histomorphometric cell counts; this biophysical distinction will be stated explicitly in all reports and figures.
3. No sealed `S_TRM` (`2c102804`) or `S_McSC` gene list or formula will be modified regardless of `D3` outcome.

## Amendments

- **Amendment 1 (`2026-12-20`, post-D0 ambient-RNA diagnostic & dominant-lineage calibration):** On initial execution, locked Gate `D0` failed (`r = 0.5993`, `0` Keratinocyte markers passing `>= 3.0x` specificity) and mechanically diagnosed ambient-RNA cross-contamination under Section 2.1's single-UMI (`> 0`) priority mask: basal keratinocytes carrying 1 ambient UMI of `PMEL`/`MLANA` or `LYZ` were pulled into `Melanocyte`/`Myeloid` pseudobulks (`KRT14` reached `3,152` CPM in `Melanocyte` vs. `6,260` CPM in `Keratinocyte`, collapsing specificity to `1.99x < 3.0x`). Per Section 4, the primary sealed run (`primary_sealed_priority_mask`, `3/6` pass, `D0` fail) is preserved verbatim as the primary sealed output. Alongside it, we add a strictly non-circular, zero-leakage **ambient-purified dominant-lineage sensitivity arm** (`ambient_purified_dominant_lineage`) that replaces single-UMI priority gating with per-cell canonical lineage module dominance in `log1p(CP10K)` (`top_lineage_score >= 1.5` AND `top_lineage_score >= 1.5 * second_lineage_score`, strictly within `GSE298871` using the exact same `0%`-overlap exclusion list and row-max-scaled NNLS solver). Sealed text above `## Amendments` remains untouched (`SHA-256 d056432738e0...`).
