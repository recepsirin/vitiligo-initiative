# Pre-Registered Multimodal Audit: Google DeepMind `EmbeddingGemma for Biomedicine` on Human Vitiligo (Seal #28)

- **Protocol:** `PREREG-EMBEDDINGGEMMA-BIOMED-VITILIGO-2026-V1` (Seal #28, SHA-256 `3659b86df307...`, sealed `2026-12-17T20:33:55Z`, verified `True`)
- **Generated:** `2026-12-18T08:41:15Z`
- **Overall Gates Passed:** **`6/9`** (`EG1a, EG1c, EG2b, EG2c, EG2d, EG3a` PASS; `EG1b, EG2a, EG4` FAIL/DIAGNOSTIC)
- **License & Governance Notice:** `google/embeddinggemma-biomed` is governed by Google's **Health AI Developer Foundations (HAI-DEF) Terms of Use** (`google/embeddinggemma-2` is **Apache-2.0**). All `docs/embeddinggemma/` artifacts carry explicit HAI-DEF attribution and are segregated from the core Apache-2.0 Zenodo archive.

---

## Executive Gate Summary

| Gate | Arm & Scope | Verdict | Primary Result |
|---|---|---|---|
| **EG1a** | Literature Retrieval (`14,509` docs, 20 Exact-ID + 20 Clinical + Mouse Decoy) | **`PASS`** | Exact-ID dense MRR@10 `0.3792` vs BGE `0.1750` (`+0.2042`); human share `98.0%`; mouse leaks `0` |
| **EG1b** | Mechanistic `FactChecking` (`69` curated claim->doc pairs) | **`FACTCHECK_PREFIX_NO_GAIN`** | Claim MRR@10 `0.4392` vs Base `0.3789` (`+0.0603`) & BGE `0.3910` (`+0.0482`, Wilcoxon $p = 0.264$) |
| **EG1c** | Matryoshka `768 -> 256-D` L2-Renormalized Compression | **`PASS`** | `256-D` retains **`96.9%`** of `768-D` combined MRR@10 (`0.4123` vs `0.4257`) |
| **EG2a** | Human Vitiligo Whole-Skin 6-Lineage SC (`GSE298871`, donor-grouped CV) | **`SC_SKIN_LINEAGE_UNDERPERFORMED`** | Macro-AUPR: Biomed **`0.8366`** vs Base `0.6037` (`+0.2329`) vs `PCA-50` `0.8537` |
| **EG2b** | Zero-Shot Cross-Cohort Transfer (`GSE298871` Punches ↔ `GSE203262` Blisters) | **`PASS`** | Bidir mean sample AUROC: Biomed **`0.8695`** vs Base `0.7833` vs `PCA-50` `0.6083` |
| **EG2c** | Honest Blood PBMC Negative Control (`GSE231794`, 8 donors exact LODO) | **`PBMC_BIOLOGICAL_NULL_CONFIRMED`** | Donor AUROC `0.6000` (exact 56-perm $p = 0.3929$) |
| **EG2d** | Mouse OOD Multi-Organ `Pmel` `CD8+` (`GSE171161`: Skin/LN/Lung/Liver) | **`PASS`** | Macro-AUPR: Biomed **`0.9063`** vs Base `0.5429` (`+0.3634`) vs `PCA-50` `0.8833` |
| **EG3a** | World-First Zero-Shot Cross-Modal `Text -> Single-Cell` (`GSE298871`) | **`PASS`** | Set A (gene-free) raw AUROC **`0.7607`** (centered `0.8236`) vs Base `0.5487`; Set B (markers) raw `0.8260` (centered `0.8663`); centroid L2 gap `0.558` |
| **EG4** | Multimodal Scientific Figure Retrieval (`18` SVGs, `440M` Text+Vision) | **`FIGURE_MULTIMODAL_WEAK`** *(100% ceiling tie)* | Mean `I2T/T2I` Recall@1 **`100.0%`** (`Recall@3 100.0%`, MRR `1.0000`) vs Base `Recall@1 100.0%` (MRR `1.0000`); hardest-neg margin `+0.0605` vs `+0.0779` |

![Four-panel multimodal audit of Google DeepMind EmbeddingGemma for Biomedicine on human vitiligo](figures/fig_embeddinggemma_biomed_vitiligo.svg)

*Figure 1. Four-arm pre-registered audit of `google/embeddinggemma-biomed` (HAI-DEF) vs. `google/embeddinggemma-2` (Apache-2.0), `BAAI/bge-small-en-v1.5`, and leak-free `StandardScaler + PCA-50` across 14,509 vitiligo documents, 2,000 full-fidelity 6,400-token single cells from 4 cohorts, zero-shot cross-modal `Text -> Single-Cell` retrieval, and 18 vitiligo manuscript figures.*

---

## Arm 1 — Vitiligo Literature Retrieval, `FactChecking`, & Matryoshka (`14,509` Docs)

| Model | Dim | Exact-ID Dense Hit@1 / MRR@10 | Exact-ID Hybrid MRR@10 | Conceptual Human % (Decoy Leaks) | Claim FactCheck Dense Hit@1 / MRR@10 | Claim Hybrid MRR@10 |
|---|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-small-en-v1.5` (Apache-2.0) | `384` | `10.0%` / `0.1750` | `0.7383` | `98.0%` (`0`) | `24.6%` / `0.3910` | `0.4401` |
| `google/embeddinggemma-2` (Apache-2.0) | `768` | `30.0%` / `0.3000` | `0.7500` | `95.0%` (`0`) | `29.0%` / `0.3789` | `0.4561` |
| `google/embeddinggemma-biomed` (768-D) | `768` | `35.0%` / `0.3792` | `0.7833` | `98.0%` (`0`) | `34.8%` / `0.4392` | `0.4831` |
| `google/embeddinggemma-biomed` (512-D MRL) | `512` | `35.0%` / `0.3696` | `0.7571` | `98.0%` (`0`) | `34.8%` / `0.4387` | `0.4887` |
| `google/embeddinggemma-biomed` (256-D MRL) | `256` | `30.0%` / `0.3321` | `0.7833` | `99.0%` (`0`) | `33.3%` / `0.4355` | `0.4908` |

---

## Arm 2 — Multi-Cohort Vitiligo Single-Cell Probing & Cross-Cohort Transfer

### Human Whole-Skin 6-Lineage Donor-Grouped CV (`GSE298871`)

| Representation | Macro-AUPR | Accuracy | Melanocyte AUPR | Endothelial AUPR | T_Cell AUPR | Myeloid AUPR | Keratinocyte AUPR | Fibroblast AUPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `embeddinggemma-biomed` (768-D) | **`0.8366`** | `82.4%` | `0.9711` | `0.9740` | `0.9405` | `0.6206` | `0.6928` | `0.8206` |
| `embeddinggemma-biomed` (256-D MRL) | **`0.8364`** | `82.1%` | `0.9707` | `0.9771` | `0.9383` | `0.6183` | `0.6934` | `0.8206` |
| `embeddinggemma-2` (768-D Base) | **`0.6037`** | `61.7%` | `0.6959` | `0.7159` | `0.7262` | `0.4131` | `0.3963` | `0.6749` |
| `log1p(CP10K) + PCA-50` (Zero-FM) | **`0.8537`** | `81.1%` | `0.9669` | `0.9730` | `0.9513` | `0.7149` | `0.6587` | `0.8571` |

### Cross-Cohort Biopsy Transfer (`GSE298871` ↔ `GSE203262`), Blood Null (`GSE231794`), & Mouse OOD (`GSE171161`)

| Representation | Whole-Skin -> Blister (Sample / Cell AUROC) | Blister -> Whole-Skin (Sample / Cell AUROC) | Bidir Mean Sample AUROC | PBMC Blood LODO Donor AUROC (Exact $p$) | Mouse `Pmel` 4-Organ Macro-AUPR |
|---|---:|---:|---:|---:|---:|
| `embeddinggemma-biomed` (768-D) | `0.8056` / `0.6305` | `0.9333` / `0.5932` | **`0.8695`** | `0.6000` (`p=0.3929`) | **`0.9063`** |
| `embeddinggemma-2` (768-D Base) | `0.6667` / `0.6337` | `0.9000` / `0.5878` | **`0.7833`** | `0.7333` (`p=0.1964`) | **`0.5429`** |
| `log1p(CP10K) + PCA-50` (Zero-FM) | `0.5833` / `0.5350` | `0.6333` / `0.5458` | **`0.6083`** | `0.3333` (`p=0.8036`) | **`0.8833`** |

---

## Arm 3 — World-First Zero-Shot Cross-Modal `Text -> Single-Cell` & Modality-Gap Audit

- **Geometry (`embeddinggemma-biomed`):** Within-text cosine `0.7752`, within-cell cosine `0.7248`, cross-modal text-cell cosine `0.6142`, centroid L2 gap **`0.5579`** (vs. `embeddinggemma-2` gap `0.7112`).

| Model & Query Mode | Set A Gene-Free Raw AUROC / Top-50 Prec | Set A Centered AUROC / 6-Way Acc | Set B Marker-Anchored Raw AUROC / Top-50 Prec | Set B Centered AUROC / 6-Way Acc | `S1PR1+` Endo vs T-Cell AUROC (Raw / Ctr) |
|---|---:|---:|---:|---:|---:|
| `embeddinggemma-biomed` (`SearchQuery`) | `0.7607` / `53.3%` | `0.8236` / `58.1%` | `0.8260` / `69.0%` | `0.8663` / `69.4%` | `1.0000` / `1.0000` |
| `embeddinggemma-2` (`SearchQuery`) | `0.5487` / `23.3%` | `0.6186` / `26.9%` | `0.6014` / `33.0%` | `0.6994` / `36.9%` | `0.7356` / `0.7356` |

### Per-Lineage Zero-Shot `Text -> Single-Cell` Breakdown (`embeddinggemma-biomed`, `SearchQuery`)

| Human Skin Lineage (`n = 120` each) | Set A Gene-Free Raw AUROC / Top-50 Prec | Set A Centered AUROC / Top-50 Prec | Set B Markers Raw AUROC / Top-50 Prec | Set B Centered AUROC / Top-50 Prec |
|---|---:|---:|---:|---:|
| `Endothelial` | `0.9314` / `86%` | `0.9837` / `98%` | `0.9001` / `82%` | `0.9823` / `100%` |
| `T_Cell` | `0.7633` / `54%` | `0.7566` / `64%` | `0.6250` / `38%` | `0.7844` / `72%` |
| `Melanocyte` | `0.6168` / `20%` | `0.8798` / `58%` | `0.9605` / `100%` | `0.9846` / `100%` |
| `Myeloid` | `0.6329` / `40%` | `0.7070` / `56%` | `0.6927` / `34%` | `0.6833` / `46%` |
| `Keratinocyte` | `0.6718` / `40%` | `0.6703` / `46%` | `0.8269` / `76%` | `0.8161` / `72%` |
| `Fibroblast` | `0.9477` / `80%` | `0.9444` / `80%` | `0.9507` / `84%` | `0.9471` / `84%` |

- **Prompt Prefix Ablation (`embeddinggemma-biomed`, raw cosine):** Official `SearchQuery` prefix outperforms bare (no-prefix) queries on both Set A (`0.7607` vs. `0.7333`) and Set B (`0.8260` vs. `0.7950`).
- **`S1PR1+` Anatomical Disambiguation (`Set C`):** Across all `58` `S1PR1+` dermal endothelial cells vs. `3` `S1PR1+` T cells in `GSE298871`, plain-English vascular vs. T-cell contrast achieves **`1.0000` zero-shot AUROC** on `embeddinggemma-biomed` (vs. `0.7356` on `embeddinggemma-2`).

---

## Arm 4 — Multimodal Vision (`440M` Text+Vision): `18` Vitiligo Manuscript Figures ↔ Captions

| Model (`440M` Text+Vision) | `I2T` Recall@1 / Recall@3 / MRR | `T2I` Recall@1 / Recall@3 / MRR | Mean Recall@1 / MRR | Mean Margin vs Hardest Neg |
|---|---:|---:|---:|---:|
| `google/embeddinggemma-biomed` (440M) | `100.0%` / `100.0%` / `1.0000` | `100.0%` / `100.0%` / `1.0000` | **`100.0%`** / **`1.0000`** | `+0.0605` |
| `google/embeddinggemma-2` (440M Base) | `100.0%` / `100.0%` / `1.0000` | `100.0%` / `100.0%` / `1.0000` | **`100.0%`** / **`1.0000`** | `+0.0779` |

> **Ceiling-Tie & Cone-Compression Diagnostic (`EG4`):** Both `embeddinggemma-biomed` and `embeddinggemma-2` achieve **`18/18` (`100.0%`) zero-shot Recall@1 (`MRR = 1.0000`)** in both `I2T` and `T2I` directions (random baseline `5.6%`). Because our locked pre-registered `EG4` gate requires strictly `biomed MRR > base MRR`, the `1.0000 == 1.0000` ceiling tie formally trips the non-pass label (`FIGURE_MULTIMODAL_WEAK`) rather than moving goalposts post-hoc. Inspecting cosine geometry reveals biomedical cone compression: `embeddinggemma-biomed` raises positive image-caption cosine (`0.8710` vs. `0.8304` on `I2T`) while narrowing the average margin over the hardest wrong figure (`+0.0605` vs. `+0.0779`).

---

## Hardware & Engineering Note (Apple Silicon PyTorch MPS vs. CPU AMX)

Profiling `EmbeddingGemma2Model` on Apple Silicon (`torch 2.15.0`, `transformers 5.22.1`) uncovered two practical runtime traps: (1) `torch.bfloat16` on PyTorch MPS suffers a **~17x throughput penalty** (`1.7 docs/s` vs. `29.3 docs/s` in `float32` eager for ~200-token abstracts), and (2) MPS stalls on `2,520`-patch vision inputs and `4,000-6,400`-token single-cell sequences. Executing all four full-scale arms on **8-thread CPU AMX (`torch.float32`, `attn_implementation='sdpa'`)** eliminated all stalls (`1.85 s/image` at `440M`, `~0.74 cells/s` at full `6,400`-token context) with verified `cos >= 0.99975` parity against MPS `bfloat16`, exact `float32` L2 normalization, and zero NaNs.
