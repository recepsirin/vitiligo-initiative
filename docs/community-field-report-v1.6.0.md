# What Actually Worked (and What Failed) Auditing Bio-FMs, Open Targets, and ChEMBL 37 on Primary Human Skin

*Research and educational software benchmarks only — all drug-repurposing outputs are strictly preclinical hypotheses (`< perturbation_in_vitro`), not clinical guidance or medical advice.*

Most AI-for-biology write-ups highlight the winning bar charts and quietly drop the null controls. Over the past month, we ran **32 cryptographically pre-registered benchmarks** (`SHA-256` protocol hashes sealed before running model inference or querying external APIs) on a single human autoimmune skin disease — **vitiligo** — auditing two newly released Google biological foundation models (`google/cellgemma-e4b` and `google/embeddinggemma-biomed`) alongside `8 µm` Visium HD spatial transcriptomics, 105 clinical skin biopsies, Open Targets `26.09`, ClinicalTrials.gov v2 (`9,575` patients), and full-proteome `ChEMBL 37`.

Publishing the honest failures verbatim turned out to be the highest-leverage part of the project. Here are the three concrete empirical lessons that changed how we evaluate bio-FMs and repurposing pipelines.

---

## 1. `google/cellgemma-e4b`: `AUROC 1.000` in distribution, `0/12` on primary 3D human skin — and why noise ceilings matter

We mapped **8 of the 13 pretrained decoders** in `google/cellgemma-e4b` across three primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`):

| Decoder | Modality | Primary Human Cohort | Pre-Registered Verdict | Key Empirical Readout |
| --- | --- | --- | --- | --- |
| **`parse`** | PBMC cytokines | `GSE231794` primary PBMCs | **PASS** | **`AUROC = 1.000`** (*p* = `0.0286`) on IFN/JAK & `S_TRM`; `IL17A`/`TNF` negative-calibrated |
| **`dong`** | Single & combo PBMC cytokines | `GSE231794` primary PBMCs | **PASS** (lower variance) | **`AUROC = 1.000`** (*p* = `0.0286`); **`2.7×` lower triple-storm SD** vs. `parse` (`0.139` vs. `0.376`) |
| **`tahoe`, `l1000`, `emeraldbay`, `sciplex`** | Cancer-line small molecules | `GSE272551` 3D human pigmented skin (PDE4i) | **FAIL (`0/4`)** | **`0/12`** drug × decoder runs beat `mean_delta_global` at *p* < `0.05` (*r* = `-0.096` to `+0.085`) |
| **`jurkat`** | T-cell CRISPRi | `GSE231794` CD8⁺ T cells | **FAIL** | Pos vs. skin-only neg `AUROC = 0.479` |
| **`tisch`** | Clinical TME therapies | `GSE231794` peripheral CD8⁺ T cells | **FAIL** | `0/16` IFN/JAK hits across checkpoint therapies; `Chemotherapy` collapsed to `10` up / `0` down tokens (`r = -0.0228` vs. `mean_shift -0.0257`) |

**Why the `0/12` small-molecule failure isn't an assay noise artifact:** A model-free cross-plate split-half audit (`GSE272551`, Low-GF vs. High-GF 3D skin plates) measured a DEG Spearman–Brown ceiling of **`r_SB = +0.964` to `+0.969`** for crisaborole and **`+0.929` to `+0.939`** for `PF-07038124` (with the two independent PDE4 inhibitors agreeing at `r = +0.966` across 584 union DEGs). All four small-molecule decoders captured **`-10.2%` to `+8.8%`** of the empirical biological ceiling — isolating true cross-lineage domain shift (cancer cell lines → primary human pigmented skin) rather than assay noise.

**Practical takeaway:** Always report emitted token counts, `mean_delta_global` baselines, and biological split-half ceilings side by side — and run multi-seed checks at `T = 0.7` (where Stage-1 bimodal switching caused `IL1RN` to split `2/5` suppressed vs. `3/5` storm seeds even in `dong`).

---

## 2. `google/embeddinggemma-biomed`: Where frozen embeddings beat PCA-50 by `+0.261` AUROC (and why)

*Note: `google/embeddinggemma-biomed` carries Health AI Developer Foundations (HAI-DEF) Terms of Use and is evaluated in a strictly segregated `docs/embeddinggemma/` benchmark directory outside our Apache-2.0 core.*

Pre-registered **before requesting gated weights** (Seal #28, `3659b86df307`), our 4-arm audit compared `google/embeddinggemma-biomed` against Apache-2.0 `google/embeddinggemma-2`, `BAAI/bge-small-en-v1.5`, and `PCA-50`:

- **Within-cohort single-cell probing (`EG2a` — honest miss):** On same-assay cells, plain `PCA-50` still edged out frozen `embeddinggemma-biomed` (`0.8537` vs. `0.8366` AUROC).
- **Cross-assay biopsy-depth transfer (`EG2b` — big win):** Training on whole-skin biopsies (`GSE298871`) and testing on epidermal suction blisters (`GSE203262`) — and vice versa — caused `PCA-50` to drop to **`0.6083`**, whereas frozen `embeddinggemma-biomed` held **`0.8695` AUROC (`+0.2612`)**.
- **Zero-shot `Text -> Single-Cell` (`EG3a`):** Raw cosine similarity across the text/cell modality gap started at `0.7607` AUROC, rose to **`0.8236`** after simple centroid-centering (zero labels, zero fine-tuning), hit **`0.8663`** with marker-anchored prompts, and separated **`S1PR1+` vascular endothelium from T cells at `1.0000` AUROC**.

**The physical tissue geometry behind that transfer gap:** Non-circular 105-biopsy NNLS deconvolution (`GSE311770`, LODO `mean r = 0.979`, Seal #29) and `8 µm` Visium HD FFPE skin (`GSE326094`, `117,559` bins, Seal #30) showed that **`90.7%` of skin `S1PR1` sits in dermal endothelium (`~115 µm` deep)** while shallow 1 mm punches contain `6.1%` dermal mRNA vs. `0.0%` in suction blisters (`AUROC = 1.000`). Even an `r = 0.979` deconvolution model could not rescue bulk `S_TRM` scoring in 1 mm punches via OLS residualization (`LS vs NL AUROC 0.573 -> 0.566`, *p* = `0.292`). Frozen biomedical embeddings survived the exact compositional depth shift that broke linear PCA.

---

## 3. Drug repurposing safety: Primary MoA curation misses hidden `KIT` depigmentation liabilities

In vitiligo, `IFN-γ` strips five melanocyte trophic/adhesion receptors (`KIT`, `MET`, `EDNRB`, `FZD1`, `CDH1`) across `4/4` human donors. Querying **Open Targets `26.09`** across 78 niche and convergence genes revealed a sharp genetic double dissociation (Seal #31):

- **`7/23` (`30.4%`)** melanocyte trophic/adhesion genes carry human Mendelian hypopigmentation disorders (`KIT` piebaldism; `KITLG`, `EDNRB`, `EDN3` Waardenburg type 4; `MITF`, `TYR`, `DCT`) vs. **`1/34` (`2.9%`)** immune genes (Fisher *p* = `5.34 × 10⁻³`).
- Conversely, **`22/45` (`48.9%`)** immune/checkpoint genes carry human autoimmune GWAS support vs. **`4/23` (`17.4%`)** trophic genes (*p* = `0.0102`).

Checking **ClinicalTrials.gov v2** posted active-arm adverse-event tables across **`9,575` patients** confirmed the clinical cost of colliding with `KIT`:
- `KIT`-colliding `CSF1R` TKIs (`PAZOPANIB`, `PEXIDARTINIB`, `SUNITINIB`, `VATALANIB`) carried **`94 / 3,225` (`2.91%`)** clinical pigment/vitiligo AEs.
- Non-`KIT` immune-escape leads (`MARAVIROC`, `BASILIXIMAB`, `LERONLIMAB`, selective anti-`CSF1R` mAb `AXATILIMAB`, `BALIXAFORTIDE`, `EMAPALUMAB`) carried **`0 / 6,350` (`0.00%`)** pigment AEs (Fisher *p* = `1.51 × 10⁻⁴⁵`).

**What curated MoA alone missed (Seal #32):** Curated `mechanismsOfAction` in Open Targets flagged `5` multi-kinase `CSF1R` TKIs (`PAZOPANIB`, `SUNITINIB`, `PEXIDARTINIB`, `VATALANIB`, `SERALUTINIB`) for `KIT`, but left two remaining `CSF1R` small-molecule TKIs unflagged. A full-proteome **ChEMBL 37** biochemical counter-screen caught **both**: **`LINIFANIB`** (`KIT max pChEMBL = 8.77`, tighter than `CSF1R 8.49`) and **`EDICOTINIB`** (`KIT = 7.70` vs. `CSF1R = 8.00`). Across the whole screen, **`6/6` assayed `CSF1R` TKIs hit `KIT` (`pChEMBL >= 6.0`) vs. `0/12` non-kinase small molecules** (Fisher *p* = `2.58 × 10⁻⁴`).

Pairing ChEMBL 37 potency with **RDKit Potts–Guy skin permeation** (calibrated on 10 FDA-approved dermatology topicals) and human single-cell melanocyte safety (`GSE298871`) produced two more honest corrections:
- **Downgraded `IGURATIMOD`:** Despite global `PHASE_4` approval in RA, `MIF` potency is weak (`6.76 µM`, `pChEMBL = 5.17`) and `72.4%` of human skin melanocytes express `MIF`.
- **Killed `APLAVIROC`:** Phase 3 clinical hepatotoxicity termination.
- **Isolated one Tier-A passive-topical nanomolar clean candidate (`< perturbation_in_vitro`):** FDA-approved **`MAVORIXAFOR`** (`CXCR4`, `349.5 Da`, `22.9 nM`, `Potts–Guy log10 Kp = -2.31` right alongside topical ruxolitinib cream `-2.13`, `0%` melanocyte expression, `157.9%` transcript retention under `JAK1` siRNA knockdown in `GSE234070`), alongside Tier-B `MARAVIROC` (`CCR5`, `1.29 nM`) and selective biologics (`AXATILIMAB`, `EMAPALUMAB`, `BASILIXIMAB`).

---

## Explore & Reproduce Everything

Every core pipeline, SHA-256 pre-registration seal (`32/32`), JSON output, and vector figure is public and reproducible:

- **Hugging Face Collection (Space + 4 Open Datasets + Models):** [Vitiligo Initiative: Open Evidence & Bio-FM Benchmarks](https://huggingface.co/collections/re-cep/vitiligo-initiative-open-evidence-and-bio-fm-benchmarks-6b1098b34034991e15c5d59a)
- **Interactive Discovery Space:** [re-cep/vitiligo-curative-discovery](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery)
- **GitHub `v1.6.0` Release & Methods Preprint PDF (Apache-2.0 core):** [recepsirin/vitiligo-initiative `v1.6.0`](https://github.com/recepsirin/vitiligo-initiative/releases/tag/v1.6.0)
- **Zenodo Archival Snapshot DOI:** [10.5281/zenodo.25288392](https://doi.org/10.5281/zenodo.25288392)
- **Detailed Benchmark Reports:**
  - [CellGemma 8-Decoder Boundary Map](cellgemma-multidecoder-result.md) & [5-Cohort Noise-Ceiling Audit](cellgemma-noise-ceiling-audit.md)
  - [EmbeddingGemma-Biomed Multimodal Audit (`HAI-DEF`)](embeddinggemma/README.md)
  - [Seal #31 Open Targets + CT.gov Safety](durability/human-genetics-druggability-result.md) & [Seal #32 ChEMBL 37 + Topical Permeation](durability/topical-potency-selectivity-result.md)

*License note: The core repository, Knowledge Graph, Evidence Engine, and Seals #1–#26 & #29–#32 are Apache-2.0 (with ChEMBL 37 attributed under CC BY-SA 3.0 and Open Targets under CC0). Third-party bio-FM evaluations under `docs/embeddinggemma/` (`HAI-DEF`) and `docs/kinome/` (`CC BY-NC 4.0`) remain strictly segregated.*
