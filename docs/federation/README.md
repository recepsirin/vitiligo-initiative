# Knowledge Graph Federation & Biolink 4.2 / KGX Interoperability Pack

**Target ecosystems:** [Monarch Initiative (`MONDO:0008661`)](https://monarchinitiative.org/MONDO:0008661) · [KG-Hub](https://kghub.org) · [Bioregistry](https://bioregistry.io) · [Open Targets](https://platform.opentargets.org)  
**Standard:** Biolink Model `4.2.0` · KGX TSV (`nodes.tsv` / `edges.tsv`, Unix LF)  
**Permissive Core License:** `CC-BY-4.0` (with optional `CC-BY-SA-4.0` add-on isolated under `share-alike/`)  
**Archive DOI:** [`10.5281/zenodo.25637393`](https://doi.org/10.5281/zenodo.25637393) (Concept DOI: [`10.5281/zenodo.25288392`](https://doi.org/10.5281/zenodo.25288392))

---

## 1. Machine-Verified Federation Summary (`monarch-bridge-audit.json`)

Regenerate both KGX TSV layers and re-verify zero dangling endpoints, zero duplicate node IDs, and zero license leakage at any time:

```bash
python scripts/export_kgx_federation.py \
  --out-dir exports/kgx \
  --audit-json docs/federation/monarch-bridge-audit.json
```

| Layer | License | Nodes | Edges | Direct `MONDO:0008661` Edges | Validation |
|---|---|---:|---:|---:|---|
| **Permissive Core** (`vitiligo_kg_cc_by_4_0_{nodes,edges}.tsv`) | **`CC-BY-4.0`** | **`17,090`** | **`92,816`** | **`6,737`** | **PASS** (`0` dupes, `0` dangling, `0` self-loops, `0` leaks) |
| **Share-Alike Add-on** (`share-alike/vitiligo_kg_cc_by_sa_4_0_{nodes,edges}.tsv`) | `CC-BY-SA-4.0` | `551` | `693` | `0` | **PASS** (ChEMBL / DrugCentral drug-target edges only) |

### License Hygiene & Synonym Normalization
- **DrugBank (`non-redistributable`):** `8` evidence rows stripped; `0` DrugBank CURIEs or xrefs emitted anywhere.
- **WHO ICTRP (`non-commercial`):** `1,729` ICTRP-only edges excluded from the `CC-BY-4.0` core; ICTRP-only trial aliases stripped.
- **ChEMBL (`CC BY-SA 3.0`) & DrugCentral (`CC BY-SA 4.0`):** `693` share-alike-only edges routed to `share-alike/`. Edges that also carry independent permissive evidence stay in `CC-BY-4.0` with provenance derived strictly from their retained permissive evidence rows.
- **Canonical CURIE deduplication:** `50` internal synonym entities sharing an authoritative external CURIE (e.g., `TNF`/`tnfa` → `NCBIGene:7124`, `PTGS2`/`COX2` → `NCBIGene:5743`, `Povorcitinib`/`Povorcitinib phosphate` → `CHEMBL.COMPOUND:CHEMBL5095079`) are merged cleanly into unified KGX nodes (`17,139` raw CC BY 4.0 entities → `17,090` deduplicated KGX nodes).

---

## 2. Monarch `MONDO:0008661` Direct Bridge (`6,737` CC BY 4.0 Edges)

The vitiligo disease node is anchored to **`MONDO:0008661`** (`biolink:Disease`, `xref = EFO:0004208|MESH:D014820`):

| Neighbor Biolink Category | Unique Nodes Connected Directly to `MONDO:0008661` |
|---|---:|
| `biolink:Gene` | `3,061` |
| `biolink:Publication` | `862` |
| `biolink:Drug` | `833` |
| `biolink:ClinicalTrial` | `715` |
| `biolink:Procedure` | `647` |
| `biolink:ChemicalEntity` | `366` |
| `biolink:MolecularEntity` | `4` |
| `biolink:PathologicalProcess` | `3` |

---

## 3. External Ontology / CURIE Coverage & Honest Gaps

Across all `17,090` `CC-BY-4.0` KGX nodes, **`9,051` (`53.0%`)** carry authoritative Bioregistry-normalized external CURIEs (`NCBIGene`, `MESH`, `PMID`, `CHEMBL.COMPOUND`, `wikipathways`, `GO`, `clinicaltrials`, `euctr`, `CL`, `isrctn`, `REACT`, `ENSEMBL`, `MONDO`):

| Internal Kind | Biolink 4.2 Category | KGX Nodes | Authoritative External CURIEs | Coverage | Notes / Open Normalization Gaps |
|---|---|---:|---:|---:|---|
| `BIOMARKER` | `biolink:ChemicalEntity` / `MolecularEntity` | `912` | `904` | **`99.1%`** | Grounded to `MESH:` |
| `PATHWAY` | `biolink:Pathway` / `BiologicalProcess` | `807` | `798` | **`98.9%`** | Grounded to `wikipathways:`, `GO:`, `REACT:` |
| `TARGET` | `biolink:Gene` | `4,311` | `4,065` | **`94.3%`** | Grounded to `NCBIGene:` / `ENSEMBL:` (`UniProtKB:` in `xref`) |
| `TRIAL` | `biolink:ClinicalTrial` / `Publication` | `1,577` | `1,232` | **`78.1%`** | Grounded to `clinicaltrials:`, `euctr:`, `isrctn:`, `PMID:` |
| `CELL_TYPE` | `biolink:Cell` | `11` | `8` | **`72.7%`** | `8/11` grounded to `CL:`; `3` descriptive mechanism cell-group strings remain local |
| `DRUG` | `biolink:Drug` | `1,342` | `930` | **`69.3%`** | Grounded to `CHEMBL.COMPOUND:` / `MESH:`; ungrounded entries are multi-component trial arm formulations |
| `DISEASE` | `biolink:Disease` | `6,900` | `1,114` | `16.1%` | Vitiligo anchored to `MONDO:0008661`; remaining `5,786` ungrounded nodes are verbatim ClinicalTrials.gov adverse-event / condition strings pending MedDRA/MONDO mapping |
| `INTERVENTION` | `biolink:Procedure` | `1,201` | `0` | `0.0%` | Trial-specific phototherapy/surgical procedure strings (`vitiligo.entity:intervention.*`) |
| `OUTCOME` | `biolink:ClinicalAttribute` | `23` | `0` | `0.0%` | Vitiligo clinical endpoints (`F-VASI75`, `T-VASI50`, `VNS 4-5`; `vitiligo.entity:outcome.*`) |
| `MECHANISM` | `biolink:PathologicalProcess` | `3` | `0` | `0.0%` | Curated failure mechanisms (`vitiligo.mechanism:*`) |
| `PHENOTYPE` | `biolink:PhenotypicFeature` | `3` | `0` | `0.0%` | Anatomical site phenotypes (`vitiligo.entity:phenotype.*`) |

> [!NOTE]
> Non-equivalence keys in the SQLite store (e.g., Open Targets `disease_id: EFO_0004208` and GWAS `gwas_variant: rs...` attached to `TARGET` rows) are intentionally excluded from node `xref`s so gene nodes never carry false disease equivalence identifiers.

---

## 4. Biolink 4.2 Predicate & Provenance Mapping

| Internal Predicate | Biolink 4.2 `predicate` | Qualifiers | CC BY 4.0 Edges |
|---|---|---|---:|
| `CHANGES` | `biolink:affects` | `object_aspect_qualifier=clinical_outcome` (when object is `OUTCOME`) | `28,588` |
| `ASSOCIATED_WITH` | `biolink:associated_with` | — | `21,796` |
| `PARTICIPATES_IN` | `biolink:participates_in` | — | `21,086` |
| `CO_EXPRESSED_WITH` | `biolink:coexpressed_with` | — | `8,367` |
| `TESTED_IN`, `INVESTIGATES` | `biolink:related_to` | Preserved in `original_predicate` (`2,735` + `1,577`) | `4,312` |
| `INHIBITS` | `biolink:regulates` | `qualified_predicate=biolink:causes`, `activity_or_abundance`, `decreased` | `1,985` |
| `ACTIVATES` | `biolink:regulates` | `qualified_predicate=biolink:causes`, `activity_or_abundance`, `increased` | `1,003` |
| `TREATS` | `biolink:treats` | — | `2,772` |
| `CAUSES` | `biolink:causes` | — | `1,916` |
| `EXPRESSED_IN` | `biolink:expressed_in` / `biolink:active_in` | `active_in` when object is `MECHANISM` | `841` |
| `TARGETS` | `biolink:directly_physically_interacts_with` | — | `83` |
| `COMBINED_WITH` | `biolink:coexists_with` | Preserved in `original_predicate` | `61` |
| `OCCURS_IN` | `biolink:occurs_in` | — | `6` |

**Provenance stratification (`KnowledgeLevelEnum` × `AgentTypeEnum`):**
- `observation` (`28,588` edges, `manual_agent` — clinical trial posted & curated results)
- `knowledge_assertion` (`26,848` edges — `WikiPathways`, `GOA`, `Reactome`, `Cell Ontology`, `Open Targets`, structured registries)
- `prediction` (`17,731` edges, `text_mining_agent` — BiomedBERT relation extractor; audited via [`extractor-validation-protocol.md`](../relations/extractor-validation-protocol.md))
- `statistical_association` (`10,336` edges, `automated_agent` — `GEO` human vitiligo cohorts & `GWAS Catalog`)
- `text_co_occurrence` (`9,313` edges, `text_mining_agent` — `PubTator 3.0`)

---

## 5. Federation Artifacts & Post-bioRxiv Submission Checklist

- [`monarch-bridge-audit.json`](monarch-bridge-audit.json) — Machine-generated coverage, `MONDO:0008661` bridge, and KGX validation report.
- [`kghub-manifest.yaml`](kghub-manifest.yaml) — KG-Hub / Monarch ingestion manifest (`CC-BY-4.0` core + optional `CC-BY-SA-4.0` add-on).
- [`bioregistry-entry.json`](bioregistry-entry.json) — Bioregistry prefix (`vitiligo.mechanism`) and `infores:vitiligo-initiative` registration proposal.
- [`submission-drafts.md`](submission-drafts.md) — Copy-paste-ready Bioregistry, Biolink `infores`, and KG-Hub / Monarch submission drafts plus the post-bioRxiv `v1.8.0` release checklist.

**Sequence after bioRxiv preprint DOI lands:**
1. *(Done)* `vitiligo_kg_cc_by_4_0_{nodes,edges}.tsv` and `share-alike/` are live under `kgx/` on `vitiligo-initiative/vitiligo-knowledge-graph` (`HTTP 200`); attach the bioRxiv DOI and cut `v1.8.0` on GitHub + Zenodo.
2. Add the bioRxiv DOI to [`bioregistry-entry.json`](bioregistry-entry.json) and file the drafts in [`submission-drafts.md`](submission-drafts.md) for `biopragmatics/bioregistry` and Biolink's `infores_catalog.yaml`.
3. File the KG-Hub / Monarch Initiative integration issue pointing to [`kghub-manifest.yaml`](kghub-manifest.yaml), the live CC BY 4.0 KGX TSVs, and the `6,737`-edge `MONDO:0008661` bridge.
