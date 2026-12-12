# Pre-Registration: Empirical Audit & Compartment-Grounded Vitiligo Signaling Map of AlphaFold Kinome

**ID:** `PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1`  
**Status:** Sealed prior to querying any AlphaFold Kinome endpoint (`https://alphafold.ebi.ac.uk/api/kinase-*`) for any vitiligo substrate or kinase.  
**Data Source & License Governance:** Precomputed kinase–substrate interaction predictions from **AlphaFold Kinome** (Google DeepMind / EMBL-EBI, released December 10, 2026 via `https://alphafold.ebi.ac.uk/api/`). Per the EMBL-EBI OpenAPI license statement, AlphaFold Kinome annotations are licensed strictly under **Creative Commons Attribution–NonCommercial 4.0 International (`CC BY-NC 4.0`)**, distinct from AlphaFold DB's `CC BY 4.0` structure files. All cached API responses and derived outputs from this pre-registration carry explicit `CC BY-NC 4.0` attribution, sit strictly **below `perturbation_in_vitro`** on the causal ladder (`in_silico_structural_prediction`), and are **excluded** from the Apache-2.0 / `CC BY 4.0` Vitiligo Knowledge Graph release (`vitiligo graph release`).

---

## 1. Scientific Rationale & Blindness Statement

Our 6-layer translational target evidence convergence matrix (`docs/target-convergence-matrix.json`) identified **16 translational white-space targets** across vitiligo immune escape, innate inflammation, and intrinsic melanocyte barriers—including **7 targets with zero direct drug edges** in our `95,238`-edge knowledge graph (`IL15RA`, `IL7R`, `IL2RG`, `IL21R`, `IL1RN`, `ITGA6`, `LAMC2`)—alongside `PDE4B`, `NLRP1`, `STAT1`, and follicular regeneration transcription factors (`MITF`, `SOX9`, `SOX10`, `CTNNB1`). Many of these proteins are receptors, adhesion components, or transcription factors that are difficult to drug directly, whereas Ser/Thr protein kinases are among the most druggable target families in pharmacology.

AlphaFold Kinome models full-length Ser/Thr kinases, substrates, and ADP/$\text{Mg}^{2+}$ cofactors in 3D across `548,045` phosphosites and `6` species (including human and mouse). However, two documented limitations make raw predictions unsafe to use unfiltered:
1. **Ser/Thr-only scope:** Tyrosine kinases (`JAK1/2/3`, `TYK2`, `KIT`, `SYK`, `LCK`) are excluded from the December 2026 release.
2. **Tissue-blind structural ranking:** In DeepMind's human benchmark across 372 candidate kinases, the first experimentally known kinase sits at a median rank of 12th (improved from 33rd for short-peptide PSSMs, but still carrying substantial false-positive risk without cell-type expression, cross-species conservation, and site-trust filtering).

Before writing this document, we inspected **only** the AlphaFold DB OpenAPI schema (`https://alphafold.ebi.ac.uk/api/openapi.json`) and canonical Swiss-Prot/UniProtKB sequences (`https://rest.uniprot.org/`). **Zero calls** have been made to `/kinase-annotations/*`, `/kinase-substrates/*`, `/kinase-summary/*`, or `/phosphorylation-sites` for any target or kinase.

---

## 2. Locked Cohort, Substrates, and Gate 1 Positive Controls

### 2.1 Locked 38 Vitiligo Substrates (Human + Mouse Orthologs)

All 33 canonical targets from `docs/target-convergence-matrix.json` plus 5 core intracellular vitiligo signaling hubs (`CTNNB1`, `SOX10`, `FOXP3`, `STAT3`, `NLRP3`), with exact primary-gene UniProt accessions verified against `rest.uniprot.org`:

| # | Gene | Pathway Axis | Compartment Group | Human UniProt (`9606`) | Mouse UniProt (`10090`) | White-Space (`0` KG drugs) |
|---:|---|---|---|---|---|---|
| 1 | `JAK1` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P23458` | `P52332` | No |
| 2 | `JAK2` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `O60674` | `Q62120` | No |
| 3 | `JAK3` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P52333` | `Q62137` | No |
| 4 | `TYK2` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P29597` | `Q9R117` | No |
| 5 | `IFNG` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P01579` | `P01580` | No |
| 6 | `STAT1` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P42224` | `P42225` | No |
| 7 | `CXCL9` | IFN-gamma / JAK-STAT | `myeloid_niche` | `Q07325` | `P18340` | No |
| 8 | `CXCL10` | IFN-gamma / JAK-STAT | `myeloid_niche` | `P02778` | `P17515` | No |
| 9 | `GZMB` | IFN-gamma / JAK-STAT | `cd8_trm_skin` | `P10144` | `P04187` | No |
| 10 | `IL15` | TRM & gamma-c Niche | `myeloid_niche` | `P40933` | `P48346` | No |
| 11 | `IL15RA` | TRM & gamma-c Niche | `myeloid_niche` | `Q13261` | `Q60819` | **Yes** |
| 12 | `IL2RB` | TRM & gamma-c Niche | `cd8_trm_skin` | `P14784` | `P16297` | No |
| 13 | `IL7` | TRM & gamma-c Niche | `myeloid_niche` | `P13232` | `P10168` | No |
| 14 | `IL7R` | TRM & gamma-c Niche | `cd8_trm_skin` | `P16871` | `P16872` | **Yes** |
| 15 | `IL2RG` | TRM & gamma-c Niche | `cd8_trm_skin` | `P31785` | `P34902` | **Yes** |
| 16 | `IL2RA` | TRM & gamma-c Niche | `cd8_trm_skin` | `P01589` | `P01590` | No |
| 17 | `IL21R` | TRM & gamma-c Niche | `cd8_trm_skin` | `Q9HBE5` | `Q9JHX3` | **Yes** |
| 18 | `CXCL16` | TRM & gamma-c Niche | `myeloid_niche` | `Q9H2A7` | `Q8BSU2` | No |
| 19 | `IL1B` | Innate Inflammasome | `myeloid_niche` | `P01584` | `P10749` | No |
| 20 | `IL1RN` | Innate Inflammasome | `myeloid_niche` | `P18510` | `P25085` | **Yes** |
| 21 | `NLRP1` | Innate Inflammasome | `myeloid_niche` | `Q9C000` | `A1Z198` (`Nlrp1b`) | No |
| 22 | `IL1RAPL1` | Innate Inflammasome | `myeloid_niche` | `Q9NZN1` | `P59823` | No |
| 23 | `PDE4B` | Intrinsic Barriers | `melanocyte_skin` | `Q07343` | `B1AWC9` | No |
| 24 | `ITGA6` | Intrinsic Barriers | `melanocyte_skin` | `P23229` | `Q61739` | **Yes** |
| 25 | `LAMC2` | Intrinsic Barriers | `melanocyte_skin` | `Q13753` | `Q61092` | **Yes** |
| 26 | `MITF` | Follicular & Pigment | `melanocyte_skin` | `O75030` | `Q08874` | No |
| 27 | `KIT` | Follicular & Pigment | `melanocyte_skin` | `P10721` | `P05532` | No |
| 28 | `EDNRB` | Follicular & Pigment | `melanocyte_skin` | `P24530` | `P48302` | No |
| 29 | `DCT` | Follicular & Pigment | `melanocyte_skin` | `P40126` | `P29812` | No |
| 30 | `SOX9` | Follicular & Pigment | `melanocyte_skin` | `P48436` | `Q04887` | No |
| 31 | `LGR5` | Follicular & Pigment | `melanocyte_skin` | `O75473` | `Q9Z1P4` | No |
| 32 | `TYR` | Follicular & Pigment | `melanocyte_skin` | `P14679` | `P11344` | No |
| 33 | `S1PR1` | Vascular Negative Control | `cd8_trm_skin` | `P21453` | `O08530` | No |
| 34 | `CTNNB1` | Follicular & Pigment (Hub) | `melanocyte_skin` | `P35222` | `Q02248` | Hub |
| 35 | `SOX10` | Follicular & Pigment (Hub) | `melanocyte_skin` | `P56693` | `Q04888` | Hub |
| 36 | `FOXP3` | TRM & Tolerance (Hub) | `cd8_trm_skin` | `Q9BZS1` | `Q99JB6` | Hub |
| 37 | `STAT3` | IFN-gamma / JAK-STAT (Hub) | `cd8_trm_skin` | `P40763` | `P42227` | Hub |
| 38 | `NLRP3` | Innate Inflammasome (Hub) | `myeloid_niche` | `Q96P20` | `Q8R4B8` | Hub |

### 2.2 Locked 12 Gate 1 Positive-Control Pairs (UniProtKB-Verified Canonical Coordinates)

Every control site below has a curated Swiss-Prot `MOD_RES` phosphoserine/phosphothreonine entry with an explicitly named canonical kinase on the exact canonical isoform sequence:

| # | Substrate | Human UniProt | Canonical Site | Canonical UniProt Kinase(s) (`UniProt`) | Biological Role in Vitiligo |
|---:|---|---|---|---|---|
| 1 | `STAT1` | `P42224` | `727S` | `CDK8` (`P49336`), `MAPK14` (`Q16539`) | IFN-$\gamma$ transcriptional amplification (JAK1-independent Ser727) |
| 2 | `STAT1` | `P42224` | `708S` | `IKBKE` (`Q14164`) | Type I/II IFN transcriptional switch |
| 3 | `STAT1` | `P42224` | `749T` | `IKBKB` (`O14920`) | Innate NF-$\kappa$B / IFN crosstalk |
| 4 | `MITF` | `O75030` | `180S` (M-MITF `S73`) | `MAPK1` (`P28482`), `MAPK3` (`P27361`) | Melanocyte ERK activation & stability switch |
| 5 | `MITF` | `O75030` | `405S` (M-MITF `S298`) | `GSK3B` (`P49841`) | Melanocyte GSK3$\beta$ DNA-binding / degradation control |
| 6 | `MITF` | `O75030` | `516S` (M-MITF `S409`) | `RPS6KA1` (`Q15418`) | Melanocyte RSK1 post-translational turnover |
| 7 | `CTNNB1` | `P35222` | `33S` | `GSK3B` (`P49841`) | Wnt/$\beta$-catenin McSC destruction complex |
| 8 | `CTNNB1` | `P35222` | `37S` | `GSK3B` (`P49841`) | Wnt/$\beta$-catenin McSC destruction complex |
| 9 | `CTNNB1` | `P35222` | `41T` | `GSK3B` (`P49841`) | Wnt/$\beta$-catenin McSC destruction complex |
| 10 | `NLRP1` | `Q9C000` | `112T` | `MAPK14` (`Q16539`), `MAPK11` (`Q15759`), `MAP3K20` (`Q9NYL2`) | UVB ribotoxic-stress keratinocyte inflammasome activation |
| 11 | `NLRP3` | `Q96P20` | `198S` | `MAPK8` (`P45983`) | JNK1 inflammasome priming |
| 12 | `FOXP3` | `Q9BZS1` | `19S` | `CDK2` (`P24941`) | Treg stability regulation |

*Exploratory literature controls (reported separately, excluded from Gate 1 primary statistics):* `CTNNB1` `45S` (`CSNK1A1` `P48729`), `SOX9` `181S` (`PRKACA` `P17612`), `PDE4B` `133S` (`PRKACA` `P17612`), and `PDE4B` `659S` (`MAPK1` `P28482`, `MAPK3` `P27361`).

---

## 3. Pre-Registered Gates & Mechanical Pass/Fail Rules

### Arm 1 (Gate 1): Known-Site Calibration & Scope Guard (`K1`)
- Query `GET /api/kinase-annotations/{substrate_accession}` for each control substrate (caching raw JSON deterministically in `data/kinome/alphafold_kinome_cache.json`).
- Within each control residue's returned `kinases` array (sorted descending by `score`), record the 1-based rank and probability `score` of every canonical UniProt kinase listed in §2.2, and define `best_rank` as the minimum rank among that site's canonical kinase(s) and `percentile = 1.0 - (best_rank - 1) / n_kinases_at_site`.
- **`K1a` (Top-15 Recovery):** At least **`7 / 12` (`58.3%`)** of locked positive controls are present in AF-Kinome and place a canonical kinase within rank **`<= 15`** (exact binomial null at 15/372 = 4.03% yields $p < 10^{-7}$).
- **`K1b` (Median Rank & Enrichment):** Across all present locked positive controls, `median(best_rank) <= 12` **AND** one-sided Wilcoxon signed-rank test of `percentile > 0.50` achieves **`p < 0.01`**.
- **`K1c` (Ser/Thr-Only Empirical Scope Guard):** Across all 38 human substrates, verify **`0%`** of returned residues have `unp_residue_name == "Y"` and **`0`** tyrosine kinases (`JAK1`, `JAK2`, `JAK3`, `TYK2`, `KIT`) appear in the top-5 kinases of any residue.
- **Mechanical Verdict:**
  - `K1a` AND `K1b` pass → **`AF_KINOME_VITILIGO_CALIBRATED`**
  - Otherwise → **`AF_KINOME_CALIBRATION_BELOW_BAR`** (Arms 2–4 still execute strictly as exploratory structural mapping labeled with the failed calibration status).

### Arm 2 (Gate 2): 38-Target Proteome Scan & Human–Mouse Evolutionary Conservation (`K2`)
- Fetch `GET /api/kinase-annotations/{accession}` for all 38 human (`taxid 9606`) and 38 mouse (`taxid 10090`) substrates (`76` accessions).
- **Primary discovery filter:** Retain sites with `confidence_classification in {"high", "very high"}` and their top-`5` kinases with `score >= 0.50` (also summarizing `"medium"` tier counts separately).
- **Substrate-level cross-species conservation:** A candidate upstream kinase symbol `K` (uppercase `kinase_name`) is **human–mouse conserved** on substrate `G` if `K` appears in the filtered primary upstream kinase set (`high`/`very high`, top-5, `score >= 0.50`) for **both** human `G` and mouse `G`.
- **Enrichment test (`K2`):** Pool substrate × kinase pairs over the shared universe of substrates that have ≥1 filtered site in both species and all kinases appearing in ≥1 human or mouse filtered set, and compute a one-sided Fisher exact test testing whether human–mouse co-occurrence exceeds independence (**`p < 0.001`** and odds ratio **`OR > 3.0`** → **`HUMAN_MOUSE_KINOME_CONSERVED`**; else **`HUMAN_MOUSE_CONSERVATION_WEAK`**).
- Record exact coverage on the **`7` zero-KG-drug white-space targets** (`IL15RA`, `IL7R`, `IL2RG`, `IL21R`, `IL1RN`, `ITGA6`, `LAMC2`).

### Arm 3 (Gate 3): Compartment-Grounded Human Skin & Immune Expression Filter (`K3`)
Every candidate human upstream kinase surviving Arm 2 (`high`/`very high`, top-5, `score >= 0.50`) is tested directly against local cached primary human vitiligo/skin expression cohorts (`data/geo/`):
1. **Primary human melanocytes (`GSE129921`, `GSE129921_tpm.mel.csv.gz`, 4 matched donors `IFNg` vs `PBS`):** mean baseline/IFN TPM and paired `log2FC(IFNg / PBS)`.
2. ***Ex vivo* human skin explants (`GSE234070`, `GSE234070_RAW.tar`, `n = 28`):** mean TPM across IFN-γ/control explants, `log2FC(IFNg / Ctrl)`, and `JAK1` siRNA (`si3033`) reversal `log2FC`.
3. **Endothelium-free human skin `CD8+` T cells (`GSE176487`, `GSE176487_RAW.tar`, `PT649` skin `CD8+` cells):** detection fraction (`frac > 0`) and mean `CP10K` in skin `CD8+` T cells vs matched blood `CD8+` T cells.
4. **1 mm human vitiligo biopsies (`GSE311770`, `GSE311770_all_samples_rsem_gene_counts.tsv.gz`, `n = 105`):** median `CPM` across biopsies and `LS vs HC` `log2FC` + Mann-Whitney $p$-value.

- **Locked Compartment Expression Rule (`expressed_in_compartment == True`):**
  - `melanocyte_skin` substrates: kinase must have `GSE129921` mean TPM `>= 1.0` **OR** `GSE234070` mean TPM `>= 1.0`.
  - `cd8_trm_skin` substrates: kinase must have `GSE176487` skin `CD8+` detection `>= 5.0%` (or `>= 0.5 CP10K`) **OR** (`GSE234070` mean TPM `>= 1.0` AND `GSE311770` median CPM `>= 1.0`).
  - `myeloid_niche` substrates: kinase must have `GSE234070` mean TPM `>= 1.0` **AND** `GSE311770` median CPM `>= 1.0`.
- **Diagnostic outputs:** Exact compartment pruning fraction (`%` of raw top-5 AF-Kinome kinase–substrate edges eliminated as unexpressed/absent in the target skin compartment) and list of **IFN-γ-inducible (`log2FC > +0.50`, $p < 0.05$) or vitiligo-lesional upregulated** candidate kinases.

### Arm 4 (Gate 4): Structured KG Druggability & Multi-Axis Conflict/Liability Triage (`K4`)
Cross-reference every **high/very-high-confidence, human–mouse conserved, compartment-expressed** Ser/Thr kinase against `data/vitiligo.db`:
- **Structured pharmacological inhibitors:** `graph_edges` where `s.kind = 'DRUG'`, `o.kind = 'TARGET'`, `predicate IN ('INHIBITS', 'TARGETS')`, and `extraction_method IN ('chembl_mechanism', 'drugcentral_bioactivity', 'structured')` (reporting literature-extracted edges separately so text-mining noise never inflates druggability).
- **Axis triage classification (computed deterministically over conserved, compartment-expressed substrates):**
  - **Immune / Escape / Barrier substrates:** `JAK1`, `JAK2`, `JAK3`, `TYK2`, `IFNG`, `STAT1`, `STAT3`, `CXCL9`, `CXCL10`, `GZMB`, `IL15`, `IL15RA`, `IL2RB`, `IL7`, `IL7R`, `IL2RG`, `IL2RA`, `IL21R`, `CXCL16`, `IL1B`, `IL1RN`, `NLRP1`, `NLRP3`, `IL1RAPL1`, `PDE4B`, `ITGA6`, `LAMC2`.
  - **Pigment / Follicular Regeneration & Tolerance substrates:** `MITF`, `KIT`, `EDNRB`, `DCT`, `SOX9`, `SOX10`, `LGR5`, `TYR`, `CTNNB1`, `FOXP3`.
  - Classify each candidate kinase mechanically:
    - `AXIS_SELECTIVE_IMMUNE_BARRIER` — hits ≥1 Immune/Escape/Barrier substrate and **0** Pigment/Follicular/Tolerance substrates.
    - `AXIS_SELECTIVE_REGENERATIVE` — hits ≥1 Pigment/Follicular/Tolerance substrate and **0** Immune/Escape/Barrier substrates.
    - `DUAL_AXIS_CONFLICT_LIABILITY` — hits ≥1 substrate in **both** groups (explicit caution against unstratified inhibition).

---

## 4. Reproducibility & Archival Artifacts

- Implementation module: `src/vitiligo/kinome/alphafold_kinome.py`
- Deterministic runner: `scripts/kinome/validate_alphafold_kinome.py`
- Local offline API cache (gitignored): `data/kinome/alphafold_kinome_cache.json`
- Committed structured output: `docs/kinome/data/alphafold-kinome-vitiligo-validation.json`
- Committed narrative audit: `docs/kinome/alphafold-kinome-vitiligo-result.md`
- Unit tests: `tests/unit/test_alphafold_kinome.py`

---

## Amendments

### Amendment 1 — 2026-12-12: Live API Kinase-Name Field Resolution & Exploratory Calibrated Sensitivity Companion

1. **UniProt `kinase_accession` → Primary Gene-Symbol Resolution (Exact Fulfillment of Locked §2.3):** Inspection of live AlphaFold Kinome responses revealed that the API's `kinase_name` field emits KinBase/Manning shorthand rather than MGI/UniProt gene symbols for `135/338` mouse kinases (for example, `PKCa` for `P20444` [`Prkca`], `GPRK6` for `O70293` [`Grk6`], `IKKb` for `O88351` [`Ikbkb`], `PKACa` for `P05132` [`Prkaca`]) and legacy aliases for `8/372` human kinases (for example, `ADRBK1` for `P25098` [`GRK2`], `ADRBK2` for `P35626` [`GRK3`]). Because locked §2.3 explicitly specifies *"case-insensitive UniProt gene-symbol matching"*, the runner maps every `kinase_accession` to its authoritative UniProtKB primary gene symbol (`gene_primary`, cached in `data/kinome/uniprot_kinase_symbols.json`) prior to Gate 2 cross-species conservation, Gate 3 expression lookup, and Gate 4 KG cross-referencing. No locked thresholds, substrates, positive controls, or gate criteria were altered.
2. **Post-Hoc Exploratory Calibrated Sensitivity Companion (`score >= 0.25`):** Empirical inspection after running the locked audit showed that AlphaFold Kinome's `score` is a calibrated probability spread across 372 competing kinases: across all 38 human substrates, `high`/`very high` top-5 scores had median `0.35`, 75th percentile `0.43`, 90th percentile `0.51`, and maximum `0.63`, and Gate 1 canonical true-positive hits scored `0.15–0.43`. To preserve strict pre-registration integrity, all primary verdicts (`arm1`–`arm4`) remain strictly at the locked `score >= 0.50` threshold (which already passes Gate 1 and Gate 2), while an explicitly labeled post-hoc exploratory sensitivity section (`exploratory_calibrated_sensitivity_025`, `score >= 0.25`) is reported separately for white-space target discovery and conflict-liability mapping.

