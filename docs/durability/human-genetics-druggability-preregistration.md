# Pre-Registration: Human Genetics Causal Validation, `gnomAD` Constraint, Directional `Zero-Onc` Repurposing, & ClinicalTrials.gov Human Safety Audit of Vitiligo Niche Circuits

- **Protocol ID:** `PREREG-HUMAN-GENETICS-DRUGGABILITY-SAFETY-NICHE-2026-V1`
- **Seal Number:** `#31` (`Apache-2.0`; 100% public Open Targets Platform `26.09` [CC0], ClinicalTrials.gov v2 [Public Domain], HGNC, local `vitiligo.db`, and Seal #30; zero `CC BY-NC` AlphaFold Kinome or `HAI-DEF` EmbeddingGemma dependencies)
- **Date Sealed:** `2026-12-20` (cryptographically hashed in `forecasts/human-genetics-druggability-preregistration.sha256` strictly prior to querying Open Targets or ClinicalTrials.gov for any target gene or drug candidate)

---

## 1. Scientific Rationale

Seal #30 (`PREREG-SPATIAL-LR-JAK1-ESCAPE-NICHE-2026-V1`) mapped `32` canonical cell–cell signaling circuits across `7` orthogonal human vitiligo cohorts, revealing (a) **cell-autonomous melanocyte receptor blindness under `IFN-γ`** (`CDH1`, `KIT`, `MET`, `EDNRB`, and `FZD1` suppressed in `4/4` donors despite rising suction-blister `SCF`/`HGF` ligands) and (b) **`11` supported zero-trial clinical white-space circuits** (`6` single-timepoint `JAK1`-escape axes + `5` melanocyte trophic/adhesion deficit axes), complementing the `7` zero-KG-drug targets from our `33`-target convergence matrix.

Translating transcriptomic and spatial white-space circuits into preclinical or clinical prioritization requires answering four orthogonal human-evidence questions:
1. **Human Causal Genetics:** Do human germline mutations in the melanocyte receptors stripped by `IFN-γ` directly cause human hypopigmentation/depigmentation, and which immune/escape axes carry human vitiligo or pan-autoimmune GWAS support?
2. **Genetic Constraint & Delivery Mode (`gnomAD` `LOEUF`):** Which `JAK1`-escape circuits are evolutionarily tolerant of human loss-of-function (`LOEUF >= 0.60`, permitting systemic or topical blockade) versus heavily constrained (`LOEUF < 0.60`, mandating skin-localized/topical delivery or stabilization rather than systemic inhibition)?
3. **Directional `Zero-Onc` Repurposing & Wrong-Direction Guard:** Which zero-trial `JAK1`-escape circuits already have FDA-approved or Phase $\ge 2$ **non-oncology, non-withdrawn, correct-direction antagonists/inhibitors**, while mechanically blocking wrong-direction antagonists on melanocyte trophic receptors (`KIT`, `EDNRB`, `MET`, `FZD1`) that risk exacerbating depigmentation?
4. **Posted ClinicalTrials.gov Human Safety:** What are the real-world posted human serious adverse event (SAE), hepatotoxicity, infection, and **vitiligo/hypopigmentation adverse-event** rates for top discovered `Zero-Onc` candidates versus locked wrong-direction positive controls?

---

## 2. Locked 78-Gene Translational Universe & Mutually Exclusive Functional Partition

Exact union of Seal #30's `59` L–R genes and the 6-layer convergence matrix's `33` canonical targets (`78/78` mapped to authoritative Ensembl IDs via `data/geo/hgnc_complete_set.txt` prior to sealing), partitioned a priori into 4 disjoint classes:

| Class | Count | Locked HGNC Gene Symbols |
|---|---:|---|
| **Class 1 (`Trophic_Adhesion_Pigment`)** | `23` | `CDH1, COL4A1, DCT, DDR1, DKK1, EDN1, EDN3, EDNRB, FZD1, HGF, ITGA6, ITGB4, KIT, KITLG, LAMA3, LAMC2, LGR5, LRP6, MET, MITF, SOX9, TYR, WNT5A` |
| **Class 2 (`Immune_Effector_Escape`)** | `34` | `CCL5, CCR5, CD74, CSF1, CSF1R, CXCL10, CXCL11, CXCL12, CXCL16, CXCL9, CXCR3, CXCR4, CXCR6, GZMB, IFNG, IFNGR1, IL15, IL15RA, IL1A, IL1B, IL1R1, IL1RAPL1, IL1RN, IL21R, IL2RA, IL2RB, IL2RG, IL7, IL7R, MIF, NLRP1, PDE4B, TNF, TNFRSF1A` |
| **Class 3 (`Checkpoint_Regulatory`)** | `11` | `CD274, CD86, CTLA4, HAVCR2, LGALS9, NECTIN2, PDCD1, PDCD1LG2, TGFB1, TGFBR1, TIGIT` |
| **Class 4 (`JAK_STAT_Vascular_Ctrl`)** | `10` | `DLL4, JAK1, JAK2, JAK3, KDR, NOTCH1, S1PR1, STAT1, TYK2, VEGFA` |

**Locked Target Sets for Directional Repurposing (Arm 3):**
- **`ANTAGONIZE` White-Space Targets (`16` unique genes from Seal #30's `6` `JAK1`-escape zero-trial circuits + zero-KG-drug immune matrix targets):** `CXCL9, CXCR3, CCL5, CCR5, CXCL12, CXCR4, MIF, CD74, CSF1, CSF1R, IFNG, IFNGR1, IL15RA, IL7R, IL2RG, IL21R` (plus reference `IL1B, IL1R1, IL1RN, PDE4B` tracked for benchmarking).
- **`PROTECT_OR_AGONIZE` Melanocyte Deficit Targets (`10` unique genes from Seal #30's `5` trophic/adhesion deficit circuits + receptor-blindness `MET`):** `KITLG, KIT, EDN1, EDN3, EDNRB, WNT5A, FZD1, CDH1, HGF, MET`.

---

## 3. Locked Query Rules & Statistical Definitions

1. **Arm 1 — Human Causal Genetics (`Open Targets Platform 26.09`):**
   - For each of the `78` Ensembl IDs, query `associatedDiseases(page: {index: 0, size: 100})` extracting per-disease `datasourceScores`.
   - **Mendelian Pigmentation Hit:** Any disease with curated Mendelian genetic evidence (`eva`, `gene2phenotype`, `orphanet`, `genomics_england`, or `clingen` score `>= 0.20`) whose disease name matches `piebald|waardenburg|albinism|hypopigmentation|depigmentation|vitiligo|pigmentation|tietz|albinoid|melanocyte`.
   - **Vitiligo & Pan-Autoimmune GWAS Hit:** Any disease with `gwas_credible_sets` score `>= 0.20` matching Vitiligo (`EFO_0004208` or `"vitiligo"`) OR related human autoimmune traits (`type 1 diabetes|rheumatoid arthritis|systemic lupus erythematosus|psoriasis|autoimmune thyroid|graves|hashimoto|inflammatory bowel|ulcerative colitis|crohn|alopecia areata|celiac|multiple sclerosis|sjogren`).
2. **Arm 2 — Human `gnomAD` Constraint (`LOEUF`) & Target Safety Liabilities (`Open Targets 26.09`):**
   - Extract `geneticConstraint` where `constraintType == "lof"` -> `oeUpper` (`LOEUF`).
   - Extract `safetyLiabilities` (count + organ systems), `isEssential`, and `mousePhenotypes` (flagging preweaning/embryonic lethality vs. pigmentation/immune phenotypes).
   - Compare `LOEUF` between **Class 1 (`Trophic_Adhesion_Pigment`)** and **Class 2 (`Immune_Effector_Escape`)** via one-sided Mann-Whitney U (`Class 1 < Class 2`, i.e., stronger evolutionary constraint on trophic/adhesion genes).
   - Define **LOF-Tolerant Systemic-Safe Band:** `LOEUF >= 0.60` AND `isEssential != True` AND zero embryonic/preweaning lethal MGI phenotype.
3. **Arm 3 — Directional `Zero-Onc` Clinical Repurposing & Wrong-Direction Guard (`Open Targets 26.09`):**
   - Query `drugAndClinicalCandidates` (`maxClinicalStage` in `PHASE_2`, `PHASE_2_3`, `PHASE_3`, `APPROVAL`) for all `ANTAGONIZE` and `PROTECT_OR_AGONIZE` targets.
   - **Withdrawn Filter:** Exclude drugs with any `drugWarnings` entry having `warningType == "Withdrawn"`.
   - **Strict `Zero-Onc` Filter:** Classify a drug as `ONCOLOGY_ONLY` (excluded) if every associated disease in `diseases` belongs exclusively to neoplasm/cancer therapeutic areas (`MONDO_0045024`, `"cancer or benign tumor"`, `"neoplasm"`, `"carcinoma"`, `"leukemia"`, `"lymphoma"`, `"melanoma"`, `"myeloma"`, `"sarcoma"`, `"tumor"`) with zero non-oncology indications.
   - **Directional Pharmacology Guard:** Parse `mechanismsOfAction.rows[].actionType` targeting the gene:
     - `ANTAGONIZE` targets accept `INHIBITOR`, `ANTAGONIST`, `BLOCKER`, `NEGATIVE ALLOSTERIC MODULATOR`, `NEGATIVE MODULATOR`, `ANTISENSE INHIBITOR`, `RNAI INHIBITOR`, `DEGRADER`; reject `AGONIST` / `ACTIVATOR`.
     - `PROTECT_OR_AGONIZE` targets accept `AGONIST`, `ACTIVATOR`, `POSITIVE ALLOSTERIC MODULATOR`, `POSITIVE MODULATOR`; mechanically flag every `INHIBITOR` / `ANTAGONIST` / `BLOCKER` as **`WRONG_DIRECTION_DEPIGMENTATION_RISK`**.
4. **Arm 4 — ClinicalTrials.gov v2 Posted Human Adverse-Event Audit:**
   - Deterministically select up to the top `10` unique `Zero-Onc` correct-direction repurposing candidates from Arm 3 (sorted strictly by `APPROVAL > PHASE_3 > PHASE_2`, then higher target `LOEUF`, then alphabetical drug name; zero manual cherry-picking) plus `2` locked wrong-direction positive-control antagonists (`imatinib` [`KIT`], `bosentan` [`EDNRB`]).
   - Query `https://clinicaltrials.gov/api/v2/studies?query.intr=<drug>&filter.advanced=AREA[HasResults]true&pageSize=25` for posted interventional trials, aggregating active-arm exposures (`numAtRisk`), serious AE subjects (`SAE`), hepatotoxicity/LFT terms, serious infection terms, and **exact pigment/vitiligo AE terms** (`vitiligo`, `hypopigmentation`, `skin hypopigmentation`, `depigmentation`, `leukoderma`, `skin depigmentation`).
5. **Arm 5 — Unified 5-Tier Actionable Delivery & Preclinical Decision Matrix:**
   - Assign each of the `11` Seal #30 white-space circuits + `7` zero-KG-drug matrix targets deterministically to:
     - `TIER_1_SYSTEMIC_OR_TOPICAL_REPURPOSABLE_ESCAPE`: `ANTAGONIZE` white-space circuit with `>= 1` `Zero-Onc` Phase $\ge 2$/Approved drug AND `LOEUF >= 0.60` (LOF-tolerant).
     - `TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`: `ANTAGONIZE` white-space circuit with `>= 1` `Zero-Onc` drug (or chemical probe) BUT `LOEUF < 0.60` or `safetyLiabilities > 0` / essential organ liability.
     - `TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`: `PROTECT_OR_AGONIZE` melanocyte receptor-blindness circuit (antagonists strictly blocked; requires upstream `IFN-γ` protection or pathway agonism/stabilization).
     - `TIER_4_NOVEL_DISCOVERY_NO_CLINICAL_DRUG`: `ANTAGONIZE` white-space circuit with `0` `Zero-Onc` Phase $\ge 2$ drugs (chemical probe / de novo target).

---

## 4. Pre-Registered Pass/Fail Gates (`G1a–G5`)

| Gate | Scope | Strict Pass Criterion | Fail / Stop Classification |
|---|---|---|---|
| **G1a** | Mendelian Pigmentation Anchor (Class 1 vs Class 2) | Class 1 carries **`>= 4` Mendelian human pigmentation/depigmentation genes** (including `>= 2` Seal #30 receptor-blindness genes/ligands) AND one-sided Fisher **$p < 0.01$** over Class 2. | `MENDELIAN_PIGMENT_ENRICHMENT_WEAK` |
| **G1b** | Human Autoimmune GWAS Anchor (Classes 2+3 vs Class 1) | Classes 2+3 carry **`>= 15` autoimmune GWAS genes** (`gwas_credible_sets >= 0.20`) AND one-sided Fisher **$p < 0.05$** over Class 1. | `AUTOIMMUNE_GWAS_ENRICHMENT_WEAK` |
| **G2** | Human `gnomAD` `LOEUF` Constraint Stratification | `median_LOEUF(Class 1) < median_LOEUF(Class 2)` with one-sided Mann-Whitney **$p < 0.01$** AND **`>= 5` Class 2 immune/escape genes** satisfy the LOF-tolerant systemic-safe band (`LOEUF >= 0.60`, non-essential, non-lethal MGI). | `GENETIC_CONSTRAINT_STRATIFICATION_WEAK` |
| **G3** | Directional `Zero-Onc` Repurposing & Wrong-Direction Guard | Surfaces **`>= 3` distinct `Zero-Onc` correct-direction Phase $\ge 2$/Approved drugs** for zero-trial `JAK1`-escape circuits AND mechanically blocks **`>= 3` wrong-direction antagonists** on melanocyte trophic receptors (`KIT`, `EDNRB`, `MET`). | `DIRECTIONAL_REPURPOSING_GAP_FAIL` |
| **G4** | ClinicalTrials.gov v2 Posted Human Safety Audit | Extracts posted human AE tables (`N_active >= 100` each) for **`>= 3` `Zero-Onc` escape-axis repurposing candidates** and audits vitiligo/hypopigmentation AEs transparently alongside locked positive controls (`imatinib`, `bosentan`). | `CTGOV_HUMAN_SAFETY_UNDERPOWERED` |
| **G5** | Unified 5-Tier Actionable Delivery Matrix | Identifies **`>= 2` Tier-1/Tier-2 actionable `JAK1`-escape repurposing circuits** (backed by `Zero-Onc` clinical drugs + CT.gov posted safety) AND **`>= 3` Tier-3 trophic-stabilization circuits** with Mendelian human depigmentation proof and `NO_ANTAGONIST` guards. | `ACTIONABLE_PORTFOLIO_UNDERPOWERED` |

---

## 5. License Hygiene & Reporting Commitments

- All data come exclusively from public CC0 / CC BY-SA 3.0 / Public Domain sources (Open Targets `26.09`, ClinicalTrials.gov v2, HGNC, Apache-2.0 local `vitiligo.db` & Seal #30). Zero `CC BY-NC` Kinome or `HAI-DEF` EmbeddingGemma imports.
- All outputs are saved under `docs/durability/data/human-genetics-druggability-validation.json`, `docs/durability/human-genetics-druggability-result.md`, and `docs/figures/methods/fig15_human_genetics_druggability_safety.svg`.
- Every passing and failing gate, safety warning, and clinical depigmentation AE will be reported verbatim without post-hoc filtering.

---

## Amendments

### Amendment 1 (`2026-12-20`) — Open Targets `PHASE_4` Stage Enum Fix & Cross-Target Melanocyte-Receptor Polypharmacology Safety Flag

1. **Enum Bug Fix (`PHASE_4`):** Open Targets `26.09` encodes post-marketing Phase 4 studies on `drugAndClinicalCandidates.rows[].maxClinicalStage` as `"PHASE_4"` (distinct from `"APPROVAL"`, e.g. FDA-approved `MARAVIROC` on `CCR5`). Added `"PHASE_4"` to `ELIGIBLE_STAGES` (`PHASE_2`, `PHASE_2_3`, `PHASE_3`, `PHASE_4`, `APPROVAL`) so Phase 4 / FDA-approved drugs are not dropped by the Phase $\ge 2$ filter.
2. **Cross-Target Melanocyte Depigmentation Polypharmacology Flag (`off_target_melanocyte_hits`):** Added a deterministic safety cross-check flagging any `ANTAGONIZE` escape drug whose Open Targets `mechanismsOfAction` simultaneously inhibits a blocked `PROTECT_OR_AGONIZE` melanocyte receptor (`KIT`, `EDNRB`, `MET`, `FZD1`, `CDH1`) — mechanically catching multi-kinase `CSF1R`/`KIT` inhibitors (`PAZOPANIB`, `VATALANIB`, `LINIFANIB`, `SERALUTINIB`) whose clinical depigmentation risk was independently corroborated by Arm 4 (`152` posted CT.gov skin hypopigmentation events on `PAZOPANIB`, `1` vitiligo event on `VATALANIB`). All locked `G1a–G5` thresholds remain strictly untouched (`G2` honest miss preserved verbatim).

