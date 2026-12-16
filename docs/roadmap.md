# Research roadmap

The order of work from October 2026 to mid-2027, and the gates after. [`success.md`](success.md) defines the outcomes and the test for any piece of work. [`strategic-plan.md`](strategic-plan.md) holds the mission and phases. This page decides **what comes next and what it needs**.

## Two decisions this roadmap rests on

1. **The first objective is outcome 3, durability.** We chose it in [`success.md`](success.md): relapse after stopping is the largest unmet need, it has the least randomized evidence, and new randomized data are on the way. The other three outcomes get evidence maps and whatever durability work needs from them, not equal effort. A program covering all four outcomes from the start would spread one team over four problems.
2. **We assume public data and computation only.** Lab and clinical work happen through partners. We will not run an in-house wet lab (a [non-goal](strategic-plan.md#non-goals)). Each item below is tagged with what it needs:

| Tag | Needs |
|---|---|
| **Now** | Nothing beyond us and public data |
| **Reviewer** | A vitiligo clinician or researcher willing to read and answer |
| **Biostatistician** | A named statistician on the team, which data-sharing platforms require |
| **Lab** | A translational lab partner |
| **Clinic** | A clinical lead at a vitiligo centre |

## What we do not need to build

A generic plan for AI in vitiligo starts by building an evidence base, a knowledge graph and predictive models. Those exist: the [engine](engine.md), the [JAK atlas and scenario model](findings.md), the [sealed forecasts](../forecasts/README.md) and the [discovery loop](discovery-loop-plan.md). Two lessons from building them shape what comes next:

- **Bigger models must earn their place.** The mechanistic simulator beat the scenario model on its search data, then failed its locked exam ([`lab/simulator/`](../lab/simulator/README.md)). Likewise, Google DeepMind's `google/cellgemma-e4b` was evaluated across 8 of its 13 pretrained decoders (515 unified runs): all 4 cancer-line small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex` → `GSE272551` pigmented skin, $r = -0.096$ to $+0.085$; [`docs/cellgemma-gate1-result.md`](cellgemma-gate1-result.md), [`docs/cellgemma-multidecoder-result.md`](cellgemma-multidecoder-result.md)), Gate 2B T-cell CRISPRi (`jurkat` lineage-regression artifact on unexpressed `KRT14`/`EDNRB`, AUROC `0.48`), and `tisch` clinical TME therapies (`0/16` hits on peripheral CD8⁺ T cells) failed locked control gates; **both** in-distribution human PBMC cytokine decoders (`parse` & `dong` → `GSE231794` PBMCs) passed independently (`AUROC 1.000`, $p = 0.0286$ each; [`docs/cellgemma-immune-result.md`](cellgemma-immune-result.md)); 5-seed robustness audits ([`docs/cellgemma-robustness-result.md`](cellgemma-robustness-result.md), [`docs/cellgemma-multidecoder-result.md`](cellgemma-multidecoder-result.md)) showed that `dong` cuts triple-storm SD `2.7×` vs. `parse`, while opposing combinatorial rescues (`IL22`/`IL4`/`IL1RN`) fail significance in both decoders due to Stage-1 backbone bimodality ($p = 0.242\text{--}0.94$); and our Phase B 6-lineage / 8-donor immunome atlas ([`docs/cellgemma-immunome-atlas-result.md`](cellgemma-immunome-atlas-result.md)) confirmed strong dual-decoder cross-lineage concordance ($r = +0.751$, $p = 1.92\times 10^{-16}$), receptor-grounded `IL7R`/`IL2RB` specificity, `IL7` `FOXP3` suppression in PV Tregs, and biological-replicate `CD8+` `IL15` $\Delta S_{\text{TRM}}$ ceiling blunting ($g = -4.26$, $p = 0.026$) while catching a single-draw `parse/PV` heat-shock stress attractor. Every failing claim was stopped or downgraded immediately; only validated dual-decoder PBMC perturbation patterns remain active. A model must beat the simpler one on data it has not seen before we use it.
- **Re-analysing public data is not a finding.** Under [`success.md`](success.md), a result counts only once a prediction is sealed and then tested on data that did not exist at sealing. For omics, the rule is: derive a signature from data already deposited, seal it, and test it on series deposited later.

## Checks on what exists

An outside review of the public repository (2026-10-23) asked whether these parts are sound enough to build on. We checked each concern against the code:

| Concern | What we found | Status |
|---|---|---|
| The candidate score double-counts sources | **True, in two ways.** Every graph edge is seeded from the same priors and trials the score already counts, so the graph component (up to 40 points) counted them again. A paper held in both PubMed and PMC also counted twice under literature. The global top 10 kept its order; totals fell by 20–26 points, and three of the five per-intent tables reordered below the leaders | Fixed: only the papers stating a drug treats vitiligo count, never the priors, trials or registry text on the same relation, and each paper counts once. Until 22 November 2026 the graph still scored 0 for every drug: the report never reached the vitiligo node, and skipped every relation a registry had created ([#22](https://github.com/recepsirin/vitiligo-initiative/issues/22)). `vitiligo report candidates` regenerates the ranking |
| The score reads as therapeutic potential | It measures **evidence maturity**: an approved drug ranks first because it is well studied. A promising, little-studied target scores low by construction | Stated in the report. Candidates aimed at the gaps ([`success.md`](success.md), contribution 2) will come from hypothesis records (3.6), not from this score |
| Model choice leaked into the held-out tests | **True for the back-tests:** v0.1 was changed to fix v0's back-test failures. The sealed forecasts are clean | Disclosed in the [model doc](jak-scenario-model.md) |
| No comparison with simpler models | **It was true.** Now done for the back-tests: the model clearly beats both baselines on the face, and is slightly worse than the crudest one on the body ([model doc](jak-scenario-model.md#compared-with-simple-baselines)) | Post hoc. The prospective half is 0.1 below |
| The graph cannot tell mechanism from association | **True, and starker than suggested:** it holds no mechanistic claims at all, only structured links from priors and trials | Built instead: [mechanism records](mechanisms/README.md), where every claim carries its evidence on a causal ladder and what the support reaches is computed, not curated |
| Clean reproduction from a recorded corpus | Each sealed forecast records a data fingerprint; the corpus itself has no published snapshot | 0.2 below |

**Built, but not first.** The review proposed a causal graph of genes, cells, pathways and outcomes. Building it before anything was testable would have been infrastructure ahead of an answer, so the hypotheses came first and the graph was built from them and from the measurements the corpus already held — never from an invented ontology.

**Built instead: a mechanism-to-intervention layer, one hypothesis at a time** ([`mechanisms/`](mechanisms/README.md)). Each record carries the chain from biological state to clinical outcome, its evidence on a causal ladder, the strongest competing explanation and how to tell it apart, and what we expect if the claim is right and if it is wrong. `vitiligo mechanism verify` rejects a claim that outranks its evidence, cites a paper the corpus does not hold, or cannot fail. Six verified records exist (`6/6` pass): `trm-il15-relapse` (sealed `2c102804`), `follicular-reservoir-limits-repigmentation`, `pde4b-barrier-non-responder`, `nlrp1-il1b-trm-amplification`, `gamma-c-redundancy-il7-escape`, and `laminin332-melanocyte-dedifferentiation`. Structure gets added when several hypotheses need connecting, not before.

| # | Deliverable | Needs | How we will know |
|---|---|---|---|
| 0.1 | Seal a baseline forecast beside every model forecast, and score both as results post. The back-test comparison is [done](jak-scenario-model.md#compared-with-simple-baselines) and post hoc; this is the clean test | **Done** (`2026-12-04`) | Sealed `baseline-pooled` & `baseline-effect` across all 9 unreported targets ([pre-registration](baseline-prospective-preregistration.md), `forecasts/baseline-*/`; `vitiligo discover check-forecasts`: 59 verified). If `v0.2`/`v0.5` does not beat them prospectively, the simpler baseline becomes the default |
| 0.2 | A published corpus snapshot (Zenodo), with the fingerprint the sealed forecasts cite, before either preprint | **Done** (`2026-12-16`) | Published Apache-2.0 `v1.4.0` reproducibility snapshot on Zenodo ([`10.5281/zenodo.25288393`](https://doi.org/10.5281/zenodo.25288393); concept DOI [`10.5281/zenodo.25288392`](https://doi.org/10.5281/zenodo.25288392); `zenodo-snapshot-v1.4.0.tar.gz`, `md5:bc796e0d3880a24b9d57af0cd494e46d`, commit `4d91e38`, `320` SHA-256-verified files in `MANIFEST.sha256` + `corpus_provenance.json`, bundling all 23 Apache-2.0/CC-BY seals, 6/6 mechanisms, 57/57 GEO synthesis, 33-target matrix, noise-ceiling audit, and 15 vector figures while strictly excluding `CC BY-NC 4.0` `docs/kinome/` via [`scripts/release/build_zenodo_snapshot.py`](../scripts/release/build_zenodo_snapshot.py)) |
| 0.3 | Extract baseline severity per arm from the registry (six trials post baseline F-VASI, T-VASI or body-surface area) and pre-register whether adding it to the model improves held-out prediction | **Done** (`2026-12-05`) | Extracted 64 arm-metric rows across 8 vitiligo CT.gov trials (`vitiligo report baseline-severity`, [`src/vitiligo/reports/baseline_severity.py`](../src/vitiligo/reports/baseline_severity.py)), sealed [`docs/model-v0.6-preregistration.md`](model-v0.6-preregistration.md), and evaluated `v0.6` head-to-head vs. matched `v0.2` ([`docs/model-v0.6-result.md`](model-v0.6-result.md)). **Not adopted (`v0.2` stays default):** combined unseen-trial LOTO log score `−2.79` nats vs. `v0.2` (F-VASI `−0.59`, T-VASI `−2.20`); 3–4 controlled trials posting baseline VASI cannot yet identify severity slopes above prior noise |

### The review's four priorities

It also proposed a four-step programme. Where each stands:

| | Proposal | Position |
|---|---|---|
| **P1** | A mechanism-centred knowledge graph of genes, proteins, pathways, cells, interventions and outcomes | **Done** ([graph](architecture.md), `vitiligo graph seed-evidence`). All eight node types are populated; every edge says whether it was **measured or asserted**, and a measured one carries the rung of the causal ladder it reached; all 1,882 edges carry source-level provenance. 126 edges rest on a measurement: 103 GWAS associations with a p-value and cohort, 21 trial responder rates, 2 from mechanism records. The other 1,600 are what Open Targets and the registries state, and now say so |
| **P2** | Molecular-data analysis across transcriptomic, single-cell, genetic and spatial datasets | **Done (`100%` corpus completion, `v1.2.0`).** Audited all `40` viable expression/proteomics/repertoire GEO cohorts across `12` pre-registered SHA-256 seals (`#12–#23`) spanning 3 mammalian species (*Homo sapiens*, *Mus musculus*, *Canis lupus familiaris*), bulk 1 mm, scRNA-seq, 8 µm Visium HD spatial, Olink suction-blister proteomics, TCRβ/scTCR, and causal human perturbations, plus explicit accounting of all `17` non-viable/wrapper GEOs (`57/57` reconciled in [`cross-seal-evidence-synthesis.md`](cross-seal-evidence-synthesis.md)) |
| **P3** | An intervention-prioritisation engine ranking hypotheses by causal support, benefit, uncertainty, feasibility and novelty | **Premature.** Causal support is already computed per record, and evidence maturity is already separate from it. Ranking two hypotheses is theatre. The same idea already runs where it has something to rank: the [value-of-information engine](../forecasts/voi/ranking/README.md) ranks pending trial results |
| **P4** | Close the experimental feedback loop with lab and clinical collaborators | **Blocked on people, not code** (gates A and D). The loop that can run without them already does: sealed forecasts scored as results post |

**The registries with no API are now in the corpus — all of them.** CTRI, ChiCTR, IRCT and a dozen more publish no API we may use, and WHO's ICTRP aggregates them behind an ASP.NET search that cannot be driven by URL. It can be driven by *form post*: `sources.ictrp_csv` fills the portal's own search the way the page does and takes the CSV its Export button returns — every matching trial in one file, 58 columns wide. `vitiligo ingest ictrp-search` does that and imports the result.

For vitiligo that is **1,020 trials**, and it took the store from 411 to **1,064**: 684 ICTRP records across sixteen registries — 340 Indian, 117 Chinese, 113 Iranian, 21 ITMCTR, 21 Japanese, 13 Dutch, 11 Thai, 10 German, 10 African, 4 Australasian, and single records from Korea, Cuba, Sri Lanka and Brazil. Agents the corpus could not see at all now appear: ivarmacitinib, lucotinib, delgocitinib, deucravacitinib and abrocitinib.

**Trials with posted results went from 37 to 64**, which is the number that matters: coverage of the landscape is worth having, but evidence is what the engine reports. The 27 new ones are mostly Japanese, Dutch and EU CTIS records. That is still 6% of the corpus, and the literature is no way around it — of 34 papers that discuss a VASI threshold, three print a responder rate in a table cell, two are already curated, and the third pools odds ratios over trials we already hold.

Eleven of the export's 58 columns are an investigator's name, address, telephone number, email or affiliation, populated in 833, 813 and 683 rows. The importer reads a whitelist of columns rather than filtering a blacklist, so a contact detail cannot reach the store through an oversight, and what is written to the raw cache is redacted before it lands.

## The constraint: people, not code

Most items that would move an outcome now wait for a person:

| Waiting item | Waits for |
|---|---|
| [TRuE-V patient-level data request](durability/data-request-draft.md): who keeps their response | Biostatistician |
| [Stop vs step-down trial concept](durability/maintenance-trial-concept.md) | Clinic |
| [Expert questions on the JAK findings](findings.md#what-we-need-from-experts) | Reviewer |
| [Validation protocols](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) | Reviewer, then Lab |

**So outside review comes first.** The review pack exists (`./scripts/review/kol-share-pack.sh`); it has not been sent.

**Who to send it to is now answerable.** `vitiligo report funding` lists who holds NIH funding on vitiligo today. Since FY2024, 25 vitiligo-centred projects run across 10 investigators. Two work on exactly the questions the [mechanism records](mechanisms/README.md) ask: John E Harris (UMass/MGH, $5.2M active), whose lab produced the IL-15 evidence behind 3.6, and Jessica Shiu (UC Irvine), funded on how local factors govern repigmentation in stable vitiligo, which is 2.1. A grant is a plan, not evidence, so none of this counts toward any outcome — it answers who to approach, not what is true.

## Dates that set the pace

Estimated dates are the sponsors' registry estimates; results usually post months later.

| When | Event | What we do |
|---|---|---|
| Weekly | Forecast check and evidence watch ([workflow](../.github/workflows/forecast-check.yml)) | Triage leads ([`watch-triage.md`](../forecasts/watch-triage.md)); seal before results appear |
| Now (completed 2026-02-05) | Tranquillo (NCT05583526) has not posted results on ClinicalTrials.gov | The weekly check scores two of the seven [scoreboard](../forecasts/README.md#scoreboard) targets, F-VASI75 and T-VASI50 at week 24 (v0.4 against v0.5), once they post |
| H1 2027 | Incyte plans to file povorcitinib | ~~Score the sealed STOP-V T-VASI50 forecasts when numbers are public~~ (Done: scored against the trial report published 2 November 2026; see the [check](../forecasts/povorcitinib-phase3/README.md#resolved-t-vasi50-at-week-52-2026-11-02)) |
| 2027-03 (primary completion) | Tranquillo LTE: stopping ritlecitinib | Score the [sealed durability forecast](durability-forecast-preregistration.md) |
| 2027-07 (primary completion) | Tranquillo 2 Part Ia: 50 vs 100 mg | Seal the tapering forecast for Part Ib before its results |
| 2027-12 (primary completion) | IBI3013 (anti-IL-15) phase 1, includes active vitiligo | Read the first data on targeting resident memory since AMG 714 |

## Outcome 3: Last (the focus)

**Question:** what happens when JAK treatment is reduced or stopped, and who keeps the response? ([evidence map](durability/README.md))

| # | Deliverable | Needs | How we will know |
|---|---|---|---|
| 3.1 | Score the stopping forecast when Tranquillo LTE posts | Now | Pre-registered: log score for the hazard ratio vs an uninformed forecast; Kaplan–Meier retention at week 52 if reported |
| 3.2 | Read the two 2026 TRuE-V papers (`PMID 41453117` *BJD*; `PMID 41985560` *JAAD* — Kaplan–Meier proportions, treatment duration) through author copies or library access | Now (paywalled) | Evidence map updated with exact PMIDs and open-abstract TRuE-V MoA `PMID 42869214` (`CXCL10` / `SOX10+`); full-text KM tables await library/author copies. The sealed forecast stays as it is |
| 3.3 | Seal the tapering forecast after Part Ia results, before Part Ib | Now | Scored on Part Ib, as in 3.1 |
| 3.4 | Send the TRuE-V data request, with the "who keeps it" analysis plan sealed before the data arrive | Biostatistician | Predictors of relapse stated in advance, tested in the data |
| 3.5 | Turn the trial concept into a protocol synopsis, with an optional 1 mm biopsy at randomization (below) | Clinic | A funding application submitted |
| 3.6 | A sealed resident-memory relapse signature (below), for the hypothesis [`trm-il15-relapse`](mechanisms/README.md) | **Done** | Pre-registered & sealed in [`docs/durability/trm-signature-preregistration.md`](durability/trm-signature-preregistration.md) (`src/vitiligo/models/trm_score.py`) |

**3.6: measure the memory, not only the pigment.** The [success definition](success.md) names immune cells resident in the skin as what brings the disease back. No public data yet test this in people who stopped treatment: none of the vitiligo series in our GEO index samples skin after treatment is stopped.
- **Recorded and sealed as a hypothesis**: [`trm-il15-relapse`](mechanisms/README.md) (`vitiligo mechanism show trm-il15-relapse`, seal `2c102804`). Its supporting evidence reaches a perturbation in animals; the human trial of IL-15 blockade only bounds it, because it tested induction rather than relapse.
- **The data labels resolved (2026-11).** GSE203262's series matrix metadata records in `!Sample_description` that `-1` denotes non-lesional and `-2` denotes lesional tissue. Biological verification across all 6 patients confirms $50\times$ to $57\times$ enrichment of `CXCL9`/`CXCL10`, $2\times$ elevation in epidermal `IL15`/`IL15RA`, and $6.7\times$ induction of `CD69` and $2.3\times$ of `ITGAE` in lesional T cells, with complete absence of recirculating markers (`S1PR1`, `CCR7`).
- **Derived and sealed.** The resident-memory score $S_{\text{TRM}}$ is locked in [`src/vitiligo/models/trm_score.py`](../src/vitiligo/models/trm_score.py), achieving 6 of 6 patient separation on paired pseudobulks ($p = 0.0156$). The direction of its predicted association with relapse ($\text{HR}_{\text{SD}} > 1.0$) is pre-registered in [`docs/durability/trm-signature-preregistration.md`](durability/trm-signature-preregistration.md).
- **Cross-cohort bulk, scRNA-seq & 8 µm Visium HD spatial proof (2026-12-06, pre-registered):** Tested unmodified sealed $S_{\text{TRM}}$ across 4 independent bulk skin cohorts (`GSE311770` 105 1 mm punches, `GSE65127`, `GSE75819`, `GSE53146`; [`trm-cross-cohort-result.md`](durability/trm-cross-cohort-result.md)): verdict **`ASSAY_DETECTION_FAILURE_1MM`** (`7/11` core genes median CPM ≥ 1; `CXCR6` 0%; whole-skin `S1PR1` `96.1%` vs `0%` in suction blisters). Two follow-up pre-registered validations proved the exact anatomical mechanism across orthogonal modalities: (a) dissociated scRNA-seq of 17 whole-skin biopsies (`GSE298871`, 24,634 QC cells; [`trm-singlecell-deconvolution-result.md`](durability/trm-singlecell-deconvolution-result.md), 14th seal) showed **`90.7%`** of whole-skin `S1PR1` UMIs originate in `PECAM1+ CLDN5/CDH5/VWF+` vascular endothelial cells vs **`0.9%`** in T cells ($p = 1.46 \times 10^{-4}$; `ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE`); and (b) intact 8 µm Visium HD spatial transcriptomics (`GSE326094`, `117,559` 8 µm bins; [`spatial-visium-result.md`](durability/spatial-visium-result.md), 16th seal) proved `19.39x` dermal vascular vs epidermal `S1PR1` (`256 µm` block $p = 5.74 \times 10^{-5}$), **`46` vs `0`** endothelial vs T-cell 8 µm bins ($p = 1.42 \times 10^{-14}$), and median depth **`115.4 µm`** (`11.7%` epidermal UMI; `SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN`), while replicating $S_{\text{McSC}}$ across a **6th independent cohort** (`256 µm` block $p = 1.62 \times 10^{-6}$) and identifying `ITGAE`/`CD8B`/`GAPDH`/`RPLP0` omissions in the standard Visium HD FFPE probe set. Sealed $S_{\text{TRM}}$ stays untouched for epidermal suction blisters; 1 mm punch or Visium HD FFPE substudies in 3.5 need epidermal separation or custom spike-in probes.
- **Test later.** Two routes. One is a public series deposited after sealing that samples repigmented skin and follows patients. The other is the trial in 3.5, using epidermal suction-blister roofs (matching `GSE203262`) or epidermal-separated / targeted-panel 1 mm biopsies at randomization to test whether the score predicts who relapses after stopping.
- **Stop rule.** If the score does not predict relapse in its first test, it is dropped and the failure recorded, as with the simulator.

## Outcome 2: Restore pigment

**Question:** what limits repigmentation on the body and hands, where today's best results are poorest? This is the only outcome without an evidence map.

| # | Deliverable | Needs | How we will know |
|---|---|---|---|
| 2.1 | Evidence map `docs/repigmentation/`, testing the hypothesis [`follicular-reservoir-limits-repigmentation`](mechanisms/README.md): how many trials measure hands; results on body and hands; what limits regrowth (the follicle reservoir: GSE150954; lesions that do not respond to NB-UVB: GSE256271); combinations, including the [ruxolitinib + NB-UVB protocol](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery) | **Done** | Built in [`docs/repigmentation/README.md`](repigmentation/README.md) with sealed 12-gene $S_{\text{McSC}}$ signature (`src/vitiligo/models/follicular_score.py`, [`MCSC_1MM_BULK_READY`](repigmentation/follicular-reservoir-result.md)) alongside [`pde4b-barrier-non-responder`](mechanisms/README.md) |
| 2.2 | Score the sealed T-VASI50 forecasts as phase 3 body results post | **Done** | Scored in [`forecasts/povorcitinib-phase3/`](../forecasts/povorcitinib-phase3/README.md) upon *Nature Medicine* Nov 2, 2026 publication |
| 2.3 | Ask reviewers which repigmentation question is open, then pre-register an omics question on it | Reviewer | A question experts disagree on. "Hands respond poorly" is already known and would not count |

## Outcome 1: Stop spread

| # | Deliverable | Needs | How we will know |
|---|---|---|---|
| 1.1 | Find how Tranquillo defines "stabilization" (EADV 2026 late-breaker LB-161, the protocol); if the definition is public, seal a forecast for Tranquillo 2's stabilization endpoint | **Audited (blocked on rubric / partial disclosure)** | Checked `2026-12-06`: CT.gov (`NCT05583526`, `NCT06072183`) lists stabilization only qualitatively without an operational rubric, while EADV 2026 LB-161 already publicized ~75%–80% vs ~60% freedom from progression; no cleanly prospective Tranquillo 2 stabilization seal is possible |
| 1.2 | A draft shared definition of arrest in active disease (for example, no new or enlarging lesions over 12 months, with VSAS at entry), circulated for comment | **Drafted** (awaiting Reviewer) | Drafted in [`docs/spread/arrest-definition-draft.md`](spread/arrest-definition-draft.md) alongside the 1,050-trial activity endpoint audit ([`activity-endpoints.json`](spread/data/activity-endpoints.json)) and pre-registered 4-cohort blood biomarker audit ([`blood-biomarker-result.md`](spread/blood-biomarker-result.md), 15th seal: `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`); ready to adopt or amend with clinicians |

## Outcome 4: Safe and reachable

Keep the [map](safety-access/README.md) current, at minimum effort. **Done (`2026-12-06`):** built a deterministic CT.gov clinical trial safety audit across all **30 posted vitiligo trials** ([`src/vitiligo/reports/safety_audit.py`](../src/vitiligo/reports/safety_audit.py), [`docs/safety-access/data/trial-safety-audit.json`](safety-access/data/trial-safety-audit.json), covering 10 topical JAK, 3 oral JAK, and 2 biologic trials including terminated `NCT06113328` MK-6194) and mapped global ruxolitinib cream regulatory/reimbursement access across the US, EU, UK, Canada, Japan, Australia, and LMICs. One item serves durability directly: **4.1**, the cost of a twice-weekly tacrolimus maintenance regimen against continuous ruxolitinib cream, for the trial synopsis in 3.5 (**Done**: evaluated in the [Translational Discovery Suite](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#economics): 99.7% lower drug cost, and $166–$340 against $47,747–$100,271 per relapse prevented, the tacrolimus effect resting on one small trial).

## Omics: where the public datasets fit

All are small; use them to generate hypotheses, never as evidence that a treatment works. "Samples" is the number GEO lists.

| Series | What it holds | Samples | Use here |
|---|---|---|---|
| GSE203262 | Single-cell RNA sequencing, matched lesional and non-lesional skin, stable disease | 12 | 3.6: the memory score is derived from it and sealed (labels resolved, see above) |
| GSE169238 | Mouse melanoma-associated vitiligo: single-cell and TCR sequencing of CD8 T cells from draining lymph node and affected skin | 16 | 3.6: resident-memory reference |
| GSE311770 | Bulk RNA sequencing of 1 mm biopsies: lesional, perilesional, non-lesional, control (2026; PMID 42220516) | 105 | 3.5: shows 1 mm biopsies work; regional signatures |
| GSE150954 | Hair-follicle melanocyte precursors from untreated and NB-UVB-treated vitiligo skin | 24 | 2.1: what drives regrowth |
| GSE256271 | NB-UVB responding vs non-responding lesions, same patients | 8 | 2.1: why some lesions do not respond |
| GSE231794 | Single-cell RNA sequencing of blood immune cells in progressive non-segmental vitiligo (`134,864` QC PBMCs) | 8 | 1.2 & CellGemma Phase B: PBMC reference (`PV1–PV5` vs `HC1–HC3`) |
| GSE186928, GSE205751, GSE282793 | Matched PBMC RNA-seq (5 pairs), purified T-cell microarrays (3 vs 3), and 10x Multiome PBMC nuclei (11 NSV, `48,173` QC nuclei) | 27 | 1.2 (15th seal, [`blood-biomarker-result.md`](spread/blood-biomarker-result.md)): out-of-sample blood validation confirmed bulk blood `IFN_JAK`/`Treg` fail (`0/4` cohorts) -> blood stays exploratory |
| GSE298871 | 10x scRNA-seq of human whole-skin vitiligo biopsies (6 LS, 5 paired NL, 6 HC; `24,634` QC cells) | 17 | 3.6 & 2.1 (14th seal, [`trm-singlecell-deconvolution-result.md`](durability/trm-singlecell-deconvolution-result.md)): proved `90.7%` dermal vascular endothelial `S1PR1` confounding; replicated $S_{\text{McSC}}$ (`5/5` cohorts) |
| GSE326094 | 10x Visium HD 8 µm FFPE spatial transcriptomics of intact human vitiligo skin (`117,559` bins) | 1 | 3.6 & 2.1 (16th seal, [`spatial-visium-result.md`](durability/spatial-visium-result.md)): 3rd-modality proof of `19.4x` dermal vascular `S1PR1` (`46` vs `0` bins, `115 µm` depth) & `6th` cohort $S_{\text{McSC}}$ confirmation |
| GSE234070, GSE129921 | Causal human perturbations: `28` *ex vivo* human skin explants (`±IFN-γ × ±JAK1 siRNA si3033`) & `12` primary human melanocytes (`4` matched donors `IFNg` vs `PBS`) | 40 | 3.6 & 2.1 (17th seal, [`human-perturbation-result.md`](durability/human-perturbation-result.md)): `si3033` `68%` `JAK1` KD (`IL15RA -32%`, `IFN_JAK` reversal `15.3%`); direct melanocyte IFN-$\gamma$ dedifferentiation (`MEL_DIFF -1.35`, `MCSC -0.64`) + `5.6x` `PDE4B` & `6.2x` `ITGA6` induction |
| GSE229557, GSE295344, GSE188603, GSE168325 | Multi-context human validation: ICI-vitiligo multi-tissue TCRβ (`10` patients, `42` samples), primary neutrophils ± IFN-$\gamma$ (`6`), `PIG3V` melanocytes ± HCQ (`4`), and `n=1` paired PrimeView skin (`2`) | 54 | 1.2, 2.1 & 3.6 (18th seal, [`multi-context-human-result.md`](durability/multi-context-human-result.md)): `69.4x` skin/PBMC TCR enrichment (`91.5%` absent in blood, `0/2,160` public); neutrophil `PDE4B`/`LAMC2` opposite to melanocytes & `S1PR1 -1.40` (5th neg control); basal HCQ neutral; `n=1` skin corroborates `S_McSC` (`-0.073`) |
| GSE45226, GSE31641 | Human melanocyte lineage staging (`24` ESC → Progenitor → Mature arrays) & chemical-vitiligo phenolic stress (`7` primary melanocytes `4-TBP` / `MBEH` `3/6/24 h`) | 31 | 2.1 (19th seal, [`melanocyte-staging-phenol-result.md`](repigmentation/melanocyte-staging-phenol-result.md)): proved `MCSC_CORE` (`+1.59`, $p = 2.4 \times 10^{-4}$) activates in progenitors while `MEL_DIFF` (`+2.15`, `AUROC = 1.000`) marks mature pigment; phenols drive UPR + `CXCL8`/`IL1B` independently of `IFN_JAK`/`ITGA6` (`S1PR1` neg control 6th–7th contexts) |
| GSE45223, GSE182301, GSE169237 | Human ectodermal lineage timecourse (`36` hESC → CNS/NC/BE), human suction-blister Olink proteomics (`38` samples, `184` assays), & FACS-sorted mouse MAV `Pmel` CD8+ T cells across 8 organs (`32`) | 106 | 1.2, 2.1 & 3.6 (20th seal, [`lineage-blister-trm-specificity-result.md`](durability/lineage-blister-trm-specificity-result.md)): proved `MCSC_CORE` melanocyte vs CNS selectivity (`AUROC = 1.000`, $p = 0.00108$; `S1PR1` 8th ctrl), protein-level suction-blister `CXCL9`/`CXCL11`/`IFN-gamma` (`10/12`, $p = 0.0034$) & `IL-15RA` (`11/12`, $p = 0.00049$), and endothelium-free `S_TRM` double dissociation (`AUROC = 1.000` vs lymphoid, `S1pr1 -4.69 log2`, `AUROC = 0.875` vs visceral; `T1 log_trm` mech. fail via pan-CD8 `Cd8b1` linear mean) |
| GSE102271, GSE180647, GSE247532, GSE302067 | Mouse FACS hair-follicle `Mitf^{mi-vga9/+}` McSCs (`6`), FACS vitiligo skin `CD8+` vs `CD11c+` subsets (`9`), 3× UVB telogen skin (`16`, `4F+4M`/arm), & hairless `hk14SCF/HRM` epidermal vitiligo (`7`) | 38 | 2.1 & 3.6 (21st seal, [`mitf-niche-uvb-vitiligo-result.md`](repigmentation/mitf-niche-uvb-vitiligo-result.md)): proved `Mitf` loss derepresses `12/12` innate ISGs (`+1.15 log2`, $p = 2.4 \times 10^{-4}$; `Pde4b`/`Itga6` flat; endogenous McSC `S1pr1` `5.49` `M3` fail), skin `CD8+` `S_TRM` (`+0.40` vs `-0.07`, `AUROC = 1.000`) vs myeloid `Il1b` (`179x`)/`Cxcl16` (`53.9x`), 3× UVB bulk `MCSC` fail (`-0.12`) with `Il15ra`/`Il15`/`Il7` drop & sex dimorphism, and hairless vitiligo `MEL_DIFF -2.59` / `IFN_JAK +1.03` conservation (`AUROC = 1.000`; `S1pr1` 10th–11th ctrls flat) |
| GSE176487, GSE344141, GSE273242, GSE53147 | Human 4-tissue sorted T-cell scRNA+scTCR (`8` libraries, `PT649` `n=1`, `8,351` `CD8+` cells), 2026 fluoxetine vs NB-UVB dorsal skin (`12`), mouse tail vitiligo + ABX + hippuric acid (`38`), & ear-skin vitiligo arrays (`6`) | 64 | 2.1 & 3.6 (22nd seal, [`human-trm-fluoxetine-microbiome-result.md`](durability/human-trm-fluoxetine-microbiome-result.md)): proved human `PT649` `CD8+` scTCR residency coupling (`78.4%` Skin clones absent in Blood, `AUROC = 0.894`, $p = 2.5 \times 10^{-62}$; Skin `S_TRM +0.257`, linear `S1PR1` `9.9x`/`14.9x` down, `IL7R` `77.5%`, `PDE4B` `37.9%`), Fluoxetine Day-3 bulk flat (`F1` fail) but sparing `NB-UVB` `Il1b` (`24.8x`)/`Lamc2` (`5.8x`) injury, `ABX` rescuing `MEL_DIFF +1.51` & `MCSC +0.70` while hippuric acid primes `ISG_12 +1.75` & `Il7`, and ear-skin `IFN_JAK +1.58` conservation (`S1pr1` 13th–14th ctrls) |
| GSE171161, GSE171221, GSE247694, GSE154024 | Multi-organ MAV `Pmel` `CD8+` scRNA-seq (`5,727` cells across 4 organs), splenic `Trp2` `WT` vs `Dct-/-` tolerance (`6`), 10x UVB ± COX-2 skin immune scRNA-seq (`18,065` cells), & 3rd-species spontaneous canine vitiligo/VKH NanoString (`8` dogs) | 33 | 2.1 & 3.6 (23rd seal — **100% corpus expression completion across all 40 viable GEO cohorts**, [`pmel-sctrm-tolerance-uvb-canine-result.md`](durability/pmel-sctrm-tolerance-uvb-canine-result.md)): showed `Pmel` `SC_RESIDENCY_6` Skin > all ($p = 5.6 \times 10^{-53}$) & `Il2rb`/`Il7r` skin-vs-LN inversion (`P1` fail: `D45.ln2` is LN-$T_{\text{RM}}$ `+0.539`), confirmed splenic self-tolerance non-resident (`S_TRM +0.09/+0.10`, invariant `S1pr1` 15th ctrl), proved cutaneous myeloid cells drive UVB `Il1b` (`10.8x` T cells, $p = 5.9 \times 10^{-50}$; `16.1 CP10K` in COX-2+UVB with `12.4x` T-cell drop; flat `S1pr1` 16th ctrl), and confirmed 3rd-species canine Type-1 `IFN_ISG_4` (`+2.03`, `AUROC = 1.000`, $p = 0.0179$; `CXCL10 37x`) conservation |

**Two gaps to fix (Now).**
- ~~**The GEO index is stale.**~~ Refreshed 2026-10-23: GSE311770 and two other series are in, and the papers were refreshed with them (+321 PubMed, +177 PMC).
- ~~**The weekly watch does not cover GEO.**~~ Added 2026-11 via NCBI E-utilities (`esearch` / `esummary` on `db=gds`) into `vitiligo discover watch` ([`src/vitiligo/discovery/watch.py`](../src/vitiligo/discovery/watch.py)).

## Gates

| Gate | Passed if | If passed | If not |
|---|---|---|---|
| **A. Outside review** | At least two reviewers answer by 2027-01-31 | Their answers set 2.3 and 1.2; ask one of them for a clinical-lead or biostatistician introduction | Present at a conference or go through a patient organization; keep work that needs no partner moving |
| **B. Stopping forecast scored** | The forecast beats the uninformed benchmark | Topical-to-oral transfer is usable for the tapering forecast (3.3) | Widen the transfer uncertainty in a pre-registered revision before sealing 3.3 |
| **C. Memory signature tested** | It predicts relapse in its first test | Write a lab proposal for the mechanism | Drop it and record the failure |
| **D. Clinical lead** | A named lead by mid-2027 | Protocol synopsis and funding application (3.5) | Publish the concept openly so others can run it |

## The next 90 days (to 2027-01-21)

In order:
1. **Send the review pack** to 2–3 clinicians or researchers and one patient organization (gate A). Reviewer.
2. ~~**Add GEO to the watch**~~ (Done: `watch.geo()` via NCBI E-utilities; refresh registries on schedule). Now.
3. ~~**Seal a baseline beside the next model forecast**~~ (Done `2026-12-04`: `baseline-pooled` & `baseline-effect` sealed for all 9 unreported targets, [`baseline-prospective-preregistration.md`](baseline-prospective-preregistration.md)). Now.
4. ~~**Build and seal the resident-memory score**~~ (Done: [`docs/durability/trm-signature-preregistration.md`](durability/trm-signature-preregistration.md), sealed `2c102804`). Now.
5. ~~**Build the repigmentation evidence map**~~ (Done: [`docs/repigmentation/README.md`](repigmentation/README.md)). Now.
6. ~~**Look for Tranquillo's stabilization definition**~~ (Audited `2026-12-06`: CT.gov rubric remains qualitative and EADV 2026 LB-161 already publicized ~75%–80% freedom from progression; recorded in [`docs/spread/README.md`](spread/README.md)). Done.
7. **Get full text of the two paywalled 2026 TRuE-V papers** (`PMID 41453117`, `PMID 41985560`; open-abstract MoA `PMID 42869214` added) and ~~**cost the maintenance regimen**~~ (Done: evaluated in the [Translational Discovery Suite](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery)). Now (library/author copy).
8. ~~**Upload Zenodo corpus snapshot**~~ (**Done `2026-12-16`:** Apache-2.0 DOI [`10.5281/zenodo.25288393`](https://doi.org/10.5281/zenodo.25288393) / concept DOI [`10.5281/zenodo.25288392`](https://doi.org/10.5281/zenodo.25288392)) and **submit preprints** ([methods `v1.7`](methods-preprint-draft.md) and [forecasting `v0.3`](forecasting-preprint-draft.md), 15 Apache-2.0 preprint vector SVGs + 23 Apache-2.0/CC-BY seals, accompanied by the segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37 Technical Note `v1.1` in [`docs/kinome/`](kinome/README.md) [Seals #24–#27, 3 vector SVGs]). Reviewer.

**By 2027-01-21 we should know** whether reviewers will engage, whether the memory score is sealed and waiting for its test, and what limits repigmentation on the body and hands. We will have no answer yet to the durability question itself: that waits for Tranquillo LTE.
