# Single-Cell & 8 µm Spatial Co-Residency Audit of AlphaFold Kinome Edges in Human Vitiligo Skin (Seal #26)

> **Pre-registration:** `PREREG-KINOME-SINGLECELL-SPATIAL-CORESIDENCY-2026-V1` (SHA-256 `0bf7fbafb76c...`, verified=`True`).  
> **License & Causal Rung:** CC BY-NC 4.0 (upstream AlphaFold Kinome) / CC BY-SA 3.0 (ChEMBL 37); strictly `< perturbation_in_vitro` (`observational_human_singlecell_spatial_coexpression`) and excluded from Apache-2.0 / CC BY 4.0 Knowledge Graph & Zenodo releases.

## Headline Verdicts

| Arm | Pre-Registered Question | Mechanical Verdict | Quantitative Result |
|---|---|---|---|
| **Arm 1 (`SC1`)** | Vascular positive-confounding control (`S1PR1`–`GRK2/5/6`) | **`SC1_VASCULAR_CONTROL_CAUGHT`** | `GSE298871`: **`92.3%`** (`1131/1225`) dual-positive cells are `Endothelial` vs. `1.4%` `T_Cell+Melanocyte`; `GSE326094` 32 µm vascular/epidermis **`15.678x`** (MW $p = 2.48e-22$, 256 µm block $p = 6.04e-04$) |
| **Arm 2 (`SC2`)** | Same-cell co-residency across all `111` accessible conserved edges | **`SC2_SINGLECELL_CORESIDENCY_FILTER_INFORMATIVE`** | **`16/16`** `VAL-KINOME-2026-V1` lead pairs `SC_CORESIDENT_VALIDATED`; across `111` edges: `90` co-resident, `9` stromal-segregated, `12` low-detection/segregated (**`11`** bulk-skin-passing edges reclassified) |
| **Arm 3 (`SC3`)** | Drug-target safety (`PKC` lineage deconvolution) & lesional persistence (`11` paired patients) | **`SC3A_PKC_IMMUNE_VS_MELANOCYTE_RESOLVED` / `SC3B_LESIONAL_TARGET_PERSISTENCE_CONFIRMED`** | `PRKCQ` T-cell-restricted=`True`, `PRKCB` T-cell-restricted=`True`; Tier 1A immune targets passing `>=80%` LS detection: **`4/4`** |
| **Arm 4 (`SC4`)** | 8 µm Visium HD spatial epidermal enrichment of regenerative kinase hubs (`GSE326094`) | **`SC4_SPATIAL_COMPARTMENT_SEPARATION_CONFIRMED`** | Pooled `CTNNB1`/`SOX9`–(`CSNK1`/`GSK3B`/`ROCK1/2`) `epidermis / dermal_vascular` ratio **`2.691x`** (`225/986` vs `24/283` tiles, MW $p = 4.36e-08$, 256 µm block $p = 2.03e-03$) |

---

## 1. Human Vitiligo Single-Cell & Spatial Cohort Footprint

- **`GSE298871` (Whole-skin scRNA-seq, `17` biopsies):** `24,634` QC cells — `Endothelial`: 5,013, `T_Cell`: 1,908, `Melanocyte`: 339, `Myeloid`: 1,948, `Keratinocyte`: 10,926, `Fibroblast`: 739, `Other`: 3,761
- **`GSE203262` (Suction-blister epidermis scRNA-seq, `6` paired patients):** `19,001` QC cells — `Endothelial`: 1, `T_Cell`: 1,537, `Melanocyte`: 95, `Myeloid`: 1,252, `Keratinocyte`: 16,112, `Fibroblast`: 0, `Other`: 4
- **`GSE326094` (Intact 8 µm Visium HD FFPE human vitiligo skin):** `117,559` 8 µm bins -> `4,189` QC 32 µm tiles (`epidermis`: 986, `dermal_vascular`: 283, `dermal_stroma`: 1,640); `48/50` conserved kinases & `17/18` substrates have FFPE probes.

---

## 2. `VAL-KINOME-2026-V1` Lead Kinase–Substrate Single-Cell Co-Residency (`16` Pairs)

| Substrate | Kinase | Protocol Tier | Pooled Dual Cells | Target Dual | Mel | T_Cell | Myeloid | Kerat | Stromal | Kinase Target % (CP10K) | Single-Cell Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| `STAT1` | **`MAPK14`** | Tier 1A Immune (BMS-582949 / Losmapimod / ARRY-797) | 1,468 | 1,072 | 7 | 129 | 224 | 719 | 358 | 12.3% (0.25) | **`SC_CORESIDENT_VALIDATED`** |
| `IL1B` | **`IKBKB`** | Tier 1A Immune (BI 605906 probe) | 17 | 17 | 0 | 4 | 12 | 1 | 0 | 9.8% (0.18) | **`SC_CORESIDENT_VALIDATED`** |
| `STAT1` | **`IKBKB`** | Tier 1A Immune (BI 605906 probe) | 1,336 | 852 | 7 | 103 | 145 | 604 | 458 | 9.8% (0.18) | **`SC_CORESIDENT_VALIDATED`** |
| `STAT1` | **`IKBKE`** | Tier 1A Immune (BAY-985 probe) | 282 | 268 | 1 | 40 | 49 | 179 | 12 | 2.6% (0.04) | **`SC_CORESIDENT_VALIDATED`** |
| `PDE4B` | **`NEK7`** | Tier 1A Immune (Ofirnoflast / NK7-902) | 941 | 692 | 7 | 82 | 256 | 347 | 167 | 12.8% (0.28) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`ROCK1`** | Tier 1B Regen (Netarsudil / Ripasudil) | 3,956 | 1,929 | 56 | 281 | 526 | 1,873 | 1,022 | 15.2% (0.35) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`ROCK2`** | Tier 1B Regen (Netarsudil / Ripasudil / Verosudil) | 3,274 | 1,480 | 42 | 173 | 430 | 1,438 | 966 | 11.9% (0.28) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`GSK3B`** | Tier 1B Regen (Tideglusib / Indirubin) | 3,340 | 1,739 | 38 | 221 | 447 | 1,701 | 762 | 14.2% (0.34) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`CSNK1A1`** | Tier 1B Regen (CK1 hub) | 8,692 | 5,684 | 65 | 705 | 836 | 5,619 | 1,225 | 49.8% (2.00) | **`SC_CORESIDENT_VALIDATED`** |
| `MITF` | **`CSNK1D`** | Tier 1B Regen (JNJ-6204 probe) | 517 | 271 | 49 | 28 | 101 | 222 | 91 | 13.2% (0.27) | **`SC_CORESIDENT_VALIDATED`** |
| `SOX9` | **`GSK3B`** | Tier 1B Regen (Tideglusib / Indirubin) | 1,291 | 784 | 9 | 61 | 301 | 775 | 34 | 14.2% (0.34) | **`SC_CORESIDENT_VALIDATED`** |
| `JAK1` | **`PRKCA`** | Tier 2 Dual-Axis (Sotrastaurin / Ruboxistaurin) | 1,388 | 1,100 | 17 | 181 | 158 | 761 | 156 | 6.9% (0.14) | **`SC_CORESIDENT_VALIDATED`** |
| `JAK1` | **`PRKCB`** | Tier 2 Dual-Axis (Ruboxistaurin / Sotrastaurin) | 824 | 745 | 1 | 136 | 196 | 413 | 48 | 5.1% (0.12) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`PRKCA`** | Tier 2 Conflict (Sotrastaurin) | 1,221 | 775 | 18 | 121 | 140 | 757 | 113 | 6.4% (0.14) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`PRKCB`** | Tier 2 Conflict (Ruboxistaurin) | 778 | 429 | 1 | 96 | 202 | 428 | 27 | 3.4% (0.07) | **`SC_CORESIDENT_VALIDATED`** |
| `CTNNB1` | **`PRKCD`** | Tier 2 Conflict (Sotrastaurin) | 1,252 | 890 | 9 | 129 | 170 | 881 | 52 | 6.0% (0.11) | **`SC_CORESIDENT_VALIDATED`** |

---

## 3. Single-Cell Lineage Safety Profile of `VAL-KINOME-2026-V1` Targets & PKC Isoforms (`GSE298871 + GSE203262`)

| Kinase | Melanocyte % (CP10K) | T_Cell % (CP10K) | Myeloid % (CP10K) | Keratinocyte % (CP10K) | Endothelial % (CP10K) | Fibroblast % (CP10K) | T_Cell / Mel CP10K |
|---|---|---|---|---|---|---|---:|
| **`MAPK14`** | 8.8% (0.31) | 13.0% (0.25) | 18.7% (0.30) | 11.5% (0.24) | 18.3% (0.41) | 15.8% (0.66) | 0.80x |
| **`IKBKB`** | 6.9% (0.22) | 11.0% (0.20) | 12.8% (0.17) | 9.3% (0.18) | 24.0% (0.55) | 7.4% (0.29) | 0.90x |
| **`IKBKE`** | 0.9% (0.03) | 3.5% (0.06) | 3.1% (0.03) | 2.4% (0.04) | 0.6% (0.01) | 0.5% (0.02) | 2.28x |
| **`NEK7`** | 15.0% (0.51) | 15.0% (0.30) | 21.1% (0.41) | 11.4% (0.25) | 22.9% (0.54) | 15.4% (0.68) | 0.59x |
| **`ROCK1`** | 26.5% (0.91) | 21.7% (0.47) | 30.1% (0.56) | 15.0% (0.34) | 35.8% (1.14) | 22.7% (1.08) | 0.52x |
| **`ROCK2`** | 19.1% (0.68) | 11.4% (0.24) | 20.8% (0.47) | 11.7% (0.28) | 32.8% (1.03) | 19.9% (0.94) | 0.35x |
| **`GSK3B`** | 18.2% (0.66) | 16.2% (0.33) | 22.9% (0.54) | 14.1% (0.33) | 25.8% (0.66) | 15.0% (0.66) | 0.51x |
| **`CSNK1A1`** | 32.7% (1.19) | 45.9% (1.85) | 49.4% (1.72) | 50.1% (2.00) | 44.4% (1.46) | 26.8% (1.21) | 1.56x |
| **`CSNK1D`** | 13.4% (0.40) | 14.2% (0.26) | 20.9% (0.32) | 13.2% (0.27) | 19.9% (0.44) | 10.3% (0.40) | 0.65x |
| **`CSNK1E`** | 21.7% (0.79) | 12.8% (0.26) | 22.5% (0.40) | 14.6% (0.31) | 34.4% (0.95) | 22.9% (1.04) | 0.33x |
| **`PRKCA`** | 7.1% (0.25) | 10.8% (0.20) | 7.3% (0.12) | 6.3% (0.14) | 3.2% (0.08) | 8.4% (0.43) | 0.81x |
| **`PRKCB`** | 0.9% (0.03) | 7.8% (0.16) | 16.2% (0.35) | 3.4% (0.07) | 1.1% (0.03) | 1.5% (0.06) | 6.36x |
| **`PRKCD`** | 5.3% (0.15) | 6.7% (0.12) | 10.3% (0.14) | 6.0% (0.11) | 1.3% (0.02) | 2.7% (0.10) | 0.82x |
| **`PRKCI`** | 4.6% (0.14) | 10.4% (0.20) | 14.2% (0.25) | 9.7% (0.20) | 11.2% (0.23) | 8.2% (0.33) | 1.44x |
| **`PRKCZ`** | 5.8% (0.18) | 8.5% (0.14) | 8.2% (0.12) | 6.7% (0.13) | 2.3% (0.05) | 0.3% (0.01) | 0.81x |
| **`PRKCQ`** | 0.0% (0.00) | 10.2% (0.20) | 1.0% (0.01) | 0.3% (0.01) | 0.4% (0.01) | 0.1% (0.01) | inf |
| **`PRKD1`** | 12.2% (0.47) | 0.7% (0.03) | 3.4% (0.06) | 1.8% (0.06) | 11.8% (0.29) | 11.1% (0.56) | 0.05x |
| **`GRK2`** | 7.1% (0.20) | 12.5% (0.25) | 15.2% (0.24) | 4.9% (0.10) | 20.5% (0.43) | 6.6% (0.25) | 1.24x |
| **`GRK5`** | 3.5% (0.10) | 3.8% (0.07) | 5.5% (0.09) | 1.9% (0.04) | 24.6% (0.60) | 8.0% (0.34) | 0.63x |
| **`GRK6`** | 4.8% (0.14) | 14.3% (0.27) | 10.3% (0.14) | 6.8% (0.13) | 5.4% (0.10) | 1.9% (0.07) | 2.01x |
| **`GRK1`** | 0.0% (0.00) | 0.0% (0.00) | 0.1% (0.00) | 0.0% (0.00) | 0.0% (0.00) | 0.0% (0.00) | 0.00x |
| **`GRK4`** | 0.9% (0.03) | 2.3% (0.04) | 5.0% (0.06) | 2.3% (0.04) | 3.1% (0.06) | 4.5% (0.18) | 1.52x |

### Arm 3b — Tier 1A Immune Kinase Persistence Across `11` Paired Lesional Vitiligo Biopsies (`GSE298871` + `GSE203262`)

| Tier 1A Kinase | LS Biopsies Detected | % Detected | Median LS Epidermal/Immune CP10K | `>= 80%` Gate |
|---|---:|---:|---:|---|
| **`MAPK14`** | `11/11` | 100.0% | 0.306 | `PASS` |
| **`IKBKB`** | `11/11` | 100.0% | 0.201 | `PASS` |
| **`IKBKE`** | `11/11` | 100.0% | 0.039 | `PASS` |
| **`NEK7`** | `11/11` | 100.0% | 0.250 | `PASS` |

---

## 4. Bulk-Skin-Passing Edges Reclassified by Single-Cell Resolution (`GSE298871 + GSE203262`)

| Substrate | Kinase | Primary (`>=0.50`) | Pooled Dual | Target Dual | Stromal Dual | Kinase Target CP10K | Kinase Stromal CP10K | Single-Cell Class | Sub-Reason |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `STAT1` | **`RPS6KA2`** | `False` | 1,150 | 313 | 781 | 0.07 | 1.50 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `EDNRB` | **`GRK2`** | `True` | 438 | 77 | 300 | 0.10 | 0.42 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `EDNRB` | **`GRK5`** | `True` | 437 | 44 | 344 | 0.04 | 0.58 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `EDNRB` | **`GRK6`** | `True` | 162 | 42 | 95 | 0.13 | 0.10 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `S1PR1` | **`GRK2`** | `True` | 669 | 27 | 619 | 0.12 | 0.42 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `S1PR1` | **`GRK3`** | `True` | 95 | 9 | 86 | 0.07 | 0.08 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `S1PR1` | **`GRK5`** | `True` | 771 | 18 | 732 | 0.05 | 0.58 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `S1PR1` | **`GRK6`** | `True` | 195 | 15 | 175 | 0.15 | 0.10 | **`SC_VASCULAR_OR_STROMAL_SEGREGATED`** | `STROMAL_DOMINANT_COEXPRESSION` |
| `CTNNB1` | **`NEK2`** | `False` | 187 | 115 | 3 | 0.02 | 0.00 | **`SC_LOW_DETECTION_OR_SEGREGATED`** | `DROPOUT_OR_ABSENT` |
| `SOX10` | **`PRKAA2`** | `False` | 277 | 89 | 8 | 0.02 | 0.06 | **`SC_LOW_DETECTION_OR_SEGREGATED`** | `DROPOUT_OR_ABSENT` |
| `NLRP3` | **`PRKD1`** | `False` | 3 | 2 | 1 | 0.06 | 0.31 | **`SC_LOW_DETECTION_OR_SEGREGATED`** | `DROPOUT_OR_ABSENT` |

---

## 5. Intact 8 µm Visium HD Spatial Co-Detection (`GSE326094`, `32 µm` Tiles & `256 µm` Blocks)

| Substrate | Kinase | In Visium HD | Total Dual Tiles | Epidermis Dual (Rate) | Dermal Vascular Dual (Rate) | Dermal Stroma Dual | Epi / Vasc Ratio | Epi > Vasc MW $p$ | Block Wilcoxon $p$ |
|---|---|---|---:|---|---|---:|---:|---:|---:|
| `STAT1` | **`MAPK14`** | `True` | 18 | 17 (1.72%) | 1 (0.35%) | 0 | 4.88x | 4.29e-02 | 5.76e-03 |
| `IL1B` | **`IKBKB`** | `True` | 0 | 0 (0.00%) | 0 (0.00%) | 0 | 0.00x | 1.00e+00 | 1.00e+00 |
| `STAT1` | **`IKBKB`** | `True` | 21 | 20 (2.03%) | 1 (0.35%) | 0 | 5.74x | 2.58e-02 | 8.88e-03 |
| `STAT1` | **`IKBKE`** | `True` | 1 | 1 (0.10%) | 0 (0.00%) | 0 | inf | 2.97e-01 | 1.59e-01 |
| `PDE4B` | **`NEK7`** | `True` | 17 | 11 (1.12%) | 1 (0.35%) | 3 | 3.16x | 1.22e-01 | 1.73e-01 |
| `CTNNB1` | **`ROCK1`** | `True` | 96 | 74 (7.51%) | 10 (3.53%) | 7 | 2.12x | 8.95e-03 | 6.10e-02 |
| `CTNNB1` | **`ROCK2`** | `True` | 81 | 60 (6.08%) | 12 (4.24%) | 7 | 1.44x | 1.19e-01 | 1.97e-02 |
| `CTNNB1` | **`GSK3B`** | `True` | 51 | 46 (4.67%) | 1 (0.35%) | 3 | 13.20x | 3.57e-04 | 3.57e-03 |
| `CTNNB1` | **`CSNK1A1`** | `True` | 143 | 131 (13.29%) | 5 (1.77%) | 4 | 7.52x | 1.70e-08 | 6.76e-04 |
| `MITF` | **`CSNK1D`** | `True` | 45 | 33 (3.35%) | 3 (1.06%) | 9 | 3.16x | 2.06e-02 | 6.80e-02 |
| `SOX9` | **`GSK3B`** | `True` | 14 | 11 (1.12%) | 0 (0.00%) | 2 | inf | 3.73e-02 | 3.39e-02 |
| `JAK1` | **`PRKCA`** | `True` | 2 | 1 (0.10%) | 0 (0.00%) | 1 | inf | 2.97e-01 | 1.00e+00 |
| `JAK1` | **`PRKCB`** | `True` | 3 | 3 (0.30%) | 0 (0.00%) | 0 | inf | 1.77e-01 | 8.99e-02 |
| `CTNNB1` | **`PRKCA`** | `True` | 17 | 16 (1.62%) | 0 (0.00%) | 0 | inf | 1.56e-02 | 5.86e-03 |
| `CTNNB1` | **`PRKCB`** | `True` | 30 | 26 (2.64%) | 2 (0.71%) | 2 | 3.73x | 2.57e-02 | 1.17e-02 |
| `CTNNB1` | **`PRKCD`** | `True` | 102 | 99 (10.04%) | 0 (0.00%) | 1 | inf | 1.44e-08 | 2.18e-04 |
| `CTNNB1` | **`CSNK1D`** | `True` | 150 | 127 (12.88%) | 9 (3.18%) | 12 | 4.05x | 1.68e-06 | 2.96e-04 |
| `CTNNB1` | **`CSNK1E`** | `True` | 152 | 129 (13.08%) | 5 (1.77%) | 12 | 7.41x | 2.41e-08 | 4.42e-05 |
| `S1PR1` | **`GRK2`** | `True` | 25 | 5 (0.51%) | 15 (5.30%) | 4 | 0.10x | 1.00e+00 | 9.97e-01 |
| `S1PR1` | **`GRK5`** | `True` | 21 | 1 (0.10%) | 19 (6.71%) | 0 | 0.01x | 1.00e+00 | 9.91e-01 |
| `S1PR1` | **`GRK6`** | `True` | 15 | 4 (0.41%) | 9 (3.18%) | 2 | 0.13x | 1.00e+00 | 9.43e-01 |
| `EDNRB` | **`GRK2`** | `True` | 24 | 17 (1.72%) | 2 (0.71%) | 4 | 2.44x | 1.07e-01 | 2.96e-02 |
