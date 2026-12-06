# Pre-Registration: Multi-Cohort Out-of-Sample Replication of Peripheral Blood Immune & Activity Signatures in Non-Segmental Vitiligo (`GSE186928`, `GSE205751`, `GSE282793`)

- **Pre-registration ID:** `PREREG-BLOOD-ACTIVITY-2026-V1`
- **Date written:** `2026-12-06` (prior to opening any expression matrix or row in `GSE186928`, `GSE205751`, or `GSE282793`)
- **Seal file:** `forecasts/blood-biomarker-preregistration.sha256`
- **Outcome addressed:** Outcome 1 ([`docs/spread/arrest-definition-draft.md`](arrest-definition-draft.md), Roadmap 1.2) and independent replication of `GSE231794` Phase B PBMC immunome observations ([`docs/cellgemma-immunome-atlas-result.md`](../cellgemma-immunome-atlas-result.md))

---

## 1. Scientific Rationale

In [`docs/spread/arrest-definition-draft.md`](arrest-definition-draft.md), we drafted a consensus clinical definition of vitiligo disease arrest and recommended keeping peripheral blood transcriptomics **strictly exploratory** rather than using blood gene expression as a trial entry or endpoint gate until replicated across independent human cohorts. Separately, in our CellGemma Phase B immunome atlas on `GSE231794` (`135,256` PBMCs across 5 progressive NSV donors `PV1–PV5` and 3 healthy controls `HC1–HC3`), we observed peripheral `CD4+` T-cell depletion (`0.67x`, Welch $p = 0.0338$) and `Treg` reduction (`0.56x`) alongside elevated baseline `IFN_JAK` / cytotoxic priming in progressive vitiligo.

Three completely independent human peripheral blood / PBMC vitiligo cohorts sit untouched in local storage (`data/geo/`) and have never been scored by any pipeline in this repository:
1. **`GSE186928` (2021):** 5 age- and sex-matched non-segmental vitiligo (`VP`) vs. healthy control (`NP`) PBMC RNA-seq pairs (`10` donors; files `NP1--VP1` through `NP5--VP5`).
2. **`GSE205751` (2023):** 3 non-segmental vitiligo (`Vitiligo_4, 6, 7`) vs. 3 healthy control (`control_2, 3, 4`) purified peripheral T-cell microarrays (`6` donors).
3. **`GSE282793` (2025):** 11 independent non-segmental vitiligo patient PBMC 10x Multiome GEX single-cell libraries (`GSM8650682`–`GSM8650692`, `VIT001`–`VIT030`).

---

## 2. Locked Gene Modules & Lineage Definitions (Zero Tuning)

All gene modules and single-cell lineage gates are imported verbatim from existing locked modules in `src/vitiligo/`:

1. **`IFN_JAK_MODULE` (16 genes, `src/vitiligo/cellgemma/benchmark.py`):**
   `CXCL9, CXCL10, CXCL11, STAT1, IRF1, GBP1, GBP2, ISG15, MX1, OAS1, B2M, HLA-A, HLA-B, HLA-C, SOCS1, IDO1`.
2. **`TREG_IDENTITY_GENES` (12 genes, `src/vitiligo/cellgemma/immunome_atlas.py`):**
   `FOXP3, IL2RA, CTLA4, IKZF2, TIGIT, TNFRSF18, TNFRSF4, CCR4, IL10, TGFB1, LRRC32, STAT5A`.
3. **`TRM_CORE_GENES` (11 genes, `src/vitiligo/models/trm_score.py`, peripheral effector/cytotoxic comparator):**
   `CD8A, CD8B, ITGAE, CD69, CXCR6, IL2RB, IL15RA, GZMB, PRF1, CXCL9, CXCL10`.
4. **`HOUSEKEEPING_GENES` (`src/vitiligo/models/trm_score.py`):** `ACTB, GAPDH, RPLP0`.
5. **6-Lineage PBMC Single-Cell Classifier (`_compute_pbmc_lineage_masks`, `src/vitiligo/cellgemma/baselines.py`):**
   Mutually exclusive raw-UMI partition into `cd8`, `treg`, `cd4`, `nk`, `mono_dc`, `bcell` after cell QC ($\ge 200$ total UMIs and $\ge 100$ detected genes per droplet).

### Scale-Agnostic Module Scoring Rule (Fixed a Priori)

- **Linear-scale cohorts (`GSE186928` RNA-seq, `GSE282793` / `GSE231794` CP10K pseudobulks; detected automatically when median positive expression of tracked genes $> 30$):**
  $$S_M = \frac{\text{mean}_{g \in M}\log_2(1 + \max(x_g, 0))}{\max(\text{mean}_{h \in \text{HK}}\log_2(1 + \max(x_h, 0)),\; 10^{-6})}$$
- **Already-log2 microarray (`GSE205751` `Normalized Intensity`, when median positive expression $\le 30$; duplicate probes collapsed by mean per uppercase HGNC `GeneName`):**
  $$S_M = \text{mean}_{g \in M}(x_g) - \text{mean}_{h \in \text{HK}}(x_h)$$

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Gates

1. **B1 — Replicated Peripheral `IFN_JAK` Elevation (`GSE186928` + `GSE205751`):**
   - `GSE186928` ($n = 5$ matched `VP` vs `NP` pairs): exact one-sided paired Wilcoxon test (`VP > NP`).
   - `GSE205751` ($n = 3$ Vitiligo vs $3$ Control purified T cells): exact one-sided Mann-Whitney U test (`Vitiligo > Control`).
   - **Pass criterion:** Positive direction (`median_diff > 0` in `GSE186928` AND `hedges_g > 0` in `GSE205751`) in **`2/2`** cohorts AND combined Stouffer one-sided **$p < 0.05$**.

2. **B2 — Replicated Peripheral `Treg` Transcriptional Depletion (`GSE186928` + `GSE205751`):**
   - `GSE186928` ($n = 5$ pairs): exact one-sided paired Wilcoxon test (`VP < NP`).
   - `GSE205751` ($n = 3$ vs $3$): exact one-sided Mann-Whitney U test (`Vitiligo < Control`).
   - **Pass criterion:** Negative direction (`median_diff < 0` in `GSE186928` AND `hedges_g < 0` in `GSE205751`) in **`2/2`** cohorts AND combined Stouffer one-sided **$p < 0.05$**.

3. **B3 — Independent Single-Cell PBMC Lineage Replication (`GSE282793`, $n = 11$ NSV Donors vs. `GSE231794` Reference):**
   - Apply unmodified `_compute_pbmc_lineage_masks` to all 11 GEX matrices of `GSE282793_RAW.tar` (and identically to `GSE231794_RAW.tar` `PV1–PV5` and `HC1–HC3` under the same QC threshold so the reference is computed with identical code).
   - **B3a (`CD4+` depletion check):** `GSE282793` ($n = 11$ NSV) `CD4+` share of classified 6-lineage PBMCs is lower than `GSE231794` `HC` ($n = 3$) via exact one-sided Mann-Whitney $p < 0.05$ AND `median(GSE282793)` sits closer to `median(GSE231794_PV)` than to `median(GSE231794_HC)`. (`Treg` share and `CD8+` share are tested identically and reported alongside, noting explicitly that cross-study comparison between 10x Multiome nuclei/GEX and 10x 3' scRNA-seq carries chemistry/batch confounding.)
   - **B3b (Inter-donor heterogeneity diagnostic):** Report mean, SD, CV, min–max range of `CD8+` `S_IFN_JAK`, `CD8+` `TRM_CORE`, and `CD4+`/`Treg` shares across the 11 `GSE282793` NSV donors.

### Mechanical Verdicts

- **Outcome 1 Blood Activity Biomarker Verdict:**
  - `BLOOD_IFN_JAK_REPLICATED` if B1 passes; otherwise `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`.
- **Peripheral Treg Depletion Verdict:**
  - `BLOOD_TREG_DEPLETION_REPLICATED` if B2 passes; otherwise `BLOOD_TREG_DEPLETION_NOT_REPLICATED`.
- **Single-Cell Lineage Replication Verdict:**
  - `SC_CD4_DEPLETION_CONSISTENT` if B3a passes; otherwise `SC_CD4_DEPLETION_INCONSISTENT_OR_BATCH_CONFOUNDED`.

No gene panel, threshold, or normalization rule will be modified after inspecting any expression value in `GSE186928`, `GSE205751`, or `GSE282793`.

## Amendments

None yet.
