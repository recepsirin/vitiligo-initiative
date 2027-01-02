# Where CellGemma Transfers and Where It Does Not: A Pre-Registered Empirical Audit Across Eight Pretrained Decoders and Three Primary Human Vitiligo Cohorts

**Date:** January 2027 · **Preprint:** v1.0 · **Target Category:** Bioinformatics (New Results)  
**Author:** Recep Sirin¹  
**Affiliation:** ¹ Independent Researcher, The Vitiligo Initiative  
**Keywords:** single-cell perturbation prediction; virtual cell foundation model; CellGemma; transfer learning; pre-registration; noise ceiling; vitiligo; human immunology  
**Code, Data & Archive:** [github.com/recepsirin/vitiligo-initiative](https://github.com/recepsirin/vitiligo-initiative) (Apache-2.0) · Hugging Face Benchmark (18 configs, 515 runs, 11 raw JSONs): [vitiligo-initiative/vitiligo-cellgemma-benchmark](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark) · Zenodo (`v1.7.0`): [10.5281/zenodo.25637393](https://doi.org/10.5281/zenodo.25637393) (Concept DOI: [10.5281/zenodo.25288392](https://doi.org/10.5281/zenodo.25288392))

---

## Abstract

**Background.** Single-cell perturbation foundation models are increasingly proposed for zero-shot therapeutic screening, yet external evaluations rarely test where domain transfer succeeds versus fails in primary human disease tissue under pre-registered pass/fail gates and explicit biological noise ceilings.

**Methods.** We conducted a six-stage, SHA-256 pre-registered empirical audit (`PREREG-CELLGEMMA` V1–V6; 515 primary deterministic `bfloat16` runs plus a 3-run 2,048-token sensitivity ablation) of Google DeepMind's `google/cellgemma-e4b` across 8 of its 13 pretrained Stage-2 `ExpressionDecoder` modules (`parse`, `dong`, `tahoe`, `l1000`, `emeraldbay`, `sciplex`, `jurkat`, `tisch`) grounded in three primary human vitiligo cohorts: 3D pigmented skin equivalents treated with PDE4 inhibitors (`GSE272551`), matched lesional/non-lesional suction-blister skin (`GSE203262`), and 135,256 peripheral blood mononuclear cells across 8 donors (`GSE231794`). Every small-sample gate is accompanied by exact exhaustive permutation nulls, bias-corrected Hedges' $g$, stratified bootstrap or Fisher-$z$ 95% confidence intervals, and model-free biological split-half noise ceilings.

**Results.** Only the two in-distribution human PBMC cytokine decoders (`parse`, `dong`) passed pre-registered calibration (AUROC = 1.000, Hedges' $g = +5.49$ and $+7.00$; discrete exact permutation floor $1/35 = 0.0286$ per decoder, tightening to $p = 3.33 \times 10^{-4}$ [$1/3{,}003$, $g = +7.44$] when pooled across decoders and $p = 1.25 \times 10^{-4}$ [$1/8{,}008$, $g = +3.55$] across an expanded 16-cytokine panel). Across 84 matched 6-lineage cytokine contrasts, `parse` and `dong` correlated at $r = 0.751$ (95% CI $[0.640, 0.832]$, $p = 1.92 \times 10^{-16}$), rising to $r = 0.809$ ($[0.679, 0.889]$, $n = 47$) after filtering Stage-1 single-sign token collapse (87/296 atlas runs, 29.4%). Conversely, 0/4 cancer-line small-molecule decoders transferred to primary 3D skin ($r = -0.096$ to $+0.085$, capturing $-10.4\%$ to $+8.9\%$ of empirical split-half DEG ceilings $r_{\text{SB}} = 0.925\text{–}0.959$), remaining null in a 4× token-budget sensitivity ablation on `tahoe` (`max_new_tokens = 2048`: crisaborole $r = +0.057$, `PF-07038124` $r = -0.023$, off-target haloperidol $r = +0.079$). `jurkat` CRISPRi failed unexpressed skin-control specificity (AUROC = 0.479, $g = 0.00$), `tisch` registered 0/16 IFN/JAK hits (0.14%–3.76% non-fallback rate across 1,464 DEGs with static-prior sign flips), and 5-seed multi-cytokine rescues failed replication (`parse` $p \ge 0.255$; `dong` $p \ge 0.089$).

**Conclusions.** `google/cellgemma-e4b` transfers reliably when cell lineage and perturbation modality match its training distribution, but fails zero-shot small-molecule screening in primary skin and exhibits silent lineage-regression, sign-collapse, and static-prior masking traps that require pre-registered controls and explicit noise ceilings to detect. We package these four gates into an offline, model-agnostic submission harness (`Vitiligo-Bench v1.0`). All predictions sit strictly below `perturbation_in_vitro` and are released for research use only.

---

## 1. Introduction

Virtual-cell foundation models promise to predict transcriptional responses to unseen drugs, cytokines, and genetic perturbations directly from baseline single-cell profiles. Google DeepMind's `google/cellgemma-e4b` (Apache-2.0) [16] pairs a Gemma 4 language-model backbone with an extended gene-native vocabulary (Stage 1, emitting ranked `+GENE` / `-GENE` residual tokens) and lightweight dataset-specific multi-layer perceptron decoders (Stage 2, `ExpressionDecoder`, trained across 13 small-molecule, CRISPR, cytokine, and clinical tumor-microenvironment cohorts) that add predicted residuals on top of a static dataset-wide `mean_delta_global` prior.

When downstream biomedical groups adopt such a model for an autoimmune disease like non-segmental vitiligo—where IFN-$\gamma$/CXCL10-driven CD8⁺ tissue-resident memory T cells ($T_{\text{RM}}$) destroy epidermal melanocytes [1–3]—the central practical question is not headline whole-transcriptome correlation on held-out cancer cell lines, but **where zero-shot transfer holds and where it silently breaks on primary human tissue**. Three evaluation hazards routinely obscure that boundary: (i) evaluating against an unknown experimental noise floor (making it unclear whether low correlation reflects assay noise or model domain shift); (ii) omitting unexpressed negative controls and static `mean_delta_global` floors (allowing lineage regression or dataset priors to masquerade as drug-specific signal); and (iii) relying on single-seed stochastic generations or small-$n$ AUROCs without reporting discrete permutation floors, effect sizes, or Stage-1 decoding artifacts.

To map `google/cellgemma-e4b`'s transfer boundary cleanly, we executed six sequential, SHA-256 pre-registered empirical benchmarks (`PREREG-CELLGEMMA` V1–V6; 515 scored runs plus a 3-run 2,048-token sensitivity ablation) spanning 8 of the 13 pretrained decoders across three independent primary human vitiligo cohorts (`GSE272551`, `GSE203262`, `GSE231794`) [4–6], accompanied by a model-free 5-cohort biological split-half noise-ceiling audit, hardened small-sample statistical checks, and an open model-agnostic submission benchmark (`Vitiligo-Bench v1.0`). Rather than cherry-picking favorable runs, every failed modality was halted under its locked stop rule, excluded from downstream drug discovery rankings, and preserved verbatim in a public benchmark dataset (`vitiligo-initiative/vitiligo-cellgemma-benchmark`, archived on Zenodo [17]).

---

## 2. Methods

### 2.1 Primary Human Vitiligo Cohorts and Baselines

All prompts were constructed from real primary human expression profiles normalized strictly to each decoder's native library-size target (1,543 for `tahoe`, 12,142 for `k562`, and 10,000 for `parse`, `dong`, `jurkat`, `l1000`, `emeraldbay`, `sciplex`, and `tisch`) and $\log(1 + x)$-transformed (`src/vitiligo/cellgemma/decoder.py`):

1. **Primary 3D pigmented human skin equivalents (`GSE272551`, `MEL-300-B` [4]):** 24 bulk RNA-seq profiles across two independent media plates (Low-GF and High-GF) treated for 72 h with two PDE4 inhibitors (crisaborole and `PF-07038124`, 5 µM) versus DMSO vehicle. Provides empirical DESeq2 ground truth (168–365 decoder-universe DEGs per arm) and direct cross-plate biological split-half noise ceilings.
2. **Matched lesional/non-lesional suction-blister skin (`GSE203262` [5]):** 19,550 single cells from 6 vitiligo patients, supplying primary lesional keratinocyte and lesional T-cell pseudobulk baselines plus the derivation cohort for the locked 17-gene tissue-resident memory relapse index ($S_{\text{TRM}}$, hypothesis seal `2c102804`).
3. **Human vitiligo peripheral blood mononuclear cells (`GSE231794` [6]):** 135,256 QC single PBMCs across 5 progressive non-segmental vitiligo donors (PV1–PV5) and 3 healthy controls (HC1–HC3), partitioned into pooled PBMC, CD8⁺ T-cell, six mutually exclusive immune lineages (CD8⁺, CD4⁺, Treg, NK, Monocyte-DC, B cell), and 8 individual biological donor baselines.

### 2.2 Exact Two-Stage Inference Contract and Caching

Every run used the verbatim `google/cellgemma-e4b` instruction preamble, Gemma 4 turn wrapper (`<bos><|turn>user` ... `<turn|>` / `<|turn>model` with newline delimiters, tokenized with `add_special_tokens=False`), ranked top-1,000 expressed genes for `Source:` and `Mean Global prediction:`, canonicalized desalted SMILES (RDKit) for small molecules, and official `kg_sentences.json` strings for cytokines and CRISPR knockdowns. Primary audit inference ran deterministically in `bfloat16` ($T = 0.7$, `max_new_tokens = 512`, fixed seeds $\{42, 101, 202, 303, 404\}$ for multi-seed tracks, seed 42 for single-seed atlas tracks) with SHA-256 request caching (`src/vitiligo/cellgemma/engine.py`). To evaluate Stage-1 truncation sensitivity directly, a dedicated 3-run `tahoe` ablation (`scripts/cellgemma/run_truncation_sensitivity.py`) expanded the generation budget 4× (`max_new_tokens = 2048`, unpadded `batch_size = 1`, seed 42) under identical `GSE272551` prompts.

When Stage 1 reached its generation cap (`is_truncated = True`), `build_decoder_features` applied a floor of `eff_up = max(len(up), 550)` and `eff_dn = max(len(down), 550)` rather than passing raw truncated list counts into the 12-D Stage-2 `ExpressionDecoder` MLP; raw un-floored decoding (`is_truncated = False`) was additionally audited in the 2,048-token sensitivity check. Stage-1 sign-pattern collapse (`pure_plus`, `pure_minus`, `midway_plus_tail`, `midway_minus_tail`) was audited deterministically across all runs using `classify_sign_collapse`.

### 2.3 Six Pre-Registered Evaluation Stages and Hardened Statistics

Evaluation criteria were locked prior to execution across six sequential stages:
- **Stage V1 (Gate 1 — `tahoe` small molecules):** Official Panobinostat A549 sanity check (0.5 µM, $\ge 20$ residual genes + canonical HDACi markers); Track 1A `GSE272551` ground truth (crisaborole, `PF-07038124`, off-target negative control haloperidol at 5 µM); Track 1B 6 JAK inhibitors (ruxolitinib, tofacitinib, baricitinib, upadacitinib, ritlecitinib, povorcitinib) vs. 4 KG-hub suspects (lorlatinib, fulvestrant, cobicistat, haloperidol) across three human contexts (AUROC $\ge 0.70$ bar).
- **Stage V2 (Gate 2 — `parse` cytokines & `jurkat` CRISPRi):** Track 2A 4 Th1/vitiligo cytokine drivers (`IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`) vs. 3 Th2/regulatory controls (`IL4`, `IL13`, `TGFB1`) plus clinically failed comparator `TNF` on `GSE231794` PBMCs; Track 2B 30 CRISPR knockdowns (8 positive immune targets, 6 unexpressed skin-only negatives, 4 expressed T-cell negatives, 12 exploratory targets) on PV CD8⁺ T cells.
- **Stage V3 (Axis 3A/3B Screen — `parse`):** Expanded 16-cytokine escape screen + exploratory single-seed combinatorial rescues.
- **Stage V4 (Multi-Seed Robustness — `parse`):** 5 seeds × 8 combinatorial arms testing whether single-seed rescues (`IL1RN`, `IL22`, `IL4`) replicate over `IFNG+IL15` ($\Delta \le -0.15$, Welch $p < 0.05$) with an `IL7` prompt-dilution specificity control.
- **Stage V5 (Multi-Decoder Audit — `l1000`, `emeraldbay`, `sciplex`, `dong`, `tisch`):** Track 3A completing all four small-molecule decoders on `GSE272551`; Track 3B replicating PBMC calibration and 5-seed combinatorial stability on `dong`; Track 3C testing 4 clinical treatments (Anti-PD-1, Anti-PD-1 + Anti-CTLA-4, Chemotherapy, Cisplatin) under `tisch` on peripheral CD8⁺ T cells.
- **Stage V6 (Dual-Decoder 6-Lineage & 8-Donor Immunome Atlas — `parse` & `dong`):** 168 lineage × cytokine × disease-state runs (84 matched decoder pairs) + 128 individual-donor runs (PV1–PV5 vs. HC1–HC3).

To eliminate small-sample over-interpretation, [`src/vitiligo/cellgemma/hardened_stats.py`](../src/vitiligo/cellgemma/hardened_stats.py) ([`docs/cellgemma-hardened-stats.json`](cellgemma-hardened-stats.json)) computes: (i) **exhaustive exact permutation $p$-values** over all $\binom{n_1+n_2}{n_1}$ partitions alongside the **discrete minimum achievable one-sided floor** $p_{\min} = 1/\binom{n_1+n_2}{n_1}$; (ii) small-sample bias-corrected **Hedges' $g$**, rank-biserial correlation $r_{\text{rb}} = 2\,\text{AUROC} - 1$, and non-overlapping range gap; (iii) **10,000-resample stratified bootstrap 95% CIs** on AUROC, mean differences, and multi-seed SD ratios (paired with median-centered Brown-Forsythe variance tests); and (iv) **exact Fisher-$z$ 95% CIs** on every Pearson correlation. Biological split-half noise ceilings ($r_{\text{tot}}$ and Spearman-Brown $r_{\text{SB}} = 2 r_{\text{tot}} / (1 + r_{\text{tot}})$) were computed strictly from raw GEO expression matrices ([`docs/cellgemma-noise-ceiling-audit.json`](cellgemma-noise-ceiling-audit.json)).

---

## 3. Results

### 3.1 Eight-Decoder Transfer-Boundary Map

Across all 8 benchmarked pretrained decoders (515 primary scored runs plus the 3-run 2,048-token `tahoe` ablation), zero-shot transfer divided cleanly along **cell-lineage and perturbation-modality alignment** (Table 1; Figure 1A). The inference pipeline first passed its official in-distribution `tahoe` Panobinostat A549 sanity check (249 up / 256 down, recovering 7/8 canonical HDACi markers: `+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`), confirming prompt and Stage-2 decoding fidelity. Yet only the two in-distribution human PBMC cytokine decoders (`parse` and `dong`) passed pre-registered vitiligo gates, while all four cancer-line small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex`), immortalized T-cell CRISPRi (`jurkat`), and tumor-microenvironment clinical decoding (`tisch`) failed.

**Table 1.** Pre-registered transfer-boundary verdicts across 8 pretrained `google/cellgemma-e4b` decoders (515 primary deterministic `bfloat16` runs plus 3-run 2,048-token `tahoe` sensitivity check).

| Decoder | Training Modality | Primary Vitiligo Target | Verdict | Headline Hardened Result |
|---|---|---|---|---|
| **`parse`** | Human PBMC cytokines (Parse 10M) | `GSE231794` PBMCs (6 lineages, 8 donors) | **PASS** | AUROC 1.000, $g = +5.49$ (floor 1/35); pooled w/ `dong` $p = 3.33 \times 10^{-4}$; expanded 10v6 $p = 1.25 \times 10^{-4}$ |
| **`dong`** | Combinatorial PBMC cytokines | `GSE231794` PBMCs (6 lineages, 8 donors) | **PASS** | AUROC 1.000, $g = +7.00$ (floor 1/35); triple-storm SD 2.70× lower than `parse` (95% CI [1.16, 7.41]) |
| **`tahoe`** | Cancer scRNA small molecules [7] | `GSE272551` 3D skin + `GSE203262`, `GSE231794` | **FAIL** | Crisaborole $r = +0.051$ (5.3% of $r_{\text{SB}} = 0.959$; $+0.057$ at 2,048 tok); `PF-07038124` $r = -0.096$; JAKi AUROC 0.375–0.500 |
| **`l1000`** | Bulk cancer small molecules [8] | `GSE272551` 3D pigmented skin | **FAIL** | Crisaborole $r = +0.027$ (2.8% of ceiling); off-target Haloperidol $r = +0.037$ |
| **`emeraldbay`** | Cancer scRNA small molecules | `GSE272551` 3D pigmented skin | **FAIL** | Crisaborole $r = +0.081$ (8.4% of ceiling, $p = 0.20$); `PF-07038124` $r = -0.011$ |
| **`sciplex`*** | Cancer scRNA small molecules [9] | `GSE272551` 3D pigmented skin | **FAIL*** | Crisaborole $r = +0.085$ ($p = 0.18$); Haloperidol $r = +0.095$ *(unadjusted 1-index offset)* |
| **`jurkat`** | Immortalized T-cell CRISPRi [10] | `GSE231794` PV CD8⁺ T cells (30 KDs) | **FAIL** | AUROC 0.479 (95% CI [0.167, 0.792], $g = 0.00$) vs. unexpressed skin controls (`KRT14`/`MITF`/`EDNRB`) |
| **`tisch`** | Clinical TME cohorts (`TISCH2` [11]) | `GSE231794` peripheral CD8⁺ (4 arms) | **FAIL** | 0/16 IFN/JAK hits; 0.14%–3.76% non-fallback across 1,464 DEGs; static prior flips residual sign |

*Note: \*`sciplex` carries an unadjusted 1-index gene-index offset noted during community peer review (Section 4); excluding `sciplex` still leaves 0/3 un-caveated cancer-line small-molecule decoders passing.*

![Figure 1. Eight-Decoder Transfer-Boundary Map and Small-Molecule Noise-Ceiling Deficit](figures/cellgemma/fig1_cellgemma_transfer_map.svg)

**Figure 1.** Master transfer-boundary map of `google/cellgemma-e4b` across 8 pretrained decoders. **A.** Pre-registered pass/fail verdicts showing strict separation between in-distribution human PBMC cytokine decoders (`parse`, `dong`) and out-of-distribution small-molecule, CRISPRi, and clinical TME decoders. **B.** Track 3A Pearson $r$ with exact 95% Fisher-$z$ confidence intervals across all 12 decoder × drug runs on `GSE272551` 3D pigmented human skin DEGs compared against static `mean_delta_global` baselines (amber diamonds) and empirical cross-plate biological split-half ceilings ($r_{\text{SB}} = 0.959$ for Crisaborole, $0.925$ for `PF-07038124`).

### 3.2 Small-Molecule Domain Shift vs. Biological Split-Half Noise Ceilings

Across all 4 cancer-line small-molecule decoders (12/12 primary runs on `GSE272551`), zero drug × decoder pairs beat the static `mean_delta_global` baseline at $p < 0.05$ (Figure 1B; Table 2). Crucially, model-free biological split-half analysis across independent `GSE272551` media plates ruled out an experimental noise floor: whole-transcriptome reproducibility reached $r_{\text{tot}} = +0.454$ ($r_{\text{SB}} = 0.624$) for Crisaborole and $+0.442$ ($r_{\text{SB}} = 0.613$) for `PF-07038124`, while DESeq2 DEG ceilings reached **$r_{\text{tot}} = +0.921$ ($r_{\text{SB}} = 0.959$)** for Crisaborole and **$r_{\text{tot}} = +0.860$ ($r_{\text{SB}} = 0.925$)** for `PF-07038124` (the two PDE4 inhibitors also agreed at $r = +0.966$ across 584 union DEGs). All four decoders therefore captured between **−10.4% and +8.9%** of the empirical biological ceiling, and the off-target negative control haloperidol matched or exceeded active PDE4 inhibitors in three of four decoders.

**Table 2.** Full 12-run Track 3A small-molecule benchmark (`max_new_tokens = 512`) and 3-run 2,048-token `tahoe` sensitivity ablation on `GSE272551` primary pigmented human skin (5 µM vs. cross-plate DEG split-half ceilings $r_{\text{SB}} = 0.959$ Crisaborole, $0.925$ `PF-07038124`).

| Decoder (Tok) | Drug (5 µM) | DEGs | CG $r$ (95% Fisher-$z$ CI) | Prior $r$ | % $r_{\text{SB}}$ | Emitted | Stage-1 QC |
|---|---|---:|---|---:|---:|---:|---|
| `tahoe` (512) | Crisaborole | 254 | +0.051 [−0.073, +0.173] | +0.026 | +5.3% | 2/254 | 125+/127− (bal.) |
| `tahoe` (512) | `PF-07038124` | 364 | −0.096 [−0.197, +0.007] | −0.160 | −10.4% | 4/364 | 127+/128− (bal.) |
| `tahoe` (512) | Haloperidol† | 254 | +0.093 [−0.031, +0.213] | +0.026 | +9.7% | 6/254 | 127+/120− (bal.) |
| `l1000` (512) | Crisaborole | 168 | +0.027 [−0.125, +0.178] | +0.001 | +2.8% | 3/168 | 111+/119− |
| `l1000` (512) | `PF-07038124` | 266 | +0.034 [−0.087, +0.154] | +0.060 | +3.7% | 2/266 | 95+/119− |
| `l1000` (512) | Haloperidol† | 168 | +0.037 [−0.115, +0.187] | +0.001 | +3.9% | 5/168 | 117+/96− |
| `emeraldbay` (512) | Crisaborole | 254 | +0.081 [−0.043, +0.202] | −0.006 | +8.4% | 3/254 | 126+/128− |
| `emeraldbay` (512) | `PF-07038124` | 365 | −0.011 [−0.114, +0.091] | −0.052 | −1.2% | 5/365 | 126+/127− |
| `emeraldbay` (512) | Haloperidol† | 254 | +0.035 [−0.089, +0.157] | −0.006 | +3.6% | 5/254 | 127+/126− |
| `sciplex`* (512) | Crisaborole | 247 | +0.085 [−0.040, +0.208] | +0.064 | +8.9% | 5/247 | 39+/205− (1-idx*) |
| `sciplex`* (512) | `PF-07038124` | 353 | −0.045 [−0.149, +0.059] | −0.012 | −4.9% | 3/353 | 123+/124− (1-idx*) |
| `sciplex`* (512) | Haloperidol† | 247 | +0.095 [−0.030, +0.217] | +0.064 | +9.9% | 12/247 | 118+/120− (1-idx*) |
| **`tahoe` (2,048)** | **Crisaborole** | **254** | **+0.057 [−0.066, +0.179]** | **+0.026** | **+6.0%** | **12/254** | **500+/499− (bal.)** |
| **`tahoe` (2,048)** | **`PF-07038124`** | **364** | **−0.023 [−0.125, +0.080]** | **−0.160** | **−2.4%** | **24/364** | **788+/155− (coll.)** |
| **`tahoe` (2,048)** | **Haloperidol†** | **254** | **+0.079 [−0.045, +0.200]** | **+0.026** | **+8.2%** | **24/254** | **477+/463− (bal.)** |

*Note: \*Unadjusted 1-index gene-offset caveat in `sciplex`. †Off-target negative control evaluated against Crisaborole DEGs. Zero of 15 runs beat `mean_delta_global` at $p < 0.05$ or passed the locked Track 3A gate (bal. = balanced Stage-1 token signs; coll. = late-stage `midway_plus_tail` sign collapse).*

**`max_new_tokens = 2048` Truncation Sensitivity Check (`tahoe`).** To test directly whether Stage-1 truncation at 512 tokens (247–255 genes emitted) explains small-molecule transfer failure on `GSE272551`, we re-ran all three locked `tahoe` drugs (crisaborole, `PF-07038124`, haloperidol at 5 µM, seed 42, `bfloat16`, unpadded `batch_size = 1`) with a 4× wider budget (`max_new_tokens = 2048`; [`docs/cellgemma-truncation-sensitivity.json`](cellgemma-truncation-sensitivity.json); Table 2, bottom three rows). Total emitted genes increased 3.7–4.0× (940–999 genes) and emitted DEG overlap rose 4–6× (12/254 for Crisaborole, 24/364 for `PF-07038124`, 24/254 for Haloperidol), yet the pre-registered Track 3A verdict remained **FAIL** on every arm: balanced Crisaborole (500 up / 499 down) stayed flat at **$r = +0.057$** (95% CI $[-0.066, +0.179]$, $p = 0.363$, +6.0% of $r_{\text{SB}}$; own exact 512-token prefix slice $+0.062$), `PF-07038124` stayed negative at **$r = -0.023$** ($[-0.125, +0.080]$, $p = 0.668$, −2.4% of $r_{\text{SB}}$; own 512-token prefix $-0.072$), and the off-target negative control Haloperidol (477 up / 463 down) still outperformed both active PDE4 inhibitors at **$r = +0.079$** ($[-0.045, +0.200]$, $p = 0.210$, +8.2% of ceiling; own prefix $+0.070$). Removing the Stage-2 550 truncation floor (`is_truncated = False`) left all three runs equally null ($+0.060$, $-0.048$, $+0.067$, all $p \ge 0.286$). Notably, extending generation to 2,048 tokens also induced late-stage `midway_plus_tail` sign collapse on `PF-07038124` (788 `+GENE` vs. 155 `-GENE`), illustrating how naive residual sign accuracy (19/24 = 79.2%) can merely echo the 79.0% (324/410) positive base rate of observed `PF-07038124` DEGs while continuous correlation remains null.

In Gate 1B, `tahoe` likewise failed to separate 6 JAK inhibitors from 4 off-target KG-hub suspects on `IFN_JAK_MODULE` suppression across progressive vitiligo PBMC CD8⁺ T cells (AUROC = 0.500, 95% CI $[0.125, 0.834]$, $g = +0.04$, exact perm $p = 0.543$), lesional T cells (AUROC = 0.375, $[0.000, 0.750]$, $g = +0.21$, $p = 0.762$), and lesional keratinocytes (AUROC = 0.396, $[0.000, 0.792]$, $g = -0.03$, $p = 0.710$), where JAK inhibitors hallucinated T-cell markers (`+CD8A`, `+GZMB`, `+PRF1`) and IFN-$\gamma$ upregulation inside epithelial cells.

### 3.3 Hardened Small-Sample Statistics for In-Distribution PBMC Cytokines & Multi-Seed Variance

A legitimate criticism of small-$n$ positive controls is that AUROC = 1.000 at $p = 0.0286$ sits at the discrete permutation floor of a 4 vs. 3 comparison ($1/\binom{7}{4} = 1/35$). Hardening the PBMC cytokine benchmarks across effect sizes, pooled independent decoders, and the expanded 16-cytokine Axis 3A screen confirms that in-distribution cytokine calibration is robust rather than a small-$n$ fluke (Table 3; Figure 2A).

**Table 3.** Hardened small-sample PBMC cytokine calibration on `GSE231794` (`IFN_JAK_MODULE` 16-gene LFC).

| Calibration Test (`IFN_JAK_MODULE` LFC) | $n$ | AUROC (95% CI) | Hedges' $g$ | $\Delta$ Mean (95% CI) | Gap | Exact Perm $p$ (Floor) |
|---|---:|---|---:|---|---:|---|
| `parse` pre-reg (Th1 vs. Th2/reg) | 4 vs 3 | 1.000 [1.00, 1.00] | **+5.49** | +0.882 [+0.726, +1.039] | +0.613 | 0.0286 (1/35) |
| `parse` + failed `TNF` (Th1 vs. 4 ctrl) | 4 vs 4 | 1.000 [1.00, 1.00] | **+5.53** | +0.939 [+0.769, +1.124] | +0.613 | 0.0143 (1/70) |
| `dong` pre-reg (Th1 vs. Th2/reg) | 4 vs 3 | 1.000 [1.00, 1.00] | **+7.00** | +0.450 [+0.389, +0.514] | +0.346 | 0.0286 (1/35) |
| `dong` + failed `TNF` (Th1 vs. 4 ctrl) | 4 vs 4 | 1.000 [1.00, 1.00] | **+6.42** | +0.428 [+0.360, +0.498] | +0.302 | 0.0143 (1/70) |
| **Pooled `parse` + `dong` (within-decoder $z$)** | **8 vs 6** | **1.000** [1.00, 1.00] | **+7.44** | +1.821 $z$ [+1.617, +2.027] | +1.257 $z$ | **3.33 × 10⁻⁴** (1/3,003) |
| **Pooled `parse` + `dong` incl. `TNF`** | **8 vs 8** | **1.000** [1.00, 1.00] | **+6.96** | +1.813 $z$ [+1.587, +2.040] | +1.178 $z$ | **7.77 × 10⁻⁵** (1/12,870) |
| **Expanded `parse` Axis 3A (10 vs. 6)** | **10 vs 6** | **1.000** [1.00, 1.00] | **+3.55** | +0.786 [+0.614, +0.948] | +0.088 | **1.25 × 10⁻⁴** (1/8,008) |

*Note: Exact permutation $p$-values enumerate all $\binom{n_1+n_2}{n_1}$ label partitions; Gap denotes the minimum positive minus maximum negative score; pooled rows standardize each decoder's scores to zero mean and unit SD before combining.*

However, **multi-cytokine combinatorial rescue did not replicate** under $N = 5$ seeds (Figure 2B). Exploratory single-seed hits (`IL22` Welch $p = 0.891$, `IL4` Welch $p = 0.940$) collapsed to null and were retracted; `IL1RN` remained non-significant in both `parse` ($\Delta = -0.095$, $p = 0.331$ dual / $p = 0.255$ triple) and `dong` ($\Delta = -0.076$, $p = 0.242$; `dong` `IL4` $p = 0.238$, `IL10` $p = 0.089$) due to Stage-1 backbone bimodality across seeds (`parse` triple-storm rescue `IFNG+IL15+IL1B+IL1RN` spanned 0.519 to 1.442, SD = 0.376). Training on combinatorial cytokine data in `dong` compressed triple-storm rescue SD **2.70×** (0.139 vs. 0.376, stratified bootstrap 95% CI $[1.16\times, 7.41\times]$, though at $N = 5$ the conservative Brown-Forsythe median test remains $p = 0.148$).

![Figure 2. Hardened Small-Sample PBMC Cytokine Calibration and Multi-Seed Combinatorial Variance](figures/cellgemma/fig2_cellgemma_cytokine_hardened_stats.svg)

**Figure 2.** In-distribution PBMC cytokine calibration and multi-seed combinatorial stability on `GSE231794`. **A.** Individual cytokine `IFN_JAK_MODULE` LFC in `parse` (blue circles) and `dong` (emerald squares), illustrating wide non-overlapping separation gaps (+0.613 and +0.346) and pooled dual-decoder exact permutation $p = 3.33 \times 10^{-4}$ (1/3,003). **B.** Individual 5-seed draws and mean ± SD across six shared combinatorial arms showing `IL1RN` bimodality and `dong`'s 2.70× SD compression on triple-storm rescue.

### 3.4 Dual-Decoder 6-Lineage Immunome Atlas, Stage-1 Sign-Collapse QC & 8-Donor Blunting

Scaling in-distribution cytokine auditing across all 6 mutually exclusive PBMC lineages (Track 4A, 168 runs, 84 matched decoder pairs) confirmed strong cross-decoder reproducibility: `parse` and `dong` agreed at **$r = 0.751$** (95% Fisher-$z$ CI $[0.640, 0.832]$, $p = 1.92 \times 10^{-16}$, 95.2% active sign concordance; Figure 3A). Automated Stage-1 sign-collapse auditing (`classify_sign_collapse`) flagged **52/168 (31.0%)** Track 4A runs (18 `pure_plus`, 31 `midway_plus_tail`, 3 `midway_minus_tail`) and **35/128 (27.3%)** Track 4B donor runs (6 `pure_plus`, 28 `midway_plus_tail`, 1 `midway_minus_tail`)—87/296 (29.4%) total (Figure 3B). Restricting Track 4A to balanced pairs ($n = 47$) lifted cross-decoder concordance from $r = 0.751$ to **$r = 0.809$** (95% CI $[0.679, 0.889]$, $p = 6.14 \times 10^{-12}$), demonstrating that Stage-1 token-balance QC meaningfully reduces decoding noise even in `bfloat16` at $T = 0.7$.

Across individual biological donors (Track 4B, PV1–PV5 vs. HC1–HC3, where observed peripheral CD4⁺ proportion fell 0.67×, Welch $p = 0.0338$), `parse` showed statistically significant CD8⁺ `IL15` $\Delta S_{\text{TRM}}$ ceiling blunting in vitiligo donors (PV mean +0.020 vs. HC +0.194, $\Delta = -0.174$ [95% CI $[-0.234, -0.127]$], **Hedges' $g = -4.26$**, exact permutation **$p = 1/56 = 0.0179$**; Figure 3C). In `dong`, the same contrast moved in the same direction ($\Delta = -0.031$, $g = -0.36$, one-sided exact permutation $p = 0.357$, Welch $p = 0.51$) without reaching statistical significance—underscoring the value of dual-decoder replication before promoting donor-level differences.

![Figure 3. Dual-Decoder 6-Lineage Immunome Atlas, Stage-1 Sign-Collapse QC, and 8-Donor Blunting](figures/cellgemma/fig3_cellgemma_immunome_and_qc.svg)

**Figure 3.** Track 4A/4B dual-decoder Immunome Atlas (296 runs across 135,256 `GSE231794` PBMCs). **A.** Matched `parse` vs. `dong` `IFN_JAK_MODULE` LFC across all 84 pairs, contrasting balanced pairs ($n = 47$, $r = 0.809$) against sign-collapsed pairs ($n = 37$). **B.** Stage-1 sign-collapse mode breakdown (87/296 collapsed runs). **C.** Biological-replicate CD8⁺ `IL15` $\Delta S_{\text{TRM}}$ response across HC1–HC3 vs. PV1–PV5 (`parse` $g = -4.26$, exact permutation $p = 1/56$).

### 3.5 Two Silent Failure Mechanisms Caught Only by Pre-Registered Controls

Two additional out-of-distribution failure modes illustrate why naive scoring without negative controls or prior decomposition produces misleading conclusions (Figure 4):

1. **Lineage-regression false positives in `jurkat` CRISPRi (Gate 2B, Figure 4A):** Running `KD:JAK1` (`TRM_CYTOTOXIC_MODULE` LFC = −0.291) and `KD:STAT1` (−0.191) on progressive-vitiligo CD8⁺ T cells looked biologically coherent in isolation. Yet pre-registered unexpressed skin-only negative controls—genes with 0–40 baseline counts in CD8⁺ T cells (`KRT14` 0 counts: −0.190; `MITF` 40 counts: −0.163; `EDNRB` 2 counts: −0.114)—triggered virtually identical cytotoxic downregulation (8 positive vs. 6 skin-only negatives: **AUROC = 0.479**, 95% CI $[0.167, 0.792]$, $g = 0.00$, exact perm $p = 0.575$), whereas expressed T-cell housekeeping negatives (`ACTN4`, `TALDO1`, `GSTO1`) stayed near zero (AUROC = 0.688, $g = -0.69$, $p = 0.182$). Without unexpressed negative controls, `KD:JAK1` alone would have produced a false positive.
2. **Non-fallback sparsity and static-prior sign flips in `tisch` (Track 3C, Figure 4B):** Across 1,464 overlapping PV CD8⁺ DEGs ($|\text{obs LFC}| \ge 0.25$), per-sample (seed 42, $n = 1$) non-fallback rates—genes actually emitted by Stage 1 rather than silently filled by `mean_delta_global`—ranged from **0.14% (2/1,464, Chemotherapy) to 3.76% (55/1,464, Cisplatin)**, with 0/16 IFN/JAK hits across all four treatments. Decomposing the 38 emitted overlapping DEGs on Anti-PD-1 + Anti-CTLA-4 (2.60% non-fallback) into three distinct layers exposed a clean prior-flip mechanism: **Stage-1 emitted ± token sign concordance was 11/38 (28.9%, binomial $p = 0.0139$)**; **Stage-2 MLP `res_vec` concordance rose to 15/38 (39.5%)** because four low-baseline +1 tokens received tiny negative MLP residuals; and **total `pred - ctrl` concordance reached 16/38 (42.1%, $p = 0.418$)** versus **17/38 (44.7%) for the static `mean_shift` prior alone**. On `NKG7` (observed positive in PV CD8⁺), Stage 1 emitted `-NKG7` (−1) and Stage 2 predicted `res_vec` = −0.321, but adding `mean_shift` = +0.434 flipped total `pred - ctrl` to +0.113, masking an opposing residual behind the global prior.

![Figure 4. Failure Mechanisms Caught by Unexpressed Negative Controls and Prior Decomposition](figures/cellgemma/fig4_cellgemma_failure_mechanisms.svg)

**Figure 4.** Pre-registered control mechanisms catching silent errors. **A.** `jurkat` CRISPRi `TRM_CYTOTOXIC_MODULE` LFC showing unexpressed skin genes (`KRT14`, `MITF`, `EDNRB`) reproducing positive-control downregulation (AUROC = 0.479). **B.** `tisch` clinical checkpoint three-way sign separation on Anti-PD-1 + Anti-CTLA-4, concrete `NKG7` prior-flip waterfall, and per-sample non-fallback sparsity across all four arms (0.14%–3.76% of 1,464 DEGs).

### 3.6 `Vitiligo-Bench v1.0`: Model-Agnostic External Submission Contract and Reference Leaderboard

To make these four primary-tissue transfer gates reusable across virtual-cell architectures (`scGPT`, `Geneformer`, `STATE`, `UCE`, `GEARS`, linear baselines, or domain-adapted perturbation decoders), we package the locked `GSE272551` DESeq2 ground-truth table ([`docs/benchmark/gse272551-deg-ground-truth.json`](benchmark/gse272551-deg-ground-truth.json)), biological split-half ceilings, unexpressed negative-control panels, and pre-registered pass/fail gates into an offline, model-agnostic submission harness (`Vitiligo-Bench v1.0`; Table 4; Figure 5). External models export a single JSON prediction payload scored deterministically with [`scripts/cellgemma/evaluate_submission.py`](../scripts/cellgemma/evaluate_submission.py) (zero GPU or raw GEO download required), which stamps `submission_sha256` and `ground_truth_sha256` checksums alongside Fisher-$z$ CIs, exact permutation floors, and noise-ceiling-normalized scores benchmarked directly against zero-shift and static-prior baselines ([`docs/benchmark/vitiligo-bench-leaderboard.json`](benchmark/vitiligo-bench-leaderboard.json)).

**Table 4.** Locked pass/fail gates and reference leaderboard in `Vitiligo-Bench v1.0`.

| Task | Primary Cohort & Endpoint | Locked Pass Gate | Reference Baseline / Ceiling | `google/cellgemma-e4b` Reference Result |
|---|---|---|---|---|
| **Task 1:** 3D Skin Small Molecules | `GSE272551` PDE4i (crisaborole, `PF-07038124`, neg haloperidol, 5 µM) | Cov $\ge 50\%$, mean $r \ge 0.25$, $\ge 25\%$ $r_{\text{SB}}$, both 95% CIs $> 0$, $\Delta_{\text{halo}} \ge 0.10$ | Split-half ceiling $r_{\text{SB}} = 0.942$ (100%); static `tahoe` prior $r = -0.067$ (−7.3%) | **0/4 PASS:** best `emeraldbay` $+0.035$ (+3.6%); `l1000` $+0.031$ (+3.2%); `sciplex`* $+0.020$ (+2.0%); `tahoe` 2,048t $+0.017$ (+1.8%); `tahoe` 512t $-0.023$ (−2.5%) — all **FAIL** |
| **Task 2:** PBMC Cytokine Calibration | `GSE231794` PBMCs (`IFN_JAK_MODULE` 16-gene LFC, 4 Th1 vs. 3 Th2/reg) | AUROC $\ge 0.85$, Hedges' $g \ge 1.50$, exact perm $p < 0.05$ | Zero-shift null AUROC 0.500 ($g = 0.00$, $p = 1.0$) | **2/2 PASS:** `dong` AUROC 1.000 ($g = +7.00$, $p = 0.0286$); `parse` AUROC 1.000 ($g = +5.49$, $p = 0.0286$; 10v6 $p = 1.25 \times 10^{-4}$) |
| **Task 3:** CD8⁺ CRISPRi Specificity | `GSE231794` PV CD8⁺ T cells (`TRM_CYTOTOXIC_MODULE`, 8 pos vs. 6 skin / 10 all neg) | AUROC $\ge 0.75$ vs. skin negs ($p < 0.05$) & AUROC $\ge 0.75$ vs. all 10 negs | Zero-shift null AUROC 0.500 ($g = 0.00$, $p = 1.0$) | **0/1 PASS:** `jurkat` AUROC 0.479 vs. skin negs ($g = 0.00$, $p = 0.575$), 0.563 vs. all 10 negs — **FAIL** |
| **Task 4:** 8-Donor `IL15` Blunting | `GSE231794` PV1–PV5 vs. HC1–HC3 CD8⁺ `IL15` $\Delta S_{\text{TRM}}$ | Direction $\text{PV} < \text{HC}$, one-sided exact perm $p < 0.05$ | Biological replicates ($N = 5$ PV vs. 3 HC; floor 1/56) | **1/2 PASS:** `parse` $\Delta = -0.174$ ($g = -4.26$, $p = 0.0179$, **PASS**); `dong` $\Delta = -0.031$ ($g = -0.36$, $p = 0.357$, **FAIL**) |

*Note: All leaderboard figures derive deterministically from [`docs/benchmark/vitiligo-bench-leaderboard.json`](benchmark/vitiligo-bench-leaderboard.json); \* denotes the unadjusted `sciplex` 1-index gene-offset caveat.*

![Figure 5. Vitiligo-Bench v1.0 Noise-Ceiling-Normalized Virtual-Cell Perturbation Leaderboard](benchmark/fig_vitiligo_bench_leaderboard.svg)

**Figure 5.** `Vitiligo-Bench v1.0` reference leaderboard across primary human 3D skin (`GSE272551`) and vitiligo PBMC (`GSE231794`) transfer gates. **A.** Task 1 mean percentage of cross-plate biological split-half ceiling ($r_{\text{SB}} = 0.942$ mean) against the locked 25% PASS gate, showing all four cancer-line small-molecule decoders (including the 2,048-token `tahoe` ablation) clustered near the static `mean_shift` baseline. **B.** Task 2 in-distribution PBMC cytokine calibration (Hedges' $g$ for Th1 vs. Th2/reg against the $g \ge 1.50$ PASS gate: `dong` $+7.00$, `parse` $+5.49$, zero-shift null $0.00$). **C.** Task 3 PV CD8⁺ CRISPRi unexpressed skin-control specificity trap (`jurkat` AUROC 0.479 vs. zero-shift null 0.500 against the 0.75 PASS gate, alongside an open slot for external model submissions; Task 4 donor blunting is summarized in Table 4).

---

## 4. Discussion and Limitations

Our audit yields an operational transfer-boundary map for researchers deploying `google/cellgemma-e4b` on primary human tissues:

1. **Match lineage and perturbation modality before screening:** Zero-shot transfer held cleanly only when the pretrained Stage-2 decoder matched both human primary immune cells and cytokine perturbations (`parse`, `dong`). Retraining assay-matched Stage-2 `ExpressionDecoder` heads and `mean_delta_global` baselines on primary skin/immune chemical screens—rather than transferring cancer-line `tahoe`, `l1000`, `emeraldbay`, or `sciplex` decoders—is a prerequisite for primary-tissue small-molecule screening.
2. **Enforce four mandatory evaluation guardrails:** (a) benchmark against empirical biological split-half noise ceilings [12, 13] so assay noise is separated from domain shift; (b) include unexpressed-gene and off-target negative controls alongside static `mean_delta_global` baselines; (c) audit Stage-1 token balance (`classify_sign_collapse`) and multi-seed dispersion ($N \ge 5$) on combinatorial prompts; and (d) report Stage-1 emitted sign, Stage-2 `res_vec`, total `pred - ctrl`, and per-sample non-fallback fraction separately so dataset priors never mask opposing model residuals, grounding translational interpretation in clinical vitiligo trial evidence [14, 15].

**Explicit Methodological Limitations.** Four concrete limitations bound interpretation of this audit and are reported transparently:
1. **Stage-1 `max_new_tokens = 512` cap (directly tested at 2,048 tokens):** All 12/12 primary Track 3A small-molecule runs (and most Track 4A/4B cytokine runs) hit `max_new_tokens = 512` (`is_truncated = True`, 256 signed genes emitted, applying an `eff_up`/`eff_dn` floor of 550). Our 4×-budget (`max_new_tokens = 2048`, `batch_size = 1`) sensitivity check on `tahoe` ([`docs/cellgemma-truncation-sensitivity.json`](cellgemma-truncation-sensitivity.json)) directly ruled out token truncation as the driver of small-molecule failure: emitting 940–999 genes (4–6× higher DEG overlap) left Crisaborole at $r = +0.057$ (+6.0% of ceiling), `PF-07038124` at $r = -0.023$ (with late-stage `midway_plus_tail` collapse), and off-target Haloperidol ahead of both active drugs at $r = +0.079$. Nevertheless, all three `tahoe` runs still reached truncation at 2,048 tokens, leaving behavior at 4,096 tokens untested.
2. **Unadjusted `sciplex` 1-index gene offset:** During community peer review (`google-gemma/cookbook#472`), an independent auditor noted a known 1-index gene shift in the `sciplex` decoder from training. Because our Track 3A `sciplex` run loaded `decoders/sciplex/mean_delta_global.json` directly by gene symbol without offset adjustment, the `sciplex` row is explicitly flagged as caveated (`FAIL*`); its exclusion leaves 0/3 un-caveated small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`) passing.
3. **Single-sample Track 3C ($n = 1$) and $N = 5$ multi-seed power:** Track 3C `tisch` runs used seed 42 ($n = 1$), and multi-seed variance comparisons ($N = 5$) have wide bootstrap SD-ratio intervals and limited Brown-Forsythe power ($p = 0.148$).
4. **Causal-ladder ceiling:** Every CellGemma output—even from validated `parse`/`dong` decoders—remains an *in silico* computational hypothesis strictly below `perturbation_in_vitro` and requires experimental validation before therapeutic claims.

---

## 5. Data and Code Availability

- **Source Code, Pre-Registration Seals & `Vitiligo-Bench v1.0` (Apache-2.0):** [github.com/recepsirin/vitiligo-initiative](https://github.com/recepsirin/vitiligo-initiative) (`src/vitiligo/cellgemma/`, `scripts/cellgemma/build_cellgemma_hardened_stats.py`, `scripts/cellgemma/run_truncation_sensitivity.py`, `scripts/cellgemma/evaluate_submission.py`, `docs/benchmark/vitiligo-bench-leaderboard.json`, `docs/cellgemma-hardened-stats.json`, `docs/cellgemma-truncation-sensitivity.json`, `docs/cellgemma-noise-ceiling-audit.json`).
- **Unified Hugging Face Benchmark Dataset (Apache-2.0, 18 configs, 515 scored runs, 11 archived raw JSON payloads):** [vitiligo-initiative/vitiligo-cellgemma-benchmark](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark), archiving `raw/cellgemma_hardened_stats.json`, `raw/cellgemma_truncation_sensitivity.json`, `raw/vitiligo_bench_leaderboard.json`, and `raw/gse272551_deg_ground_truth.json` alongside all V1–V6 audit JSONs and biological noise ceilings.
- **Zenodo Archival Reproducibility Snapshot (`v1.7.0`, Apache-2.0, 374 checksummed files):** [doi:10.5281/zenodo.25637393](https://doi.org/10.5281/zenodo.25637393) (Concept DOI: [doi:10.5281/zenodo.25288392](https://doi.org/10.5281/zenodo.25288392)).
- **Interactive Explorer:** [vitiligo-initiative/vitiligo-discovery-suite](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite).
- **Evaluated Upstream Model:** [google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b) (Apache-2.0).

---

## 6. Declarations

- **Author Contributions:** Recep Sirin designed and pre-registered all six benchmark stages, implemented the deterministic inference, sign-collapse QC, noise-ceiling, `Vitiligo-Bench v1.0`, and hardened statistics pipelines, generated all figures, and wrote the manuscript.
- **Funding:** This work received no external funding and was conducted independently on a non-commercial, open-science basis.
- **Competing Interests:** The author declares no competing financial or non-financial interests.
- **Ethics Approval & Data Governance:** This study re-analyzed exclusively publicly available, de-identified human transcriptomic cohorts deposited in NCBI GEO (`GSE272551`, `GSE203262`, `GSE231794`, `GSE129921`, `GSE234070`). No new human participants were enrolled, no protected health information was accessed, and institutional review board approval was not required.
- **Research-Only Disclaimer:** All benchmark outputs and pathway rankings are computational research artifacts strictly below `perturbation_in_vitro` and do not constitute clinical advice or experimental efficacy proof.

---

## 7. References

1. Frisoli ML, Essien K, Harris JE. Vitiligo: mechanisms of pathogenesis and treatment. *Annu Rev Immunol*. 2020;38:621–648. doi:10.1146/annurev-immunol-100919-023531. PMID:32017656.
2. Rashighi M, Agarwal P, Richmond JM, et al. CXCL10 is critical for the progression and maintenance of depigmentation in a mouse model of vitiligo (`GSE53146`). *Sci Transl Med*. 2014;6(223):223ra23. doi:10.1126/scitranslmed.3007811. PMID:24523323.
3. Richmond JM, Strassner JP, Zapata L Jr, et al. Antibody blockade of IL-15 signaling has the potential to durably reverse vitiligo. *Sci Transl Med*. 2018;10(450):eaam7710. doi:10.1126/scitranslmed.aam7710. PMID:30021889.
4. Goldstein NB, Berk ZBK, Tomb LC, et al. Phosphodiesterase-4 inhibitors increase pigment cell proliferation and melanization in cultured melanocytes and within a 3-dimensional skin equivalent model (`GSE272551`). *J Invest Dermatol*. 2025;145(4):883–896. doi:10.1016/j.jid.2024.08.005. PMID:39182565.
5. Shiu J, Zhang L, Lentsch G, et al. Multimodal analyses of vitiligo skin identify tissue characteristics of stable disease (`GSE203262`). *JCI Insight*. 2022;7(13):e154585. doi:10.1172/jci.insight.154585. PMID:35653192.
6. Yang P, Luan M, Li W, et al. Single-cell transcriptomics reveals peripheral immune responses in non-segmental vitiligo (`GSE231794`). *Front Immunol*. 2023;14:1221260. doi:10.3389/fimmu.2023.1221260. PMID:38077333.
7. Zhang J, Ubas AA, de Borja R, et al. Tahoe-100M: a giga-scale single-cell perturbation atlas for context-dependent gene function and cellular modeling. *bioRxiv*. 2025. doi:10.1101/2025.02.20.639398.
8. Subramanian A, Narayan R, Corsello SM, et al. A next generation connectivity map: L1000 platform and the first 1,000,000 profiles. *Cell*. 2017;171(6):1437–1452.e17. doi:10.1016/j.cell.2017.10.049.
9. Srivatsan SR, McFaline-Figueroa JL, Ramani V, et al. Massively multiplex chemical transcriptomics at single-cell resolution (SciPlex 3). *Science*. 2020;367(6473):45–51. doi:10.1126/science.aax6234.
10. Replogle JM, Saunders RA, Pogson AN, et al. Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq. *Cell*. 2022;185(14):2559–2575.e28. doi:10.1016/j.cell.2022.05.013.
11. Han Y, Wang Y, Dong X, et al. TISCH2: expanded datasets and new tools for single-cell transcriptome analyses of the tumor microenvironment. *Nucleic Acids Res*. 2023;51(D1):D1425–D1431. doi:10.1093/nar/gkac959.
12. Tang Q, Fakih HH, Zain Ul Abideen M, et al. Rational design of a JAK1-selective siRNA inhibitor for the modulation of autoimmunity in the skin (`GSE234070`). *Nat Commun*. 2023;14(1):7099. doi:10.1038/s41467-023-42714-4. PMID:37925520.
13. Brunner PM, David E, Del Duca E, et al. Transcriptomic profiling of vitiligo patients shows polar immune dysregulation in involved and uninvolved skin (`GSE298871`). *J Allergy Clin Immunol*. 2025;156(4):993–1007. doi:10.1016/j.jaci.2025.06.002. PMID:40513622.
14. Rosmarin D, Passeron T, Pandya AG, et al. Two phase 3, randomized, controlled trials of ruxolitinib cream for vitiligo (TRuE-V1/V2). *N Engl J Med*. 2022;387(16):1445–1455. doi:10.1056/NEJMoa2118828. PMID:36260792.
15. Passeron T, Lebwohl M, Lynde C, et al. Vitiligo biomarker CXCL10 correlates with clinical response to ruxolitinib cream in the phase 2 randomized TRuE-V mechanism-of-action study (NCT04896385). *J Invest Dermatol*. 2026. doi:10.1016/j.jid.2026.09.857. PMID:42869214.
16. Google DeepMind. `google/cellgemma-e4b`: Gemma 4 two-stage single-cell perturbation prediction model (Apache-2.0). *Hugging Face*. 2026. [https://huggingface.co/google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b).
17. Sirin R. Vitiligo Initiative v1.7.0: open evidence engine, knowledge graph, pre-registered validations, Vitiligo-Bench, and wet-lab validation package (Apache-2.0). *Zenodo*. 2026. [doi:10.5281/zenodo.25637393](https://doi.org/10.5281/zenodo.25637393).
