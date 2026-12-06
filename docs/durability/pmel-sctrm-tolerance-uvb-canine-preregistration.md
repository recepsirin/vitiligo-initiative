# Pre-Registration: Single-Cell Multi-Organ `Pmel` $T_{\text{RM}}$ Validation, Self-Antigen `Dct-/-` Tolerance Specificity, Single-Cell UVB ± COX-2 Skin Immune Deconvolution, and 3rd-Species Spontaneous Canine Vitiligo/VKH Conservation

**Pre-registration ID:** `PREREG-PMEL-SCTRM-TOLERANCE-UVB-CANINE-2026-V1`  
**Sealed:** Pending SHA-256 lock in `forecasts/pmel-sctrm-tolerance-uvb-canine-preregistration.sha256` (23rd repository seal — completing 100% of viable vitiligo/melanocyte/$T_{\text{RM}}$ expression cohorts in the repository corpus)  
**Blinding statement:** Written and cryptographically sealed prior to opening, decompressing, or reading any count matrix, `.tar` archive, or `.xlsx` file from `GSE171161`, `GSE171221`, `GSE247694`, or `GSE154024`. Only public NCBI GEO brief metadata headers (`!Series_` and `!Sample_characteristics_ch1`) were consulted to verify species, sample counts, platforms, and group labels.

---

## 1. Scientific Rationale

Across Seals #12–#22 we validated unmodified sealed 17-gene $S_{\text{TRM}}$ (`2c102804`), locked 12-gene $S_{\text{McSC}}$, and Outcome 2/3 causal mechanism targets (`PDE4B`, `IL1B`, `IL7R`/`IL2RB`, `LAMC2`/`ITGA6`, `S1PR1`) across bulk, scRNA-seq, 8 µm Visium HD spatial, Olink proteomics, and paired TCRβ/scTCR cohorts. Four remaining untouched expression datasets already indexed in our corpus (`33` samples/libraries across `4` cohorts) close four final mechanistic gaps:

1. **Single-cell multi-organ `Pmel` `CD8+` $T_{\text{RM}}$ (`GSE171161`, `16` libraries across `Skin`, `LN`, `Lung`, `Liver` from MAV mice 45 days post-surgery):** Single-cell counterpart to bulk `GSE169237` (Seal #20), testing whether unmodified sealed `S_TRM` peaks strictly in cutaneous `Pmel` `CD8+` $T_{\text{RM}}$ opposite linear `S1pr1` collapse at single-cell resolution, and quantifying `Il2rb`, `Il7r`, and `Pde4b` across all four organs.
2. **Melanocyte self-antigen peripheral tolerance vs cutaneous residency (`GSE171221` Experiment 1 bulk RNA-seq, `n = 6`: `3 WT` tolerant vs `3 Dct-/-` non-tolerant splenic `Trp2`-specific `CD8+` T cells):** Does lifelong peripheral exposure to endogenous melanocyte `Dct` (`Trp2`) antigen in spleen induce a `S_TRM`-like or `S1pr1`-suppressed state, or do circulating/splenic autoreactive `CD8+` T cells remain strictly non-resident (`S_TRM < +0.15`, high `S1pr1`) regardless of self-antigen tolerance?
3. **Single-cell immune deconvolution of 3× UVB ± COX-2 overexpression in dorsal skin (`GSE247694`, `PMID 38280858`, `n = 3` 10x scRNA-seq libraries: `WTctrl`, `WTUV`, `RPUV`):** Directly resolves at single-cell resolution which cutaneous immune cells (`Myeloid` vs `T cells`) drive the acute UVB `Il1b` surge (`+1.05` in Seal #21 `GSE247532`; `+4.63` in Seal #22 `GSE344141`) and $T_{\text{RM}}$ homeostatic cytokine shifts.
4. **3rd mammalian species — spontaneous canine vitiligo & VKH/uveodermatologic syndrome (`GSE154024`, `PMID 33384688`, `Canis lupus familiaris`, `n = 8`: `2` VKH + `1` spontaneous vitiligo vs `5` healthy skin biopsies on `160`-probe custom NanoString):** Tests whether our locked `IFN_JAK_MODULE` and mechanism targets conserve across spontaneous autoimmune depigmentation in a third mammalian species (`dog`, alongside `human` and `mouse`).

---

## 2. Locked Normalization, QC & Gene Modules

- **scRNA-seq (`GSE171161`, `GSE247694`):** Standard cell QC (`n_genes >= 200`, `n_umi >= 500`, `pct_mt <= 20%`). Single-cell expression `log2(1 + CP10K)`; pseudobulk sums raw UMIs per compartment/organ and converts to linear `CP10K`, feeding unmodified `compute_trm_score()` (`2c102804`, `Cd8b1 -> CD8B`).
  - In `GSE247694`, immune compartments are defined deterministically without post-hoc clustering: **Myeloid** (`Itgam + Itgax + Cd68 + Lyz2 + Cd207 > 0` AND `Cd3d + Cd3e + Cd3g == 0`) vs **T cells** (`Cd3d + Cd3e + Cd3g > 0` AND `Cd68 + Lyz2 == 0`).
- **Bulk RNA-seq (`GSE171221` Experiment 1):** Per-sample CPM across all mapped genes -> `log2(1 + CPM)` for differential expression and linear CPM for unmodified `compute_trm_score()`.
- **Canine NanoString (`GSE154024`):** Total-count (or housekeeping-normalized if deposited normalized; exact pre-execution column format logged under `## Amendments`) counts scaled per sample to `10,000` total counts (`CP10K`) and transformed via `log2(1 + CP10K)`.
- **Locked Modules:** Unmodified 17-gene `S_TRM` (`2c102804`), `SC_RESIDENCY_6` (`mean_log2(Cd69, Itgae, Cxcr6) - mean_log2(S1pr1, Ccr7, Sell)`), `IFN_JAK_MODULE` (16 canonical slots, `Gbp2b`/`Wars` mouse aliases), `ISG_INNATE_12` (12), `MCSC_CORE` (12), `MEL_DIFF` (4), and Mechanism Targets (`Pde4b, Itga6, Lamc2, Il1b, Il15, Il15ra, Il7, Il7r, Il2rb, Il2rg, Cd274, S1pr1, Pdcd1, Tox`).

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Rules

### Arm P — `GSE171161` (Single-Cell MAV `Pmel` `CD8+` T Cells Across `Skin`, `LN`, `Lung`, `Liver`)
- **P1 (Single-Cell `Pmel` `S_TRM` & Linear `S1pr1` Collapse):**
  - **PASS (`SC_PMEL_SKIN_STRM_AND_S1PR1_CONFIRMED`):** On organ pseudobulks (`CP10K`), unmodified sealed `S_TRM` (`2c102804`) satisfies `Skin > LN`, `Skin > Lung`, `Skin > Liver`, AND `Skin S_TRM > +0.20`; AND linear `Skin` `S1pr1` `CP10K` is `>= 2.0x` lower than `LN` (`Skin / LN <= 0.50`); AND single-cell `Skin` vs `LN` `Pmel` cells show `S1pr1` depletion (`p < 1e-5`, one-sided MW) AND `Cd69` elevation (`p < 1e-5`, one-sided MW).
  - **FAIL (`SC_PMEL_SKIN_STRM_NOT_CONFIRMED`):** Otherwise.
- **P2 (Single-Cell Organ Audit):** Report exact organ pseudobulk `CP10K`, `%` expressing cells, and single-cell `SC_RESIDENCY_6` across `Skin`, `LN`, `Lung`, `Liver` for `Cd69, Itgae, Cxcr6, Il2rb, Il7r, Il2rg, Pde4b, Gzmb, Prf1, Ifng, Pdcd1, Tox, S1pr1, Ccr7, Sell`.

### Arm T — `GSE171221` (Experiment 1 Bulk RNA-seq: `3 WT` Tolerant vs `3 Dct-/-` Non-Tolerant Splenic `Trp2` `CD8+` T Cells)
- **T1 (Splenic Self-Tolerance Remains Distinct From Cutaneous `S_TRM`):**
  - **PASS (`SPLENIC_TOLERANCE_DISTINCT_FROM_SKIN_TRM`):** Both `WT` (`n = 3`) and `Dct-/-` (`n = 3`) splenic `Trp2` `CD8+` T cells exhibit mean sealed `S_TRM < +0.15` AND mean `S1pr1 > 4.0 log2(1 + CPM)` AND `|delta_S1pr1(WT - DctKO)| < 0.75 log2`.
  - **FAIL (`SPLENIC_TOLERANCE_ALTERS_STRM_OR_S1PR1`):** Otherwise.
- **T2 (Tolerance Target Audit):** Report exact `WT - Dct-/-` `log2(1 + CPM)` deltas, AUROC, and exact two-sided MW $p$ for `S_TRM, S1pr1, Ccr7, Sell, Cd69, Itgae, Cxcr6, Il2rb, Il7r, Pdcd1, Tox, Pde4b, Gzmb, Prf1, Ifng`.

### Arm S — `GSE247694` (10x Immune-Enriched Dorsal Skin scRNA-seq: `WTctrl`, `WTUV`, `RPUV`)
- **S1 (Myeloid Compartment Drives UVB-Induced Cutaneous `Il1b`):**
  - **PASS (`SC_UVB_MYELOID_IL1B_COMPARTMENT_CONFIRMED`):** In `WTUV`, cutaneous myeloid cells express `>= 4.0x` higher linear `Il1b` `CP10K` than cutaneous T cells (single-cell one-sided MW $p < 10^{-5}$) AND myeloid `Il1b` rises in `WTUV` vs `WTctrl` (single-cell one-sided MW $p < 10^{-3}$).
  - **FAIL (`SC_UVB_MYELOID_IL1B_NOT_CONFIRMED`):** Otherwise.
- **S2 (COX-2 + UVB Compartment & Niche Audit):** Report compartment cell fractions (`Myeloid`, `T cells`, `Other`) and per-compartment `CP10K` across `WTctrl`, `WTUV`, and `RPUV` for `Il1b, Cxcl16, Cxcl9, Cxcl10, Il15, Il15ra, Il7, Il7r, Il2rb, Pde4b, S1pr1`, and T-cell sealed `S_TRM`.

### Arm C — `GSE154024` (3rd-Species Canine Spontaneous Vitiligo `n = 1` + VKH `n = 2` vs Healthy `n = 5`, 160-Probe NanoString)
- **C1 (3rd-Species Autoimmune Depigmentation `IFN_JAK` Conservation):**
  - Compare pooled autoimmune depigmentation (`VKH + Vitiligo`, `n = 3`) vs `Healthy` (`n = 5`) across all matched probes from locked `IFN_JAK_MODULE` (requiring `>= 4` matched probes).
  - **PASS (`CANINE_AUTOIMMUNE_IFN_CONSERVATION_CONFIRMED`):** `delta(Autoimmune - Healthy) >= +0.50 log2`, `AUROC = 1.000`, AND exact one-sided MW $p <= 0.018$ (`1 / 56 = 0.01786`).
  - **FAIL (`CANINE_AUTOIMMUNE_IFN_DIVERGENT`):** Otherwise.
- **C2 (Canine Vitiligo `n = 1` vs VKH `n = 2` vs Healthy `n = 5` Target Audit):** Report exact per-group values for every matched `IFN_JAK`, `ISG`, pigment, and mechanism probe (`CXCL9, CXCL10, STAT1, IRF1, IFNG, CD8A, IL15, IL15RA, IL7, IL7R, IL1B, PDE4B, TYR, DCT, PMEL, MLANA, MITF, S1PR1`).

---

## 4. Reporting Commitment

All passing and failing mechanical verdicts across Arms P, T, S, and C will be reported transparently in `docs/durability/pmel-sctrm-tolerance-uvb-canine-result.md` and `docs/durability/data/pmel-sctrm-tolerance-uvb-canine-validation.json`, with zero retrospective edits above `## Amendments`.

---

## Amendments

### Amendment 1 — Pre-Execution File-Format & Canine NanoString 156-Probe Manifest Clarifications (2026-12-06)

Logged after inspecting ONLY file headers, archive members, and probe-name lists (zero expression counts read):

1. **`GSE171161` (`Pmel_Memory_counts.txt.gz`):** R `write.table`-formatted dense count matrix with `5,727` cell-barcode headers (`D45.ln2_*`, `liver_*`, `lung_*`, `skin2_*`) on row 0 (no column-0 label) and mouse gene symbols in field 0 of rows `1..M`. Standard cell QC (`n_genes >= 200`, `n_umi >= 500`, `pct_mt <= 20%`, where mouse mitochondrial genes match `MT-` prefix case-insensitively) is applied per organ.
2. **`GSE171221` (Experiment 1 raw counts):** `GSE171221_experiment_1_bulk_rnaseq_raw_counts.txt.gz` has headers `ensembl_id, KO1, KO2, KO3, WT1, WT2, WT3` mapped to mouse symbols via the `GSE344141` + `GSE180647` Ensembl-to-symbol union (`KO` = `Dct-/-`, `WT` = `wildtype`).
3. **`GSE247694` (10x CellRanger v6 sparse MTX):** `GSE247694_RAW.tar` holds `GSM7898982_WTctrl`, `GSM7898983_WTUV`, and `GSM7898984_RPUV` with mouse gene symbols in column 2 of `features.tsv.gz`.
4. **`GSE154024` (Canine 156-endogenous-probe NanoString `.xlsx` manifest):** `GSE154024_counts_matrix.xlsx` stores probe symbols in `Probe Name` (`Class Name` = `156 Endogenous`, `4 Housekeeping` [`B2M, CG14980, HPRT, RPL13A`], `6 Positive`, `8 Negative`). Only `2` endogenous `IFN_JAK_MODULE` probes (`CXCL10`, `CXCL11`; `B2M` is housekeeping) and `2` endogenous `ISG_INNATE_12` probes (`ISG15`, `USP18`) exist on this custom panel (`4` total locked IFN/ISG endogenous probes: `CXCL10, CXCL11, ISG15, USP18`, evaluated for `C1` alongside `CXCL10+CXCL11` and `IFNG, CD8A, GZMB, PRF1, IL15, CD215[IL15RA], CXCL16, IL21, IL21R, IL1, TYR, DCT, KIT`). `S1PR1` is not on the 156-probe panel and is therefore reported as absent. Endogenous counts are scaled per sample to `10,000` total endogenous counts (`CP10K`, `log2(1 + CP10K)`) with housekeeping geometric-mean normalization reported alongside as a sensitivity check.
