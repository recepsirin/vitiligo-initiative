# Vitiligo Initiative

<p>
  <a href="https://github.com/recepsirin/vitiligo-initiative/actions/workflows/ci.yml"><img src="https://github.com/recepsirin/vitiligo-initiative/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://doi.org/10.5281/zenodo.25288393"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25288393.svg" alt="DOI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue.svg" alt="Python 3.11+"></a>
</p>

> **Open, verifiable evidence for vitiligo research.** Every source is public, every answer is cited, and every forecast is sealed before we look at its results.

Research and education software, not medical advice.

## What is here

| | What it does | Start with |
|---|---|---|
| **Evidence Engine** | Unified corpus of PubMed, PMC, Crossref, GEO, and WHO ICTRP (`14,914` documents; `2,239` vitiligo trials: `1,043` registered across 19 registries and `1,196` known only from publications). Combines hybrid sparse-dense search (`BM25 + BGE-small-en-v1.5` RRF; `90%` Hit@1 / `100%` Hit@5 on exact biomedical IDs, `100%` human/clinical share on conceptual queries), evidence-level weighting, a clinician-facing trial-results table, and a live `Validations & Safety` dashboard (`/api/validations`, `/api/synthesis`, `/api/targets/matrix`, `/api/kinome`) checking all `32/32` cryptographic seals (`27` Apache-2.0/CC-BY + `4` segregated `CC BY-NC 4.0` Kinome seals + `1` segregated `HAI-DEF` EmbeddingGemma seal) and the 33-target convergence matrix on demand. | `vitiligo serve` · `vitiligo search --mode hybrid` |
| **JAK-inhibitor atlas** | Every registered vitiligo trial of a JAK-family drug, linked across registries with posted outcomes, plus one harmonized arm × endpoint × week table and curated paper rows ([`curation/`](curation/)). | `vitiligo report jak` · `vitiligo report jak-arms` |
| **Scenario model** | Bayesian ordered-probit MBMA (`v0.2` default) forecasting responder rates by drug, dose, and week, judged strictly on unseen trials. Tracks `60` sealed forecast records (`59` response-rate forecasts including `18` prospective simple log-odds baselines, plus `1` randomized-withdrawal durability forecast) and `32/32` SHA-256-verified pre-registrations (`27` Apache-2.0/CC-BY seals covering all `40` viable expression GEO cohorts across human, mouse, and canine skin, single-cell NNLS 1 mm biopsy compartment deconvolution, a 7-cohort spatially-constrained L–R & `JAK1`-escape niche interactome, a 78-gene human causal genetics / `gnomAD` / CT.gov safety audit, and a `ChEMBL 37` / `RDKit` topical permeation, potency & hidden biochemical `KIT`-collision audit; `4` segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37, single-cell/8 µm spatial, and 3D/genetics/JAK1-escape audits; plus `1` segregated `HAI-DEF` EmbeddingGemma multimodal audit). Challenger `v0.5` won the resolved prospective STOP-V1/V2 week-52 T-VASI50 test by `+4.19` nats (Bayes factor ≈ 66:1). | [`docs/jak-scenario-model.md`](docs/jak-scenario-model.md) · [`forecasts/`](forecasts/README.md) |
| **Discovery loop** | Tests claims on held-out trials while controlling the false discovery rate at 10% across an open-ended stream; every test is recorded. | [`docs/discovery-loop-plan.md`](docs/discovery-loop-plan.md) |
| **Mechanisms** | Six verified falsifiable hypotheses (`vitiligo mechanism verify`: `6/6` pass) from biology to clinical outcome, each with its evidence placed on a causal ladder, its strongest rival explanation, and the test that separates them. | `vitiligo mechanism list` · [`docs/mechanisms/`](docs/mechanisms/README.md) |
| **Knowledge graph** | `18,309` drugs, genes, diseases, adverse events, trials, and interventions linked by `95,238` directed relations, each citing its paper, trial record, or database entry (and source sentence where licensing allows). Roughly two-fifths (`39,630`, `41.6%`) are empirical measurements: trial responder rates beside comparators, GWAS associations, and bulk/single-cell gene expression in vitiligo skin. Released openly on Hugging Face (CC BY 4.0; ICTRP-derived edges under WHO terms, ChEMBL/DrugCentral edges under CC BY-SA 4.0). | [Dataset card](https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph) · `vitiligo graph release` |
| **Relation extractor** | BiomedBERT model fine-tuned to identify how a paper relates drugs, diseases, and genes, filling the knowledge graph from full texts that PubTator does not cover. Every edge cites its source sentence. BioRED test F1 is `0.730` for the related pair and `0.602` with relation type; manual review of the prior checkpoint verified `45/60` (`75%`) loaded relations correct. | [Model card](https://huggingface.co/re-cep/vitiligo-relation-extractor) · `vitiligo relations evaluate` |
| **Relational GNN & Reranker** | Four-head relational graph attention network (asymmetric `ComplEx` Hermitian decoder) over 1,936-D multimodal node features, paired with a Stage-2 dense cross-encoder that reranks its top 81 drugs (5-fold out-of-fold accuracy `82.1%`, AUROC `0.8890` on 56 hand-labeled drugs). Screens 939 drugs across three aims: $T_{\text{RM}}$ disarmament, stem-cell regeneration, and `PDE4B` barrier suppression. | [Model card](https://huggingface.co/re-cep/vitiligo-relational-gnn) · `vitiligo gnn rerank` · [Live Screening](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) |
| **CellGemma Perturbation Benchmark** | Pre-registered empirical audit of Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) across **8 of 13 pretrained decoders**, **three primary human vitiligo cohorts** (`GSE272551`, `GSE231794` [135,256 PBMCs], `GSE203262`), and **515 scored runs**. All 4 cancer-line small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex`), Jurkat CRISPRi (`jurkat`), and clinical TME (`tisch`) failed locked control gates—and a 5-cohort split-half noise-ceiling audit ruled out assay noise (`GSE272551` DEG ceilings $r_{\text{SB}} = +0.93\text{–}+0.97$ vs. model $-0.096\text{–}+0.085$). Both human PBMC cytokine decoders (`parse` & `dong`) passed independently (`AUROC 1.000`, $p = 0.0286$ each) and agreed across 6 immune lineages ($r = +0.751$; $+0.819$ after Stage-1 sign-collapse QC). | [Benchmark dataset](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark) · [`docs/cellgemma-noise-ceiling-audit.md`](docs/cellgemma-noise-ceiling-audit.md) · [`docs/cellgemma-immunome-atlas-result.md`](docs/cellgemma-immunome-atlas-result.md) |
| **AlphaFold Kinome × ChEMBL 37 Audit (`CC BY-NC 4.0`)** | Segregated non-commercial pre-registered audit (**Seals #24–#27**, Hardening Checks 1–4, & `69`-trial CT.gov AE safety audit; strictly `< perturbation_in_vitro` and excluded from Apache-2.0 KG/Zenodo) spanning `38` vitiligo substrates, `43,635` human skin single cells (`GSE298871`+`GSE203262`), `117,559` 8 µm Visium HD bins (`GSE326094`), `18` AlphaFold DB v6 3D PDBs (`RSA 0.711` vs `0.497`, $p=5.4\times 10^{-4}$; `JAK1 228S` exposed/curated vs buried kills `CTNNB1 179S` [`0.000`] & `IL1B 133S` [`0.018`]), `51`-kinase `gnomAD`/MGI genetics (`5/6` Tier 1B constrained -> topical delivery; `PRKCD` ALPS `0.90`), causal `GSE234070` `JAK1`-siRNA escape (`4/4` Tier 1A `94.5–114.6%` retained vs `JAK1` `32.2%`), `105`-biopsy `GSE311770` border (`ROCK1`/`ROCK2` up in `PL`), and `11,466` active CT.gov human safety exposures (`VAL-KINOME-2026-V1` + standalone Technical Note `v1.1`). | [`docs/kinome/`](docs/kinome/README.md) · [HF Dataset (`CC BY-NC 4.0`, 9 configs)](https://huggingface.co/datasets/re-cep/vitiligo-alphafold-kinome-audit) · [Live Space card](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#methods-validations) |
| **EmbeddingGemma for Biomedicine Audit (`HAI-DEF`)** | Segregated 4-arm pre-registered audit (**Seal #28**, SHA-256 `3659b86df307`, sealed prior to unlocking `google/embeddinggemma-biomed`, excluded from Apache-2.0 Zenodo) against `google/embeddinggemma-2` (Apache-2.0), `BAAI/bge-small-en-v1.5`, and leak-free `StandardScaler + PCA-50`: `14,509` vitiligo docs (`+0.2042` Exact-ID MRR@10 vs BGE, $p=0.017$; `96.9%` `256-D` MRL retention; `0` mouse-decoy leaks), `2,000` full-fidelity `6,400`-token single cells across 4 cohorts (**`0.8695`** bidirectional whole-skin ↔ suction-blister transfer AUROC vs. `PCA-50 0.6083`, `+0.2612` under biopsy shift; `0.9063` mouse OOD; honest `0.6000` PBMC blood null), **world-first zero-shot cross-modal `Text -> Single-Cell` retrieval** (`0.7607` raw -> `0.8236` centroid-centered gene-free AUROC; `0.8663` marker-anchored; **`1.0000`** `S1PR1+` vascular vs. T-cell disambiguation), and `18/18` (`100%`) zero-shot `440M` figure retrieval (`1.0000 == 1.0000` ceiling tie revealing cone compression). | [`docs/embeddinggemma/`](docs/embeddinggemma/README.md) · [4-panel figure](docs/embeddinggemma/figures/fig_embeddinggemma_biomed_vitiligo.svg) · [HF Dataset (`HAI-DEF`)](https://huggingface.co/datasets/re-cep/vitiligo-embeddinggemma-biomed-audit) |
| **Translational Discovery Suite** | Static public web application on Hugging Face Spaces: explores *in silico* multi-target synergies, all `2,239` vitiligo trials, Phase 3 topline response rates, the pre-registered $T_{\text{RM}}$ Relapse Index ($S_{\text{TRM}}$), maintenance economics, the 33-target convergence matrix, segregated `CC BY-NC 4.0` Kinome audit, and downloadable JSON/CSV tables. | [Live Space](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) · [Methods &amp; Dossiers](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#methods-dossiers) |

**Nothing on the served page is generated.** Every figure it shows is one a trial
posted to a public registry, reproduced with its denominator and a link to its
record, so any number on the page can be checked against its source. That holds
without a caveat because nothing here generates text: there is no model API
client in this repository and no key to configure. The only models are local,
non-generative readers and scorers: embeddings behind search, the relation
extractor behind graph construction, and the offline relational GNN/reranker
behind in-silico hypothesis screening.

## What the trial-results view will and will not show

The table reports **week 24**, the primary endpoint of every registered JAK trial
in vitiligo and so the only week at which they can be set beside one another. Four
rules decide what reaches it, each of which excludes a figure that would otherwise
read far better than the evidence supports:

- **The largest arm reporting a drug and dose wins** — not the latest week, and not
  the highest rate. A seven-patient arm reporting 85.7% does not outrank a
  222-patient trial reporting 30.9%.
- **An arm must still be reporting the group that was randomized.** One trial reads
  45.5% of 33 at week 24 and 100% of 9 at week 156: the rate climbs because the
  denominator collapses.
- **Where a trial reported both a blinded central reading and the site's own, the
  central one is used.** It is consistently the lower of the two.
- **Facial and whole-body scores never mix**, and a drug given with phototherapy is
  a different intervention from the drug alone.

Figures after week 24 appear in their own column, labeled: these trials put every
patient on the drug once the controlled period ended, so they show one group
improving over time with no comparator and a shrinking denominator.

Adverse events are deliberately absent. They belong in the label and the registry
record, not in a summary table that cannot carry their context.

## Quick start

Python 3.11+.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"            # add ,model for the scenario model and discovery loop
cp .env.example .env               # set NCBI_EMAIL; optional NCBI_API_KEY

vitiligo db init
vitiligo ingest pubmed && vitiligo ingest pmc && vitiligo ingest ctgov
vitiligo embed run && vitiligo graph seed
vitiligo serve                     # http://127.0.0.1:8765
```

The corpus (`data/vitiligo.db`) is built locally and never committed. `./scripts/ingest/sync-engine.sh` runs the full ingest.

```bash
vitiligo search "JAK inhibitor repigmentation in non-segmental vitiligo" --mode hybrid
vitiligo report jak-arms --csv exports/jak-arms.csv
vitiligo model predict --agent ritlecitinib --dose 50 --unit mg --week 52 --threshold 75
vitiligo gnn rerank --top-stage1 60 --top-final 20
```

## Documentation

Comprehensive guides, specifications, and *in silico* research dossiers are organized in **[`docs/`](docs/README.md)**:

| Category | Description | Key Documents |
|---|---|---|
| **Architecture & Systems** | Engineering specifications, CLI commands, ingest pipeline, Docker, and FastAPI backend. | [`architecture.md`](docs/architecture.md) · [`engine.md`](docs/engine.md) · [`deploy.md`](docs/deploy.md) · [`discovery-loop-plan.md`](docs/discovery-loop-plan.md) |
| **Translational Hypotheses** | *In silico* multi-target synergy screening, GNN link prediction, and preclinical assay protocols. | [Translational Discovery Suite](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) · [`scientific-brief.md`](docs/scientific-brief.md) |
| **Pre-registrations & Seals** | 32 SHA-256-verified pre-registrations sealing models, baselines, 16 Apache-2.0/CC-BY omics/proteomics/repertoire/perturbation/deconvolution/L–R/genetics-safety/topical-potency audits (100% of all 40 viable GEO cohorts + Open Targets 26.09 / CT.gov v2 / ChEMBL 37 biochemical `KIT` selectivity proof), 4 segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37, single-cell/spatial, and 3D/genetics/JAK1-escape audits, plus 1 segregated `HAI-DEF` EmbeddingGemma multimodal audit (`scripts/model/verify_preregistrations.py`). | [Cross-seal synthesis](docs/cross-seal-evidence-synthesis.md) · [Target matrix](docs/target-convergence-matrix.md) · [Seal #31 Genetics & Safety](docs/durability/human-genetics-druggability-result.md) · [Seal #32 Topical & ChEMBL](docs/durability/topical-potency-selectivity-result.md) · [Kinome audit (`CC BY-NC 4.0`)](docs/kinome/README.md) · [EmbeddingGemma audit (`HAI-DEF`)](docs/embeddinggemma/README.md) |
| **Clinical Concepts & Health Econ** | Outcome 1 spread arrest definition, Outcome 2 follicular repigmentation, Outcome 3 $T_{\text{RM}}$ durability models, mechanism causal ladders, and HEOR maintenance comparisons. | [`spread/arrest-definition-draft.md`](docs/spread/arrest-definition-draft.md) · [`repigmentation/`](docs/repigmentation/README.md) · [`durability/`](docs/durability/README.md) · [`mechanisms/`](docs/mechanisms/README.md) · [`safety-access/`](docs/safety-access/README.md) |
| **Working Manuscripts** | Full-text preprint drafts detailing the Evidence Engine (`v1.8`, 14 vector SVG figures + runtime benchmark; plus Seals #31–#32 Figures 15–16), sealed prospective Bayesian forecasting (`v0.3`, 3 vector SVG figures), and the segregated non-commercial AlphaFold Kinome Technical Note (`v1.1`, `CC BY-NC 4.0`, 3 vector SVG figures), with offline HTML/PDF rendering (`scripts/review/render_preprints.py`). | [`methods-preprint-draft.md`](docs/methods-preprint-draft.md) · [`forecasting-preprint-draft.md`](docs/forecasting-preprint-draft.md) · [`kinome-preprint-draft.md`](docs/kinome/kinome-preprint-draft.md) |

See the complete index and table of contents in **[`docs/README.md`](docs/README.md)**.

[CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) (no public issues for vulnerabilities) · [CHANGELOG](CHANGELOG.md)

## Status

v1.5.0 is tagged (with Seals #31–#32 live on `master`). The Evidence Engine runs local-first (`vitiligo serve`), while the static [Translational Discovery Suite](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) is live on Hugging Face Spaces. The test suite is the quality gate: CI runs everything that needs no local corpus, and `./scripts/audit/smoke-all.sh` runs the full local gate.

## Community and citation

Questions and ideas: [Discussions](https://github.com/recepsirin/vitiligo-initiative/discussions). Bugs: [Issues](https://github.com/recepsirin/vitiligo-initiative/issues). Support: [GitHub Sponsors](https://github.com/sponsors/recepsirin). Licensed [Apache 2.0](LICENSE) ([NOTICE](NOTICE)).

If you use this software, knowledge graph, or sealed forecasts in research, cite the repository or archival Zenodo snapshot (`v1.4.0`: [10.5281/zenodo.25288393](https://doi.org/10.5281/zenodo.25288393); concept DOI for all versions: [10.5281/zenodo.25288392](https://doi.org/10.5281/zenodo.25288392); see [`CITATION.cff`](CITATION.cff)). Preprints in preparation: the engine ([`docs/methods-preprint-draft.md`](docs/methods-preprint-draft.md)), the sealed-forecast work ([`docs/forecasting-preprint-draft.md`](docs/forecasting-preprint-draft.md)), and the segregated `CC BY-NC 4.0` AlphaFold Kinome technical note ([`docs/kinome/kinome-preprint-draft.md`](docs/kinome/kinome-preprint-draft.md)).
