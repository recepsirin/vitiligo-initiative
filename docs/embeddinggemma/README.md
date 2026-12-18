# EmbeddingGemma for Biomedicine Multimodal Audit (`docs/embeddinggemma/`)

> **License & Governance Boundary:** Analyses in this directory evaluate Google DeepMind's **`google/embeddinggemma-biomed`** (**Health AI Developer Foundations [HAI-DEF] Terms of Use**, released `2026-12-17`) alongside **`google/embeddinggemma-2`** (**Apache-2.0**) and **`BAAI/bge-small-en-v1.5`** (**Apache-2.0**). Because `google/embeddinggemma-biomed` carries HAI-DEF terms rather than Apache-2.0, everything under `docs/embeddinggemma/` and Seal #28 (`forecasts/embeddinggemma-biomed-vitiligo-preregistration.sha256`) is **strictly segregated** from our Apache-2.0 / `CC BY 4.0` core Knowledge Graph, Evidence Engine, and Zenodo archival snapshots. All outputs are strictly computational research benchmarks and never medical advice.

![Four-panel multimodal audit of Google DeepMind EmbeddingGemma for Biomedicine on human vitiligo](figures/fig_embeddinggemma_biomed_vitiligo.svg)

## Contents

| Document / Artifact | Purpose | Status |
|---|---|---|
| [`embeddinggemma-biomed-vitiligo-preregistration.md`](embeddinggemma-biomed-vitiligo-preregistration.md) | **Seal #28 (`PREREG-EMBEDDINGGEMMA-BIOMED-VITILIGO-2026-V1`):** Locked 4-arm protocol cryptographically sealed **before requesting gated weights** — Literature/FactChecking/MRL (`14,509` docs), 4-cohort single-cell probing & biopsy-depth transfer (`2,000` full-fidelity `6,400`-token cells), world-first zero-shot cross-modal `Text -> Single-Cell` & modality-gap audit, and `440M` multimodal vision across `18` vitiligo manuscript SVGs. | SHA-256 verified (`3659b86df307`) |
| [`embeddinggemma-biomed-vitiligo-result.md`](embeddinggemma-biomed-vitiligo-result.md) · [JSON](data/embeddinggemma-biomed-vitiligo-validation.json) | **Seal #28 Results (`6/9` gates PASS + `3` informative diagnostics):** `EG1a` PASS (`+0.2042` exact-ID MRR@10 vs. BGE, $p = 0.017$, `0` mouse leaks), `EG1b` honest miss (`+0.0482` vs. BGE, $p = 0.264$), `EG1c` PASS (`96.9%` MRL retention @ `256-D`), `EG2a` honest miss (`0.8366` vs. `PCA-50 0.8537` within-cohort), **`EG2b` PASS (`0.8695` vs. `PCA-50 0.6083`, `+0.2612` AUROC under biopsy-depth shift!)**, `EG2c` PBMC blood null confirmed (`0.6000`, exact $p = 0.3929$), `EG2d` PASS (`0.9063` mouse OOD vs. `PCA-50 0.8833`), **`EG3a` PASS (gene-free raw `0.7607` -> centered `0.8236`, marker-anchored `0.8663`, `S1PR1+` endo vs. T-cell `1.0000` AUROC!)**, `EG4` 100% ceiling tie (`18/18` `I2T`/`T2I` Recall@1 for both `440M` models; cone compression margin `+0.0605` vs. `+0.0779`). | Reproducible offline (`--offline`) |
| [`figures/fig_embeddinggemma_biomed_vitiligo.svg`](figures/fig_embeddinggemma_biomed_vitiligo.svg) | Pure-Python data-driven 4-panel publication SVG (`scripts/embeddinggemma/make_embeddinggemma_figure.py`). | Visually verified |
| [`hf-community-post.md`](hf-community-post.md) | Concise, reproducible technical community report prepared for `google/embeddinggemma-biomed` Hugging Face Discussions (including Apple Silicon PyTorch MPS `bfloat16` profiling findings). | Ready for review |

## Reproducibility Commands

```bash
# Re-score all 4 pre-registered arms offline from cached embeddings (~14s, zero model weights required)
python scripts/embeddinggemma/validate_embeddinggemma_biomed.py --offline

# Full end-to-end re-encoding from Hugging Face (requires accepted HAI-DEF gated terms on google/embeddinggemma-biomed)
python scripts/embeddinggemma/validate_embeddinggemma_biomed.py

# Regenerate the 4-panel publication SVG from committed JSON
python scripts/embeddinggemma/make_embeddinggemma_figure.py

# Verify all 28 cryptographic pre-registration seals
python scripts/model/verify_preregistrations.py
```
