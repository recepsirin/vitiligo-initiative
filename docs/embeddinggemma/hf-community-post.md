# Community Discussion Draft for `google/embeddinggemma-biomed`

- **Live Discussion URL:** `https://huggingface.co/google/embeddinggemma-biomed/discussions/2`
- **Suggested Title:** `Pre-registered 4-arm audit on human vitiligo: zero-shot Text -> Single-Cell alignment, biopsy-depth transfer vs PCA-50, and Apple Silicon MPS profiling`
- **Status:** Posted `2026-12-18` (with 2x retina 4-panel figure inline); replied `2026-12-20` (`6b2729bf88b5ded00c546609`) to `emailfrom`'s comment confirming contrastive single-cell/text pairing and linking Apache-2.0 Seal #29 (`GSE311770` 1 mm biopsy compartment deconvolution).

---

Hi team — thanks for releasing `google/embeddinggemma-biomed` alongside the Apache-2.0 `google/embeddinggemma-2` control and documenting the exact Section 5 single-cell serialization (`canonical_genes.tsv` + 16-bin histogram).

Before unlocking the weights yesterday, we cryptographically pre-registered a 4-arm audit on a real human autoimmune skin disease (vitiligo; Seal #28, `PREREG-EMBEDDINGGEMMA-BIOMED-VITILIGO-2026-V1`, SHA-256 `3659b86df307`) comparing `embeddinggemma-biomed` head-to-head against `embeddinggemma-2`, `BAAI/bge-small-en-v1.5`, and a strictly leak-free fold-wise `StandardScaler + PCA-50` baseline. Overall, **6/9 pre-registered gates passed**, and the 3 misses/ties turned out to be just as informative as the wins.

Sharing our full numbers, two unexpected cross-modal / transfer findings, and two practical Apple Silicon runtime gotchas in case they are useful to the team and other users:

### 1. When frozen scRNA embeddings earn their place over `PCA-50`: clinical biopsy-depth transfer
Using exact Section 5 serialization (`18,080` canonical genes, full `6,400`-token window, zero gene truncation) across `2,000` donor-balanced cells from 4 cohorts:
- **Within a single human skin cohort (`GSE298871`, 6 lineages, donor-grouped 5-fold CV):** `embeddinggemma-biomed` jumped `+0.233` Macro-AUPR over base `embeddinggemma-2` (`0.8366` vs. `0.6037`), though simple fold-wise `StandardScaler + PCA-50` slightly edged it out (`0.8537`, leaving `biomed` just shy of our locked `0.85` `EG2a` gate).
- **Under clinical biopsy-depth domain shift (`EG2b` PASS — whole-skin punches `GSE298871` ↔ suction blisters `GSE203262`):** `StandardScaler + PCA-50` collapsed to **`0.6083`** bidirectional sample AUROC (`0.5833` whole-skin→blister, `0.6333` blister→whole-skin), whereas frozen `embeddinggemma-biomed` transferred zero-shot at **`0.8695` AUROC** (`0.8056` / `0.9333`, **`+0.2612` AUROC over PCA-50** and `+0.0862` over `embeddinggemma-2` `0.7833`).
- **Mouse OOD 4-organ `Pmel` `CD8+` (`GSE171161`, `EG2d` PASS):** Uppercase MGI symbol mapping gave **`0.9063` Macro-AUPR**, beating both `embeddinggemma-2` (`0.5429`, `+0.3634`) and `StandardScaler + PCA-50` (`0.8833`).
- **Honest blood PBMC negative control (`GSE231794`, 8 donors exact LODO, `EG2c` PASS):** Donor AUROC `0.6000` (exact 56-permutation $p = 0.3929$), cleanly confirming our prior biological null in unstimulated vitiligo PBMCs without donor-leakage inflation.

### 2. Zero-shot cross-modal `Text -> Single-Cell` retrieval works — and simple centroid centering unlocks `+0.063` AUROC
Because the model card evaluated single cells only via supervised linear probes, we tested querying `720` human vitiligo skin cells (`GSE298871`) directly with plain-English biological descriptions in the shared 768-D space:
- **Gene-free prose (0 gene symbols, `SearchQuery` prefix, `EG3a` PASS):** Raw cosine hit **`0.7607` mean 6-lineage AUROC** (vs. `0.5487` on `embeddinggemma-2`, `+0.2120`), with `Endothelial 0.9314` and `Fibroblast 0.9477`.
- **Modality-gap centering:** We measured a `0.5579` L2 centroid gap between text queries and serialized single-cell embeddings (`0.7112` in base). Simply subtracting each modality's mean vector and L2-renormalizing lifted gene-free AUROC to **`0.8236` (`+0.0629`)** — notably jumping `Melanocyte` from `0.6168 -> 0.8798` (`+0.263`) and `Endothelial` to **`0.9837`** (`98%` Top-50 precision).
- **Marker-anchored prose (Set B):** Raw `0.8260` → centered **`0.8663` AUROC** (`Melanocyte 0.9846` / `100%` Top-50 precision, `Endothelial 0.9823` / `100%`).
- **`S1PR1+` anatomical disambiguation (Set C):** Across all `58` `S1PR1+` dermal vascular endothelial cells vs. `3` `S1PR1+` T cells in `GSE298871`, plain-English `"dermal vascular endothelial blood vessel cell expressing S1PR1"` vs. `"circulating T lymphocyte expressing S1PR1"` achieved **`1.0000` zero-shot AUROC** (vs. `0.7356` base).
- Prompt prefix matters even cross-modally: `SearchQuery` consistently beat bare (no-prefix) queries (`0.7607` vs. `0.7333` Set A; `0.8260` vs. `0.7950` Set B).

### 3. Literature (`14,509` docs), `FactChecking`, Matryoshka `256-D`, & `440M` Scientific Figures
- **Exact-ID retrieval (`EG1a` PASS):** `embeddinggemma-biomed` lifted dense Exact-ID `MRR@10` by `+0.2042` over `bge-small-en-v1.5` (`0.3792` vs. `0.1750`, paired Wilcoxon $p = 0.0169$; `98.0%` human/clinical share, `0` mouse-decoy leaks). Still, BM25+RRF hybrid (`0.7833`) more than doubled dense-only MRR@10 — lexical fusion stays essential for rare trial/GEO IDs.
- **Mechanistic `FactChecking` (`EG1b` honest miss):** On `69` curated claim→document pairs, `biomed` beat both `bge` (`0.4392` vs. `0.3910`, `+0.0482`) and `base` (`0.3789`, `+0.0603`), clearing our `+0.03` threshold but missing strict paired Wilcoxon $p < 0.05$ ($p = 0.264$).
- **Matryoshka `256-D` (`EG1c` PASS):** Retained **`96.9%`** of `768-D` combined dense MRR@10, held `0.8364` vs. `0.8366` Macro-AUPR on human skin single cells, and actually edged `768-D` on Hybrid Fact-Checking (`0.4908` vs. `0.4831`) at 3× smaller storage.
- **Multimodal Vision (`440M`, `18` vitiligo manuscript SVGs, `EG4` ceiling tie):** Both `embeddinggemma-biomed` and `embeddinggemma-2` hit **`18/18` (`100%`) zero-shot `I2T` & `T2I` Recall@1 (`MRR = 1.0000` vs. `5.6%` random)**, formally tripping our strict `biomed > base` gate on the ceiling tie while showing clear biomedical cone compression (higher positive diagonal cosine `0.871` vs. `0.830`, narrower margin vs. hardest negative `+0.0605` vs. `+0.0779`).

### 4. Two practical engineering notes for local macOS / Apple Silicon users
1. On Apple Silicon (`torch 2.15.0`, `transformers 5.22.1`), `torch.bfloat16` on PyTorch MPS hit a ~17× slowdown (`1.7 docs/s` vs. `29.3 docs/s` in `float32` eager on ~200-token abstracts) and stalled on `2,520`-patch vision and `4K–6.4K`-token single-cell inputs. Running on **8-thread CPU AMX (`float32`, `attn_implementation='sdpa'`)** ran completely stall-free (`1.85 s/image` at `440M`, `~0.74 cells/s` at full `6,400`-token context) with `cos >= 0.99975` parity vs. MPS `bf16` and zero NaNs.
2. In environments without `torchvision`, `AutoProcessor.from_pretrained(...)` fails trying to instantiate `EmbeddingGemma2VideoProcessor`. For text+image workloads, loading `AutoTokenizer` + `AutoImageProcessor` (`Gemma4ImageProcessorPil`) directly with `audio_config=None` works cleanly.

Two quick questions if you're able to share:
1. Were any explicit `Text <-> Single-Cell` contrastive pairs included during `embeddinggemma-biomed` training, or is the `0.824` gene-free / `1.000` `S1PR1+` cross-modal alignment an emergent bridge from shared biomedical text + scRNA training?
2. Is the narrower image-caption cosine margin (`+0.0605` vs. `+0.0779` base, at higher absolute cosine `0.871` vs. `0.830`) expected from domain-specific biomedical post-training tightening the embedding cone?

Everything (pre-registration seal, offline re-scoring code, JSON results, 4-panel figure, and segregated HAI-DEF HF dataset) is open and reproducible here:
- Code & Seal #28 report: https://github.com/recepsirin/vitiligo-initiative/tree/master/docs/embeddinggemma
- Structured benchmark tables (HAI-DEF): https://huggingface.co/datasets/re-cep/vitiligo-embeddinggemma-biomed-audit
