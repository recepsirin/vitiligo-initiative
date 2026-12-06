# Pre-Registration: Intact 8 µm Visium HD Spatial Proof of Dermal Vascular `S1PR1` Compartmentalization, Epidermal $S_{\text{McSC}}$ Localization, and Laminin-332 Microenvironment in Human Vitiligo Skin (`GSE326094`)

- **Pre-registration ID:** `PREREG-SPATIAL-NICHE-2026-V1`
- **Date written:** `2026-12-06` (prior to opening `matrix.mtx.gz` or inspecting any expression count or spot value in `GSE326094`)
- **Seal file:** `forecasts/spatial-visium-preregistration.sha256`
- **Outcomes addressed:** Outcome 3 ([`docs/durability/trm-singlecell-deconvolution-result.md`](trm-singlecell-deconvolution-result.md), Roadmap 3.5/3.6) and Outcome 2 ([`docs/repigmentation/follicular-reservoir-result.md`](../repigmentation/follicular-reservoir-result.md), Roadmap 2.1)

---

## 1. Scientific Rationale

Across two independent modalities, our pre-registered validations uncovered a sharp anatomical compartment contrast governing translational vitiligo skin biomarkers:
1. **Bulk 1 mm whole-skin punch biopsies (`GSE311770`, `GSE65127`, `GSE75819`, `GSE53146`; Seal #12 & Seal #13):** Sealed $S_{\text{TRM}}$ failed shallow 1 mm punch detection (`7/11` core genes median CPM $\ge 1.0$) and suffered severe circulating subtraction confounding from dermal `S1PR1` (`96.1%` detected in whole skin vs `0%` in epidermal suction blisters), whereas locked 12-gene $S_{\text{McSC}}$ passed every bulk cohort (**Stouffer $Z = +6.17, p = 3.50 \times 10^{-10}$**).
2. **Dissociated whole-skin single-cell RNA-seq (`GSE298871`, 17 biopsies, `24,634` QC cells; Seal #14):** Proved that **`90.7%`** of human whole-skin `S1PR1` UMIs originate in `PECAM1+ CLDN5/CDH5/VWF+` vascular endothelial cells versus **`0.9%`** in T cells (`97.7x`, $p = 1.46 \times 10^{-4}$), while replicating $S_{\text{McSC}}$ across a 5th cohort (`AUROC = 0.944` whole-skin / `0.972` epidermal proxy, `5/5` paired `LS < NL`).

A completely untouched **2026 10x Genomics Visium HD Human FFPE spatial transcriptomics** section of human vitiligo skin (`GSE326094`, `GSM9622152_processed.tar.gz`, `117,559` 8 µm subcellular bins, `419.8M` reads) sits in `data/geo/GSE326094/`. Prior to sealing this plan, only archive metadata (`metrics_summary.csv`, `scalefactors_json.json`, `barcodes.tsv.gz` format, and `features.tsv.gz` gene list) were inspected; **`matrix.mtx.gz` has never been opened**.

Pre-seal inspection of `features.tsv.gz` (18,085 probes) revealed an immediate assay-platform fact documented a priori:
- `MCSC_CORE_GENES`: **`12/12` (`100%`)** probes present.
- `MEL_DIFF_GENES` (`TYR, TYRP1, PMEL, MLANA`): **`4/4` (`100%`)** probes present.
- `CIRCULATING_EGRESS_GENES` (`S1PR1, CCR7, SELL`): **`3/3` (`100%`)** probes present.
- `TRM_CORE_GENES`: **`9/11`** probes present (`CD8B` and `ITGAE` are omitted from the standard 10x Visium HD Human v2 FFPE probe set).
- `HOUSEKEEPING_GENES`: **`1/3`** (`ACTB` present; `GAPDH` and `RPLP0` are excluded by 10x FFPE probe-set design to preserve read budget).

Consequently, all spatial compartment analyses below use **total-UMI CP10K normalization** (`10,000 * umi / total_umi`) and raw-UMI co-expression rather than `GAPDH`/`RPLP0` denominators.

---

## 2. Locked Spatial Units, Marker Panels & Zone Definitions (Zero Tuning)

### 2.1 Spatial Grids
1. **Native 8 µm bins (`117,559` tissue bins):** Integer grid coordinates `(row, col)` parsed deterministically from barcode `s_008um_{row:05d}_{col:05d}-1` (grid spacing = `8.0 µm`). Used for exact single-bin UMI accounting and sub-10 µm co-expression.
2. **Deterministic 4×4 Macro-Tiles (`32 µm × 32 µm` tiles: `(row // 4, col // 4)`):** Sums all 8 µm bins inside each `32 µm × 32 µm` square, retaining QC tiles with **$\ge 100$ total UMIs**.
3. **Autocorrelation-Controlled Spatial Macro-Blocks (`256 µm × 256 µm` blocks: `(tile_r // 8, tile_c // 8)`):** Independent spatial blocks used for paired within-block Wilcoxon tests so spatial correlation across neighboring 32 µm tiles cannot inflate statistical significance.

### 2.2 Locked Gene Panels
- **Epidermal keratinocytes (`EPI_GENES`):** `KRT14, KRT5, KRT10, KRT1`.
- **Dermal vascular endothelium (`ENDO_GENES`, verbatim from `trm_deconvolution.py`):** `PECAM1, CLDN5, CDH5, VWF`.
- **Dermal fibroblast stroma (`FIBRO_GENES`):** `COL1A1, COL1A2, DCN, LUM`.
- **T cells (`TCELL_GENES`):** `CD3D, CD3E, CD8A`.
- **Probe-present `TRM` / IFN chemokine axis (`TRM_PRESENT_GENES`):** `CD8A, CD69, CXCR6, IL2RB, IL15RA, GZMB, PRF1, CXCL9, CXCL10` (plus `IL15` tracked separately).
- **Follicular McSC core (`MCSC_CORE_GENES`, verbatim 12/12 from `follicular_score.py`):** `DCT, PAX3, MITF, KIT, SOX10, KCTD10, CTNNB1, EDNRB, SNAI2, LGR5, RHOA, SOX9`.
- **Mature epidermal pigment (`MEL_DIFF_GENES`, verbatim 4/4 from `follicular_score.py`):** `TYR, TYRP1, PMEL, MLANA`.
- **Laminin-332 basement-membrane axis (`LAM332_GENES`):** `LAMA3, LAMB3, LAMC2` (integrin receptors `ITGA6, ITGB4` tracked alongside).
- **Exploratory barrier axis:** `PDE4B`.

### 2.3 Mutually Exclusive 32 µm Tissue-Zone Partition (QC Tiles $\ge 100$ UMIs)
- `epidermis`: `umi_epi >= 5` AND `umi_epi > umi_fibro` AND `umi_epi > umi_endo`
- `dermal_vascular`: not `epidermis` AND `umi_endo >= 2`
- `dermal_stroma`: not `epidermis` AND not `dermal_vascular` AND `umi_fibro >= 5`
- `other`: all remaining QC tiles

For every QC tile, its exact physical distance to the epidermis (`dist_to_epidermis_um`) is defined as `32.0 * min_euclidean_tile_distance(tile, epidermis_tiles)` (`0.0 µm` for `epidermis` tiles).

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Rules

1. **S1 — Spatial Anatomical Proof of Dermal Vascular `S1PR1` Compartmentalization (3rd Orthogonal Modality):**
   - **S1a (32 µm zone & 256 µm block enrichment):** Mean `S1PR1` CP10K in `dermal_vascular` tiles exceeds `epidermis` tiles by **$\ge 3.0\times$**, with tile-level one-sided Mann-Whitney $p < 10^{-6}$ **AND** paired `256 µm` spatial-block Wilcoxon one-sided $p_{\text{block}} < 0.01$ (over blocks containing both `dermal_vascular` and `epidermis` tiles).
   - **S1b (8 µm subcellular co-expression):** Among all native 8 µm bins expressing `S1PR1 >= 1` UMI, the fraction co-expressing `ENDO_GENES >= 1` exceeds the fraction co-expressing `TCELL_GENES >= 1` by **$\ge 3.0\times$** (exact one-sided McNemar/binomial test on discordant bins $p < 10^{-6}$).
   - **S1c (Epidermal exclusion & dermal depth):** `epidermis` tiles account for **$< 20\%$** of total tissue `S1PR1` UMIs across QC 32 µm tiles, and `S1PR1+` (`S1PR1 >= 1`) tiles exhibit significantly greater `dist_to_epidermis_um` than `epidermis` (`dist = 0 µm`; median `dist_to_epidermis_um > 32 µm`).

2. **S2 — Spatial Localization of Locked 12-Gene $S_{\text{McSC}}$ & Pigment-Depleted Niche Quantifiability:**
   - **S2a (Epidermal/appendageal localization):** Across 32 µm QC tiles, `S_McSC_spatial = mean_{g in MCSC_CORE} log2(1 + CP10K_g)` is strictly higher in `epidermis` than in `dermal_stroma` (one-sided Mann-Whitney $p < 10^{-6}$ **AND** paired `256 µm` spatial-block Wilcoxon $p_{\text{block}} < 0.01$).
   - **S2b (Pigment-depleted vs pigment-retained epidermal tiles):** Partition `epidermis` tiles into **pigment-depleted (`umi_mel_diff == 0`)** vs **pigment-retained (`umi_mel_diff >= 2`)** and report exact median `S_McSC_spatial`, per-gene detection rates (`KIT, MITF, EDNRB, LGR5, SOX9, DCT, SOX10, PAX3`), and Mann-Whitney comparison (`retained > depleted`).

3. **S3 — Spatial Proximity of Chemokine / Cytotoxic Interface (`CXCL9 + CXCL10 + CD8A`) to Epidermal Junction:**
   - Across non-epidermal (`dermal_vascular` + `dermal_stroma` + `other`) QC 32 µm tiles, test whether immune-active tiles (`umi(CXCL9 + CXCL10 + CD8A) >= 1`) sit physically closer to the epidermis (smaller `dist_to_epidermis_um`) than immune-negative dermal tiles (one-sided Mann-Whitney $p < 0.01$ and paired `256 µm` spatial-block Wilcoxon $p_{\text{block}} < 0.05$).

4. **S4 — Laminin-332 Basement-Membrane Axis (`LAMA3/LAMB3/LAMC2`) Co-Localization Diagnostic:**
   - Verify `LAM332_GENES` CP10K enrichment in `epidermis` vs `dermal_stroma` ($p < 10^{-6}$ and paired `256 µm` block $p_{\text{block}} < 0.01$), and report Spearman correlations (plus block-level Spearman correlations across `256 µm` epidermal blocks to eliminate autocorrelation) between `LAM332` and `MEL_DIFF`, `S_McSC_spatial`, `CXCL9/10`, and `PDE4B` (exploratory; no direction assumed for `PDE4B`).

### Mechanical Verdicts

- **Spatial `S1PR1` Verdict:** `SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN` if S1a, S1b, and S1c all pass; otherwise `SPATIAL_S1PR1_INCONCLUSIVE`.
- **Spatial $S_{\text{McSC}}$ Verdict:** `SPATIAL_MCSC_NICHE_CONFIRMED` if S2a passes; otherwise `SPATIAL_MCSC_NOT_CONFIRMED`.
- **Spatial Interface Verdict:** `SPATIAL_JUNCTIONAL_IMMUNE_CONFIRMED` if S3 passes; otherwise `SPATIAL_IMMUNE_DIFFUSE_OR_SPARSE`.

No gene panel, QC cutoff, tile resolution, or test criterion will be changed after opening `matrix.mtx.gz`.

## Amendments

None yet.
