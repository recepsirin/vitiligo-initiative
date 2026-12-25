# Documentation Index

> [!NOTE]
> **Open Translational Research Software & Data.**
> The documentation in this repository spans software engineering architecture, Bayesian trial modeling, and *in silico* translational biology hypotheses. These materials are computational research tools intended to guide preclinical laboratory exploration; they do not constitute validated clinical protocols or medical treatment advice.

---

## Documentation Map

```
docs/
├── Engineering & Systems Architecture       (CLI, ingest pipeline, Docker, API)
├── In Silico Translational Dossiers         (Multi-target GNN hypotheses, synergy matrix, targets)
├── Pre-registrations & Cryptographic Seals  (Frozen model weights, sealed trial forecasts)
├── Domain Modules & Validation Concepts     (Durability, mechanisms, repigmentation, safety)
└── Internal Working Manuscript Drafts       (Engine & forecasting preprint drafts)
```

Interactive exploration of candidate rankings, clinical trial outcomes, and open data exports is hosted live at the **[Vitiligo Translational Discovery Suite](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite)** on Hugging Face Spaces.

---

### 1. Engineering & Systems Architecture

Core technical documentation for developers, bioinformaticians, and system administrators running or extending the platform:

| Document | Purpose & Scope | Primary Commands |
|---|---|---|
| [`architecture.md`](architecture.md) | High-level system design: SQLite corpus, FAISS vector index, relation graph, and FastAPI endpoints. | `vitiligo serve` |
| [`engine.md`](engine.md) | Comprehensive CLI reference, registry ingest crawlers (PubMed, PMC, CT.gov, WHO ICTRP), and local embedding pipeline. | `vitiligo ingest`, `vitiligo search` |
| [`deploy.md`](deploy.md) | Deployment runbook: Docker containerization, local host prerequisites, environment variables, and memory requirements. | `docker-compose up` |
| [`discovery-loop-plan.md`](discovery-loop-plan.md) | Statistical discovery loop: controlling the False Discovery Rate (FDR) at $\le$ 10% across sequential trial claims. | `vitiligo discovery run` |
| [`jak-scenario-model.md`](jak-scenario-model.md) | Hierarchical Bayesian scenario model forecasting arm-level responder rates across drug, dose, and week. | `vitiligo model predict` |
| [`roadmap.md`](roadmap.md) | Development roadmap, milestone tracking, and quality gates across versions. | — |
| [`strategic-plan.md`](strategic-plan.md) | Institutional mission, project phases, and operational non-goals. | — |

---

### 2. In Silico Translational Research Dossiers

To keep the repository clean and developer-focused, the computational pharmacology dossiers and dynamic GNN screening datasets have been migrated into the **[Translational Discovery Suite](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite)** on Hugging Face Spaces. Researchers can explore them interactively and download the full Markdown dossiers and raw CSV tables:

| Dossier / Asset | Key Focus | Live Space Location & Downloads |
|---|---|---|
| **Multi-Target Investigator Brief** | Overcoming the oral kinase plateau (~15% clearance) via concurrent immune shielding, McSC mobilization, and PDE4B barrier suppression. | [Methods & data → Documents](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#methods-dossiers) · Markdown |
| **Preclinical Assay Cascade (VAL-DOSSIER-2026-V1)** | Three-stage experimental assay pipeline: in vitro HEM rescue, ex vivo organotypic skin explants, and suction blister roof flow cytometry. | [Methods & data → Documents](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#methods-dossiers) · Markdown |
| **Dual-Action Formulation & Delivery Guide** | Physicochemical logP matching, Franz cell diffusion testing, vehicle bases, and follicular reservoir accumulation. | [Methods & data → Documents](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#methods-dossiers) · Markdown |
| **Clinical Protocol Bridges & Trial Concepts** | Synchronized NB-UVB phototherapy (`NCT05247489`), testing the exploratory `PDE4B` cAMP-barrier hypothesis, and step-down maintenance design. | [Methods & data → Documents](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#methods-dossiers) · Markdown |
| **Stage-2 Reranked Candidate Ledger** | 5-fold cross-validated reranking of the screen's top 81 of 939 drugs (AUROC 0.8890). | [Drug discovery → Single agents](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#combinations-rerank) · CSV |
| **Pairwise In-Silico Combination Hypotheses** | Cross-axis pathway complementarity and target orthogonality across top shortlisted compounds (graph-derived hypotheses, not measured assays). | [Drug discovery → Combinations](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#combinations-pairs) · CSV |
| **Reverse Target Screening Ledger** | ComplEx decoder link prediction identifying candidates targeting PDE4B, EDNRB, MITF, and IL-15. | [Drug discovery → Target screen](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#combinations-reverse) · CSV |
| [`scientific-brief.md`](scientific-brief.md) | Disease biology, auto-antigen pathogenesis, and structural evidence gaps in non-segmental vitiligo. | In-repo background brief |
| [`governance-ethics-brief.md`](governance-ethics-brief.md) | Governance principles, patient safety guardrails, transparency, and data privacy framework. | In-repo policy document |

---

### 3. Pre-registrations & Cryptographic Seals

To prevent post-hoc data fitting, every model prior, forecast evaluation rule, omics/proteomics/perturbation analysis, *in silico* signaling/repurposing audit, and foundation-model benchmark is pre-registered and SHA-256 hashed before evaluation (`scripts/model/verify_preregistrations.py`: **`32/32` verified seals**, covering all `40` viable expression GEO cohorts across `16` Apache-2.0/CC-BY omics/proteomics/deconvolution/spatial-L–R/genetics-safety/topical-potency audits, `4` segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37 / single-cell-spatial / 3D-genetics-escape audits, and `1` segregated `HAI-DEF` EmbeddingGemma multimodal audit). For cross-cohort summaries, see the [cross-seal synthesis](cross-seal-evidence-synthesis.md) ([JSON](cross-seal-evidence-synthesis.json)), the [6-layer 33-target convergence matrix](target-convergence-matrix.md) ([JSON](target-convergence-matrix.json)), the [5-cohort biological split-half noise-ceiling audit](cellgemma-noise-ceiling-audit.md) ([JSON](cellgemma-noise-ceiling-audit.json)), the [AlphaFold Kinome module (`CC BY-NC 4.0`)](kinome/README.md), and the [EmbeddingGemma for Biomedicine multimodal audit (`HAI-DEF`)](embeddinggemma/README.md):

| Pre-registration | Registered Scope | Cryptographic Verification |
|---|---|---|
| [`lab/simulator/PREREGISTRATION.md`](../lab/simulator/PREREGISTRATION.md) | Mechanistic patient-level simulator locked exam (failed against `v0.2`, −170.6 vs −124.0). | Sealed `simulator` |
| [`model-v0.3-preregistration.md`](model-v0.3-preregistration.md) | Hierarchical scenario-model challenger fitted without Phase 3 oral toplines (not adopted). | Sealed `v0.3` |
| [`model-v0.4-preregistration.md`](model-v0.4-preregistration.md) | Phase 3 shift challenger trained alongside public oral toplines. | Sealed `v0.4` |
| [`model-v0.5-preregistration.md`](model-v0.5-preregistration.md) | Phase 3 shift + route-specific placebo challenger (won sealed STOP-V T-VASI50 test by `+4.19` nats). | Sealed `v0.5` |
| [`model-v0.6-preregistration.md`](model-v0.6-preregistration.md) | Arm-level baseline severity (`F-VASI` / `T-VASI`) covariate challenger (not adopted, `−2.79` nats E1). | Sealed `v0.6` |
| [`model-v0.7-preregistration.md`](model-v0.7-preregistration.md) | Phototherapy time-course separation (`T50_photo`) challenger (not adopted; cut TRuE-V facial overshoot 76%). | Sealed `v0.7` |
| [`model-v0.8-preregistration.md`](model-v0.8-preregistration.md) | `T50_photo` + week-24-saturated placebo drift challenger (not qualified; `8/8` facial Manski inside, T-VASI `4/8`). | Sealed `v0.8` |
| [`baseline-prospective-preregistration.md`](baseline-prospective-preregistration.md) | Prospective log-odds simple baselines (`baseline-pooled`, `baseline-effect`) across 9 unreported JAK trial targets. | Sealed Baselines |
| [`durability-forecast-preregistration.md`](durability-forecast-preregistration.md) | Prospective relapse hazard evaluation rules following treatment cessation (Tranquillo LTE). | Sealed Durability |
| [`durability/trm-signature-preregistration.md`](durability/trm-signature-preregistration.md) | **$T_{\text{RM}}$ Relapse Index ($S_{\text{TRM}}$):** gene panels and formula of the relapse score (17 genes), with its falsification rule (hazard ratio per SD > 1). Amended 2026-11-12. | **Seal `2c102804`** (hypothesis record) |
| [`durability/trm-cross-cohort-preregistration.md`](durability/trm-cross-cohort-preregistration.md) | Cross-cohort bulk & 1 mm punch biopsy feasibility validation of sealed $S_{\text{TRM}}$ across 4 cohorts (`ASSAY_DETECTION_FAILURE_1MM`). | Sealed `trm-cross-cohort` |
| [`durability/trm-singlecell-deconvolution-preregistration.md`](durability/trm-singlecell-deconvolution-preregistration.md) | Single-cell compartment deconvolution on `GSE298871` (`24,634` QC cells): proved `90.7%` endothelial `S1PR1` confounding and replicated $S_{\text{McSC}}$ (`5/5` cohorts). | Sealed `trm-singlecell-deconvolution` |
| [`durability/spatial-visium-preregistration.md`](durability/spatial-visium-preregistration.md) | 8 µm Visium HD spatial proof on `GSE326094` (`117,559` bins): 3rd-modality `19.4x` dermal vascular `S1PR1` (`46` vs `0` bins, `115 µm` depth) & `6th` cohort $S_{\text{McSC}}$ confirmation. | Sealed `spatial-visium` |
| [`durability/human-perturbation-preregistration.md`](durability/human-perturbation-preregistration.md) | Causal human perturbation validation (`GSE234070` `JAK1` siRNA explants & `GSE129921` IFN-$\gamma$ melanocytes): `68%` `JAK1` KD (`15.3%` reversal), direct melanocyte dedifferentiation & `5.6x` `PDE4B` induction. | Sealed `human-perturbation` |
| [`durability/multi-context-human-preregistration.md`](durability/multi-context-human-preregistration.md) | Multi-context human validation (`GSE229557` ICI-vitiligo TCRβ `69.4x` skin/PBMC enrichment & `0/2,160` public clones, `GSE295344` neutrophils opposite `PDE4B`/`LAMC2` & `S1PR1` neg control, `GSE188603` HCQ neutral, `GSE168325` `n=1` $S_{\text{McSC}}$ corroboration). | Sealed `multi-context-human` |
| [`durability/lineage-blister-trm-specificity-preregistration.md`](durability/lineage-blister-trm-specificity-preregistration.md) | Ectodermal lineage selectivity (`GSE45223`), human suction-blister Olink proteomics (`GSE182301`, `IL-15RA` `11/12`), & endothelium-free FACS `Pmel` `S_TRM` double dissociation (`GSE169237`, `S1pr1` `25.8x` down). | Sealed `lineage-blister-trm` |
| [`durability/human-trm-fluoxetine-microbiome-preregistration.md`](durability/human-trm-fluoxetine-microbiome-preregistration.md) | Human 4-tissue `CD8+` scRNA+scTCR (`GSE176487`, `PT649` `n=1`, `78.4%` Skin clones absent in Blood, `AUROC = 0.894`), fluoxetine vs. NB-UVB (`GSE344141`), microbiome/HA (`GSE273242`, `ABX` rescue), & ear skin (`GSE53147`). | Sealed `human-trm-fluoxetine-microbiome` |
| [`durability/pmel-sctrm-tolerance-uvb-canine-preregistration.md`](durability/pmel-sctrm-tolerance-uvb-canine-preregistration.md) | Multi-organ `Pmel` scTRM (`GSE171161`), `Dct-/-` splenic tolerance (`GSE171221`), single-cell UVB ± COX-2 myeloid `Il1b` (`GSE247694`, `10.8x` T cells), & 3rd-species canine vitiligo/VKH (`GSE154024`, `IFN_ISG_4 +2.03`, `AUROC = 1.000`). | Sealed `pmel-sctrm-tolerance-uvb-canine` |
| [`repigmentation/follicular-reservoir-preregistration.md`](repigmentation/follicular-reservoir-preregistration.md) | **Follicular McSC Reservoir Signature ($S_{\text{McSC}}$, 12 genes):** derived from `GSE150954` and validated across 1 mm punch biopsies + 4 bulk cohorts + `GSE256271` (`MCSC_1MM_BULK_READY`, Stouffer $p = 3.5 \times 10^{-10}$). | Sealed `follicular-reservoir` |
| [`repigmentation/melanocyte-staging-phenol-preregistration.md`](repigmentation/melanocyte-staging-phenol-preregistration.md) | Human melanocyte developmental staging (`GSE45226`: `MCSC_CORE` progenitor activation vs `MEL_DIFF` mature `AUROC = 1.000`) & chemical-vitiligo phenols (`GSE31641`: `4-TBP`/`MBEH` UPR + `CXCL8`/`IL1B` independent of `IFN_JAK`/`ITGA6`). | Sealed `melanocyte-staging-phenol` |
| [`repigmentation/mitf-niche-uvb-vitiligo-preregistration.md`](repigmentation/mitf-niche-uvb-vitiligo-preregistration.md) | Causal `Mitf`–ISG McSC feedback (`GSE102271`, `12/12` ISGs up), vitiligo skin myeloid–CD8 niche (`GSE180647`), 3× UVB telogen dimorphism (`GSE247532`), & hairless-skin conservation (`GSE302067`). | Sealed `mitf-niche-uvb-vitiligo` |
| [`spread/blood-biomarker-preregistration.md`](spread/blood-biomarker-preregistration.md) | Multi-cohort peripheral blood replication (`GSE186928`, `GSE205751`, `GSE282793` vs `GSE231794`): `0/4` bulk replication -> `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`. | Sealed `blood-biomarker` |
| [`voi-preregistration.md`](voi-preregistration.md) | Value-of-Information (VoI) acquisition function for prioritizing evidence collection. | Sealed VoI |
| [`voi-ranking-preregistration.md`](voi-ranking-preregistration.md) | Frozen trial ranking criteria based on expected epistemic uncertainty reduction. | Sealed Ranking |
| [`kinome/alphafold-kinome-vitiligo-preregistration.md`](kinome/alphafold-kinome-vitiligo-preregistration.md) | **AlphaFold Kinome Ser/Thr Vitiligo Audit (`CC BY-NC 4.0`, `< perturbation_in_vitro`):** Gate 1 calibration (`7/12` top-15, median rank `9.0`, $p = 0.00195$, `0` Tyr), Gate 2 human–mouse conservation (`17` pairs, `OR = 52.8`, $p = 1.79 \times 10^{-11}$), Gate 3 skin expression pruning (removes retinal `GRK1`, testis `GRK4`), and exploratory `score >= 0.25` white-space/conflict map ([result](kinome/alphafold-kinome-vitiligo-result.md)). | Sealed `alphafold-kinome` |
| [`kinome/kinome-chembl-repurposing-preregistration.md`](kinome/kinome-chembl-repurposing-preregistration.md) | **AlphaFold Kinome × ChEMBL 37 Clinical Repurposing & 50-Kinase Selectivity Audit (`CC BY-NC 4.0 / CC BY-SA 3.0`, `< perturbation_in_vitro`):** `46/50` kinases (`11.5x` local KG) with `132` Ph$\ge 2$ inhibitors (`43` oncology-only excluded), `8` strict `Zero-Onc` clean immune `MAPK14` candidates (`BMS-582949`, `losmapimod`, `ARRY-797`), `7` strict `Zero-Onc` clean regenerative candidates (`netarsudil`, `ripasudil`, `tideglusib`, `indirubin`), white-space PKC bridges (`sotrastaurin`, `ruboxistaurin`), & `24/50` Open Targets chemical probes ([result](kinome/kinome-chembl-repurposing-result.md)). | Sealed `kinome-repurposing` |
| [`kinome/kinome-singlecell-spatial-preregistration.md`](kinome/kinome-singlecell-spatial-preregistration.md) | **Single-Cell (`43,635` Cells) & 8 µm Visium HD Spatial (`117,559` Bins) Kinome Co-Residency Audit (`CC BY-NC 4.0`):** `4/4` arms PASS (`S1PR1–GRK2/5/6` `92.3%` endothelial; `16/16` `VAL` leads co-resident; `PRKCQ`/`PRKCB` immune-restricted vs `PRKCA`/`PRKCD`/`PRKD1` in melanocytes; regen `2.69×` epidermis/vascular) ([result](kinome/kinome-singlecell-spatial-result.md)). | Sealed `kinome-sc-spatial` |
| [`kinome/kinome-structure-genetics-escape-preregistration.md`](kinome/kinome-structure-genetics-escape-preregistration.md) | **3D AFDB v6 Steric Accessibility, `gnomAD`/MGI Genetics, & Causal `JAK1`-Escape Kinome Audit (`CC BY-NC 4.0`):** `5/6` gates PASS (`RSA 0.711` vs `0.497`, `MOD_RES OR=10.46`, buried kills `CTNNB1 179S` & `IL1B 133S`; `5/6` Tier 1B constrained -> topical; `4/4` Tier 1A escape `JAK1` KD; `ROCK1`/`ROCK2` up in `PL`) ([result](kinome/kinome-structure-genetics-escape-result.md)). | Sealed `kinome-sge` |
| [`embeddinggemma/embeddinggemma-biomed-vitiligo-preregistration.md`](embeddinggemma/embeddinggemma-biomed-vitiligo-preregistration.md) | **EmbeddingGemma for Biomedicine 4-Arm Multimodal Vitiligo Audit (`HAI-DEF Terms of Use`):** `6/9` gates PASS + `3` diagnostics (`14,509` docs `+0.204` Exact-ID MRR, `96.9%` `256-D` MRL; `2,000` 6.4K-token cells `0.8695` biopsy transfer vs `PCA-50 0.6083`; world-first zero-shot `Text -> Single-Cell` `0.761 -> 0.824` centered & `S1PR1+ 1.000`; `18/18` `100%` `440M` figure ceiling tie) ([result](embeddinggemma/embeddinggemma-biomed-vitiligo-result.md)). | Sealed `embeddinggemma` (`3659b86df307`) |
| [`durability/biopsy-compartment-deconv-preregistration.md`](durability/biopsy-compartment-deconv-preregistration.md) | **105 1 mm Biopsy Single-Cell NNLS Compartment Deconvolution & Endothelial-Residualized `S_TRM` Audit (`GSE311770`, Apache-2.0):** Primary `D0` mechanically caught ambient-RNA leakage under single-UMI priority gating; Amendment 1 (`240` non-circular markers, `0%` `S_TRM`/`S_McSC` overlap) hit LODO `r = 0.9790`, `D1a` dermal contrast `AUROC = 1.0000` (`6.1%` 1 mm vs `0.0%` blisters), `D2a` melanocyte depletion (`rho = +0.719` vs `S_McSC`), `D2b` endothelial constancy, & `D3 = COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED` ([result](durability/biopsy-compartment-deconv-result.md)). | Sealed `biopsy-deconv` (`d056432738e0`) |
| [`durability/spatial-lr-niche-preregistration.md`](durability/spatial-lr-niche-preregistration.md) | **7-Cohort Spatially-Constrained Cell-Cell Communication (L–R) & `JAK1`-Escape Niche Interactome (`Apache-2.0`):** `32` canonical L–R pairs across `7` human cohorts (`GSE203262`, `GSE298871`, `GSE326094` `8 µm` Visium HD, `GSE182301` Olink proteomics, `GSE234070`, `GSE129921`, `GSE311770`) + `vitiligo.db` trial white-space; **`3/7` Primary PASS (`N5–N7`) + `4` honest diagnostics** (proving `IFN-γ` strips `5` melanocyte trophic/adhesion receptors `KIT`/`MET`/`EDNRB`/`FZD1`/`CDH1` in `4/4` donors despite rising blister `SCF`/`HGF` ligands, `3/3` adhesion controls `<=24 µm` co-localized at `0 µm` vs `KDR 72.2 µm`/`DLL4 93.1 µm` [$p=2.7\times 10^{-39}$], and `11` zero-trial white-space circuits) ([result](durability/spatial-lr-niche-result.md)). | Sealed `spatial-lr-niche` (`f3cc9c103221`) |
| [`durability/human-genetics-druggability-preregistration.md`](durability/human-genetics-druggability-preregistration.md) | **78-Gene Human Causal Genetics (Open Targets `26.09`), `gnomAD` `LOEUF`, Directional `Zero-Onc` Repurposing & ClinicalTrials.gov v2 Safety Audit (`Apache-2.0`):** **`5/6` Primary Gates PASS (`G1a, G1b, G3, G4, G5`; `G2` honest near-miss `p=0.0150` vs `<0.01`):** double genetic dissociation (`7/23` Class 1 Mendelian hypopigmentation incl. `KIT`/`KITLG`/`EDNRB`/`EDN3` vs `1/34` Class 2 [`NLRP1`], $p=5.34\times 10^{-3}$; `22/45` immune autoimmune GWAS vs `4/23` Class 1, $p=0.0102$), `29` salt-deduplicated `Zero-Onc` escape leads (`IGURATIMOD`, `MARAVIROC`, `LERONLIMAB`, `MAVORIXAFOR`, `AXATILIMAB`, `EMAPALUMAB`, `BASILIXIMAB`) with `56` wrong-direction trophic antagonists blocked, and cross-modal `KIT` depigmentation proof across `9,575` CT.gov patients (`0/6,350` [`0.00%`] clean escape vs `94/3,225` [`2.91%`] `KIT`-colliding `CSF1R` TKIs, $p=1.5\times 10^{-45}$) ([result](durability/human-genetics-druggability-result.md), [Figure 15](figures/methods/fig15_human_genetics_druggability_safety.svg)). | Sealed `human-genetics-druggability` (`be92477aa5e7`) |
| [`durability/topical-potency-selectivity-preregistration.md`](durability/topical-potency-selectivity-preregistration.md) | **Topical Permeation (`Potts–Guy`/`RDKit`), Quantitative `ChEMBL 37` Potency, Biochemical `KIT`/`hERG` Selectivity & Skin Target-Engagement Audit (`Apache-2.0` / `ChEMBL 37 CC BY-SA 3.0`):** **`6/6` Primary Gates PASS (`P1–P5`):** `8/8` FDA derm creams `<= 500 Da` (`MAVORIXAFOR` `349.5 Da` / `log10 Kp -2.31` / `22.9 nM` sole **Tier A passive-topical nanomolar clean** lead matching `RUXOLITINIB` cream), `IGURATIMOD` honestly downgraded (`6.76 µM` weak `MIF` potency + `72.4%` human skin melanocyte `MIF` watch), and full-proteome `ChEMBL 37` caught **both** previously unflagged `CSF1R` TKIs (`LINIFANIB` `KIT 8.77`, `EDICOTINIB` `KIT 7.70`; `6/6` assayed `CSF1R` TKIs collide with `KIT` vs. `0/12` non-kinase leads, $p=2.58\times 10^{-4}$), producing the `5`-circuit Apache-2.0 `VAL-NICHE-2026-V1` portfolio ([result](durability/topical-potency-selectivity-result.md), [Figure 16](figures/methods/fig16_topical_potency_kit_selectivity.svg)). | Sealed `topical-potency-selectivity` (`96aee903a2d0`) |

---

### 4. Domain Subdirectories

Specialized submodules containing domain-specific concept notes and health-economics analyses:

* **[`durability/`](durability/README.md):** Resident memory T-cell ($T_{\text{RM}}$) biology, suction blister vs. 1 mm punch biopsy feasibility, and low-dose maintenance trial concepts.
* **[`mechanisms/`](mechanisms/README.md):** Falsifiable mechanistic claims structured on a causal ladder with testable hypotheses.
* **[`safety-access/`](safety-access/README.md):** Long-term JAK safety synthesis, global recruiting clinical trial access audit ([`trial-access-geography-audit.md`](safety-access/trial-access-geography-audit.md), `216` actively recruiting trials across `51` countries), US/UK access, and maintenance pharmacoeconomics (continuous topical ruxolitinib cream \$14,658/yr vs. twice-weekly generic tacrolimus ointment \$45/yr).
* **[`benchmark/`](benchmark/README.md):** **Vitiligo-Bench v1.0** — model-agnostic virtual-cell perturbation benchmark, offline scoring harness, noise-ceiling leaderboard, and `GSE272551` DEG ground truth.
* **[`gnn-temporal-backtest.md`](gnn-temporal-backtest.md):** **Zero-Leakage Frozen-Cutoff Temporal GNN Backtest** (`<= 2020` / `<= 2022` / Leave-Upadacitinib-Out) benchmarking `RGAT+ComplEx` head-to-head against 2-hop shared-target Adamic-Adar and node-degree hub controls ([Figure 18](figures/methods/fig18_gnn_temporal_backtest.svg)).
* **[`relations/extractor-validation-protocol.md`](relations/extractor-validation-protocol.md):** **Relation-Extractor Structural Audit & Blinded 400-Relation Dual-Annotator Pack** (`21,138` edges / `44,004` snippets cross-corroboration & calibration audit, blinded `N = 400` 6-predicate CSV sheet, and offline Cohen's $\kappa$ / Wilson 95% CI scorer; [Figure 19](figures/methods/fig19_extractor_audit.svg)).
* **[`repigmentation/`](repigmentation/README.md):** Follicular melanocyte stem-cell (McSC) activation biology, trial endpoint gaps, and anatomical response kinetics.
* **[`spread/`](spread/README.md):** Outcome 1 global disease-activity endpoint audit (`83/857` interventional trials), draft consensus arrest definition, and pre-registered 4-cohort peripheral blood biomarker audit.
* **[`kinome/`](kinome/README.md):** Pre-registered AlphaFold Kinome (`CC BY-NC 4.0`) & ChEMBL 37 (`CC BY-SA 3.0`) Ser/Thr signaling audits (Seals #24–#25), visually verified 3-panel vector summary figure, and laboratory-ready preclinical assay cascade (`VAL-KINOME-2026-V1`, `< perturbation_in_vitro`).

---

### 5. Working Manuscript Drafts

Internal working drafts documenting the underlying methodology (rendered offline to HTML + print-ready PDF via `scripts/review/render_preprints.py`, `26` Apache-2.0 pure-Python vector SVG figures + `3` segregated `CC BY-NC 4.0` Kinome SVGs = `29` committed SVGs total):

* **[`methods-preprint-draft.md`](methods-preprint-draft.md):** Technical manuscript draft (`v2.0`, `17` vector SVGs + runtime benchmark) describing the multi-registry evidence engine, hybrid retrieval, relation graph, all `16` Apache-2.0 pre-registered translational validation seals (including Seals #29–#32: 1 mm biopsy compartment deconvolution, 7-cohort spatial L–R / `JAK1`-escape niche interactome, 78-gene human genetics / `9,575`-patient CT.gov `KIT` safety proof, and `ChEMBL 37` / `Potts–Guy` topical permeation & hidden `KIT` selectivity audit), the 6-layer 33-target translational convergence matrix, and `VAL-NICHE-2026-V1` wet-lab power.
* **[`cellgemma-preprint-draft.md`](cellgemma-preprint-draft.md):** Standalone CellGemma transfer-boundary manuscript (`v1.0`, `4` vector SVGs + hardened exact permutation / stratified bootstrap statistics in [`cellgemma-hardened-stats.json`](cellgemma-hardened-stats.json)) across `8` pretrained decoders, `3` primary human vitiligo cohorts, and `515` scored runs.
* **[`forecasting-preprint-draft.md`](forecasting-preprint-draft.md):** Methodological draft (`v0.3`, `3` vector SVGs) detailing sealed Bayesian forecasting, prospective baselines, and registry evaluation (`32/32` repo-wide verified seals, `2026-12-20` watch sync).
* **[`kinome/kinome-preprint-draft.md`](kinome/kinome-preprint-draft.md):** Segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37 technical note (`v1.1`, `3` vector SVGs, Seals #24–#27).

---

### 6. Public Exploration & Data Downloads

Code, models, and the static Space are released under **Apache 2.0**; the knowledge graph dataset is released under **CC BY 4.0** (with ChEMBL/DrugCentral subsets under **CC BY-SA 4.0** and WHO ICTRP subsets under WHO's non-commercial terms). Pre-registered AlphaFold Kinome audit outputs under [`docs/kinome/`](kinome/alphafold-kinome-vitiligo-result.md) derive from EMBL-EBI / Google DeepMind AlphaFold Kinome data licensed under **CC BY-NC 4.0** (non-commercial research only) and are strictly excluded from the Apache-2.0 / CC BY 4.0 Knowledge Graph and Zenodo releases:
* **Live Discovery Space:** [https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite) · [**Standalone Recruiting Trial Finder**](https://vitiligo-initiative-vitiligo-discovery-suite.static.hf.space/trial-finder.html)
* **Knowledge Graph Dataset:** [https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-knowledge-graph)
* **CellGemma Perturbation Benchmark Dataset:** [https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark)
* **AlphaFold Kinome & ChEMBL 37 Audit Dataset (`CC BY-NC 4.0`, non-commercial only):** [https://huggingface.co/datasets/vitiligo-initiative/vitiligo-alphafold-kinome-audit](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-alphafold-kinome-audit)
* **EmbeddingGemma for Biomedicine Audit Dataset (`HAI-DEF Terms of Use`):** [https://huggingface.co/datasets/vitiligo-initiative/vitiligo-embeddinggemma-biomed-audit](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-embeddinggemma-biomed-audit)
* **Relational GNN Model:** [https://huggingface.co/vitiligo-initiative/vitiligo-relational-gnn](https://huggingface.co/vitiligo-initiative/vitiligo-relational-gnn)
* **Relation Extractor Model:** [https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor](https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor)
