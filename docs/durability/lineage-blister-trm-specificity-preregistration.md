# Pre-Registration: Lineage Specificity of `S_McSC`, Human Suction-Blister Proteomics, and Endothelium-Free Double Dissociation of Sealed `S_TRM`

**Pre-registration ID:** `PREREG-LINEAGE-BLISTER-TRM-SPECIFICITY-2026-V1`  
**Sealed:** Pending SHA-256 lock in `forecasts/lineage-blister-trm-specificity-preregistration.sha256` (20th repository seal)  
**Blinding statement:** Written and cryptographically sealed prior to downloading or inspecting any expression matrix, count table, or Olink NPX protein file from `GSE45223`, `GSE182301`, or `GSE169237`. Only public NCBI GEO brief metadata headers (`!Series_` and `!Sample_characteristics_ch1`) were read to verify species, platforms, sample counts, and group labels.

---

## 1. Scientific Rationale

Across Seals #12, #14, #16, #17, #18, and #19, we established two complementary translational discoveries:
1. Locked 12-gene follicular reservoir score `S_McSC` (`DCT, PAX3, MITF, KIT, SOX10, KCTD10, CTNNB1, EDNRB, SNAI2, LGR5, RHOA, SOX9`) replicates across 6 independent human skin cohorts (bulk 1 mm punches, scRNA-seq, and 8 µm Visium HD spatial) and surges at the day-11 melanocyte progenitor stage in `GSE45226` (`+1.59 log2`, `12/12`, $p = 0.000244$), whereas `MEL_DIFF` (`TYR, TYRP1, PMEL, MLANA`) surges upon terminal maturation (`+2.15 log2`, `AUROC = 1.000`). A remaining specificity question is whether `MCSC_CORE` distinguishes **human neural-crest / melanoblast commitment (`BE`/`NC`)** from **CNS neuroectoderm differentiation (`DSi`)** in the sister timecourse `GSE45223` (rather than reflecting generic embryonic differentiation).
2. Unmodified sealed 17-gene `S_TRM` (`2c102804`) fails in full-thickness bulk skin (`GSE311770`, `GSE298871`, `GSE326094`) specifically because dermal vascular endothelial cells supply `90.7%` of whole-skin `S1PR1` UMIs (`19.4x` vascular/epidermal enrichment at `115 µm` depth), confounding the circulating subtraction term (`CCR7, SELL, S1PR1`). Simultaneously, bulk peripheral blood transcriptomics fails (`0/4` cohorts) and `91.5%` of vitiligo skin TCRβ clones are absent in blood (`GSE229557`). Two decisive orthogonal tests close both halves of this compartment model:
   - **Protein-level suction-blister validation (`GSE182301`):** Do human suction-blister interstitial fluid samples (UMass Richmond Olink Target 96 Inflammation proteomics across interface dermatitides + intra-patient vitiligo) confirm robust **protein-level** `Lesional > Non-Lesional` and `Lesional > Healthy` enrichment of the IFN-$\gamma$/CXCL9/CXCL10/CXCL11 axis?
   - **Endothelium-free double dissociation of sealed `S_TRM` (`GSE169237`):** In FACS-sorted melanocyte-reactive `Pmel` CD8+ T cells across 8 compartments (`Skin`, `Mem_LN`, `Spleen`, `Naive`, `Lung`, `Liver`, `TIL`, `TDLN_D12`; **zero vascular endothelial cells**), does unmodified sealed 17-gene `S_TRM` (`2c102804`, via exact 1-to-1 mouse orthologs) cleanly separate cutaneous vitiligo `Pmel` $T_{\text{RM}}$ from lymphoid/circulating (`Mem_LN + Spleen + Naive`) and visceral (`Lung + Liver`) `Pmel` T cells with T-cell-intrinsic `S1pr1/Ccr7/Sell` moving *down* in skin as originally designed?

---

## 2. Locked Cohorts, Group Assignments & Preprocessing Rules

### Arm L — Human Ectodermal Lineage Timecourse (`GSE45223`, `GPL10904`, `n = 36`)
- **Source:** Series matrix `GSE45223_series_matrix.txt.gz` (Illumina HumanHT-12 v4, mapped via official `GPL10904` annotation, collapsing duplicate probes per gene symbol by median across probes, identical to Seal #19).
- **Scale detection:** If median positive value across the matrix is `< 30.0`, treat as already `log2`; otherwise apply `log2(max(x, 0) + 1)`.
- **Groups (3 biological replicates `SD26, SD27, SD28` per condition/day):**
  - Baseline `ESC_d0` (`d0`, `n = 3`), `ESC_d1` (`d1`, `n = 3`)
  - CNS Neuroectoderm `DSi` (`d3, d6, d8, d11`, `n = 3` each; late `DSi_d8_d11`, `n = 6`; `DSi_d11`, `n = 3`)
  - Neural Crest `NC` (`d3, d6, d8, d11`, `n = 3` each; late `NC_d8_d11`, `n = 6`; `NC_d11`, `n = 3`)
  - Melanocyte / Melanoblast `BE` (`d8, d11`, `n = 3` each; `BE_d8_d11`, `n = 6`; `BE_d11`, `n = 3`)
- **Locked gene modules (zero changes from Seal #19):**
  - `MCSC_CORE` (12): `DCT, PAX3, MITF, KIT, SOX10, KCTD10, CTNNB1, EDNRB, SNAI2, LGR5, RHOA, SOX9`
  - `MCSC_EARLY_6` (6): `PAX3, SOX9, SOX10, KIT, SNAI2, EDNRB`
  - `MEL_DIFF` (4): `TYR, TYRP1, PMEL, MLANA`
  - Negative control: `S1PR1` (plus descriptive tracking of `PDE4B`, `ITGA6`)

### Arm P — Human Suction-Blister Interstitial Fluid Proteomics (`GSE182301`, `GPL30526`, `n = 38`)
- **Source:** Supplementary Olink NPX matrix `GSE182301_20201382_Richmond_Ct_Blister_Fluid.csv.gz` (or series matrix fallback if supplementary format requires sample-ID join; values are Olink `NPX` on `log2` protein scale).
- **Exclusions locked before inspection:**
  - Exclude Olink technical control rows (`CONTROL_SAMPLE_US_CS_AS_2 1`, `CONTROL_SAMPLE_US_CS_AS_2 2`, `n = 2`).
  - Exclude explicitly flagged hemorrhagic non-lesional sample (`CL143 NL Hem BF`, `GSM5526380`) from primary paired analyses (reported descriptively as sensitivity check).
  - Collapse multiple technical/anatomical replicates within the same patient-visit-location (e.g. `CL067 L1/L2`, `CL179 L BF_1/BF_2` & `NL BF_1/BF_2`, `DM178` two dates `101719` & `031020` treated as distinct paired visits if both L and NL exist on the same date, otherwise collapsed by patient-location) by arithmetic mean of `NPX` so each matched patient-visit contributes exactly one `(Lesional, NonLesional)` pair.
- **Locked primary protein panel (`IFN_BLISTER_CORE`):** `CXCL9`, `CXCL10`, `CXCL11`, `IFNG` (matching Olink Inflammation 96 assay names case-insensitively after stripping hyphens/spaces, e.g. `IFN-gamma` / `IFNG`, `CXCL9`, `CXCL10`, `CXCL11`). Secondary tracked inflammatory/niche proteins: `IL7`, `IL15RA` (if present), `IL18`, `IL6`, `IL8`/`CXCL8`, `CCL19`, `TNF`, `CD8A`, `GZMB`/`PD-L1`/`CD274` (exact intersection with panel reported).
- **Primary paired interface-dermatitis cohort (`CLE + DM`):** All matched `(Lesional, NonLesional)` pairs from `CLE` (`CL190, CL143, CL179, CL067, VB067, VB127`) and `DM` (`DM154, DM178, DM158, DM193, DM145`), plus unpaired comparison of `CLE + DM` Lesional against `Healthy` (`CB035, CB036, CB049`, `n = 3`).
- **Secondary `n = 1` intra-patient human vitiligo audit (`VB127`):** `VB127 VL BF` (`Vitiligo lesional`, `GSM5526403`) vs `VB127 LL BF` (`CLE lesional`, `GSM5526388`) vs `VB127 NL BF` (`nonlesional`, `GSM5526402`) — strictly descriptive (`n = 1`, zero inferential `p`-value claims).

### Arm T — Endothelium-Free FACS-Sorted Melanocyte-Reactive `Pmel` CD8+ T Cells (`GSE169237`, `GPL19057`, `n = 32`)
- **Source:** `GSE169237_Pmel_Bulk_RNA_Seq.txt.gz` (mouse bulk RNA-seq across 8 compartments × `n = 4` biological replicates each: `Skin`, `Mem_LN`, `Spleen`, `Naive`, `Lung`, `Liver`, `TIL`, `TDLN_D12`).
- **Normalization:** If raw counts (integer-like / non-normalized), convert per-sample to CPM (`count / sum * 1e6`) before applying the unmodified sealed `S_TRM` equation (`log2(1 + mean_TRM_CORE) - log2(1 + mean_CIRC)` divided by `max(log2(1 + mean_NORM), 1e-6)`). If already FPKM/TPM/normalized linear expression, apply the sealed `S_TRM` formula directly on linear normalized values; if already `log2`, invert `2**x - 1` or note scale explicitly.
- **Locked exact 1-to-1 mouse ortholog mapping for sealed 17-gene `S_TRM` (`2c102804`):**
  - `TRM_CORE` (11): `Cd8a, Cd8b1, Itgae, Cd69, Cxcr6, Prf1, Gzmb, Ifng, Tnf, Cxcl9, Cxcl10`
  - `CIRC` (3): `Ccr7, Sell, S1pr1`
  - `NORM` (3): `Actb, Gapdh, Rplp0`
  - Secondary durability/escape targets tracked: `Il7r, Il2rb, Il2rg, Il15ra, Pdcd1, Havcr2, Tox, Zfp683, Runx3, Prdm1, Klf2, Tcf7`

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Rules

### Arm L (`GSE45223` — Melanocyte Lineage Specificity)
- **L1 (`MCSC_CORE` Melanocyte > CNS Selectivity):** Compare `BE_d8_d11` (`n = 6`) vs matched `DSi_d8_d11` (`n = 6`) on mean `MCSC_CORE` (`log2`).
  - **PASS (`MCSC_MELANOCYTE_LINEAGE_SPECIFIC`):** `delta(BE - DSi) >= +0.50 log2`, exact one-sided Mann-Whitney $p < 0.01$ (`AUROC >= 0.90`), AND at day 11 mean `BE_d11 > DSi_d11` with `>= 8/12` `MCSC_CORE` genes higher in `BE_d11` than `DSi_d11`.
  - **FAIL (`MCSC_NONSPECIFIC_NEUROECTODERM`):** Otherwise.
- **L2 (`MEL_DIFF` Melanoblast Exclusivity & `BE > NC` Commitment Step):** Compare `BE_d8_d11` (`n = 6`) vs `NC_d8_d11` (`n = 6`) and `DSi_d8_d11` (`n = 6`) on `MEL_DIFF` (`TYR, TYRP1, PMEL, MLANA`).
  - **PASS (`MELDIFF_BE_COMMITMENT_SPECIFIC`):** `delta(BE - DSi) >= +1.00 log2` (one-sided MW $p < 0.01$) AND `delta(BE - NC) >= +0.50 log2` (one-sided MW $p < 0.05$).
  - **FAIL (`MELDIFF_EARLY_OR_SHARED_NC`):** Otherwise.
- **L3 (`S1PR1` Negative Control — 8th Context):** `|delta(BE_d11 - ESC_d0)| < 0.50 log2` AND `|delta(BE_d8_d11 - DSi_d8_d11)| < 0.50 log2`.

### Arm P (`GSE182301` — Human Suction-Blister Protein Validation)
- **P1 (`IFN_BLISTER_CORE` Paired Lesional > Non-Lesional Protein Enrichment):** Compute per-sample mean `NPX` of `IFN_BLISTER_CORE` (`CXCL9, CXCL10, CXCL11, IFNG` present on panel) across all matched `(Lesional, NonLesional)` pairs in `CLE + DM`.
  - **PASS (`BLISTER_IFN_PROTEIN_CONFIRMED`):** Median paired `delta(L - NL) >= +1.00 NPX` (`>= 2x` protein), paired one-sided Wilcoxon $p < 0.01$, AND `>= 75%` of matched pairs have `L > NL`, AND `CLE+DM Lesional > Healthy` (`n = 3`) with one-sided MW $p < 0.05$.
  - **FAIL (`BLISTER_IFN_PROTEIN_NOT_CONFIRMED`):** Otherwise.
- **P2 (`VB127` Intra-Patient Vitiligo vs CLE vs NL Descriptive Check, strictly `n = 1`):** Report exact `NPX` deltas `VB127 VL - NL` and `VB127 LL - NL` across `IFN_BLISTER_CORE` and tracked cytokines; explicitly labeled descriptive `n = 1` (`VB127_N1_VITILIGO_BLISTER_DIRECTIONAL` if mean `IFN_BLISTER_CORE` `VL - NL >= +0.50 NPX`, else `VB127_N1_VITILIGO_BLISTER_FLAT`).

### Arm T (`GSE169237` — Endothelium-Free Double Dissociation of Sealed `S_TRM`)
- **T1 (Unmodified Sealed `S_TRM` Skin vs Lymphoid/Circulating `Pmel` CD8+ T Cells):** Compare `Skin` (`n = 4`) vs pooled lymphoid/circulating `Mem_LN + Spleen + Naive` (`n = 12`) on unmodified sealed `S_TRM` (`2c102804`), `log_trm`, and `log_circ` (`Ccr7, Sell, S1pr1`).
  - **PASS (`ENDOTHELIUM_FREE_STRM_DOUBLE_DISSOCIATION_PROVEN`):**
    1. Sealed `S_TRM`: `Skin > Lymphoid`, `AUROC >= 0.95`, exact one-sided MW $p < 0.005$; AND
    2. `log_trm`: `Skin > Lymphoid`, exact one-sided MW $p < 0.005$; AND
    3. `log_circ` (`Ccr7, Sell, S1pr1`): `Skin < Lymphoid` (opposite to vascular-confounded whole skin!), `AUROC >= 0.95`, exact one-sided MW $p < 0.005$; AND
    4. Individual `S1pr1` expression strictly lower in `Skin` than `Mem_LN + Spleen + Naive` (one-sided MW $p < 0.005$, `log2FC <= -1.0`).
  - **FAIL (`ENDOTHELIUM_FREE_STRM_FAILED`):** Otherwise.
- **T2 (Cutaneous Specificity vs Visceral `Lung + Liver` `Pmel` T Cells):** Compare `Skin` (`n = 4`) vs `Lung + Liver` (`n = 8`) on unmodified sealed `S_TRM`.
  - **PASS (`STRM_SKIN_SPECIFIC_OVER_VISCERAL`):** `Skin > Lung+Liver`, `AUROC >= 0.85`, exact one-sided MW $p < 0.025$.
  - **FAIL (`STRM_SHARED_PAN_TISSUE_TRM`):** Otherwise (indicating sealed `S_TRM` captures shared pan-organ $T_{\text{RM}}$ rather than skin-exclusive markers).

---

## 4. Reporting Commitment

All passing and failing outcomes across Arms L, P, and T — including any unexpected directions or `n = 1` limitations — will be reported in full in `docs/durability/lineage-blister-trm-specificity-result.md` and `docs/durability/data/lineage-blister-trm-specificity-validation.json`, with zero post-hoc editing of any sealed signature (`S_TRM` `2c102804` or `S_McSC`) or text above `## Amendments`.

---

## Amendments

### Amendment 1 (2026-12-06, pre-execution file-format verification)
Inspecting file headers and the first 5 data rows immediately after downloading (before computing any cohort summary or statistical test) identified two exact unit/scale conventions required for faithful execution of the locked protocol:
1. **Arm P (`GSE182301` Olink `Ct` sign convention):** Row 2 of `GSE182301_20201382_Richmond_Ct_Blister_Fluid.csv.gz` declares `"Ct data"` (Fluidigm qPCR cycle threshold across 184 assays spanning Inflammation + Neuro Exploratory, including `CXCL9`, `CXCL10`, `CXCL11`, `IFN-gamma`, `IL15`, `IL-15RA`, `IL7`, `IL-2RB`, `CD8A`, `PD-L1`, `IL8`, `IL18`, `IL6`, `TNF`, `CCL19`) rather than already-negated `NPX`. Per Olink PEA physics (`NPX = -Ct + normalization`), higher protein abundance corresponds to lower `Ct`; accordingly, `log2` relative protein abundance is scored as `-Ct`, so `delta(L - NL) = (-Ct_L) - (-Ct_NL) = Ct_NL - Ct_L`. All pre-registered hypotheses, exclusions, and pass thresholds (`>= +1.00 log2` / `>= 2x`, paired Wilcoxon $p < 0.01$, `>= 75%` pairs, MW vs Healthy $p < 0.05$) are unchanged.
2. **Arm T (`GSE169237` natural-log inversion):** Header rows (`Pbsn`, `H19`, `Scml2`) verify that `GSE169237_Pmel_Bulk_RNA_Seq.txt.gz` is stored as `ln(x + 1)` (e.g., `0.0295588022415444 = ln(1.03)`, `0.0676586484738149 = ln(1.07)`). Exact linear normalized expression is inverted via `x = max(exp(v) - 1.0, 0.0)` before computing unmodified sealed `S_TRM` (`2c102804`), and per-gene differences are reported in standard `log2(1 + x) = v / ln(2)` units.
3. **Arm T (canonical `TRM_CORE_GENES` ortholog alignment to sealed `2c102804`):** To execute unmodified `vitiligo.models.trm_score.compute_trm_score` (`2c102804`), Arm T maps the exact 11 canonical `TRM_CORE_GENES` (`Cd8a->CD8A, Cd8b1->CD8B, Itgae->ITGAE, Cd69->CD69, Cxcr6->CXCR6, Il2rb->IL2RB, Il15ra->IL15RA, Gzmb->GZMB, Prf1->PRF1, Cxcl9->CXCL9, Cxcl10->CXCL10`), 3 `CIRCULATING_EGRESS_GENES` (`Ccr7, Sell, S1pr1`), and 3 `HOUSEKEEPING_GENES` (`Actb, Gapdh, Rplp0`), while also reporting `Ifng` and `Tnf` descriptively.

