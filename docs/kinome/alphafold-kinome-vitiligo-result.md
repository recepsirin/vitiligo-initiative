# AlphaFold Kinome Pre-Registered Vitiligo Signaling Audit (Seal #24)

> **Pre-registration:** `PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1` (SHA-256 `e50016faa7ce`, sealed `2026-12-12T23:36:15Z`, verified `True`)  
> **License & Causal Rung:** AlphaFold Kinome data are licensed under **CC BY-NC 4.0** (non-commercial research only; excluded from the Apache-2.0 / CC BY 4.0 Knowledge Graph release). All predictions sit strictly **below `perturbation_in_vitro`** (`in_silico_structural_prediction`).

## Headline Verdicts

| Arm / Gate | Mechanical Verdict | Key Metric |
|---|---|---|
| **Arm 1 — Gate 1 Calibration (`K1a`/`K1b`/`K1c`)** | **`AF_KINOME_VITILIGO_CALIBRATED`** | `7/12` top-15 (`3/12` top-5, binom $p = 1.10e-07$); median rank `9.0`; Wilcoxon $p = 0.00195$; Tyr residues `0` |
| **Arm 2 — Human-Mouse Conservation (`K2`)** | **`HUMAN_MOUSE_KINOME_CONSERVED`** | `17` conserved pairs across `5` shared substrates (`OR = 52.821`, Fisher $p = 1.79e-11$); `0/7` zero-KG white-space targets covered |
| **Arm 3 — Skin/Immune Expression Pruning (`K3`)** | **Atlas Filter Applied** | Raw top-5 pruning: **`11.8%`** (`4/34` unexpressed); conserved pruning: `17.6%` (`14/17` retained); `8` IFN-$\gamma$/lesional upregulated kinases |
| **Arm 4 — Druggability & Axis Conflict (`K4`)** | **Portfolio Triage Complete** | `11` conserved skin-expressed kinases (`0` with structured ChEMBL/DrugCentral KG inhibitors); `5` immune/barrier-selective, `5` regenerative-selective, `0` dual-axis conflict liabilities |

---

## 1. Arm 1 (Gate 1): Canonical Vitiligo Ser/Thr Positive-Control Calibration

| Control | Substrate & Site | Site Trust | Canonical Kinase(s) | Best Rank / N | Score | Top-15 | Top-3 AF-Kinome Predicted |
|---|---|---|---|---:|---:|---|---|
| `C01_STAT1_S727` | `STAT1` `727S` | `very high` | `CDK8`, `MAPK14` | 6 / 372 (`MAPK14`) | 0.390 | PASS | `MAPK13` (0.42), `MAPK8` (0.41), `MAPK3` (0.40) |
| `C02_STAT1_S708` | `STAT1` `708S` | `low` | `IKBKE` | 2 / 372 (`IKBKE`) | 0.270 | PASS | `CHUK` (0.28), `IKBKE` (0.27), `IKBKB` (0.22) |
| `C03_STAT1_T749` | `STAT1` `749T` | `high` | `IKBKB` | 62 / 372 (`IKBKB`) | 0.040 | MISS | `NEK9` (0.38), `NEK2` (0.32), `SLK` (0.26) |
| `C04_MITF_S180` | `MITF` `180S` | `—` | `MAPK1`, `MAPK3` | Absent | — | MISS | — |
| `C05_MITF_S405` | `MITF` `405S` | `very low` | `GSK3B` | 11 / 372 (`GSK3B`) | 0.050 | PASS | `IKBKB` (0.18), `MAPKAPK2` (0.18), `TBK1` (0.14) |
| `C06_MITF_S516` | `MITF` `516S` | `medium` | `RPS6KA1` | 28 / 372 (`RPS6KA1`) | 0.050 | MISS | `PRKACB` (0.34), `PRKACA` (0.30), `PRKACG` (0.24) |
| `C07_CTNNB1_S33` | `CTNNB1` `33S` | `very high` | `GSK3B` | 13 / 372 (`GSK3B`) | 0.190 | PASS | `TBK1` (0.37), `IKBKE` (0.35), `IKBKB` (0.33) |
| `C08_CTNNB1_S37` | `CTNNB1` `37S` | `medium` | `GSK3B` | 9 / 372 (`GSK3B`) | 0.150 | PASS | `IKBKB` (0.35), `CHUK` (0.32), `IKBKE` (0.26) |
| `C09_CTNNB1_T41` | `CTNNB1` `41T` | `high` | `GSK3B` | 3 / 372 (`GSK3B`) | 0.380 | PASS | `CSNK1D` (0.43), `CSNK1E` (0.41), `GSK3B` (0.38) |
| `C10_NLRP1_T112` | `NLRP1` `112T` | `—` | `MAPK14`, `MAPK11`, `MAP3K20` | Absent | — | MISS | — |
| `C11_NLRP3_S198` | `NLRP3` `198S` | `medium` | `MAPK8` | 3 / 372 (`MAPK8`) | 0.210 | PASS | `MAPK14` (0.29), `MAPK13` (0.22), `MAPK8` (0.21) |
| `C12_FOXP3_S19` | `FOXP3` `19S` | `—` | `CDK2` | Absent | — | MISS | — |

### Exploratory Literature Controls (Excluded from Gate 1 Primary Statistic)

| Control | Substrate & Site | Site Trust | Expected Kinase(s) | Best Rank / N | Score | Top-3 AF-Kinome Predicted |
|---|---|---|---|---:|---:|---|
| `E01_CTNNB1_S45` | `CTNNB1` `45S` | `very high` | `CSNK1A1` | 3 / 372 (`CSNK1A1`) | 0.510 | `CSNK1D` (0.53), `CSNK1E` (0.53), `CSNK1A1` (0.51) |
| `E02_SOX9_S181` | `SOX9` `181S` | `very high` | `PRKACA` | 7 / 372 (`PRKACA`) | 0.360 | `RPS6KA3` (0.47), `PRKACB` (0.44), `RPS6KA2` (0.42) |
| `E03_PDE4B_S133` | `PDE4B` `133S` | `medium` | `PRKACA` | 2 / 372 (`PRKACA`) | 0.290 | `PRKACB` (0.32), `PRKACA` (0.29), `PRKACG` (0.23) |
| `E04_PDE4B_S659` | `PDE4B` `659S` | `medium` | `MAPK1`, `MAPK3` | 1 / 372 (`MAPK1`) | 0.360 | `MAPK1` (0.36), `MAPK3` (0.35), `MAPK13` (0.32) |

---

## 2. Arm 2 & 3: Zero-KG White-Space Target Bridges (Human-Mouse Conserved & Compartment-Expressed)

| White-Space Target (`0` KG drugs) | Conserved & Skin-Expressed Kinases | Structurally Druggable Kinases | Top Upstream Ser/Thr Kinase Bridges |
|---|---:|---:|---|
| **`IL15RA`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`IL1RN`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`IL21R`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`IL2RG`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`IL7R`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`ITGA6`** | 0 | 0 | None passing high/very-high + conservation + expression |
| **`LAMC2`** | 0 | 0 | None passing high/very-high + conservation + expression |

---

## 3. Arm 4 (Primary Sealed `score >= 0.50`): Multi-Axis Kinase Triage

| Kinase | Family | Triage Class | Immune/Barrier Substrates | Regen/Tolerance Substrates | Negative Control / Other | Structured KG Inhibitors |
|---|---|---|---|---|---|---|
| **`GRK6`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB` | `S1PR1` | 0 structured (0 lit) |
| **`GRK5`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB` | `S1PR1` | 0 structured (0 lit) |
| **`GRK2`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB` | `S1PR1` | 0 structured (0 lit) |
| **`GRK3`** | `GRK` | `OTHER_NON_CORE` | — | — | `S1PR1` | 0 structured (0 lit) |
| **`PLK1`** | `PLK` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT1` | — | — | 0 structured (0 lit) |
| **`CSNK1D`** | `CK1` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKCB`** | `PKC` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `JAK1` | — | — | 0 structured (0 lit) |
| **`PRKCZ`** | `PKC` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `JAK1` | — | — | 0 structured (0 lit) |
| **`CSNK1A1`** | `CK1` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKCA`** | `PKC` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `JAK1` | — | — | 0 structured (0 lit) |
| **`PRKCI`** | `PKC` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `JAK1` | — | — | 0 structured (0 lit) |

### Arm 3 Compartment-Expression Pruning Spotlight (Primary `score >= 0.50`)

Conserved human-mouse high-confidence predictions removed because the kinase is absent from the target's human vitiligo skin/immune compartment:

| Substrate | Compartment | Pruned Kinase | Human Score | Mel TPM (`GSE129921`) | Explant TPM (`GSE234070`) | Punch CPM (`GSE311770`) |
|---|---|---|---:|---:|---:|---:|
| `EDNRB` | `melanocyte_skin` | **`GRK1`** | 0.63 | 0.00 | 0.01 | 0.00 |
| `EDNRB` | `melanocyte_skin` | **`GRK4`** | 0.55 | 0.16 | 0.44 | 7.58 |
| `S1PR1` | `cd8_trm_skin` | **`GRK4`** | 0.57 | 0.16 | 0.44 | 7.58 |

---

## 4. IFN-$\gamma$-Inducible or Vitiligo-Lesional Upregulated Candidate Kinases

| Kinase | Regulation in Cached Human Cohorts | Conserved Skin-Expressed Vitiligo Substrates |
|---|---|---|
| **`ATR`** | GSE234070_IFNg(+1.02,p=0.0002) | *(human-only)* |
| **`CHUK`** | GSE234070_IFNg(+1.62,p=0.0002) | *(human-only)* |
| **`CSNK1A1`** | GSE234070_IFNg(+0.64,p=0.0002) | `CTNNB1` |
| **`GRK5`** | GSE234070_IFNg(+0.74,p=0.0009) | `EDNRB`, `S1PR1` |
| **`GRK6`** | GSE234070_IFNg(+1.38,p=0.0002) | `EDNRB`, `S1PR1` |
| **`PRKCI`** | GSE234070_IFNg(+0.53,p=0.0006) | `JAK1` |
| **`PRKDC`** | GSE234070_IFNg(+1.12,p=0.0002) | *(human-only)* |
| **`STK3`** | GSE129921_IFNg(+0.92,p=0.0073), GSE234070_IFNg(+1.07,p=0.0002) | *(human-only)* |

---

## 5. Exploratory Post-Hoc Calibrated Sensitivity Analysis (`score >= 0.25`)

> **Post-hoc exploratory companion (separate from locked `score >= 0.50` primary gates above).** Across all 38 human substrates, AlphaFold Kinome's `high`/`very high` top-5 multi-class probability scores had median `0.35`, 75th percentile `0.43`, 90th percentile `0.51`, and maximum `0.63`, and Gate 1 canonical true hits scored `0.15-0.43`. Relaxing the discovery threshold to `0.25` yields **`112`** human-mouse conserved pairs across **`19`** shared substrates (`OR = 34.295`, Fisher $p = 3.09e-78$), retains **`100/112`** pairs after pruning `12` non-skin/neural/retinal kinases (`10.7%`), bridges **`3/7`** zero-KG white-space targets, and classifies **`50`** skin-expressed kinases (`4` with structured KG inhibitors; `9` immune/barrier-selective, `26` regenerative-selective, `15` dual-axis conflict liabilities).

### 5.1 White-Space Target Bridges (`score >= 0.25`, Conserved & Compartment-Expressed)

| White-Space Target (`0` KG drugs) | Conserved & Skin-Expressed Kinases | Top Upstream Ser/Thr Kinase Bridges |
|---|---:|---|
| **`IL15RA`** | 0 | None |
| **`IL1RN`** | 0 | None |
| **`IL21R`** | 0 | None |
| **`IL2RG`** | 2 | `PRKCA` (326S=0.38; `DUAL_AXIS_CONFLICT_LIABILITY`), `PRKCB` (326S=0.35; `DUAL_AXIS_CONFLICT_LIABILITY`) |
| **`IL7R`** | 1 | `PRKAA1` (366S=0.39; `DUAL_AXIS_CONFLICT_LIABILITY`) |
| **`ITGA6`** | 1 | `PRKCA` (592T=0.34; `DUAL_AXIS_CONFLICT_LIABILITY`) |
| **`LAMC2`** | 0 | None |

### 5.2 Top 25 Conserved Skin-Expressed Kinases & Conflict Liabilities (`score >= 0.25`)

| Kinase | Family | Triage Class | Immune/Barrier Substrates | Regen/Tolerance Substrates | Negative Control / Other | Structured KG Inhibitors |
|---|---|---|---|---|---|---|
| **`CHUK`** | `IKK` | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL1B`, `STAT1` | `CTNNB1` | — | dexamethasone |
| **`IKBKB`** | `IKK` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `IL1B`, `STAT1`, `STAT3` | — | — | dexamethasone |
| **`MAPK3`** | `MAPK` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT1`, `STAT3` | — | — | Sorafenib, ulixertinib |
| **`PRKAA2`** | `CAMKL` | `AXIS_SELECTIVE_REGENERATIVE` | — | `SOX10` | — | ebastine |
| **`PRKCA`** | `PKC` | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL2RG`, `ITGA6`, `JAK1`, `TYK2` | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKCB`** | `PKC` | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL2RG`, `JAK1` | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKAA1`** | `CAMKL` | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL7R`, `STAT1` | `SOX10` | — | 0 structured (3 lit) |
| **`GRK2`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB`, `LGR5`, `MITF` | `S1PR1` | 0 structured (0 lit) |
| **`CSNK1D`** | `CK1` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `MITF`, `SOX10`, `SOX9` | — | 0 structured (0 lit) |
| **`CSNK1A1`** | `CK1` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `MITF`, `SOX10`, `SOX9` | — | 0 structured (0 lit) |
| **`CSNK1E`** | `CK1` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `MITF`, `SOX10` | — | 0 structured (0 lit) |
| **`PRKCZ`** | `PKC` | `DUAL_AXIS_CONFLICT_LIABILITY` | `JAK1`, `PDE4B` | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKCI`** | `PKC` | `DUAL_AXIS_CONFLICT_LIABILITY` | `JAK1`, `PDE4B` | `CTNNB1` | — | 0 structured (0 lit) |
| **`PRKACB`** | `PKA` | `DUAL_AXIS_CONFLICT_LIABILITY` | `NLRP3` | `CTNNB1`, `SOX9` | — | 0 structured (0 lit) |
| **`TBK1`** | `IKK` | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL1B`, `STAT1` | `CTNNB1` | — | 0 structured (0 lit) |
| **`MAPK13`** | `MAPK` | `DUAL_AXIS_CONFLICT_LIABILITY` | `STAT1`, `STAT3` | `SOX9` | — | 0 structured (0 lit) |
| **`GRK6`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB` | `S1PR1` | 0 structured (0 lit) |
| **`GRK5`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `EDNRB` | `S1PR1` | 0 structured (0 lit) |
| **`GRK3`** | `GRK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `MITF` | `S1PR1` | 0 structured (0 lit) |
| **`PRKDC`** | `PIKK` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `SOX9` | — | 0 structured (0 lit) |
| **`PLK1`** | `PLK` | `DUAL_AXIS_CONFLICT_LIABILITY` | `STAT1` | `CTNNB1` | — | 0 structured (0 lit) |
| **`IKBKE`** | `IKK` | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `IL1B`, `STAT1` | — | — | 0 structured (0 lit) |
| **`PAK1`** | `STE20` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `KIT` | — | 0 structured (0 lit) |
| **`RPS6KA2`** | `RSK` | `DUAL_AXIS_CONFLICT_LIABILITY` | `STAT1` | `SOX9` | — | 0 structured (0 lit) |
| **`PAK3`** | `STE20` | `AXIS_SELECTIVE_REGENERATIVE` | — | `CTNNB1`, `KIT` | — | 0 structured (0 lit) |

---

## 6. Governance & Limitations

- **Ser/Thr scope only:** AlphaFold Kinome (Dec 2026) excludes tyrosine kinases (`JAK1/2/3`, `TYK2`, `KIT`); empirical scope guard confirmed `0` tyrosine residues and `0` tyrosine kinases in top-5 predictions.
- **No phosphosite sign:** High-confidence structural predictions do not specify whether phosphorylation activates, stabilizes, or degrades the target; every hit requires wet-lab validation (`< perturbation_in_vitro`).
- **Non-commercial license boundary:** Raw AlphaFold Kinome outputs and derived scores are licensed under `CC BY-NC 4.0` and kept strictly outside our Apache-2.0 / `CC BY 4.0` Knowledge Graph release.
