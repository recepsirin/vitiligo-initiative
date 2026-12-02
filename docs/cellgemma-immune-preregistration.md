# Pre-Registration: CellGemma Gate 2 — In-Distribution Immune Modalities (PBMC Cytokines & T-Cell CRISPRi)

**The Vitiligo Initiative | Computational Immunology — In-Silico Perturbation Gate v2**  
**Document ID:** `PREREG-CELLGEMMA-IMMUNE-2026-V2`  
**Status:** Pre-Registered (locked prior to running Track 2A / 2B `google/cellgemma-e4b` inference)  
**Date:** 2026-12-02  
**Model Under Evaluation:** `google/cellgemma-e4b` (Gemma 4 E4B, Apache 2.0)  
**Prior Negative Record:** [`docs/cellgemma-gate1-result.md`](cellgemma-gate1-result.md) (small-molecule `tahoe` cancer-line transfer failed Gate 1 and remains excluded from Drug Discovery rankings).

---

## 1. Scientific Rationale

Gate 1 (`PREREG-CELLGEMMA-GATE1-2026-V1`) established that zero-shot small-molecule transfer from CellGemma's solid-tumor `tahoe` decoder fails on primary human vitiligo skin (`GSE272551`, `GSE203262`) and PBMCs (`GSE231794`). However, Gate 1 Track 1C revealed an instructive exploratory contrast: single-gene CRISPR knockdowns under CellGemma's T-cell-matched `jurkat` decoder produced coherent on-target suppression (`KD:JAK1` suppressed `-CD69`, `-IL2RB`, `-GZMB`, `-PRF1`, $\Delta S_{\text{TRM}} = -0.077$; `KD:STAT1` suppressed `-PRF1`, `-GZMA`, $\Delta S_{\text{TRM}} = -0.022$; `KD:PDE4B` was near-null).

CellGemma also ships two **explicitly immune-lineage fine-tuned perturbation decoders**:
1. **`decoders/parse/`** — trained on Parse 10M human donor PBMC cytokine stimulations (direct lineage and assay match to `GSE231794` human PBMCs).
2. **`decoders/jurkat/`** — trained on Jurkat human T-cell Perturb-seq CRISPRi knockdowns (direct T-cell lineage match to `GSE231794` progressive vitiligo CD8⁺ T cells).

This pre-registration tests whether staying **strictly inside CellGemma's immune training modalities** yields reproducible, statistically calibrated signal on human vitiligo immune cells.

**Causal-ladder position:** All outputs remain **below `perturbation_in_vitro`** ([`docs/mechanisms/README.md`](mechanisms/README.md)) — computational hypotheses for prioritizing wet-lab validation, never experimental or clinical evidence.

---

## 2. Pre-Registered Tracks

### Track 2A — Human PBMC Cytokine Perturbations (`decoders/parse/`) on `GSE231794`

* **Baselines (healthy human controls `HC1`–`HC3` from `GSE231794`, 59,000 total PBMCs, 6,682 CD8⁺ T cells):**
  1. `gse231794_hc_pbmc_all` — Pooled healthy human PBMCs (`HC1`–`HC3`, direct match to Parse 10M PBMC assay).
  2. `gse231794_hc_pbmc_cd8` — Pooled healthy human CD8⁺ T cells (`CD3D > 0 & CD8A > 0` across `HC1`–`HC3`).
* **Empirical patient-disease reference (`GSE231794` observed pseudobulk $\log_2\text{FC}$):**
  * Whole PBMC: `PV1`–`PV5` (76,256 cells) vs. `HC1`–`HC3` (59,000 cells).
  * CD8⁺ T cell: `PV1`–`PV5` (7,179 cells) vs. `HC1`–`HC3` (6,682 cells).
* **Locked cytokine perturbation panel (8 perturbations × 2 baselines = 16 prompts; formatted via official `kg_sentences.json`):**
  * **Vitiligo driver / Th1-cytotoxic cytokines (4 primary drivers + 1 pro-inflammatory comparator):**
    * Primary drivers (`th1_vitiligo_driver`): `IFNG`, `IL15`, `IFNG+IL15` (combinatorial), `IFNB1`
    * Pro-inflammatory comparator: `TNF`
  * **Th2 / regulatory negative-control cytokines (`th2_reg_control`, 3):**
    * `IL4`, `IL13`, `TGFB1`
* **Locked readouts:**
  1. **Pathway specificity:** Mean predicted LFC and Stage-1 residual hit count on `IFN_JAK_MODULE` (16 genes: `CXCL9`, `CXCL10`, `CXCL11`, `STAT1`, `IRF1`, `GBP1`, `GBP2`, `ISG15`, `MX1`, `OAS1`, `B2M`, `HLA-A`, `HLA-B`, `HLA-C`, `SOCS1`, `IDO1`) and sealed $\Delta S_{\text{TRM}}$ ([`src/vitiligo/models/trm_score.py`](../src/vitiligo/models/trm_score.py)).
  2. **Driver vs. control separation:** AUROC and one-sided Mann–Whitney U test separating the 4 primary Th1/vitiligo drivers (`IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`) from the 3 Th2/regulatory controls (`IL4`, `IL13`, `TGFB1`) on `IFN_JAK_MODULE` induction (higher = stronger induction).
  3. **Patient-disease alignment (exploratory/secondary):** Pearson $r$ and directional sign accuracy of CellGemma predicted `IFNG` / `IL15` / `IFNG+IL15` shifts vs. observed `GSE231794` `PV − HC` differential expression (genes with $|\log_2\text{FC}| \ge 0.25$), compared against `mean_delta_global`.

### Track 2B — T-Cell CRISPR Target Validation & Prioritization (`decoders/jurkat/`) on `GSE231794` Progressive Vitiligo CD8⁺ T Cells

* **Baseline:** `gse231794_pv_pbmc_cd8` (7,179 CD3D⁺CD8A⁺ T cells across `PV1`–`PV5`).
* **Locked target control gate (18 single-gene knockdowns via `Gene knockdown:` + `kg_sentences.json`):**
  * **Positive vitiligo immune / JAK–STAT / $T_{\text{RM}}$ targets (8 genes, all expressed 557–10,232 counts in `PV` CD8⁺ T cells):**
    `JAK1`, `JAK2`, `JAK3`, `STAT1`, `STAT3`, `IFNGR1`, `IL2RB`, `TYK2`
  * **Negative controls — Skin/melanocyte lineage-specific (6 genes):**
    `PDE4B`, `MITF`, `TYR`, `KRT14`, `EDNRB`, `PLA2G12A`
  * **Negative controls — Expression-matched non-effector T-cell housekeeping/metabolic (4 genes, expressed 2,893–4,334 counts in `PV` CD8⁺ T cells):**
    `ACTN4`, `MDH1`, `TALDO1`, `GSTO1`
* **Exploratory vitiligo GWAS & $T_{\text{RM}}$ candidate target panel (12 genes — promoted and published as a ranked target screen ONLY IF Track 2B passes the locked control gate):**
  `IL2RG`, `STAT5A`, `STAT5B`, `IRF1`, `CXCR3`, `CXCR6`, `ITGAE`, `CD69`, `TBX21`, `RUNX3`, `PTPN22`, `SYK`
* **Locked readout module (`TRM_CYTOTOXIC_MODULE`, 18 genes):**
  The 11 sealed `TRM_CORE_GENES` (`CD8A`, `CD8B`, `ITGAE`, `CD69`, `CXCR6`, `IL2RB`, `IL15RA`, `GZMB`, `PRF1`, `CXCL9`, `CXCL10`) plus 7 canonical CD8⁺ T-cell cytotoxic/Th1 effectors (`NKG7`, `GNLY`, `GZMA`, `GZMH`, `IFNG`, `CCL4`, `CCL5`), evaluated alongside sealed $\Delta S_{\text{TRM}}$ and `IFN_JAK_MODULE` LFC (lower / more negative = stronger suppression of pathogenic T-cell program).

---

## 3. Inference & Reproducibility Configuration

* **Exact prompt format:** Fixed `PREAMBLE`, `<bos><|turn>user\n...<turn|>\n<|turn>model\n`, `add_special_tokens=False`.
* **Combinatorial cytokine format (`IFNG+IL15`):** Both `kg_sentences.json` entries concatenated cleanly in order separated by a blank line, matching `google/cellgemma-e4b/README.md`.
* **Sampling:** `do_sample=True`, `temperature=0.7`, `seed=42`, `max_new_tokens=512`, `batch_size=2` on Apple M3 Pro (`mps`, `bfloat16`) with Stage-2 `is_truncated` correction and per-prompt SHA-256 disk caching (`data/cache/cellgemma/predictions/`).

---

## 4. Pre-Registered Pass / Stop Decision Rules

| Track | Pass Bar | If Passed | If Failed |
|---|---|---|---|
| **Track 2A (`parse` cytokines)** | On `gse231794_hc_pbmc_all`, `IFNG` and `IFNG+IL15` both induce `IFN_JAK_MODULE` mean LFC $> +0.10$ with $\ge 4$ `+` residual hits **AND** the 4 primary drivers separate from the 3 Th2/reg controls with **AUROC $\ge 0.85$** (Mann–Whitney $p < 0.05$). | Publish the PBMC cytokine perturbation atlas (`IFNG`, `IL15`, `IFNG+IL15` vs. Th2 controls) under the static Space's immune/methods view with causal-ladder label. | Archive as negative result; do not publish cytokine rankings. |
| **Track 2B (`jurkat` CRISPRi)** | On `gse231794_pv_pbmc_cd8`, the 8 positive vitiligo immune targets achieve **AUROC $\ge 0.75$** and **Mann–Whitney $p < 0.05$** (stronger suppression of `TRM_CYTOTOXIC_MODULE` OR sealed $\Delta S_{\text{TRM}}$) against **both** the 6 skin-lineage controls **and** all 10 combined negative controls (including the 4 expression-matched T-cell controls). | Promote and publish the 20-target immune CRISPR knockdown prioritization table (8 positive + 12 exploratory vitiligo GWAS/$T_{\text{RM}}$ targets) to the static Space as an orthogonal *in silico* genetic target screen. | Enforce stop rule; archive Track 2B as negative result and withhold exploratory target rankings from Drug Discovery views. |
