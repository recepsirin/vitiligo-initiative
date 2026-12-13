# Pre-Registration: Clinical Repurposing, Cross-Axis Kinome Selectivity, and Topical Feasibility Audit of AlphaFold-Kinome Vitiligo Ser/Thr Kinases (`PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1`)

- **Pre-registration ID:** `PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1` (Seal #25)
- **Status:** Locked prior to querying ChEMBL 37 or Open Targets 26.09 for any of the 50 candidate kinases
- **Upstream Input Manifest:** Strictly locked to the `50` conserved human–mouse, human-skin/immune-compartment-expressed Ser/Thr kinases identified in Seal #24 ([`alphafold-kinome-vitiligo-validation.json`](data/alphafold-kinome-vitiligo-validation.json))
- **Primary External Sources:** ChEMBL 37 REST API (`https://www.ebi.ac.uk/chembl/api/data/`, **CC BY-SA 3.0**), Open Targets Platform `26.09` GraphQL API (`https://api.platform.opentargets.org/api/v4/graphql`), and local ClinicalTrials.gov/ICTRP trial registry (`data/vitiligo.db`, `trials` table, `1,050` registered vitiligo trials)
- **License & Causal-Ladder Boundary:** Because the 50-kinase target set originates from AlphaFold Kinome (`CC BY-NC 4.0`) and bioactivity/clinical annotations originate from ChEMBL 37 (`CC BY-SA 3.0`), all Seal #25 caches and outputs remain strictly outside the Apache-2.0 / `CC BY 4.0` Knowledge Graph and Zenodo releases. Every candidate sits strictly **below `perturbation_in_vitro`** (`in_silico_repurposing_hypothesis`) and requires wet-lab validation in primary human melanocytes / *ex vivo* human skin explants (`VAL-DOSSIER-2026-V1`).

---

## 1. Scientific Rationale

Seal #24 (`PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1`) calibrated AlphaFold Kinome (`7/12` canonical Ser/Thr controls in top-15, $p = 1.10 \times 10^{-7}$), proved strong human–mouse evolutionary conservation (`OR = 52.82`, $p = 1.79 \times 10^{-11}$ at `>= 0.50`; `OR = 34.30`, $p = 3.09 \times 10^{-78}$ at `>= 0.25`), pruned non-skin false positives (`GRK1`, `GRK4`, `PRKCG`, `CAMK2A/B`, `PAK5`, melanocyte `PRKCQ`), and exposed a striking pharmacological gap inside our vitiligo-scoped Knowledge Graph (`data/vitiligo.db`): only **`4/50` (`8.0%`)** of the conserved skin-expressed vitiligo Ser/Thr kinases (`CHUK`, `IKBKB`, `MAPK3`, `PRKAA2`) currently carry structured ChEMBL/DrugCentral inhibitors in the local KG.

A naive kinase repurposing screen fails in dermatology for three predictable reasons:
1. **Oncology toxicity trap:** Many clinical Ser/Thr kinase inhibitors (`PLK1`, `ATR`, `MAPK3`, multi-kinase VEGFR/RAF inhibitors) are cytotoxic antineoplastics completely unsuitable for a chronic non-fatal skin disease.
2. **Transdermal delivery barrier:** Compounds violating skin-permeation physicochemical bounds (`MW > 500 Da`, extreme hydrophilicity or lipophilicity, high polar surface area) cannot easily achieve localized topical skin exposure without systemic toxicity.
3. **Cross-axis polypharmacology conflict:** A kinase inhibitor marketed against a clean `AXIS_SELECTIVE_IMMUNE_BARRIER` kinase (e.g., `MAPK14`, `IKBKB`, `IKBKE`, `PRKD1/2`) may potently cross-inhibit a `DUAL_AXIS_CONFLICT_LIABILITY` or melanocyte `AXIS_SELECTIVE_REGENERATIVE` kinase (`GSK3B`, `CSNK1A1/D/E`, `PAK1–4`, `GRK2/5/6`) within `10x` potency, risking unintended pigment/McSC impairment or `S1PR1`-coupled vascular pleiotropy.

This pre-registered audit systematically screens all `50` locked kinases against ChEMBL 37 and Open Targets 26.09 with explicit, locked oncology-exclusion, topical-feasibility, vitiligo-novelty, and 50-kinase cross-axis selectivity gates.

---

## 2. Locked Input Manifest (50 Conserved Skin-Expressed Human Ser/Thr Kinases)

Inherited verbatim from Seal #24 (`exploratory_calibrated_sensitivity_025.druggability_and_conflicts.kinase_triage_ledger`):

- **`AXIS_SELECTIVE_IMMUNE_BARRIER` (`9`):** `IKBKB` (`O14920`), `IKBKE` (`Q14164`), `MAPK1` (`P28482`), `MAPK3` (`P27361`), `MAPK14` (`Q16539`), `NEK7` (`Q8TDX7`), `PDPK1` (`O15530`), `PRKD1` (`Q15139`), `PRKD2` (`Q9BZL6`)
- **`AXIS_SELECTIVE_REGENERATIVE` (`26`):** `ATR` (`Q13535`), `CSNK1A1` (`P48729`), `CSNK1D` (`P48730`), `CSNK1E` (`P49674`), `CSNK2A1` (`P68400`), `GAK` (`O14976`), `GRK2` (`P25098`), `GRK3` (`P35626`), `GRK5` (`P34947`), `GRK6` (`P43250`), `GSK3A` (`P49840`), `GSK3B` (`P49841`), `MAP3K8` (`P41279`), `NEK2` (`P51955`), `PAK1` (`Q13153`), `PAK2` (`Q13177`), `PAK3` (`O75914`), `PAK4` (`O96013`), `PRKAA2` (`P54646`), `PRKCD` (`Q05655`), `PRKDC` (`P78527`), `PRKG1` (`Q13976`), `ROCK1` (`Q13464`), `ROCK2` (`O75116`), `RPS6KA3` (`P51812`), `ULK1` (`O75385`)
- **`DUAL_AXIS_CONFLICT_LIABILITY` (`15`):** `CHUK` (`O15111`), `MAPK13` (`O15264`), `NEK6` (`Q9HC98`), `PLK1` (`P53350`), `PLK2` (`Q9NYY3`), `PLK3` (`Q9H4B4`), `PRKAA1` (`Q13131`), `PRKACA` (`P17612`), `PRKACB` (`P22694`), `PRKCA` (`P17252`), `PRKCB` (`P05771`), `PRKCI` (`P41743`), `PRKCZ` (`Q05513`), `RPS6KA2` (`Q15349`), `TBK1` (`Q9UHD2`)
- **Sub-flag — `S1PR1` Vascular-Negative-Control Family (`4`):** `GRK2`, `GRK3`, `GRK5`, `GRK6`
- **Sub-flag — Zero-KG White-Space Target Bridge Kinases (`3`):** `PRKCA` (`IL2RG`, `ITGA6`), `PRKCB` (`IL2RG`), `PRKAA1` (`IL7R`)

---

## 3. Locked Four-Arm Protocol & Mechanical Decision Gates

### Arm 1 (`R1`): Global Clinical Pharmacology & Chemical-Probe Inventory
1. Resolve each of the `50` UniProt accessions to its exact human single-protein ChEMBL 37 target (`target_type = SINGLE PROTEIN`, `organism = Homo sapiens`) and human Ensembl ID (for Open Targets `26.09`).
2. Extract all clinical or approved (`max_phase >= 2.0`) small-molecule drugs (`molecule_type = Small molecule`) linked to any of the `50` kinases via:
   - **Track A (Curated Mechanism):** ChEMBL 37 `mechanism.json` (`direct_interaction = 1`) and Open Targets `26.09` `drugAndClinicalCandidates` (`maxClinicalStage IN {PHASE_2, PHASE_3, APPROVAL}`). Record `action_type` explicitly and separate inhibitors (`INHIBITOR`, `ANTAGONIST`, `BLOCKER`, `NEGATIVE MODULATOR`, `NEGATIVE ALLOSTERIC MODULATOR`) from activators/agonists (`ACTIVATOR`, `AGONIST`, `POSITIVE MODULATOR`) so opposite-sign mechanisms are never conflated.
   - **Track B (Potent Biochemical Repurposing):** ChEMBL 37 `activity.json` (`assay_type = B`, `standard_type IN {IC50, Ki, Kd}`, `pchembl_value >= 6.5` [$\le 316$ nM], exact `=`) across all clinical/approved small molecules (`max_phase >= 2.0`), aggregated per `(molecule_chembl_id, target_chembl_id)` by median `pchembl_value` across replicate assays (`>= 1` measurement).
3. Extract Open Targets `26.09` high-quality preclinical tool compounds (`chemicalProbes` with `isHighQuality == true`) and target-level `tractability` / `safetyLiabilities`.
4. **Gate `R1` Mechanical Rule:**
   - **`KINOME_CLINICAL_REPURPOSING_GAP_CONFIRMED`** (`R1_PASS`) iff `>= 15 / 50` (`>= 30%`) of the locked kinases have `>= 1` Phase $\ge 2$ small-molecule inhibitor (Track A or Track B) — representing a `>= 3.75x` expansion over the local vitiligo KG baseline (`4/50`) — **and** `>= 3 / 9` `AXIS_SELECTIVE_IMMUNE_BARRIER` kinases have `>= 1` Phase $\ge 2$ inhibitor.
   - Otherwise: **`KINOME_CLINICAL_COVERAGE_SPARSE`**.

### Arm 2 (`R2`): Vitiligo Safety, Oncology-Liability, Topical-Feasibility, & Novelty Triage
Every Phase $\ge 2$ small-molecule inhibitor from Arm 1 is mechanically classified on three orthogonal axes:
1. **Dermatology Safety Class (locked rules on ChEMBL `withdrawn_flag`, `atc_classifications`, and `drug_indication` with `max_phase_for_ind >= 2.0`):**
   - **`WITHDRAWN_DISQUALIFIED`:** `withdrawn_flag == True`.
   - **`ONCOLOGY_ONLY_HIGH_LIABILITY`:** Not withdrawn, AND either (a) `>= 1` ATC code starts with `L01` (antineoplastic) with `0` non-oncology Phase $\ge 2$ indications, OR (b) `>= 80%` of Phase $\ge 2$ indications match oncology keywords (`cancer`, `carcinoma`, `leukemia`, `leukaemia`, `lymphoma`, `melanoma`, `myeloma`, `sarcoma`, `tumor`, `tumour`, `neoplasm`, `glioma`, `glioblastoma`, `mesothelioma`, `neuroblastoma`, `blast`, `metastatic`, `malignant`, `solid tumor`, `myelodysplastic`, `myeloproliferative`, `polycythemia`, `carcinoid`, `adenoma`) with `0` non-oncology autoimmune/inflammatory/dermatologic/fibrotic/metabolic/CNS/cardiovascular/ophthalmic indications.
   - **`NON_ONCOLOGY_DERM_VIABLE`:** Not withdrawn, AND has `>= 1` non-oncology Phase $\ge 2$ clinical indication (or `topical == True` for a non-oncology indication), OR has no oncology indications at all (`0%` oncology).
   - *(All drugs with `black_box_warning == 1` are retained with an explicit `black_box_warning: true` flag so no boxed-warning liability is hidden.)*
2. **Topical Delivery Feasibility Class (locked Bos–Meinardi 500 Da & skin-permeation rules on ChEMBL `molecule_properties`):**
   - **`TOPICAL_APPROVED_OR_FORMULATED`:** ChEMBL `topical == True`.
   - **`TOPICAL_PHYSCHEM_FEASIBLE`:** Not already topical, and `full_mwt <= 500.0`, `0.5 <= alogp <= 4.5`, `psa <= 120.0`, and `hbd <= 5`.
   - **`SYSTEMIC_HEAVY_OR_POLAR`:** Fails any of the above physicochemical bounds (or lacks properties).
3. **Vitiligo Registry Novelty (`data/vitiligo.db`, `trials` table):**
   - Match drug `pref_name` (case-insensitive word-boundary search across `interventions` and `title` of all `1,050` registered vitiligo trials). Label **`ALREADY_IN_VITILIGO_TRIALS`** vs. **`NOVEL_FOR_VITILIGO`**.
4. **Gate `R2` Mechanical Rule:**
   - **`NON_ONCOLOGY_TOPICAL_CANDIDATES_IDENTIFIED`** (`R2_PASS`) iff `>= 5` distinct `NON_ONCOLOGY_DERM_VIABLE`, `NOVEL_FOR_VITILIGO` Phase $\ge 2$ small-molecule inhibitors qualify as `TOPICAL_APPROVED_OR_FORMULATED` or `TOPICAL_PHYSCHEM_FEASIBLE`.
   - Otherwise: **`FEW_TOPICAL_NON_ONCOLOGY_CANDIDATES`**.

### Arm 3 (`R3`): 50-Kinase Cross-Axis Polypharmacology & Selectivity Audit
For every `NON_ONCOLOGY_DERM_VIABLE` small-molecule inhibitor passing Arm 2 (plus top Track A inhibitors across all 50 kinases), construct its complete **50-kinase ChEMBL 37 potency vector** (`median pChEMBL >= 6.5` across all `50` locked targets, plus curated Track A targets). Define a kinase target as **co-engaged** if it is a curated Track A target OR has `median pChEMBL >= 6.5` **and** sits within `1.0` pChEMBL unit (`<= 10x` IC50/Ki/Kd) of the drug's peak potency across the 50-kinase panel. Classify each drug mechanically:
1. **`CLEAN_AXIS_SELECTIVE_IMMUNE`:** Co-engages `>= 1` `AXIS_SELECTIVE_IMMUNE_BARRIER` kinase and `0` `AXIS_SELECTIVE_REGENERATIVE`, `0` `DUAL_AXIS_CONFLICT_LIABILITY`, and `0` `GRK2/3/5/6` (`S1PR1`) kinases.
2. **`CLEAN_AXIS_SELECTIVE_REGENERATIVE`:** Co-engages `>= 1` `AXIS_SELECTIVE_REGENERATIVE` kinase (`0` `GRK2/3/5/6`, `0` immune, `0` dual-axis conflict).
3. **`VASCULAR_GRK_S1PR1_PLEIOTROPY`:** Co-engages any of `GRK2`, `GRK3`, `GRK5`, `GRK6` (Seal #24 vascular negative-control family).
4. **`POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT`:** Co-engages `>= 1` `DUAL_AXIS_CONFLICT_LIABILITY` kinase OR simultaneously co-engages both immune/barrier and melanocyte-regenerative kinases.

**Gate `R3` Mechanical Rule:**
- Compute the **off-target conflict reclassification rate** among `NON_ONCOLOGY_DERM_VIABLE` drugs whose primary/peak hit is an `AXIS_SELECTIVE_IMMUNE_BARRIER` kinase.
- **`CLEAN_AXIS_SELECTIVE_PORTFOLIO_FOUND`** (`R3_PASS`) iff `>= 3` distinct `NON_ONCOLOGY_DERM_VIABLE`, topically feasible/approved, `NOVEL_FOR_VITILIGO` drugs achieve **`CLEAN_AXIS_SELECTIVE_IMMUNE`**, AND `>= 1` achieves **`CLEAN_AXIS_SELECTIVE_REGENERATIVE`**.
- Otherwise: **`SELECTIVITY_CONFLICTS_LIMIT_PORTFOLIO`**.

### Arm 4 (`R4`): Preclinical Assay-Cascade Pairing & Safety-Liability Matrix
Pair every high-priority kinase (all `9` `AXIS_SELECTIVE_IMMUNE_BARRIER` kinases, the `3` white-space bridge kinases `PRKCA`/`PRKCB`/`PRKAA1`, and top `AXIS_SELECTIVE_REGENERATIVE` hubs `CSNK1A1/D/E`, `GSK3B`, `ROCK1/2`, `GRK2`) with:
- Its top ranked non-oncology clinical inhibitor(s) (with potency, selectivity class, topical class, and boxed-warning status),
- Its Open Targets `26.09` validated high-quality chemical probe(s) (`isHighQuality == true`) for immediate *in vitro* HEM / *ex vivo* explant validation (`VAL-DOSSIER-2026-V1`),
- Explicit Open Targets `26.09` target-level `safetyLiabilities` summary.

---

## 4. Planned Outputs & Reproducibility
- Implementation: `src/vitiligo/kinome/chembl_repurposing.py`
- Deterministic CLI runner: `scripts/kinome/validate_kinome_repurposing.py` (with `--offline` strict cache verification)
- Local gitignored API cache: `data/kinome/chembl_ot_repurposing_cache.json`
- Committed structured JSON: `docs/kinome/data/kinome-chembl-repurposing-validation.json`
- Committed Markdown audit: `docs/kinome/kinome-chembl-repurposing-result.md`
- Unit tests: `tests/unit/test_kinome_repurposing.py`

---

## Amendments

### Amendment 1 — 2026-12-13: Local Trials Schema Alignment & Post-Hoc `Zero-Onc` Dermatology Safety Tier

1. **Vitiligo-Scoped Local Trials Query (Exact Fulfillment of Locked §3 Arm 2 Filter C):** The local `data/vitiligo.db` `trials` table stores `5,038` multi-registry records (`source_id`, `brief_title`, `official_title`, `conditions`, `interventions`) including comparator dermatology/literature records (`2,254` explicitly mentioning `vitiligo`). The novelty cross-check scopes strictly to rows containing `vitiligo` in `conditions`, `brief_title`, or `official_title`.
2. **Post-Hoc `strict_zero_oncology_verified` (`Zero-Onc`) Transparency Flag:** Retaining all locked Arm 1–3 gate rules untouched (`R1`, `R2`, `R3`), manual review of the `33` Arm 2–3 passing drugs identified several mixed-oncology drugs (`L01` antineoplastics with 1–2 exploratory non-oncology Phase 2 trials, e.g., `DASATINIB`, `MIRDAMETINIB`, plus drugs with missed neoplasia synonyms `metastasis`/`myelofibrosis`/`thymoma`/`pheochromocytoma`) and drugs with empty ChEMBL `drug_indication` tables (`RAVOXERTINIB`, `CANERTINIB`, `CC-115`). To prevent oncology toxicity leakage into dermatology shortlists without altering locked primary verdicts, every drug now carries an additive `strict_zero_oncology_verified` (`Zero-Onc`: non-`L01`, `0` oncology indications, `>= 1` non-oncology Phase $\ge 2$ indication) badge alongside explicit `Mixed-Onc-Caution` and `Ind-Unannotated` flags.

