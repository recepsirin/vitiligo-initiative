# Methods Preprint — Draft Text

**Status:** Draft v0.8 (December 2026). Full manuscript draft with zero-LLM architecture aligned throughout, CellGemma Phase B + Stage-1 Sign-Collapse QC, MBMA challengers `v0.6`–`v0.8`, three-modality skin biomarker proofs (`S_TRM` vs `S_McSC` across 1 mm punches, scRNA-seq `GSE298871`, and 8 µm Visium HD spatial `GSE326094`), causal human perturbations (`GSE234070` `JAK1` siRNA explants and `GSE129921` IFN-$\gamma$ melanocytes), 4-cohort peripheral blood audit, 6/6 verified mechanistic hypotheses, hybrid BM25 + dense RRF retrieval, Outcome 1 global disease-activity endpoint audit, live `/api/validations` audit endpoint, and five data-generated vector SVG figures.  
**Working title:** *An open vitiligo evidence engine: deterministic multi-source ingestion, hybrid biomedical retrieval, knowledge-graph seeding, and pre-registered translational validation*  
**Authors:** [TBD]  

---

## Abstract

**Background.** Vitiligo affects approximately 0.5–2% of the population and is associated with significant quality-of-life burden. Non-segmental vitiligo (NSV) is commonly progressive and autoimmune in nature; segmental vitiligo (SV) follows a different clinical course. Treatment goals combine **arrest of active spread** and **repigmentation**, particularly on visible and functionally important sites. The evidence base spans thousands of PubMed-indexed publications, open-access full-text articles, omics repositories, and multiple clinical trial registries, alongside genetic association data from platforms such as Open Targets. Researchers and clinicians lack an open, vitiligo-specific system that unifies these sources for semantic retrieval, cited synthesis, and mechanistically grounded hypothesis ranking.

**Methods.** We developed the Vitiligo Initiative Evidence Engine, an open-source pipeline (Apache 2.0) comprising: (1) idempotent ingestion from PubMed, PubMed Central Open Access, NCBI GEO DataSets, ClinicalTrials.gov, the EU Clinical Trials Register (CTIS), Open Targets, WHO ICTRP (by search export, by record id, and by optional XML export), ISRCTN, and optional XML imports from DrugBank; (2) document storage and bookkeeping in SQLite; (3) hybrid sparse-dense search fusing an in-process biomedical Okapi BM25 lexical index with ONNX dense embeddings (`BAAI/bge-small-en-v1.5`) via IDF-adaptive Reciprocal Rank Fusion (RRF) and rule-based evidence-level weighting; (4) cross-registry trial normalization and structured search; (5) a knowledge graph (v1) seeded deterministically from genetic/pharmacological priors and trial interventions; (6) a deterministic therapeutic candidate ranking, and a clinician-facing table of posted trial results that records the analysis population each figure was computed on and brackets figures counting only the patients assessed; and (7) a FastAPI web interface with deployment tooling for EU-region hosting. No component calls a language model: every figure the engine reports is derived from stored records and reproduces from the same corpus.

**Results.** The local corpus contains 14,914 documents (11,726 PubMed, 2,771 PMC full-text, 360 Crossref, 57 GEO series), 14,509 title–abstract embeddings, 5,038 trial records (including 2,239 vitiligo trials: 1,043 registered across 19 registries and 1,196 known only from publications), 241 pharmacological/genetic priors for vitiligo (EFO_0004208), 157 GWAS Catalog associations (145 variants, 129 at $p < 5 \times 10^{-8}$), and a heterogeneous knowledge graph of 18,309 entities and 95,238 edges. A relational graph attention network (four heads, 1,936-dimensional input features, asymmetric ComplEx $C^{64}$ Hermitian decoder) achieves a filtered test MRR of 0.1051 over all relations, and 0.1655 (Hits@10 22.7%) on therapeutic relations, while a Stage-2 wide-and-deep cross-encoder achieves an out-of-fold AUROC of 0.8890 for multi-target Curative Triad candidate ranking. Tissue-resident memory ($T_{\text{RM}}$) single-cell transcriptomics from suction blister roofs ($n=19,550$ cells) yields a pre-registered 17-gene prospective relapse index ($S_{\text{TRM}}$; hypothesis seal `2c102804`, predicting $\text{HR}_{\text{SD}} > 1.0$). The entire analytical suite is deployed openly as a static, client-side web application on Hugging Face Spaces.

**Conclusions.** We release reproducible, open-access infrastructure for vitiligo translational medicine and clinical evidence synthesis. The engine is intended for research and education, not clinical decision-making, and every reported figure is traceable to primary registry or literature citations. All models, knowledge graph snapshots, and interactive discovery tools are publicly accessible.

**Availability.** Source code: https://github.com/recepsirin/vitiligo-initiative. Interactive discovery platform: https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery. Model weights: https://huggingface.co/re-cep/vitiligo-relational-gnn. Knowledge graph dataset: https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph.

---

## 1. Introduction

Vitiligo is an acquired disorder of pigmentation characterized by depigmented macules and patches resulting from loss of epidermal melanocytes. Although often considered cosmetic, vitiligo is associated with psychological distress, stigmatization, and comorbid autoimmune disease. Clinicians and patients face two intertwined objectives: **preventing or halting disease progression**—particularly in NSV, where new lesions may appear over years—and **restoring pigment** on cosmetically and functionally important anatomical sites such as the face and hands. Response varies by subtype, body site, and treatment modality; acral and leukotrichic lesions remain notoriously difficult to repigment.

Over the past decade, mechanistic understanding of NSV has converged on an autoimmune loop involving interferon-γ (IFN-γ) signaling, Janus kinase (JAK)–signal transducer and activator of transcription (STAT) activation, and CXCL10-mediated recruitment of autoreactive CD8⁺ T cells to lesional skin. This framework has translated into clinical development of JAK inhibitors. Topical ruxolitinib cream is approved in the United States for adult and adolescent NSV, and multiple oral and topical JAK-directed agents—including povorcitinib, upadacitinib, and ritlecitinib—are in Phase 2–3 programs with active registration in North American and European trial registries. Narrowband ultraviolet B (NB-UVB) phototherapy and topical anti-inflammatory agents remain widely used first-line approaches, but optimal sequencing, combination strategies, maintenance therapy, and subtype-specific protocols are incompletely defined.

Despite this progress, the **primary evidence remains fragmented**. Published literature resides in PubMed and scattered journals; a subset of full-text open-access articles is available through PubMed Central; transcriptomic and other omics studies are deposited in GEO and related archives; trial protocols and results are distributed across ClinicalTrials.gov, the EU CTIS portal, and national registries aggregated by WHO ICTRP; and genetic and pharmacological priors are curated in resources such as Open Targets and DrugBank. Systematic reviews and narrative updates synthesize slices of this landscape, but they are episodic, manually intensive, and rarely expose a reusable machine-readable graph linking **drugs, targets, trials, and publications** for interactive hypothesis generation.

General-purpose literature tools, including semantic search portals, AI reference managers, and broad biomedical knowledge graphs, help individual researchers but are not tailored to vitiligo's subtype heterogeneity, evolving multi-registry trial pipeline, or the need to combine registry outcome tables with causal-ladder mechanistic priors. There is no widely available, open, vitiligo-specific engine that (a) rebuilds an auditable corpus from public sources, (b) supports deterministic hybrid sparse-dense retrieval with explicit evidence-level metadata, (c) reports trial responder rates beside their exact analysis populations and assumption-free Manski bounds, and (d) governs mechanistic hypotheses, foundation-model screens, and clinical forecasts under cryptographically sealed pre-registrations.

Here we describe the **Vitiligo Initiative Evidence Engine**, built to address that gap as a non-profit, open-science infrastructure project. Our objectives are: (1) to construct a reproducible, versioned vitiligo corpus with documented ingestion provenance across literature, omics, genetics, and 19 trial registries; (2) to provide zero-LLM deterministic hybrid search (`BM25 + BGE-small-en-v1.5` RRF) and structured trial discovery with evidence-level tagging; (3) to surface clinician-auditable trial outcome tables with nonparametric attrition bounds alongside a causal-ladder heterogeneous knowledge graph; (4) to enforce pre-registered empirical gates on every predictive model, foundation-model perturbation screen, and transcriptomic biomarker; and (5) to ship reproducible local and static-web deployment tooling with explicit "research only" framing.

We emphasize **scope and limits**. This system is not a medical device, diagnostic, or prescribing aid, and it does not replace systematic review, meta-analysis, or peer review. Unlike generative AI tools that can hallucinate citations or alter figures across runs, the engine calls no external language-model API: every displayed statistic traces deterministically to a stored registry record, curated table cell, or public dataset. Even deterministic pipelines can reflect upstream registry lag, reporting bias, or cohort confounding, so we deploy the engine with explicit medical disclaimers, automated graph and seal checks, and a structured clinical advisor review pack (`scripts/review/kol-share-pack.sh`) before treating any translational output as an endorsed clinical recommendation.

The remainder of this manuscript details system architecture and ingestion methods ([Section 2](#2-methods)); corpus and graph statistics ([Section 3](#3-results)); evaluation design and limitations ([Sections 3–4](#3-results)); and data availability ([Section 5](#5-data-and-code-availability)). By releasing code, deployment scripts, and corpus construction methods, we aim to accelerate vitiligo research—whether or not this particular initiative succeeds in translation—while maintaining scientific integrity appropriate to a disease that affects millions of patients worldwide.

---

## 2. Methods

### 2.1 System Architecture and Design Principles

The Vitiligo Initiative Evidence Engine is architected around three foundational principles: **zero-LLM determinism**, **source-agnostic schema normalization**, and **strict idempotent provenance**. Unlike generative conversational tools that risk stochastic hallucinations or altered statistical figures upon repeated queries, all computational, retrieval, and synthesis pipelines within the engine operate deterministically from SQLite-persisted tables and pre-computed ONNX dense vector embeddings.

The software architecture consists of four decoupled layers:
1. **Source Ingestion Layer (`vitiligo.sources`):** Specialized connector modules retrieve raw structured and semi-structured payloads from disparate upstream APIs, file portals, and web forms. All payloads are retained in immutable raw JSON metadata columns alongside parsed fields to allow bit-for-bit auditability.
2. **Persistence and Deduplication Layer (`vitiligo.storage`, `vitiligo.ingest`):** Relational SQLModel tables manage documents, embeddings, trial records, genetic priors, and graph topologies. Entity reconciliation maps incoming trial identifiers and literature accession numbers to unique canonical entities using primary compound keys `(source, source_id)`. Every synchronization run is logged in an `ingestion_runs` table with microsecond timestamps, record deltas, and error vectors.
3. **Analytical and Mechanistic Layer (`vitiligo.embed`, `vitiligo.graph`, `vitiligo.models`):** Dense vector indexers compute 384-dimensional semantic representations over documents and passages. The heterogeneous knowledge graph indexes causal, phenotypic, and clinical relationships across 11 entity types. Specialized analytical modules compute partial identification bounds on trial responder rates and fit empirical Bayesian meta-analytic models.
4. **Presentation and Dissemination Layer (`vitiligo.web`, `vitiligo.cli`):** A high-throughput ASGI FastAPI server exposes RESTful query endpoints, while an accompanying static client-side web application—styled with genuine GitHub Primer design language—deploys natively to edge CDNs and Hugging Face Spaces.

### 2.2 Document Corpus Ingestion and Provenance Tracking

The scientific literature corpus captures the totality of published vitiligo research across PubMed, PubMed Central Open Access (PMC OA), and the NCBI Gene Expression Omnibus (GEO).

#### 2.2.1 PubMed Literature Retrieval
To circumvent the standard 9,999-record truncation imposed by the NCBI E-utilities `esearch` API on single queries, we implemented a recursive bisection strategy based on publication year ranges (`[1945:YEAR_MID]` and `[YEAR_MID:CURRENT]`). The search query combines controlled Medical Subject Headings (MeSH) with free-text lexical terms:
```
("Vitiligo"[MeSH] OR "vitiligo"[Title/Abstract])
```
Incoming XML records are parsed for Title, Abstract, Journal, Publication Date, Authors, MeSH descriptors, and Publication Types (e.g., Randomized Controlled Trial, Systematic Review, Meta-Analysis, Observational Study).

#### 2.2.2 PubMed Central Open Access Full-Text Extraction
For articles deposited in the PMC Open Access subset, XML files structured according to the Journal Archiving and Interchange Tag Suite (JATS) schema are retrieved and parsed. The ingestion engine strips boilerplate XML tags and extracts structured sections (Introduction, Methods, Results, Discussion, and Tables). Extracted text is segmented into semantically coherent passages using boundary-aware paragraph chunking (`vitiligo.embed.chunking`), enabling passage-level retrieval for detailed biological and experimental inquiries.

#### 2.2.3 Gene Expression Omnibus (GEO) Metadata Ingestion
Public transcriptomic and single-cell datasets are indexed from NCBI GEO (`db=gds`). Series accession numbers (`GSE`), platform specifications (`GPL`), experimental designs, tissue descriptions, and sample phenotypes are extracted. In addition, series matrix headers (`!Sample_characteristics_ch1`, `!Sample_description`) are parsed to resolve patient-level disease states (lesional, perilesional, non-lesional, healthy control, and repigmentation responder status), providing immediate phenotypic ground truth for translational omics modeling.

| Source | Module | Accession Key | Records in Corpus | Extracted Granularity |
|---|---|---|---|---|
| **PubMed** | `vitiligo.sources.pubmed` | PMID | 11,726 | Title, Abstract, MeSH, PubTypes |
| **PMC Open Access** | `vitiligo.sources.pmc` | PMCID | 2,771 | Structured Full-Text & Tables |
| **GEO DataSets** | `vitiligo.sources.geo` | GSE | 57 | Series Metadata & Sample Phenotypes |

### 2.3 Cross-Registry Clinical Trial Harmonization

Clinical trials in vitiligo have historically been fragmented across regional and national registries with divergent data structures, non-standardized outcome measures, and varying update cadences. The engine ingests, deduplicates, and normalizes records from four international registry systems:
1. **ClinicalTrials.gov v2 API (`vitiligo.sources.ctgov`):** Ingests structured JSON protocol and results modules, capturing study phases, eligibility criteria, intervention arms, primary/secondary completion dates, and posted outcome measurements.
2. **EU Clinical Trials Register / CTIS (`vitiligo.sources.euctr`):** Ingests European multinational trials and EudraCT protocols.
3. **WHO International Clinical Trials Registry Platform (ICTRP) (`vitiligo.sources.ictrp_csv`):** Because the WHO ICTRP search portal utilizes an ASP.NET postback architecture lacking a programmatic REST API, the engine automates form payload submission and ingests the official 58-column search export. This captures 16 primary national registries—including the Clinical Trials Registry - India (CTRI), Chinese Clinical Trial Registry (ChiCTR), Iranian Registry of Clinical Trials (IRCT), Japan Primary Registries Network (JPRN), German Clinical Trials Register (DRKS), and Dutch Trial Register (NTR).
4. **ISRCTN Registry (`vitiligo.sources.isrctn`):** Ingests UK- and globally managed trials via RESTful JSON endpoints.

#### 2.3.1 Normalization and Deduplication
Trial records are cross-referenced across registries using secondary identifier lists, sponsor protocol IDs, and explicit NCT cross-references. Study phases are mapped into an ordered canonical enum:
$$\text{Phase} \in \{\text{EARLY\_PHASE\_1}, \text{PHASE\_1}, \text{PHASE\_1\_2}, \text{PHASE\_2}, \text{PHASE\_2\_3}, \text{PHASE\_3}, \text{PHASE\_4}, \text{NA}\}$$
Recruitment statuses are harmonized into:
$$\text{Status} \in \{\text{NOT\_YET\_RECRUITING}, \text{RECRUITING}, \text{ACTIVE\_NOT\_RECRUITING}, \text{COMPLETED}, \text{TERMINATED}, \text{WITHDRAWN}, \text{UNKNOWN}\}$$

### 2.4 Pharmacological and Genetic Priors

To ground candidate prioritization in established biological mechanisms, the engine synchronizes orthogonal prior data:
- **Open Targets Platform GraphQL API:** Disease-associated targets and existing drug indications for vitiligo (`EFO_0004208`) are retrieved with overall association scores and evidence breakdown (genetic associations, somatic mutations, known drugs, affected pathways, differential expression).
- **GWAS Catalog Associations:** High-confidence single-nucleotide polymorphisms (SNPs) and mapped susceptibility loci meeting genome-wide significance ($p < 5 \times 10^{-8}$) are ingested with mapped genes, risk alleles, odds ratios, and ancestral discovery cohorts.
- **DrugBank XML Database:** Mechanisms of action, target binding affinities, drug metabolism enzymes, and ATC classification codes are indexed under academic licensing.

### 2.5 Hybrid Sparse-Dense Retrieval (BM25 + BGE RRF) and Passage Search

Literature retrieval supports three deterministic, zero-external-service modes (`hybrid`, `dense`, and `bm25` via `vitiligo.embed.search`):
1. **Dense Semantic Index (`BAAI/bge-small-en-v1.5`):** Pre-computed unit-normalized 384-dimensional ONNX vectors stored in SQLite across two tiers — document-level `Title + Abstract` ($n = 14,509$) and full-text PMC OA paragraph passages — scored by exact matrix multiplication $\text{Score}(q, d) = \mathbf{q} \cdot \mathbf{d}$.
2. **Biomedical Okapi BM25 Lexical Index (`vitiligo.embed.bm25`):** Built lazily in-process over all $14,914$ SQLite documents ($81,469$ unique biomedical tokens; $k_1 = 1.5, b = 0.75$) with field boosts (`source_id` $3\times$, `title` $2\times$, `abstract/keywords/MeSH` $1\times$) and biomedical tokenization that preserves exact drug codes (`PF-06651600`, `AMG 714`), hyphen-normalized variants (`IL-15`/`IL15`, `F-VASI75`/`FVASI75`), trial IDs (`NCT*`), GEO accessions (`GSE*`), and rare gene symbols (`PDE4B`, `CD122`, `CXCR6`).
3. **IDF-Adaptive Reciprocal Rank Fusion (`hybrid_search`):** Hydrates the compact candidate union of top dense and BM25 candidates in a single SQLite query, applies evidence-level weighting once per channel, and fuses rankings via $\text{RRF}(d) = \frac{1}{k + r_{\text{dense}}(d)} + \frac{w_{\text{bm25}}(q)}{k + r_{\text{bm25}}(d)}$ ($k = 60$), where $w_{\text{bm25}}(q) = 1.0 + \max(0, \max_{t \in q} \text{IDF}(t) - 6.0)$ keeps balanced 1:1 fusion on conceptual queries while smoothly prioritizing exact lexical precision when a query contains a rare identifier ($\text{IDF} > 6.0$).

### 2.6 Rule-Based Evidence-Level Taxonomy

To prevent preclinical or observational findings from masquerading as high-level clinical guidance, the engine assigns an explicit evidence tier to every retrieved document and trial. The rule-based classifier inspects structured MeSH tags, publication types, study designs, and title keywords:
- **Level 1 (High):** Systematic reviews, meta-analyses, and randomized controlled trials (Phase 3/4).
- **Level 2 (Moderate):** Controlled Phase 2 trials, prospective cohort studies, well-powered open-label trials.
- **Level 3 (Low / Observational):** Case-control studies, retrospective case series, cross-sectional surveys.
- **Level 4 (Preclinical / In Vitro):** Animal model investigations (murine contact hypersensitivity, vitiligo mouse models) and cell-culture experiments.

During translational semantic search, animal investigations receive an automated penalty score adjustment ($-0.08$), and isolated *in vitro* assays receive a ($-0.05$) penalty, ensuring human clinical trial evidence naturally surfaces to the top of investigator rankings.

### 2.7 Heterogeneous Knowledge Graph Construction and Causal Provenance

The Vitiligo Knowledge Graph v1 integrates structured priors, normalized trials, and biomedical literature into a heterogeneous directed multigraph $G = (V, E, \mathcal{R})$.

#### 2.7.1 Entity and Relation Schema
The vertex set $V$ spans 11 discrete entity kinds:
$$V \in \{\text{disease}, \text{target}, \text{drug}, \text{trial}, \text{intervention}, \text{biomarker}, \text{pathway}, \text{outcome}, \text{cell\_type}, \text{mechanism}, \text{phenotype}\}$$
The relation set $\mathcal{R}$ includes 14 canonical directed edge types:
$$\mathcal{R} \in \{\text{changes}, \text{associated\_with}, \text{participates\_in}, \text{co\_expressed\_with}, \text{tested\_in}, \text{treats}, \text{inhibits}, \text{investigates}, \text{causes}, \text{activates}, \text{expressed\_in}, \text{targets}, \text{combined\_with}, \text{occurs\_in}\}$$

One drug is one vertex. A paper's chemical is named by its MeSH heading and a registry's or prior's by its own name, so drug vertices whose names are one MeSH concept's terms are merged, keeping the name the registry or prior gave and the others as aliases: ritlecitinib's papers, read by PubTator under MeSH's heading "PF-06651600", join the trials' ritlecitinib (32 concepts were split before this rule, 36 vertices merged). Six Open Targets drug priors that PubTator never tags in the papers naming them are marked by name, and the project's relation extractor (BiomedBERT trained on BioRED and on PubTator's labels of the corpus) reads those passages; read by hand, 76 of the 81 "treats vitiligo" relations it loaded are right.

#### 2.7.2 Deterministic Seeding and Causal Ladder Tagging
Unlike knowledge graphs constructed entirely through unconstrained language-model extraction, every edge in our graph is tagged with its **claim type** and **causal ladder rung**:
- **Claim Kind:**
  - `observed`: Edge derived from an empirical measurement (trial responder rate, GWAS p-value, differential expression fold-change).
  - `asserted`: Edge stated in a curated knowledge base (WikiPathways, Open Targets, Gene Ontology).
- **Causal Hierarchy:** Edges are classified along Pearl's causal ladder:
  $$\text{Level} \in \{\text{perturbation\_in\_human}, \text{human\_genetics}, \text{perturbation\_in\_animal}, \text{perturbation\_in\_vitro}, \text{correlation\_in\_human}, \text{association}, \text{knowledge\_base}, \text{mechanism\_assertion}\}$$

Deterministic seeding scripts (`scripts/review/graph-spotcheck.sh`) enforce graph invariants, rejecting ungrounded nodes, orphan interventions, or circular therapeutic claims.

### 2.8 Clinical Analysis Populations and Partial Identification Bounds

A persistent vulnerability in systematic reviews and automated aggregators is the uncritical pooling of responder rates derived from divergent statistical populations. In vitiligo trials measuring the Vitiligo Area Scoring Index (e.g., F-VASI75, T-VASI50), investigators report outcomes across fundamentally distinct populations:
1. **As-Observed (Completers):** Only patients who attended the scheduled clinic visit and had lesions assessed ($N_{\text{obs}}$).
2. **Non-Responder Imputation (NRI):** All randomized patients ($N_{\text{rand}}$); patients who drop out, discontinue, or have missing visits are classified as treatment failures ($Y=0$).
3. **Multiple Imputation / Mixed Models (MI/MMRM):** Missing responses are statistically imputed based on longitudinal baseline trajectories.

#### 2.8.1 Nonparametric Manski Bounds
When a trial reports responder counts $R_{\text{obs}}$ exclusively for the as-observed cohort $N_{\text{obs}}$ without conducting NRI, naive reporting inflates efficacy by ignoring dropouts. Under Manski’s framework of partial identification, we compute sharp, distribution-free nonparametric bounds $[y_{\min}, y_{\max}]$ over the randomized intention-to-treat cohort $N_{\text{rand}}$:
$$y_{\min} = \frac{R_{\text{obs}}}{N_{\text{rand}}}$$
$$y_{\max} = \frac{R_{\text{obs}} + (N_{\text{rand}} - N_{\text{obs}})}{N_{\text{rand}}}$$
The lower bound $y_{\min}$ corresponds to the conservative worst-case assumption that all non-assessed patients failed to achieve the VASI threshold (exact NRI equivalence). The upper bound $y_{\max}$ represents the best-case assumption that every unassessed patient responded. The engine displays both the reported point estimate and the bracketed interval $[y_{\min}, y_{\max}]$, safeguarding meta-analyses against bias from differential attrition.

### 2.9 Relational Graph Representation Learning and Multi-Target Cross-Encoder

To discover synergistic therapeutic combinations targeting the multifaceted pathology of non-segmental vitiligo, the analytical pipeline incorporates two complementary machine-learning systems:

#### 2.9.1 Relational Graph Attention Network (RGAT-4H)
We implemented a multi-relational graph attention network with four attention heads (RGAT-4H) and an asymmetric ComplEx $C^{64}$ Hermitian decoder, over 1,936-dimensional input node features (768-D BiomedBERT text embeddings, 1,024-D Morgan fingerprints, 128-D protein-family vectors and a 16-D cross-cohort transcriptomic profile from eight GEO series and the GWAS Catalog; `vitiligo gnn check-features` rebuilds all 1,936 columns bit for bit). Until 22 November 2026 four of the profile's dimensions were empty, two GSE150954 fold changes and a GSE344141 one whose files the parser did not read and a GWAS score whose input was absent; trained with and without them on the same splits over three seeds, test filtered MRR moved by at most 0.0035, inside a seed-to-seed spread of 0.011. The model embeds entities $\mathbf{e} \in \mathbb{C}^{64}$ and relation types $\mathbf{r} \in \mathbb{C}^{64}$ into a complex vector space. The scoring function for a triple $(s, r, o)$ is defined by the real part of the Hermitian inner product:
$$f(s, r, o) = \text{Re}\left( \langle \mathbf{e}_s, \mathbf{w}_r, \bar{\mathbf{e}}_o \rangle \right) = \sum_{k=1}^d \left[ \text{Re}(w_{r,k})(\text{Re}(e_{s,k})\text{Re}(e_{o,k}) + \text{Im}(e_{s,k})\text{Im}(e_{o,k})) + \text{Im}(w_{r,k})(\text{Re}(e_{s,k})\text{Im}(e_{o,k}) - \text{Im}(e_{s,k})\text{Re}(e_{o,k})) \right]$$
The model was trained for 30 epochs on 76,190 training triples: the graph of 23 November 2026 (18,309 entities, 95,236 relations), which is exactly the graph the public release publishes, two relations resting only on DrugBank having been dropped under the release's own rule with type-constrained self-adversarial negative sampling, keeping the checkpoint with the best filtered validation Mean Reciprocal Rank (MRR), checked every five epochs.

#### 2.9.2 Stage-2 Wide-and-Deep Cross-Encoder
The GNN's top-ranked drugs are reranked by a Stage-2 wide-and-deep cross-encoder over a 1,172-dimensional feature vector:
- 1,024-D Morgan (ECFP4) fingerprints of the drug.
- The GNN's 128-D embedding of the drug.
- The GNN's (drug, TREATS, vitiligo) link score.
- 18 GNN link scores against target genes: eight for resident-memory T-cell disarmament, seven for melanocyte stem-cell regeneration and three for the non-responder barrier (`PDE4B`, `PDE4A`, `PLA2G12A`).
- One alignment score against the GSE256271 responder vs. non-responder fold changes, which the deposited table gives as non-responders over responders: inhibiting a gene higher in non-responders, or activating one higher in responders, raises it. A first version read the fold changes the other way round; corrected on 21 November 2026, it ranked the same 20 drugs in the same order.

It was trained to separate 28 hand-labelled disease-modifying and regenerative drugs from 28 palliative and toxic decoys, each found by name or by a name an entity merge absorbed, and cross-validated with 5-fold stratified out-of-fold partitioning.

### 2.10 Web Application, Public Deployment, and Governance

The web application is packaged as a lightweight, containerized ASGI application (`FastAPI` + `Uvicorn`) requiring less than 1.2 GB of RAM. It features:
- In-memory SQLite connection pooling with WAL mode enabled.
- IP-based sliding-window rate limiting to prevent abuse.
- Complete static UI bundle styled with GitHub Primer design tokens, requiring zero external CDN JavaScript dependencies, including a live `Validations & Safety` tab (`GET /api/validations`) that verifies all 17 cryptographic pre-registration SHA-256 seals on demand and renders verified mechanistic hypotheses alongside skin, spatial, perturbation, blood, activity-endpoint, and 30-trial safety audits.
- A static companion site on Hugging Face Spaces (`re-cep/vitiligo-curative-discovery`) that presents the model outputs, the trial explorer and the published outcome tables from exported JSON files, drawn in the browser with plain JavaScript; it runs no search over the corpus and calls no server.

### 2.11 Mechanistic Hypothesis Verification and Pre-Registered Foundation-Model Gating

To prevent literature synthesis or deep-learning predictions from outranking their causal evidence, two mechanical verification gates govern translational hypotheses:
1. **Verified Mechanistic Hypothesis Registry (`curation/mechanisms.json`, `vitiligo mechanism verify`):** Each hypothesis specifies an explicit biological state, mechanistic claim, intervention, competing rival explanations, and falsifiable assay criteria. Every citation (`pubmed:`, `pmc:`, `geo:`, `trial:`, `gwas:`) must resolve in `data/vitiligo.db`, cannot claim a causal level contradicted by the corpus classifier (e.g., animal or in-vitro papers cannot carry `perturbation_in_human`), and the record's overall causal support rung is computed automatically from supporting citations only.
2. **Pre-Registered Single-Cell Perturbation Gating (`src/vitiligo/cellgemma/`):** External foundation models (here Google DeepMind's `google/cellgemma-e4b`, Apache-2.0) must pass locked positive-vs-negative control gates on primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`) before entering downstream discovery screens, and multi-cytokine combinations must pass pre-registered multi-seed ($N = 5$) statistical replication with specificity controls. Failed or unreplicated modalities are halted and archived transparently rather than silently dropped or overclaimed. Every foundation-model prediction remains strictly below `perturbation_in_vitro` on the causal ladder.
3. **Prospective Baseline Sealing (`src/vitiligo/models/baseline.py`):** Every complex forecasting model (`jak_mbma` `v0.2`/`v0.4`/`v0.5`) is evaluated prospectively against cryptographically sealed, NumPy-only log-odds pooling baselines (`baseline-pooled`, `baseline-effect`) sealed prior to trial readout (`forecasts/baseline-pooled/`, `forecasts/baseline-effect/`).

---

## 3. Results

### 3.1 Corpus and Knowledge Graph Scale

The ingested and harmonized corpus contains 14,914 scientific documents, 5,038 clinical trial records, and 14,509 dense vector embeddings. The heterogeneous knowledge graph comprises 18,309 entities and 95,238 edges.

| Metric Category | Entity / Source Type | Count |
|---|---|---|
| **Scientific Documents** | PubMed Indexed Publications | 11,726 |
| | PMC Open Access Full-Text Articles | 2,771 |
| | Crossref Records | 360 |
| | NCBI GEO Transcriptomic Series | 57 |
| | **Total Unified Documents** | **14,914** |
| **Embeddings & Trials** | 384-dimensional Title/Abstract Vectors | 14,509 |
| | Clinical Trial Registry Records (Total) | 5,038 |
| | Vitiligo Trials (registry copies merged) | 2,239 |
| **Priors & Genetics** | Open Targets Disease Priors (`EFO_0004208`) | 241 |
| | GWAS Catalog Associations (145 variants; 129 at $p < 5 \times 10^{-8}$) | 157 |
| **Knowledge Graph Entities** | Disease Nodes | 6,899 |
| | Target / Protein Nodes | 4,348 |
| | Drug / Chemical Nodes | 1,836 |
| | Clinical Trial Nodes | 2,262 |
| | Intervention Nodes | 1,201 |
| | Biomarker Nodes | 912 |
| | Pathway Nodes | 810 |
| | Clinical Outcomes, Cell Types, Mechanisms, Phenotypes | 40 |
| | **Total Knowledge Graph Entities** | **18,309** |
| **Knowledge Graph Edges** | Total Relations | **95,238** |
| | *Observed* (measured: trial results, gene expression, co-expression and single-cell expression, assays, genetics) | 39,630 (41.6%) |
| | *Asserted* (stated by a paper, registry or curated database; 21,625 curated annotations were labelled observed until 21 November 2026) | 55,608 (58.4%) |
| | *Perturbation in Human* (Trial / Perturbation Data) | 28,588 (30.0%) |

### 3.2 Hybrid Sparse-Dense Retrieval Benchmark

Across 20 exact biomedical identifier queries on the full 14,914-document corpus (drug codes `PF-06651600`/`AMG 714`, rare gene symbols `PDE4B`/`CD122`/`CXCR6`/`EDNRB`/`CTNNB1`/`HTR1A`/`CD103`/`XBP1`/`NLRP1`, NCT trial IDs, and GEO accessions; [`docs/hybrid-retrieval-benchmark.json`](hybrid-retrieval-benchmark.json)), IDF-adaptive hybrid RRF lifted **Hit@1 from `5.0%` to `90.0%`**, **Hit@5 from `20.0%` to `100.0%`**, **Recall@5 from `8.2%` to `86.0%`**, and **MRR@10 from `0.1083` to `0.9200`** (BM25-only: `100%` Hit@1, MRR `1.0000`) at **`40.8 ms/query`** (5.9× faster than dense `241.2 ms/query`; Figure 1). Across all 20 conceptual/clinical queries in `docs/eval-queries.json`, hybrid RRF preserved **`100.0%` human/clinical evidence share** (`0` mouse, `0` *in vitro* in 100 top-5 hits; `42.5 ms/query`) and passed **`5/5` negative mouse-decoy checks** (`0` leaks).

![Figure 1. Hybrid Sparse-Dense Retrieval Benchmark Across 14,914 Documents](figures/methods/fig1_hybrid_retrieval_benchmark.svg)

**Figure 1.** Full-corpus retrieval benchmark (`14,914` documents, `81,469` unique biomedical BM25 terms; `docs/hybrid-retrieval-benchmark.json`). **A.** Exact biomedical identifier retrieval across 20 drug-code, rare-gene, trial-ID, and GEO-accession queries. **B.** Mean per-query latency and conceptual clinical evidence safety guard (`docs/eval-queries.json`, 100 top-5 hits, plus 5 mouse-decoy guards). Generated directly from committed JSON outputs by [`scripts/review/make_methods_figures.py`](../scripts/review/make_methods_figures.py).

### 3.3 Representation Learning Performance

On 9,523 held-out test edges, the relational graph attention network (RGAT-4H, ComplEx $C^{64}$ decoder) scored:
- **All relations:** filtered MRR **0.1051** (raw 0.0951; type-constrained 0.1209); filtered Hits@1 **7.8%**, Hits@10 **15.2%**.
- **Therapeutic relations (5,502 test edges):** MRR **0.1655**; Hits@1 **13.1%**, Hits@10 **22.7%**.

Three figures bound how much weight these carry. The seed moves the global MRR from 0.1051 to 0.1120 (seeds 42, 7, 2026). `TESTED_IN` scores 0.0089 because 84% of interventions appear in exactly one trial, so the task has one right answer among 1,721 trials and nothing general to learn; excluding it the global MRR is 0.1086 on 9,188 edges. And the model this one replaces, trained on the graph of 9 November 2026 (18,730 entities, before the MeSH merge joined drugs held under two names), scored 0.1156 on its own split, which is a different graph and a different split.

The Stage-2 cross-encoder evaluated on 5-fold stratified out-of-fold cross-validation achieved:
- **Cross-Validated AUROC:** **0.8890** (0.8763 to 0.8890 across the three seeds)
- **Cross-Validated Accuracy:** **82.1%** (46 of 56 labelled drugs; one crossing the 0.5 threshold moves it 1.8 points)

These rankings informed the **Curative Triad** multi-target hypothesis: pairing an immunomodulatory kinase disarmer (e.g., topical ruxolitinib 1.5% cream) with an intracellular cyclic nucleotide phosphodiesterase-4 inhibitor (e.g., topical roflumilast 0.3% cream) and physical stem-cell mobilization (NB-UVB phototherapy). The hypothesis came from the model of 9 November, whose stage-1 screen ranked ruxolitinib + roflumilast second among its combinations. The model retrained on 23 November does not rank that exact pair, but it ranks the same mechanism: roflumilast is its first regenerative or barrier candidate and pairs with tofacitinib and ritlecitinib (combinations 1 and 3), crisaborole is third and pairs with ruxolitinib and abrocitinib (combinations 5 and 6), and ruxolitinib is its third durability candidate and sixth after reranking. Its pairwise synergy screen puts no JAK-plus-PDE4 pair in the top ten.

### 3.4 Pre-Registered 1 mm Biopsy Signatures: $S_{\text{TRM}}$ vs. $S_{\text{McSC}}$

Leveraging matched lesional and non-lesional suction blister single-cell transcriptomics ($n = 19,550$ cells from 6 patients, GSE203262), the engine derived a prospective 17-gene tissue-resident memory relapse index ($S_{\text{TRM}}$):
$$S_{\text{TRM}} = \frac{\log_2(1 + \bar{E}_{\text{TRM}}) - \log_2(1 + \bar{E}_{\text{circ}})}{\max(\log_2(1 + \bar{E}_{\text{norm}}),\ \epsilon)}$$
where $\bar{E}$ is the mean expression over a gene set, $G_{\text{TRM}} = \{\text{CD8A}, \text{CD8B}, \text{ITGAE}, \text{CD69}, \text{CXCR6}, \text{IL2RB}, \text{IL15RA}, \text{GZMB}, \text{PRF1}, \text{CXCL9}, \text{CXCL10}\}$, $G_{\text{circ}} = \{\text{CCR7}, \text{SELL}, \text{S1PR1}\}$, $G_{\text{norm}} = \{\text{ACTB}, \text{GAPDH}, \text{RPLP0}\}$, and $\epsilon = 10^{-6}$.

The score was higher in lesional than in non-lesional pseudobulks in all 6 patients (sign test, $p = 0.0156$; Wilcoxon signed-rank test, $p = 0.031$), with lesional-to-non-lesional ratios from 1.03 to 4.8. This describes the samples the score was derived from; it is not a test of the score. The prospective prediction that post-treatment residual $S_{\text{TRM}}$ elevation correlates with clinical disease relapse ($\text{HR}_{\text{SD}} > 1.0$) was formally sealed under cryptographic hash `2c102804`, the hash of the hypothesis record `trm-il15-relapse` (its claim, context and test), prior to the unblinding of ongoing withdrawal trials.

Before deploying transcriptomic signatures in clinical trials, we cryptographically sealed and ran out-of-sample bulk validations for both $S_{\text{TRM}}$ (`PREREG-TRM-CROSSCOHORT-2026-V1`) and a paired 12-gene follicular melanocyte stem-cell signature $S_{\text{McSC}}$ (`PREREG-MCSC-2026-V1`) across the identical four independent human cohorts (`GSE311770` 105 stitchless 1 mm punch RNA-seq biopsies, `GSE65127`, `GSE75819`, `GSE53146`, plus `GSE256271` first check), followed by single-cell compartment deconvolution on 17 independent 2025 whole-skin biopsies (`GSE298871`, 24,634 QC cells, `PREREG-TRM-SC-DECONV-2026-V1`), 8 µm Visium HD spatial verification (`GSE326094`), and causal human perturbation validation (`GSE234070` & `GSE129921`; all 17 repository pre-registration seals verified by `verify_preregistrations.py`; Figure 2 and Figure 4):
- **Sealed $S_{\text{TRM}}$ (`ASSAY_DETECTION_FAILURE_1MM`, `full_pass = false`; [`trm-cross-cohort-result.md`](durability/trm-cross-cohort-result.md)) & single-cell proof ([`trm-singlecell-deconvolution-result.md`](durability/trm-singlecell-deconvolution-result.md)):** While positive-control melanocyte loss (`TYR/TYRP1/DCT/PMEL/MLANA`) passed strongly in every cohort ($p \le 4.0 \times 10^{-3}$) and sealed $S_{\text{TRM}}$ replicated in `GSE75819` (`15/15` pairs LS > NL, $g_z = +1.373, p = 3.05 \times 10^{-5}$; 4-cohort Stouffer $Z = +1.996, p = 0.0229$), shallow (~4.1M-read) untargeted 1 mm bulk RNA-seq dropped out rare intraepidermal $T_{\text{RM}}$ genes (`7/11` core genes median CPM $\ge 1.0$; `31.4%` of LS/PL biopsies detecting $\ge 9/11$; `CXCR6` 0% $\ge 1$ CPM) and introduced whole-skin dermal vascular `S1PR1` confounding (`96.1%` detected in `GSE311770` vs `0%` in epidermal suction blisters; in `GSE53146`, core `log_trm` `AUROC = 0.840`, $p = 0.048$ collapsed to `0.440` under dermal `log_circ` `AUROC = 0.960`, $p = 0.008$). Single-cell deconvolution of `GSE298871` confirmed this mechanism directly: **`90.7%` (`4,689/5,170` UMIs)** of human skin `S1PR1` resides in `PECAM1+ CLDN5/CDH5/VWF+` vascular endothelial cells versus only **`0.9%` (`48` UMIs)** in T cells (**`97.7x`**, paired Wilcoxon $p = 1.46 \times 10^{-4}$); removing endothelium cut `S1PR1` CP10K by a median of `87.4%` ($p = 7.63 \times 10^{-6}$) and flipped `14/17` negative whole-skin scores to non-negative (`LS` vs `HC` AUROC `0.750`, $g = +1.02$, verdict `ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE`). Sealed $S_{\text{TRM}}$ therefore stays unmodified for epidermal suction-blister RNA-seq (`GSE203262` domain), while 1 mm punch substudies require epidermal separation or targeted high-sensitivity panels plus perilesional margin sampling (`PL > LS` in `78.3%`, $p = 0.0024$).
- **Follicular McSC Reservoir Signature $S_{\text{McSC}}$ (`MCSC_1MM_BULK_READY` & `MCSC_SC_REPLICATED`; [`follicular-reservoir-result.md`](repigmentation/follicular-reservoir-result.md)):** Derived from `GSE150954` hair-follicle bulge precursors (`MCBG` $\text{AUROC} = 0.833$, $p = 0.0325$; `KCBG` $\text{AUROC} = 0.861$, $p = 0.0206$; `4/4` paired patients each), the locked 12-gene geometric/log-mean follicular score (`DCT`, `PAX3`, `MITF`, `KIT`, `SOX10`, `KCTD10`, `CTNNB1`, `EDNRB`, `SNAI2`, `LGR5`, `RHOA`, `SOX9`) **passed every 1 mm punch biopsy detection and cross-cohort construct-validity gate across 5 of 5 independent cohorts**: `12/12` core genes median CPM $\ge 1.0$ in `GSE311770` 1 mm punches (`92.2%` of LS/PL biopsies detecting $\ge 10/12$ genes), `4/4` bulk cohorts depleted in lesional skin (**Stouffer $Z = +6.166$, $p = 3.50 \times 10^{-10}$**; `GSE311770` LS vs HC `AUROC = 0.941`, `GSE65127` `10/10` pairs $p = 0.00098$), `PL > LS` spatial enrichment (`GSE311770` $p = 0.00013$; `GSE65127` `10/10` $p = 0.0020$), and independent 2025 whole-skin scRNA-seq replication in `GSE298871` (**AUROC `0.944`** whole-skin / **`0.972`** epidermal proxy & lineage subset, **`5/5` paired `LS < NL`**, $p = 0.03125$). Crucially, while mature epidermal pigment (`TYR/TYRP1/PMEL/MLANA`) hits a zero floor (`0.0–0.3` CPM) inside depigmented lesions, follicular markers (`KIT` 50.0, `MITF` 26.4, `EDNRB` 5.2, `LGR5` 2.2, `SOX9` 8.4 CPM) remain quantifiable in 1 mm punches (`GSE256271` exploratory first check `3/4` pairs Responding > Non-Responding, $p = 0.125$). Orthogonal clinical mechanism-of-action evidence from the randomized Phase 2 TRuE-V MoA trial (`NCT04896385`, `PMID 42869214`, *J Invest Dermatol* 2026) independently confirmed that ruxolitinib cream significantly reduces serum and lesional `CXCL10` (correlating with T-VASI gain, $p < 0.001$) while increasing `SOX10+` melanocytes (correlating with F-VASI gain, $p < 0.05$).

![Figure 2. Contrasting 1 mm Punch Biopsy Assay Physics: Sealed S_TRM vs. Sealed S_McSC](figures/methods/fig2_1mm_biopsy_biomarker_contrast.svg)

**Figure 2.** Pre-registered head-to-head assay feasibility and cross-cohort replication of sealed $S_{\text{TRM}}$ (`ASSAY_DETECTION_FAILURE_1MM`) versus sealed $S_{\text{McSC}}$ (`MCSC_1MM_BULK_READY`) on the identical four independent human bulk skin cohorts. **A.** Detection rates in 51 lesional/perilesional shallow 1 mm punch RNA-seq biopsies (`GSE311770`) alongside whole-skin dermal vascular `S1PR1` confounding (`96.1%` vs `0%` in epidermal suction blisters). **B.** Directional one-sided $Z$-scores across all four independent cohorts and Stouffer meta-analysis ($S_{\text{TRM}}$ $Z = +2.00$, $p = 0.0229$ vs. $S_{\text{McSC}}$ $Z = +6.17$, $p = 3.50 \times 10^{-10}$).

### 3.5 Pre-Registered Single-Cell Perturbation Audit (`google/cellgemma-e4b`) and Verified Mechanisms

Across six pre-registered evaluation stages spanning 8 of the 13 pretrained decoders of `google/cellgemma-e4b` (515 unified scored runs published across 16 configs in `re-cep/vitiligo-cellgemma-benchmark`), the model reproduced its official in-distribution Panobinostat A549 sanity check (`7/8` canonical HDACi markers) while exhibiting strict assay- and lineage-alignment boundaries:
- **Small-molecule cross-lineage transfer (`tahoe`, `l1000`, `emeraldbay`, `sciplex` → primary skin `GSE272551` & T cells): `0/4` PASS.** Correlations with DESeq2 ground truth on 3D pigmented human skin equivalents (`GSE272551`) spanned $r = -0.096$ to $+0.085$, and JAK inhibitor separation against off-target KG hubs across `GSE231794` and `GSE203262` was near chance (`AUROC 0.354–0.562`). Excluded from Drug Discovery rankings.
- **T-cell CRISPRi (`jurkat` → primary progressive-vitiligo CD8⁺ T cells) & clinical TME mirror (`tisch`): FAIL.** Unexpressed skin controls (`KRT14`, `EDNRB`, `MITF`) triggered cytotoxic downregulation in `jurkat` via lineage regression (`AUROC 0.479`), and `tisch` registered `0/16` IFN/JAK hits on peripheral CD8⁺ T cells.
- **In-distribution human PBMC cytokines (`parse` & `dong` → `GSE231794`): BOTH PASS (`AUROC 1.000`, $p = 0.0286$ each).** Both independent PBMC cytokine decoders separated Th1/vitiligo drivers (`IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`) from Th2/regulatory controls (`IL4`, `IL13`, `TGFB1`), ranked clinically failed targets (`IL17A`, `TNF`) at the bottom, and mapped redundant common-$\gamma$-chain (`IL15`, `IL2`, `IL7`, `IL21`) and `TYK2`-axis (`IL12A/B`, `IL27`, `IFNA2`, `IFNB1`) escape drivers.
- **Multi-seed robustness (Audit V4 + V5, 5 seeds × 8 arms):** Out-of-distribution 3–4 cytokine rescues (`IL22` $p = 0.89$, `IL4` $p = 0.94$) collapsed to null and were retracted; `IL1RN` remained non-significant in both decoders due to Stage-1 backbone bimodality ($p = 0.242$–$0.331$). `dong` reduced triple-storm seed-to-seed SD `2.7×` relative to `parse` (`0.139` vs. `0.376`).
- **Phase B 6-lineage & 8-donor dual-decoder immunome atlas (Audit V6, 296 runs across 135,256 `GSE231794` PBMCs) & Stage-1 Sign-Collapse QC:** Across 6 mutually exclusive immune lineages (`CD8+`, `CD4+`, `Treg`, `NK`, `Monocyte-DC`, `B cell`) and 8 individual donors (`PV1–PV5` vs. `HC1–HC3`; confirming peripheral `CD4+` depletion `0.67×`, Welch $p = 0.0338$, and `0.56×` `Treg` reduction in progressive vitiligo), `parse` and `dong` achieved strong cross-lineage concordance ($r = +0.751$, $p = 1.92 \times 10^{-16}$, 95.2% sign agreement), receptor-grounded `IL7R`/`IL2RB` specificity (`CD8+` `498 CPM` vs. `NK` `39.5 CPM`), dual-decoder `IL7` `FOXP3` suppression in PV Tregs (`-1.59` / `-1.17`), and biological-replicate `CD8+` `IL15` $\Delta S_{\text{TRM}}$ ceiling blunting ($g = -4.26$, $p = 0.026$). Following peer audit on `google/cellgemma-e4b#23`, automated Stage-1 sign-collapse detection (`classify_sign_collapse`: `31` pure `+`-only, `89` midway `+ +` tails, `7` `- -` tails across 515 rows) lifted balanced-only cross-lineage concordance from $r = +0.751$ to **$r = +0.819$** ($p = 6.38 \times 10^{-13}$).

Six mechanistic hypotheses currently pass automated verification (`vitiligo mechanism verify`: `6/6`): `trm-il15-relapse` (sealed `2c102804`, `perturbation_in_animal`), `follicular-reservoir-limits-repigmentation` (`association`, incorporating 6-cohort $S_{\text{McSC}}$ and `PMID 42869214` as bounding evidence), `pde4b-barrier-non-responder` (`perturbation_in_vitro`, linking `GSE256271` and direct melanocyte `5.6x` `PDE4B` induction in `GSE129921`), `nlrp1-il1b-trm-amplification` (`perturbation_in_vitro`, bounded by `JAK1` siRNA non-suppression of `IL1B` in `GSE234070`), `gamma-c-redundancy-il7-escape` (`human_genetics`, bounded by partial `IL7R`/`IL15RA` knockdown in `GSE234070`), and `laminin332-melanocyte-dedifferentiation` (`perturbation_in_vitro`, linking epidermal `LAM332` spatial coupling in `GSE326094`, explant `LAMC2` induction in `GSE234070`, and direct melanocyte `ITGA6` induction + dedifferentiation in `GSE129921`).

### 3.6 Clinical Trial Harmonization, Scenario Model Challengers (`v0.6`–`v0.8`), and Global Activity-Endpoint Audit

Trials report responder rates on different populations, and the difference matters most where many participants are missing. Under nonparametric Manski bounds, the interval for a rate is as wide as the share of randomised participants without an outcome. In HI-Light (ISRCTN17160087), the largest vitiligo trial in the corpus, 147 of 517 participants were missing at the primary endpoint, so each arm's assumption-free bracket is about 27 points wide: 11.6–42.8% for topical corticosteroid alone and 19.4–46.3% for the combination with NB-UVB, against a 9.8-point spread between arms as observed. The trial's own analysis imputed missing outcomes and found the combination superior by 10.9% (95% CI 1.0–20.9). Both readings are true, which is why the engine shows each rate with its population and its bounds.

Three isolated structural challengers to the default `v0.2` ordered-probit MBMA were pre-registered, cryptographically sealed, and evaluated head-to-head against matched `v0.2` (`target_accept = 0.995`; full companion analysis in [`docs/forecasting-preprint-draft.md`](forecasting-preprint-draft.md)):
- **Baseline disease severity (`v0.6`, Roadmap 0.3):** Extracting 64 arm-level baseline VASI/BSA rows across 8 vitiligo CT.gov trials (`vitiligo report baseline-severity`) and adding prognostic (`ψ_base`) and drug-interaction (`ψ_tx`) slopes on clinically anchored `log2(s_a / s_ref)` degraded unseen-trial LOTO by **`−2.79` nats** combined (F-VASI `−0.59`, T-VASI `−2.20`); with only 3–4 controlled trials posting baseline VASI, all four 95% intervals straddled zero. **Not adopted.**
- **Phototherapy time-course separation (`v0.7`):** Assigning phototherapy combination arms their own half-time `T50_photo` decoupled `T50_topical` (`30.0 → 18.6` weeks on F-VASI; `25.1 → 15.4` weeks on T-VASI, `P(T50_photo > T50_topical) = 0.897`), cut TRuE-V week-52 facial Manski ceiling overshoot by **76%** (`+9.70 → +2.37 pp`, `2/8` inside, `8/8` 95% PI overlap), and improved T-VASI week-24-to-48 time extrapolation (`7.14 → 5.33 pp`), while revealing residual extrapolated placebo drift `π · (h(w) − 1)` (`π ≈ 1.63`) past week 24. **Not adopted.**
- **Phototherapy `T50_photo` + week-24-saturated placebo drift (`v0.8`):** Saturating placebo drift on the route curve at week 24 (`I[w < 24] · (h_route(w) − 1)`) completely resolved TRuE-V week-52 facial Manski bounds (**`8/8` inside, `+0.00 pp` overshoot**; TRuE-V1/V2 F-VASI75 means `47.3%` and `48.4%`) and beat `v0.2` on T-VASI unseen-trial LOTO (`+1.64` nats), with `22/22` fits converging cleanly (`0` divergences), but hard-zeroing post-week-24 placebo drift slightly undershot 4 of 8 whole-body T-VASI brackets (`−0.9` to `−2.8 pp`) and lost `−2.52` nats on the `NCT03715829` F-VASI hold-out fold. **Not qualified**; rather than post-hoc tuning a partial decay parameter on the same 6 trials, **`v0.2` remains the default model** until controlled week-48/52 Phase 3 trial tables post on ClinicalTrials.gov.

Auditing all **1,050 registered vitiligo trials** across 19 registries (`857` interventional; `src/vitiligo/reports/spread_endpoints.py`, [`docs/spread/data/activity-endpoints.json`](spread/data/activity-endpoints.json)) further exposed a stark measurement gap for **Outcome 1 (stopping active disease spread)** (Figure 3): only **83 of 857 interventional trials (9.7%)** measure disease activity, spread, or stabilization at all (`39` primary, `51` secondary; ClinicalTrials.gov mirrors this closely at `28/266`, `10.5%`). Across those 83 trials, endpoint instruments fragment across `VIDA` (`34`), `VETF` spreading (`28`), stabilization/arrest wording (`28`), and `VSAS` (`13`). Only **3** interventional activity trials have posted structured results (`NCT02809976`, `NCT03099304`, `ISRCTN86347020`), and **0** post the proportion of active-disease participants achieving clinical arrest. To facilitate clinical standardization, we drafted a reviewable consensus arrest protocol anchored on active entry (`VIDA >= +2` and `VSAS >= 2`), blinded-photography Week 12-to-52 arrest, and NRI plus Manski sensitivity bounds ([`docs/spread/arrest-definition-draft.md`](spread/arrest-definition-draft.md)). To verify whether peripheral blood transcriptomics could augment clinical arrest endpoints, a pre-registered multi-cohort audit (`PREREG-BLOOD-ACTIVITY-2026-V1`, 15th seal; [`docs/spread/blood-biomarker-result.md`](spread/blood-biomarker-result.md)) scored locked `IFN_JAK_MODULE`, `TREG_IDENTITY_GENES`, and `TRM_CORE_GENES` modules plus 6-lineage single-cell PBMC proportions across three previously untouched blood cohorts (`GSE186928` 5 matched PBMC pairs, `GSE205751` 3 vs 3 purified T cells, and `GSE282793` 11 NSV 10x Multiome donors / `48,173` QC nuclei) against `GSE231794` (`134,864` QC whole PBMCs): bulk peripheral `IFN_JAK` (`Stouffer Z = -1.25, p = 0.8947`), `Treg` (`Z = -0.45, p = 0.6733`), and `TRM_CORE` (`Z = -1.31, p = 0.9048`) all failed out-of-sample replication (`0/4` bulk blood cohorts including `GSE80009` and `GSE90880`), and cross-study single-cell `CD4+` shares were inverted by 10x Multiome nuclear versus 3' whole-cell chemistry (`med 0.424` vs `0.345`, $p = 0.7720$; mechanical verdict `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`).

![Figure 3. Outcome 1 Disease-Activity Endpoint Audit Across 1,050 Registered Vitiligo Trials](figures/methods/fig3_global_activity_endpoint_audit.svg)

**Figure 3.** Global Outcome 1 disease-activity measurement deficit across all 1,050 registered vitiligo trials (`857` interventional) harmonized across 19 registries (`docs/spread/data/activity-endpoints.json`). **A.** Evidence attrition from all registered trials down to posted arrest proportions (`0` trials). **B.** Fragmentation of non-exclusive activity instruments across interventional trials (all registries vs. ClinicalTrials.gov). Generated directly from committed JSON outputs by [`scripts/review/make_methods_figures.py`](../scripts/review/make_methods_figures.py).

### 3.7 Intact 8 µm Visium HD Spatial Proof (`GSE326094`) and Causal Human Perturbations (`GSE234070` & `GSE129921`)

To verify our bulk 1 mm (`GSE311770`) and dissociated single-cell (`GSE298871`) anatomical findings directly inside intact human tissue architecture, we cryptographically sealed and ran `PREREG-SPATIAL-NICHE-2026-V1` (16th verified seal; [`docs/durability/spatial-visium-result.md`](durability/spatial-visium-result.md)) on an untouched 2026 10x Genomics Visium HD Human FFPE vitiligo skin section (`GSE326094`, `GSM9622152`, `117,559` 8 µm subcellular bins aggregated to `4,189` QC 32 µm tiles, with `256 µm` paired spatial blocks controlling spatial autocorrelation; Figure 4), followed by causal human perturbation validation in `GSE234070` and `GSE129921` (17th verified seal; Figure 5):
- **Third orthogonal proof of dermal vascular `S1PR1` (`SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN`):** `S1PR1` CP10K was enriched **`19.39x`** in dermal vascular versus epidermal 32 µm tiles (`2.24` vs `0.12` CP10K, MW $p = 1.21 \times 10^{-40}$, `256 µm` paired spatial block $p = 5.74 \times 10^{-5}$ across `29` paired blocks). At native 8 µm subcellular resolution, across all `169` `S1PR1+` bins, **`46` (`27.2%`) co-expressed vascular endothelial markers (`PECAM1/CLDN5/CDH5/VWF`) versus `0` (`0.0%`) co-expressing T-cell markers (`CD3D/CD3E/CD8A`)** (exact McNemar binomial $p = 1.42 \times 10^{-14}$). Only `11.7%` (`22/188`) of `S1PR1` UMIs localized to epidermis (`0 µm`), while `S1PR1+` tiles peaked **`115.4 µm` deep** in the superficial papillary vascular plexus (`64–128 µm` band: `1.35` CP10K, `11.7x` above epidermis), explaining physically why lamina-lucida suction-blister roofs (`0 µm`) exclude vascular `S1PR1` while full-thickness 1 mm punches sweep it into bulk denominators.
- **Sixth independent cohort confirmation of $S_{\text{McSC}}$ (`SPATIAL_MCSC_NICHE_CONFIRMED`) & Laminin-332 block control:** Locked 12-gene `S_McSC_spatial` localized strongly to epidermis (`med 0.273` vs `dermal_stroma 0.000`, `256 µm` paired block $p = 1.62 \times 10^{-6}$ across `41` blocks), separated pigment-retained (`114` tiles, `med 0.560`) from pigment-depleted (`789` tiles, `med 0.224`, $p = 1.19 \times 10^{-30}$) epidermis, and preserved `SOX9` (`8.7x` higher mean CP10K) and `LGR5` (`2.0x` higher) inside pigment-depleted niches. `LAM332` (`LAMA3/LAMB3/LAMC2`) enriched `2.91x` in epidermis (`block p = 1.03 \times 10^{-3}`) and coupled positively at block level with `S_McSC` ($\rho = +0.308, p = 0.053$) and `MEL_DIFF` ($\rho = +0.298, p = 0.062$), whereas naive tile-level `LAM332`–`PDE4B` correlation ($\rho = +0.081, p = 0.011$) vanished completely under `256 µm` spatial blocking ($\rho = -0.042, p = 0.797$).
- **Sparse dermal chemokine interface (`SPATIAL_IMMUNE_DIFFUSE_OR_SPARSE`) & Visium HD FFPE probe-set audit:** Only `24/3,203` dermal tiles expressed `CXCL9+CXCL10+CD8A >= 1` (`med 71.6 µm` vs `194.6 µm`, tile MW $p = 4.48 \times 10^{-4}$, failing sparse within-block test $p = 0.262$). Moreover, auditing the 18,085-gene Visium HD Human v2 FFPE manifest revealed `12/12` `MCSC_CORE` and `3/3` `CIRC` probes natively present, whereas `ITGAE`, `CD8B`, `GAPDH`, and `RPLP0` are absent by platform design and require a custom spike-in panel if deploying unmodified 17-gene $S_{\text{TRM}}$ on Visium HD FFPE.
- **Causal human perturbation verification (`PREREG-HUMAN-PERTURBATION-2026-V1`, 17th seal; [`human-perturbation-result.md`](durability/human-perturbation-result.md)):** Extending from observational cohorts to direct causal human perturbations across `28` *ex vivo* human skin explants (`GSE234070`, `±IFN-γ × ±JAK1 siRNA si3033`) and `4` matched primary human melanocyte donors (`GSE129921`, `IFNg` vs `PBS` + `DMSO` negative control `-0.08 log2`), `si3033` achieved clean `67.8%` selective `JAK1` knockdown (`p = 0.0143`, intact `JAK2/3/TYK2`) and significantly suppressed `IL15RA` (`-32%`, $p = 0.0143$) and `IL7R` (`-28%`, $p = 0.0286$), yet reversed only `15.3%` of the acute IFN-$\gamma$ `IFN_JAK_MODULE` surge (`JAK1_SIRNA_PD_INCOMPLETE`) while leaving `IL1B` (`-0.33`, $p = 0.443$), `PDE4B` (`+0.07`), and `LAMC2` (`-0.06`, induced `+1.23 log2` by IFN-$\gamma$) unreversed, and keeping full-thickness explant `S1PR1` flat (`26.1 -> 25.0 TPM`, `-0.05 log2`) under a `1,720x` `CXCL10` surge. In pure primary human melanocytes without T cells (`GSE129921`), IFN-$\gamma$ drove cell-autonomous dedifferentiation (`MEL_DIFF -1.35 log2, p = 0.0014`; `MCSC_CORE -0.64 log2, p = 0.0013`, `4/4` donors; `MELANOCYTE_AUTONOMOUS_IFN_DEDIFFERENTIATION`) concurrently with direct `5.6x` induction of `PDE4B` (`+2.54 log2`, `4/4` donors, $p_{\text{2-sided}} = 0.00188$) and `6.2x` induction of `ITGA6` (`+1.51 log2`, $p_{\text{2-sided}} = 0.042$).

![Figure 4. Three-Modality Proof of Dermal Vascular S1PR1 Confounding and Spatial S_McSC Niche (GSE326094, 8 um Visium HD)](figures/methods/fig4_visium_hd_spatial_niche.svg)

**Figure 4.** Three-modality convergence on dermal vascular `S1PR1` confounding and intact spatial localization of locked 12-gene $S_{\text{McSC}}$. **A.** Intact 64 µm spatial histology map of human vitiligo skin (`GSE326094`, `GSM9622152`, derived from `117,559` 8 µm bins) showing epidermal ribbons (pigment-depleted blue, pigment-retained violet), dermal vasculature (coral), and `S1PR1+` hotspots (red-gold). **B.** Anatomical Euclidean depth gradient from epidermis (`0 µm`) into deep dermis (`>512 µm`), showing `S1PR1` peaking `11.7x` in the `64–128 µm` papillary plexus while `S_McSC_spatial` peaks in epidermis. **C.** Cross-modality convergence across bulk 1 mm punches (`GSE311770`, Seal #12), dissociated scRNA-seq (`GSE298871`, Seal #14), and intact 8 µm Visium HD spatial transcriptomics (`GSE326094`, Seal #16). Generated strictly from committed JSON outputs by [`scripts/review/make_methods_figures.py`](../scripts/review/make_methods_figures.py).

![Figure 5. Causal Human Perturbation Validation: Ex Vivo Skin Explants (GSE234070) and Primary Human Melanocytes (GSE129921)](figures/methods/fig5_causal_human_perturbations.svg)

**Figure 5.** Pre-registered causal human perturbation validation (`PREREG-HUMAN-PERTURBATION-2026-V1`, Seal #17; [`docs/durability/data/human-perturbation-validation.json`](durability/data/human-perturbation-validation.json)). **A.** *Ex vivo* human skin explants (`GSE234070`, $n = 28$): selective `JAK1` siRNA (`si3033`) achieved `67.8%` `JAK1` knockdown ($p = 0.0143$, sparing `JAK2/3/TYK2`) and significantly lowered `IL15RA` (`-32%`) and `IL7R` (`-28%`), yet reversed only `15.3%` of the acute IFN-$\gamma$ `IFN_JAK_MODULE` surge while leaving `IL1B`, `PDE4B`, and `LAMC2` unreversed and full-thickness `S1PR1` flat (`-0.05 log2`). **B.** Matched primary human melanocytes (`GSE129921`, 4 donors, zero T cells): direct IFN-$\gamma$ suppressed `MEL_DIFF` (`-1.35 log2`, $p = 0.0014$) and `MCSC_CORE` (`-0.64 log2`, $p = 0.0013$) while directly inducing `PDE4B` (`+2.54 log2`, `5.6x`, $p = 0.00188$) and `ITGA6` (`+1.51 log2`, `6.2x`, $p = 0.042$), with `DMSO` vehicle control flat (`-0.08 log2`). Generated strictly from committed JSON outputs by [`scripts/review/make_methods_figures.py`](../scripts/review/make_methods_figures.py).

### 3.8 Illustrative Translational Workflows

Three real-world translational queries demonstrate engine utility:
1. **Target Disarmament and Epidermal Clearance:** When querying for *follicular melanocyte stem-cell mobilization*, the semantic search surfaces GSE150954 showing that hair follicle bulge stem cells retain repigmentation capacity even after years of epidermal depigmentation, provided that local IFN-γ mediated $T_{\text{RM}}$ surveillance is suppressed.
2. **Maintenance Cost-Effectiveness Comparison:** The pharmacoeconomic analyzer evaluates proactive twice-weekly generic tacrolimus 0.1% ointment (\$45/year) against continuous daily ruxolitinib 1.5% cream (\$14,658/year), a 99.7% lower annual drug cost. Per relapse prevented, tacrolimus costs \$166–\$340 against \$47,747–\$100,271 for ruxolitinib, across the range of relapse after stopping the evidence allows (27–73% within a year). Each regimen's effect is its own trial's hazard ratio against stopping: 0.42 for continuous ruxolitinib (TRuE-V randomized withdrawal) and 0.47 for tacrolimus, from one small trial whose effect was not significant after adjustment; twice-weekly ruxolitinib has no trial and no estimate.
3. **Registry Pipeline Surveillance:** The automated ICTRP surveillance pipeline uncovered five recently registered Phase 2–3 international trials testing novel selective agents (ivarmacitinib, delgocitinib, deucravacitinib) that were absent from ClinicalTrials.gov.

---

## 4. Discussion

### 4.1 Bridging Registries, Mechanisms, and Clinical Translation

The Vitiligo Initiative Evidence Engine provides the first unified, open-source computational infrastructure specifically designed for vitiligo translational medicine. By integrating literature, multi-registry operations, genetic priors, and knowledge-graph representations into a single deterministic repository, the engine addresses the chronic fragmentation that has historically delayed therapeutic translation in rare and underserved dermatological conditions.

### 4.2 Nonparametric Bounds Over Imputation

Our findings demonstrate that aggressive imputation techniques frequently mask substantial uncertainty in dermatological trials. By surfacing nonparametric Manski bounds alongside nominal as-observed rates, the engine introduces methodological rigor to evidence synthesis, ensuring that researchers and clinical protocol designers can distinguish robust therapeutic signals from attrition artifacts.

### 4.3 Governance, Safeguards, and Educational Framing

We emphasize that the engine is built strictly as a hypothesis-generation and research platform, not an autonomous diagnostic or prescriptive tool. Every numerical figure, responder rate, and biological claim presented in the user interface is anchored by direct hyperlink citations to source publications or trial registries. All multi-target synergy rankings (e.g., the Curative Triad) represent *in silico* hypotheses formulated to prioritize laboratory bench validation, not off-label clinical regimens.

### 4.4 Limitations and Future Horizons

Several limitations must be acknowledged:
1. **Abstract-First Embeddings and Full-Text Licensing:** While full-text articles in PMC OA are parsed and indexed at the passage level, both dense BGE vectors and in-process Okapi BM25 lexical retrieval operate primarily over titles, abstracts, MeSH/keywords, and open-access passages; indexing full text of paywalled articles remains constrained by publisher licensing.
2. **Language Scope:** Ingestion is currently restricted to English-language publications and translated trial registry entries.
3. **Biopsy Compartment and Prospective Outcome Gap:** As demonstrated by our pre-registered cross-cohort $S_{\text{TRM}}$ validation (`PREREG-TRM-CROSSCOHORT-2026-V1`), shallow (~4M-read) untargeted 1 mm whole-skin punch RNA-seq drops out rare intraepidermal $T_{\text{RM}}$ transcripts and introduces dermal vascular `S1PR1` confounding; prospective post-withdrawal relapse prediction therefore still awaits epidermal suction-blister or targeted high-sensitivity withdrawal biopsy cohorts.

Future developments will expand single-cell omics re-analyses, incorporate prospective results from the Tranquillo LTE and STOP-V trials as they post, and test the pre-registered $S_{\text{TRM}}$ signature against emerging post-treatment biopsy datasets.

---

## 5. Data and Code Availability

- **Source Code Repository:** https://github.com/recepsirin/vitiligo-initiative (Apache-2.0 License).
- **Interactive Web Platform:** https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery.
- **Relational GNN Model Weights:** https://huggingface.co/re-cep/vitiligo-relational-gnn.
- **Knowledge Graph Dataset:** https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph.
- **CellGemma Perturbation Benchmark Dataset (16 configs, 515 unified scored rows with Stage-1 sign-collapse QC):** https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark.
- **Evaluation Benchmark:** [`docs/eval-queries.json`](eval-queries.json).
- **Relapse Signature Specification:** [`docs/durability/trm-signature-preregistration.md`](durability/trm-signature-preregistration.md), implemented in [`src/vitiligo/models/trm_score.py`](../src/vitiligo/models/trm_score.py) (hypothesis seal `2c102804`).
- **Data-Driven Vector Figure Generators:** [`scripts/review/make_methods_figures.py`](../scripts/review/make_methods_figures.py) (emits Figures 1–5 into `docs/figures/methods/`) and [`scripts/model/make_forecasting_figures.py`](../scripts/model/make_forecasting_figures.py) (emits companion forecasting Figures 1–3).
- **Zenodo Reproducibility Snapshot Builder:** [`scripts/release/build_zenodo_snapshot.py`](../scripts/release/build_zenodo_snapshot.py) (generates SHA-256 `MANIFEST.sha256` covering all curated tables, 6/6 verified mechanisms, 60 sealed forecast records, 17 pre-registration seals, CellGemma V1–V6 audits, `v0.6`–`v0.8` MBMA evaluations, bulk, single-cell, 8 µm Visium HD spatial, causal human perturbation, and 4-cohort blood validations, Outcome 1 activity-endpoint audit, Outcome 4 30-trial safety audit, hybrid retrieval benchmark, 8 vector figures, and corpus provenance).

---

## Writing plan

**Figures:** (1) Hybrid retrieval benchmark (`docs/figures/methods/fig1_hybrid_retrieval_benchmark.svg`); (2) 1 mm biopsy assay physics contrast $S_{\text{TRM}}$ vs. $S_{\text{McSC}}$ (`docs/figures/methods/fig2_1mm_biopsy_biomarker_contrast.svg`); (3) Global Outcome 1 disease-activity endpoint audit (`docs/figures/methods/fig3_global_activity_endpoint_audit.svg`); (4) Three-modality dermal vascular `S1PR1` & 8 µm Visium HD spatial $S_{\text{McSC}}$ proof (`docs/figures/methods/fig4_visium_hd_spatial_niche.svg`); (5) Causal human perturbation validation in explants and primary melanocytes (`docs/figures/methods/fig5_causal_human_perturbations.svg`).
**Tables:** (1) sources and record counts; (2) graph entity kinds and predicates; (3) evidence-level taxonomy; (4) evaluation metrics.
**Related work to cite:** general literature-AI tools (Semantic Scholar, Elicit), Open Targets, registry API consumers, vitiligo reviews and trial landscapes, repurposing knowledge graphs.

- [x] Write Methods §2.1–2.11 from notes into complete manuscript text and align zero-LLM framing throughout
- [x] Generate data-driven vector SVG Figures 1–5 directly from committed JSON benchmarks (`scripts/review/make_methods_figures.py`)
- [x] Build SHA-256-verified Zenodo archival snapshot (`scripts/release/build_zenodo_snapshot.py`)
- [ ] Score advisor relevance labels on `retrieval-eval.json` once external reviewers respond
- [ ] Add a corpus ingestion runtime table on a clean rebuild
- [ ] Finalize authors, contributions, funding and conflicts of interest (per [`governance-ethics-brief.md`](governance-ethics-brief.md))
- [ ] Legal review of Privacy/Terms before citing a public URL
- [ ] Upload Zenodo archival snapshot, then submit medRxiv preprint
