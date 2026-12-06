# Pre-Registration: Human 4-Tissue Endothelium-Free `CD8+` $T_{\text{RM}}$ scRNA-seq & Paired scTCR-seq Double Dissociation, Pharmacological Fluoxetine vs NB-UVB McSC Mobilization, Gut-Microbiome / Hippuric-Acid Vitiligo Perturbation, and Mouse Ear-Skin Conservation

**Pre-registration ID:** `PREREG-HUMAN-TRM-SCRNA-FLUOXETINE-MICROBIOME-2026-V1`  
**Sealed:** Pending SHA-256 lock in `forecasts/human-trm-fluoxetine-microbiome-preregistration.sha256` (22nd repository seal)  
**Blinding statement:** Written and cryptographically sealed prior to opening, decompressing, or inspecting any count table, barcode matrix, TCR contig file, or microarray intensity file in `GSE176487`, `GSE344141`, `GSE273242`, or `GSE53147`. Only public NCBI GEO series/sample text metadata (`!Series_` and `!Sample_characteristics_ch1`) were consulted to confirm species, sample counts, platforms, and experimental arm labels.

---

## 1. Scientific Rationale

Across Seals #12–#21 we established (a) a three-modality proof that vascular endothelial `S1PR1` confounds whole-skin bulk $S_{\text{TRM}}$ (`GSE311770`, `GSE298871`, `GSE326094`), (b) endothelium-free rescue of unmodified sealed `S_TRM` (`2c102804`) in sorted *mouse* `Pmel` `CD8+` T cells (`GSE169237`, `AUROC = 1.000`, `S1pr1 -4.69 log2`) and vitiligo skin `CD8+` vs `CD11c+` subsets (`GSE180647`, `AUROC = 1.000`), (c) human TCRβ skin compartmentalization (`GSE229557`, `69.4x` skin/PBMC, `91.5%` absent in blood), and (d) bi-directional IFN-$\gamma$ ↔ `MITF`-loss vicious-cycle signaling in melanocytes/McSCs (`GSE129921`, `GSE102271`) versus IFN-independent phenolic ER stress (`GSE31641`).

Four high-value, untouched datasets already indexed in our corpus (`64` total samples across `4` cohorts) directly test four remaining translational questions across Outcomes 2 and 3:

1. **Human endothelium-free 4-tissue `CD8+` $T_{\text{RM}}$ scRNA-seq + paired scTCR-seq (`GSE176487`, `Homo sapiens`, `n = 1` long-term melanoma survivor `PT649`, 4 matched tissues: `Skin`, `Blood`, `Lymph Node`, `Tumor`):** Does unmodified sealed 17-gene `S_TRM` (`2c102804`) achieve the same endothelium-free `Skin` peak and T-cell-intrinsic `S1PR1` collapse in **human** sorted `CD8+` T cells as in mouse `GSE169237`, and do paired single-cell TCR clonotypes couple skin-exclusive residency to `CD69`/`ITGAE`/`CXCR6` vs `S1PR1`/`CCR7`/`SELL`? (Strictly labeled an `n = 1` human donor with single-cell and clonotype-level statistics.)
2. **Pharmacological McSC mobilization: 2026 topical Fluoxetine vs NB-UVB (`GSE344141`, `n = 12` mouse dorsal skin: `3 Ctrl`, `3 RPT`, `3 RPT+Flu`, `3 RPT+NB-UVB`):** In an McSC-depletion (repeated depilation `RPT`) model, does topical fluoxetine mobilize locked `MCSC_CORE`, `MEL_DIFF`, or epithelial `WNT_HTR1A_8` (`Htr1a/Wnt7a/Ctnnb1/Axin2`) relative to `RPT` vehicle at day 3, how does its inflammatory profile (`Il1b`, `IFN_JAK_MODULE`, `UPR_STRESS_8`, `Il15`/`Il15ra`/`Il7`) compare head-to-head against `NB-UVB`, and does `S1pr1` remain constant?
3. **High-powered vitiligo tail skin + gut-microbiome depletion (`ABX`) + sterile hippuric acid metabolite (`GSE273242`, `PMID 40329424`, `n = 38` tail skin samples):** Across `9` Vitiligo vs `9` WT, `6` Vitiligo+ABX, `6` WT+ABX, `5` Ctrl+Hippuric Acid, and `3` WT+Vehicle, do `MEL_DIFF` and `IFN_JAK_MODULE` replicate in a well-powered `9 vs 9` cohort, does antibiotic gut-microbiome depletion reverse vitiligo inflammation or pigment loss, and does sterile hippuric acid induce oxidative/UPR stress (`UPR_STRESS_8`) orthogonally to `IFN_JAK_MODULE`?
4. **Classic ear-skin vitiligo cross-platform replication (`GSE53147`, `PMID 24523323`, `n = 6` Illumina mouse ear-skin microarrays: `3` Vitiligo vs `3` Control):** Does the classic `Pmel` ear-skin vitiligo cohort replicate `IFN_JAK_MODULE` / `ISG_INNATE_12` induction while keeping whole-skin `S1pr1` invariant (14th negative-control context)?

---

## 2. Locked Cohorts, Normalization & Gene Modules

- **Human scRNA-seq (`GSE176487`):** QC filters per cell: `n_genes >= 200`, `n_umi >= 500`, `pct_mt <= 20%`. Pure `CD8+` T cells defined strictly as `CD3D + CD3E + CD3G > 0` AND `CD8A + CD8B > 0` AND `CD4 == 0`. Single-cell normalization is `log2(1 + CP10K)`; tissue `CD8+` pseudobulk sums raw UMIs across all QC `CD8+` T cells in each tissue and converts to linear `CP10K`, feeding unmodified `compute_trm_score()` (`2c102804`).
- **Bulk RNA-seq (`GSE344141`, `GSE273242`):** Per-sample CPM across all mapped genes (`count / total_mapped_counts * 1e6`) -> `log2(1 + CPM)` for module/gene differential analysis and linear CPM for unmodified `compute_trm_score()` (`Cd8b1 -> CD8B`).
- **Microarray (`GSE53147`, `GPL6887`):** `log2` quantile-normalized (or `log2(max(x, 1))` background-offset) expression collapsed to mouse gene symbols via maximum mean expression probe per symbol.

### Locked Modules
- **Sealed 17-gene `S_TRM` (`2c102804`):** `TRM_CORE` (`CD8A, CD8B/Cd8b1, ITGAE, CD69, CXCR6, IL2RB, IL15RA, GZMB, PRF1, CXCL9, CXCL10`), `CIRC` (`CCR7, SELL, S1PR1`), `NORM` (`ACTB, GAPDH, RPLP0`).
- **Single-Cell Residency Index (`SC_RESIDENCY_6`):** `mean_log2(CD69, ITGAE, CXCR6) - mean_log2(S1PR1, CCR7, SELL)`.
- **`MCSC_CORE` (12):** `DCT, PAX3, MITF, KIT, SOX10, KCTD10, CTNNB1, EDNRB, SNAI2, LGR5, RHOA, SOX9`.
- **`MEL_DIFF` (4):** `TYR, TYRP1, PMEL, MLANA`.
- **`IFN_JAK_MODULE` (16):** `STAT1, IRF1, CXCL9, CXCL10, CXCL11, GBP1/Gbp2b, GBP2, IDO1, TAP1, B2M, PSMB8, PSMB9, WARS1/Wars, SOCS1, CD274, JAK2`.
- **`ISG_INNATE_12` (12):** `IFIT1, IFIT3, ISG15, IRF7, STAT1, STAT2, OASL2, USP18, MX1, BST2, TAP1, B2M`.
- **`UPR_STRESS_8` (8):** `DDIT3, HMOX1, GDF15, HSPA5, XBP1, ATF4, SQSTM1, IL6`.
- **`WNT_HTR1A_8` (8):** `HTR1A, WNT7A, WNT10B, CTNNB1, AXIN2, LEF1, TCF7, WLS`.
- **Mechanism Targets Tracked:** `PDE4B, ITGA6, LAMC2, LAMB3, IL1B, IL15, IL15RA, IL7, IL7R, IL2RB, IL2RG, CD274, S1PR1`.

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Rules

### Arm H — `GSE176487` (Human `PT649` 4-Tissue Sorted T-Cell 10x scRNA-seq + Paired scTCR-seq; strictly `n = 1` human donor)
- **H1 (Human Endothelium-Free `CD8+` Sealed `S_TRM` & `S1PR1` Double Dissociation):**
  - **PASS (`HUMAN_FACS_CD8_STRM_DOUBLE_DISSOCIATION_CONFIRMED`):** On `CD8+` T-cell pseudobulks, unmodified sealed `S_TRM` (`2c102804`) satisfies `Skin > Blood` AND `Skin > LN` AND `Skin S_TRM > +0.20`, AND `Skin` `CD8+` pseudobulk `S1PR1` is `>= 2.0x` lower (`<= -1.0 log2`) than BOTH `Blood` AND `LN`, AND single-cell `Skin` vs `Blood` `CD8+` T cells show `S1PR1` depletion (`p < 1e-5`, one-sided MW) AND `CD69` elevation (`p < 1e-5`, one-sided MW).
  - **FAIL (`HUMAN_FACS_CD8_STRM_NOT_CONFIRMED`):** Otherwise.
- **H2 (Human Paired scTCR + Single-Cell Residency Coupling):**
  - Match productive TCR clonotypes (`TRB` CDR3 amino acid sequence) across `Skin`, `Blood`, `LN`, and `Tumor` barcodes linked to QC `CD8+` T cells.
  - **PASS (`HUMAN_SCTCR_SKIN_RESIDENCY_COUPLED`):** `>= 50%` of unique `Skin` `CD8+` `TRB` clonotypes are absent from `Blood` AND Skin-exclusive `CD8+` T cells show higher single-cell `SC_RESIDENCY_6` than Blood-exclusive `CD8+` T cells (`delta >= +0.50 log2`, one-sided MW $p < 10^{-5}$).
  - **FAIL (`HUMAN_SCTCR_RESIDENCY_UNCOUPLED`):** Otherwise.
- **H3 (Human `CD8+` Survival Receptor & Effector Audit):** Report exact `CD8+` pseudobulk `CP10K`, `log2(1+CP10K)`, and `%` expressing cells across `Skin`, `Blood`, `LN`, `Tumor` for `IL2RB, IL7R, IL2RG, IL15RA, CXCR6, CD69, ITGAE, ZNF683, PDCD1, PDE4B, GZMB, PRF1, IFNG, S1PR1, CCR7, SELL`.

### Arm F — `GSE344141` (2026 Mouse Dorsal Skin `RPT` + Topical Fluoxetine vs NB-UVB, `n = 12`)
- **F1 (Fluoxetine Mobilization on Locked `MCSC_CORE`, `MEL_DIFF`, or `WNT_HTR1A_8`):**
  - Compare `Flu` (`n = 3`) vs `RPT` (`n = 3`) on `MCSC_CORE`, `MEL_DIFF`, and `WNT_HTR1A_8` `log2(1 + CPM)`. (Also report `NB-UVB` vs `RPT` and `RPT` vs `Ctrl` in full.)
  - **PASS (`FLUOXETINE_MOBILIZES_MCSC_OR_WNT`):** Any of `MCSC_CORE`, `MEL_DIFF`, or `WNT_HTR1A_8` rises in `Flu` vs `RPT` with `delta >= +0.30 log2` AND `AUROC = 1.000` (exact one-sided MW $p = 0.05$).
  - **FAIL (`FLUOXETINE_NO_BULK_MCSC_WNT_SIGNAL`):** Otherwise.
- **F2 (Head-to-Head Safety/Inflammation Audit & `S1pr1` 12th Context):**
  - Report `Flu` vs `RPT`, `NB-UVB` vs `RPT`, and `Flu` vs `NB-UVB` across `Il1b, IFN_JAK_MODULE, UPR_STRESS_8, Il15, Il15ra, Il7, Pde4b, Lamc2, Itga6, Htr1a, Wnt7a`.
  - **S1pr1 Verdict (`F2_S1PR1`):** `S1PR1_FLU_UVB_WHOLE_SKIN_CONSTANT` if `|delta(Flu - RPT)| < 0.50` AND `|delta(NB-UVB - RPT)| < 0.50`; else `S1PR1_FLU_UVB_SHIFTED`.

### Arm G — `GSE273242` (`n = 38` Mouse Tail Skin: Vitiligo, `ABX`, and Hippuric Acid)
- **G1 (High-Powered `9 vs 9` Tail-Skin Vitiligo Conservation):**
  - Compare `Vitiligo` (`n = 9`) vs `WT` (`Noinduction`, `n = 9`).
  - **PASS (`TAIL_VITILIGO_CONSERVATION_CONFIRMED`):** `MEL_DIFF` depleted (`delta <= -0.75 log2`, `AUROC_dep >= 0.85`, exact one-sided MW $p < 0.01$) AND `IFN_JAK_MODULE` induced (`delta >= +0.50 log2`, `AUROC >= 0.85`, exact one-sided MW $p < 0.01$).
  - **FAIL (`TAIL_VITILIGO_DIVERGENT`):** Otherwise.
- **G2 (Gut-Microbiome `ABX` Rescue Test):**
  - Compare `Vitiligo+ABX` (`n = 6`) vs `Vitiligo` (`n = 9`).
  - **PASS (`ABX_ATTENUATES_VITILIGO_SIGNATURE`):** `IFN_JAK_MODULE` drops (`delta <= -0.30 log2`, one-sided MW $p < 0.05$) OR `MEL_DIFF` rises (`delta >= +0.50 log2`, one-sided MW $p < 0.05$).
  - **FAIL (`ABX_NO_BULK_VITILIGO_REVERSAL`):** Otherwise.
- **G3 (Sterile Hippuric Acid Orthogonality):**
  - Compare `Ctrl+HA` (`n = 5`) vs `WT+Vehicle` (`n = 3`).
  - **Classification:** `HIPPURIC_ACID_STRESS_WITHOUT_IFN` if `UPR_STRESS_8` rises (`delta >= +0.30`, `AUROC >= 0.80`) AND `IFN_JAK_MODULE` `delta < +0.50`; `HIPPURIC_ACID_ACTIVATES_IFN` if `IFN_JAK_MODULE` `delta >= +0.50` and `AUROC >= 0.80`; else `HIPPURIC_ACID_BULK_NEUTRAL`.
- **G4 (`S1pr1` 13th Context):** `S1PR1_TAIL_VITILIGO_CONSTANT` if `|delta_S1pr1(Vitiligo - WT)| < 0.50 log2`; else `S1PR1_TAIL_VITILIGO_SHIFTED`.

### Arm E — `GSE53147` (`n = 6` Harris-Lab Mouse Ear-Skin Vitiligo Microarrays)
- **E1 (Cross-Platform Ear-Skin Vitiligo Conservation):**
  - Compare `Vitiligo` (`n = 3`) vs `Control` (`n = 3`).
  - **PASS (`EAR_VITILIGO_IFN_CONFIRMED`):** `IFN_JAK_MODULE` rises `>= +0.50 log2` with `AUROC = 1.000` (exact one-sided MW $p = 0.05$).
  - **FAIL (`EAR_VITILIGO_IFN_NOT_CONFIRMED`):** Otherwise.
- **E2 (`S1pr1` 14th Context):** `S1PR1_EAR_VITILIGO_CONSTANT` if `|delta_S1pr1(Vitiligo - Control)| < 0.50 log2`; else `S1PR1_EAR_VITILIGO_SHIFTED`.

---

## 4. Reporting Commitment

All passing and failing mechanical verdicts across Arms H, F, G, and E will be reported transparently in `docs/durability/human-trm-fluoxetine-microbiome-result.md` and `docs/durability/data/human-trm-fluoxetine-microbiome-validation.json`, with zero retrospective edits above `## Amendments`.

---

## Amendments

### Amendment 1 — Pre-Execution File-Format, Quantile-Matrix Scale & Symbol-Mapping Clarifications (2026-12-06)

Logged after inspecting ONLY archive member lists, table headers, and gene-symbol coverage (zero target expression values read):

1. **`GSE176487` (10x CellRanger v4 sparse MTX + VDJ contig filtering):** `GSE176487_RAW.tar` contains 4 matched `PT649` tissues (`blood`, `skin`, `tumor`, `LN`), each with `barcodes.tsv.gz`, `features.tsv.gz` (`100%` human target coverage), `matrix.mtx.gz`, and paired `filtered_contig_annotations.csv.gz`. Productive `TRB` clonotypes are matched per barcode requiring `is_cell == True`, `high_confidence == True`, `productive == True`, `chain == "TRB"`, and non-empty `cdr3`; if a barcode carries multiple productive `TRB` contigs, the contig with highest `umis` (tie-broken by `reads`) defines its primary `TRB` CDR3 amino acid sequence.
2. **`GSE344141` (raw counts + Ensembl mapping):** `GSE344141_raw_counts_All_Samples.txt.gz` contains exact headers `Ctrl_Replicate_1..3`, `RPT_Replicate_1..3`, `Flu_Replicate_1..3`, and `NB-UVB_Replicate_1..3` indexed by unversioned `ENSMUSG` IDs mapped via `ensembl_mouse_symbols.tsv` (fallback to `GSE180647` annotation), matching `100%` of target genes (`Gbp2b`/`Wars1` canonical aliases).
3. **`GSE273242` (38-sample count matrix + built-in `Symbol` column):** `GSE273242_All_reads_counts.txt.gz` provides all 38 sample count columns (`Vitiligo*` `n=9`, `Noinduction*` `n=9`, `VitiligoABX*` `n=6`, `NoinductionABX*` `n=6`, `Ctrl-HA-*` `n=5`, `Vehicle*` `n=3`) plus column `39` (`Symbol`, with Ensembl fallback). `14/16` `IFN_JAK_MODULE` genes (`Cxcl11` and `Psmb9` absent from the deposited table) and `100%` of `MEL_DIFF`, `MCSC_CORE`, `ISG_INNATE_12`, `UPR_STRESS_8`, `S_TRM`, and mechanism targets are present.
4. **`GSE53147` (author quantile-normalized `series_matrix.txt.gz` + `GPL6887.annot.gz`):** `GSE53147_series_matrix.txt.gz` stores author Matlab quantile-normalized linear intensities (`GSM1283014–GSM1283016` Control, `GSM1283017–GSM1283019` Vitiligo), which are transformed via `log2(max(x, 1.0))` and collapsed to mouse symbols via `GPL6887.annot.gz` (`Gene symbol` column, selecting the probe with highest mean intensity per symbol; `100%` target coverage). Note that `GSE53147` matrix values are already quantile-normalized linear intensities; linear values feed `compute_trm_score()` for exploratory whole-skin `S_TRM` reporting while `log2` values feed `E1`/`E2`.
