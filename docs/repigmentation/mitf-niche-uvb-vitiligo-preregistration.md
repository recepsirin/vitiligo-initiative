# Pre-Registration: Causal `Mitf`–Innate IFN Feedback, Vitiligo Skin Myeloid–CD8 Niche Division of Labor, UVB McSC Mobilization, and Hairless-Skin Conservation

**Pre-registration ID:** `PREREG-MITF-NICHE-UVB-VITILIGO-2026-V1`  
**Sealed:** Pending SHA-256 lock in `forecasts/mitf-niche-uvb-vitiligo-preregistration.sha256` (21st repository seal)  
**Blinding statement:** Written and cryptographically sealed prior to downloading or inspecting any count table, TPM matrix, or Excel expression file from `GSE102271`, `GSE180647`, `GSE247532`, or `GSE302067`. Only public NCBI GEO brief metadata headers (`!Series_` and `!Sample_characteristics_ch1`) were read to verify species, platforms, sample counts, and group labels.

---

## 1. Scientific Rationale

Across Seals #12–#20 we proved that (a) IFN-$\gamma$ directly suppresses `MITF`, `MCSC_CORE`, and `MEL_DIFF` while inducing `PDE4B` (`+2.54 log2`) and `ITGA6` (`+1.51 log2`) in primary human melanocytes (`GSE129921`), (b) locked 12-gene `S_McSC` marks early melanocyte-lineage progenitors (`GSE45226`, `GSE45223`) and persists across 6 human skin cohorts, (c) unmodified sealed `S_TRM` (`2c102804`) achieves `AUROC = 1.000` in endothelium-free FACS-sorted `Pmel` CD8+ T cells (`GSE169237`) where T-cell `S1pr1` drops `-4.69 log2`, and (d) cutaneous `IL-15RA` and `CXCL9`/`CXCL11`/`IFN-gamma` are elevated at the protein level in human suction-blister fluid (`GSE182301`).

Four mechanistic questions across Outcomes 2 and 3 remain untested in our corpus and can be evaluated cleanly in four untouched, balanced RNA-seq cohorts (`38` total samples):
1. **Reverse causal arrow (`Mitf` loss → innate ISGs / `Pde4b` / `Itga6` in pure McSCs; `GSE102271`):** Does genetic `Mitf^{mi-vga9/+}` haploinsufficiency inside FACS-sorted hair-follicle McSCs causally derepress innate interferon-stimulated genes (`ISG_INNATE_12`) — establishing a bi-directional IFN-$\gamma$ ↔ `MITF`-loss vicious cycle — and does `Mitf` loss alone drive `Pde4b` or `Itga6`?
2. **Cellular division of labor inside vitiligo skin (`GSE180647`):** Comparing FACS-sorted cutaneous `CD8+` $T_{\text{RM}}$ against matched `CD11c+CD11b-` dendritic cells and `CD11c+CD11b+` monocytes/DCs isolated from the same melanoma-associated vitiligo skin (`n = 3` each), do `CD8+` T cells exclusively carry sealed `S_TRM` and `Cxcr6`/`Il2rb` while `CD11c+` myeloid cells supply the survival/positioning/inflammasome ligands `Il1b`, `Cxcl16`, `Il15`/`Il15ra`, and `Cxcl9`/`Cxcl10`?
3. **UVB phototherapy mobilization of locked `S_McSC` & sexual dimorphism (`GSE247532`):** Does 3× UVB irradiation of quiescent telogen dorsal skin (`n = 8` UVB vs `n = 8` control, balanced `4` male / `4` female per arm) significantly mobilize locked `MCSC_CORE` and `MEL_DIFF`, does UVB induction show sexual dimorphism, and does whole-skin `S1pr1` stay constant?
4. **Human-like epidermal-melanocyte vitiligo conservation (`GSE302067`):** In hairless `hk14SCF/HRM` mice (which retain interfollicular epidermal melanocytes like human skin; `n = 4` control vs `n = 3` vitiligo at weeks 7–12), do locked `MEL_DIFF`, `MCSC_CORE`, and `IFN_JAK_MODULE` plus our Outcome 2/3 mechanism genes (`Pde4b`, `Lamc2`, `Itga6`, `Il1b`, `Il15ra`, `Il7r`, `S1pr1`) show conserved cross-species behavior?

---

## 2. Locked Cohorts, Normalization & Gene Modules

All mouse genes map via exact 1-to-1 orthologs (`Cd8b1 -> CD8B`, case-insensitive symbol match for remaining symbols). Where raw gene counts are provided (`htseq-count` or `STAR ReadsPerGene`), per-sample CPM is computed across all mapped genes (`count / total_mapped_counts * 1e6`) and transformed to `log2(1 + CPM)` for differential module analysis while linear CPM feeds unmodified `compute_trm_score()` (`2c102804`). Where TPM or normalized expression is provided, linear TPM feeds `compute_trm_score()` and `log2(1 + TPM)` feeds differential module analysis.

### Locked Modules
- **`MCSC_CORE` (12):** `Dct, Pax3, Mitf, Kit, Sox10, Kctd10, Ctnnb1, Ednrb, Snai2, Lgr5, Rhoa, Sox9`
- **`MEL_DIFF` (4):** `Tyr, Tyrp1, Pmel, Mlana`
- **`IFN_JAK_MODULE` (16):** `Stat1, Irf1, Cxcl9, Cxcl10, Cxcl11, Gbp1, Gbp2, Ido1, Tap1, B2m, Psmb8, Psmb9, Wars1/Wars, Socs1, Cd274, Jak2` (matching whichever exact symbol exists in mm10/GRCm39, e.g. `Gbp2b`/`Gbp2`, `Wars`/`Wars1`)
- **`ISG_INNATE_12` (12 canonical innate ISGs):** `Ifit1, Ifit3, Isg15, Irf7, Stat1, Stat2, Oasl2, Usp18, Mx1, Bst2, Tap1, B2m`
- **Sealed 17-gene `S_TRM` (`2c102804`):** `TRM_CORE` (`Cd8a, Cd8b1, Itgae, Cd69, Cxcr6, Il2rb, Il15ra, Gzmb, Prf1, Cxcl9, Cxcl10`), `CIRC` (`Ccr7, Sell, S1pr1`), `NORM` (`Actb, Gapdh, Rplp0`)
- **Myeloid Niche Ligands (`MYELOID_NICHE_5`):** `Il1b, Cxcl16, Il15, Il15ra, Cxcl9` (plus `Cxcl10`, `Il1rn`, `Nlrp3`, `Nlrp1b`)
- **Mechanism Targets Tracked Across Arms:** `Pde4b, Itga6, Lamc2, Lamb3, Il1b, Il15, Il15ra, Il7, Il7r, Il2rb, Cd274, S1pr1`

---

## 3. Pre-Registered Hypotheses & Mechanical Decision Rules

### Arm M — `GSE102271` (`Mitf^{mi-vga9/+}` `n = 3` vs `WT` `n = 3` FACS-Sorted Hair-Follicle McSCs)
- **M1 (`Mitf` Haploinsufficiency Derepresses Innate ISGs):** Compare `Mitf^{mi-vga9/+}` (`n = 3`) vs `WT` (`n = 3`) on `ISG_INNATE_12` mean `log2(1 + CPM)`.
  - **PASS (`MITF_LOSS_DEREPRESSES_MCSC_ISGS`):** `delta(Mitf - WT) >= +0.50 log2`, exact one-sided Mann-Whitney $p = 0.05$ (`AUROC = 1.000`, the smallest exact $p$ attainable for `n = 3 vs 3`), AND `>= 9/12` `ISG_INNATE_12` genes upregulated in `Mitf^{mi-vga9/+}` vs `WT` (gene-level paired one-sided Wilcoxon $p < 0.01$).
  - **FAIL (`MITF_LOSS_NO_ISG_DEREPRESSION`):** Otherwise.
- **M2 (`MEL_DIFF` / `MCSC_CORE` & `Pde4b`/`Itga6` Specificity):**
  - Report exact `log2FC` (`Mitf - WT`) on `Mitf` (target engagement check), `MEL_DIFF`, `MCSC_CORE`, `Pde4b`, and `Itga6`.
  - **PDE4B Verdict:** `PDE4B_DOWNSTREAM_OF_MITF_LOSS` if `delta_Pde4b >= +0.75 log2` with `AUROC = 1.000` (`3/3 > 3/3`); otherwise `PDE4B_NOT_TRIGGERED_BY_MITF_LOSS_ALONE` (confirming IFN-$\gamma$/STAT1 requirement).
- **M3 (`S1pr1` Negative Control — 9th Context):** Mean `S1pr1` in `WT` and `Mitf` McSCs `< 2.0 log2(1 + CPM)` AND `|delta_S1pr1| < 0.50 log2`.

### Arm D — `GSE180647` (`CD8+` $T_{\text{RM}}$ `n = 3` vs `CD11c+` Myeloid `n = 6` from Vitiligo Skin)
- **D1 (`CD8+` $T_{\text{RM}}$ Exclusively Carries Sealed `S_TRM`):** Compare `CD8+` (`n = 3`) vs pooled `CD11c+` (`CD11c+CD11b-` + `CD11c+CD11b+`, `n = 6`) on unmodified sealed `S_TRM` (`2c102804`) and `Cxcr6`.
  - **PASS (`SKIN_CD8_TRM_COMPARTMENT_CONFIRMED`):** Sealed `S_TRM` higher in `CD8+` vs `CD11c+` with `AUROC = 1.000` (exact one-sided MW $p = 0.0119$) AND `CD8+` mean `S_TRM > +0.20` AND `Cxcr6` higher in `CD8+` (`AUROC = 1.000`, `delta >= +2.0 log2`).
  - **FAIL (`SKIN_CD8_TRM_NOT_SEPARATED`):** Otherwise.
- **D2 (`CD11c+` Myeloid Niche Supplies `Il1b` & `Cxcl16`):** Compare pooled `CD11c+` (`n = 6`) vs `CD8+` (`n = 3`) on `Il1b` and `Cxcl16` `log2(1 + TPM)`.
  - **PASS (`MYELOID_NICHE_IL1B_CXCL16_PROVEN`):** Both `Il1b` AND `Cxcl16` higher in `CD11c+` than `CD8+` with `AUROC = 1.000` (exact one-sided MW $p = 0.0119$ each) and `delta >= +2.0 log2` each.
  - **FAIL (`MYELOID_NICHE_LIGANDS_NOT_CONFIRMED`):** Otherwise.
- **D3 (Subset & Target Audit):** Report exact expression across all 3 subsets (`CD8+`, `CD11c+CD11b-`, `CD11c+CD11b+`) for `Il15, Il15ra, Cxcl9, Cxcl10, Il7r, Il2rb, Pde4b, S1pr1, Ccr7, Sell`.

### Arm U — `GSE247532` (`3× UVB` `n = 8` vs Control `n = 8` Telogen Dorsal Skin, Male & Female)
- **U1 (UVB Mobilizes Locked `MCSC_CORE` or `MEL_DIFF`):** Compare `UVB` (`n = 8`) vs `Ctrl` (`n = 8`) on `MCSC_CORE` and `MEL_DIFF` `log2(1 + CPM)`.
  - **PASS (`UVB_MOBILIZES_MCSC_OR_MELDIFF`):** Either `MCSC_CORE` or `MEL_DIFF` rises with `delta >= +0.30 log2`, `AUROC >= 0.85`, and exact one-sided MW $p < 0.01$.
  - **FAIL (`UVB_NO_BULK_MCSC_SIGNAL`):** Otherwise.
- **U2 (Sexual Dimorphism Audit):** Report exact `(UVB - Ctrl)` deltas separately in Male (`n = 4v4`) and Female (`n = 4v4`) dorsal skin across `MCSC_CORE`, `MEL_DIFF`, `IFN_JAK_MODULE`, `Pde4b`, `Lamc2`, `Itga6`, and `Il1b`, plus Male-vs-Female UVB comparison (`AUROC` and two-sided MW $p$).
- **U3 (`S1pr1` Whole-Skin Constancy — 10th Context):** `|delta_S1pr1(UVB - Ctrl)| < 0.50 log2`.

### Arm V — `GSE302067` (`hk14SCF/HRM` Hairless Vitiligo `n = 3` vs Control `n = 4`)
- **V1 (Cross-Species Vitiligo Signature Conservation):** Compare `Vitiligo` (`n = 3`, weeks 7–12) vs `Control` (`n = 4`) on `MEL_DIFF`, `MCSC_CORE`, and `IFN_JAK_MODULE`.
  - **PASS (`HAIRLESS_VITILIGO_CONSERVATION_CONFIRMED`):** `MEL_DIFF` depleted (`delta <= -1.0 log2`, `AUROC = 1.000`, exact one-sided MW $p = 0.0286$) AND `IFN_JAK_MODULE` induced (`delta >= +0.50 log2`, `AUROC = 1.000`, $p = 0.0286$).
  - **FAIL (`HAIRLESS_VITILIGO_DIVERGENT`):** Otherwise.
- **V2 (Mechanism & `S1pr1` Audit — 11th Context):** Report `MCSC_CORE`, `Pde4b`, `Lamc2`, `Lamb3`, `Itga6`, `Il1b`, `Il15ra`, `Il7r`, `S_TRM` (whole-skin check), and `S1pr1` (`|delta_S1pr1| < 0.50 log2`).

---

## 4. Reporting Commitment

All passing and failing mechanical verdicts across Arms M, D, U, and V will be reported in full in `docs/repigmentation/mitf-niche-uvb-vitiligo-result.md` and `docs/repigmentation/data/mitf-niche-uvb-vitiligo-validation.json`, with zero post-hoc editing of any sealed signature or text above `## Amendments`.

---

## Amendments

### Amendment 1 — Pre-Execution File-Format, Strand-Column & SRA Sample-Column Clarifications (2026-12-06)

Logged after inspecting ONLY file headers, column sums, Ensembl-to-symbol annotation tables, and NCBI GEO/SRA sample metadata — prior to reading or computing any target-gene expression value:

1. **`GSE102271` (`htseq-count` footer filtering & Ensembl ID mapping):** Each `htseq-count.txt.gz` file uses unversioned `ENSMUSG` IDs plus 5 non-`ENSMUSG` summary footer rows (`no_feature`, `ambiguous`, `too_low_aQual`, `not_aligned`, `alignment_not_unique`). Only `ENSMUSG`-prefixed rows are included in total mapped counts for CPM normalization. `ENSMUSG` IDs are mapped to mouse symbols via the exact, duplicate-free `Ensembl ID -> Gene Name` union of `GSE180647` (`55,573` rows) and `GSE302067` (`55,414` rows), yielding `100%` coverage of `ISG_INNATE_12` (`12/12`), `MCSC_CORE` (`12/12`), `MEL_DIFF` (`4/4`), `S_TRM` (`17/17`), and all mechanism genes (`Gbp2b` for `GBP1`, `Wars` for `WARS1`).
2. **`GSE180647` (GEO `JV1..JV9` sample mapping):** Per official NCBI GEO `!Sample_description`, `CD11c+CD11b-` = `JV1, JV4, JV7` (`GSM5466867, GSM5466870, GSM5466873`), `CD11c+CD11b+` = `JV2, JV5, JV8` (`GSM5466868, GSM5466871, GSM5466874`), and `CD8+` $T_{\text{RM}}$ = `JV3, JV6, JV9` (`GSM5466869, GSM5466872, GSM5466875`).
3. **`GSE247532` (STAR reverse-stranded column & versioned `ENSMUSG` IDs):** Across all 16 `ReadsPerGene.out.tab.gz` files, STAR column 4 (reverse-stranded, 0-based index `3`) accounts for `95.8%–96.4%` of stranded reads (`16.5M–33.4M` vs `0.73M–1.30M` sense column 3). Column 4 counts (excluding `N_*` rows) are therefore used for CPM normalization, with `.version` suffixes stripped prior to Ensembl-to-symbol mapping (`100%` coverage across all panels).
4. **`GSE302067` (SRA-verified `PR4188` columns in `.xlsx` Sheet 1):** Workbook Sheet 1 (`PR4188_gene_expression`) contains 12 TPM columns (`PR4188_01..12_a.TPM`), of which exactly 7 correspond to the deposited `GSE302067` GEO/SRA samples (`SRX29589111–SRX29589117`) and Sheet 2: Control (`hk14SCF/HRM`, `n = 4`) = `PR4188_09_a.TPM, PR4188_10_a.TPM, PR4188_11_a.TPM, PR4188_12_a.TPM` (`GSM9095266–GSM9095269`); Vitiligo (`weeks 7–12`, `n = 3`) = `PR4188_03_a.TPM, PR4188_05_a.TPM, PR4188_06_a.TPM` (`GSM9095270–GSM9095272`). Non-GEO columns (`PR4188_01, 02, 04, 07, 08`) are excluded. Mouse gene symbols are read directly from column `AE` (`Gene Name`), using `Gbp2b` for `GBP1` and `Wars` for `WARS1` (`100%` coverage across all panels).
