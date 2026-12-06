# Pre-Registration #18: Multi-Context Human Vitiligo Validation (`GSE229557`, `GSE295344`, `GSE188603`, `GSE168325`)

- **Pre-Registration ID:** `PREREG-MULTI-CONTEXT-HUMAN-2026-V1`
- **Date sealed:** `2026-12-06` (prior to downloading or inspecting any numeric expression, DESeq2, or TCR rearrangement row)
- **Seal file:** [`forecasts/multi-context-human-preregistration.sha256`](../../forecasts/multi-context-human-preregistration.sha256)
- **Linked Outcomes & Mechanisms:** Outcome 1 (peripheral blood vs skin compartmentalization), Outcome 2 (`follicular-reservoir-limits-repigmentation`, `pde4b-barrier-non-responder`, `laminin332-melanocyte-dedifferentiation`), Outcome 3 (`trm-il15-relapse`, `nlrp1-il1b-trm-amplification`, `gamma-c-redundancy-il7-escape`)
- **Zero-Peeking Attestation:** Prior to sealing, only NCBI GEO series metadata, GSM sample labels, and row-1 column headers were inspected. Zero numeric expression values, DESeq2 statistics, or TCR clonotype frequencies were downloaded or read.

---

## 1. Scientific Rationale & Scope

Following our three-modality skin biomarker proofs (`GSE311770`, `GSE298871`, `GSE326094`), 4-cohort peripheral blood null (`GSE186928`, `GSE205751`, `GSE282793`, `GSE231794`), and causal human skin/melanocyte perturbations (`GSE234070`, `GSE129921`), four untouched human GEO cohorts in our corpus test complementary, orthogonal axes of human vitiligo biology:

| Arm | GEO Series | Human Context | Design & Sample Size | Locked Statistical Scope |
|---|---|---|---|---|
| **A** | `GSE229557` (`PMID 37680638`) | Checkpoint-inhibitor (ICI) vitiligo multi-tissue TCRβ-seq | `10` matched patients (`VIT-1`–`VIT-10`), `42` samples (`10` vitiligo skin, `10` matched PBMCs, `17` primary melanomas, `5` metastases) | Inferential paired within-patient repertoire tests (`n = 10` matched patients) |
| **B** | `GSE295344` (`PMID 40909278`) | Primary human neutrophils ± IFN-γ (`10 ng/mL`; halo nevi / leukoderma) | `6` primary blood neutrophil samples (`3` Control vs `3` IFN-γ; DESeq2 table) | Inferential module & locked gene-level DESeq2 tests (`n = 3 vs 3`) |
| **C** | `GSE188603` | Human vitiligo melanocyte cell line (`PIG3V`) ± hydroxychloroquine (`1 µg/mL`, 24 h) | `4` RNA-seq FPKM samples (`2` HCQ vs `2` Untreated) | Module-level directional tests across panel genes; explicit `n = 2/arm` power disclosure |
| **D** | `GSE168325` | Human vitiligo skin Affymetrix PrimeView (`GPL15207`) | `2` microarrays (`1` Lesional `GSM5136289` vs `1` Non-Lesional `GSM5136288`) | Strictly `n = 1` directional corroboration check (never pooled as an inferential cohort) |

---

## 2. Locked Gene Panels (Unmodified from Prior Seals)

- **`IFN_JAK_MODULE` (16 genes):** `STAT1`, `IRF1`, `CXCL9`, `CXCL10`, `GBP1`, `GBP4`, `GBP5`, `ISG15`, `MX1`, `OAS1`, `IFIT1`, `IFIT3`, `B2M`, `HLA-A`, `HLA-B`, `TAP1`.
- **`MCSC_CORE` (12 genes; sealed `PREREG-MCSC-2026-V1`):** `DCT`, `PAX3`, `MITF`, `KIT`, `SOX10`, `KCTD10`, `CTNNB1`, `EDNRB`, `SNAI2`, `LGR5`, `RHOA`, `SOX9`.
- **`MEL_DIFF` (4 genes):** `TYR`, `TYRP1`, `PMEL`, `MLANA` (plus 5-gene mature control adding `DCT` for Arm D).
- **`TRM_CORE` (11 genes; sealed `2c102804`):** `CD8A`, `CD8B`, `ITGAE`, `CD69`, `CXCR6`, `IL2RB`, `IL15RA`, `GZMB`, `PRF1`, `CXCL9`, `CXCL10`.
- **`TRM_CIRC` (3 genes):** `CCR7`, `SELL`, `S1PR1`; **`TRM_HK` (3 genes):** `ACTB`, `GAPDH`, `RPLP0`.
- **HCQ Autophagy / ER-Stress Target-Engagement Panel (6 genes; Arm C):** `SQSTM1`, `MAP1LC3B`, `DDIT3`, `HSPA5`, `ATF4`, `LAMP1`.
- **Mechanism Cross-Talk Target Panel (Arms B & C):** `CD274`, `IL15`, `IL15RA`, `IL7R`, `IL1B`, `NLRP1`, `NLRP3`, `PDE4B`, `LAMC2`, `ITGA6`, `S1PR1`.

---

## 3. Pre-Registered Hypotheses, Parsers & Mechanical Decision Rules

### Arm A — `GSE229557` (Human ICI-Vitiligo Multi-Tissue TCRβ Repertoire, `n = 10` Patients)

- **Input files:** `GSE229557_VIT-{1..10}_Combined_Rearrangements.csv.gz` (semicolon-delimited; trailing empty columns ignored; decimal commas normalized to decimal points; blank cells = `0.0`).
- **Column mapping:** Strip whitespace from header names; identify `Vitiligo` column (`lower == 'vitiligo'`), `PBMCs` column (`lower == 'pbmcs'`), and tumor columns (header contains `'melanoma'`, `'metastasis'`, or `'omentum'`, separating primary melanoma vs metastasis). For patients with multiple tumor biopsies, define per-rearrangement `tumor_mean_freq` (mean across all tumor columns for that patient) and `primary_mean_freq` (mean across primary melanoma columns only).
- **Export-completeness audit (mandatory):** Record per patient `n_rows`, `min_present_in`, `sum_freq_vitiligo`, `sum_freq_pbmc`, and `sum_freq_tumor_mean`. If `min_present_in >= 2` in any patient, explicitly set `combined_export_shared_only = true` so absent-from-table private clones are never miscounted as zero.
- **Hypothesis A1 (Vitiligo Skin Clonal Enrichment Over Matched Peripheral Blood):**
  - For each patient, rank rearrangements with `Vitiligo > 0` by descending `Vitiligo` productive frequency and take the top `K = min(20, n_vitiligo_clones)` vitiligo clonotypes.
  - Compute `top20_vit_sum = sum(Vitiligo freq)` vs `top20_pbmc_sum = sum(PBMCs freq)` for those exact same clonotypes, ratio `enrichment_top20 = top20_vit_sum / max(top20_pbmc_sum, 1e-6)`, `frac_vit_gt_pbmc = count(Vitiligo > PBMCs) / count(Vitiligo > 0)`, and `frac_top20_absent_in_pbmc = count(PBMCs == 0 in top20) / K`.
  - **Pass gate A1:** Paired one-sided Wilcoxon signed-rank test (`top20_vit_sum > top20_pbmc_sum`) $p < 0.01$ AND `>= 8/10` patients have `top20_vit_sum > top20_pbmc_sum` AND median `enrichment_top20 >= 5.0`.
  - **Verdict A1:** `TCR_SKIN_COMPARTMENTALIZATION_CONFIRMED` if A1 passes, else `TCR_SKIN_BLOOD_EQUIVALENT`.
- **Hypothesis A2 (Vitiligo–Tumor vs Vitiligo–Blood Clonal Similarity):**
  - Compute patient-level Morisita–Horn similarity index on productive frequency vectors:
    $$MH(p, q) = \frac{2 \sum_i p_i q_i}{\left(\frac{\sum_i p_i^2}{(\sum_i p_i)^2} + \frac{\sum_i q_i^2}{(\sum_i q_i)^2}\right) (\sum_i p_i)(\sum_i q_i)}$$
    comparing `MH(Vitiligo, Tumor_mean)` (and primary-only `MH(Vitiligo, Primary_mean)`) against `MH(Vitiligo, PBMCs)` across all `10` matched patients.
  - **Pass gate A2:** Paired one-sided Wilcoxon signed-rank test (`MH(Vitiligo, Tumor_mean) > MH(Vitiligo, PBMCs)`) $p < 0.05$ (also reporting two-sided $p$ and exact patient count favoring tumor vs blood).
  - **Verdict A2:** `TCR_VITILIGO_TUMOR_CONVERGENCE` if A2 passes; `TCR_VITILIGO_BLOOD_CONVERGENCE` if `MH(Vitiligo, PBMCs) > MH(Vitiligo, Tumor_mean)` with two-sided $p < 0.05$; else `TCR_COMPARTMENT_SIMILARITY_EQUIVALENT`.
- **Hypothesis A3 (Private vs Public Autoantigenic Repertoire):**
  - Pool exact truncated rearrangement strings with `Vitiligo > 0` across all `10` patients. Compute `n_unique_vitiligo_clones`, `n_public_clones` (present in `>= 2` patients' vitiligo skin), `public_clone_fraction = n_public_clones / n_unique_vitiligo_clones`, and cross-patient pairwise `MH(Vitiligo_i, Vitiligo_j)` across all $\binom{10}{2} = 45$ patient pairs.
  - **Verdict A3:** `TCR_REPERTOIRE_PREDOMINANTLY_PRIVATE` if `public_clone_fraction < 0.05`, else `TCR_PUBLIC_CLONOTYPES_DETECTED`.

### Arm B — `GSE295344` (Primary Human Neutrophils ± IFN-γ, `n = 3 vs 3`)

- **Input file:** `GSE295344_C1_3_vs_I1_3.DESeq.xlsx` (sheet 1; `Name` = HGNC gene symbol, `log2FoldChange` = `I1_3 / C1_3`, `pval`, `padj`, `baseMean`, `baseMean_C1_3`, `baseMean_I1_3`). For duplicate gene symbols, retain the entry with maximum `baseMean`.
- **Hypothesis B1 (Canonical IFN-γ/JAK + PD-L1 Positive Control):**
  - `IFN_JAK_MODULE` mean `log2FoldChange >= +2.0`, `>= 10/16` genes with `log2FoldChange > +1.0` and `padj < 0.05`, AND `CD274` `log2FoldChange >= +1.5` and `padj < 0.05`.
  - **Verdict B1:** `NEUTROPHIL_IFN_PDL1_CONFIRMED` if B1 passes, else `NEUTROPHIL_IFN_CONTROL_FAILED`.
- **Hypothesis B2 (Innate Myeloid Cross-Talk to Locked Vitiligo Mechanisms & `S1PR1` Negative Control):**
  - Individual gene directional gates (`padj < 0.05` and `log2FoldChange >= +1.0`): `IL15`, `IL15RA`, `IL7R`, `IL1B`, `NLRP1`, `NLRP3`, `PDE4B`, `LAMC2`, `ITGA6`.
  - **`S1PR1` negative-control gate (`B2_s1pr1_neg_pass`):** `S1PR1` is absent, has `baseMean_I1_3 < 50`, OR has `log2FoldChange < +1.0` (not induced by IFN-γ in primary human neutrophils).

### Arm C — `GSE188603` (`PIG3V` Vitiligo Melanocytes ± HCQ `1 µg/mL`, `n = 2 vs 2`)

- **Input file:** `GSE188603_genes_fpkm_expression.txt.gz` (whitespace-delimited: `gene_id`, `gene_name`, `HCQ1`, `HCQ2`, `NG1`, `NG2`). For duplicate `gene_name` entries, sum FPKM across isoforms/transcripts.
- **Per-gene effect size:** `log2fc_hcq_vs_ng = log2((mean(HCQ1, HCQ2) + 1.0) / (mean(NG1, NG2) + 1.0))` (plus individual replicate means).
- **Hypothesis C1 (HCQ Target-Engagement Control):** 6-gene autophagy/ER-stress panel (`SQSTM1`, `MAP1LC3B`, `DDIT3`, `HSPA5`, `ATF4`, `LAMP1`): `mean_log2fc >= +0.30` and `>= 4/6` genes positive -> `hcq_engagement_detected = true`, else `false` (`HCQ_LOW_DOSE_WEAK_ENGAGEMENT`).
- **Hypothesis C2 (Locked Melanocyte & Barrier Module Shifts):** Compute module-level mean `log2fc` and one-sample two-sided Wilcoxon signed-rank $p$ across panel genes for `MEL_DIFF` (`n = 4`), `MCSC_CORE` (`n = 12`), and `IFN_JAK_MODULE` (`n = 16`), plus exploratory point estimates for `PDE4B`, `ITGA6`, `LAMC2`, `IL15RA`, `IL1B`, and `S1PR1`.
  - **Pass/Shift rule:** `|mean_log2fc| >= 0.50` AND one-sample Wilcoxon $p < 0.05$ on `MCSC_CORE` or `IFN_JAK_MODULE`.
  - **Verdict C:** `HCQ_MODULATES_MELANOCYTE_AXIS` if C2 triggers, else `HCQ_BASAL_PIG3V_NEUTRAL_OR_UNDERPOWERED`.

### Arm D — `GSE168325` (`n = 1` Paired Vitiligo Skin Array, Affymetrix PrimeView `GPL15207`)

- **Input files:** `GSE168325_series_matrix.txt.gz` (`GSM5136288` = Non-lesional Control, `GSM5136289` = Lesional Test) + NCBI `GPL15207` platform annotation table (`ID` -> primary HGNC symbol before ` /// `). Collapse multiple probes per gene by arithmetic mean.
- **Scale detection:** If median positive matrix value `> 30.0`, classify as `linear` and transform via `log2(max(x, 0.0) + 1.0)`; otherwise classify as `already_log2` and use values directly on log2 scale (`delta = LS - NL`).
- **Hypothesis D1 (Positive Control — Mature Melanocyte Loss):** `>= 4/5` of `TYR`, `TYRP1`, `DCT`, `PMEL`, `MLANA` have `LS < NL` AND mean `LS - NL <= -0.50`.
- **Hypothesis D2 (Directional Corroboration of 12-Gene $S_{\text{McSC}}$):** `delta_s_mcsc (LS - NL) < 0` AND `>= 8/12` `MCSC_CORE` genes have `LS < NL` (strictly `n = 1` directional corroboration; never added to inferential meta-analysis).
- **Hypothesis D3 (Whole-Skin `S_TRM` & `S1PR1` Diagnostic):** Compute `S_TRM`, `log_trm`, `log_circ`, and `S1PR1` on linear-restored scale (`2^x - 1` if `already_log2`, else raw linear) using exact sealed `compute_trm_score` and `compute_follicular_score` formulas.
- **Verdict D:** `GSE168325_N1_MCSC_DIRECTIONAL_CONFIRMED` if D1 and D2 both pass, else `GSE168325_N1_DISCORDANT_OR_INCONCLUSIVE`.

---

## 4. Reporting Commitment

All passing, null, and underpowered results across Arms A–D will be committed verbatim to `docs/durability/data/multi-context-human-validation.json` (strict RFC 8259 JSON, `allow_nan=False`) and `docs/durability/multi-context-human-result.md` without modifying any text above `## Amendments`.

## Amendments

None yet.
