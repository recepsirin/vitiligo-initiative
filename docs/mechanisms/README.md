# Mechanisms: from biology to a clinical outcome

The candidate report ranks drugs by how well studied they are. It cannot say *why* a treatment should work, or what would show that it does not. This layer carries that, one hypothesis at a time.

Records live in [`curation/mechanisms.json`](../../curation/mechanisms.json) and are checked by `vitiligo mechanism verify`.

```bash
vitiligo mechanism list                      # every hypothesis, and what its support reaches
vitiligo mechanism show trm-il15-relapse     # the chain, the evidence, the rivals, the test
vitiligo mechanism verify                    # the gate (needs the local corpus)
vitiligo mechanism verify --structure-only   # the gate without the corpus
vitiligo mechanism seal <id>                 # freeze the claim, context and test
```

## The chain

Each record states all five levels. A record that stops at the mechanism is an observation; one that stops at the intervention is a plan without a measurement.

| Level | What it states |
|---|---|
| **Biological state** | What is happening in the tissue |
| **Mechanistic hypothesis** | A pathway is necessary for that process, in a defined context |
| **Intervention hypothesis** | Altering that pathway changes the process |
| **Experimental outcome** | What we would measure, and in what |
| **Clinical outcome** | Which of the four outcomes in [`success.md`](../success.md) it moves |

## Two rules the gate enforces

**1. A claim may not outrank its evidence.** Every source carries where it sits on the causal ladder, weakest first:

| Rung | Means |
|---|---|
| `association` | Observed together: expression, abundance, correlation |
| `human_genetics` | An inherited variant associates with the disease. Cite a GWAS Catalog study as `gwas:<accession>`; genotype is fixed at conception, so the association cannot run the other way |
| `perturbation_in_vitro` | The pathway was altered in cells |
| `perturbation_in_animal` | Altered in an animal model, with an effect |
| `perturbation_in_human` | Altered in people, with a measured effect |

"Supporting evidence reaches" is the strongest rung any **supporting** source reaches. It is computed, never curated, so a hypothesis resting on expression data cannot read as a demonstrated mechanism. The corpus has the last word: `vitiligo mechanism verify` classifies each cited document and rejects a claim of perturbation in people on a mouse study.

Each source also takes a stance:

- **supports** — evidence for the claim.
- **contradicts** — evidence against it.
- **bounds** — relevant and must be read, but it tests a different question or context. It limits what the claim may assume without supporting or contradicting it. A human trial of the right drug asking the wrong question belongs here, and it does not raise what the support reaches.

**2. A claim must be able to fail.** Every record names the strongest competing explanation and how to tell it from the claim, then states what we expect to see if the claim is right, what we expect if it is wrong, and which hypothesis survives which result. The gate rejects a record whose two expectations are the same, or that names no rival.

## The gate

`vitiligo mechanism verify` reports a problem when:

- a level of the chain, a context field, or a part of the test is empty;
- `if_correct` and `if_incorrect` are the same, so the claim cannot fail;
- no competing explanation is named, or one has no way to tell it apart;
- there is no supporting evidence, or a stance or causal level is unknown;
- a citation is malformed or **does not resolve in the local corpus**;
- a causal level is impossible for what the corpus says the source is;
- the outcome is not one of the four in [`success.md`](../success.md);
- a sealed record's claim, context or test has changed since it was sealed.

It exits non-zero when anything fails, so it can gate a commit.

## Can we test it?

`vitiligo mechanism list` ends with a column saying whether the hypothesis could be tested today, and `show` gives the reason. Two halves, kept apart because only one can be computed:

- **Which datasets the test names, and whether we hold them** — read off the record and checked against the corpus.
- **Whether the test needs samples nobody has collected** — declared in the record, because no corpus knows that. The gate refuses a declaration without a reason.

The second matters more than it sounds. Both records hold every dataset they name, so both read *testable now* until the requirement was declared; both actually wait on data that does not exist — skin sampled after treatment stops, and lesions matched for treatment with repigmentation measured afterwards. A test that looks ready and is not costs months.

| Status | Means |
|---|---|
| `testable_now` | every dataset it names is held, and no new samples are needed |
| `blocked_on_new_data` | it waits on samples nobody has collected; the record says which |
| `missing_dataset` | it names a dataset the corpus does not hold, which a fetch would fix |
| `no_data_named` | the test names no dataset to check |

## Sealing

A seal is a SHA-256 over the **falsifiable core**: the claim, the context and the test. Evidence and notes stay editable, because sources accumulate and a record should be allowed to grow; what must not move is what the record predicts and how it will be judged. This follows the [pre-registrations](../model-v0.4-preregistration.md), where amendments are appended rather than rewritten.

Sealing is refused while the gate fails, and re-sealing an already sealed record is refused.

A hypothesis is sealed when its test names an instrument that can no longer be tuned. `trm-il15-relapse` is sealed with its mathematical formulation and pre-registered falsification rules in [`docs/durability/trm-signature-preregistration.md`](../durability/trm-signature-preregistration.md).

## The records

Six falsifiable mechanistic hypotheses pass `vitiligo mechanism verify` (`6/6` structure, corpus citations, causal-ladder constraints, and seals):

| ID | Outcome | Claim | Support reaches | Status |
|---|---|---|---|---|
| `trm-il15-relapse` | 3. Last | IL-15-dependent resident memory T cells are necessary for depigmentation to restart after treatment stops | Perturbation in animals | **sealed** (`2c102804`) |
| `follicular-reservoir-limits-repigmentation` | 2. Restore pigment | Where the follicular melanocyte reservoir is absent or unresponsive, suppressing the attack is not enough to repigment | Association | draft |
| `pde4b-barrier-non-responder` | 2. Restore pigment | Elevated PDE4B hydrolyzes cAMP, uncoupling PKA-CREB-MITF signaling and freezing melanogenesis in refractory lesions | Perturbation in vitro | draft |
| `nlrp1-il1b-trm-amplification` | 3. Last | Keratinocyte NLRP1 inflammasome / IL-1β signaling amplifies cutaneous IFN-γ + IL-15 $T_{\text{RM}}$ effector programs and resists partial `JAK1`-only knockdown | Perturbation in vitro | draft |
| `gamma-c-redundancy-il7-escape` | 3. Last | Common $\gamma$-chain cytokines (`IL7`/`IL2`/`IL21`) sustain cutaneous $T_{\text{RM}}$ survival and suppress `Treg` `FOXP3` when `IL15` alone is blocked | Human genetics | draft |
| `laminin332-melanocyte-dedifferentiation` | 2. Restore pigment | IFN-γ drives cell-autonomous melanocyte dedifferentiation alongside `LAMC2`/`ITGA6` basement-membrane remodeling and `PDE4B` upregulation without requiring T-cell cytolysis | Perturbation in vitro | draft |

All six sit at the honest state of the field across all `23/23` verified pre-registration seals (`100%` of all `40` viable expression GEO cohorts in the repository corpus): `trm-il15-relapse` rests on mouse perturbation ([Richmond 2018](https://pubmed.ncbi.nlm.nih.gov/30021889/)) with human studies bounding it (core claim sealed `2c102804` and never modified); `follicular-reservoir-limits-repigmentation` rests on 6-cohort human association (`GSE150954`, `GSE311770`, `GSE65127`, `GSE75819`, `GSE298871`, `GSE326094`), hPSC developmental staging (`GSE45226`), and ectodermal lineage selectivity (`GSE45223`), bounded by ruxolitinib cream MoA (`PMID 42869214`), `Mitf`–ISG McSC feedback (`GSE102271`), hairless/tail conservation (`GSE302067`, `GSE273242`), and bulk UVB/fluoxetine bounds (`GSE247532`, `GSE344141`); `pde4b-barrier-non-responder` combines `GSE256271`, *in vitro* melanocyte cAMP perturbations ([PMID 39182565](https://pubmed.ncbi.nlm.nih.gov/39182565/)), and direct `5.6x` IFN-$\gamma$ `PDE4B` induction in primary human melanocytes (`GSE129921`), bounded as melanocyte/IFN-specific by negative/opposite responses in neutrophils (`GSE295344`), chemical phenols (`GSE31641`), and `Mitf` loss (`GSE102271`) alongside cutaneous immune `PDE4B` enrichment (`GSE180647`, `GSE176487`, `GSE171161`, `GSE247694`); `nlrp1-il1b-trm-amplification` combines GWAS `IL1RAPL1`, *in vitro* inflammasome perturbations, human explant `IL1B` induction resisting `JAK1` siRNA (`GSE234070`), and direct myeloid `Il1b` localization across FACS (`GSE180647`, `179x`) and single-cell UVB skin (`GSE247694`, `10.8x` T cells, $p = 5.9 \times 10^{-50}$), bounded by phenolic UPR (`GSE31641`), ear-skin arrays (`GSE53147`), and spontaneous canine vitiligo (`GSE154024`, innate `IL1`/`IL6` down); `gamma-c-redundancy-il7-escape` combines `IL2RA`/`IL4R-IL21R` human genetics, explant `IL15RA`/`IL7R` co-induction (`GSE234070`), private skin-locked TCR repertoires (`GSE229557`), suction-blister `IL-15RA` protein (`GSE182301`, `11/12`), human skin `CD8+` `IL7R` dominance (`GSE176487`, `77.5%`), mouse skin-vs-LN `Il2rb`/`Il7r` inversion (`GSE169237`, `GSE171161`), splenic tolerance specificity (`GSE171221`), hippuric-acid `Il7`/`Il7r` priming (`GSE273242`), and 3rd-species canine `IL21R`/`IL15RA` conservation (`GSE154024`); and `laminin332-melanocyte-dedifferentiation` links intact epidermal `LAM332` spatial coupling (`GSE326094`), explant `LAMC2` induction (`GSE234070`), and cell-autonomous primary human melanocyte dedifferentiation + `ITGA6` induction (`GSE129921`), bounded by neutrophil (`GSE295344`), phenolic (`GSE31641`), `Mitf` (`GSE102271`), and acute UVB (`GSE247532`, `GSE344141`) specificity tests. The gate makes the evidence tier visible rather than letting a confident sentence hide it.

`trm-il15-relapse` is roadmap item 3.6. Its test is the first use of this layer: the resident-memory score $S_{\text{TRM}}$ is derived from matched lesional/non-lesional scRNA-seq (`GSE203262`, resolved via `!Sample_description`) and mouse vitiligo reference (`GSE169238`), sealed before testing, waiting for skin sampled after treatment stops.

## What this is not

It is not a replacement for the knowledge graph, and it is not written into one by hand. A record is a file: readable, reviewable, and verifiable without a database. `vitiligo graph seed-evidence` then projects each record into the graph — the hypothesis as a node, joined to the disease at the rung its own supporting evidence reaches, with its cell type, tissue state and upstream pathways as the node types the structured seed could not express. Those context edges are marked `asserted`, because where a claim is said to apply is the curator's framing, not a measurement.

The rest of the graph is honest about itself now too. Edges seeded from Open Targets and the registries are marked `asserted`: `methotrexate treats vitiligo` came from a registry listing a trial, not from evidence that it works, which is also why the candidate report scores only the papers on such a relation, never its registry or prior rows ([roadmap](../roadmap.md#checks-on-what-exists)). Edges that rest on a measurement — a GWAS association, a posted responder rate — are marked `observed` and carry their rung.
