# CellGemma Gate 1 Evaluation (Negative Benchmark Record)

**Status: stopped (2026-12-02).** Zero-shot small-molecule transfer from `google/cellgemma-e4b` (`tahoe` decoder) passed its official in-distribution sanity check (Panobinostat on A549) but **failed every pre-registered vitiligo benchmark** across three human cohorts (`GSE272551`, `GSE231794`, `GSE203262`). Under the pre-registered stop rule, **CellGemma scores are excluded from candidate drug rankings and the Hugging Face Space's Drug Discovery view.**

* **Pre-registration:** [`docs/cellgemma-gate1-preregistration.md`](cellgemma-gate1-preregistration.md) (`SHA-256: 094095af72d5b11c...`)
* **Full machine-readable audit:** [`exports/cellgemma_gate1_benchmark.json`](../exports/cellgemma_gate1_benchmark.json) (`SHA-256: f68868cc743fe243...`)
* **Auto-generated table report:** [`exports/cellgemma-gate1-report.md`](../exports/cellgemma-gate1-report.md)
* **Precedent:** [`lab/simulator/README.md`](../lab/simulator/README.md) (*"Bigger models must earn their place."*)

---

## 1. Pre-Registered Gate Summary

| Track | Test | Pre-Registered Bar | Measured Result | Outcome |
|---|---|---|---|---|
| **1C (Sanity)** | Official `tahoe` Panobinostat (`0.5 uM`, A549 cell 0) | $\ge 20$ residual genes + canonical HDACi markers | `249 up / 256 down`; hit **7/8 canonical markers** (`+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`) | **PASSED** (pipeline verified) |
| **1A (Ground Truth)** | `GSE272551` 3D human skin + melanocytes (`MEL-300-B`): Crisaborole & `PF-07038124` (`5 uM`) vs. DMSO | Beat `mean_delta_global` Pearson $r$ ($p < 0.05$) or residual sign accuracy $> 55\%$ ($p < 0.05$) | Crisaborole: $r = +0.0509$ ($p = 0.42$, vs. mean-shift $+0.0261$, 2/2 overlap). `PF-07038124`: $r = -0.0960$ ($p = 0.067$, 2/4 sign). Negative control Haloperidol scored higher ($r = +0.0928$). | **FAILED** |
| **1B (Immune / $T_{\text{RM}}$ Separation)** | 6 JAK inhibitors vs. 4 KG-hub suspects (`lorlatinib`, `fulvestrant`, `cobicistat`, `haloperidol`) across 3 human vitiligo scRNA-seq baselines (`1 uM`) | AUROC $\ge 0.70$ favoring JAKi suppression of IFN-$\gamma$ / $S_{\text{TRM}}$ | `GSE231794` PV PBMC CD8⁺: AUROC `0.500–0.562` ($p \ge 0.42$). `GSE203262` lesional T cells: AUROC `0.354–0.562` ($p \ge 0.42$). `GSE203262` lesional keratinocytes: AUROC `0.396–0.458` ($p \ge 0.63$). | **FAILED** |

**Overall Verdict:** **`FAIL` (Stop — do not promote to Gate 2 drug ranking).**

---

## 2. Why It Failed (Exploratory Post-Mortem)

Inspecting the raw predictions alongside Track 1C reveals a sharp, instructive boundary between **in-distribution** and **out-of-distribution** behavior in `google/cellgemma-e4b`:

1. **Cancer-line small-molecule transfer breaks on primary human skin.**
   CellGemma's `tahoe` small-molecule decoder was trained on immortalized solid-tumor cell lines. When prompted with primary vitiligo lesional keratinocytes (`GSE203262`), `tahoe` hallucinated T-cell lineage markers (`+CD8A`, `+CD8B`, `+GZMB`, `+PRF1`) and predicted *upregulation* of IFN-$\gamma$ / MHC-I genes (`+STAT1`, `+GBP2`, `+MX1`, `+OAS1`, `+HLA-A/B/C`) for JAK inhibitors (`tofacitinib`, `povorcitinib`, `upadacitinib`). On `GSE272551` 3D skin equivalents, `crisaborole` overlapped only 2 of 254 real DESeq2 DEGs in its top-256 residual list.
2. **Even on human PBMC CD8⁺ T cells (`GSE231794`), small-molecule specificity was inconsistent.**
   `ruxolitinib` (`-IRF1`, `-B2M`, `-HLA-A`, `-HLA-C`, `TRM LFC = -0.0405`), `upadacitinib`, and `povorcitinib` suppressed IFN/MHC-I markers, but `baricitinib` (`+GBP2`), `tofacitinib` (`+B2M`, `+HLA-B`, `+HLA-C`), and `ritlecitinib` (`+CXCL9`) moved in the opposite direction, while off-target `haloperidol` suppressed `-IRF1`, `-B2M`, `-HLA-A` ($\Delta S_{\text{TRM}} = -0.0206$). Cherry-picking `ruxolitinib` alone would have created a false impression of validity; the locked panel exposed chance-level discrimination (AUROC `0.50–0.56`).
3. **One informative contrast — immune-matched CRISPR knockdowns (`jurkat` decoder) were directionally coherent.**
   In Track 1C, running single-gene CRISPR knockdowns (`Gene knockdown:` + STRING KG sentence) with the T-cell-matched `jurkat` decoder on progressive vitiligo PBMC CD8⁺ T cells (`GSE231794`) produced biologically legible on-target shifts:
   * **`KD:JAK1`:** Downregulated `-CD69`, `-IL2RB`, `-GZMB`, `-PRF1`, `-NKG7`, `-GZMH` (`TRM Core LFC = -0.1961`, $\Delta S_{\text{TRM}} = -0.07716$).
   * **`KD:STAT1`:** Downregulated `-PRF1`, `-IFITM2`, `-GZMA`, `-GIMAP7` (`TRM Core LFC = -0.0669`, $\Delta S_{\text{TRM}} = -0.02228$).
   * **`KD:IL2RB`:** Downregulated `-DUSP1`, `-FOS`, `-TXNIP`, `-IER2`.
   * **`KD:PDE4B`** (not a T-cell survival driver): Near-null (`4 up / 1 down`).

   This exploratory observation does **not** override the Gate 1 fail verdict for small-molecule drug screening, but it pinpoints the bottleneck: **cell-lineage and assay mismatch**, not a bug in CellGemma's core architecture or our pipeline.

---

## 3. Conditions for Any Future Re-Evaluation

Any future attempt using CellGemma or a successor single-cell perturbation model requires a **new pre-registration** and must address the domain-shift bottleneck directly:

1. **Assay-matched decoder calibration:** Retrain a lightweight `ExpressionDecoder` and compute a matched `mean_delta_global` on primary human immune or skin perturbation data (e.g., primary keratinocyte/melanocyte drug screens or PBMC small-molecule perturbation datasets), rather than transferring a cancer-line `tahoe` decoder zero-shot.
2. **In-distribution modality alignment:** Evaluate cytokine perturbations under `decoders/parse/` (Parse 10M PBMC cytokines — e.g., `IFNG` and `IL15` stimulation on vitiligo vs. healthy PBMCs) or T-cell genetic target screens under `decoders/jurkat/` against held-out immune perturbation benchmarks, rather than cancer-line small-molecule decoders on skin.

Until then, the code (`src/vitiligo/cellgemma/`, `vitiligo cellgemma gate1`) remains reproducible in the repository with a hard code guard blocking `vitiligo cellgemma screen` from running over a failed Gate 1 verdict unless explicitly overridden.
