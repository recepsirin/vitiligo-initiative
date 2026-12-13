# 3D AlphaFold Accessibility, Human/Mouse Genetics, & Causal JAK1-Escape Persistence Audit (Seal #27)

> **Pre-registration:** `PREREG-KINOME-STRUCTURE-GENETICS-ESCAPE-2026-V1` (SHA-256 `ecd9cb0fa3b8...`, verified=`True`).  
> **License & Causal Rung:** CC BY-NC 4.0 (upstream AlphaFold Kinome) / CC BY-SA 3.0 (ChEMBL 37) (AlphaFold DB v6: CC BY 4.0); strictly `< perturbation_in_vitro` for drug repurposing efficacy and excluded from Apache-2.0 / CC BY 4.0 Knowledge Graph & Zenodo archives.

## Headline Verdicts

| Arm | Pre-Registered Gate | Mechanical Verdict | Quantitative Result |
|---|---|---|---|
| **Arm 1a (`SG1a`)** | 3D AFDB v6 Shrake-Rupley RSA & pLDDT exposure (`18` substrates) | **`3D_PHOSPHOSITE_EXPOSURE_ENRICHED`** | Median predicted RSA **`0.711`** vs. background `0.497` (MW $p = 5.39e-04$); pLDDT `47.7` vs. `80.7` (MW $p = 1.13e-04$); `2/42` buried core cautions (`4/16` VAL leads) |
| **Arm 1b (`SG1b`)** | UniProtKB `MOD_RES` experimental phosphosite enrichment | **`UNIPROT_MODRES_ENRICHED_AND_SIGN_MAPPED`** | **`13/42` (`31.0%`)** known vs. `49/1192` (`4.11%`) background (**OR = `10.46`**, Fisher $p = 3.01e-08$) |
| **Arm 2a (`SG2a`)** | `gnomAD` LoF constraint & MGI lethality topical stratification | **`GENETIC_CONSTRAINT_STRATIFIES_TOPICAL_RISK`** | **`5/6`** Tier 1B regen kinases constrained (median LOEUF **`0.398`** vs. Tier 1A `0.544` & Tier 2 `0.391`) -> genetically mandates topical delivery |
| **Arm 2b (`SG2b`)** | MGI/IMPC mammalian knockout immune/skin/pigmentation grounding | **`MAMMALIAN_KO_SPARSE`** | **`8/14`** `VAL-KINOME-2026-V1` kinases carry MGI immune/integument/pigmentation KO phenotypes (pigmentation KO: `PRKCQ`) |
| **Arm 3a (`SG3a`)** | Causal `JAK1`-siRNA escape persistence (`GSE234070`, `n = 28` explants) | **`JAK1_ESCAPE_PERSISTENCE_CONFIRMED`** | `JAK1` KD positive control `-1.59 log2` (`32.2%` retained, $p = 0.0286$); **`4/4`** Tier 1A kinases remain `JAK1_ESCAPE_PERSISTENT`; `0/50` conserved kinases collapse under `JAK1` KD (`None`) |
| **Arm 3b (`SG3b`)** | `105`-biopsy clinical border (`PL`) & lesional (`LS`) expression (`GSE311770`) | **`CLINICAL_105_BIOPSY_BORDER_EXPRESSION_VERIFIED`** | **`12/14`** `VAL-KINOME-2026-V1` target kinases have `median CPM >= 5.0` in both active `PL` (`n = 27`) and `LS` (`n = 24`) 1 mm biopsies |

### Spotlight Audit: `JAK1 228S` (PKC Bridge in FERM Domain) vs. Buried Core Kills
- **`JAK1 228S` (3D AFDB v6):** `RSA = 0.361` (`ASA = 46.9 A^2`), `pLDDT = 90.4` -> **`3D_SURFACE_OR_IDR_ACCESSIBLE`**; UniProtKB `MOD_RES` = **`Phosphoserine`** (`is_known_uniprot_phosphosite = True`).
- **Buried 3D kills (`2/42` sites):** **`CTNNB1 179S`** (`RSA = 0.000`, `pLDDT = 96.1`, unannotated -- dismantling the predicted direct PKC-to-beta-catenin Armadillo-core phosphorylation conflict) and **`IL1B 133S`** (`RSA = 0.018`, `pLDDT = 98.2`, unannotated -- buried inside the mature IL-1beta beta-trefoil, consistent with `IKBKB` acting transcriptionally via NF-kappaB rather than direct IL-1beta phosphorylation).

## 1. Arm 1 (`SG1`) — 3D Structural Accessibility & UniProt `MOD_RES` Audit (`16` `VAL-KINOME-2026-V1` Lead Pairs)

| Substrate | Kinase | Site | Protocol Tier | 3D RSA | pLDDT | 3D Class | UniProt `MOD_RES` |
|---|---|---|---|---:|---:|---|---|
| `STAT1` | **`MAPK14`** | `532S` | Tier 1A Immune (BMS-582949 / Losmapimod / ARRY-797) | 0.346 | 91.1 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `IL1B` | **`IKBKB`** | `133S` | Tier 1A Immune (BI 605906 probe) | 0.018 | 98.2 | `3D_BURIED_FOLDED_CORE_CAUTION` | Novel (unannotated) |
| `STAT1` | **`IKBKB`** | `745S` | Tier 1A Immune (BI 605906 probe) | 0.660 | 47.8 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphoserine; by IKKE |
| `STAT1` | **`IKBKE`** | `745S` | Tier 1A Immune (BAY-985 probe) | 0.660 | 47.8 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphoserine; by IKKE |
| `PDE4B` | **`NEK7`** | `323T` | Tier 1A Immune (Ofirnoflast / NK7-902) | 0.989 | 38.8 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `CTNNB1` | **`ROCK1`** | `551T` | Tier 1B Regen (Netarsudil / Ripasudil) | 0.701 | 73.4 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `CTNNB1` | **`ROCK2`** | `551T` | Tier 1B Regen (Netarsudil / Ripasudil / Verosudil) | 0.701 | 73.4 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `CTNNB1` | **`GSK3B`** | `41T` | Tier 1B Regen (Tideglusib / Indirubin) | 0.786 | 32.0 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphothreonine; by GSK3-beta |
| `CTNNB1` | **`CSNK1A1`** | `41T` | Tier 1B Regen (CK1 hub) | 0.786 | 32.0 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphothreonine; by GSK3-beta |
| `MITF` | **`CSNK1D`** | `508S` | Tier 1B Regen (JNJ-6204 probe) | 0.844 | 47.2 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `SOX9` | **`GSK3B`** | `219S` | Tier 1B Regen (Tideglusib / Indirubin) | 0.801 | 45.7 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Novel (unannotated) |
| `JAK1` | **`PRKCA`** | `228S` | Tier 2 Dual-Axis (Sotrastaurin / Ruboxistaurin) | 0.361 | 90.4 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphoserine |
| `JAK1` | **`PRKCB`** | `228S` | Tier 2 Dual-Axis (Ruboxistaurin / Sotrastaurin) | 0.361 | 90.4 | `3D_SURFACE_OR_IDR_ACCESSIBLE` | Phosphoserine |
| `CTNNB1` | **`PRKCA`** | `179S` | Tier 2 Conflict (Sotrastaurin) | 0.000 | 96.1 | `3D_BURIED_FOLDED_CORE_CAUTION` | Novel (unannotated) |
| `CTNNB1` | **`PRKCB`** | `179S` | Tier 2 Conflict (Ruboxistaurin) | 0.000 | 96.1 | `3D_BURIED_FOLDED_CORE_CAUTION` | Novel (unannotated) |
| `CTNNB1` | **`PRKCD`** | `179S` | Tier 2 Conflict (Sotrastaurin) | 0.000 | 96.1 | `3D_BURIED_FOLDED_CORE_CAUTION` | Novel (unannotated) |

### Sites Flagged `3D_BURIED_FOLDED_CORE_CAUTION` (`RSA < 0.15` & `pLDDT >= 85`)

- **`CTNNB1 179S`** (`PRKCA, PRKCB, PRKCD, PRKCG, PRKCQ`): `RSA = 0.000`, `pLDDT = 96.1`, UniProt `MOD_RES`=`False`
- **`IL1B 133S`** (`CHUK, IKBKB, IKBKE, TBK1`): `RSA = 0.018`, `pLDDT = 98.2`, UniProt `MOD_RES`=`False`

## 2. Arm 4 (`SG4`) — Integrated 8-Gate `VAL-KINOME-2026-V1` Readiness Matrix (`14` Target Kinases)

| Kinase | Tier | 3D Min RSA (Buried) | gnomAD LOEUF | MGI Lethal / Imm-Skin / Pigm | `JAK1`-KD Retained (%) | `GSE311770` PL / LS CPM | CT.gov Active N | Integrated Cautions |
|---|---|---|---:|---|---:|---|---:|---|
| **`MAPK14`** | Tier 1A Immune | 0.346 (0) | 0.490 | Y / Y / N | 114.6% | 49.0 / 52.8 | 4,374 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`IKBKB`** | Tier 1A Immune | 0.018 (1) | 0.478 | Y / Y / N | 108.1% | 49.5 / 50.4 | 1,488 | `3D_BURIED_SITE_CAUTION`, `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`IKBKE`** | Tier 1A Immune | 0.660 (0) | 0.627 | N / Y / N | 97.9% | 2.1 / 2.1 | 0 | `LOW_1MM_BULK_CPM` |
| **`NEK7`** | Tier 1A Immune | 0.989 (0) | 0.599 | N / N / N | 94.5% | 8.8 / 9.0 | 0 | `CLEAR` |
| **`ROCK1`** | Tier 1B Regen | 0.701 (0) | 0.241 | Y / Y / N | 102.9% | 198.1 / 218.4 | 0 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`ROCK2`** | Tier 1B Regen | 0.701 (0) | 0.387 | N / N / N | 96.9% | 290.7 / 296.6 | 4,421 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`GSK3B`** | Tier 1B Regen | 0.786 (0) | 0.409 | Y / N / N | 83.3% | 98.8 / 103.9 | 77 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`CSNK1A1`** | Tier 1B Regen | 0.786 (0) | 0.285 | N / N / N | 94.5% | 1012.6 / 1050.1 | 0 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`CSNK1D`** | Tier 1B Regen | 0.844 (0) | 0.521 | Y / N / N | 98.4% | 21.6 / 20.2 | 0 | `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`CSNK1E`** | Tier 1B Regen | - | 0.553 | N / N / N | 103.8% | 84.2 / 93.2 | 0 | `CLEAR` |
| **`PRKCA`** | Tier 2 PKC | 0.000 (1) | 0.428 | N / Y / N | 99.2% | 6.9 / 6.2 | 0 | `3D_BURIED_SITE_CAUTION`, `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`PRKCB`** | Tier 2 PKC | 0.000 (1) | 0.254 | N / Y / N | 101.6% | 18.6 / 19.4 | 1,068 | `3D_BURIED_SITE_CAUTION`, `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT` |
| **`PRKCD`** | Tier 2 PKC | 0.000 (1) | 0.353 | N / Y / N | 90.9% | 51.9 / 52.4 | 38 | `3D_BURIED_SITE_CAUTION`, `TOPICAL_MANDATED_BY_GENETIC_CONSTRAINT`, `CTGOV_ONC_COMBO_CAVEAT` |
| **`PRKCQ`** | Tier 2 PKC | - | 0.583 | N / Y / Y | 161.8% | 0.7 / 0.2 | 0 | `LOW_1MM_BULK_CPM` |

## 3. Human Autoimmune Genetics (Open Targets `26.09`) & Clinical Border Highlights (`GSE311770`, `n = 105`)

- **`ROCK1`** (Tier 1B Regen): `LOEUF = 0.2415`, MGI lethal=`True`, `GSE234070` IFN `+0.70` / `JAK1`-KD retained `102.9%`, `GSE311770` PL/LS/HC `198.1/218.4/152.8` CPM (PL vs HC `+0.34`, $p = 0.0000$); autoimmune genetics: None >=0.10.
- **`ROCK2`** (Tier 1B Regen): `LOEUF = 0.387`, MGI lethal=`False`, `GSE234070` IFN `+0.63` / `JAK1`-KD retained `96.9%`, `GSE311770` PL/LS/HC `290.7/296.6/237.7` CPM (PL vs HC `+0.21`, $p = 0.0066$); autoimmune genetics: None >=0.10.
- **`IKBKE`** (Tier 1A Immune): `LOEUF = 0.6266`, MGI lethal=`False`, `GSE234070` IFN `+2.45` / `JAK1`-KD retained `97.9%`, `GSE311770` PL/LS/HC `2.1/2.1/2.8` CPM (PL vs HC `-0.34`, $p = 0.0836$); autoimmune genetics: systemic lupus erythematosus (0.77), psoriasis (0.79), autoimmune thyroid disease (0.56).
- **`IKBKB`** (Tier 1A Immune): `LOEUF = 0.4783`, MGI lethal=`True`, `GSE234070` IFN `+0.60` / `JAK1`-KD retained `108.1%`, `GSE311770` PL/LS/HC `49.5/50.4/51.5` CPM (PL vs HC `-0.05`, $p = 0.7164$); autoimmune genetics: systemic lupus erythematosus (0.65), autoimmune disorder of musculoskeletal system (0.66).
- **`MAPK14`** (Tier 1A Immune): `LOEUF = 0.4901`, MGI lethal=`True`, `GSE234070` IFN `+0.55` / `JAK1`-KD retained `114.6%`, `GSE311770` PL/LS/HC `49.0/52.8/54.5` CPM (PL vs HC `-0.12`, $p = 0.0486$); autoimmune genetics: ulcerative colitis (0.35), ankylosing spondylitis (0.31), type 1 diabetes mellitus (0.31), autoimmune bullous skin disease (0.22).
- **`PRKCB`** (Tier 2 PKC): `LOEUF = 0.2536`, MGI lethal=`False`, `GSE234070` IFN `+0.13` / `JAK1`-KD retained `101.6%`, `GSE311770` PL/LS/HC `18.6/19.4/20.7` CPM (PL vs HC `-0.33`, $p = 0.0667$); autoimmune genetics: ulcerative colitis (0.74), inflammatory bowel disease (0.68), ankylosing spondylitis (0.56), psoriasis (0.54).
- **`PRKCQ`** (Tier 2 PKC): `LOEUF = 0.5834`, MGI lethal=`False`, `GSE234070` IFN `+0.02` / `JAK1`-KD retained `161.8%`, `GSE311770` PL/LS/HC `0.7/0.2/0.4` CPM (PL vs HC `+0.16`, $p = 0.3327$); autoimmune genetics: atopic eczema (0.90), rheumatoid arthritis (0.69), inflammatory bowel disease 1 (0.56), autoimmune disease (0.55).
- **`PRKCD`** (Tier 2 PKC): `LOEUF = 0.3535`, MGI lethal=`False`, `GSE234070` IFN `+0.99` / `JAK1`-KD retained `90.9%`, `GSE311770` PL/LS/HC `51.9/52.4/54.6` CPM (PL vs HC `-0.12`, $p = 0.3966$); autoimmune genetics: autoimmune lymphoproliferative syndrome (0.90).
- **`NEK6`** (Other Conserved): `LOEUF = 0.8564`, MGI lethal=`False`, `GSE234070` IFN `-0.24` / `JAK1`-KD retained `114.1%`, `GSE311770` PL/LS/HC `5.5/4.7/6.0` CPM (PL vs HC `+0.11`, $p = 0.7359$); autoimmune genetics: autoimmune disease (0.57), autoimmune thyroid disease (0.56), atopic eczema (0.17), vitiligo (0.15).
- **`PLK2`** (Other Conserved): `LOEUF = 0.4473`, MGI lethal=`False`, `GSE234070` IFN `+0.09` / `JAK1`-KD retained `113.9%`, `GSE311770` PL/LS/HC `44.6/46.3/35.8` CPM (PL vs HC `+0.44`, $p = 0.0017$); autoimmune genetics: atopic eczema (0.37), Crohn disease (0.10).
