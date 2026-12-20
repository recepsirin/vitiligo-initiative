# Pre-Registration: Multi-Modal Spatially-Constrained Cell-Cell Communication (Ligand–Receptor) & `JAK1`-Escape Niche Interactome in Human Vitiligo

- **Protocol ID:** `PREREG-SPATIAL-LR-JAK1-ESCAPE-NICHE-2026-V1`
- **Seal Number:** `#30` (`Apache-2.0`; 100% public NCBI GEO cohorts + local SQLite trial/GWAS corpus; zero `CC BY-NC` Kinome or `HAI-DEF` EmbeddingGemma dependencies)
- **Date Sealed:** `2026-12-20` (cryptographically hashed in `forecasts/spatial-lr-niche-preregistration.sha256` strictly prior to computing any ligand–receptor interaction score, spatial neighborhood enrichment, Olink protein contrast, or trial white-space query)
- **Target Cohorts & Modality Matrix (7 Orthogonal Human Modalities + Clinical Registry DB):**
  1. `GSE203262` (`n = 12` paired epidermal suction-blister scRNA-seq libraries across 6 vitiligo patients, `LS` vs `NL`)
  2. `GSE298871` (`n = 17` dissociated whole-skin scRNA-seq biopsies: `6 LS`, `5 paired NL`, `6 HC`)
  3. `GSE326094` (`n = 1` intact human vitiligo skin section, 10x Visium HD `8 µm` spatial transcriptomics, `117,559` bins)
  4. `GSE182301` (`n = 38` human suction-blister interstitial fluid Olink Target 96 Inflammation + Neuro Exploratory proteomics, `184` assays)
  5. `GSE234070` (`n = 28` *ex vivo* human skin explants, `±IFN-γ × ±JAK1 siRNA si3033` single-timepoint perturbation)
  6. `GSE129921` (`n = 12` primary human melanocytes across 4 matched donors, `IFNg` vs `PBS` + `DMSO` solvent control)
  7. `GSE311770` (`n = 105` clinical 1 mm full-thickness vitiligo biopsies: `27 HC`, `27 NL`, `27 PL`, `24 LS`)
  8. `data/vitiligo.db` (`5,038` multi-registry trial rows, `157` vitiligo GWAS associations, `95,238` provenance-tagged KG edges)

---

## 1. Scientific Rationale

Prior pre-registered seals (`#12`–`#23`, `#29`) validated individual gene panels ($S_{\text{TRM}}$, $S_{\text{McSC}}$), cellular compartment shares, and bulk vs. epidermal biopsy-depth confounding. However, curative durability (Outcome 3) and body/acral repigmentation (Outcome 2) depend on **directed multicellular signaling circuits** (sender ligand $\to$ receiver receptor) operating at physical cell–cell distances in intact skin — and specifically on which circuits collapse under `JAK1` inhibition versus which persist or drive melanocyte/McSC trophic and adhesion failure.

Dissociated single-cell ligand–receptor inference alone suffers from two well-known failure modes: (i) cell-level pseudoreplication across thousands of cells from few donors, and (ii) anatomically impossible paracrine edges across tissue compartments (such as deep dermal vascular endothelium paired with epidermal keratinocytes). This protocol resolves both by combining **donor-level ambient-purified single-cell L–R scoring** (`GSE203262`, `GSE298871`), **intact `8 µm` Visium HD physical neighborhood testing (`<= 24 µm`, zone-stratified and `256 µm` block-controlled on `GSE326094`)**, **human suction-blister secreted protein ground truth (`GSE182301`)**, **causal human `JAK1`-siRNA & melanocyte perturbation (`GSE234070`, `GSE129921`)**, **clinical active-border trajectories (`GSE311770` `HC -> NL -> PL -> LS`)**, and a **deterministic clinical-trial white-space overlay (`vitiligo.db`)**.

**Explicit Kinetic Caveat Embedded A Priori:** `GSE234070` profiles single-timepoint *ex vivo* human skin explants (`IFN-γ + JAK1 siRNA si3033`). Therefore, any axis classified as `JAK1_ESCAPE_SINGLE_TIMEPOINT` indicates incomplete suppression under published single-timepoint `JAK1` knockdown and remains a hypothesis warranting full kinetic/dose-response testing (cf. Tang et al. 2026, *Nature Communications*, `10.1038/s41467-026-68993-1`).

---

## 2. Locked 32-Pair Canonical Human Vitiligo Ligand–Receptor Atlas

All 32 canonical human signaling pairs (5 functional modules) are locked a priori using HGNC symbols (`PVRL2` mapped strictly to `NECTIN2` in older GENCODE feature tables). Every single gene symbol (`100%`, `56/56` unique genes) was verified present on the `GSE326094` Visium HD FFPE probe panel before sealing without inspecting any numeric expression values.

| # | Module | Ligand | Receptor | Primary Expected Sender | Primary Expected Receiver | Matched Olink Assay (`GSE182301`) |
|---:|---|---|---|---|---|---|
| 1 | `A_Chemokine` | `CXCL9` | `CXCR3` | `Keratinocyte` | `T_Cell` | `CXCL9` |
| 2 | `A_Chemokine` | `CXCL10` | `CXCR3` | `Keratinocyte` | `T_Cell` | `CXCL10` |
| 3 | `A_Chemokine` | `CXCL11` | `CXCR3` | `Keratinocyte` | `T_Cell` | `CXCL11` |
| 4 | `A_Chemokine` | `CXCL16` | `CXCR6` | `Myeloid` | `T_Cell` | — |
| 5 | `A_Chemokine` | `CCL5` | `CCR5` | `T_Cell` | `T_Cell` | — |
| 6 | `A_Chemokine` | `CXCL12` | `CXCR4` | `Fibroblast` | `T_Cell` | — |
| 7 | `B_Cytokine_Escape` | `IL15` | `IL2RB` | `Keratinocyte` | `T_Cell` | `IL15` *(+ `IL-15RA`)* |
| 8 | `B_Cytokine_Escape` | `IL7` | `IL7R` | `Keratinocyte` | `T_Cell` | `IL7` |
| 9 | `B_Cytokine_Escape` | `IFNG` | `IFNGR1` | `T_Cell` | `Keratinocyte` | `IFN-gamma` |
| 10 | `B_Cytokine_Escape` | `IL1B` | `IL1R1` | `Myeloid` | `Keratinocyte` | — |
| 11 | `B_Cytokine_Escape` | `IL1A` | `IL1R1` | `Keratinocyte` | `Keratinocyte` | `IL-1 alpha` |
| 12 | `B_Cytokine_Escape` | `MIF` | `CD74` | `Keratinocyte` | `Myeloid` | — |
| 13 | `B_Cytokine_Escape` | `CSF1` | `CSF1R` | `Fibroblast` | `Myeloid` | `CSF-1` |
| 14 | `B_Cytokine_Escape` | `TNF` | `TNFRSF1A` | `Myeloid` | `Keratinocyte` | `TNF` *(clinical neg ctrl)* |
| 15 | `C_Checkpoint` | `CD274` | `PDCD1` | `Myeloid` | `T_Cell` | `PD-L1` |
| 16 | `C_Checkpoint` | `PDCD1LG2` | `PDCD1` | `Myeloid` | `T_Cell` | — |
| 17 | `C_Checkpoint` | `LGALS9` | `HAVCR2` | `Keratinocyte` | `T_Cell` | — |
| 18 | `C_Checkpoint` | `NECTIN2` | `TIGIT` | `Keratinocyte` | `T_Cell` | — |
| 19 | `C_Checkpoint` | `CD86` | `CTLA4` | `Myeloid` | `T_Cell` | — |
| 20 | `C_Checkpoint` | `TGFB1` | `TGFBR1` | `T_Cell` | `Keratinocyte` | `LAP TGF-beta-1` |
| 21 | `D_Trophic_Niche` | `KITLG` | `KIT` | `Keratinocyte` | `Melanocyte` | `SCF` |
| 22 | `D_Trophic_Niche` | `EDN1` | `EDNRB` | `Keratinocyte` | `Melanocyte` | — |
| 23 | `D_Trophic_Niche` | `EDN3` | `EDNRB` | `Fibroblast` | `Melanocyte` | — |
| 24 | `D_Trophic_Niche` | `HGF` | `MET` | `Fibroblast` | `Melanocyte` | `HGF` |
| 25 | `D_Trophic_Niche` | `WNT5A` | `FZD1` | `Fibroblast` | `Melanocyte` | — |
| 26 | `D_Trophic_Niche` | `DKK1` | `LRP6` | `Fibroblast` | `Melanocyte` | — |
| 27 | `E_Adhesion_Vascular` | `LAMC2` | `ITGA6` | `Keratinocyte` | `Melanocyte` | — |
| 28 | `E_Adhesion_Vascular` | `LAMA3` | `ITGB4` | `Keratinocyte` | `Melanocyte` | — |
| 29 | `E_Adhesion_Vascular` | `CDH1` | `CDH1` | `Keratinocyte` | `Melanocyte` | — |
| 30 | `E_Adhesion_Vascular` | `COL4A1` | `DDR1` | `Fibroblast` | `Melanocyte` | — |
| 31 | `E_Adhesion_Vascular` | `VEGFA` | `KDR` | `Keratinocyte` | `Endothelial` | `VEGFA` *(dermal ctrl #1)* |
| 32 | `E_Adhesion_Vascular` | `DLL4` | `NOTCH1` | `Endothelial` | `Endothelial` | — *(dermal ctrl #2)* |

---

## 3. Locked Statistical Definitions

1. **Ambient-Purified Donor-Level Single-Cell Scoring (`GSE203262` & `GSE298871`):**
   - Apply Seal #29 Amendment 1's locked dominant-lineage cell classifier (`classify_cells_dominant_ambient_purified`: `min_score = 1.5`, `min_margin_ratio = 1.5` in `log1p(CP10K)` space across `Keratinocyte`, `Melanocyte`, `Fibroblast`, `Endothelial`, `T_Cell`, `Myeloid`; QC `UMI >= 500`, `genes >= 200`).
   - Within each sample $s$ and lineage $c$ (requiring `>= 1` assigned cell; missing lineages scored `0.0`), compute donor-level pseudobulk expression $x_{s,c,g} = \log_2(1 + \text{CP10K}_{s,c,g})$.
   - For each L–R pair $(L \to R)$ and ordered `(sender c1, receiver c2)`, define the sample-level interaction intensity:
     $$I_s(L \to R \mid c_1 \to c_2) = \sqrt{\max(0, x_{s,c_1,L}) \cdot \max(0, x_{s,c_2,R})}$$
   - For cross-cohort comparison (`GSE203262` epidermal blisters vs. `GSE298871` whole skin), evaluate both the **primary expected `(c1, c2)`** and the **epidermal-only `(c1, c2)`** projection where dermal `Fibroblast` senders are evaluated in `GSE298871` and epidermal `Keratinocyte`/`Myeloid`/`T_Cell`/`Melanocyte` senders are compared head-to-head across both cohorts.
2. **Intact `8 µm` Visium HD Physical Adjacency & Autocorrelation Control (`GSE326094`):**
   - Classify each nonzero-UMI `8 µm` bin into `epidermis`, `dermal_vascular`, `dermal_stroma`, or `other` using Seal #16's exact locked markers (`EPI_GENES`, `ENDO_GENES`, `FIBRO_GENES` from `spatial_visium.py`).
   - Compute exact Euclidean distance from every bin to the nearest `epidermis` bin in micrometers (`BIN_SIZE_UM = 8.0`) using `scipy.spatial.cKDTree`.
   - For each L–R pair $(L \to R)$:
     - **Short-range physical co-localization (`<= 24 µm`, radius = `3` bins):** Among all nonzero-UMI bins in the receiver's primary anatomical zone (`epidermis` for epidermal pairs; `all_tissue` as sensitivity check), compute the `2 × 2` odds ratio comparing `R > 0` prevalence among bins within `0 < d <= 24 µm` of an `L > 0` bin (strictly excluding `d = 0` self-bin for homophilic `CDH1->CDH1`, and evaluating `0 <= d <= 24 µm` as well as `0 < d <= 24 µm` for all pairs, with `0 < d <= 24 µm` primary!) against bins at `d > 24 µm` in the same zone (Fisher's exact test + log-odds).
     - **Autocorrelation-safe `256 µm` spatial block co-variation:** Aggregate counts into `256 µm × 256 µm` blocks (`32 × 32` bins, requiring `>= 1,000` total UMI per block) and compute block-level Spearman $\rho(\text{log2}(1+\text{CPM}_L), \text{log2}(1+\text{CPM}_R))$.
     - Pairs with `< 10` nonzero `L+` or `< 10` nonzero `R+` bins across the entire `8 µm` section are flagged `SPATIAL_SPARSE_UNPOWERED` and reported transparently without post-hoc rescue.
3. **Olink Suction-Blister Secreted Protein Validation (`GSE182301`):**
   - Reuse Seal #20's exact locked `log2_abundance = -Ct` transform across all `12` matched non-hemorrhagic `L vs NL` interface-dermatitis pairs (paired Wilcoxon signed-rank test, one-sided `L > NL` for inflammatory ligands, two-sided for trophic/negative controls), plus exploratory reporting of intra-patient vitiligo blister `VB127` (`n = 1`, strictly non-inferential).
4. **Causal `JAK1`-Sensitivity & Direct Melanocyte Perturbation (`GSE234070` & `GSE129921`):**
   - On `GSE234070` (`n = 28` explants, `log2(1 + TPM)`): compute `IFNg_induction = mean(siNTC_Stimulated) - mean(siNTC_Unstimulated)` and `JAK1_reversal_pct = 100 * (mean(siNTC_Stimulated) - mean(si3033_Stimulated)) / max(IFNg_induction, 1e-6)` for induced genes (`IFNg_induction >= 0.5`), plus raw `delta_si3033 = mean(si3033_Stimulated) - mean(siNTC_Stimulated)` and Mann-Whitney $p$ for every gene.
   - On `GSE129921` (`n = 4` paired melanocyte donors, `log2(1 + TPM)`): compute paired `IFNg - PBS` mean `log2FC`, donor concordance (`k/4`), paired $t$-test $p$, and `DMSO - PBS` solvent-control drift.
5. **Active-Border Clinical Trajectory (`GSE311770`, `n = 105`) & Clinical Trial / GWAS White-Space (`vitiligo.db`):**
   - Compute paired `PL vs NL` (`n = 27` pairs), paired `LS vs NL` (`n = 24` pairs), and unpaired `LS vs HC` (`n = 24` vs `27`) Wilcoxon/Mann-Whitney contrasts for every ligand, receptor, and geometric pair score `0.5 * (log2_CPM_L + log2_CPM_R)`.
   - Deterministically query `data/vitiligo.db` for (a) vitiligo GWAS loci matching either ligand or receptor (`genetic_associations`), and (b) interventional vitiligo trials matching drugs/biologics targeting either ligand or receptor via curated target-to-trial edges (`graph_entities` + `graph_edges` + `trials`).

---

## 4. Pre-Registered Pass/Fail Gates (`N1–N7`)

| Gate | Arm & Scope | Strict Pass Criterion | Stop / Fail Classification |
|---|---|---|---|
| **N1** | Cross-Cohort scRNA Concordance & Vascular Depth (`GSE203262` vs `GSE298871`) | (a) Across epidermal-present non-vascular pairs, donor-mean $I$ correlates between `GSE203262` and `GSE298871` with **Spearman $\rho \ge 0.60$, $p < 10^{-3}$**; AND (b) both dermal vascular controls (`VEGFA->KDR`, `DLL4->NOTCH1`) show **`>= 5x` higher** `Endothelial`-receiver intensity in `GSE298871` than `GSE203262`. | `SCRNA_CONCORDANCE_OR_DEPTH_WEAK` |
| **N2** | Paired Epidermal `LS vs NL` Activation (`GSE203262`, `n = 6` pairs) | Canonical IFN-chemokine/survival axes (`CXCL9->CXCR3`, `CXCL10->CXCR3`, `IL15->IL2RB`, `CXCL16->CXCR6` from `Keratinocyte/Myeloid -> T_Cell`) show **`>= 3/4` with median `LS > NL`** AND **composite paired one-sided Wilcoxon $p < 0.05$**. | `EPIDERMAL_LR_ACTIVATION_NULL` |
| **N3** | Intact `8 µm` Visium HD Physical Adjacency & Depth Segregation (`GSE326094`) | (a) All `3/3` epidermal adhesion controls (`LAMC2->ITGA6`, `LAMA3->ITGB4`, `CDH1->CDH1`) localize at epidermal depth (`median < 40 µm`), achieve neighbor-only (`0 < d <= 24 µm`) zone-stratified `OR > 1.25`, AND `256 µm` block Spearman $\rho > 0.25$ ($p < 0.01$); AND (b) dermal vascular controls (`KDR`, `DLL4`) localize deeply (`median > 80 µm`, Mann-Whitney $p < 10^{-6}$ vs adhesion controls). | `SPATIAL_LR_CO_LOCALIZATION_FAIL` |
| **N4** | Human Suction-Blister Secreted Protein Confirmation (`GSE182301`, `n = 12` pairs) | Among IFN-axis/checkpoint Olink ligands (`CXCL9`, `CXCL10`, `CXCL11`, `IFN-gamma`, `PD-L1`), **`>= 4/5` show median `L > NL`** AND paired one-sided Wilcoxon $p < 0.05$ for both `CXCL9` and `CXCL10`. | `OLINK_PROTEIN_CONFIRMATION_FAIL` |
| **N5** | Causal `JAK1`-Sensitivity vs. `JAK1`-Escape Dissociation (`GSE234070`, `n = 28`) | (a) Canonical IFN ligands (`CXCL9`, `CXCL10`, `CXCL11`, `CD274`) show `IFNg log2FC >= 1.5` AND **`>= 3/4` show `JAK1 si3033` reversal `> 10%`**; AND (b) innate/stromal persistence ligands (`IL1B`, `IL7`, `MIF`, `DKK1`) show **`>= 3/4` with `< 10%` single-timepoint suppression** (`si3033_Stimulated` vs `siNTC_Stimulated`). | `JAK1_ESCAPE_DISSOCIATION_WEAK` |
| **N6** | Direct Melanocyte-Intrinsic Perturbation (`GSE129921`, `n = 4` donors) | `IFNg` directly induces melanocyte `CD274` (`PD-L1`, `mean log2FC >= 2.0`, `4/4` donors) AND suppresses `>= 2/4` canonical melanocyte trophic/adhesion receptors (`KIT`, `EDNRB`, `CDH1`, `DDR1`) in `4/4` donors (`IFNg < PBS`). | `MELANOCYTE_DIRECT_PERTURB_WEAK` |
| **N7** | Translational White-Space Synthesis (`GSE311770` + `vitiligo.db`) | Deterministically classifies all 32 L–R pairs into their 5 actionable translational quadrants and identifies **`>= 2` human-skin / spatially supported non-vascular axes** in `JAK1_ESCAPE_WHITE_SPACE` or `TROPHIC_ADHESION_DEFICIT_WHITE_SPACE` with `0` active interventional vitiligo clinical trials in `vitiligo.db`. | `NO_ACTIONABLE_LR_WHITE_SPACE` |

---

## 5. Non-Circularity & Reporting Commitments

- Every failing or unpowered gate (including sparse `8 µm` T-cell receptor bins, single-timepoint `GSE234070` caveats, and any trophic axis that does not collapse as expected) will be reported verbatim alongside passing gates.
- All outputs are pure `Apache-2.0` and stored in `docs/durability/data/spatial-lr-niche-validation.json`, `docs/durability/spatial-lr-niche-result.md`, and `docs/figures/methods/fig14_spatial_lr_niche_interactome.svg`.
- No existing pre-registered seals (`#1`–`#29`) or locked gene scores ($S_{\text{TRM}}$, $S_{\text{McSC}}$) are modified.

---

## Amendments

### Amendment 1 (`2026-12-20`) — Blister Keratinocyte-Ambient T-Cell Attrition Sensitivity & Exact Seal #16 `32 µm` Epidermal Zone Mapping

1. **Primary Sealed Run Preserved Verbatim:** Under the locked Section 3.1 `dominant_purified` classifier (`min_margin_ratio = 1.5` across all 6 lineages), keratinocyte-dominated (`96.5%`) `GSE203262` suction blisters retained only `19` assigned `T_Cell`s across all `12` libraries (`0` assigned T cells in `5/12` libraries) because `1–2` ambient `KRT1/KRT10/KRT14` UMIs dropped genuine `CD3D+/CD3E+/CD8A+/TRAC+` T cells below the `1.5×` margin. Primary `N1` (`rho = +0.6147`, `p = 1.80e-03`), `N2` (`0/4`, `p = 0.125`), and `N4` (`4/5`, `CXCL10 p = 0.788`) are preserved verbatim without post-hoc modification.
2. **Sensitivity `Arm 1B` (`blister_tcell_ambient_exempt`):** Added strictly as a side-by-side sensitivity audit alongside Primary `Arm 1A`: a cell carrying `>= 2` UMIs in the T-cell panel (`CD3D, CD3E, CD8A, TRAC`) with `log1p(CP10K) >= 1.5` and `>= 1.5×` dominance over all non-keratinocyte lineages (`Melanocyte, Fibroblast, Endothelial, Myeloid`) is retained as `T_Cell` even when epidermal keratinocyte ambient RNA is present in suction-blister droplets (and paired whole-blister epidermal pseudobulk L–R contrast on `GSE203262` is reported alongside).
3. **Implementation Fix on Section 3.2 (`GSE326094` Epidermal Depth):** Initial code defined `epi_mask` on raw `8 µm` bins (`epi_umi > 0`), causing stray `1`-UMI dermal keratin ambient bins to pull `KDR`/`DLL4` depth down to `16 µm`. Fixed to project Seal #16's exact locked `32 µm` macro-tile anatomical partition (`umi_epi >= 5`, `umi_epi > umi_fibro`, `umi_epi > umi_endo`; `MIN_TILE_UMI = 100`) onto constituent `8 µm` bins before measuring physical depth (`µm`) and zone-stratified `<= 24 µm` neighbor enrichment.
4. **Quadrant Label Clarity (`Arm 5`):** Separated `JAK1`-sensitive canonical IFN axes with `0` direct ligand/receptor trials (`VALIDATED_JAK1_SENSITIVE_AXIS`) and upregulated epidermal remodeling/antagonist axes (`REMODELING_OR_ANTAGONIST_AXIS`, e.g., `LAMC2->ITGA6`, `LAMA3->ITGB4`, `DKK1->LRP6`) from `DERMAL_CONFOUNDED_OR_INACTIVE` so active epidermal axes are never conflated with dermal vascular negative controls.

