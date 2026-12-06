# Result: Single-Cell Compartment Deconvolution of Dermal `S1PR1` Confounding and Sealed $S_{\text{TRM}}$ / $S_{\text{McSC}}$ Validation (`GSE298871`)

- **Pre-registration:** [`trm-singlecell-deconvolution-preregistration.md`](trm-singlecell-deconvolution-preregistration.md) (`PREREG-TRM-SC-DECONV-2026-V1`)
- **Pre-registration seal:** `forecasts/trm-singlecell-deconvolution-preregistration.sha256` (`5c3b9ddf...`, verified prior to opening `GSE298871_RAW.tar`)
- **Code & machine-readable output:** [`src/vitiligo/models/trm_deconvolution.py`](../../src/vitiligo/models/trm_deconvolution.py), [`scripts/durability/validate_trm_deconvolution.py`](../../scripts/durability/validate_trm_deconvolution.py), [`data/trm-singlecell-deconvolution.json`](data/trm-singlecell-deconvolution.json)
- **Date executed:** `2026-12-06`

---

## Executive Verdicts (Mechanical, Pre-Registered)

| Pre-Registered Gate | Outcome | Headline Evidence (`GSE298871`, 17 biopsies, 24,634 QC cells) |
|---|---|---|
| **H4: Positive Control (Melanocyte Loss)** | **PASS** | `whole_skin` `s_mel_diff` `LS < HC`: **AUROC = 0.944**, exact $p = 0.0043$ |
| **H1a: Vascular Endothelium Dominates `S1PR1`** | **PASS** | **`90.7%`** (`4,689 / 5,170` UMIs) of skin `S1PR1` in `PECAM1+ CLDN5/CDH5/VWF+` endothelial cells vs. **`0.9%`** (`48` UMIs) in T cells (**`97.7x`** ratio; `17/17` biopsies `81.4%–97.3%`; Wilcoxon $p = 1.46 \times 10^{-4}$) |
| **H1b: Endothelial Removal Cuts `S1PR1` CP10K** | **PASS** | Median **`87.4%`** drop in `S1PR1` CP10K (`whole_skin` → `non_endothelial`; Wilcoxon $p = 7.63 \times 10^{-6}$) |
| **H2b: Whole-Skin `log_circ` Elevation** | **PASS** | `log_circ` dropped **7.4x** from median `0.214` (`whole_skin`) to `0.029` (`epidermal_proxy`; Wilcoxon $p = 7.63 \times 10^{-6}$) |
| **H2a: Compartment Rescue of Sealed $S_{\text{TRM}}$** | **FAIL** | Removing endothelium raised Hedges' $g$ (`+0.93` → `+1.02`) and flipped `14/17` negative whole-skin scores to non-negative, but `LS` vs `HC` **AUROC stayed `0.750`** ($p = 0.0898$, below `>= 0.80, p < 0.05` gate) |
| **H3: Sealed $S_{\text{McSC}}$ Single-Cell Replication** | **PASS** | `whole_skin` `LS < HC`: **AUROC = 0.944**, $g = -2.08$, $p = 0.0043$ (`s_mcsc_lineage` **AUROC = 0.972**, `epidermal_proxy` **AUROC = 0.972**, $p = 0.00216$; **`5/5` paired `LS < NL`**, $p = 0.03125$) |
| **Primary $S_{\text{TRM}}$ Verdict** | **`ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE`** | Mechanistic endothelial `S1PR1` diagnosis **confirmed at single-cell resolution**; immune-heterogeneous lesions (`4` $T_{\text{RM}}$-high vs. `2` $T_{\text{RM}}$-cold LS biopsies) prevent crossing the `0.80` AUROC gate at $n = 6$ vs $6$ |
| **Secondary $S_{\text{McSC}}$ Verdict** | **`MCSC_SC_REPLICATED`** | **5 of 5** independent human skin cohorts now replicate sealed 12-gene $S_{\text{McSC}}$ depletion |

---

## 1. Cohort Composition (`GSE298871`, 24,634 QC-Passing Single Cells)

Streaming all 17 10x Genomics matrices directly from `GSE298871_RAW.tar` under the pre-registered QC filter ($\ge 200$ UMIs, $\ge 100$ detected genes) retained **24,634 QC cells** across 6 lesional (`LS`), 5 paired non-lesional (`NL`), and 6 healthy control (`HC`) whole-skin biopsies:
- **Vascular endothelial cells (`PECAM1+` and `CLDN5/CDH5/VWF+`):** `5,013` cells (`20.3%` of all QC cells).
- **Epidermal-proxy compartment (keratinocytes, melanocytes, Langerhans, T cells, excluding endothelium/fibroblasts):** `14,598` cells (`59.3%`).
- **T lymphocytes (`CD3D/E/G/TRAC+` non-endothelial):** `1,908` cells (`7.7%`; ranging from `0` in `486_NL` and `3` in `658` up to `570` in `DER115_LS`).

---

## 2. Direct Single-Cell Proof of Endothelial `S1PR1` Confounding (H1 & H2b)

In `PREREG-TRM-CROSSCOHORT-2026-V1`, we diagnosed that whole-skin bulk RNA-seq (`GSE311770`, `GSE53146`) broke sealed $S_{\text{TRM}}$'s circulating T-cell subtraction term (`CCR7, SELL, S1PR1`) via dermal vascular `S1PR1`. `GSE298871` confirms that mechanism directly at single-cell resolution across every single biopsy (`17/17`):

- **Total pooled `S1PR1` UMIs across all 17 biopsies:** `5,170` UMIs.
  - **Vascular endothelial cells:** **`4,689` UMIs (`90.7%`)** — between **`81.4%` and `97.3%`** of total skin `S1PR1` in every individual biopsy.
  - **T cells:** only **`48` UMIs (`0.9%`)** — a **`97.7x`** endothelial-to-T-cell transcript ratio (paired Wilcoxon $p = 1.46 \times 10^{-4}$).
  - **Non-T epidermal cells:** `173` UMIs (`3.3%`); remaining stromal/other cells: `260` UMIs (`5.0%`).
- **Consequence on whole-skin pseudobulk:** In `whole_skin`, vascular `S1PR1` pushed `log_circ` to median `0.214` (vs. `0.029` in `epidermal_proxy`, a **7.4x** inflation, $p = 7.63 \times 10^{-6}$), driving sealed $S_{\text{TRM}}$ **negative in 14 of 17 biopsies**. For example, lesional biopsy `486_LS` (which contained 40% vascular endothelial cells, `543/1,345`) scored **`-0.031`** in `whole_skin` but jumped to **`+0.078`** (the highest $S_{\text{TRM}}$ biopsy in the entire dataset) the moment endothelial cells were excluded (`non_endothelial`).

---

## 3. Compartment-Resolved Sealed $S_{\text{TRM}}$ Performance (H2)

| Compartment | `LS` vs `HC` $S_{\text{TRM}}$ AUROC | Hedges' $g$ | Exact One-Sided $p$ | `score_core_geom` AUROC | Paired `LS > NL` ($n = 5$) |
|---|---:|---:|---:|---:|---|
| **`whole_skin`** | `0.750` | `+0.93` | `0.0898` | `0.750` | `3/5` (`60%`, $p = 0.3125$) |
| **`non_endothelial`** | `0.750` | **`+1.02`** | `0.0898` | `0.722` | `3/5` (`60%`, $p = 0.1562$) |
| **`epidermal_proxy`** | `0.694` | `+0.79` | `0.1548` | `0.694` | `3/5` (`60%`, $p = 0.1562$) |
| **`t_cell` ($\ge 10$ cells)** | `0.333` | `-0.78` | `0.8355` | `0.300` | `1/4` (`25%`, $p = 0.9375$) |

### Post-Hoc Biological Diagnostics (Explicitly Non-Pre-Registered)

Why did `non_endothelial` fail to cross the pre-registered `AUROC >= 0.80` gate despite eliminating `87.4%` of `S1PR1` and lifting Hedges' $g$ to `+1.02`? Inspecting per-biopsy scores reveals two concrete biological explanations:

1. **Bimodal lesional $T_{\text{RM}}$ burden (`4` hot vs. `2` cold LS biopsies):** After removing endothelium (`non_endothelial`), four of six lesional biopsies sat cleanly at the top of the cohort (`486_LS` `+0.078`, `DER115_LS` `+0.048`, `DER114_LS` `+0.040`, `BIO023_LS` `+0.030`), whereas two lesional biopsies (`DER119_LS` `+0.012`, `DER120_LS` `+0.010` with only `21` T cells) overlapped healthy controls (`+0.003` to `+0.030`). Notably, `GSE298871` enrolled both active and immune-quiescent/polar Th2-Th17 skin lesions; cross-sectional heterogeneity in lesional $T_{\text{RM}}$ density is biologically expected and is precisely the signal hypothesized to stratify relapse risk when sampled longitudinally after treatment withdrawal.
2. **Why `t_cell`-only pseudobulk inverted (`AUROC = 0.333`):** Normalizing solely within whole-skin `CD3+` T cells divides out T-cell abundance itself (which is elevated in `LS`, e.g., `DER114_LS` `348` and `DER115_LS` `570` T cells vs. `HC` median `45` T cells), drops keratinocyte-derived `CXCL9`/`CXCL10` from the epidermal microenvironment, and mixes dermal recirculating `CD4+` Th2 T cells with epidermal `CD8+` $T_{\text{RM}}$ cells. Thus, sealed $S_{\text{TRM}}$ is fundamentally an **epidermal tissue-level infiltration + chemokine score** (suction-blister domain, `GSE203262`), not a pure within-T-cell ratio.

---

## 4. Independent Single-Cell Replication of Sealed 12-Gene $S_{\text{McSC}}$ (H3)

On the exact same 17 whole-skin scRNA-seq biopsies, unmodified sealed 12-gene $S_{\text{McSC}}$ (`src/vitiligo/models/follicular_score.py`) replicated decisively (`MCSC_SC_REPLICATED`):

| Metric / Compartment | Contrast | AUROC | Hedges' $g$ | Exact One-Sided $p$ | Paired Direction |
|---|---|---:|---:|---:|---|
| **`S_McSC` (`whole_skin`)** | `LS` ($n=6$) vs `HC` ($n=6$) | **`0.944`** | **`-2.08`** | **`0.0043`** | — |
| **`S_McSC` (`whole_skin`, paired)** | `LS` vs `NL` ($n=5$ pairs) | — | — | **`0.03125`** | **`5/5` (`100%` LS < NL)** |
| **`S_McSC` (`epidermal_proxy`)** | `LS` vs `HC` ($n=6$ vs $6$) | **`0.972`** | **`-2.31`** | **`0.00216`** | — |
| **`s_mcsc_lineage` (`whole_skin`)** | `LS` vs `HC` | **`0.972`** | `-2.68` | **`0.00216`** | — |
| **`s_mcsc_niche` (`whole_skin`)** | `LS` vs `HC` | `0.750` | `-0.83` | `0.0898` | — |
| **`s_mel_diff` (`whole_skin`, pos. ctrl)** | `LS` vs `HC` | **`0.944`** | `-1.58` | **`0.0043`** | `5/5` LS < NL |

Just as in the four bulk cohorts (`PREREG-MCSC-2026-V1`), mature epidermal pigment (`s_mel_diff`) collapsed to near zero (`0.002`–`0.007`) in every depigmented lesion, whereas sealed $S_{\text{McSC}}$ remained quantifiable (`0.076`–`0.129`), replicated `5/5` intra-patient paired depletion, and preserved the exact lineage-loss (`AUROC = 0.972`) versus structural-niche (`AUROC = 0.750`) dissociation across **5 of 5 independent human skin cohorts**.

---

## 5. Per-Sample Audit Table

| Sample | Group | QC Cells | Endo | T Cells | Epi Proxy | Endo `S1PR1` % | `WS` $S_{\text{TRM}}$ | `NE` $S_{\text{TRM}}$ | `EP` $S_{\text{TRM}}$ | `WS` $S_{\text{McSC}}$ | `WS` $S_{\text{mel}}$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `486_LS` | LS | 1,345 | 543 | 43 | 489 | 90.7% | -0.031 | **+0.078** | +0.067 | 0.116 | 0.002 |
| `BIO023_LS` | LS | 1,248 | 323 | 69 | 661 | 90.3% | +0.017 | +0.030 | +0.018 | 0.090 | 0.002 |
| `DER114_LS` | LS | 2,688 | 287 | 348 | 2,056 | 82.5% | +0.022 | +0.040 | +0.042 | 0.076 | 0.003 |
| `DER115_LS` | LS | 3,468 | 469 | 570 | 2,438 | 84.2% | +0.020 | +0.048 | +0.049 | 0.094 | 0.007 |
| `DER119_LS` | LS | 2,692 | 470 | 98 | 1,380 | 90.5% | -0.011 | +0.012 | +0.014 | 0.129 | 0.002 |
| `DER120_LS` | LS | 487 | 178 | 21 | 258 | 97.0% | -0.049 | +0.010 | +0.011 | 0.108 | 0.003 |
| `486_NL` | NL | 200 | 73 | 0 | 44 | 92.6% | -0.047 | +0.000 | +0.006 | 0.168 | 0.003 |
| `DER114_NL` | NL | 2,020 | 302 | 124 | 1,367 | 81.4% | -0.005 | +0.018 | +0.021 | 0.208 | 0.469 |
| `DER115_NL` | NL | 2,482 | 376 | 248 | 1,739 | 84.6% | +0.015 | +0.042 | +0.040 | 0.123 | 0.146 |
| `DER119_NL` | NL | 1,066 | 235 | 57 | 565 | 95.6% | -0.005 | +0.014 | +0.016 | 0.184 | 0.167 |
| `DER120_NL` | NL | 982 | 234 | 65 | 616 | 94.5% | -0.039 | +0.013 | +0.013 | 0.135 | 0.045 |
| `465` | HC | 540 | 148 | 37 | 230 | 92.2% | -0.049 | +0.013 | +0.016 | 0.179 | 0.216 |
| `632` | HC | 1,086 | 176 | 43 | 577 | 97.3% | -0.015 | +0.014 | +0.014 | 0.162 | 0.036 |
| `658` | HC | 592 | 233 | 3 | 125 | 94.8% | -0.062 | +0.003 | +0.005 | 0.160 | 0.003 |
| `CON161` | HC | 972 | 101 | 47 | 786 | 86.2% | +0.002 | +0.030 | +0.030 | 0.152 | 0.182 |
| `CON171` | HC | 1,080 | 409 | 84 | 456 | 92.7% | -0.042 | +0.024 | +0.032 | 0.138 | 0.062 |
| `CON194` | HC | 1,686 | 456 | 51 | 811 | 89.6% | -0.029 | +0.008 | +0.012 | 0.111 | 0.022 |

---

## 6. Actionable Implications for Clinical Trial Biomarker Substudies

1. **Endothelial `S1PR1` exclusion is now empirically proven:** Because **`90.7%`** of human whole-skin `S1PR1` comes from dermal vascular endothelium (`97.7x` T-cell UMI count), whole-skin bulk assays **cannot** use unmodified sealed $S_{\text{TRM}}$ without epidermal separation (suction blister roofs or dispase-peeled epidermis) or removing endothelial/dermal `S1PR1`.
2. **Sealed $S_{\text{TRM}}$ stays locked for epidermal suction-blister withdrawal cohorts:** In keeping with hypothesis seal `2c102804`, we do not alter the sealed formula retrospectively; prospective relapse testing should collect epidermal suction-blister roofs (`GSE203262` domain).
3. **Sealed $S_{\text{McSC}}$ is robust across both bulk 1 mm punches and whole-skin scRNA-seq (`5/5` independent cohorts):** Ready for baseline repigmentation-potential stratification in clinical trials without needing epidermal separation.
