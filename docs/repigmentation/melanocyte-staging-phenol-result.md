# Pre-Registration #19 Result: Human Melanocyte Developmental Staging (`GSE45226`) & Chemical-Vitiligo Phenolic Stress (`GSE31641`)

- **Pre-Registration ID:** `PREREG-MELANOCYTE-STAGING-PHENOL-2026-V1`
- **Pre-Registration Document:** [`docs/repigmentation/melanocyte-staging-phenol-preregistration.md`](melanocyte-staging-phenol-preregistration.md)
- **Cryptographic Seal:** `cc06013080601830b1417671f2a445982f4e3d46a96971dbf293c360fee7f76c` ([`forecasts/melanocyte-staging-phenol-preregistration.sha256`](../../forecasts/melanocyte-staging-phenol-preregistration.sha256), sealed `2026-12-06T17:15:30Z` prior to downloading or reading any numeric expression row; verified `true`)
- **Machine-Readable Output:** [`docs/repigmentation/data/melanocyte-staging-phenol-validation.json`](data/melanocyte-staging-phenol-validation.json)
- **Code & Runner:** [`src/vitiligo/models/melanocyte_staging_phenol.py`](../../src/vitiligo/models/melanocyte_staging_phenol.py), [`scripts/repigmentation/validate_melanocyte_staging_phenol.py`](../../scripts/repigmentation/validate_melanocyte_staging_phenol.py)

---

## Executive Summary

Pre-Registration #19 tested two foundational Outcome 2 questions in T-cell-free human melanocyte systems (`31` microarray profiles across two independent cohorts):

| Arm & Cohort | Human Context (`n`) | Pre-Registered Verdict | Key Quantitative Result |
|---|---|---|---|
| **Arm M** (`GSE45226`, `PMID 23583175`) | Human pluripotent stem-cell & primary melanocyte lineage trajectory (`2` ESC, `3` day-11 Progenitors, `19` Mature Melanocytes on `GPL10904`) | **M1a + M1b + M1c ALL PASS (`MCSC_PROGENITOR_VS_MELDIFF_MATURE_CONFIRMED`)** | `MCSC_CORE` surged **`+1.59 log2`** (`12/12` genes up, Wilcoxon $p = 0.000244$) and `MCSC_EARLY_6` surged **`+2.13 log2`** (`6/6` up) already at day-11 **Progenitors vs ESCs** (`SOX9` and `PAX3` peak in progenitors and fall upon maturation). Conversely, `MEL_DIFF` jumped **`+2.15 log2`** (`AUROC = 1.000`, exact Mann-Whitney $p = 0.000649$; `6.3x` larger maturation step than `MCSC_CORE` `+0.34`) from **Progenitors → Mature Melanocytes**. `S1PR1` stayed flat (`6.50 -> 6.64 -> 6.57`, 6th negative control). |
| **Arm C** (`GSE31641`) | Primary neonatal human epidermal melanocytes under chemical-vitiligo phenols `250 µM` 4-TBP and MBEH (`3/6/24 h` vs `0 h`, `n = 7` on `GPL570`) | **C1 PASS (`PHENOL_UPR_POSITIVE_CONTROL_CONFIRMED`)** · **C2a (`PDE4B_IFN_SPECIFIC_NOT_PHENOL_DRIVEN`)** · **C2b (`PHENOL_UPR_INDEPENDENT_OF_IFN_JAK`)** · **`S1PR1` neg PASS (`true`)** | Locked `UPR_STRESS_8` surged in **both** phenols (`4-TBP +0.85`, `MBEH +2.36 log2`, `8/8` up in both; cross-agent `r = +0.646, p = 9.52e-7`) alongside massive innate `CXCL8` (`+3.92 / +5.93`) and `IL1B` (`+0.85 / +1.47`) induction — **without** activating cell-intrinsic `IFN_JAK` (`+0.25 / +0.56`) or `ITGA6` (`-0.66 / -0.80`, opposite to IFN-$\gamma$ `+1.51`). `PDE4B` rose only weakly in `4-TBP` (`+0.24`) and modestly in `MBEH` (`+1.11`) vs `+2.54 log2` under IFN-$\gamma$. |

---

## 1. Arm M — `GSE45226`: Developmental Construct Validity of Locked $S_{\text{McSC}}$ vs. $S_{\text{mel\_diff}}$

Auto-detected scale: `already_log2` (`median_positive = 6.9562`, `24,995` mapped HGNC genes across `24` arrays).

### Stage-Level Summary

| Signature / Gene | ESC Day 0 (`n = 2`) | Progenitor Day 11 (`n = 3`) | Mature All (`n = 19`) | `Progenitor - ESC` | `Mature - Progenitor` | Biological Interpretation |
|---|---:|---:|---:|---:|---:|---|
| **`MCSC_EARLY_6`** (`PAX3/SOX10/KIT/EDNRB/SNAI2/SOX9`) | 6.96 | 9.09 | 9.17 | **+2.13** (`6/6` up) | +0.08 | Turns on completely at neural-crest progenitor stage |
| **`MCSC_CORE` (12 genes)** | 7.48 | 9.07 | 9.41 | **+1.59** (`12/12`, $p = 2.4 \times 10^{-4}$) | +0.34 | Early progenitor + lineage-maintenance signature |
| **`MEL_DIFF` (4 genes)** (`TYR/TYRP1/PMEL/MLANA`) | 6.98 | 10.78 | 12.93 | +3.80 | **+2.15** (`AUROC = 1.000`, $p = 6.5 \times 10^{-4}$) | Terminal pigment maturation (`6.3x` larger late step than `MCSC_CORE`) |
| `SOX9` (follicular niche) | 6.65 | **7.74** | 6.57 | **+1.08** | **-1.17** | Peaks in progenitors, drops in mature pigment cells (matches `GSE326094` Visium HD!) |
| `PAX3` (progenitor TF) | 6.44 | **7.14** | 6.70 | **+0.70** | **-0.43** | Peaks in progenitors, declines on maturation |
| `TYR` (terminal enzyme) | 6.53 | 9.21 | **12.90** | +2.68 | **+3.69** | Largest terminal maturation surge |
| `TYRP1` (terminal enzyme) | 6.48 | 10.25 | **12.80** | +3.77 | **+2.55** | Strong terminal maturation surge |
| `S1PR1` (negative control) | 6.50 | 6.64 | 6.57 | +0.14 | -0.07 | Stone-flat across entire human melanocyte lineage (6th context) |

**Construct-validity proof:** Splitting locked 12-gene `S_McSC` from 4-gene `S_mel_diff` (`PREREG-MCSC-2026-V1`) is not an arbitrary gene partition — in an independent human pluripotent stem-cell differentiation series (`PMID 23583175`), `MCSC_EARLY_6`/`MCSC_CORE` turns on at day-11 progenitors (`+2.13` / `+1.59 log2`, with `SOX9` and `PAX3` peaking strictly in progenitors), whereas `MEL_DIFF` separates mature pigmented melanocytes from progenitors with **`AUROC = 1.000`** ($p = 0.000649$, identical `AUROC = 1.000` in WT-only sensitivity `n = 7 vs 3`).

---

## 2. Arm C — `GSE31641`: Chemical-Vitiligo Phenols (`4-TBP` & `MBEH`) Bifurcate Mechanistically from IFN-$\gamma$

Auto-detected scale: `linear` (`median_positive = 109.7`, log2-transformed cleanly, `21,796` mapped HGNC genes; `n = 1` array per compound × timepoint, evaluated by dual-agent concordance across `4-TBP` and `MBEH`).

### Positive Control (`C1`: `PHENOL_UPR_POSITIVE_CONTROL_CONFIRMED`)
- All **`8/8`** locked `UPR_STRESS_8` genes rose in **both** `250 µM` 4-TBP (late `6–24 h` mean **`+0.85 log2`**) and `250 µM` MBEH (late mean **`+2.36 log2`**), with strong cross-agent concordance across all `45` tracked genes (**Pearson `r = +0.646, p = 9.52e-7`**):
  - `DDIT3`: `+1.38` (`4-TBP`) / **`+4.37`** (`MBEH`)
  - `HMOX1`: `+1.20` (`4-TBP`) / **`+4.33`** (`MBEH`)
  - `GDF15`: `+1.30` / **`+2.46`**
  - `HSPA5`: `+0.75` / **`+1.87`**
  - `SQSTM1`: `+0.62` / **`+1.19`**
  - `XBP1`: `+0.79` / **`+0.92`**
  - `ATF4`: `+0.75` / **`+0.94`**
  - `IL6`: `+2.69` at 3 h (`+0.02` late mean) / **`+2.77`** (`MBEH`)

### Head-to-Head Mechanistic Bifurcation: Chemical Phenols (`GSE31641`) vs. IFN-$\gamma$ (`GSE129921`) in Primary Human Melanocytes

| Axis / Gene | `250 µM` 4-TBP (`6–24 h` late log2FC) | `250 µM` MBEH (`6–24 h` late log2FC) | Direct IFN-$\gamma$ (`GSE129921`, `n = 4` donors) | Mechanistic Implication |
|---|---:|---:|---:|---|
| **`UPR_STRESS_8` (ER/oxidative stress)** | **+0.85** (`8/8` up) | **+2.36** (`8/8` up) | — | Canonical chemical vitiligo UPR trigger |
| **`CXCL8` (`IL8`, innate alarm)** | **+3.92** (`+7.67` at 3 h) | **+5.93** | — | Massive innate myeloid-recruiting stress signal |
| **`IL1B` (inflammasome alarm)** | **+0.85** (`+1.34` at 24 h) | **+1.47** | — | Converges with `nlrp1-il1b-trm-amplification` |
| **`IFN_JAK_MODULE` (16 genes)** | +0.25 | +0.56 | **+6.09** ($p = 9.0 \times 10^{-5}$) | **C2b: `PHENOL_UPR_INDEPENDENT_OF_IFN_JAK`** |
| **`PDE4B` (cAMP barrier)** | +0.24 | +1.11 | **+2.54** ($p = 0.0019$) | **C2a: `PDE4B_IFN_SPECIFIC_NOT_PHENOL_DRIVEN`** (stronger under IFN-$\gamma$; modest MBEH-only rise) |
| **`ITGA6` (Laminin-332 receptor)** | **-0.66** | **-0.80** | **+1.51** ($p = 0.042$) | **Opposite direction** — `ITGA6` induction is IFN-$\gamma$-specific |
| **`LAMC2` (basement membrane)** | +0.07 | -0.10 | -0.01 (not expressed) | Keratinocyte/explant source (`GSE234070 +1.23`) |
| **`MEL_DIFF` (4 pigment genes)** | **-1.18** (`4/4` down) | -0.06 | **-1.35** ($p = 0.0014$) | `4-TBP` suppresses pigment transcription; `MBEH` acts post-translationally on TYR + drives massive UPR |
| **`MCSC_CORE` (12 genes)** | **-0.75** (`10/12` down) | +0.01 | **-0.64** ($p = 0.0013$) | `4-TBP` mirrors IFN-$\gamma$ dedifferentiation; `MBEH` spares `MCSC_CORE` mRNA |
| **`S1PR1` (negative control)** | +0.08 | +0.88 (near floor `3.43`) | — | **Negative control PASS (`true`)** — 7th human context |

**Translational takeaway:** Chemical vitiligo triggers (`4-TBP` and `MBEH`) initiate depigmentation through **ER stress / UPR (`DDIT3`/`HMOX1`/`XBP1`/`HSPA5`) and innate danger cytokines (`CXCL8`/`IL6`/`IL1B`)** rather than cell-intrinsic `IFN_JAK` or `ITGA6` induction. Once adaptive CD8⁺ T cells are recruited and secrete IFN-$\gamma$, melanocytes switch into the distinct **IFN-$\gamma$ dedifferentiation + `PDE4B` (`+2.54`) / `ITGA6` (`+1.51`) barrier program** demonstrated in `GSE129921`.
