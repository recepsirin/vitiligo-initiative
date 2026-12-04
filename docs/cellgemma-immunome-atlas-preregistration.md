# Pre-Registration: CellGemma Phase B Cell-Type & Donor-Resolved Dual-Decoder Vitiligo Immunome Atlas

- **Document ID:** `PREREG-CELLGEMMA-IMMUNOME-ATLAS-2026-V6`
- **Status:** LOCKED BEFORE PHASE B INFERENCE EXECUTION
- **Date:** 2026-12-04
- **Parent Evidence:** Gate 2A (`parse` AUROC `1.000`, $p = 0.0286$) and Gate 3 Track 3B (`dong` AUROC `1.000`, $p = 0.0286$; `2.7×` lower triple-storm SD) established that **only `parse` and `dong`** human PBMC cytokine decoders pass locked biological calibration across 8 benchmarked `google/cellgemma-e4b` decoders.
- **Model & Settings:** `google/cellgemma-e4b` (`bfloat16`), official `build_prompt` (`top_k=1000`), `do_sample=True`, `temperature=0.7`, `seed=42`, `max_new_tokens=512`, deterministic SHA-256 disk caching.

---

## 1. Scientific Rationale

Previous gates evaluated pooled PBMCs (`gse231794_hc_pbmc_all`, `gse231794_pv_pbmc_all`) and bulk CD8⁺ T cells, leaving two translational questions unresolved:

1. **Lineage Selectivity & Treg-Sparing Index (Track 4A):** Curative vitiligo immunotherapy must suppress melanocyte-killing `CD8+` T cells, `NK` effectors, and `IL-1beta`-producing `Monocyte/DC` amplifiers **without collapsing `FOXP3+` Regulatory T cells (`Treg`)** that enforce long-term skin tolerance. Pooling whole PBMCs masks lineage-specific cytokine effects (e.g., `IL2` vs. `IL15`/`IL7` on `Treg` vs. `CD8+`; `IL1B` on `Monocyte/DC` vs. lymphocytes; `TGFB1` on `Treg` `FOXP3` vs. `CD8+` `ITGAE`/CD103 residency).
2. **True Biological Replicate Patient Priming (Track 4B):** Pooled disease vs. control pseudobulks cannot separate consistent vitiligo-patient transcriptional priming from single-donor outliers. Running `PV1–PV5` ($N = 5$ progressive NSV patients) and `HC1–HC3` ($N = 3$ healthy controls) individually across **both** validated decoders (`parse` and `dong`) yields true human biological-replicate $p$-values (Welch $t$-test, Mann-Whitney $U$, Hedges' $g$) and tests whether progressive vitiligo patient cells are hyper-primed ($\Delta_{\text{PV}-\text{HC}} > 0$) or chronically pre-activated / ceiling-blunted ($\Delta_{\text{PV}-\text{HC}} < 0$).

---

## 2. Locked Baselines (`GSE231794`, 135,256 Single Cells Across 8 Donors)

All 28 baselines are derived deterministically from `data/geo/GSE231794/GSE231794_RAW.tar` using mutually exclusive canonical PBMC marker gating (`load_gse231794_immunome_profiles` in `src/vitiligo/cellgemma/baselines.py`):

- **`cd8`:** `(CD3D | CD3E) & (CD8A | CD8B)` (PV: 12,294 cells; HC: 11,643 cells)
- **`treg`:** `(CD3D | CD3E) & ~cd8 & (FOXP3 | (IL2RA & CTLA4))` (PV: 423 cells; HC: 599 cells)
- **`cd4`:** `(CD3D | CD3E) & ~cd8 & ~treg & (CD4 | IL7R)` (PV: 15,773 cells; HC: 18,377 cells)
- **`nk`:** `~(CD3D | CD3E) & (NKG7 | GNLY) & (KLRD1 | NCAM1 | FCGR3A)` (PV: 12,121 cells; HC: 6,160 cells)
- **`mono_dc`:** `~(CD3D | CD3E) & ~nk & (LYZ | S100A8 | CD14 | FCGR3A | FCER1A)` (PV: 15,167 cells; HC: 9,606 cells)
- **`bcell`:** `~(CD3D | CD3E) & ~nk & ~mono_dc & (MS4A1 | CD79A)` (PV: 4,934 cells; HC: 4,830 cells)

Baselines:
- **Track 4A (12 pooled cell-type × disease baselines):** `gse231794_{pv,hc}_lineage_{cd8,cd4,treg,nk,mono_dc,bcell}`
- **Track 4B (16 individual-donor baselines):** `gse231794_donor_{pv1..pv5,hc1..hc3}_{pbmc,cd8}`

---

## 3. Locked Experimental Matrix (296 New Dual-Decoder Evaluations)

### Track 4A — 6-Lineage Cell-Type Atlas (`168` runs)
- **Baselines (12):** All 6 lineages × 2 disease states (`PV`, `HC`).
- **Cytokines (7):** `IFNG`, `IL15`, `IL7`, `IL2`, `IL1B`, `IL10`, `TGFB1`.
- **Decoders (2):** `parse` AND `dong`.
- **Total:** `12 × 7 × 2 = 168` runs.

### Track 4B — Donor-Resolved Biological Replicate Atlas (`128` runs)
- **Whole-PBMC donor cohort (8 donors × 5 cytokines × 2 decoders = `80` runs):** `PV1–PV5` vs. `HC1–HC3` on `IFNG`, `IL15`, `IL7`, `IL1B`, `IL10` in both `parse` and `dong`.
- **CD8⁺ T-cell donor cohort (8 donors × 3 effector cytokines × 2 decoders = `48` runs):** `PV1–PV5` vs. `HC1–HC3` on `IFNG`, `IL15`, `IL7` in both `parse` and `dong`.
- **Total:** `80 + 48 = 128` runs.

---

## 4. Locked Gene Modules (100% Coverage in Both `parse` and `dong`)

Every run is scored on `IFN_JAK_MODULE` (16 genes), sealed $S_{\text{TRM}}$ (17 genes), plus 5 lineage-specific modules verified 100% present in both `parse` and `dong`:

| Module | Genes | Primary Interpretive Role |
|---|---|---|
| `TREG_IDENTITY` (12) | `FOXP3, IL2RA, CTLA4, IKZF2, TIGIT, TNFRSF18, TNFRSF4, CCR4, IL10, TGFB1, LRRC32, STAT5A` | Regulatory T-cell identity, STAT5/IL-2 axis, immune tolerance |
| `CD8_CYTOTOXIC` (11) | `GZMB, GZMA, GZMH, PRF1, NKG7, GNLY, IFNG, FASLG, CST7, KLRD1, CCL5` | Melanocyte-killing cytolytic effector state |
| `TRM_RESIDENCY` (12) | `ITGAE, CD69, CXCR6, CXCR3, ZNF683, RUNX3, PRDM1, ITGA1, S1PR1, KLF2, CCR7, SELL` | Tissue residency (`ITGAE`–`ITGA1` positive minus `S1PR1/KLF2/CCR7/SELL` egress) |
| `MYELOID_INFLAMMASOME` (14) | `IL1B, IL1A, IL1RN, NLRP3, CASP1, TNF, IL6, CXCL8, CCL3, CCL4, NFKBIA, PTGS2, S100A8, S100A9` | Innate NLRP/IL-1$\beta$ amplification in monocytes/DCs |
| `BCELL_ACTIVATION` (10) | `MS4A1, CD79A, CD19, CD83, CD69, HLA-DRA, HLA-DQA1, IRF4, PRDM1, AICDA` | B-cell antigen presentation & activation |

---

## 5. Pre-Registered Hypotheses & Pass/Fail Rules

1. **`H-I1` (Dual-Decoder Cross-Lineage Concordance):** Across all 84 matched `(lineage, disease, cytokine)` pairs in Track 4A, `parse` and `dong` achieve Pearson $r \ge 0.70$ ($p < 10^{-6}$) on `IFN_JAK_MODULE` LFC.
2. **`H-I2` (Lineage Specificity & Treg Selectivity Calibration):**
   - **Myeloid IL-1$\beta$ specificity (`H-I2a`):** `IL1B`-induced `MYELOID_INFLAMMASOME` LFC in `mono_dc` exceeds the mean across all 5 lymphoid lineages (`cd8`, `cd4`, `treg`, `nk`, `bcell`) by $\ge +0.10$ in **both** `parse` and `dong` (in both `PV` and `HC`).
   - **Treg-vs-CD8 selectivity (`H-I2b`):** Define Treg-Sparing Selectivity Index $\text{SI}_{\text{Treg}}(c) = \Delta\text{Treg\_Identity}_{\text{Treg}}(c) - \Delta\text{IFN\_JAK}_{\text{CD8}}(c)$ and Cytolytic Selectivity $\text{SI}_{\text{Cyto}}(c) = \Delta\text{Treg\_Identity}_{\text{Treg}}(c) - \Delta\text{CD8\_Cytotoxic}_{\text{CD8}}(c)$. Test whether `IL2`, `IL10`, and `TGFB1` rank above `IFNG` and `IL15` in **both** decoders.
3. **`H-I3` (Lineage-Intrinsic $\gamma_c$ Escape in PV CD8⁺ & NK Cells):** In progressive vitiligo `cd8` and `nk` cells, `IL7` and `IL2` each induce $\ge 40\%$ of `IL15`'s `IFN_JAK_MODULE` LFC in **both** `parse` and `dong`, confirming intrinsic $\gamma_c$ redundancy outside whole-PBMC bystander signaling.
4. **`H-I4` (Donor-Replicate Patient Priming vs. Baseline Ceiling):** Across individual human donors (`PV1–PV5` vs. `HC1–HC3`), a priming or ceiling-blunting effect on a `(compartment, cytokine, module)` passes **only** if both `parse` and `dong` share the same sign of $\Delta_{\text{PV}-\text{HC}}$ AND at least one achieves two-sided Welch $p < 0.05$ with $|g| \ge 1.0$. Sign-discordant shifts are reported as `DECODER_DISCORDANT` and rejected.
5. **`H-I5` (Biological-Donor Variance Comparison):** Compare within-group inter-donor SD across `PV1–PV5` and `HC1–HC3` between `parse` and `dong`.

---

## 6. Causal-Ladder & Governance Guardrail

Every Phase B CellGemma prediction remains strictly **in silico** (below `perturbation_in_vitro`). Observed baseline lineage proportions and baseline `PV vs. HC` pseudobulk differential expression from `GSE231794` are reported alongside predicted responses so readers can separate real human measurements from foundation-model perturbation hypotheses.
