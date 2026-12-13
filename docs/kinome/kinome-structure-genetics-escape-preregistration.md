# Pre-Registration: 3D AlphaFold Structural Accessibility, Human/Mouse Genetic Constraint, & Causal JAK1-Escape Persistence of Vitiligo Ser/Thr Kinome Leads (`PREREG-KINOME-STRUCTURE-GENETICS-ESCAPE-2026-V1`)

- **Pre-registration ID:** `PREREG-KINOME-STRUCTURE-GENETICS-ESCAPE-2026-V1`
- **Seal Number:** 27 (3rd follow-up to Seals #24–#26; strictly segregated `CC BY-NC 4.0 / CC BY-SA 3.0` non-commercial companion)
- **Date Sealed:** 2026-12-13 (UTC) — sealed **prior** to querying AlphaFold DB v6 3D PDB coordinates, Open Targets `26.09` `geneticConstraint`/`mousePhenotypes`/`associatedDiseases` for any of the `50` conserved kinases, or inspecting `GSE234070` `si3033` `JAK1`-siRNA reversal or `GSE311770` `LS`/`PL`/`NL`/`HC` expression for any of the `50` kinases.
- **License & Causal-Ladder Boundary:** Upstream structural predictions derive from EMBL-EBI / Google DeepMind AlphaFold Kinome (`CC BY-NC 4.0`), 3D coordinates from AlphaFold DB (`CC BY 4.0`), genetics from Open Targets `26.09` / gnomAD / MGI, and primary human RNA-seq from NCBI GEO (`GSE234070`, `GSE311770`, `GSE129921`). Strictly excluded from Apache-2.0 / `CC BY 4.0` Knowledge Graph and Zenodo releases; every drug repurposing call remains strictly below `perturbation_in_vitro` until falsified or validated in `VAL-KINOME-2026-V1`.

---

## 1. Scientific Questions

Seals #24–#26, Hardening Checks 1–4, and the `69`-trial ClinicalTrials.gov v2 AE safety audit established a conserved, single-cell/spatial co-resident, human-safety-characterized portfolio of `14` target Ser/Thr kinases (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`, `ROCK1`, `ROCK2`, `GSK3B`, `CSNK1A1`, `CSNK1D`, `CSNK1E`, `PRKCA`, `PRKCB`, `PRKCD`, `PRKCQ`) across `VAL-KINOME-2026-V1`. Three critical falsifiable questions remain unresolved before wet-lab investment:

1. **3D Steric Accessibility & Phosphosite Sign (`Arm 1`):** Do AlphaFold Kinome's conserved human substrate phosphosites actually sit in 3D solvent-exposed surfaces or intrinsically disordered regions (`RSA >= 0.25` or `pLDDT < 70`), or are high-scoring predictions such as `JAK1 228S` sterically buried inside rigid folded domains (`RSA < 0.15` and `pLDDT >= 85`)? Which conserved sites carry experimental UniProtKB `MOD_RES` phosphorylation confirmation vs. *de novo* unannotated structural calls?
2. **Human Genetic Constraint & Mammalian Knockout Validation (`Arm 2`):** Do human `gnomAD` loss-of-function constraint (`LOEUF`/`pLI`) and `MGI`/`IMPC` mammalian knockout phenotypes (`mortality/aging` lethality vs. `immune`/`integument`/`pigmentation` phenotypes) genetically stratify topical-only developmental risk (Tier 1B Wnt/ROCK hubs) from immune-restricted targets (Tier 1A/2), and provide independent mammalian genetic grounding for `VAL-KINOME-2026-V1`?
3. **Causal `JAK1`-Knockdown Escape Persistence & `105`-Biopsy Clinical Border Expression (`Arm 3`):** In *ex vivo* human skin explants (`GSE234070`, `67.8%` `JAK1` knockdown via `si3033`), do our Tier 1A combination kinases (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`) genuinely persist unreversed despite `JAK1` knockdown (justifying add-on therapy to topical ruxolitinib), or do they collapse downstream of `JAK1` (making add-on therapy redundant)? And across `105` human 1 mm vitiligo biopsies (`GSE311770`: `24` `LS`, `27` `PL`, `27` `NL`, `27` `HC`), are these `14` target kinases reliably expressed at the active spreading perilesional (`PL`) margin and depigmented lesional (`LS`) skin?

---

## 2. Locked Inputs, Algorithms, & Quantitative Pass/Fail Thresholds

### 2.1 Arm 1 (`SG1`) — 3D AlphaFold DB v6 Shrake–Rupley RSA, pLDDT, & UniProtKB `MOD_RES` Grounding
- **Locked substrate universe:** All `18` shared human substrate UniProt accessions spanning the `111` UniProtKB-topology-accessible conserved edges from Hardening Check 3 (`94` exact `0 aa` sites), plus all `16` `VAL-KINOME-2026-V1` lead substrate–kinase pairs.
- **3D Solvent Accessibility Algorithm:** Download canonical AlphaFold DB v6 structures (`https://alphafold.ebi.ac.uk/api/prediction/{uniprot}` -> `pdbUrl`). For every heavy atom (`C=1.70`, `N=1.55`, `O=1.52`, `S=1.80`, other=`1.70` Å), compute deterministic Shrake–Rupley SASA using `N = 92` golden-spiral unit-sphere probe points and solvent radius `1.40` Å. Compute residue relative solvent accessibility `RSA = min(1.0, ASA / maxASA)` using Tien et al. (2013) theoretical maximum ASA (`SER = 129.8 Å²`, `THR = 152.5 Å²`). Extract per-residue `pLDDT` directly from the `CA` atom B-factor column.
- **Locked 3D Classification Rule:**
  - `3D_SURFACE_OR_IDR_ACCESSIBLE`: `RSA >= 0.25` OR `pLDDT < 70.0`
  - `3D_BURIED_FOLDED_CORE_CAUTION`: `RSA < 0.15` AND `pLDDT >= 85.0` (steric kill/caution flag)
  - `3D_PARTIAL_EXPOSURE`: all other residues
- **Locked Pass/Fail Gates:**
  - **`SG1a` (`3D_PHOSPHOSITE_EXPOSURE_ENRICHED`):** Compare all unique predicted conserved human Ser/Thr residues across the `111` accessible edges against all *other* background intracellular Ser/Thr residues on the exact same `18` proteins (excluding extracellular/TM/signal segments per Check 3). PASS if one-sided Mann–Whitney U test (`predicted RSA > background RSA`) achieves **$p < 0.01$** AND median predicted RSA exceeds median background RSA. Separately audit all `16` `VAL-KINOME-2026-V1` lead pairs and explicitly report any pair flagged `3D_BURIED_FOLDED_CORE_CAUTION` (including `JAK1 228S`).
  - **`SG1b` (`UNIPROT_MODRES_ENRICHED_AND_SIGN_MAPPED`):** Match every unique predicted residue against UniProtKB `Modified residue` (`Phosphoserine` / `Phosphothreonine`) features on the same `18` proteins. PASS if two-sided Fisher's exact test vs. background intracellular Ser/Thr on the same `18` proteins yields **$\text{OR} \ge 5.0$ and $p < 10^{-4}$**. Partition every predicted site cleanly into `KNOWN_UNIPROT_PHOSPHOSITE` vs. `NOVEL_UNANNOTATED_PREDICTION`.

### 2.2 Arm 2 (`SG2`) — Human Genetic Constraint (`gnomAD`) & Mammalian Knockout Phenotypes (`MGI/IMPC`) via Open Targets `26.09`
- **Locked kinase universe:** All `50/50` Ensembl-mapped conserved human-skin-expressed Ser/Thr kinases from Seal #25, with pre-specified focus on the **`14` `VAL-KINOME-2026-V1` target kinases**:
  - Tier 1A Immune (`4`): `MAPK14`, `IKBKB`, `IKBKE`, `NEK7`
  - Tier 1B Regenerative (`6`): `ROCK1`, `ROCK2`, `GSK3B`, `CSNK1A1`, `CSNK1D`, `CSNK1E`
  - Tier 2 PKC (`4`): `PRKCA`, `PRKCB`, `PRKCD`, `PRKCQ`
- **Locked Open Targets `26.09` fields:** `geneticConstraint` (`constraintType == "lof"` -> `oeUpper` [`LOEUF`], `score` [`pLI`], `oe`; `constraintType == "mis"` -> `score` [missense Z]), `mousePhenotypes` (`modelPhenotypeLabel`, `modelPhenotypeClasses { label }`), and `associatedDiseases` (top 100 rows; checking vitiligo `EFO_0004208` and immune/inflammatory/skin `genetic_association > 0`).
- **Locked Pass/Fail Gates:**
  - **`SG2a` (`GENETIC_CONSTRAINT_STRATIFIES_TOPICAL_RISK`):** PASS if **at least `4/6` Tier 1B regenerative kinases** (`ROCK1`, `ROCK2`, `GSK3B`, `CSNK1A1`, `CSNK1D`, `CSNK1E`) exhibit high developmental constraint (`gnomAD LOEUF < 0.50` OR MGI prenatal/embryonic/preweaning lethality), empirically grounding mandatory topical localized delivery over chronic systemic dosing.
  - **`SG2b` (`MAMMALIAN_KO_IMMUNE_OR_SKIN_GROUNDED`):** PASS if **at least `9/14` (`>= 64%`) `VAL-KINOME-2026-V1` target kinases** carry documented MGI/IMPC knockout phenotypes in `immune system phenotype`, `integument phenotype`, or `pigmentation phenotype`.

### 2.3 Arm 3 (`SG3`) — Causal `JAK1`-siRNA Escape Persistence (`GSE234070`) & `105`-Biopsy Clinical Border Dynamics (`GSE311770`)
- **Locked locally cached cohorts:**
  - `GSE234070` (`data/geo/GSE234070/GSE234070_RAW.tar`, `28` *ex vivo* human skin explants): contrasts `siNTC_Stimulated` (`n = 4`) vs. `siNTC_Unstimulated` (`n = 4`) [IFN-$\gamma$ induction] and `si3033_Stimulated` (`n = 4`) vs. `siNTC_Stimulated` (`n = 4`) [causal `JAK1`-siRNA reversal], using `log2(TPM + 1)` and linear mean-TPM ratio.
  - `GSE311770` (`data/geo/GSE311770/GSE311770_all_samples_rsem_gene_counts.tsv.gz`, `105` human 1 mm skin biopsies): library-size normalized CPM across `LS` (`n = 24`), `PL` (`n = 27`), `NL` (`n = 27`, `VP_` `gezond`), and `HC` (`n = 27`, `Control`/`Controle`), with paired Wilcoxon signed-rank tests on matched `VP_` donors (`PL vs NL` and `LS vs NL`) and Mann–Whitney U tests (`PL vs HC` and `LS vs HC`).
  - `GSE129921` (`data/geo/GSE129921/GSE129921_tpm.mel.csv.gz`, `n = 12` primary human melanocytes): paired `IFNg` vs. `PBS` contrast across the `4` matched donors (`NFS_19`, `NFS_20`, `NFS_21`, `NFS_22`) reported alongside as secondary melanocyte context.
- **Locked Pass/Fail Gates:**
  - **`SG3a` (`JAK1_ESCAPE_PERSISTENCE_CONFIRMED`):** First verify `JAK1` knockdown positive control (`si3033_Stimulated` vs. `siNTC_Stimulated` `log2FC <= -1.0`, `> 50%` linear drop). PASS if **`4/4` Tier 1A immune kinases (`MAPK14`, `IKBKB`, `IKBKE`, `NEK7`)** retain `>= 75%` of their IFN-$\gamma$-stimulated linear TPM (`log2FC > -0.415` under `si3033_Stimulated` vs. `siNTC_Stimulated`), proving they are not silenced by `JAK1` knockdown alone. Explicitly flag any kinase among all `50` with `log2FC <= -0.50` and Mann–Whitney $p < 0.05$ as `JAK1_DEPENDENT_COLLAPSES`.
  - **`SG3b` (`CLINICAL_105_BIOPSY_BORDER_EXPRESSION_VERIFIED`):** PASS if **at least `12/14` (`>= 85%`) `VAL-KINOME-2026-V1` target kinases** have `median CPM >= 5.0` in both active perilesional (`PL`, `n = 27`) and lesional (`LS`, `n = 24`) 1 mm human vitiligo biopsies in `GSE311770`.

### 2.4 Arm 4 (`SG4`) — Integrated 8-Gate `VAL-KINOME-2026-V1` Readiness Matrix
Deterministically merges all 8 orthogonal evidence gates across the `14` target kinases and `18` `ON_TARGET_SELECTIVE_LEAD` drugs with zero subjective re-weighting, surfacing every newly detected 3D structural burial caution, human/mouse genetic lethality constraint, or `JAK1`-siRNA dependency flag directly in the protocol scorecard.

---

## 3. Reproducibility & Non-Commercial Segregation
All upstream API payloads (AlphaFold DB v6 metadata + PDBs, UniProtKB `MOD_RES`/`MUTAGEN`, and Open Targets `26.09` GraphQL responses) will be cached locally under gitignored `data/kinome/` so `python scripts/kinome/validate_kinome_structure_genetics_escape.py --offline` reproduces every statistic bit-for-bit without network calls. This seal and all outputs remain strictly outside Apache-2.0 / `CC BY 4.0` Knowledge Graph and Zenodo archives.

---

## Amendments

- **Amendment 1 (2026-12-13, technical ID inclusion):** `PRKCQ` (Ensembl `ENSG00000065675`), which is one of the `14` locked `VAL-KINOME-2026-V1` target kinases (Tier 2 T-cell co-target of `ruboxistaurin`/`sotrastaurin`, pruned from melanocytes in Seal #24 and therefore absent from Seal #25's `50`-kinase dossier list), is explicitly appended to the `50`-kinase Ensembl map (`51` kinases total in Arms 2–3) so all `14/14` locked `VAL-KINOME-2026-V1` kinases are evaluated uniformly without altering any sealed thresholds above `## Amendments`.
