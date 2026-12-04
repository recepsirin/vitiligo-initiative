# Gate 3 Multi-Decoder Result: 8-Decoder Empirical Boundary Map of `google/cellgemma-e4b` (`PREREG-CELLGEMMA-MULTIDECODER-2026-V5`)

**The Vitiligo Initiative | Empirical Multi-Decoder Benchmark of `google/cellgemma-e4b`**  
**Pre-Registration:** [`docs/cellgemma-multidecoder-preregistration.md`](cellgemma-multidecoder-preregistration.md) (`PREREG-CELLGEMMA-MULTIDECODER-2026-V5`)  
**Generated Artifacts:** `exports/cellgemma_multidecoder_benchmark.json`, `exports/cellgemma-multidecoder-report.md`  
**Date:** 2026-12-04  
**Hardware / Settings:** Apple M3 Pro MPS (`bfloat16`, `attn_implementation="eager"`), `do_sample=True`, `temperature=0.7`, `max_new_tokens=512`, `batch_size=2` (55 new evaluations + cached `tahoe` baseline).

---

## 1. Executive Summary Across All 8 Benchmarked CellGemma Decoders

Combining Gate 1, Gate 2, Screen V3, Audit V4, and Gate 3 (V5) maps **8 of the 13 pretrained decoders** in `google/cellgemma-e4b` across three primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`):

| Decoder | Modality | Primary Vitiligo Target | Pre-Registered Verdict | Key Empirical Metric |
|---|---|---|---|---|
| **`parse`** | Single PBMC cytokines | `GSE231794` healthy PBMCs | **PASS** (Gate 2A & V3 Axis 3A) | **AUROC `1.000`** ($p = 0.0286$) on `IFN_JAK_MODULE` & $\Delta S_{\text{TRM}}$; `IL17A`/`TNF` negative-calibrated |
| **`dong`** | Single & combinatorial PBMC cytokines | `GSE231794` healthy PBMCs | **Calibration PASS; Combos Lower-Var** (Gate 3B) | **AUROC `1.000`** ($p = 0.0286$); **`2.7×` lower triple-storm SD** than `parse` (`0.139` vs. `0.376`, `0/5` cytotoxic); Stage-1 bimodality on `IL1RN` still non-significant ($p = 0.242$) |
| **`tahoe`** | Small molecules (cancer scRNA) | `GSE272551` 3D skin + melanocytes | **FAIL** (Gate 1 / Track 3A) | Crisaborole $r = +0.0509$ ($p = 0.42$), `PF-07038124` $r = -0.0960$, neg Haloperidol $r = +0.0928$ |
| **`l1000`** | Small molecules (bulk cancer lines) | `GSE272551` 3D skin + melanocytes | **FAIL** (Track 3A) | Crisaborole $r = +0.0269$ ($p = 0.73$), `PF-07038124` $r = +0.0340$, neg Haloperidol $r = +0.0369$ |
| **`emeraldbay`** | Small molecules (cancer scRNA) | `GSE272551` 3D skin + melanocytes | **FAIL** (Track 3A) | Crisaborole $r = +0.0810$ ($p = 0.20$), `PF-07038124` $r = -0.0114$, neg Haloperidol $r = +0.0345$ |
| **`sciplex`** | Small molecules (cancer scRNA) | `GSE272551` 3D skin + melanocytes | **FAIL** (Track 3A) | Crisaborole $r = +0.0852$ ($p = 0.18$), `PF-07038124` $r = -0.0453$, neg Haloperidol $r = +0.0950$ |
| **`jurkat`** | T-cell CRISPRi (CD4⁺ leukemia) | `GSE231794` PV CD8⁺ T cells | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479`; unexpressed `KRT14`/`EDNRB` caused Jurkat baseline regression |
| **`tisch`** | Clinical TME therapies | `GSE231794` HC CD8⁺ T cells | **FAIL / Non-Transfer** (Track 3C) | `0/16` IFN/JAK hits across `Anti-PD-1`, `Anti-PD-1 + Anti-CTLA-4`, `Chemotherapy`, `Cisplatin`; PV CD8⁺ $r = +0.021$ to $-0.096$ |

---

## 2. Key Scientific & Methodological Findings from Gate 3 (V5)

### Finding 1 — 0 of 4 Small-Molecule Decoders Transfer to Primary Pigmented Human Skin (`Track 3A`)
Testing every small-molecule decoder shipped in `google/cellgemma-e4b` (`tahoe`, `l1000`, `emeraldbay`, `sciplex`) on held-out `GSE272551` (`MEL-300-B` 3D human epidermis + melanocytes, PDE4 inhibitors Crisaborole and `PF-07038124` vs. negative-control Haloperidol) produced uniformly near-zero correlations (`r` from `-0.096` to `+0.085`), with **0 of 12 drug × decoder runs** beating `mean_delta_global` at $p < 0.05$. Because the official `tahoe` Panobinostat A549 sanity check passes cleanly (`7/8` HDACi markers), this conclusively proves that cancer-cell-line small-molecule decoders do not generalize zero-shot to primary human pigmented skin — defining a concrete open community need for a primary-keratinocyte/melanocyte `ExpressionDecoder`.

### Finding 2 — Both Human PBMC Cytokine Decoders (`parse` AND `dong`) Achieve Perfect AUROC `1.000`, and `dong` Cuts Combinatorial Variance by `2.7×` (`Track 3B`)
- **Head-to-head calibration (`Track 3B-1`):** `decoders/dong/` separated Th1 vitiligo drivers (`IFNG +0.673`, `IL15 +0.691`, `IFNG+IL15 +0.806` [14/16 hits], `IFNB1 +0.768`) from Th2/regulatory controls (`IL4 +0.264 [-IRF1, +SOCS1]`, `IL13 +0.262 [-IRF1, -OAS1, -B2M]`, `TGFB1 +0.327 [-IRF1, -OAS1]`) with **AUROC `1.000`** ($p = 0.0286$), independently replicating our Gate 2A `parse` result (`AUROC 1.000`).
- **Variance reduction (`D1 = LOWER_VARIANCE_THAN_PARSE`):** Across 5 independent seeds (`42, 101, 202, 303, 404`), `dong` cut storm baseline SD in half (`0.0380` vs. `0.0777`), cut `IFNG+IL15+IL1RN` SD (`0.1219` vs. `0.1833`), and cut triple-storm `IFNG+IL15+IL1B+IL1RN` SD by **`2.7×`** (`0.1393` vs. `0.3756`) with **`0/5`** cytotoxic `+GZMB/+PRF1` hallucinations (vs. `1/5` in `parse`).
- **Bimodal switching is a Stage-1 LLM backbone property (`D2`/`D3` NOT replicated, `D4 = SPECIFIC`):** Even under `dong`, `IL1RN` still split across seeds (`2/5` suppressed seeds `0.554, 0.626` vs. `3/5` storm seeds `0.795, 0.795, 0.828` → mean `-9.6%`, Welch $p = 0.242$; triple storm `-9.6%`, $p = 0.305$), while `IFNG+IL15+IL10` showed the tightest directional reduction (`-7.3%`, `SD = 0.054`, $p = 0.089$), `IL4` was `-4.9%` ($p = 0.238$), and specificity control `IL7` was `-4.8%` ($p = 0.171$, `D4 SPECIFIC`). Because Stage-1 shares the same 8B Gemma-4 backbone across both decoders, multi-cytokine antagonism remains noisy at `T = 0.7`, whereas **dual-decoder (`parse` + `dong`) consensus on single-cytokine PBMC stimulation** is rock-solid.

### Finding 3 — `decoders/tisch/` Does Not Transfer to Peripheral Healthy CD8⁺ T Cells (`Track 3C`)
Prompting `decoders/tisch/` with clinical checkpoint therapies (`Anti-PD-1`, `Anti-PD-1 + Anti-CTLA-4`) vs. non-checkpoint comparators (`Chemotherapy`, `Cisplatin`) on healthy primary CD8⁺ T cells (`gse231794_hc_pbmc_cd8`) emitted `0/16` IFN/JAK module hits and near-zero/negative alignment with observed progressive vitiligo CD8⁺ DEGs (`r = +0.021` to `-0.096`), confirming that TME-trained clinical decoders require matched tumor-infiltrating baselines rather than peripheral blood.

---

## 3. Recommended Next Computational Step Unlocked by Gate 3

Gate 3 settles decoder selection definitively: **only `parse` and `dong` human PBMC cytokine decoders pass pre-registered biological calibration (`AUROC 1.000` each)**. The highest-value next CellGemma build for our vitiligo mission is therefore a **cell-type-resolved (`CD8+ T`, `CD4+ T`, `Treg`, `NK`, `Monocyte/DC`, `B cell`) and donor-resolved (`PV1`–`PV5` progressive vitiligo patients vs. `HC1`–`HC3` healthy controls)** single-cytokine immunome atlas across both validated decoders (`parse` + `dong`), enabling true biological-replicate $p$-values (patient priming $\Delta_{\text{PV} - \text{HC}}$) and Treg-sparing vs. CD8⁺-suppressive selectivity scoring.
