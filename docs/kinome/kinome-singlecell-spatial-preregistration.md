# Pre-Registration: Single-Cell & 8 µm Spatial Co-Residency Audit of AlphaFold Kinome Edges in Human Vitiligo Skin

- **Pre-registration ID:** `PREREG-KINOME-SINGLECELL-SPATIAL-CORESIDENCY-2026-V1` (Seal #26)
- **Date locked:** 2026-12-13 (prior to extracting or inspecting any kinase expression counts from `GSE298871`, `GSE203262`, or `GSE326094`)
- **Upstream seals built on:** Seal #24 (`PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1`), Seal #25 (`PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1`), and Peer-Review Hardening Checks 1–4 (`docs/kinome/data/kinome-hardening-audit.json`)
- **License & Causal-Ladder Boundary:** Inherits **CC BY-NC 4.0** (upstream AlphaFold Kinome) and **CC BY-SA 3.0** (ChEMBL 37); strictly segregated from Apache-2.0 / CC BY 4.0 Knowledge Graph and Zenodo releases. All single-cell and spatial co-residency findings sit **strictly below `perturbation_in_vitro`** (`observational_human_singlecell_spatial_coexpression`) and serve to falsify or prioritize hypotheses for the wet-lab cascade `VAL-KINOME-2026-V1`.

---

## 1. Scientific Question & Rationale

Bulk-tissue expression filters (including HPA tissue profiles and bulk skin RNA-seq in Seal #24 Gate 3) verify only that a kinase and its predicted substrate are both detectable somewhere inside a whole-skin biopsy. Even after confirming exact human–mouse homologous residue alignment (`17/17` primary, `94/112` sensitivity) and UniProtKB cytoplasmic membrane topology (`17/17` primary, `111/112` sensitivity; killing extracellular `ITGA6 592T`), **a cytosolic Ser/Thr kinase cannot phosphorylate a substrate expressed exclusively in a different cell lineage or anatomical compartment**.

We already proved across three modalities (Seals #12, #14, #16) that `S1PR1` in whole vitiligo skin is `90.7%` dermal vascular endothelial rather than T-cell or melanocyte. This pre-registered audit applies the exact same single-cell and 8 µm Visium HD spatial microscope to **all `111` topology-accessible conserved AlphaFold Kinome edges** and **all prioritized `VAL-KINOME-2026-V1` drug targets** inside primary human vitiligo patient skin:

1. **Positive-confounding spatial control (`S1PR1`–`GRK2/3/5/6`):** Does single-cell and 8 µm spatial co-residency mechanically flag `S1PR1`–`GRK` phosphorylation as vascular-endothelial rather than epidermal/immune?
2. **Same-cell co-residency across all `111` accessible conserved edges:** Which edges truly co-express inside the **same human vitiligo cell lineage** (`Melanocyte`, `Keratinocyte`, `T_Cell`, `Myeloid`), and which bulk-skin-passing edges turn out to be **cell-type segregated or dermal-stromal artifacts**?
3. **Single-cell safety & dual-axis conflict deconvolution for `VAL-KINOME-2026-V1` drug targets:** Specifically, inside human epidermal melanocytes vs. cutaneous T cells and myeloid cells, are `ROCK1/2`, `GSK3B`, and `CSNK1A1/D/E` actually co-expressed with `CTNNB1`/`MITF`/`SOX9`/`SOX10`? And among the PKC isoforms co-engaged by `sotrastaurin` and `ruboxistaurin`, are **`PRKCQ` (PKC$\theta$)** and **`PRKCB` (PKC$\beta$)** immune/T-cell-restricted while **`PRKCA`/`PRKCD`/`PRKCI`/`PRKCZ`** co-express with `CTNNB1` in human epidermal melanocytes?
4. **Intact 8 µm Visium HD spatial co-localization:** Inside intact human vitiligo tissue (`GSE326094`), do epidermal/regenerative kinase–substrate hubs spatially enrich in `epidermis` over `dermal_vascular` tiles, opposite to `S1PR1`–`GRK`?

---

## 2. Locked Cohorts, QC, & Mutually Exclusive Lineage Definitions

All three primary human vitiligo datasets are already cached locally under `data/geo/`:

1. **`GSE298871` (`data/geo/GSE298871/GSE298871_RAW.tar`):** `17` whole-skin 10x scRNA-seq biopsies (`6` lesional `LS`, `5` paired non-lesional `NL`, `6` healthy control `HC`; QC thresholds locked from Seal #14: `total_umi >= 200`, `detected_genes >= 100`).
2. **`GSE203262` (`data/geo/GSE203262/GSE203262_Pt{A,C,D,E,F,G}_processed.tar.gz`):** `6` paired `LS` (`-2`) vs `NL` (`-1`) endothelium-free human epidermal suction-blister single-cell archives (`total_umi >= 200`, `detected_genes >= 100`).
3. **`GSE326094` (`data/geo/GSE326094/GSE326094_RAW.tar`):** Intact 8 µm Visium HD FFPE human vitiligo section aggregated into `32 µm` (`4x4`) tiles (`total_umi >= 100`) and `256 µm` (`8x8` tile) spatial blocks using the exact zone definitions locked in Seal #16 (`epidermis`, `dermal_vascular`, `dermal_stroma`, `other`).

### 2.1 Locked Mutually Exclusive Single-Cell Lineage Rules (Priority Order)
Applied identically to every QC cell in `GSE298871` and `GSE203262`:
1. **`Endothelial`:** `PECAM1 > 0` AND any of `(CLDN5, CDH5, VWF) > 0` (exact Seal #14 rule).
2. **`T_Cell`:** Not `Endothelial` AND any of `(CD3D, CD3E, CD3G, TRAC) > 0` (exact Seal #14 rule).
3. **`Melanocyte`:** Not `Endothelial`/`T_Cell` AND `(MLANA + PMEL + DCT + TYRP1) >= 2` AND `(KRT14 + KRT5 + KRT1 + KRT10) <= 2 * (MLANA + PMEL + DCT + TYRP1)`.
4. **`Myeloid`:** Not above AND any of `(LYZ, CD68, C1QA, CD14, CD207, FCER1G, TYROBP) > 0`.
5. **`Keratinocyte`:** Not above AND any of `(KRT14, KRT5, KRT1, KRT10) > 0`.
6. **`Fibroblast`:** Not above AND `COL1A1 >= 2` AND `DCN >= 2` (exact Seal #14 rule).
7. **`Other`:** All remaining QC cells.

### 2.2 Locked Expected Vitiligo Target Lineages per Substrate Compartment
Mapped mechanically from Seal #24's locked `SubstrateSpec.compartment` / `axis` without post-hoc reassignment:
- `cd8_trm_skin` (`JAK1`, `TYK2`, `STAT1`, `STAT3`, `IL7R`, `IL2RG`): `{"T_Cell", "Myeloid", "Keratinocyte"}` (for `IL7R`/`IL2RG`, primary immune compartment `{"T_Cell"}` is also reported explicitly).
- `skin_barrier` (`IL1B`, `NLRP3`, `PDE4B`): `{"Myeloid", "Keratinocyte", "Melanocyte", "T_Cell"}`.
- `melanocyte` (`MITF`, `KIT`, `EDNRB`, `SOX9`, `SOX10`, `LGR5`, `CTNNB1`): `{"Melanocyte", "Keratinocyte"}` (with pure `Melanocyte` lineage reported separately for every melanocyte-autonomous regenerative hub `MITF`, `SOX10`, `EDNRB`, `KIT`, `CTNNB1`, `SOX9`).
- `vascular_control` (`S1PR1`): expected by naive bulk annotation to sit in `{"T_Cell", "Melanocyte", "Keratinocyte"}`, tested against `{"Endothelial"}` confounding.

### 2.3 Locked Edge & Drug-Target Universe
- All **`111` topology-accessible conserved edges** (`17` primary `>= 0.50` + `94` additional sensitivity `>= 0.25`) from Hardening Check 3 (explicitly excluding `ITGA6 592T`, already killed as `Extracellular(24-1050)`).
- All **`50` conserved skin-expressed kinases** from Seal #24 plus **`PRKCQ`** (T-cell co-engaged target of `sotrastaurin`/`ruboxistaurin`) and **`GRK1`, `GRK4`** (locked non-skin negative controls).
- **`12` locked `VAL-KINOME-2026-V1` lead kinase–substrate hypotheses:**
  - Tier 1A Immune: `(STAT1, MAPK14)`, `(IL1B, IKBKB)`, `(STAT1, IKBKB)`, `(STAT1, IKBKE)`, `(PDE4B, NEK7)`
  - Tier 1B Regenerative: `(CTNNB1, ROCK1)`, `(CTNNB1, ROCK2)`, `(CTNNB1, GSK3B)`, `(CTNNB1, CSNK1A1)`, `(MITF, CSNK1D)`, `(SOX9, GSK3B)`
  - Tier 2 Dual-Axis Conflict: `(JAK1, PRKCA)`, `(JAK1, PRKCB)`, `(CTNNB1, PRKCA)`, `(CTNNB1, PRKCB)`, `(CTNNB1, PRKCD)` — plus `PRKCQ` T-cell-vs-melanocyte selectivity control.

---

## 3. Pre-Registered Arms & Mechanical Pass/Fail Gates

### Arm 1 (`Gate SC1`) — Endothelial Vascular Positive-Confounding Control (`S1PR1`–`GRK2/3/5/6`)
- **Metrics:**
  1. Across pooled `GSE298871` single cells, fraction of all `S1PR1+` & `(GRK2+ OR GRK5+ OR GRK6+)` dual-positive cells classified as `Endothelial` vs. `T_Cell + Melanocyte`.
  2. Across `GSE326094` `32 µm` spatial tiles, ratio of `S1PR1+ & (GRK2/5/6)+` co-detection rate in `dermal_vascular` vs. `epidermis` tiles + one-sided Mann–Whitney $p$ + paired `256 µm` spatial-block Wilcoxon $p$.
- **Pass rule (`SC1_VASCULAR_CONTROL_CAUGHT`):**
  - `GSE298871` `Endothelial` share of `S1PR1`–`GRK2/5/6` dual-positive single cells `>= 50.0%` AND `(T_Cell + Melanocyte)` share `<= 10.0%`, **AND**
  - `GSE326094` `dermal_vascular / epidermis` dual-positive tile enrichment ratio `>= 3.0x` (or `epidermis == 0` with `dermal_vascular > 0`) with Mann–Whitney $p < 10^{-4}$.
- **Fail rule (`SC1_VASCULAR_CONTROL_NOT_CONFIRMED`):** Otherwise.

### Arm 2 (`Gate SC2`) — Single-Cell Same-Cell Co-Residency Across All `111` Accessible Conserved Edges
For each of the `111` accessible conserved `(substrate, kinase)` edges (pooling `GSE298871` + `GSE203262` QC cells, and also reporting each cohort separately):
- Compute total dual-positive cells (`substrate > 0 & kinase > 0`), dual-positive cells inside the locked expected target lineages (`n_dual_target`), dual-positive cells inside `Endothelial + Fibroblast` (`n_dual_stromal`), and target-lineage pseudobulk `CP10K` for both substrate and kinase.
- Mechanical per-edge classification:
  1. **`SC_VASCULAR_OR_STROMAL_SEGREGATED`:** Total dual-positive cells across skin `>= 5` AND `n_dual_stromal / total_dual >= 0.50` AND `n_dual_target < n_dual_stromal` (co-expression lives predominantly in dermal endothelium/fibroblasts rather than the vitiligo target compartment).
  2. **`SC_CORESIDENT_VALIDATED`:** Not stromal-segregated AND `n_dual_target >= 5` AND kinase target-lineage detection `>= 1.0%` of cells (or target-lineage pseudobulk `>= 0.50 CP10K`).
  3. **`SC_LOW_DETECTION_OR_SEGREGATED`:** Otherwise (`n_dual_target < 5` or kinase `< 1.0%` and `< 0.50 CP10K` in target lineage — explicitly annotated as `DROPOUT_OR_ABSENT` vs `CELLTYPE_SEGREGATED` based on whether the kinase is expressed `>= 1.0 CP10K` in an off-target skin lineage!).
- **Pass rule (`SC2_SINGLECELL_CORESIDENCY_FILTER_INFORMATIVE`):**
  - `>= 50%` of the locked `VAL-KINOME-2026-V1` drug-target pairs (`>= 8/16`) achieve `SC_CORESIDENT_VALIDATED` in human vitiligo skin cells, **AND**
  - `>= 1` bulk-skin-passing conserved edge (among Seal #24's `100` bulk-skin-expressed accessible edges) is reclassified to `SC_VASCULAR_OR_STROMAL_SEGREGATED` or `SC_LOW_DETECTION_OR_SEGREGATED` (proving single-cell resolution filters false positives missed by bulk skin RNA-seq).
- **Fail rule (`SC2_SINGLECELL_CORESIDENCY_NOT_CONFIRMED`):** Otherwise.

### Arm 3 (`Gate SC3`) — Single-Cell Safety & Conflict Deconvolution for `VAL-KINOME-2026-V1` Drug Targets
1. **`SC3a` (PKC Isoform Lineage Separation: `sotrastaurin` vs. `ruboxistaurin`):**
   - Measure exact single-cell detection `%` and pseudobulk `CP10K` across `T_Cell`, `Myeloid`, `Melanocyte`, `Keratinocyte`, `Fibroblast`, and `Endothelial` in `GSE298871` + `GSE203262` for all `6` PKC targets (`PRKCA`, `PRKCB`, `PRKCD`, `PRKCI`, `PRKCZ`, `PRKCQ`) and all Tier 1A/1B targets (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`, `ROCK1`, `ROCK2`, `GSK3B`, `CSNK1A1`, `CSNK1D`, `CSNK1E`).
   - **Pre-registered test:** Is `PRKCQ` T-cell-restricted (`T_Cell / Melanocyte CP10K >= 5.0x` and Melanocyte detection `< 2.0%`), and does `PRKCB` separate from `PRKCA`/`PRKCD` inside human epidermal melanocytes (`Melanocyte` detection `%` and `CTNNB1` co-expression)?
   - **Verdict `SC3A_PKC_IMMUNE_VS_MELANOCYTE_RESOLVED`:** Reported mechanically as `PRKCQ_TCELL_RESTRICTED` (if criteria met) plus explicit empirical separation between `PRKCB` and `PRKCA`/`PRKCD` in human melanocytes (no post-hoc tuning).
2. **`SC3b` (Lesional Vitiligo Target Persistence Across `11` Paired Patients):**
   - Across `5` paired `LS vs NL` patients in `GSE298871` and `6` paired `LS vs NL` patients in `GSE203262` (`11` total paired patients), compute the fraction of `LS` biopsies with detectable expression (`> 0` UMIs in epidermal/immune cells) of each Tier 1A immune target (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`).
   - **Pass rule (`SC3B_LESIONAL_TARGET_PERSISTENCE_CONFIRMED`):** At least `3/4` Tier 1A immune kinase targets (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`) are detected in `>= 80%` (`>= 9/11`) of human lesional vitiligo patient samples.

### Arm 4 (`Gate SC4`) — Intact 8 µm Visium HD Spatial Compartment Separation (`GSE326094`)
- Audit FFPE probe presence in `GSE326094` for all `50` conserved kinases + `18` substrates.
- For all present Tier 1B epidermal/melanocyte regenerative pairs (`CTNNB1`–`CSNK1A1/D/E`/`GSK3B`/`ROCK1/2`, `SOX9`–`GSK3B`) and Tier 1A immune pairs (`STAT1`–`MAPK14`/`IKBKB`/`IKBKE`, `PDE4B`–`NEK7`, `IL1B`–`IKBKB`), compute `32 µm` tile co-detection rate in `epidermis` vs. `dermal_vascular` vs. `dermal_stroma` and paired `256 µm` spatial-block Wilcoxon tests.
- **Pass rule (`SC4_SPATIAL_COMPARTMENT_SEPARATION_CONFIRMED`):**
  - Pooled epidermal/regenerative `CTNNB1`/`SOX9`–(`CSNK1A1/D/E`, `GSK3B`, `ROCK1/2`) dual-positive `32 µm` tile rate is strictly higher in `epidermis` than in `dermal_vascular` (`epidermis / dermal_vascular > 1.5x`, Mann–Whitney $p < 10^{-4}$ AND paired `256 µm` block Wilcoxon $p < 0.05$), strictly opposite to `S1PR1`–`GRK2/5/6` (`dermal_vascular > epidermis`).
- **Fail rule (`SC4_SPATIAL_COMPARTMENT_NOT_CONFIRMED`):** Otherwise.

---

## 4. Reporting & Non-Negotiable Constraints

- Every failing arm, sparse-dropout gene, missing Visium HD FFPE probe, or unexpected cell-type expression pattern will be reported verbatim alongside passing gates without altering thresholds.
- No sealed pre-registrations (#1–#25) or sealed mechanism `trm-il15-relapse` (`2c102804`) will be modified.
- All outputs remain strictly under `docs/kinome/` (`CC BY-NC 4.0 / CC BY-SA 3.0`, `< perturbation_in_vitro`) and excluded from Apache-2.0 / CC BY 4.0 KG and Zenodo releases.

## Amendments

### Amendment 1 (2026-12-13 — `SubstrateSpec.compartment` Key Resolution)
- In `src/vitiligo/kinome/alphafold_kinome.py`, `LOCKED_SUBSTRATES` encodes the compartment attribute using the exact strings `"cd8_trm_skin"`, `"myeloid_niche"` (`IL1B`, `NLRP3`), and `"melanocyte_skin"` (`MITF`, `KIT`, `EDNRB`, `SOX9`, `SOX10`, `LGR5`, `CTNNB1`, `PDE4B`, `ITGA6`), whereas §2.2 used the descriptive prose labels `skin_barrier`, `melanocyte`, and `vascular_control`.
- The implementation maps `"myeloid_niche"` and `"PDE4B"` to `{"Myeloid", "Keratinocyte", "Melanocyte", "T_Cell"}`, `"melanocyte_skin"` (all follicular/pigment hubs) to `{"Melanocyte", "Keratinocyte"}`, `"cd8_trm_skin"` to `{"T_Cell", "Myeloid", "Keratinocyte"}`, and `"S1PR1"` to `{"T_Cell", "Melanocyte", "Keratinocyte"}` — implementing the exact §2.2 lineage sets with no change to any threshold, cell-type marker rule, or pass/fail gate.

