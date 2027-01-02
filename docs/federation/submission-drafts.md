# Post-bioRxiv Federation Submission Drafts & `v1.8.0` Release Checklist

Ready-to-file drafts for registering the Vitiligo Initiative Knowledge Graph (`MONDO:0008661`) across Bioregistry, the Biolink Information Resource Registry (`infores`), and KG-Hub / Monarch Initiative once the bioRxiv preprint DOI is minted.

Every direct file link below points to live `HTTP 200` Biolink 4.2 / KGX TSV files already published under `CC-BY-4.0` on `vitiligo-initiative/vitiligo-knowledge-graph`. Replace `[BIORXIV_DOI]` (and `[YOUR_ORCID]` in Section 1) before submitting.

---

## 1. Bioregistry New Prefix Request

**Target:** `https://github.com/biopragmatics/bioregistry/issues/new?template=new-prefix.yml`  
**Structured source:** [`bioregistry-entry.json`](bioregistry-entry.json)

**Issue title:** `Add prefix [vitiligo.mechanism]`

**Form fields (exact `new-prefix.yml` schema):**
- **Prefix:** `vitiligo.mechanism`
- **Name:** `Vitiligo Initiative Failure Mechanism Registry`
- **Homepage:** `https://github.com/recepsirin/vitiligo-initiative`
- **Source Code Repository:** `https://github.com/recepsirin/vitiligo-initiative`
- **Description:** `Structured, provenance-linked translational failure mechanisms in non-segmental vitiligo (MONDO:0008661), linking cellular compartments, clinical phenotypes, and primary human cohort validations under CC-BY-4.0.`
- **License:** `CC-BY-4.0`
- **Publications:** `doi:10.5281/zenodo.25637393 | doi:[BIORXIV_DOI]`
- **Example Local Unique Identifier:** `trm-il15-relapse`
- **Regular Expression Pattern for Local Unique Identifier:** `^[a-z0-9-]+$`
- **URI Format String:** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/blob/main/README.md#$1`
- **Contributor ORCiD (required):** `[YOUR_ORCID]`
- **Contact Name:** `Recep Sirin`
- **Contact GitHub:** `recepsirin`
- **Contact ORCiD:** `[YOUR_ORCID]`

**Additional Comments:**

> We publish a Biolink 4.2 / KGX knowledge graph for non-segmental vitiligo (`MONDO:0008661`, `17,090` deduplicated nodes, `92,816` edges under `CC-BY-4.0`):
> - Nodes TSV: `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/vitiligo_kg_cc_by_4_0_nodes.tsv`
> - Edges TSV: `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/vitiligo_kg_cc_by_4_0_edges.tsv`
>
> External biological entities use existing Bioregistry prefixes (`MONDO`, `NCBIGene`, `ENSEMBL`, `MESH`, `CHEMBL.COMPOUND`, `GO`, `CL`, `wikipathways`, `REACT`, `PMID`, `clinicaltrials`, `euctr`, `isrctn`). The `vitiligo.mechanism` prefix covers the curated translational failure-mechanism nodes (`biolink:PathologicalProcess`, e.g., `trm-il15-relapse`) that link cellular compartments and primary cohort validations directly to `MONDO:0008661`.

---

## 2. Biolink Information Resource Registry (`infores`) Pull Request

**Target:** `https://github.com/biolink/information-resource-registry` (file: `infores_catalog.yaml`, appended under `information_resources:`)

**PR title:** `Add infores:vitiligo-initiative (Vitiligo Initiative Knowledge Graph)`

**YAML block to append to `infores_catalog.yaml` (validated against `information_resource_registry.yaml` LinkML slots & enums):**

```yaml
  - status: draft
    name: Vitiligo Initiative Knowledge Graph
    id: infores:vitiligo-initiative
    xref:
      - https://github.com/recepsirin/vitiligo-initiative
      - https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph
      - https://doi.org/10.5281/zenodo.25288392
      - https://doi.org/[BIORXIV_DOI]
    description: >-
      Open, provenance-tracked biomedical knowledge graph and pre-registered
      validation benchmark for non-segmental vitiligo (MONDO:0008661), integrating
      clinical trials, primary human skin and PBMC transcriptomics, genetics,
      curated pathways, and audited biomedical relation extraction under a
      permissive CC-BY-4.0 core.
    knowledge_level: mixed
    agent_type: not_provided
    consumes:
      - infores:clinicaltrials
      - infores:wikipathways
      - infores:pubtator
      - infores:goa
      - infores:open-targets
      - infores:cl
      - infores:gwas-catalog
      - infores:reactome
```

*(Note: `license` is omitted from the YAML entry because it is not a slot on `InformationResource`; `agent_type` uses `not_provided` because `AgentTypeEnum` does not define `mixed`; `consumes` lists only upstream IDs currently registered in `infores_catalog.yaml` — NCBI GEO does not yet have a cataloged `infores` ID.)*

**PR description:**

> Adds `infores:vitiligo-initiative` for the Vitiligo Initiative Knowledge Graph (Biolink 4.2 / KGX TSV export, `CC-BY-4.0` core).
>
> - **Scope:** Non-segmental vitiligo (`MONDO:0008661`), `17,090` deduplicated nodes and `92,816` edges (`6,737` direct 1-hop `MONDO:0008661` edges).
> - **Provenance hygiene:** Upstream sources retain their canonical `infores` identifiers (`infores:clinicaltrials`, `infores:wikipathways`, `infores:pubtator`, `infores:goa`, `infores:open-targets`, `infores:cl`, `infores:gwas-catalog`, `infores:reactome`). `infores:vitiligo-initiative` is used as `primary_knowledge_source` only for edges curated or extracted directly by the project (with per-edge `knowledge_level` and `agent_type` stratified between `observation`/`manual_agent` and `prediction`/`text_mining_agent`).
> - **License boundary:** DrugBank (`non-redistributable`) and WHO ICTRP (`non-commercial`) are excluded; ChEMBL / DrugCentral (`CC-BY-SA`) edges are isolated in a separate optional add-on (`share-alike/`).
> - **Live KGX files & audit:**
>   - `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/tree/main/kgx`
>   - `https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/federation/monarch-bridge-audit.json`

---

## 3. KG-Hub / Monarch Initiative Integration Proposal

**Targets (verified live repositories):**
- **KG-Registry (KG-Hub resource registry):** `https://github.com/Knowledge-Graph-Hub/kg-registry`
- **KG-Hub Support tracker:** `https://github.com/Knowledge-Graph-Hub/knowledge-graph-hub-support/issues/new`
- **Monarch Ingest tracker:** `https://github.com/monarch-initiative/monarch-ingest/issues/new`

**Manifest:** [`kghub-manifest.yaml`](kghub-manifest.yaml)

**Issue title:** `Propose CC-BY-4.0 KGX vitiligo subgraph (MONDO:0008661, 17,090 nodes / 92,816 edges)`

**Issue body:**

> Hi KG-Hub / Monarch team,
>
> We built an open, Biolink 4.2 / KGX-formatted knowledge graph for non-segmental vitiligo (`MONDO:0008661`) and would like to explore adding the permissive `CC-BY-4.0` core to KG-Registry / KG-Hub or as a reference bridge to `MONDO:0008661`.
>
> ### Direct KGX TSV artifacts (live, Unix LF, `CC-BY-4.0`)
> - **Nodes (`17,090` deduplicated):** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/vitiligo_kg_cc_by_4_0_nodes.tsv`
> - **Edges (`92,816`):** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/vitiligo_kg_cc_by_4_0_edges.tsv`
> - **KG-Hub manifest:** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/kghub-manifest.yaml`
> - **Machine-verified validation audit:** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/resolve/main/kgx/monarch-bridge-audit.json`
> - **Optional share-alike add-on (`CC-BY-SA-4.0`, `551` nodes / `693` ChEMBL + DrugCentral edges):** `https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph/tree/main/kgx/share-alike`
> - **Code & archive:** `https://github.com/recepsirin/vitiligo-initiative` · Zenodo `https://doi.org/10.5281/zenodo.25637393` · Preprint `https://doi.org/[BIORXIV_DOI]`
>
> ### Summary of `MONDO:0008661` bridge & validation
> - **Anchor:** `MONDO:0008661` (`xref = EFO:0004208|MESH:D014820`) with `6,737` direct 1-hop `CC-BY-4.0` edges (`3,061` `biolink:Gene`, `862` `biolink:Publication`, `833` `biolink:Drug`, `715` `biolink:ClinicalTrial`, `647` `biolink:Procedure`, `366` `biolink:ChemicalEntity`).
> - **Schema & hygiene checks:** `0` duplicate node IDs, `0` dangling endpoints, `0` self-loops, `0` DrugBank rows, `0` WHO ICTRP-only edges, and `0` ChEMBL/DrugCentral leaks in the `CC-BY-4.0` core. Every edge carries Biolink 4.2 `knowledge_level`, `agent_type`, and canonical `primary_knowledge_source` (`infores:clinicaltrials`, `infores:wikipathways`, `infores:pubtator`, `infores:goa`, `infores:open-targets`, `infores:cl`, `infores:gwas-catalog`, `infores:reactome`, plus `infores:geo` and `infores:vitiligo-initiative`).
> - **CURIE normalization & honest gaps:** `9,051 / 17,090` nodes (`53.0%`) carry external Bioregistry CURIEs (`99.1%` biomarkers, `98.9%` pathways, `94.3%` genes, `78.1%` trials, `69.3%` drugs). The remaining ungrounded nodes are mainly verbatim ClinicalTrials.gov adverse-event/condition strings (`5,786` `biolink:Disease` strings) and trial-specific phototherapy/surgical procedure strings (`1,201` `biolink:Procedure`), both explicitly namespaced under `vitiligo.entity:*` so they can be filtered cleanly during ingestion if you only want ontology-grounded subgraphs.
> - **Text-mining transparency:** `17,731` BiomedBERT-extracted edges are explicitly marked `knowledge_level=prediction` / `agent_type=text_mining_agent` (separable from the `75,085` structured, trial, genetics, and co-expression edges) and paired with an open blinded `N = 400` dual-annotator validation pack.
>
> Happy to submit a KG-Registry resource YAML PR, split out ontology-grounded subsets, or adjust column conventions if this fits your pipeline.

---

## 4. Post-bioRxiv `v1.8.0` Release Checklist

Wait until the bioRxiv preprint DOI is minted before cutting `v1.8.0` so GitHub, Zenodo, Hugging Face, and the federation registrations all carry the exact preprint citation in a single clean release:

1. **Insert bioRxiv DOI** into:
   - `README.md`, `CITATION.cff`, `docs/federation/bioregistry-entry.json`, `docs/federation/kghub-manifest.yaml`, and this file (`docs/federation/submission-drafts.md`).
   - Hugging Face dataset cards (`vitiligo-cellgemma-benchmark`, `vitiligo-knowledge-graph`) and Space `README.md`.
2. **Tag & release `v1.8.0`** on GitHub (`git tag -a v1.8.0` + GitHub Release) — includes Seal #34 (`topical_coformulation_safety`), the `max_new_tokens = 2048` CellGemma truncation sensitivity check, the ISMB/ECCB 2027 native OUP manuscript, the blinded `N = 400` annotator workbench, and the Biolink 4.2 / KGX federation exporter (with canonical `infores:open-targets` and `infores:pubtator`).
3. **Confirm Zenodo auto-archive** mints the `v1.8.0` version DOI under Concept DOI `10.5281/zenodo.25288392`.
4. **Submit the 3 federation drafts above** (Bioregistry `new-prefix.yml`, Biolink `infores_catalog.yaml` PR, KG-Registry / Monarch issue) with both the bioRxiv DOI and the `v1.8.0` Zenodo DOI populated.
