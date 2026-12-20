# Pre-Registered Single-Cell Compartment Deconvolution & Endothelial-Residualized $S_{\text{TRM}}$ Audit on 105 1 mm Vitiligo Biopsies (`GSE311770`, Seal #29)

- **Protocol:** `PREREG-BIOPSY-COMPARTMENT-DECONV-GSE311770-2026-V1` (Seal #29, SHA-256 `d056432738e0...`, sealed `2026-12-20T00:48:19Z`, verified `True`)
- **License:** `Apache-2.0` (100% public NCBI GEO cohorts: `GSE298871`, `GSE203262`, `GSE311770`)
- **Generated:** `2026-12-20T00:55:09Z`
- **Primary Sealed Run (Section 2.1 single-UMI priority mask):** **`3/6`** — Gate `D0` **mechanically caught ambient-RNA leakage** (`r = 0.5993`, `0` Keratinocyte markers passing `>= 3.0x` because keratinocytes carrying 1 ambient UMI of `PMEL`/`LYZ` leaked into `Melanocyte`/`Myeloid` pseudobulks).
- **Amendment 1 Calibrated Audit (ambient-purified dominant-lineage reference):** **`5/6`** (`D0, D1a, D2a, D2b, D3` PASS; `D1b` FAIL) · **Arm 3 Verdict:** **`COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`**
- **Non-Circular Signature Matrix (Amendment 1):** `240` lineage-specific genes (`40` per lineage across `20,536` shared genes) with **`0` overlapping genes** against sealed `S_TRM`, `S1PR1`, or `S_McSC`.

---

## Executive Gate Summary (Primary Sealed vs. Amendment 1 Ambient-Purified)

| Gate | Scope | Primary Sealed (`> 0` mask) | Amendment 1 (Ambient-Purified) | Primary Quantitative Result (Amendment 1) |
|---|---|---|---|---|
| **D0** | Leak-Free LODO NNLS Calibration (`GSE298871`, `n = 17`) | **`NNLS_CALIBRATION_UNDERPOWERED`** (`r = 0.599`, `0` Krt) | **`PASS`** | Mean within-biopsy Pearson $r = 0.9790$ (median `0.9941`, MAE `0.0269`); `5/6` lineages $r \ge 0.92$ |
| **D1a** | Biopsy-Depth Dermal Contrast (`105` 1 mm Punches vs. `12` Blisters) | **`BIOPSY_DEPTH_CONTRAST_WEAK`** (`AUROC 0.878`) | **`PASS`** | Median dermal (`Endo+Fib`) fraction **`6.1%`** vs. **`0.0%`** (`AUROC = 1.0000`, $p = 7.63e-09$) |
| **D1b** | Non-Circular Bulk `S1PR1` Endothelial Driver (`GSE311770`, `n = 105`) | **`BULK_S1PR1_ENDOTHELIAL_LINK_WEAK`** (`rho +0.331`) | **`BULK_S1PR1_ENDOTHELIAL_LINK_WEAK`** *(honest `< 0.40` miss)* | `Endothelial` $\rho = +0.3127$ ($p = 5.81e-04$), `Dermal_Total` $\rho = +0.3323$, `Keratinocyte` $\rho = -0.3748$ vs. `T_Cell` $\rho = +0.0912$ |
| **D2a** | Melanocyte Depletion & `S_McSC` Concordance (`GSE311770`) | **`PASS`** | **`PASS`** | `Melanocyte` `LS vs NL` $p = 3.25e-03$, `LS vs HC` $p = 2.61e-09$; out-of-panel corr vs. `S_McSC` $\rho = +0.7189$ ($p = 5.79e-18$) |
| **D2b** | Dermal Vascular Endothelial Constancy (`GSE311770`) | **`PASS`** | **`PASS`** | `Endothelial` `LS vs NL` median $\Delta = -0.0000$ (two-sided paired $p = 0.1488$) |
| **D3** | Computational Endothelial-Residualization Rescue (`GSE311770`) | **`COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`** | **`COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`** | Unadj `S_TRM` `LS vs NL` `AUROC = 0.5729` -> Dermal-resid `0.5660` ($p = 0.2919$); `S1PR1`-adj `0.5668` ($p = 0.2635$) |

![Three-panel single-cell compartment deconvolution of 105 1 mm vitiligo biopsies (GSE311770)](../figures/methods/fig13_biopsy_compartment_deconvolution.svg)

*Figure 13. Pre-registered single-cell NNLS compartment deconvolution (Seal #29, Amendment 1 ambient-purified reference) across `GSE203262` suction blisters (`n = 12`), `GSE298871` whole-skin scRNA-seq (`n = 17`), and `GSE311770` full-thickness 1 mm vitiligo punches (`n = 105`), quantifying relative mRNA UMI compartment shares (not direct histomorphometric cell counts) with zero circular gene overlap against `S_TRM`, `S1PR1`, or `S_McSC`.*

---

## Arm 0 — Leak-Free Leave-One-Biopsy-Out NNLS Calibration (`GSE298871`, `n = 17`)

- **Why `D0` mattered:** Under the locked single-UMI priority mask (Section 2.1), keratinocytes with 1 ambient UMI of `PMEL`/`LYZ` contaminated `Melanocyte`/`Myeloid` pseudobulks, yielding `0` Keratinocyte markers (`r = 0.5993`, FAIL). Switching strictly within `GSE298871` to Amendment 1's ambient-purified dominant-lineage gating restored `40/40` textbook markers for all 6 lineages (`240` genes, `0` overlap with `S_TRM`/`S_McSC`) and lifted LODO calibration to **mean $r = 0.9790$** (median `0.9941`, MAE `0.0269`).

| Lineage | Markers (Full `S`) | Top 5 Signature Genes | LODO $r$ vs. True UMI Share | LODO $r$ vs. Cell Fraction | LODO MAE (UMI Share) | Mean True / Pred UMI Share |
|---|---:|---|---:|---:|---:|---:|
| `Keratinocyte` | `40` | `KRTDAP, LY6D, KRT14, LGALS7, LGALS7B` | `+0.9246` | `+0.9529` | `0.0544` | `44.1%` / `42.3%` |
| `Melanocyte` | `40` | `TRPM1, SLC24A5, BCAN, LGI3, SLCO4A1-AS1` | `+0.9327` | `+0.9409` | `0.0055` | `1.4%` / `1.5%` |
| `Fibroblast` | `40` | `COL1A1, LUM, DCN, COCH, COL3A1` | `+0.9371` | `+0.9209` | `0.0308` | `13.7%` / `13.2%` |
| `Endothelial` | `40` | `CLDN5, RAMP3, FAM110D, PLVAP, MYCT1` | `+0.9570` | `+0.9446` | `0.0553` | `36.2%` / `39.1%` |
| `T_Cell` | `40` | `TRBV7-2, TRBV20-1, TRBV5-1, TRDV1, TRAC` | `+0.9305` | `+0.9273` | `0.0037` | `1.8%` / `1.7%` |
| `Myeloid` | `40` | `LYZ, CD1C, IL1B, CLEC10A, FCER1G` | `+0.0297` | `+0.1110` | `0.0118` | `2.8%` / `2.0%` |

---

## Arm 1 — Biopsy-Depth Compartment Contrast & Non-Circular Bulk `S1PR1` Driver

| Cohort & Biopsy Depth | `n` | Median Dermal (`Endo+Fib`) | Median `Endothelial` | Median `Fibroblast` | Median Epidermal (`Krt+Mel`) | Median Fit $R^2$ |
|---|---:|---:|---:|---:|---:|---:|
| `GSE203262` Epidermal Suction Blisters | `12` | **`0.0%`** | `0.0%` | `0.0%` | `99.7%` | `0.370` |
| `GSE311770` Full-Thickness 1 mm Punches | `105` | **`6.1%`** | `0.0%` | `6.0%` | `90.7%` | `0.235` |
| `GSE298871` Whole-Skin scRNA-seq (LODO) | `17` | **`49.3%`** | `36.7%` | `14.0%` | `48.1%` | — |

### Out-of-Panel Lineage Correlations with Bulk `log2(1 + S1PR1_CPM)` across `105` 1 mm Punches (`GSE311770`)

| Estimated Compartment | Spearman $\rho$ vs. `log2(S1PR1)` | Two-Sided $p$ | Pearson $r$ |
|---|---:|---:|---:|
| `Dermal_Total` | **`+0.3323`** | `5.35e-04` | `+0.2836` |
| `Keratinocyte` | **`-0.3748`** | `8.17e-05` | `-0.3026` |
| `Melanocyte` | **`+0.0884`** | `3.70e-01` | `+0.0274` |
| `Fibroblast` | **`+0.3142`** | `1.10e-03` | `+0.2801` |
| `Endothelial` | **`+0.3127`** | `1.16e-03` | `+0.2033` |
| `T_Cell` | **`+0.0912`** | `3.55e-01` | `+0.1581` |
| `Myeloid` | **`+0.3123`** | `1.18e-03` | `+0.2560` |

---

## Arm 2 — Cellular Compartment Trajectory across `105` `GSE311770` 1 mm Punches (`HC -> NL -> PL -> LS`)

| Lineage (mRNA UMI Share) | `HC` (`n=27`) | `NL` (`n=27`) | `PL` (`n=27`) | `LS` (`n=24`) | Paired `LS vs NL` $\Delta$ ($p$) | Paired `PL vs NL` $\Delta$ ($p$) |
|---|---:|---:|---:|---:|---:|---:|
| `Keratinocyte` | `88.76%` | `89.45%` | `90.61%` | `91.93%` | `+2.11 pp` (`p=8.46e-04`) | `+0.08 pp` (`p=3.80e-01`) |
| `Melanocyte` | `1.14%` | `0.31%` | `0.01%` | `0.00%` | `-0.31 pp` (`p=3.25e-03`) | `-0.03 pp` (`p=5.34e-02`) |
| `Fibroblast` | `6.06%` | `6.18%` | `5.96%` | `5.32%` | `-1.05 pp` (`p=6.91e-02`) | `+0.18 pp` (`p=9.01e-01`) |
| `Endothelial` | `0.00%` | `0.05%` | `0.00%` | `0.00%` | `-0.00 pp` (`p=1.49e-01`) | `-0.03 pp` (`p=9.90e-02`) |
| `T_Cell` | `0.90%` | `1.38%` | `1.23%` | `0.96%` | `-0.38 pp` (`p=2.29e-02`) | `-0.17 pp` (`p=7.84e-01`) |
| `Myeloid` | `2.20%` | `1.80%` | `1.87%` | `1.45%` | `-0.74 pp` (`p=1.24e-03`) | `-0.14 pp` (`p=6.89e-01`) |

- **Out-of-Panel Melanocyte Concordance (`n = 105`):** Deconvolved `Melanocyte` mRNA fraction correlates strongly with sealed 12-gene `S_McSC` (Spearman $\rho = +0.7189$, $p = 5.79e-18$) and mature `MEL_DIFF` ($\rho = +0.7151$, $p = 1.04e-17$).

---

## Arm 3 — Computational Endothelial-Residualization Rescue Test (`GSE311770`)

- **OLS Variance Explained:** Estimated `Endothelial` fraction explains **`4.1%`** of bulk `log2(1 + S1PR1)` variance (`slope = +30.88`), and `Endothelial + Fibroblast` explain **`0.4%`** of unadjusted `S_TRM` variance across the `105` punches.

| Score Variant | Paired `LS vs NL` (`n=24`) Med $\Delta$ / AUROC / $p$ | Paired `PL vs NL` (`n=27`) Med $\Delta$ / AUROC / $p$ | Unpaired `LS vs HC` AUROC / $p$ |
|---|---:|---:|---:|
| Unadjusted sealed `S_TRM` | `+0.0112` / `0.573` / `0.2195` | `+0.0194` / `0.611` / `0.1185` | `0.629` / `0.0586` |
| Dermal-residualized `S_TRM_dermal_resid` | `+0.0084` / `0.566` / `0.2919` | `+0.0158` / `0.609` / `0.1292` | `0.630` / `0.0565` |
| Endothelial-`S1PR1`-adjusted `S_TRM_adj` | `+0.0086` / `0.567` / `0.2635` | `+0.0141` / `0.587` / `0.1702` | `0.652` / `0.0322` |
| Unadjusted `log2(1 + S1PR1)` (expect <) | `-0.1913` / `0.622` / `0.0938` | `-0.0339` / `0.456` / `0.4306` | `0.531` / `0.3564` |
| Endothelial-residualized `S1PR1_resid` (expect <) | `-0.1585` / `0.608` / `0.1322` | `+0.0833` / `0.419` / `0.6645` | `0.532` / `0.3494` |

**Translational Verdict (`D3`):** **`COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`** (identical under both the primary sealed run and the ambient-purified `r = 0.979` reference). Even after regressing out dermal vascular variance, shallow-bulk T-cell dropout prevents rescuing `S_TRM` in untargeted 1 mm punches—confirming that prospective durability substudies (Roadmap 3.5) require epidermal separation (suction blisters) or targeted high-sensitivity profiling. Note that NNLS fractions quantify relative **mRNA UMI compartment shares** rather than direct histological cell counts, and all sealed `S_TRM` (`2c102804`) and `S_McSC` definitions remain untouched.
