# Pre-Registered Multi-Modal Spatially-Constrained Cell-Cell Communication & `JAK1`-Escape Niche Interactome (Seal #30)

- **Protocol:** `PREREG-SPATIAL-LR-JAK1-ESCAPE-NICHE-2026-V1` (Seal #30, SHA-256 `f3cc9c103221...`, sealed `2026-12-20T01:08:19Z`, verified `True`)
- **License:** `Apache-2.0` (100% public NCBI GEO cohorts `GSE203262`, `GSE298871`, `GSE326094`, `GSE182301`, `GSE234070`, `GSE129921`, `GSE311770` + local `vitiligo.db`; zero `CC BY-NC` or `HAI-DEF` dependencies)
- **Generated:** `2026-12-20T01:16:27Z`
- **Overall Gate Tally:** **`3/7` PASS** (`N5, N6, N7` PASS; `N1, N2, N3, N4` FAIL)
- **Explicit Single-Timepoint Caveat:** `GSE234070` evaluates single-timepoint *ex vivo* `IFN-γ + JAK1 siRNA (si3033)` human explants; `JAK1`-escape classifications warrant kinetic/dose-response confirmation (cf. Tang et al. 2026, *Nature Communications*, `10.1038/s41467-026-68993-1`).

---

## Executive Gate Summary (`N1–N7`)

| Gate | Modality & Cohort | Verdict | Primary Quantitative Result |
|---|---|---|---|
| **N1** | scRNA Cross-Cohort & Depth (`GSE203262` vs `GSE298871`) | **`SCRNA_CONCORDANCE_OR_DEPTH_WEAK`** | Epidermal L–R concordance Spearman $\rho = +0.6147$ ($p = 1.80e-03$, `n=23`); dermal controls `VEGFA->KDR` `651539.66x`, `DLL4->NOTCH1` `781776.563x` |
| **N2** | Paired Epidermal `LS vs NL` (`GSE203262`, `n=6` pairs) | **`EPIDERMAL_LR_ACTIVATION_NULL`** | Primary `dominant_purified` retained only `19` T cells (`0/4`, $p = 0.1250$); Amendment 1 T-cell rescue (`55` T cells): `2/4` ($p = 0.0312$), whole-blister: `3/4` ($p = 0.0312$) |
| **N3** | Intact `8 µm` Visium HD Spatial (`GSE326094`, `117,559` bins) | **`SPATIAL_LR_CO_LOCALIZATION_FAIL`** | Adhesion controls `3/3` PASS (`<40 µm`, neighbor `OR>1.25`, `256 µm` $\rho>0.25$); vascular controls `KDR` `72.22 µm` & `DLL4` `93.12 µm` ($p = 2.66e-39$) |
| **N4** | Blister Olink Proteomics (`GSE182301`, `n=12` pairs) | **`OLINK_PROTEIN_CONFIRMATION_FAIL`** | IFN/checkpoint proteins `4/5` median `L > NL`; `CXCL9` $p = 0.0017$, `CXCL10` $p = 0.7881$ |
| **N5** | Causal `JAK1`-Escape Dissociation (`GSE234070`, `n=28`) | **`PASS`** | IFN core `4/4` induced `>=1.5` & `3/4` `>10%` reversed vs. innate/stromal `3/4` `<10%` suppressed |
| **N6** | Primary Melanocyte Perturbation (`GSE129921`, `n=4` donors) | **`PASS`** | `CD274` (`PD-L1`) `+4.99` log2FC (`4/4` donors); trophic/adhesion receptors `3/4` suppressed in `4/4` donors |
| **N7** | `GSE311770` Trajectory + `vitiligo.db` White-Space | **`PASS`** | **`11`** supported zero-trial axes (`6` `JAK1`-escape + `5` trophic/adhesion deficit) |

![Four-panel multi-modal spatially-constrained cell-cell communication and JAK1-escape niche interactome](../figures/methods/fig14_spatial_lr_niche_interactome.svg)

*Figure 14. Pre-registered 32-pair human vitiligo cell-cell communication and `JAK1`-escape niche interactome (Seal #30) integrating donor-level ambient-purified scRNA-seq (`GSE203262`, `GSE298871`), intact `8 µm` Visium HD physical adjacency (`GSE326094`), Olink blister proteomics (`GSE182301`), causal human perturbations (`GSE234070`, `GSE129921`), `105` clinical 1 mm punches (`GSE311770`), and curated `vitiligo.db` clinical-trial coverage.*

---

## Complete 32-Pair Multi-Modal Niche Interactome & Translational White-Space Ledger

| # | Pair (`L->R`) | Module | Dominant `GSE298871` Edge | `GSE203262` `LS-NL` | `GSE326094` `<=24 µm` OR / `256 µm` $\rho$ / Depth | `GSE234070` `IFNg` / `si3033` Rev | `GSE311770` `LS-NL` | Trials | Quadrant |
|---:|---|---|---|---:|---|---|---:|---:|---|
| 1 | `CXCL9->CXCR3` | `A_Chemokine` | `Fibroblast->T_Cell` | `+0.000` | `144.47` / `+0.29` / `36µm` | `+8.63` / `+8%` | `-0.669` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 2 | `CXCL10->CXCR3` | `A_Chemokine` | `Endothelial->T_Cell` | `+0.000` | sparse (`L=9,R=10`) | `+10.16` / `+11%` | `-0.163` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 3 | `CXCL11->CXCR3` | `A_Chemokine` | `Endothelial->T_Cell` | `+0.000` | sparse (`L=0,R=10`) | `+8.79` / `+17%` | `-0.142` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 4 | `CXCL16->CXCR6` | `A_Chemokine` | `Myeloid->T_Cell` | `+0.000` | sparse (`L=282,R=6`) | `+0.80` / `+47%` | `+0.047` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 5 | `CCL5->CCR5` | `A_Chemokine` | `T_Cell->T_Cell` | `+0.000` | `29.03` / `+0.20` / `58µm` | `+4.64` / `+5%` | `-0.279` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 6 | `CXCL12->CXCR4` | `A_Chemokine` | `Fibroblast->T_Cell` | `+0.000` | `32.53` / `+0.11` / `63µm` | `-0.55` / `-79%` lin | `-0.416` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 7 | `IL15->IL2RB` | `B_Cytokine_Escape` | `Endothelial->T_Cell` | `+0.000` | `0.00` / `+0.01` / `0µm` | `+1.94` / `+12%` | `+0.128` | `2` | `VALIDATED_CLINICAL_CORE` |
| 8 | `IL7->IL7R` | `B_Cytokine_Escape` | `Fibroblast->T_Cell` | `+0.000` | `3.19` / `+0.30` / `61µm` | `+0.96` / `+7%` | `-0.134` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 9 | `IFNG->IFNGR1` | `B_Cytokine_Escape` | `T_Cell->Myeloid` | `+0.000` | sparse (`L=4,R=637`) | `-0.08` / `+0%` lin | `-0.048` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 10 | `IL1B->IL1R1` | `B_Cytokine_Escape` | `Myeloid->Endothelial` | `+0.000` | sparse (`L=2,R=200`) | `+2.27` / `+15%` | `+0.231` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 11 | `IL1A->IL1R1` | `B_Cytokine_Escape` | `Myeloid->Endothelial` | `+0.000` | sparse (`L=0,R=200`) | `+0.89` / `+9%` | `+0.080` | `0` | `VALIDATED_JAK1_SENSITIVE_AXIS` |
| 12 | `MIF->CD74` | `B_Cytokine_Escape` | `Keratinocyte->Myeloid` | `+2.197` | `5.05` / `-0.03` / `40µm` | `-0.08` / `-6%` lin | `-0.383` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 13 | `CSF1->CSF1R` | `B_Cytokine_Escape` | `Fibroblast->Myeloid` | `+0.000` | `3.44` / `+0.16` / `25µm` | `+1.63` / `-11%` | `+0.057` | `0` | `JAK1_ESCAPE_WHITE_SPACE` |
| 14 | `TNF->TNFRSF1A` | `B_Cytokine_Escape` | `T_Cell->Endothelial` | `+0.522` | `1.49` / `+0.03` / `0µm` | `-0.26` / `+4%` lin | `+0.024` | `2` | `DERMAL_CONFOUNDED_OR_INACTIVE` |
| 15 | `CD274->PDCD1` | `C_Checkpoint` | `T_Cell->T_Cell` | `+0.000` | sparse (`L=15,R=1`) | `+3.97` / `+17%` | `+0.000` | `1` | `CHECKPOINT_RESTRAINT_AXIS` |
| 16 | `PDCD1LG2->PDCD1` | `C_Checkpoint` | `Myeloid->T_Cell` | `+0.000` | sparse (`L=29,R=1`) | `+2.05` / `-3%` | `-0.224` | `1` | `CHECKPOINT_RESTRAINT_AXIS` |
| 17 | `LGALS9->HAVCR2` | `C_Checkpoint` | `Myeloid->Myeloid` | `+0.000` | `18.07` / `+0.14` / `0µm` | `+2.74` / `+17%` | `-0.392` | `0` | `CHECKPOINT_RESTRAINT_AXIS` |
| 18 | `NECTIN2->TIGIT` | `C_Checkpoint` | `Endothelial->T_Cell` | `+0.000` | `6.32` / `-0.01` / `48µm` | `+0.42` / `+17%` lin | `-0.297` | `0` | `CHECKPOINT_RESTRAINT_AXIS` |
| 19 | `CD86->CTLA4` | `C_Checkpoint` | `Myeloid->T_Cell` | `+0.000` | sparse (`L=47,R=6`) | `+0.29` / `+13%` lin | `-0.043` | `2` | `CHECKPOINT_RESTRAINT_AXIS` |
| 20 | `TGFB1->TGFBR1` | `C_Checkpoint` | `T_Cell->T_Cell` | `+0.000` | `1.56` / `+0.06` / `0µm` | `-0.13` / `-13%` lin | `-0.194` | `0` | `CHECKPOINT_RESTRAINT_AXIS` |
| 21 | `KITLG->KIT` | `D_Trophic_Niche` | `Fibroblast->Melanocyte` | `+0.086` | `1.80` / `+0.16` / `24µm` | `+0.20` / `-34%` lin | `-0.336` | `0` | `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` |
| 22 | `EDN1->EDNRB` | `D_Trophic_Niche` | `Endothelial->Melanocyte` | `+0.023` | `1.49` / `+0.31` / `8µm` | `+0.47` / `+18%` lin | `-0.219` | `0` | `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` |
| 23 | `EDN3->EDNRB` | `D_Trophic_Niche` | `Fibroblast->Melanocyte` | `+0.000` | `6.05` / `-0.00` / `8µm` | `-0.10` / `+0%` lin | `-0.307` | `0` | `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` |
| 24 | `HGF->MET` | `D_Trophic_Niche` | `Fibroblast->Endothelial` | `+0.000` | sparse (`L=0,R=210`) | `-0.06` / `-53%` lin | `+0.332` | `0` | `DERMAL_CONFOUNDED_OR_INACTIVE` |
| 25 | `WNT5A->FZD1` | `D_Trophic_Niche` | `Fibroblast->Fibroblast` | `+0.000` | `1.09` / `+0.28` / `0µm` | `+1.42` / `-24%` | `-0.081` | `0` | `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` |
| 26 | `DKK1->LRP6` | `D_Trophic_Niche` | `Keratinocyte->Endothelial` | `+0.000` | `0.81` / `+0.15` / `0µm` | `+0.28` / `-269%` lin | `+0.120` | `0` | `DERMAL_CONFOUNDED_OR_INACTIVE` |
| 27 | `LAMC2->ITGA6` | `E_Adhesion_Vascular` | `Keratinocyte->Endothelial` | `+0.177` | `1.57` / `+0.35` / `0µm` | `+1.23` / `+5%` | `+0.320` | `0` | `REMODELING_OR_ANTAGONIST_AXIS` |
| 28 | `LAMA3->ITGB4` | `E_Adhesion_Vascular` | `Endothelial->Endothelial` | `+0.000` | `3.62` / `+0.28` / `0µm` | `+0.09` / `+3%` lin | `+0.397` | `0` | `REMODELING_OR_ANTAGONIST_AXIS` |
| 29 | `CDH1->CDH1` | `E_Adhesion_Vascular` | `Melanocyte->Melanocyte` | `+0.387` | `3.72` / `+1.00` / `0µm` | `+0.61` / `+12%` | `+0.370` | `0` | `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` |
| 30 | `COL4A1->DDR1` | `E_Adhesion_Vascular` | `Fibroblast->Keratinocyte` | `+0.000` | `1.01` / `+0.16` / `0µm` | `-0.20` / `-20%` lin | `+0.068` | `0` | `DERMAL_CONFOUNDED_OR_INACTIVE` |
| 31 | `VEGFA->KDR` | `E_Adhesion_Vascular` | `Fibroblast->Endothelial` | `+0.000` | `2.65` / `+0.19` / `72µm` | `+0.02` / `-10%` lin | `-0.112` | `0` | `DERMAL_CONFOUNDED_OR_INACTIVE` |
| 32 | `DLL4->NOTCH1` | `E_Adhesion_Vascular` | `Endothelial->Endothelial` | `+0.000` | `2.69` / `+0.26` / `0µm` | `-0.30` / `-18%` lin | `-0.089` | `0` | `DERMAL_CONFOUNDED_OR_INACTIVE` |

---

## Arm 3 — Human Suction-Blister Olink Secreted Protein Confirmation (`GSE182301`, `n = 12` Pairs)

| Gene | Olink Assay | Paired `L - NL` Med (`log2`) | `L > NL` Pairs | Wilcoxon $p$ (`L > NL`) | `VB127` Vitiligo (`n=1` Expl.) |
|---|---|---:|---:|---:|---:|
| `CXCL9` | `CXCL9` | `+1.771` | `10/12` | `0.0017` | `-0.98` |
| `CXCL10` | `CXCL10` | `-0.156` | `4/12` | `0.7881` | `+0.35` |
| `CXCL11` | `CXCL11` | `+2.429` | `10/12` | `0.0061` | `-2.50` |
| `IL15` | `IL15` | `+0.611` | `7/11` | `0.0615` | `-0.66` |
| `IL7` | `IL7` | `+0.233` | `9/12` | `0.0549` | `-0.45` |
| `IFNG` | `IFN-gamma` | `+1.569` | `10/12` | `0.0061` | `-1.96` |
| `IL1A` | `IL-1 alpha` | `+0.564` | `8/12` | `0.4250` | `+1.40` |
| `CSF1` | `CSF-1` | `+0.218` | `9/12` | `0.0212` | `-0.33` |
| `TNF` | `TNF` | `+0.858` | `9/12` | `0.0046` | `-0.51` |
| `CD274` | `PD-L1` | `+0.659` | `10/12` | `0.0046` | `-0.71` |
| `TGFB1` | `LAP TGF-beta-1` | `+0.367` | `10/12` | `0.0046` | `-0.67` |
| `KITLG` | `SCF` | `+1.371` | `10/12` | `0.0012` | `-1.78` |
| `HGF` | `HGF` | `+0.944` | `12/12` | `0.0002` | `-0.77` |
| `VEGFA` | `VEGFA` | `+0.233` | `10/12` | `0.0261` | `+0.21` |
| `IL15RA` | `IL-15RA` | `+0.705` | `11/12` | `0.0005` | `-0.36` |

---

## Arm 4 — Cell-Autonomous Melanocyte Receptor & Checkpoint Perturbation (`GSE129921`, `n = 4` Donors)

| Receptor / Checkpoint | `PBS` Mean (`log2`) | `IFNg` Mean (`log2`) | `IFNg - PBS` `log2FC` | Donors Dir | Paired $t$ $p$ | `DMSO` Drift |
|---|---:|---:|---:|---:|---:|---:|
| `CD274` | `0.92` | `5.91` | `+4.991` | `4/4 up` | `0.0004` | `-0.327` |
| `KIT` | `7.92` | `6.77` | `-1.143` | `4/4 down` | `0.0318` | `+0.203` |
| `EDNRB` | `8.95` | `8.08` | `-0.866` | `4/4 down` | `0.0115` | `+0.290` |
| `MET` | `7.83` | `6.71` | `-1.114` | `4/4 down` | `0.0027` | `+0.405` |
| `FZD1` | `2.10` | `1.28` | `-0.829` | `4/4 down` | `0.0011` | `-0.048` |
| `LRP6` | `2.32` | `2.21` | `-0.108` | `2/4 down` | `0.7590` | `+0.113` |
| `ITGA6` | `0.61` | `2.11` | `+1.506` | `4/4 up` | `0.0421` | `+0.511` |
| `ITGB4` | `0.09` | `0.15` | `+0.056` | `3/4 up` | `0.5413` | `+0.007` |
| `CDH1` | `6.89` | `5.68` | `-1.210` | `4/4 down` | `0.0021` | `+0.206` |
| `DDR1` | `3.44` | `3.90` | `+0.457` | `3/4 up` | `0.1115` | `-0.083` |
| `IFNGR1` | `5.84` | `5.94` | `+0.096` | `2/4 up` | `0.4401` | `+0.331` |
| `IL1R1` | `2.89` | `1.86` | `-1.039` | `4/4 down` | `0.0187` | `+0.211` |
| `TGFBR1` | `4.78` | `4.56` | `-0.214` | `3/4 down` | `0.3350` | `+0.304` |

---

## Actionable Translational Summary (White-Space Circuits)

- **`JAK1`-Escape White-Space Axes (`0` curated vitiligo trials):** `CXCL9->CXCR3`, `CCL5->CCR5`, `CXCL12->CXCR4`, `IFNG->IFNGR1`, `MIF->CD74`, `CSF1->CSF1R`
- **Melanocyte Trophic / Adhesion Deficit White-Space Axes (`0` curated vitiligo trials):** `KITLG->KIT`, `EDN1->EDNRB`, `EDN3->EDNRB`, `WNT5A->FZD1`, `CDH1->CDH1`
- **Interpretation:** Every white-space circuit above represents a computational/multi-omics hypothesis grounded in public human skin single-cell, spatial, and perturbation data (`Apache-2.0`), requiring controlled preclinical kinetic and functional confirmation before clinical translation.
