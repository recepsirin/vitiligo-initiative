# Seal #32 Result: Topical Permeation (`Potts-Guy` / `Bos-Meinardi`), Quantitative `ChEMBL 37` Potency, Biochemical `KIT` Selectivity, & Human Skin Target-Engagement Audit

- **Protocol ID:** `PREREG-TOPICAL-PERMEATION-POTENCY-KIT-SELECTIVITY-2026-V1` (Seal #32; SHA-256 `96aee903a2d0...`, sealed `2026-12-20T08:21:56Z`, verified `True`)
- **License:** Apache-2.0 (ChEMBL 37 biochemical data attributed under CC BY-SA 3.0; Open Targets 26.09 CC0)
- **Gates Passed:** **`6/6`** (`PASS`: `P1, P2, P3a, P3b, P4, P5`; `FAIL`: `none`)
- **Causal Ladder Ceiling:** Strictly `< perturbation_in_vitro` (computational medicinal-chemistry, biochemical selectivity, and human-skin expression triage for wet-lab assay design; not clinical efficacy claims).
- **Summary Figure:** [`fig16_topical_potency_kit_selectivity.svg`](../figures/methods/fig16_topical_potency_kit_selectivity.svg)

---

## 1. Pre-Registered Gate Ledger

| Gate | Arm | Result | Key Quantitative Readout |
|---|---|---|---|
| **P1** | Dermatology Calibration & Topical Permeation | **`PASS`** | `8/8` classic derm refs `<= 500 Da` (med `log10 Kp` `-2.39` vs. macrolides `-3.97`); `2` passive-topical MoA-clean leads (`MAVORIXAFOR, LINIFANIB`); `10/10` biologics/peptides classified non-passive |
| **P2** | `ChEMBL 37` On-Target Nanomolar Potency | **`PASS`** | `10/14` MoA-clean small molecules verified `median pChEMBL >= 7.0`; weak/unconfirmed downgraded: `IGURATIMOD, BURIXAFOR, PF-232798, PF-04634817` |
| **P3a** | Biochemical `KIT` Positive Controls & Hidden Catch | **`PASS`** | `4/5` MoA `KIT` controls confirmed `max pChEMBL >= 6.5` (med `7.545`); **newly caught hidden `KIT` collisions missed by Open Targets MoA:** `LINIFANIB, EDICOTINIB` |
| **P3b** | Non-Kinase Escape Target Selectivity Proof | **`PASS`** | `CSF1R` TKIs `KIT` hits `6/7` vs. non-kinase small molecules `0/12` (Fisher $p = 2.58e-04$); `0` forbidden `KIT`/`EDNRB`/`MET`/`JAK` hits; `hERG` flagged: `SUNITINIB` |
| **P4** | Human Lesion Border & `JAK1`-Escape Retention | **`PASS`** | `5/6` targets pass (`MIF, CXCR4, CSF1R, IFNG, IL2RG`); `MELANOCYTE_DIRECT_EXPOSURE_WATCH` (`>= 20%` mel): `MIF` |
| **P5** | Unified Apache-2.0 Portfolio (`VAL-NICHE-2026-V1`) | **`PASS`** | `5` qualified clean `JAK1`-escape circuits (`CCL5->CCR5, CSF1->CSF1R, CXCL12->CXCR4, IFNG->IFNGR1, IL2RG (Matrix)`) |

---

## 2. Dermatology Topical Calibration Benchmarks (`n = 10` FDA-Approved References)

| Reference Drug | Group | MW (Da) | cLogP | TPSA | HBD | `Potts-Guy log10 Kp` | Window |
|---|---|---:|---:|---:|---:|---:|---|
| `RUXOLITINIB` | `CLASSIC_TOPICAL_LE500` | `306.4` | `3.47` | `83.2` | `1` | `-2.13` | `PASSIVE_TOPICAL_WINDOW` |
| `DELGOCITINIB` | `CLASSIC_TOPICAL_LE500` | `310.4` | `1.30` | `88.9` | `1` | `-3.69` | `BORDERLINE_ENHANCED_TOPICAL` |
| `CRISABOROLE` | `CLASSIC_TOPICAL_LE500` | `251.1` | `1.57` | `62.5` | `1` | `-3.14` | `PASSIVE_TOPICAL_WINDOW` |
| `ROFLUMILAST` | `CLASSIC_TOPICAL_LE500` | `403.2` | `5.03` | `60.5` | `1` | `-1.61` | `BORDERLINE_ENHANCED_TOPICAL` |
| `TAPINAROF` | `CLASSIC_TOPICAL_LE500` | `254.3` | `4.39` | `40.5` | `2` | `-1.15` | `PASSIVE_TOPICAL_WINDOW` |
| `CLOBETASOL PROPIONATE` | `CLASSIC_TOPICAL_LE500` | `467.0` | `4.10` | `80.7` | `1` | `-2.65` | `PASSIVE_TOPICAL_WINDOW` |
| `TRETINOIN` | `CLASSIC_TOPICAL_LE500` | `300.4` | `5.60` | `37.3` | `1` | `-0.57` | `BORDERLINE_ENHANCED_TOPICAL` |
| `MINOXIDIL` | `CLASSIC_TOPICAL_LE500` | `209.2` | `-0.13` | `95.1` | `2` | `-4.09` | `BORDERLINE_ENHANCED_TOPICAL` |
| `TACROLIMUS` | `MACROLIDE_GT800_EXCEPTION` | `804.0` | `4.64` | `178.4` | `3` | `-4.33` | `NON_PASSIVE_OR_MACROMOLECULE` |
| `PIMECROLIMUS` | `MACROLIDE_GT800_EXCEPTION` | `810.5` | `5.72` | `158.1` | `2` | `-3.60` | `NON_PASSIVE_OR_MACROMOLECULE` |

---

## 3. Complete 19-Small-Molecule Physicochemical, `ChEMBL 37` Potency & Biochemical `KIT`/`hERG` Selectivity Audit

| Drug | Target | Stage | MW (Da) | cLogP | TPSA | `log10 Kp` | On-Target med `pChEMBL` (`IC50 nM`) | `KIT` max `pChEMBL` | `hERG` | Hidden `KIT`? | Assay Tier |
|---|---|---|---:|---:|---:|---:|---|---:|---|---|---|
| `IGURATIMOD` | `MIF` | `APPROVAL` | `374.4` | `2.52` | `114.7` | `-3.21` | `5.17` (`6760.83 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `MAVORIXAFOR` | `CXCR4` | `APPROVAL` | `349.5` | `3.58` | `70.8` | `-2.31` | `7.64` (`22.91 nM`) | — | `clean` | no | `TIER_A_PASSIVE_TOPICAL_NANOMOLAR_CLEAN` |
| `MARAVIROC` | `CCR5` | `APPROVAL` | `513.7` | `5.95` | `63.0` | `-1.63` | `8.89` (`1.29 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `LINIFANIB` | `CSF1R` | `PHASE_3` | `375.4` | `4.90` | `95.8` | `-1.53` | `8.49` (`3.2 nM`) | `8.77` | `clean` | **CAUGHT** | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `VICRIVIROC` | `CCR5` | `PHASE_3` | `533.6` | `4.50` | `61.8` | `-2.78` | `8.68` (`2.09 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `CENICRIVIROC` | `CCR5` | `PHASE_3` | `697.0` | `8.74` | `91.7` | `-0.77` | `8.52` (`3.02 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `APLAVIROC HYDROCHLORIDE` | `CCR5` | `PHASE_3` | `577.7` | `4.58` | `119.4` | `-2.99` | `8.38` (`4.17 nM`) | — | `clean` | no | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `BURIXAFOR` | `CXCR4` | `PHASE_2` | `566.7` | `2.48` | `151.9` | `-4.42` | `NONE` | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `EDICOTINIB` | `CSF1R` | `PHASE_2` | `461.6` | `5.97` | `103.7` | `-1.29` | `8.00` (`10.0 nM`) | `7.70` | `clean` | **CAUGHT** | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `AZD5672` | `CCR5` | `PHASE_2` | `639.8` | `4.07` | `95.1` | `-3.73` | `9.59` (`0.26 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `INCB-9471` | `CCR5` | `PHASE_2` | `559.7` | `4.82` | `61.8` | `-2.71` | `8.51` (`3.09 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `PF-232798` | `CCR5` | `PHASE_2` | `509.7` | `4.31` | `70.5` | `-2.77` | `NONE` | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `BMS-813160` | `CCR5` | `PHASE_2` | `484.6` | `2.25` | `116.5` | `-4.08` | `8.44` (`3.63 nM`) | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `PF-04634817` | `CCR5` | `PHASE_2` | `511.6` | `2.87` | `79.8` | `-3.80` | `NONE` | — | `clean` | no | `TIER_B_ENHANCED_TOPICAL_OR_ORAL_CLEAN` |
| `PAZOPANIB` | `CSF1R` | `APPROVAL` | `437.5` | `3.14` | `119.0` | `-3.16` | `7.47` (`33.88 nM`) | `8.74` | `clean` | MoA-ctrl | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `SUNITINIB` | `CSF1R` | `APPROVAL` | `398.5` | `3.33` | `77.2` | `-2.78` | `6.95` (`113.5 nM`) | `9.68` | `FLAG` | MoA-ctrl | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `PEXIDARTINIB` | `CSF1R` | `APPROVAL` | `417.8` | `5.23` | `66.5` | `-1.56` | `7.89` (`12.88 nM`) | `8.16` | `clean` | MoA-ctrl | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `VATALANIB` | `CSF1R` | `PHASE_3` | `346.8` | `5.01` | `50.7` | `-1.28` | `7.55` (`28.18 nM`) | `8.29` | `clean` | MoA-ctrl | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |
| `SERALUTINIB` | `CSF1R` | `PHASE_3` | `469.6` | `5.29` | `98.3` | `-1.83` | `NONE` | — | `clean` | MoA-ctrl | `TIER_D_BLOCKED_KIT_COLLISION_OR_SAFETY_KILL` |

---

## 4. Human Lesion Border (`GSE311770`), Single-Cell Melanocyte Safety (`GSE298871`), & `JAK1`-siRNA Persistence (`GSE234070`)

| Gene | Drug Target? | `GSE311770` PL/LS med CPM (`% >= 1`) | `GSE298871` T-Cell / Myeloid / Mel CP10K (`Mel %+`) | `GSE234070` `JAK1`-KD Retained % | Melanocyte Watch |
|---|---|---|---|---:|---|
| `MIF` | `YES` | `101.67` / `74.87` (`100.0%`) | `7.119` / `4.482` / `11.918` (`72.4%`) | `106.3%` | **MEL_EXPOSURE_WATCH** |
| `CD74` | `partner` | `135.85` / `124.59` (`100.0%`) | `11.317` / `224.381` / `5.932` (`22.4%`) | `83.9%` | **MEL_EXPOSURE_WATCH** |
| `CCL5` | `partner` | `2.16` / `1.08` (`62.7%`) | `8.182` / `0.952` / `0.0` (`0.0%`) | `87.5%` | immune-clean |
| `CCR5` | `YES` | `0.58` / `0.2` (`15.7%`) | `0.148` / `0.077` / `0.0` (`0.0%`) | `44.6%` | immune-clean |
| `CXCL12` | `partner` | `60.66` / `48.46` (`100.0%`) | `0.056` / `0.301` / `0.036` (`0.32%`) | `179.9%` | immune-clean |
| `CXCR4` | `YES` | `10.99` / `9.63` (`98.0%`) | `6.786` / `0.551` / `0.0` (`0.0%`) | `157.9%` | immune-clean |
| `CSF1` | `partner` | `4.79` / `4.36` (`98.0%`) | `0.146` / `0.055` / `0.059` (`1.62%`) | `115.3%` | immune-clean |
| `CSF1R` | `YES` | `9.56` / `10.25` (`100.0%`) | `0.006` / `2.686` / `0.0` (`0.0%`) | `148.0%` | immune-clean |
| `IFNG` | `YES` | `0.0` / `0.0` (`0.0%`) | `1.038` / `0.177` / `0.0` (`0.0%`) | `100.0%` | immune-clean |
| `IFNGR1` | `partner` | `57.27` / `60.8` (`100.0%`) | `0.553` / `3.324` / `0.472` (`12.99%`) | `92.9%` | immune-clean |
| `IL2RG` | `YES` | `1.68` / `0.89` (`58.8%`) | `4.109` / `1.156` / `0.0` (`0.0%`) | `105.9%` | immune-clean |
| `IL2RA` | `partner` | `0.71` / `0.68` (`33.3%`) | `0.471` / `0.029` / `0.0` (`0.0%`) | `115.5%` | immune-clean |

---

## 5. Unified Apache-2.0 Preclinical Assay-Ready Portfolio (`VAL-NICHE-2026-V1`, `< perturbation_in_vitro`)

| Circuit | Qualified Clean Leads (`KIT`-Sparing) | Assigned Delivery Route | Preclinical Screen Concentration |
|---|---|---|---|
| `CCL5->CCR5` | `MARAVIROC` (APPROVAL), `LERONLIMAB` (PHASE_3), `VICRIVIROC` (PHASE_3), `CENICRIVIROC` (PHASE_3) | `ENHANCED_TOPICAL` | `12.9 nM (10x ChEMBL median 1.29 nM)` |
| `CSF1->CSF1R` | `AXATILIMAB` (APPROVAL) | `INTRALESIONAL_BIOLOGIC` | `10 ug/mL (or 100 nM peptide) ex-vivo / intralesional` |
| `CXCL12->CXCR4` | `MAVORIXAFOR` (APPROVAL), `MOTIXAFORTIDE` (APPROVAL), `BALIXAFORTIDE` (PHASE_3) | `PASSIVE_TOPICAL` | `229.1 nM (10x ChEMBL median 22.91 nM)` |
| `IFNG->IFNGR1` | `EMAPALUMAB` (APPROVAL) | `INTRALESIONAL_BIOLOGIC` | `10 ug/mL (or 100 nM peptide) ex-vivo / intralesional` |
| `IL2RG (Matrix)` | `BASILIXIMAB` (APPROVAL) | `INTRALESIONAL_BIOLOGIC` | `10 ug/mL (or 100 nM peptide) ex-vivo / intralesional` |
