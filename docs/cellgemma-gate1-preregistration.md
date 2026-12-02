# Pre-Registration: CellGemma Gate 1 Perturbation Benchmark for Vitiligo

**The Vitiligo Initiative | Computational Pharmacology — In-Silico Perturbation Gate**  
**Document ID:** `PREREG-CELLGEMMA-GATE1-2026-V1`  
**Status:** Pre-Registered (locked prior to running `google/cellgemma-e4b` inference)  
**Date:** 2026-12-02  
**Model Under Evaluation:** `google/cellgemma-e4b` (Gemma 4 E4B, Apache 2.0, two-stage residual DEG predictor + dataset-specific `ExpressionDecoder`)  
**Governing Rule:** [`docs/roadmap.md`](roadmap.md) — *"Bigger models must earn their place."*

---

## 1. Objective & Epistemic Scope

Our current drug discovery pipeline (`RGAT-4H + ComplEx` GNN + `DenseCurativeReranker`) ranks 939 drugs from knowledge-graph topology, Morgan chemical fingerprints, and static cross-cohort GEO fold-changes. Because graph topology rewards high-degree hubs, reverse target screening surfaces oncology hubs (`lorlatinib`, `Fulvestrant`, `Cobicistat`, `Haloperidol`) alongside clinical vitiligo agents.

`google/cellgemma-e4b` offers an orthogonal computational signal: given a baseline cell's ranked expression sentence and a drug's canonical SMILES + concentration (or a genetic knockdown's STRING knowledge-graph sentence), it predicts perturbation-specific residual differentially expressed genes (`+GENE` / `-GENE`) over a dataset-wide mean-shift baseline (`mean_delta_global`).

**Causal-ladder position:** Every CellGemma output sits **below `perturbation_in_vitro`** on the causal ladder ([`docs/mechanisms/README.md`](mechanisms/README.md)). It is an *in silico* triage signal only — never wet-lab evidence, never clinical efficacy.

---

## 2. Known Domain-Shift Risks Tested Directly Here

CellGemma was fine-tuned primarily on cancer cell lines (`tahoe`, `l1000`, `sciplex`, `emeraldbay`, `k562`, `hepg2`, `rpe1`) and immune/PBMC contexts (`parse`, `dong`, `jurkat`, `tisch`). Its model card explicitly notes that:

1. Generalization to primary non-cancer tissues is unvalidated.
2. `ExpressionDecoder` MLPs are assay- and normalization-specific and do not transfer across platforms without retraining.

Gate 1 therefore tests CellGemma across **three explicitly separated validation tracks** before any results are promoted to our static Hugging Face Space (`re-cep/vitiligo-curative-discovery`).

---

## 3. Pre-Registered Evaluation Tracks

### Track 1A — Real Human Skin-Model Perturbation Ground Truth (`GSE272551`)

* **Ground truth:** `GSE272551` (*MatTek MEL-300-B* 3D human epidermal skin + melanocytes treated for 72h vs. matched DMSO vehicle):
  * **Crisaborole** (298 DESeq2 DEGs in `GSE272551_Crisa_vs_DMSO_72h_CSV.csv.gz`)
  * **PF-07038124** (pan-PDE4 inhibitor, PubChem CID `148293990`, 410 DESeq2 DEGs in `GSE272551_PDE4_vs_DMSO_72h_CSV.csv.gz`)
* **Baseline cell state:** Mean of matched DMSO 72h control replicates (`MEL300B_7..9`, `MEL300B_37..39`), mapped from Ensembl IDs to uppercase HGNC protein-coding symbols, library-size normalized to the decoder's native scale, and `log1p`-transformed.
* **Decoder context:** `tahoe` (single-cell small-molecule decoder, 19,720 genes covering all vitiligo targets; evaluated at `0.5 uM` and `5.0 uM` — primary readout locked at `5.0 uM`, matching standard cell-culture PDE4i exposure).
* **Baseline comparator:** `mean_delta_global` (zero-residual dataset mean shift) + negative-control off-target drug (`haloperidol`).
* **Primary metrics (computed over the intersection of significant `GSE272551` DEGs with the decoder gene universe):**
  1. **Pearson Δ correlation** between predicted LFC and observed `GSE272551` `log2FoldChange`, compared against `mean_delta_global`.
  2. **Directional sign concordance** on genes called in Stage-1 residual tokens (`+GENE` / `-GENE`) that overlap significant `GSE272551` DEGs (two-sided binomial test vs. 50% chance).

### Track 1B — Immune / $T_{\text{RM}}$ Active vs. KG-Hub Artifact Separation (`GSE203262` & `GSE231794`)

* **Baseline vitiligo cell states (pseudobulked, protein-coding subset, library-size normalized + `log1p`):**
  1. `gse203262_lesional_tcells` — Intraepidermal lesional (`-2`) T cells (`CD3D > 0` or `CD8A > 0`) pooled across all 6 patients (`PtA`–`PtG`) in `GSE203262`.
  2. `gse203262_lesional_keratinocytes` — Lesional (`-2`) epidermal keratinocytes (`KRT14 > 0` or `KRT5 > 0`, expressing elevated `CXCL9`/`CXCL10`/`IL15`/`IL15RA`) pooled across all 6 patients in `GSE203262`.
  3. `gse231794_pv_pbmc_cd8` — Progressive non-segmental vitiligo PBMC CD8⁺/cytotoxic T cells (`CD3D > 0` and `CD8A > 0`) pooled across `PV1`–`PV5` in `GSE231794` (closest human vitiligo context to CellGemma's PBMC/immune training distribution).
* **Locked drug panel (`Concentration: 1.0 uM`, `tahoe` small-molecule decoder, largest organic fragment canonical SMILES):**
  * **Positive vitiligo / immune-active controls (10 drugs):**
    `ruxolitinib`, `baricitinib`, `tofacitinib`, `ritlecitinib`, `upadacitinib`, `povorcitinib`, `tacrolimus`, `roflumilast`, `apremilast`, `crisaborole`
  * **Negative / KG-hub suspect controls (4 drugs from `exports/reverse-target-screening.md`):**
    `lorlatinib`, `fulvestrant`, `cobicistat`, `haloperidol`
* **Locked biological readout modules (signed mean predicted LFC + residual rank score):**
  1. **IFN-γ / JAK–STAT Chemokine Axis (`IFN_JAK_MODULE`):** `CXCL9`, `CXCL10`, `CXCL11`, `STAT1`, `IRF1`, `GBP1`, `GBP2`, `ISG15`, `MX1`, `OAS1`, `B2M`, `HLA-A`, `HLA-B`, `HLA-C`, `SOCS1`, `IDO1` (desired direction: **negative / suppressed**).
  2. **Sealed $S_{\text{TRM}}$ Retention & Effector Axis (`TRM_CORE_GENES` from [`src/vitiligo/models/trm_score.py`](../src/vitiligo/models/trm_score.py)):** `CD8A`, `CD8B`, `ITGAE`, `CD69`, `CXCR6`, `IL2RB`, `IL15RA`, `GZMB`, `PRF1`, `CXCL9`, `CXCL10` minus circulating egress `CCR7`, `SELL`, `S1PR1` (desired direction: **negative $\Delta S_{\text{TRM}}$**).
  3. **Pillar 2 Melanogenesis / McSC Axis (`REGEN_MODULE`):** `MITF`, `TYR`, `TYRP1`, `DCT`, `PMEL`, `MLANA`, `KIT`, `EDNRB`, `CTNNB1` (desired direction: **positive / induced**).
  4. **Pillar 3 cAMP / PDE4 Barrier Axis (`BARRIER_MODULE`):** `PDE4B`, `PDE4A`, `PDE4D` (desired: **negative**), paired with cAMP/CREB effectors `NR4A1`, `NR4A2`, `DUSP1`, `CREB1` (desired: **positive**).
* **Primary separation metric:** Mann–Whitney U test and AUROC separating the 6 JAK inhibitors (`ruxolitinib`, `baricitinib`, `tofacitinib`, `ritlecitinib`, `upadacitinib`, `povorcitinib`) from the 4 off-target KG-hub suspects (`lorlatinib`, `fulvestrant`, `cobicistat`, `haloperidol`) on IFN-γ / $S_{\text{TRM}}$ suppression across the vitiligo immune/keratinocyte baselines.

### Track 1C — Implementation Sanity & Genetic Target Knockdown Cross-Check

* **Sanity preset:** Official `google/cellgemma` Tahoe `Panobinostat` (`0.5 uM`, `controls_sample.json` A549 cell 0) — verifies exact reproduction of canonical HDACi response (`+H1-0`/`+H3-3B`/`+CALR` or chromatin/stress shift, non-degenerate output).
* **Orthogonal CRISPR target validation (`Gene knockdown:` using `kg_sentences.json`):** Single-gene knockdown of `JAK1`, `STAT1`, `IL2RB`, and `PDE4B` on `gse203262_lesional_tcells` / `gse231794_pv_pbmc_cd8` (via `jurkat` immune CRISPR decoder) to check whether genetic ablation of our triad targets aligns directionally with small-molecule predictions.

---

## 4. Inference & Reproducibility Protocol

* **Exact prompt template:** Word-for-word `PREAMBLE` and `<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n` with `add_special_tokens=False` per `google/cellgemma-e4b/README.md`. No custom system prompt, no `<|think|>` token.
* **Sampling:** Official `do_sample=True`, `temperature=0.7` with fixed deterministic PRNG seed (`seed=42`) per prompt so every run is bit-reproducible on the same device/dtype; `max_new_tokens=2048` (recorded alongside `is_truncated` flag so Stage-2 decoder truncation correction is exact).
* **Caching:** Every prompt, raw generated token string, parsed `+GENE`/`-GENE` list, and reconstructed LFC summary is cached to `data/cache/cellgemma/` keyed by SHA-256 of `(model_id, dataset, baseline_id, perturbation_text, seed, temperature, max_new_tokens)`.

---

## 5. Pre-Registered Pass / Stop Decision Rules

| Outcome | Condition | Action |
|---|---|---|
| **PASS (Full Gate 2)** | Track 1A beats `mean_delta_global` on `GSE272551` (higher Pearson Δ and directional accuracy > 55% with $p < 0.05$) **AND** Track 1B separates JAKi actives from KG-hub suspects (AUROC ≥ 0.70 on IFN-γ / $S_{\text{TRM}}$ suppression). | Run Gate 2 offline screen on all Stage-2 reranked candidates + reverse-screen hits; publish pre-computed JSON to the static Hugging Face Space as an orthogonal triage column. |
| **PARTIAL PASS (Axis-Scoped)** | Track 1C sanity passes, and **either** Track 1A **or** Track 1B meets its threshold while the other fails (e.g., immune/PBMC Pillar 1 works while primary skin `GSE272551` fails out-of-distribution). | Publish Gate 1 benchmark transparently (marking failed tracks as out-of-distribution), and run Gate 2 **only** on the validated axis/context with explicit scope warnings in the Space UI. |
| **FAIL (Stop)** | Track 1C sanity passes (so code is verified bug-free), yet neither Track 1A beats `mean_delta_global` nor Track 1B achieves AUROC ≥ 0.70 / meaningful biological separation. | **Do not** add CellGemma scores to drug rankings. Record the negative benchmark openly in `exports/cellgemma-gate1-report.md` and `docs/`, following the `lab/simulator/` precedent. |

---

## 6. Pre-Execution Operational Amendment (2026-12-02)

Prior to running Gate 1, throughput profiling on Apple M3 Pro (`mps`, `bfloat16`) showed `117.8s` per single prompt at `max_new_tokens=1024` vs. `31.5s/prompt` amortized with `batch_size=4, max_new_tokens=512` (emitting the top ~256 highest-rank residual DEGs per prompt, with Google DeepMind's official `is_truncated` rank-count correction enabled in Stage 2). Gate 1 and Gate 2 are therefore executed with `max_new_tokens=512, batch_size=4, temperature=0.7, seed=42`; Track 1C Panobinostat sanity already passed at `1024` tokens (`+H3-3B`, `+H1-0`, `+HSP90B1`, `+HSPA5`, `-MDM2`, `-CA12`, `-SMAD3`). All evaluation metrics, drug panels, baselines, and PASS/PARTIAL PASS/FAIL thresholds remain unchanged.
