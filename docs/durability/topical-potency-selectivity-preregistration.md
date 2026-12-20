# Pre-Registration: Topical Permeation (`Potts–Guy` / `Bos–Meinardi`), Quantitative `ChEMBL 37` Potency, Biochemical `KIT`/`EDNRB`/`MET`/`hERG` Selectivity, & Human Skin Target-Engagement Audit of `Zero-Onc` `JAK1`-Escape Leads (Seal #32)

- **Protocol ID:** `PREREG-TOPICAL-PERMEATION-POTENCY-KIT-SELECTIVITY-2026-V1`
- **Seal Number:** 32 (Apache-2.0 code & analysis; `ChEMBL 37` biochemical data attributed under `CC BY-SA 3.0`; `Open Targets 26.09` under `CC0 1.0`; `RDKit` BSD-3-Clause; `GEO` public human skin datasets; strictly zero `CC BY-NC 4.0` AlphaFold Kinome and zero `HAI-DEF` EmbeddingGemma dependencies)
- **Date Sealed:** 2026-12-20 (strictly prior to querying `ChEMBL 37` molecule properties/activities or computing any `RDKit` descriptors for the 29 Seal #31 leads or 10 dermatology reference controls)
- **Causal Ladder Ceiling:** Strictly `< perturbation_in_vitro` (quantitative medicinal-chemistry, biochemical selectivity, transdermal-permeation modeling, and human-tissue expression triage for preclinical assay prioritization — not clinical efficacy claims or medical advice)

---

## 1. Scientific Rationale & Decisions Resolved

Seal #31 (`PREREG-HUMAN-GENETICS-DRUGGABILITY-SAFETY-NICHE-2026-V1`, `5/6` gates PASS) surfaced **29** salt-deduplicated Phase >= 2 / Approved `Zero-Onc` antagonists across Seal #30's zero-trial `JAK1`-escape white-space circuits (`MIF->CD74`, `CCL5->CCR5`, `CXCL12->CXCR4`, `CSF1->CSF1R`, `IFNG->IFNGR1`, `IL2RG`), and proved across `9,575` ClinicalTrials.gov v2 patients that clean non-`KIT`-colliding escape drugs produce `0/6,350` (`0.00%`) clinical pigment/vitiligo AEs versus `94/3,225` (`2.91%`, Fisher $p = 1.51 \times 10^{-45}$) on `KIT`-colliding `CSF1R` multi-kinase inhibitors (`PAZOPANIB`, `PEXIDARTINIB`, `SUNITINIB`, `VATALANIB`).

However, four concrete translational questions remain unresolved before wet-lab handoff:
1. **Passive Topical Cream vs. Penetration-Enhanced vs. Intralesional/Biologic Delivery:** Calling all 29 drugs "topical/local" blurs small molecules that passively cross human stratum corneum (`Bos–Meinardi` $\text{MW} \le 500\text{ Da}$, favorable `Potts–Guy` $\log_{10} K_p$) with borderline `500–600 Da` agents, cyclic peptides, PEGylated aptamers, and `~150 kDa` monoclonal antibodies that require intralesional/microneedle or systemic administration.
2. **Direct Biochemical On-Target Potency Verification:** Open Targets `mechanismsOfAction` curation can annotate weak micromolar or indirect modulators alongside nanomolar antagonists. Every small-molecule lead must be audited against quantitative `ChEMBL 37` human single-protein binding assays (`pChEMBL = -\log_{10}(M)`, `IC50`/`Ki`/`Kd`/`EC50`).
3. **Hidden Biochemical `KIT`/`EDNRB`/`MET` & `hERG` Off-Target Collisions:** Open Targets `mechanismsOfAction` flagged `5` `CSF1R` TKIs as `KIT`-colliding (`PAZOPANIB`, `SUNITINIB`, `PEXIDARTINIB`, `VATALANIB`, `SERALUTINIB`), leaving `LINIFANIB` and `EDICOTINIB` unflagged in Seal #31. Full-proteome quantitative `ChEMBL 37` binding (`pChEMBL >= 6.0`, $\le 1\,\mu\text{M}$) can catch hidden nanomolar `KIT`, `EDNRB`, `MET`, `KDR`, `JAK1/2/3/TYK2`, and cardiac `hERG` (`KCNH2`) liabilities missed by curated MoA tables.
4. **Human Vitiligo Active-Border Expression & Melanocyte Direct-Exposure Safety:** Before testing escape antagonists on human skin explants, each target (`MIF`, `CCR5`, `CXCR4`, `CSF1R`, `IFNG`, `IL2RG`) must be checked in `105` clinical 1 mm vitiligo biopsies (`GSE311770`), `24,634` whole-skin single cells (`GSE298871`, flagging direct melanocyte co-expression), and `28` *ex vivo* `JAK1`-siRNA skin explants (`GSE234070`).

---

## 2. Locked Input Sets (Zero Cherry-Picking)

### 2.1 All 29 Seal #31 `Zero-Onc` `JAK1`-Escape Leads (Inherited Verbatim)
- **MoA-Clean Small Molecules (14):** `IGURATIMOD` (`CHEMBL2107455`, `MIF`), `MAVORIXAFOR` (`CHEMBL518924`, `CXCR4`), `MARAVIROC` (`CHEMBL256907`, `CCR5`), `LINIFANIB` (`CHEMBL223360`, `CSF1R`), `VICRIVIROC` (`CHEMBL82301`, `CCR5`), `CENICRIVIROC` (`CHEMBL2110727`, `CCR5`), `APLAVIROC HYDROCHLORIDE` (`CHEMBL1668019`, `CCR5`), `BURIXAFOR` (`CHEMBL3545224`, `CXCR4`), `EDICOTINIB` (`CHEMBL3674570`, `CSF1R`), `AZD5672` (`CHEMBL1951914`, `CCR5`), `INCB-9471` (`CHEMBL1688243`, `CCR5`), `PF-232798` (`CHEMBL1649931`, `CCR5`), `BMS-813160` (`CHEMBL4594419`, `CCR5`), `PF-04634817` (`CHEMBL5095029`, `CCR5`).
- **MoA-Flagged `KIT`-Colliding Small-Molecule Controls (5):** `PAZOPANIB` (`CHEMBL477772`, `CSF1R`), `SUNITINIB` (`CHEMBL535`, `CSF1R`), `PEXIDARTINIB` (`CHEMBL3813873`, `CSF1R`), `VATALANIB` (`CHEMBL101253`, `CSF1R`), `SERALUTINIB` (`CHEMBL4650333`, `CSF1R`).
- **Biologics, Peptides & Aptamers (10):** `EMAPALUMAB` (`CHEMBL3989977`, `IFNG`), `MOTIXAFORTIDE` (`CHEMBL5095030`, `CXCR4`), `AXATILIMAB` (`CHEMBL4594608`, `CSF1R`), `BASILIXIMAB` (`CHEMBL1201439`, `IL2RG`), `BALIXAFORTIDE` (`CHEMBL4802129`, `CXCR4`), `LERONLIMAB` (`CHEMBL2109343`, `CCR5`), `FONTOLIZUMAB` (`CHEMBL2108459`, `IFNG`), `OLAPTESED PEGOL` (`CHEMBL4594485`, `CXCL12`), `CABIRALIZUMAB` (`CHEMBL4297713`, `CSF1R`), `PD-360324` (`CHEMBL2109513`, `CSF1`).

### 2.2 Locked FDA-Approved Clinical Dermatology Topical Reference Controls (10)
- **Passive `< 500 Da` Topical Small-Molecule Dermatology Drugs (8):** `RUXOLITINIB` (FDA-approved vitiligo cream benchmark), `DELGOCITINIB`, `CRISABOROLE`, `ROFLUMILAST`, `TAPINAROF` (`BENVITIMOD`), `CLOBETASOL PROPIONATE`, `TRETINOIN`, `MINOXIDIL`.
- **Known `> 800 Da` Calcineurin Macrolide Topical Exceptions (2):** `TACROLIMUS`, `PIMECROLIMUS`.

### 2.3 Locked Off-Target Biochemical Counter-Screen Panel (`Homo sapiens` Single Protein)
- **Melanocyte Trophic / Receptor-Blindness Guard (3):** `KIT`, `EDNRB`, `MET`.
- **Vascular / Cardiac / JAK Cross-Reactivity Guard (6):** `KDR`, `KCNH2` (`hERG`), `JAK1`, `JAK2`, `JAK3`, `TYK2`.

---

## 3. Exact Quantitative Formulas & Deterministic Rules

1. **Desalted Parent Structure & `RDKit` Descriptors:** For each small molecule, fetch parent `canonical_smiles` from `ChEMBL 37` (`/molecule/{chembl_id}.json`, resolving `molecule_hierarchy.parent_chembl_id` when a salt form is given), strip remaining salt fragments via `RDKit` largest organic fragment (`SaltRemover` / fragment largest heavy-atom count), and compute: `MW` (`Descriptors.MolWt`), `cLogP` (`Crippen.MolLogP`), `TPSA` (`rdMolDescriptors.CalcTPSA`), `HBD` (`Lipinski.NumHDonors`), `HBA` (`Lipinski.NumHAcceptors`), `RotBonds` (`rdMolDescriptors.CalcNumRotatableBonds`), `QED` (`QED.qed`), `PAINS` alerts (`FilterCatalogParams.FilterCatalogs.PAINS`), and `Brenk` alerts (`FilterCatalogParams.FilterCatalogs.BRENK`).
2. **`Potts–Guy` (1992, *Pharm Res*, PMID 1608900) Human Stratum Corneum Permeability:**
   $$\log_{10} K_p\;(\text{cm/h}) = -2.72 + 0.71 \cdot \text{cLogP} - 0.0061 \cdot \text{MW}$$
3. **Topical Permeation Classification:**
   - `PASSIVE_TOPICAL_WINDOW`: small molecule with `MW <= 500.0 Da`, `TPSA <= 100.0 A^2`, `0.0 <= cLogP <= 5.0`, `HBD <= 5`, and `log10 Kp (cm/h) >= -3.5`.
   - `BORDERLINE_ENHANCED_TOPICAL`: small molecule outside passive window with `MW <= 650.0 Da` and `TPSA <= 140.0 A^2` and `log10 Kp (cm/h) >= -4.5` (formulation-dependent / penetration-enhanced / follicular vehicle).
   - `NON_PASSIVE_OR_MACROMOLECULE`: biologic (`Antibody`, `Protein`, `Oligonucleotide`/`Unknown` aptamer) OR small molecule with `MW > 650.0 Da` or `TPSA > 140.0 A^2` or `log10 Kp (cm/h) < -4.5`.
4. **Quantitative `ChEMBL 37` Potency & Full-Proteome Off-Target Selectivity:**
   - Query `ChEMBL 37` `/activity.json` (`molecule_chembl_id__in={parent_id, queried_id}`, `pchembl_value__isnull=false`, `standard_relation='='`, `target_organism='Homo sapiens'`, `assay_type__in=['B','F']` restricting primary quantitative analysis strictly to `SINGLE PROTEIN` human targets with `assay_type == 'B'` when available, falling back to `F` only if tagged explicitly as functional cell-based assay).
   - For each `(drug, human_gene_symbol)` pair, compute `n_assays`, `median_pchembl`, and `max_pchembl` (for `SINGLE PROTEIN` human targets mapped via UniProt accession / `target_components.target_component_synonyms` `GENE_SYMBOL`).
   - **On-target verified nanomolar potency:** `median_pchembl >= 7.0` ($\le 100\text{ nM}$) on the locked Seal #31 escape target; `6.0 <= median_pchembl < 7.0` = `MODERATE_SUBMICROMOLAR`; `< 6.0` or no `pChEMBL` = `WEAK_OR_UNCONFIRMED_DIRECT_POTENCY`.
   - **Biochemical `KIT` collision kill rule:** Any small molecule with `max_pchembl >= 6.5` ($\le 316\text{ nM}$) against human `KIT` (or `EDNRB` or `MET`) is mechanically flagged `BIOCHEMICAL_KIT_COLLISION_BLOCKED` (regardless of whether Open Targets `mechanismsOfAction` listed `KIT`).
   - **Clinical hepatotoxicity / Phase 3 halt transparency flag:** Any non-approved investigational lead with documented clinical hepatotoxicity termination in our audit metadata (`APLAVIROC HYDROCHLORIDE`) or `hERG` (`KCNH2`) `max_pchembl >= 6.0` is flagged explicitly in the portfolio without altering primary statistical gates.
5. **Human Skin Target-Engagement & Melanocyte Exposure Audit:**
   - Compute exact `PL` and `LS` median CPM & `% samples >= 1 CPM` across `GSE311770` (`n = 105`), exact per-lineage mean CP10K & `% positive cells` across `GSE298871` (`24,634` QC cells using Seal #29 Amendment 1 ambient-purified lineage labels), and exact `% transcript retained` under `67.8%` `JAK1` siRNA in `GSE234070` (`n = 28` explants) for all `6` actionable escape targets (`MIF`, `CCR5`, `CXCR4`, `CSF1R`, `IFNG`, `IL2RG`) and their partners (`CD74`, `CCL5`, `CXCL12`, `CSF1`, `IFNGR1`, `IL2RA`).
   - Any target with `>= 20.0%` expressing melanocytes in `GSE298871` receives an explicit `MELANOCYTE_DIRECT_EXPOSURE_WATCH` safety flag.

---

## 4. Pre-Registered Primary Gates (6 Locked Pass/Fail Criteria)

| Gate | Arm | Locked Quantitative Pass Criterion | Failure / Honest-Miss Meaning |
|---|---|---|---|
| **P1** | Dermatology Calibration & Topical Permeation | `>= 7/8` classic topical dermatology reference drugs pass `MW <= 500 Da` AND achieve higher median `Potts–Guy` $\log_{10} K_p$ than the `2` macrolide exceptions (`TACROLIMUS`, `PIMECROLIMUS`), AND `>= 2` MoA-clean `Zero-Onc` escape small molecules satisfy `PASSIVE_TOPICAL_WINDOW`, AND `10/10` biologics/peptides/aptamers classify as `NON_PASSIVE_OR_MACROMOLECULE`. | Passive topical screening window fails calibration or yields `< 2` skin-permeable escape leads. |
| **P2** | Quantitative `ChEMBL 37` On-Target Potency | `>= 6` of the `14` MoA-clean small-molecule escape leads show verified nanomolar human binding potency (`median pChEMBL >= 7.0`, $\le 100\text{ nM}$) on their locked Seal #31 target in `ChEMBL 37` (with any weak/unconfirmed leads downgraded transparently). | Majority of Seal #31 small-molecule leads lack verified nanomolar human biochemical potency. |
| **P3a** | Biochemical `KIT` Positive-Control & Hidden-Collision Guard | `>= 4/5` of Seal #31's MoA-flagged `KIT`-colliding `CSF1R` controls (`PAZOPANIB`, `SUNITINIB`, `PEXIDARTINIB`, `VATALANIB`, `SERALUTINIB`) show `ChEMBL 37` human `KIT max_pchembl >= 6.5` (`median >= 7.0`), AND all `19` small molecules are exhaustively screened for hidden `KIT`/`EDNRB`/`MET` collisions. | `ChEMBL 37` biochemical assay layer fails to recover known `KIT` depigmentation liabilities. |
| **P3b** | Non-Kinase Escape Target Selectivity Proof | Clean non-kinase small-molecule escape leads (`CCR5`, `CXCR4`, `MIF`) exhibit `0` biochemical hits (`pChEMBL >= 6.0`) on `KIT`, `EDNRB`, `MET`, or `JAK1/2/3/TYK2`, AND `CSF1R` TKIs have significantly higher `KIT` biochemical collision rate than non-kinase small-molecule leads (one-sided Fisher $p < 0.01$). | Non-kinase escape small molecules carry unexpected biochemical `KIT`/trophic/JAK off-target collisions. |
| **P4** | Active-Border Expression & `JAK1`-Escape Persistence | `>= 4/6` actionable escape drug targets (`MIF`, `CCR5`, `CXCR4`, `CSF1R`, `IFNG`, `IL2RG`) show confirmed immune enrichment (`T_Cell` or `Myeloid` > `Melanocyte` CP10K in `GSE298871`, OR `>= 50%` detection in `GSE311770` `PL`/`LS` biopsies) AND `>= 60%` retention under `JAK1` siRNA (`GSE234070`), with `MELANOCYTE_DIRECT_EXPOSURE_WATCH` recorded for any target expressed in `>= 20%` of melanocytes. | Escape drug targets are absent from active vitiligo skin borders or collapse under `JAK1` siRNA alone. |
| **P5** | Unified Assay-Ready Portfolio (`VAL-NICHE-2026-V1`) | `>= 3` distinct `JAK1`-escape circuits retain at least `1` clean, `KIT`-sparing, potency-verified (`pChEMBL >= 7.0` small molecule OR Phase 3/Approved selective biologic) lead with an explicitly assigned delivery route (`PASSIVE_TOPICAL`, `ENHANCED_TOPICAL`, or `INTRALESIONAL_BIOLOGIC`) and `10×` `IC50`/`Ki` preclinical test concentration (`< perturbation_in_vitro`). | Insufficient clean, potent, delivery-matched candidates for an Apache-2.0 preclinical assay cascade. |

---

## 5. Planned Outputs & Strict License Hygiene

- **Pure Apache-2.0 + `ChEMBL 37` (`CC BY-SA 3.0`) Implementation:** `src/vitiligo/models/topical_potency_selectivity.py`, `scripts/durability/validate_topical_potency_selectivity.py`, `scripts/durability/make_topical_potency_figure.py`, `tests/unit/test_topical_potency_selectivity.py`.
- **Committed Evidence & Visuals:** `docs/durability/data/topical-potency-selectivity-validation.json`, `docs/durability/topical-potency-selectivity-result.md`, `docs/figures/methods/fig16_topical_potency_kit_selectivity.svg`.
- **License Guard:** Zero imports or reads from `src/vitiligo/kinome/` (`CC BY-NC 4.0`) or `src/vitiligo/embeddinggemma/` (`HAI-DEF`). Included cleanly in Apache-2.0 Zenodo snapshots with explicit `ChEMBL 37 (CC BY-SA 3.0)` attribution matching `NOTICE`.

---

## Amendments

None yet.
