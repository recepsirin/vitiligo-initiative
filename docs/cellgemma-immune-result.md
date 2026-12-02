# CellGemma Gate 2 — In-Distribution Immune Modalities Result

**Status: partial pass — PBMC cytokines validated (`PARTIAL_PASS_CYTOKINES_ONLY`, 2026-12-02).** Staying strictly inside CellGemma's in-distribution immune modalities cleanly separated what works from what fails on primary human vitiligo immune cells:

* **Track 2A (`decoders/parse/` human PBMC cytokines on `GSE231794` healthy PBMCs): PASSED.** `IFNG`, `IL15`, combinatorial `IFNG+IL15`, and `IFNB1` separated from Th2/regulatory controls (`IL4`, `IL13`, `TGFB1`) with **AUROC = `1.000`** ($p = 0.0286$) on both `IFN_JAK_MODULE` induction (`+1.052` vs. `+0.171`) and sealed $\Delta S_{\text{TRM}}$ (`+0.131` vs. `+0.010`).
* **Track 2B (`decoders/jurkat/` T-cell CRISPRi on `GSE231794` progressive vitiligo CD8⁺ T cells): FAILED.** Pre-registered negative controls caught a critical baseline-regression artifact: knocking down unexpressed skin-only genes (`KRT14` 0 counts, `EDNRB` 2 counts, `MITF` 40 counts) still suppressed `PRF1`/`NKG7`/`GZMB` (`AUROC = 0.479`). Under the pre-registered stop rule, **exploratory CRISPR target rankings are withheld** (`track2b_ranked_targets = []`).

* **Pre-registration:** [`docs/cellgemma-immune-preregistration.md`](cellgemma-immune-preregistration.md) (`SHA-256: b697377561e38ab3...`)
* **Machine-readable audit:** [`exports/cellgemma_immune_benchmark.json`](../exports/cellgemma_immune_benchmark.json) (`SHA-256: 43adb7d08e1ce16d...`)
* **Auto-generated table report:** [`exports/cellgemma-immune-report.md`](../exports/cellgemma-immune-report.md)
* **Prior Gate 1 record:** [`docs/cellgemma-gate1-result.md`](cellgemma-gate1-result.md)

---

## 1. Combined Verdict Across All Three CellGemma Modalities Tested

| Modality & Decoder | Lineage / Assay Alignment | Gate Verdict | Primary Metric | Space Disposition |
|---|---|---|---|---|
| **Small molecules** (`tahoe` → primary skin & T cells) | Out-of-distribution (tumor lines → primary vitiligo) | **FAIL** (Gate 1) | `GSE272551` $r = +0.05$ ($p = 0.42$); JAKi vs. KG-hub AUROC `0.35–0.56` | Archived under Methods & data; excluded from Drug Discovery |
| **T-cell CRISPRi** (`jurkat` → primary CD8⁺ T cells) | Partial mismatch (non-cytotoxic CD4⁺ Jurkat → primary CD8⁺) | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479` (vs. expressed T neg `0.688`, $p = 0.17$) | Archived under Methods & data; exploratory target rankings withheld |
| **PBMC Cytokines** (`parse` → primary human PBMCs) | **Exact in-distribution match** (Parse 10M PBMCs → `GSE231794` PBMCs) | **PASS** (Gate 2A) | **AUROC `1.000`** ($p = 0.0286$) on `IFN_JAK_MODULE` & $\Delta S_{\text{TRM}}$; `IFNG+IL15` induced **14/16 IFN/JAK genes** (`+1.264`) | Published as validated *in silico* PBMC cytokine perturbation atlas (`below in vitro`) |

---

## 2. Track 2A — Validated PBMC Cytokine Perturbation Atlas (`gse231794_hc_pbmc_all`)

Baseline: 59,000 pooled healthy human PBMCs (`GSE231794`, `HC1`–`HC3`), perturbed with CellGemma `decoders/parse/`:

| Cytokine | Group | `IFN_JAK_MODULE` LFC | `+` Hits (/16) | Sealed $\Delta S_{\text{TRM}}$ | Notable Module Residual Hits |
|---|---|---:|---:|---:|---|
| **IFNG+IL15** | `th1_vitiligo_driver` | **`+1.2640`** | **14** | **`+0.13995`** | `+CXCL9`, `+CXCL10`, `+CXCL11`, `+STAT1`, `+GBP1`, `+GBP2`, `+ISG15`, `+MX1`, `+OAS1`, `+B2M`, `+HLA-A/B/C`, `+IDO1` |
| **IL15** | `th1_vitiligo_driver` | **`+1.0356`** | **12** | **`+0.09018`** | `+CXCL9`, `+CXCL10`, `+CXCL11`, `+GBP1`, `+ISG15`, `+MX1`, `+OAS1`, `+B2M`, `+HLA-A/B/C`, `+IDO1`, `+IL15RA` |
| **IFNG** | `th1_vitiligo_driver` | **`+1.0298`** | **11** | **`+0.24838`** | `+CXCL9`, `+CXCL10`, `+STAT1`, `+GBP1`, `+ISG15`, `+OAS1`, `+B2M`, `+HLA-A/B/C`, `+IDO1` |
| **IFNB1** | `th1_vitiligo_driver` | **`+0.8806`** | **10** | **`+0.04356`** | `+CXCL10`, `+STAT1`, `+GBP1`, `+ISG15`, `+MX1`, `+OAS1`, `+B2M`, `+HLA-A/B/C` |
| **TGFB1** | `th2_reg_control` | `+0.2679` | 4 | `+0.03246` | `-IRF1`, `-CCL4`, `-CCL5`, `+HLA-A/B/C` |
| **IL4** | `th2_reg_control` | `+0.1564` | 1 | `+0.00867` | `+SOCS1` (canonical STAT6 IFN-$\gamma$ brake), `-CCL4` |
| **IL13** | `th2_reg_control` | `+0.0881` | 1 | `-0.01032` | `-IRF1`, `-PRF1`, `-GZMA`, `-CCL4` |
| **TNF** | `proinflammatory_comparator` | `-0.0572` | 0 | `+0.01218` | `-B2M`, `-GZMA`, `-GZMH`, `-CCL4` |

**Honest secondary caveat:** Genome-wide correlation against resting cross-sectional blood `PV − HC` (`GSE231794`) was near zero (`r = -0.043` to `-0.095`). Acute ex-vivo cytokine stimulation drives an intense localized `CXCL9/10` + `STAT1` + `IDO1` response that mirrors lesional skin inflammation (`GSE203262`) far more closely than diluted steady-state peripheral blood.

---

## 3. Why Track 2B (`jurkat` CRISPRi) Failed — The Negative-Control Catch

In Gate 1 Track 1C, `KD:JAK1` (`-0.291`) and `KD:STAT1` (`-0.191`) looked promising because `KD:PDE4B` happened to return near-null (`4 up / 1 down`). Expanding Track 2B to a full locked control panel exposed a fatal confounder:

* Unexpressed skin-only negative controls — **`KRT14` (0 counts in PV CD8⁺ T cells)**, **`MITF` (40 counts)**, and **`EDNRB` (2 counts)** — triggered strong predicted downregulation of `-PRF1`, `-NKG7`, `-GNLY`, `-GZMA`, and `-GZMB` (`TRM_CYTOTOXIC_MODULE LFC = -0.190, -0.163, -0.114`).
* Because the `jurkat` Perturb-seq decoder was trained on a non-cytotoxic CD4⁺ leukemia line, feeding high-`PRF1`/high-`GZMB` primary CD8⁺ T cells produces a **lineage-regression artifact** toward Jurkat's baseline for arbitrary perturbations, inflating false-positive suppression scores for any gene that emits a full residual list.
* Against the 4 expression-matched T-cell controls (`ACTN4`, `MDH1`, `TALDO1`, `GSTO1`), AUROC reached `0.688` ($p = 0.166$), still short of the pre-registered `0.75` / $p < 0.05$ bar.

Without pre-registered unexpressed-gene negative controls, exploratory targets like `ITGAE` (`-0.295`), `IRF1` (`-0.167`), `PTPN22` (`-0.157`), and `SYK` (`-0.149`) would have been falsely promoted. Recording and publishing this catch protects the initiative's scientific credibility.
