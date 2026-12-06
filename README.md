# Vitiligo Initiative

<p>
  <a href="https://github.com/recepsirin/vitiligo-initiative/actions/workflows/ci.yml"><img src="https://github.com/recepsirin/vitiligo-initiative/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.11%2B-blue.svg" alt="Python 3.11+"></a>
</p>

> **Open, verifiable evidence for vitiligo research.** Every source is public, every answer is cited, and every forecast is sealed before we look at its results.

Research and education software, not medical advice.

## What is here

| | What it does | Start with |
|---|---|---|
| **Evidence Engine** | One searchable corpus of PubMed, PMC, Crossref, GEO and the WHO ICTRP network (14,914 documents and 2,239 vitiligo trials: 1,043 registered, 673 from sixteen registries reached only through WHO ICTRP, and 1,196 known only from a paper). Hybrid sparse-dense retrieval (`BM25 + BGE-small-en-v1.5` IDF-adaptive RRF; 90% Hit@1 / 100% Hit@5 on exact biomedical IDs, 100% human/clinical share on conceptual queries) with evidence levels, a clinician-facing trial-results table, and a live `Validations & Safety` tab (`GET /api/validations`) verifying all 22 cryptographic pre-registration seals and translational audits on demand. | `vitiligo serve` · `vitiligo search --mode hybrid` |
| **JAK-inhibitor atlas** | Every registered vitiligo trial of a JAK-family drug, linked across registries, with posted outcomes, plus one harmonized arm × endpoint × week table and results curated from papers ([`curation/`](curation/)). | `vitiligo report jak` · `vitiligo report jak-arms` |
| **Scenario model** | Bayesian ordered-probit MBMA (`v0.2` default) of responder rates by drug, dose and week, judged only on unseen trials. Sixty sealed forecast records (59 response-rate including 18 prospective simple log-odds baselines, plus 1 randomized-withdrawal durability forecast) and 22 SHA-256-verified pre-registrations (`v0.3`–`v0.8`, VoI, durability, $S_{\text{TRM}}$ / $S_{\text{McSC}}$ across bulk, scRNA-seq, 8 µm Visium HD spatial, causal `JAK1` siRNA explants / IFN-$\gamma$ melanocytes, multi-context human TCRβ / neutrophils / HCQ / skin, melanocyte developmental staging & phenolic stress, ectodermal lineage / suction-blister proteomics / endothelium-free FACS `Pmel` `S_TRM`, `Mitf`–ISG McSC / skin immune niche / UVB / hairless-skin conservation, human 4-tissue `CD8+` scRNA+scTCR / fluoxetine / microbiome / ear-skin, and peripheral blood); challenger `v0.5` won the resolved prospective STOP-V1/V2 T-VASI50 test by +4.19 nats. | [`docs/jak-scenario-model.md`](docs/jak-scenario-model.md) · [`forecasts/`](forecasts/README.md) |
| **Discovery loop** | Tests claims on held-out trials and controls the false discovery rate at 10% across an open-ended stream; every test is recorded. | [`docs/discovery-loop-plan.md`](docs/discovery-loop-plan.md) |
| **Mechanisms** | Six verified falsifiable hypotheses (`vitiligo mechanism verify`: `6/6` pass) from biology to clinical outcome, each with its evidence on a causal ladder, the strongest rival explanation, and the test that separates them. | `vitiligo mechanism list` · [`docs/mechanisms/`](docs/mechanisms/README.md) |
| **Knowledge graph** | 17,173 drugs, genes, diseases, adverse events, trials and interventions linked by 92,839 relations, each with its evidence: the paper, trial record or database entry, and the sentence where its licence allows. About two-fifths of the relations (39,279) are measurements: what trials posted to ClinicalTrials.gov or printed in their papers, each beside its comparator; and gene expression and co-expression measured in vitiligo skin, in bulk and single-cell GEO series. Released openly on Hugging Face (CC BY 4.0; ICTRP-derived relations under WHO's terms, ChEMBL- and DrugCentral-derived ones under CC BY-SA 4.0). | [Dataset card](https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph) · `vitiligo graph release` |
| **Relation extractor** | A BiomedBERT model fine-tuned to read which drugs, diseases and genes a paper relates, and how. It fills the knowledge graph from the full texts PubTator does not read, and every edge it adds cites its sentence. BioRED test F1 0.730 for the related pair, 0.602 with its type. A hand check of its previous version found 45 of 60 loaded relations correct (75%). | [Model card](https://huggingface.co/re-cep/vitiligo-relation-extractor) · `vitiligo relations evaluate` |
| **Relational GNN & Reranker** | A relational graph attention network (4 heads, asymmetric `ComplEx` Hermitian decoder) over 1,936-D multimodal node features, and a Stage-2 dense cross-encoder that reranks its top 81 drugs (5-fold out-of-fold accuracy 82.1%, AUROC 0.8890, on 56 hand-labelled training drugs). Screens 939 drugs across multi-target pathways: $T_{\text{RM}}$ disarmament, stem cell regeneration, and GSE256271 `PDE4B` non-responder barrier suppression. | [Model card](https://huggingface.co/re-cep/vitiligo-relational-gnn) · `vitiligo gnn rerank` · [Live Screening](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) |
| **CellGemma Perturbation Benchmarks & Immunome Atlas** | Pre-registered 6-stage, **8-decoder** empirical audit and **6-lineage / 8-donor** perturbation atlas of Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) across three primary human vitiligo cohorts (`GSE272551`, `GSE231794` [135,256 single PBMCs], `GSE203262`; **515 unified benchmark runs**). All 4 cancer-line small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex`), CD4⁺-line CRISPRi (`jurkat`), and TME therapies (`tisch`) failed locked control gates; **both** human PBMC cytokine decoders (`parse` & `dong`) passed independently (`AUROC 1.000`, $p = 0.0286$ each), agreed strongly across 6 isolated immune lineages ($r = +0.751$, $p = 1.92\times 10^{-16}$, 95.2% sign agreement), recovered receptor-grounded `IL7R`/`IL2RB` specificity and dual-decoder `IL7` `FOXP3` suppression in PV Tregs, and identified biological-replicate `CD8+` `IL15` $\Delta S_{\text{TRM}}$ ceiling blunting ($g = -4.26$, $p = 0.026$). | [Benchmark dataset](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark) · [`docs/cellgemma-immunome-atlas-result.md`](docs/cellgemma-immunome-atlas-result.md) · [`docs/cellgemma-multidecoder-result.md`](docs/cellgemma-multidecoder-result.md) |
| **Translational Discovery Suite** | Interactive public web application on Hugging Face Spaces: explores in silico multi-target synergies, every vitiligo trial in the corpus (2,239, registered or known only from a paper), phase 3 topline response rates, the pre-registered $T_{\text{RM}}$ Relapse Index ($S_{\text{TRM}}$), maintenance pharmacoeconomics, and open research data downloads. | [Live Space](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) · [Methods &amp; Dossiers](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#methods-dossiers) |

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
- **An arm must still be reporting the group that was randomised.** One trial reads
  45.5% of 33 at week 24 and 100% of 9 at week 156: the rate climbs because the
  denominator collapses.
- **Where a trial reported both a blinded central reading and the site's own, the
  central one is used.** It is consistently the lower of the two.
- **Facial and whole-body scores never mix**, and a drug given with phototherapy is
  a different intervention from the drug alone.

Figures after week 24 appear in their own column, labelled: these trials put every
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
| **Pre-registrations & Seals** | 22 SHA-256-verified pre-registrations sealing models, baselines, skin (bulk, scRNA-seq, 8 µm Visium HD spatial, causal human perturbations), multi-context human TCRβ/neutrophils/HCQ, melanocyte staging & phenolic stress, ectodermal lineage / suction-blister proteomics / FACS `Pmel` `S_TRM`, `Mitf`–ISG McSC / skin immune niche / UVB / hairless-skin conservation, human 4-tissue `CD8+` scRNA+scTCR / fluoxetine / microbiome / ear-skin, and peripheral blood validations before evaluation (`scripts/model/verify_preregistrations.py`). | [`model-v0.5`](docs/model-v0.5-preregistration.md) · [8 µm Spatial proof](docs/durability/spatial-visium-result.md) · [`Mitf`–ISG, niche & hairless skin](docs/repigmentation/mitf-niche-uvb-vitiligo-result.md) · [Human `CD8+` scTCR & microbiome](docs/durability/human-trm-fluoxetine-microbiome-result.md) |
| **Clinical Concepts & Health Econ** | Outcome 1 spread arrest definition, Outcome 2 follicular repigmentation, Outcome 3 $T_{\text{RM}}$ durability models, mechanism causal ladders, and HEOR maintenance comparisons. | [`spread/arrest-definition-draft.md`](docs/spread/arrest-definition-draft.md) · [`repigmentation/`](docs/repigmentation/README.md) · [`durability/`](docs/durability/README.md) · [`mechanisms/`](docs/mechanisms/README.md) · [`safety-access/`](docs/safety-access/README.md) |
| **Working Manuscripts** | Full-text preprint drafts detailing the Evidence Engine (`v1.4`, 10 vector SVG figures + runtime benchmark) and sealed prospective Bayesian forecasting (`v0.3`, 3 vector SVG figures), with offline HTML/PDF rendering (`scripts/review/render_preprints.py`). | [`methods-preprint-draft.md`](docs/methods-preprint-draft.md) · [`forecasting-preprint-draft.md`](docs/forecasting-preprint-draft.md) |

See the complete index and table of contents in **[`docs/README.md`](docs/README.md)**.

[CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) (no public issues for vulnerabilities) · [CHANGELOG](CHANGELOG.md)

## Status

v1.1.0 is tagged. The Evidence Engine runs local-first (`vitiligo serve`), while the static [Translational Discovery Suite](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) is live on Hugging Face Spaces. The test suite is the quality gate: CI runs everything that needs no local corpus, and `./scripts/audit/smoke-all.sh` runs the full local gate.

## Community and citation

Questions and ideas: [Discussions](https://github.com/recepsirin/vitiligo-initiative/discussions). Bugs: [Issues](https://github.com/recepsirin/vitiligo-initiative/issues). Support: [GitHub Sponsors](https://github.com/sponsors/recepsirin). Licensed [Apache 2.0](LICENSE) ([NOTICE](NOTICE)).

If you use this software in research, cite the repository. Two preprints are in preparation: the engine ([`docs/methods-preprint-draft.md`](docs/methods-preprint-draft.md)) and the sealed-forecast work ([`docs/forecasting-preprint-draft.md`](docs/forecasting-preprint-draft.md)).
