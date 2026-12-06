# Pre-Registration: Single-Cell Compartment Deconvolution of Dermal `S1PR1` Confounding and Sealed $S_{\text{TRM}}$ / $S_{\text{McSC}}$ Validation in Independent Whole-Skin scRNA-seq (`GSE298871`)

- **Pre-registration ID:** `PREREG-TRM-SC-DECONV-2026-V1`
- **Date written:** `2026-12-06` (prior to opening `GSE298871_RAW.tar` or inspecting any gene expression value)
- **Seal file:** `forecasts/trm-singlecell-deconvolution-preregistration.sha256`
- **Prior sealed signatures tested unmodified:**
  - Sealed 17-gene $S_{\text{TRM}}$ (`src/vitiligo/models/trm_score.py`, `trm-il15-relapse`, seal `2c102804`)
  - Sealed 12-gene $S_{\text{McSC}}$ (`src/vitiligo/models/follicular_score.py`, `PREREG-MCSC-2026-V1`)

---

## 1. Scientific Rationale

In `PREREG-TRM-CROSSCOHORT-2026-V1` ([`trm-cross-cohort-result.md`](trm-cross-cohort-result.md)), evaluating unmodified sealed $S_{\text{TRM}}$ across four bulk human skin cohorts returned `ASSAY_DETECTION_FAILURE_1MM`: shallow (~4.1M-read) untargeted 1 mm bulk punch RNA-seq (`GSE311770`) dropped out rare intraepidermal $T_{\text{RM}}$ genes (`7/11` core genes median CPM $\ge 1.0$), and whole-skin bulk cohorts exhibited pervasive `S1PR1` expression (`96.1%` of `GSE311770` LS/PL biopsies vs. `0%` in `GSE203262` epidermal suction blisters), collapsing core $T_{\text{RM}}$ separation in `GSE53146` (`AUROC = 0.840` → `0.440`).

We diagnosed two mechanistic causes: **(1) non-immune vascular endothelial `S1PR1` expression in dermal whole skin**, which contaminates the circulating T-cell subtraction term `log_circ = log2(1 + mean(CCR7, SELL, S1PR1))`; and **(2) whole-skin dilution of rare intraepidermal CD8+ $T_{\text{RM}}$ cells**.

`GSE298871` (deposited June 2025; *"Transcriptomic profiling of vitiligo patients shows polar immune dysregulation in involved and uninvolved skin"*) is a completely independent human whole-skin 10x Genomics single-cell RNA-seq cohort comprising **17 biopsies** (`6` lesional `LS`, `5` paired non-lesional `NL`, and `6` healthy controls `HC`), never opened or scored by any model in this repository. Single-cell resolution on whole human vitiligo skin permits a direct, falsifiable compartment-deconvolution test of both our endothelial `S1PR1` confounding diagnosis and our sealed $S_{\text{TRM}}$ and $S_{\text{McSC}}$ signatures.

---

## 2. Dataset & Sample Mapping (Fixed Strictly from Metadata)

All 17 samples in `data/geo/GSE298871/GSE298871_RAW.tar` are mapped deterministically from GEO accession titles prior to inspecting any matrix:

- **Lesional vitiligo (`LS`, $n = 6$):** `GSM9025366` (`486_LS`), `GSM9025370` (`BIO023_LS`), `GSM9025374` (`DER114_LS`), `GSM9025376` (`DER115_LS`), `GSM9025378` (`DER119_LS`), `GSM9025380` (`DER120_LS`).
- **Non-lesional vitiligo (`NL`, $n = 5$, all paired with `LS`):** `GSM9025367` (`486_NL`), `GSM9025375` (`DER114_NL`), `GSM9025377` (`DER115_NL`), `GSM9025379` (`DER119_NL`), `GSM9025381` (`DER120_NL`).
- **Healthy control skin (`HC`, $n = 6$):** `GSM9025365` (`465`), `GSM9025368` (`632`), `GSM9025369` (`658`), `GSM9025371` (`CON161`), `GSM9025372` (`CON171`), `GSM9025373` (`CON194`).

**Disclosure of prior abstract knowledge:** The GEO summary notes active inflammatory dysregulation in both `LS` and `NL` skin relative to `HC` (including Th1 `CXCL9/CXCL10`, Th2, and Th17/22 markers). Therefore, **`LS` vs. `HC` ($n = 6$ vs $6$)** is pre-registered as the primary disease-vs-healthy contrast, with **paired `LS` vs. `NL` ($n = 5$ pairs)** reported alongside as a secondary intra-patient contrast. No count matrix, gene expression table, cell-type distribution, or score from `GSE298871` was viewed prior to sealing.

---

## 3. Fixed Single-Cell Compartment & Normalization Specification

1. **Cell-level QC filter:** Retain all droplets with total UMI $\ge 200$ and $\ge 100$ detected genes (`count > 0`).
2. **Deterministic marker-based compartment assignments (raw UMI counts per cell, fixed a priori):**
   - `endothelial`: `PECAM1 > 0` AND (`CLDN5 > 0` OR `CDH5 > 0` OR `VWF > 0`).
   - `t_cell`: (`CD3D > 0` OR `CD3E > 0` OR `CD3G > 0` OR `TRAC > 0`) AND NOT `endothelial`.
   - `keratinocyte_or_epidermal`: (`KRT14 > 0` OR `KRT5 > 0` OR `KRT1 > 0` OR `KRT10 > 0` OR `MLANA > 0` OR `PMEL > 0` OR `DCT > 0` OR `TYRP1 > 0` OR `CD207 > 0`) AND NOT `endothelial`.
   - `dermal_fibroblast`: (`COL1A1 >= 2` AND `DCN >= 2`) AND NOT `endothelial` AND NOT `t_cell` AND NOT `keratinocyte_or_epidermal`.
   - **Four pseudobulk views constructed per biopsy** by summing raw UMIs across the compartment's cells and normalizing to CP10K (`raw_sum / total_umi * 1e4`, matching `GSE203262` suction-blister pseudobulk normalization in `trm_score.py`):
     1. `whole_skin`: all QC-passing cells (in-silico whole-skin punch bulk).
     2. `non_endothelial`: all QC-passing cells NOT in `endothelial`.
     3. `epidermal_proxy`: all cells in `keratinocyte_or_epidermal` OR `t_cell` (excluding `endothelial` and dermal stroma — in-silico epidermal suction blister).
     4. `t_cell`: all cells in `t_cell` (pure lymphocyte compartment; requires $\ge 10$ T cells per biopsy to score).
3. **Unmodified signatures scored:**
   - **Sealed $S_{\text{TRM}}$:** exact `compute_trm_score` from `src/vitiligo/models/trm_score.py` (`s_trm`, `log_trm`, `log_circ`, `log_norm`, plus diagnostic `score_core_geom = log_trm / max(log_norm, 1e-6)`).
   - **Sealed $S_{\text{McSC}}$:** exact `compute_follicular_score` from `src/vitiligo/models/follicular_score.py` (`s_mcsc`, `s_mcsc_lineage`, `s_mcsc_niche`, `s_mel_diff`).
   - **Positive control (melanocyte loss):** `s_mel_diff` (`log2(1 + geom_mean(TYR, TYRP1, PMEL, MLANA)) / log_norm`) on `whole_skin`.

---

## 4. Pre-Registered Hypotheses & Mechanical Decision Rules

All tests are exact non-parametric one-sided Mann-Whitney U (unpaired `LS` vs `HC`, $n=6$ vs $6$) or exact Wilcoxon signed-rank tests (paired comparisons across $n=17$ biopsies or $n=5$ `LS`/`NL` pairs).

1. **H4 — Biological Positive Control (Melanocyte Depletion):**
   - On `whole_skin`, mature epidermal melanocyte score `s_mel_diff` is depleted in `LS` vs `HC` with **`AUROC >= 0.90` and one-sided Mann-Whitney $p < 0.01$**. (Required sanity gate before interpreting H1–H3.)

2. **H1 — Direct Single-Cell Proof of Dermal Vascular Endothelial `S1PR1` Confounding:**
   - **H1a (Dominant cellular source):** Across all 17 biopsies pooled, `endothelial` cells account for **$> 50\%$ of total skin `S1PR1` UMIs** AND strictly more `S1PR1` UMIs than `t_cell` (with per-biopsy paired `endothelial_s1pr1_umi > t_cell_s1pr1_umi`, one-sided Wilcoxon $p < 0.05$ across $n = 17$).
   - **H1b (Removal effect):** Removing `endothelial` cells (`non_endothelial` vs `whole_skin`) reduces pseudobulk `S1PR1` CP10K by a **median of $\ge 50\%$** across the 17 biopsies (one-sided paired Wilcoxon $p < 0.01$).

3. **H2 — Compartment Isolation Rescues Sealed $S_{\text{TRM}}$:**
   - **H2a (Rescue gate):** Removing vascular endothelium (`non_endothelial`) or isolating the epidermal compartment (`epidermal_proxy`) yields a **higher `LS` vs `HC` AUROC than `whole_skin`** (or preserves `AUROC >= 0.80` while increasing Hedges' $g$) AND achieves **`AUROC >= 0.80` with one-sided Mann-Whitney $p < 0.05$** for unmodified sealed $S_{\text{TRM}}$ in `non_endothelial` or `epidermal_proxy`. (`t_cell` pseudobulk and paired `LS` vs `NL` $n=5$ are reported alongside as secondary diagnostics.)
   - **H2b (Confounding attenuation):** Across the 17 biopsies, `log_circ` is strictly higher in `whole_skin` than in `epidermal_proxy` (one-sided paired Wilcoxon $p < 0.01$).

4. **H3 — Independent Single-Cell Replication of Sealed $S_{\text{McSC}}$:**
   - On `whole_skin` pseudobulks of `GSE298871`, unmodified sealed 12-gene $S_{\text{McSC}}$ is significantly depleted in `LS` vs `HC` with **`AUROC >= 0.80` and one-sided Mann-Whitney $p < 0.05$**. (Paired `LS < NL` across $n=5$ pairs is reported alongside.)

### Mechanical Verdicts

- **Primary $S_{\text{TRM}}$ Deconvolution Verdict:**
  - `POSITIVE_CONTROL_FAIL` if H4 fails.
  - `ENDOTHELIAL_CONFOUNDING_CONFIRMED_AND_RESCUED` if H4, H1a, H1b, and H2a all pass.
  - `ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE` if H4, H1a, and H1b pass, but H2a fails.
  - `ENDOTHELIAL_HYPOTHESIS_REFUTED` if H4 passes, but H1a or H1b fails.
- **Secondary $S_{\text{McSC}}$ Replication Verdict:**
  - `MCSC_SC_REPLICATED` if H4 and H3 pass; otherwise `MCSC_SC_NOT_REPLICATED`.

No formula, gene list, threshold, or compartment rule will be altered after inspecting `GSE298871`. Any exploratory observations will be reported strictly as post-hoc diagnostics.

## Amendments

None yet.
