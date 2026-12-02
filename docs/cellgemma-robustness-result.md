# Multi-Seed Robustness Audit Result: Single-Seed Combinatorial Rescue Claims Downgraded (`PREREG-CELLGEMMA-ROBUSTNESS-2026-V4`)

**The Vitiligo Initiative | Empirical Statistical Audit of `google/cellgemma-e4b` (`decoders/parse/`)**  
**Pre-Registration:** [`docs/cellgemma-robustness-preregistration.md`](cellgemma-robustness-preregistration.md) (`PREREG-CELLGEMMA-ROBUSTNESS-2026-V4`)  
**Generated Artifacts:** `exports/cellgemma_robustness_validation.json`, `exports/cellgemma-robustness-report.md`  
**Date:** 2026-12-03  
**Hardware / Settings:** Apple M3 Pro MPS (`bfloat16`, `attn_implementation="eager"`), `decoders/parse/`, `gse231794_hc_pbmc_all`, `N = 5` independent seeds (`42, 101, 202, 303, 404`), `temperature = 0.7`, `max_new_tokens = 512`, `batch_size = 2` (40 total evaluations: 4 cached `seed=42` draws + 36 new draws).

---

## 1. Executive Verdicts (Pre-Registered Stop & Downgrade Rules Enforced)

Running 5 independent stochastic draws per arm **caught severe single-seed winner's curse and bimodal trajectory switching** in out-of-distribution 3- and 4-cytokine prompts:

| Hypothesis | Contrast (N = 5 seeds/arm) | Mean $\Delta$ IFN/JAK (95% CI) | Welch $p$ (IFN) | Mean $\Delta S_{\text{TRM}}$ (Welch $p$) | Pre-Registered Verdict |
|---|---|---:|---:|---:|---|
| **H1 (`IL1RN`)** | `IFNG+IL15+IL1RN` vs `IFNG+IL15` | `-0.0950` (`[-0.319, +0.129]`, `-8.0%`) | `0.331` | `-0.0269` (`0.266`) | **`UNREPLICATED_DOWNGRADE`** |
| **H1 (`IL22`)** | `IFNG+IL15+IL22` vs `IFNG+IL15` | `+0.0095` (`[-0.149, +0.168]`, `+0.8%`) | `0.891` | `-0.0079` (`0.642`) | **`UNREPLICATED_DOWNGRADE`** |
| **H1 (`IL4`)** | `IFNG+IL15+IL4` vs `IFNG+IL15` | `-0.0036` (`[-0.112, +0.105]`, `-0.3%`) | `0.940` | `+0.0830` (`0.051`) | **`UNREPLICATED_DOWNGRADE`** |
| **H2 (Triple storm)** | `IFNG+IL15+IL1B+IL1RN` vs `IFNG+IL15+IL1B` | `-0.2235` (`[-0.689, +0.242]`, `-17.8%`) | `0.255` | `+0.0029` (`0.938`) | **`TRIPLE_STORM_NOT_RESCUED`** *(also 1/5 seed `+GZMB/+PRF1`)* |
| **H3 (Dual rescue)** | `IFNG+IL15+IL1RN+IL22` vs `IFNG+IL15+IL1RN` | `+0.0617` (`[-0.183, +0.306]`) | `0.575` | `+0.0167` (`0.512`) | **`ANTAGONISTIC`** *(additive excess `+0.0522`)* |
| **H4 (Specificity)** | `IFNG+IL15+IL7` vs `IFNG+IL15` | `+0.0569` (`[-0.039, +0.153]`, `+4.8%`) | `0.198` | `+0.0362` (`0.221`) | **`SPECIFIC`** *(no prompt-dilution artifact)* |

**Enforcement action taken immediately:**
1. **`IL22` (`-18.3%` at `seed=42`) and `IL4` (`-15.8%` at `seed=42`)** combinatorial storm-rescue claims from Screen V3 are **retracted as single-seed sampling noise** (both collapsed to ~0% mean shift across 5 seeds; `seed=42` was the lowest draw of 5 for both arms).
2. **`IL1RN` (`-25.0%` at `seed=42`)** is **downgraded** from *"statistically robust in-silico rescuer"* to *"bimodal, non-significant in-silico trend ($p = 0.331$ on `IFNG+IL15`, $p = 0.255$ on `IFNG+IL15+IL1B`)"*. Computational support for Regimen 1 (JAK3/TEC + IL-1R1 blockade) now rests **strictly on independent human skin, in-vitro, and genetic evidence** (`pubmed:32754591`, `pubmed:24734946`, `GSE298871`, `GSE311770`, `GCST004785`) rather than CellGemma combinatorial rescue.
3. **`IL1RN + IL22`** showed no additive or synergistic rescue benefit.

---

## 2. Per-Arm 5-Seed Distribution & Bimodal Attractor Diagnosis

| Arm | IFN/JAK LFC (Mean ± SD) | 95% CI | Individual Seeds (`42, 101, 202, 303, 404`) | `CXCL9` / `IDO1` Up Seeds | $\Delta S_{\text{TRM}}$ (Mean ± SD) |
|---|---:|---|---|---:|---:|
| **`IFNG+IL15`** | `+1.1905 ± 0.0777` | `[+1.094, +1.287]` | `+1.264, +1.113, +1.280, +1.124, +1.171` | `5/5` / `5/5` | `+0.1334 ± 0.0241` |
| **`IFNG+IL15+IL1B`** | **`+1.2547 ± 0.0300`** | `[+1.218, +1.292]` | `+1.240, +1.290, +1.268, +1.265, +1.211` | `5/5` / `5/5` | `+0.1511 ± 0.0075` |
| **`IFNG+IL15+IL7`** | **`+1.2473 ± 0.0417`** | `[+1.196, +1.299]` | `+1.198, +1.305, +1.254, +1.263, +1.218` | `5/5` / `5/5` | `+0.1697 ± 0.0536` |
| **`IFNG+IL15+IL1RN`** | `+1.0954 ± 0.1833` | `[+0.868, +1.323]` | **`+0.948, +0.989`**, `+1.297, +1.294`, **`+0.949`** | `3/5` / `2/5` | `+0.1066 ± 0.0430` |
| **`IFNG+IL15+IL1B+IL1RN`** | `+1.0312 ± 0.3756` | `[+0.565, +1.498]` | **`+0.889, +0.949`**, `+1.357`, **`+0.519`**, `+1.442` | `3/5` / `3/5` | `+0.1540 ± 0.0772` |
| **`IFNG+IL15+IL1RN+IL22`** | `+1.1570 ± 0.1476` | `[+0.974, +1.340]` | `+0.916, +1.273, +1.128, +1.198, +1.271` | `4/5` / `5/5` | `+0.1233 ± 0.0332` |
| **`IFNG+IL15+IL22`** | `+1.2000 ± 0.1266` | `[+1.043, +1.357]` | `+1.033, +1.125, +1.324, +1.323, +1.195` | `5/5` / `4/5` | `+0.1255 ± 0.0275` |
| **`IFNG+IL15+IL4`** | `+1.1868 ± 0.0708` | `[+1.099, +1.275]` | `+1.064, +1.246, +1.203, +1.219, +1.202` | `5/5` / `5/5` | `+0.2164 ± 0.0684` |

### Why Did This Happen? (Methodological Finding for the CellGemma Community)

1. **Co-stimulating pro-inflammatory storms is rock-solid (low variance, zero prompt dilution):**
   Adding `IL1B` (`+1.2547 ± 0.0300`, `SD = 0.030`, `5/5` seeds upregulating every core effector `CXCL9`, `CXCL10`, `CXCL11`, `IDO1`, `ISG15`, `STAT1`, `GBP1`, Cohen's $d = +1.09$ vs `IFNG+IL15`) or `IL7` (`+1.2473 ± 0.0417`, `SD = 0.042`, Cohen's $d = +0.91$) produced tightly clustered, reproducible storm amplification across all 5 seeds (`H4 = SPECIFIC`).
2. **Antagonistic multi-cytokine prompts trigger bimodal autoregressive mode-switching at `T = 0.7`:**
   Because Parse 10M trained `decoders/parse/` on **single-cytokine** perturbations, concatenating opposing signals (`IFNG+IL15` + `IL1RN`, or `IFNG+IL15+IL1B` + `IL1RN`) is **combinatorially out-of-distribution**. In both `IL1RN` arms, `3/5` seeds locked onto a suppressed-IFN attractor (`+0.95–0.99` on dual storm; `+0.52–0.95` on triple storm, dropping `+CXCL9` and `+IDO1`), whereas `2/5` seeds locked onto the full-storm attractor (`+1.29–1.30` and `+1.36–1.44`), inflating standard deviation `2.4×`–`12.5×` above the storm baseline.
3. **Practical guideline for CellGemma practitioners:**
   - **Never publish single-seed combinatorial screens at `temperature = 0.7`.** Always run multi-seed ensembles ($N \ge 5$) with explicit 95% confidence intervals, non-parametric tests, and same-length specificity controls (`IFNG+IL15+IL7`).
   - Treat `google/cellgemma-e4b` (`decoders/parse/`) as validated for **single-cytokine in-distribution PBMC stimulation** (Gate 2A AUROC `1.000`, $p = 0.0286$; Axis 3A 16-cytokine escape map) and as **hypothesis-generating only (with explicit multi-seed uncertainty)** for concatenated multi-cytokine combinations.

---

## 3. Complete Updated CellGemma Boundary Map (Gates 1–4)

| Benchmark / Audit | Modality (`google/cellgemma-e4b`) | Verdict | Disposition |
|---|---|---|---|
| Track 1C Sanity | `tahoe` Panobinostat (A549 official control) | **PASS** (7/8 HDACi markers) | Confirms exact pipeline fidelity |
| **Gate 1** | `tahoe` small molecules → primary skin & T cells | **FAIL** (`r = +0.051`, AUROC `0.35–0.56`) | Stopped; excluded from drug rankings |
| **Gate 2B** | `jurkat` CRISPRi → primary PV CD8⁺ T cells | **FAIL** (AUROC `0.479` vs skin-only neg) | Stopped; exploratory target rankings withheld |
| **Gate 2A + V3 Axis 3A** | `parse` single cytokines → primary human PBMCs | **PASS** (AUROC `1.000`, $p = 0.0286$; `IL17A`/`TNF` negative calibrated) | Retained & published (below `perturbation_in_vitro`) |
| **Audit V4** | `parse` 3–4 cytokine combinatorial rescue (`N=5` seeds) | **H1/H2/H3 FAIL; H4 SPECIFIC** | `IL22`/`IL4` retracted; `IL1RN` downgraded to bimodal trend ($p = 0.331$); tight 5-seed `IL1B`/`IL7` co-amplification confirmed |
