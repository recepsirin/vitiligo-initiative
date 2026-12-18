# Pre-Registration: Multimodal Vitiligo Literature, Single-Cell, Cross-Modal Text-to-Cell, and Scientific-Figure Audit of Google DeepMind's `EmbeddingGemma for Biomedicine`

- **Protocol ID:** `PREREG-EMBEDDINGGEMMA-BIOMED-VITILIGO-2026-V1`
- **Seal Number:** 28
- **Status:** Cryptographically sealed **prior to requesting gated access to or downloading `google/embeddinggemma-biomed` weights** (and prior to running any `google/embeddinggemma-2` or `google/embeddinggemma-biomed` forward pass on any vitiligo document, cell, or figure).
- **Models Audited:**
  - `google/embeddinggemma-biomed` (`270M` active text / `440M` active text+vision, `768-D`, `8,192`-token context, MRL `768/512/256-D`; **Health AI Developer Foundations [HAI-DEF] Terms of Use**, `gated: auto`, released `2026-12-17`).
  - `google/embeddinggemma-2` (`270M` active text / `440M` active text+vision, `768-D`, `8,192`-token context, MRL `768/512/256-D`; **Apache-2.0**, base model control isolating biomedical post-training lift).
  - `BAAI/bge-small-en-v1.5` (`33M` ONNX, `384-D`, `512`-token context; **Apache-2.0**, current Vitiligo Initiative Evidence Engine baseline).
  - Non-foundation baseline for Arm 2: `log1p(CP10K)` + `50`-PC PCA L2-regularized logistic regression (enforcing our roadmap rule that *"bigger models must earn their place"*).
- **License & Governance Boundary:** `google/embeddinggemma-biomed` is governed by the **HAI-DEF Terms of Use** (not Apache-2.0). All `docs/embeddinggemma/` benchmark outputs carry explicit HAI-DEF attribution and are kept segregated from the core Apache-2.0 Zenodo archival snapshot (`scripts/release/build_zenodo_snapshot.py`). Only Apache-2.0 `google/embeddinggemma-2` is eligible for core Evidence Engine integration if it decisively beats `BAAI/bge-small-en-v1.5` without prohibitive latency regression. All outputs are strictly computational research benchmarks and never medical advice.

---

## 1. Scientific Motivation & Core Questions

On December 17, 2026, Google DeepMind released `google/embeddinggemma-biomed`, claiming a **single unified 768-dimensional embedding space** spanning biomedical literature, dermatology/scientific figures, clinical notes, and **serialized single-cell RNA-seq profiles** (`canonical_genes.tsv`, up to 2,048 genes per cell). Crucially, Google's launch evaluation tested single-cell representations exclusively via **supervised linear probes** (`SC -> Linear Probe`) and tested retrieval exclusively within text or image-text pairs—leaving four critical translational questions untested on real human autoimmune skin disease:

1. **Literature & Mechanistic Fact-Checking (`Arm 1`):** Does `embeddinggemma-biomed` (and Apache-2.0 `embeddinggemma-2`) genuinely beat our lightweight `33M` `BAAI/bge-small-en-v1.5` on `14,509` real vitiligo documents (`Exact-ID`, `Conceptual Clinical`, `Mouse-Decoy`, and `69` expert-curated mechanistic claim-to-PMID/GEO evidence pairs using Google's `FactChecking` prefix), and does `256-D` Matryoshka truncation preserve ≥95% of `768-D` ranking?
2. **Vitiligo Single-Cell Lineages, Biopsy-Depth Transfer, & Blood Null (`Arm 2`):** Under Google's exact `canonical_genes.tsv` + 16-bin histogram serialization, does frozen `embeddinggemma-biomed` beat `embeddinggemma-2` and a simple `log1p + 50-PC PCA` baseline on donor-grouped human vitiligo skin lineage classification (`GSE298871`), zero-shot cross-cohort disease transfer between whole-skin punches (`GSE298871`) and suction blisters (`GSE203262`), and mouse OOD multi-organ $T_{\text{RM}}$ classification (`GSE171161`)—while honestly respecting our proven biological null in unstimulated vitiligo peripheral blood PBMCs (`GSE231794`)?
3. **World-First Zero-Shot Cross-Modal `Text -> Single-Cell` Alignment & Modality-Gap Audit (`Arm 3`):** Because clinical text and serialized single cells share the *same* 768-D space, can plain-English biological text descriptions (both **gene-free prose** and **marker-anchored prose**) retrieve the exact right human vitiligo skin cell lineages (`Endothelial`, `T_Cell`, `Melanocyte`, `Myeloid`, `Keratinocyte`, `Fibroblast`) and disambiguate **`S1PR1+` dermal vascular endothelium vs. `S1PR1+` T cells** zero-shot—or does a geometric **text-vs-scRNA modality gap** block raw cosine alignment (and can simple centroid mean-centering rescue it)?
4. **Multimodal Scientific Figure Retrieval (`Arm 4`, `440M` Text+Vision):** Across all `18` publication-grade vitiligo manuscript vector figures rasterized to PNG (`12` Methods + `3` Forecasting + `3` Kinome), does `embeddinggemma-biomed` beat `embeddinggemma-2` on zero-shot Image-to-Caption (`I2T`) and Caption-to-Image (`T2I`) retrieval?

---

## 2. Exact Frozen Specifications & Protocols

### 2.1 Precision, Pooling, and Prompt Formatting (Exact Official Spec)
- **Precision:** `torch.bfloat16` on Apple Silicon MPS / `torch.float32` on CPU (strictly **no `float16`**, per Section 4 of the model card). All stored/sliced vectors L2-normalized in `float32`.
- **Text-only mode (Arms 1–3):** Load with `vision_config=None, audio_config=None` (`270M` active).
- **Text+Vision mode (Arm 4):** Load with `audio_config=None` (`440M` active), default image tokenization.
- **Exact task prefixes (`embeddinggemma-biomed` and `embeddinggemma-2`):**
  - Literature/exact-ID search query: `task: search result | query: {query}`
  - Fact-checking claim query: `task: fact checking | query: {claim}`
  - Indexed document: `title: {title} | text: {content}` (using `title: none` if empty; truncated to model context window, max `2,048` tokens for abstracts/docs to bound runtime deterministically while cleanly exceeding `bge-small-en-v1.5`'s `512`-token cap).
  - Single-cell profile: **NO task prefix** (omitted per Section 5).
  - Scientific figure PNG: raw image input, no text prefix; caption encoded with `task: search result | query: {caption}` for `T2I` and `title: none | text: {caption}` for `I2T` (and evaluated symmetrically for both directions).

### 2.2 Exact Single-Cell Serialization (Google Section 5 Spec)
For every sampled single cell with raw UMI/transcript counts:
1. Restrict genes strictly to the `18,080` human protein-coding HGNC symbols in `google/embeddinggemma-biomed/canonical_genes.tsv` (for mouse OOD `GSE171161`, uppercase mouse MGI symbols `gene.upper()` for exact 1-to-1 symbol matches per Section 5).
2. Compute `norm10k` (`count * 10000 / total_canonical_counts`) followed by `log1p(x)`.
3. Build the 16-bin fixed-width histogram header (`bin = 0.5`, bin floor `min(7.5, floor(val / 0.5) * 0.5)`, emitting non-zero bins in ascending order as `{edge:.1f}:{count}`).
4. Select up to the top `2,048` expressed genes (`val > 0`), round `val` to `2` decimal places (`f"{val:.2f}"`), group ties in descending expression order (deterministic alphabetical tie-breaking within identical rounded tiers), and format exactly as:
   `Expressed genes: {N}. Expression histogram (log1p, bin=0.5): {hist}. Genes: {val1:.2f}: {G1}, {G2}; {val2:.2f}: {G3}`
5. Encode with `max_length = 6400`, zero task prefix, mean pooling over non-padding tokens, linear projection (`512 -> 768`), and `float32` L2 normalization.

### 2.3 Locked Cohort Sampling (Deterministic Seed `20261217`)
- **Arm 1 (`data/vitiligo.db`):** All `14,509` documents currently indexed in `embeddings` (identical document ID pool as `BAAI/bge-small-en-v1.5` so all dense and hybrid RRF metrics are strictly paired on the exact same `14,509` documents!).
  - Exact-ID suite: all `20` `EXACT_IDENTIFIER_QUERIES` from `scripts/review/benchmark_hybrid_retrieval.py`.
  - Conceptual clinical suite: all `20` queries from `docs/eval-queries.json` + mouse-decoy ID `42100987`.
  - Fact-checking suite: (a) `6` mechanism-level multi-relevant queries (`title + ". " + biological_state + " " + mechanistic_claim`) scored against each mechanism's resolved `evidence[].ref` document IDs in `data/vitiligo.db` (`69` total mechanism-evidence pairs), AND (b) all unique resolved `evidence[].shows` individual claim statements targeting a single exact `pubmed:`/`geo:` document ID in `data/vitiligo.db`.
- **Arm 2 (4 Single-Cell Cohorts, fixed seed `20261217`):**
  - `GSE298871` (Human whole-skin, `17` biopsies: `6` LS, `5` NL, `6` HC; same QC & lineage classifier as Seal #14 / #26): stratified up to `300` cells per lineage across all `6` lineages (`Endothelial`, `T_Cell`, `Melanocyte`, `Myeloid`, `Keratinocyte`, `Fibroblast`; balanced across donors, max `1,800` cells).
  - `GSE203262` (Human suction blisters, `6` paired patients LS vs. NL; same QC as Seal #26): `200` cells per patient (`100` LS + `100` NL = `1,200` cells).
  - `GSE231794` (Human unstimulated PBMCs, `8` donors: `5` PV vs. `3` HC; biological negative control): `100` QC cells per donor (`800` cells).
  - `GSE171161` (Mouse OOD MAV `Pmel` `CD8+` across `4` organs: `Skin`, `LN`, `Spleen`, `Liver`): `200` QC cells per organ (`800` cells).
  - Linear probe protocol: L2-regularized multinomial/binary logistic regression (`C = 1.0`, `max_iter = 1000`, `class_weight="balanced"`) with **strict donor-grouped cross-validation** (`StratifiedGroupKFold` / Leave-One-Patient-Out where patient IDs exist; `5`-fold stratified CV on `GSE171161` where cells are pooled per organ). `PCA-50` baseline fits `StandardScaler` + `PCA(n_components=50)` strictly inside each training fold (zero leakage).
- **Arm 3 (Locked Cross-Modal Text -> Single-Cell Queries on `GSE298871`):**
  - **Set A (Gene-Free Biological Prose — 0 gene symbols):**
    - `Endothelial`: `"dermal vascular endothelial cell lining capillary blood vessels in human skin"`
    - `T_Cell`: `"human skin resident memory CD8 T lymphocyte driving autoimmune inflammation"`
    - `Melanocyte`: `"epidermal melanocyte pigment cell synthesizing melanin in human skin"`
    - `Myeloid`: `"cutaneous myeloid macrophage and dendritic antigen-presenting immune cell in skin"`
    - `Keratinocyte`: `"epidermal keratinocyte epithelial cell forming the stratified skin barrier"`
    - `Fibroblast`: `"dermal fibroblast stromal mesenchymal cell producing collagen extracellular matrix"`
  - **Set B (Marker-Anchored Biological Prose — canonical marker symbols appended):**
    - `Endothelial`: `"dermal vascular endothelial cell in human skin expressing PECAM1 CLDN5 CDH5 VWF ACKR1"`
    - `T_Cell`: `"human skin CD8 resident memory T lymphocyte expressing CD3D CD3E CD8A CD69 ITGAE CXCR6"`
    - `Melanocyte`: `"epidermal melanocyte pigment cell in human skin expressing MLANA PMEL DCT TYR MITF SOX10"`
    - `Myeloid`: `"cutaneous macrophage and dendritic myeloid cell expressing LYZ CD68 HLA-DRA AIF1 CD14"`
    - `Keratinocyte`: `"epidermal keratinocyte epithelial cell expressing KRT14 KRT5 KRT1 KRT10 DSG1"`
    - `Fibroblast`: `"dermal fibroblast stromal cell expressing COL1A1 COL1A2 DCN LUM PDGFRA"`
  - **Set C (`S1PR1` Anatomical Disambiguation — evaluated on all `S1PR1+` cells in `GSE298871` sample):**
    - Vascular prompt: `"dermal vascular endothelial blood vessel cell expressing S1PR1"`
    - T-cell prompt: `"circulating T lymphocyte expressing S1PR1"`
    - Evaluated under BOTH `SearchQuery` prefix and bare (no-prefix), AND both **raw cosine** and **modality-centered cosine** (`z_text = norm(e_text - mean(E_text))`, `z_cell = norm(e_cell - mean(E_cell))`) to diagnose any geometric cone / modality gap.
- **Arm 4 (18 Scientific Figures):** All `18` committed SVGs (`12` in `docs/figures/methods/`, `3` in `docs/figures/forecasting/`, `3` in `docs/kinome/figures/`), rasterized deterministically at `150` DPI PNG, matched against their `18` verbatim figure captions extracted from the three manuscript markdown drafts.

---

## 3. Pre-Registered Quantitative Pass/Fail Gates

| Gate | Arm | Metric & Locked Pass Threshold | Failure / Diagnostic Verdict |
|---|---|---|---|
| **EG1a** | Literature Retrieval (`14,509` docs) | `embeddinggemma-biomed` (768-D dense) beats `bge-small-en-v1.5` on 20-query Exact-ID `MRR@10` by `>= +0.05` AND maintains `>= 90%` human/clinical share on 20 conceptual queries with `0` mouse-decoy top-3 leaks | `BIOMED_DENSE_NO_EXACT_ID_LIFT` (BM25 hybrid remains mandatory) |
| **EG1b** | Mechanistic `FactChecking` (`69` pairs) | `embeddinggemma-biomed` (`FactChecking`, 768-D) beats BOTH `bge-small-en-v1.5` AND `embeddinggemma-2` on individual claim-to-evidence `MRR@10` by `>= +0.03` (and paired Wilcoxon $p < 0.05$ vs. `bge-small-en-v1.5`) | `FACTCHECK_PREFIX_NO_GAIN` |
| **EG1c** | Matryoshka `256-D` Compression | `256-D` L2-renormalized `embeddinggemma-biomed` retains `>= 95.0%` of `768-D` combined `MRR@10` (Exact-ID + FactChecking) | `MRL_256D_DEGRADATION` |
| **EG2a** | Human Skin 6-Lineage SC (`GSE298871`) | Donor-grouped CV `Macro-AUPR >= 0.85` AND exceeds `embeddinggemma-2` by `>= +0.10` Macro-AUPR (with `PCA-50` reported head-to-head) | `SC_SKIN_LINEAGE_UNDERPERFORMED` |
| **EG2b** | Cross-Cohort Skin Transfer (`GSE298871` ↔ `GSE203262`) | Bidirectional mean patient-level `LS vs NL` transfer `AUROC >= 0.75` AND beats `embeddinggemma-2` | `CROSS_COHORT_BIOPSY_SHIFT_UNSOLVED` |
| **EG2c** | PBMC Blood Negative Control (`GSE231794`) | Leave-One-Donor-Out donor-level `PV vs HC` `AUROC <= 0.65` (confirming Seal #15's biological blood null without donor-leakage artifacts) OR if `> 0.65`, requires exact permutation $p < 0.05$ (`1,000` donor permutations) | `PBMC_BIOLOGICAL_NULL_CONFIRMED` vs. `UNEXPECTED_BLOOD_SIGNAL_AUDIT` |
| **EG2d** | Mouse OOD `Pmel` `CD8+` (`GSE171161`) | 4-organ `Macro-AUPR >= 0.80` AND exceeds `embeddinggemma-2` by `>= +0.10` Macro-AUPR | `MOUSE_OOD_SC_UNDERPERFORMED` |
| **EG3a** | Zero-Shot `Text -> Single-Cell` (`GSE298871`) | Mean 6-lineage zero-shot `AUROC >= 0.75` on **Set A (gene-free prose)** under raw cosine AND exceeds `embeddinggemma-2` by `>= +0.10` AUROC | `CROSS_MODAL_TEXT_SC_GAP_EXPOSED` (evaluate Set B + centroid-centering rescue!) |
| **EG4** | Scientific Figure Retrieval (`18` SVGs) | Mean `(I2T + T2I) / 2` `Recall@1 >= 0.50` (`Recall@3 >= 0.75`, random `5.6%`) AND exceeds `embeddinggemma-2` mean MRR | `FIGURE_MULTIMODAL_WEAK` |

---

## 4. Reporting & Non-Overclaiming Commitments

1. Every passing **and failing** gate will be committed verbatim to `docs/embeddinggemma/embeddinggemma-biomed-vitiligo-result.md` and `docs/embeddinggemma/data/embeddinggemma-biomed-vitiligo-validation.json`.
2. If `embeddinggemma-biomed` exhibits a large raw text-vs-single-cell modality gap (`EG3a` fail), we will report the exact failure honestly alongside the pre-registered Set B (marker-anchored) and modality centroid-centering diagnostics rather than hiding the gap.
3. No core Apache-2.0 Evidence Engine model (`BAAI/bge-small-en-v1.5`) will be replaced by `embeddinggemma-biomed` (HAI-DEF license); any future core Apache-2.0 retrieval upgrade would consider Apache-2.0 `embeddinggemma-2` only if it clearly outperforms `bge-small-en-v1.5` on both accuracy and latency.

## Amendments

- **Amendment 1 (`2026-12-17`, pre-execution data-label fix):** Section 2.3 listed the four organs in `GSE171161` as `Skin, LN, Spleen, Liver`; the exact four organ groups present in `GSE171161_Pmel_Memory_counts.txt.gz` (`ARM_P_ORGAN_MAP` from Seal #23) are **`Skin, LN, Lung, Liver`**. Arm 2 (`EG2d`) evaluates all four exact organs without changing any locked gate or pass/fail threshold.
- **Amendment 2 (`2026-12-17`, pre-execution full-fidelity 6,400-token SC sample budget):** Hardware profiling on Apple Silicon revealed that preserving Google's full `6,400`-token / `18,080`-gene exact Section 5 serialization (`median 3,820–5,676 tokens/cell` with zero truncation shortcuts) runs at `~0.6–0.75 cells/s` in exact `float32`. Rather than truncating gene context, we lock a statistically powered, donor-balanced sample of **`2,000` full-fidelity cells** across all 4 cohorts and all 31 human donors + 4 mouse organs under fixed seed `20261217` (`GSE298871`: `120` cells/lineage × `6` = `720` across all `17` biopsies; `GSE203262`: `50` LS + `50` NL × `6` patients = `600`; `GSE231794`: `40`/donor × `8` donors = `320`; `GSE171161`: `90`/organ × `4` organs = `360`). All Arm 1 documents remain 100% exhaustive (`14,509/14,509` docs) and all Arm 4 figures remain 100% exhaustive (`18/18` SVGs). Sealed text above `## Amendments` remains untouched (`SHA-256 3659b86df307...`).


