# Pre-Registered Result: Multi-Cohort Out-of-Sample Replication of Peripheral Blood Immune & Activity Signatures in Non-Segmental Vitiligo (`GSE186928`, `GSE205751`, `GSE282793`)

- **Pre-registration:** [`docs/spread/blood-biomarker-preregistration.md`](blood-biomarker-preregistration.md) (`PREREG-BLOOD-ACTIVITY-2026-V1`)
- **Pre-registration SHA-256 seal:** `f43ce8289f3853aa490ffef724b6c22d3eed4963f82f5069eebe17090ea99a50` ([`forecasts/blood-biomarker-preregistration.sha256`](../../forecasts/blood-biomarker-preregistration.sha256))
- **Date executed:** `2026-12-06`
- **Reproducible runner:** `.venv/bin/python scripts/spread/validate_blood_biomarkers.py` ([`src/vitiligo/models/blood_activity.py`](../../src/vitiligo/models/blood_activity.py))
- **Machine-readable output:** [`docs/spread/data/blood-biomarker-validation.json`](data/blood-biomarker-validation.json)

---

## Executive Verdicts (Mechanical, Unmodified Pre-Registered Rules)

| Gate | Pre-Registered Test | Observed Result | Mechanical Verdict |
|---|---|---|---|
| **B1** | Replicated peripheral `IFN_JAK_MODULE` elevation (`NSV > HC`, `2/2` cohorts positive + Stouffer $p < 0.05$) | `GSE186928` med diff `+0.0039` (`3/5` pairs, $p = 0.6875$); `GSE205751` $g = -0.76$, AUROC `0.222` ($p = 0.9000$); Stouffer $Z = -1.25, p = 0.8947$ | **FAIL -> `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`** |
| **B2** | Replicated peripheral `TREG_IDENTITY_GENES` depletion (`NSV < HC`, `2/2` cohorts negative + Stouffer $p < 0.05$) | `GSE186928` med diff `-0.0163` (`4/5` pairs, $p = 0.1563$); `GSE205751` $g = +0.92$, AUROC `0.111` ($p = 0.9500$); Stouffer $Z = -0.45, p = 0.6733$ | **FAIL -> `BLOOD_TREG_DEPLETION_NOT_REPLICATED`** |
| **B3a** | Independent single-cell PBMC `CD4+` depletion (`GSE282793` 11 NSV Multiome vs `GSE231794` 5 PV / 3 HC 3' scRNA-seq) | `GSE282793` NSV `CD4+` med `0.4242` vs `GSE231794` PV `0.2857` / HC `0.3450` (MW $p = 0.7720$, `closer_to_pv = False`); secondary `Treg` share `0.00573` vs PV `0.00558` / HC `0.01133` ($p = 0.0192$) | **FAIL -> `SC_CD4_DEPLETION_INCONSISTENT_OR_BATCH_CONFOUNDED`** |
| **Secondary** | Peripheral `TRM_CORE_GENES` cytotoxic comparator (`NSV > HC`) | `GSE186928` med diff `-0.0116` (`1/5`, $p = 0.8438$); `GSE205751` $g = -0.60$, AUROC `0.333` ($p = 0.8000$); Stouffer $Z = -1.31, p = 0.9048$ | **NULL / NEGATIVE** |

**Bottom line:** Across **three previously untouched peripheral blood cohorts** (`16` bulk PBMC / purified T-cell profiles + `48,173` QC single-cell PBMC nuclei across `11` NSV donors) benchmarked against `GSE231794` (`134,864` QC PBMCs across `8` donors), **neither bulk peripheral `IFN_JAK` elevation nor bulk peripheral `Treg` transcriptional depletion replicates out of sample**, and cross-study single-cell `CD4+` proportions are inverted by **10x Multiome nuclear vs 10x 3' whole-cell chemistry batch effects**. Combined with earlier null bulk whole-blood differential expression in `GSE80009` and `GSE90880` (`0` FDR-significant genes), **4/4 independent bulk peripheral blood cohorts** confirm that bulk blood transcriptomics must remain **strictly exploratory** in Outcome 1 ([`docs/spread/arrest-definition-draft.md`](arrest-definition-draft.md)) rather than gating clinical trial entry or arrest endpoints.

---

## 1. Cohort Summary & Pre-Registered Scale Detection

All modules (`IFN_JAK_MODULE` 16/16 genes, `TREG_IDENTITY_GENES` 12/12 genes, `TRM_CORE_GENES` 11/11 genes, and `HOUSEKEEPING_GENES` `ACTB, GAPDH, RPLP0`) were detected at 100% gene completeness across both bulk cohorts.

| Cohort | Platform & Tissue | Sample Design | Scale Mode Applied (Automatic Rule) | Notes |
|---|---|---|---|---|
| `GSE186928` | Bulk PBMC RNA-seq (FPKM) | 5 age/sex-matched NSV (`VP`) vs HC (`NP`) pairs (`10` donors) | `linear_log2_ratio` | Paired exact Wilcoxon signed-rank test |
| `GSE205751` | Agilent purified peripheral T-cell microarray (`Normalized Intensity`) | 3 NSV (`Vitiligo_4, 6, 7`) vs 3 HC (`control_2, 3, 4`) | `linear_log2_ratio` (median positive tracked intensity `> 30`) | Agilent `Normalized Intensity` is quantile-normalized linear fluorescence, not log2; the pre-registered automatic threshold (`> 30`) prevented mis-applying log2 subtraction |
| `GSE282793` | 10x Multiome GEX (isolated PBMC nuclei, ATAC peaks stripped) | 11 independent NSV donors (`VIT001`–`VIT030`) | `linear_log2_ratio` on CP10K pseudobulks | `48,173` QC nuclei ($\ge 200$ UMI, $\ge 100$ GEX genes) |
| `GSE231794` (ref) | 10x 3' scRNA-seq (whole PBMCs) | 5 progressive NSV (`PV1–PV5`) + 3 HC (`HC1–HC3`) | `linear_log2_ratio` on CP10K pseudobulks | `134,864` QC whole cells re-processed under identical QC & `_compute_pbmc_lineage_masks` |

---

## 2. Bulk Peripheral Blood & Purified T-Cell Results (B1, B2, Secondary)

### 2.1 Paired PBMC RNA-seq (`GSE186928`, 5 Matched Pairs)

| Pair | NSV (`VP`) | HC (`NP`) | `S_IFN_JAK` (`VP` vs `NP`, $\Delta$) | `S_TREG` (`VP` vs `NP`, $\Delta$) | `S_CD8_CYTO` (`VP` vs `NP`, $\Delta$) |
|---|---|---|---|---|---|
| `pair_1` | `VP5` | `NP7` | `0.6943` vs `0.6569` (`+0.0374`) | `0.5605` vs `0.5427` (`+0.0178`) | `0.6430` vs `0.6177` (`+0.0252`) |
| `pair_2` | `VP7` | `NP6` | `0.7088` vs `0.6815` (`+0.0273`) | `0.5641` vs `0.5862` (`-0.0221`) | `0.6348` vs `0.6467` (`-0.0118`) |
| `pair_3` | `VP8` | `NP5` | `0.6587` vs `0.7015` (`-0.0428`) | `0.5628` vs `0.5871` (`-0.0244`) | `0.6341` vs `0.6457` (`-0.0116`) |
| `pair_4` | `VP9` | `NP8` | `0.6632` vs `0.7075` (`-0.0443`) | `0.5631` vs `0.5656` (`-0.0026`) | `0.6173` vs `0.6572` (`-0.0399`) |
| `pair_5` | `VP11` | `NP2` | `0.6915` vs `0.6876` (`+0.0039`) | `0.5702` vs `0.5865` (`-0.0163`) | `0.6371` vs `0.6394` (`-0.0023`) |
| **Summary** | **Median `VP`** | **Median `NP`** | `0.6915` vs `0.6876` (med $\Delta = +0.0039$, `3/5` $>0$, $p = 0.6875$) | `0.5631` vs `0.5862` (med $\Delta = -0.0163$, `4/5` $<0$, $p = 0.1563$) | `0.6348` vs `0.6457` (med $\Delta = -0.0116$, `1/5` $>0$, $p = 0.8438$) |

### 2.2 Purified Peripheral T Cells (`GSE205751`, 3 NSV vs 3 HC)

| Sample | Group | `S_IFN_JAK` | `S_TREG` | `S_CD8_CYTO` |
|---|---|---|---|---|
| `Vitiligo_4` | `NSV` | `0.6609` | `0.5574` | `0.6169` |
| `Vitiligo_6` | `NSV` | `0.6485` | `0.5321` | `0.6063` |
| `Vitiligo_7` | `NSV` | `0.6620` | `0.5340` | `0.6567` |
| `control_2` | `HC` | `0.6492` | `0.5306` | `0.6271` |
| `control_3` | `HC` | `0.6814` | `0.5333` | `0.6550` |
| `control_4` | `HC` | `0.6808` | `0.5228` | `0.6460` |
| **NSV vs HC** | **Effect & Exact MW** | Med `0.6609` vs `0.6808` ($g = -0.76$, AUROC `0.222`, $p = 0.9000$) | Med `0.5340` vs `0.5306` ($g = +0.92$, AUROC `0.111`, $p = 0.9500$) | Med `0.6169` vs `0.6460` ($g = -0.60$, AUROC `0.333`, $p = 0.8000$) |

**Key contrast between skin and blood:** While the exact same locked interferon/cytotoxic and melanocyte-stem-cell transcriptional biology separates lesional vitiligo **skin** cleanly across **5/5 independent skin cohorts** (`GSE75819`, `GSE65127`, `GSE53146`, `GSE203262`, and `GSE298871`; see [`docs/durability/trm-singlecell-deconvolution-result.md`](../durability/trm-singlecell-deconvolution-result.md)), bulk **peripheral blood** and even purified circulating pan-T cells dilute melanocyte-antigen-specific effector clones into the vast polyclonal circulating repertoire, erasing bulk `IFN_JAK` and `TRM_CORE` case-control separation (`Stouffer Z = -1.25` and `-1.31`).

---

## 3. Single-Cell PBMC Replication & Multiome Assay Physics (B3a & B3b)

### 3.1 Cross-Study 6-Lineage Comparison (`GSE282793` vs `GSE231794`)

| Lineage Share (of 6-Lineage PBMCs) | `GSE282793` NSV (`n = 11` Multiome nuclei) | `GSE231794` PV (`n = 5` 3' cells) | `GSE231794` HC (`n = 3` 3' cells) | Exact 1-Sided MW (`GSE282793 < HC`) | Closer to PV than HC? |
|---|---|---|---|---|---|
| **`CD4+` (Primary B3a Gate)** | Med **`0.4242`** (mean `0.4100`, SD `0.0871`, range `0.2756–0.5077`) | Med `0.2857` | Med `0.3450` | $U = 21.0, p = 0.7720$ | **No** (FAIL) |
| **`Treg` (`FOXP3+`, Secondary)** | Med **`0.00573`** (mean `0.00593`, SD `0.00257`, range `0.00259–0.01040`) | Med `0.00558` | Med `0.01133` | $U = 3.0, p = 0.0192$ | **Yes** (secondary; chemistry caveat applies) |
| **`CD8+` (Secondary)** | Med **`0.1777`** (mean `0.1941`, SD `0.0934`, range `0.0991–0.3187`) | Med `0.1578` | Med `0.2228` | $U = 13.0, p = 0.7225$ | **Yes** (non-significant) |

### 3.2 Diagnostic Evidence of Nuclear (`Multiome`) vs Whole-Cell (`3' scRNA-seq`) Chemistry Confounding

Comparing donor-level pseudobulk scores across the two single-cell cohorts exposes a textbook **nuclear vs cytoplasmic transcript bias**:
- **Housekeeping-normalized scores shift upward by ~`1.5x–2.0x` across every `GSE282793` donor:** Whole-PBMC `S_IFN_JAK` spans `0.549–0.639` in `GSE282793` nuclei vs `0.386–0.479` in `GSE231794` whole cells, and `S_TREG` spans `0.114–0.144` vs `0.055–0.074`. Because `ACTB`, `GAPDH`, and `RPLP0` are predominantly mature cytoplasmic/ribosomal mRNAs, nuclei isolation depletes the housekeeping denominator relative to nuclear-retained transcripts (`STAT1`, `IRF1`, `CD4`, `FOXP3`).
- **Lineage capture shifts in tandem:** Cytoplasmic cytotoxic/NK transcripts (`NKG7`, `KLRD1`) drop (`NK` median ~`10.3%` in `GSE282793` vs `13.5%–33.5%` in `GSE231794`), inflating the relative `CD4+` share (`0.424` vs `0.345`) even before any disease biology acts.
- **Secondary `Treg` observation:** Notably, despite higher `CD4+` nuclear capture in `GSE282793`, the `FOXP3+` `Treg` fraction remains depressed (`median 0.00573`, matching `GSE231794` PV `0.00558` and ~`50%` below `GSE231794` HC `0.01133`, $p = 0.0192$). Because `GSE282793` lacks within-study healthy control nuclei, we do **not** claim this as a confirmed replication; confirming true peripheral `Treg` depletion requires matched case-control single-cell or flow-cytometry cohorts on a single assay chemistry.

### 3.3 Per-Donor Heterogeneity Across `GSE282793` (B3b)

| Donor (`GSE282793`) | QC Nuclei | 6-Lin Classified | `CD4+` Share | `CD8+` Share | `Treg` Share | `NK` Share | `Mono/DC` Share | `B` Share | `CD8+` `S_IFN_JAK` | `CD8+` `S_CD8_CYTO` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `GSM8650682_VIT001` | 4,899 | 4,042 | 0.4193 | 0.1037 | 0.00594 | 0.0406 | 0.3474 | 0.0831 | 0.6864 | 0.3607 |
| `GSM8650683_VIT010` | 4,617 | 3,502 | 0.5077 | 0.3144 | 0.00742 | 0.0543 | 0.0483 | 0.0680 | 0.5527 | 0.3540 |
| `GSM8650684_VIT011` | 915 | 698 | 0.5043 | 0.3166 | 0.00573 | 0.0501 | 0.0645 | 0.0587 | 0.6752 | 0.4203 |
| `GSM8650685_VIT012` | 6,404 | 4,401 | 0.4733 | 0.0991 | 0.00341 | 0.1893 | 0.1556 | 0.0793 | 0.5971 | 0.3823 |
| `GSM8650686_VIT017` | 3,999 | 3,060 | 0.3761 | 0.1036 | 0.01013 | 0.1386 | 0.2817 | 0.0899 | 0.5515 | 0.3348 |
| `GSM8650687_VIT018` | 2,996 | 2,275 | 0.4242 | 0.3187 | 0.00396 | 0.0426 | 0.1846 | 0.0259 | 0.6165 | 0.3622 |
| `GSM8650688_VIT022` | 4,295 | 2,982 | 0.4406 | 0.1227 | 0.01040 | 0.0882 | 0.2713 | 0.0667 | 0.5660 | 0.3798 |
| `GSM8650689_VIT027` | 3,882 | 3,351 | 0.3020 | 0.1215 | 0.00477 | 0.1540 | 0.3903 | 0.0275 | 0.5741 | 0.4041 |
| `GSM8650690_VIT028` | 5,164 | 4,051 | 0.4954 | 0.1777 | 0.00667 | 0.1027 | 0.1390 | 0.0785 | 0.5858 | 0.3859 |
| `GSM8650691_VIT029` | 6,124 | 5,019 | 0.2756 | 0.2726 | 0.00259 | 0.1215 | 0.2887 | 0.0391 | 0.5786 | 0.4431 |
| `GSM8650692_VIT030` | 4,878 | 4,317 | 0.2916 | 0.1849 | 0.00417 | 0.1207 | 0.3875 | 0.0111 | 0.5629 | 0.3814 |
| **Summary (11 NSV)** | **48,173** | **37,698** | **Med `0.424`** | **Med `0.178`** | **Med `0.0057`** | **Med `0.103`** | **Med `0.271`** | **Med `0.067`** | **Mean `0.595`, CV `7.8%`** | **Mean `0.383`, CV `8.1%`** |

Within `GSE282793`, cell-intrinsic `CD8+` `S_IFN_JAK` (`CV = 7.81%`, range `0.551–0.686`) and `CD8+` `S_CD8_CYTO` (`CV = 8.09%`, range `0.335–0.443`) show modest dispersion, whereas PBMC lineage composition varies **3-to-8-fold** across individual NSV patients (`CD8+` `9.9%–31.9%`, `Treg` `0.26%–1.04%`, `Mono/DC` `4.8%–39.0%`).

---

## 4. Translational & Trial-Design Implications

1. **Outcome 1 Arrest Definition ([`docs/spread/arrest-definition-draft.md`](arrest-definition-draft.md)):** Validated directly. Clinical photography + objective activity scores (`VIDA >= +2` + `VSAS >= 2`) must remain the sole regulatory entry gate and primary endpoint for disease arrest; bulk blood transcriptomics (`0/4` replicating cohorts across `GSE80009`, `GSE90880`, `GSE186928`, and `GSE205751`) should stay strictly exploratory.
2. **Peripheral `Treg` Modulation & `NCT06113328` (MK-6194):** Bulk peripheral `Treg` transcriptional depletion failed to replicate (`B2` Stouffer $Z = -0.45, p = 0.6733$), echoing our clinical trial safety/efficacy audit ([`docs/safety-access/README.md`](../safety-access/README.md)) showing that the Phase 2 systemic IL-2 mutein `Treg` expander **MK-6194 (`NCT06113328`)** was terminated after failing Week-24 F-VASI (`-4.55%` / `-12.13%` vs `-4.01%` placebo) with `6/112` SAEs. Local skin-resident memory (`TRM`) and epidermal melanocyte stem-cell (`McSC`) readouts remain far more informative than bulk circulating transcriptomics.
3. **Cross-Assay Guardrail for Single-Cell Atlases:** Even identical raw-UMI lineage classifiers and housekeeping normalizers cannot safely compare 10x Multiome nuclei directly against 10x 3' whole-cell PBMCs without matched within-study controls.
