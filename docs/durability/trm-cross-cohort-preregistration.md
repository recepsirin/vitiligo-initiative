# Pre-Registration: Cross-Cohort Validation of Sealed $S_{\text{TRM}}$ Across 1 mm Punch Biopsies and Independent Human Bulk Skin Cohorts

**The Vitiligo Initiative | Outcome 3: Last (Durability)**  
**Document ID:** `PREREG-TRM-CROSSCOHORT-2026-V1`  
**Date:** 2026-12-06  
**Governing Scope:** Translational feasibility gate for Roadmap Item 3.5 ([`docs/durability/maintenance-trial-concept.md`](maintenance-trial-concept.md)) and Roadmap Item 3.6 ([`docs/durability/trm-signature-preregistration.md`](trm-signature-preregistration.md); sealed hypothesis `trm-il15-relapse`, seal `2c102804`).

---

## 1. Motivation & Blinding Attestation

The 17-gene Tissue-Resident Memory T-cell Relapse Index ($S_{\text{TRM}}$) implemented in [`src/vitiligo/models/trm_score.py`](../../src/vitiligo/models/trm_score.py) was derived from epidermal suction-blister single-cell RNA-seq (`GSE203262`, 6 patients) cross-referenced to mouse skin-clonotypic $T_{\text{RM}}$ scRNA-seq (`GSE169238`). While sealed for prospective post-withdrawal relapse prediction, **$S_{\text{TRM}}$ has never been evaluated out-of-sample on independent human bulk skin biopsies** — and in particular has never been tested on **1 mm stitchless punch biopsies (`GSE311770`, 105 samples)**, the exact minimally invasive sampling protocol proposed for the stop-or-step-down maintenance trial (`docs/durability/maintenance-trial-concept.md`).

Two concrete translational risks must be tested before committing clinical biopsy protocols to the sealed formula:
1. **Assay sensitivity in 1 mm punch biopsies:** Whether low-abundance $T_{\text{RM}}$ transcripts (`CD8A`, `CD8B`, `ITGAE`, `CXCR6`, `GZMB`, `PRF1`, `IL2RB`, `IL15RA`, `CXCL9`, `CXCL10`, `CD69`) are reliably detected above zero in 1 mm bulk RNA-seq libraries (~1.5M–6.6M total gene counts).
2. **Epidermal-to-whole-skin domain shift:** `GSE203262` sampled epidermal suction-blister roofs where circulating/egress markers (`S1PR1`, `CCR7`) were 0.0% detected. Whole-skin punch biopsies include dermis and dermal microvasculature (endothelial cells constitutively express `S1PR1`), which could shift the circulating subtraction term $\log_2(1 + \bar{E}_{\text{circ}})$ or expose arithmetic-mean dominance by single high-abundance genes.

**Blinding attestation:** Prior to sealing this document, only sample titles, group/pairing label counts, library total read counts, global expression quantiles across all ~17,000–42,000 genes, and binary presence/absence of the 17 gene symbols in each platform index were inspected. **Zero** expression values of any of the 17 $S_{\text{TRM}}$ genes and **zero** $S_{\text{TRM}}$ scores were computed or viewed in `GSE311770`, `GSE65127`, `GSE75819`, or `GSE53146`.

---

## 2. Locked Primary Score Formula (Unmodified)

The primary score is the exact unmodified `compute_trm_score()` from [`src/vitiligo/models/trm_score.py`](../../src/vitiligo/models/trm_score.py):

- **Core $T_{\text{RM}}$ retention & effector panel ($G_{\text{TRM}}^{+}$, 11 genes):** `CD8A`, `CD8B`, `ITGAE`, `CD69`, `CXCR6`, `IL2RB`, `IL15RA`, `GZMB`, `PRF1`, `CXCL9`, `CXCL10`
- **Circulating & egress panel ($G_{\text{circ}}^{-}$, 3 genes):** `CCR7`, `SELL`, `S1PR1`
- **Housekeeping normalizers ($G_{\text{norm}}$, 3 genes):** `ACTB`, `GAPDH`, `RPLP0`

For each sample with non-negative linear-scale expression $E(g)$:

$$\bar{E}_{\text{TRM}} = \frac{1}{|G_{\text{TRM}}^{+} \cap \mathcal{G}|}\sum_{g \in G_{\text{TRM}}^{+} \cap \mathcal{G}} E(g), \quad \bar{E}_{\text{circ}} = \frac{1}{|G_{\text{circ}}^{-} \cap \mathcal{G}|}\sum_{g \in G_{\text{circ}}^{-} \cap \mathcal{G}} E(g), \quad \bar{E}_{\text{norm}} = \frac{1}{|G_{\text{norm}} \cap \mathcal{G}|}\sum_{g \in G_{\text{norm}} \cap \mathcal{G}} E(g)$$

$$S_{\text{raw}} = \log_2(1 + \bar{E}_{\text{TRM}}) - \log_2(1 + \bar{E}_{\text{circ}}), \qquad S_{\text{TRM}} = \frac{S_{\text{raw}}}{\max(\log_2(1 + \bar{E}_{\text{norm}}), 10^{-6})}$$

No weights, gene memberships, or scaling constants in `compute_trm_score()` may be altered for the primary evaluation.

---

## 3. Locked Cohorts, Sample Parsing, Pairing, and Input Normalization

All four independent human bulk skin cohorts are loaded via [`src/vitiligo/sources/geo_expression.py`](../../src/vitiligo/sources/geo_expression.py) from the local GEO cache (`data/geo/`):

| Cohort | Platform / Protocol | Samples ($N$) | Panel Genes Present | Locked Group Regex Rules | Locked Within-Patient Pair Regex | Locked Input Normalization $E(g)$ |
|---|---|---:|---|---|---|---|
| **`GSE311770`** (Primary 1 mm biopsy feasibility) | 1 mm stitchless punch biopsy bulk RNA-seq (RSEM counts) | 105 | 17/17 (`11/11` core, `3/3` circ, `3/3` HK) | `healthy`: `(?i)control\|controle` ($n=27$, incl. `23_Controle_15_gezond_G3`); `lesional`: `_lesioneel` ($n=24$); `perilesional`: `_perilesioneel` ($n=27$); `unaffected`: `_gezond` excluding `healthy` ($n=27$) | `(VP_\d+(?:_\d+)?(?:_X)?)` — 24 LS–NL pairs, 26 PL–NL pairs, 23 LS–PL pairs (23 complete triads) | Counts Per Million: $E(g) = \frac{\text{count}_g}{\sum_{k} \text{count}_k} \times 10^6$ over all HGNC-mapped genes |
| **`GSE65127`** (Regazzetti 2015) | Affymetrix GPL570 microarray | 40 | 17/17 (`11/11` core, `3/3` circ, `3/3` HK) | `healthy`: `^Healthy` ($n=10$); `lesional`: `^Lesional` ($n=10$); `perilesional`: `^Peri-Lesional` ($n=10$); `unaffected`: `^Non Lesional` ($n=10$) | `\[(\d+)_` — 10 LS–NL pairs, 10 PL–NL pairs, 10 LS–PL pairs | Matrix is already $\log_2$ RMA-normalized (global range `1.54–14.51`); back-transform to linear scale $E(g) = 2^{x_g}$ |
| **`GSE75819`** (Singh 2017) | Illumina HumanWG-6 v3 GPL6884 microarray | 30 | 17/17 (`11/11` core, `3/3` circ, `3/3` HK) | `lesional`: `V$` ($n=15$); `unaffected`: `N$` ($n=15$) | `^(VD\d+)` — 15 LS–NL pairs | Linear background-subtracted intensity (global range `-27.91` to `39,890.75`); floor negative background at zero: $E(g) = \max(x_g, 0.0)$ |
| **`GSE53146`** (Rashighi 2014) | Illumina HT-12 v4 GPL10558 microarray | 10 | 16/17 (`10/11` core — `IL15RA` absent; `3/3` circ; `3/3` HK) | `lesional`: `^Vitiligo` ($n=5$); `healthy`: `^Control` ($n=5$) | Unpaired | Strictly positive linear intensity (global range `67.96` to `71,046.1`); $E(g) = \max(x_g, 0.0)$ |

---

## 4. Primary Pre-Registered Hypotheses & Pass/Fail Gates

All primary directional tests are **one-sided** ($H_1$: higher $S_{\text{TRM}}$ in lesional or perilesional vitiligo skin than in unaffected or healthy control skin):

### H1 — 1 mm Punch Biopsy Assay Feasibility (`GSE311770`)
- **H1a (Transcriptomic detection in 1 mm punches):** At least `10 of 11` core $T_{\text{RM}}$ genes exhibit median $\text{CPM} \ge 1.0$ in lesional or perilesional 1 mm biopsies, AND at least `90%` of lesional/perilesional samples detect $\ge 9$ of 11 core genes at $\text{CPM} > 0$.
- **H1b (Paired Lesional > Unaffected):** Exact/asymptotic one-sided paired Wilcoxon signed-rank test across $n = 24$ LS–NL pairs yields $p < 0.05$ with paired Hedges' $g_z > 0$.
- **H1c (Paired Perilesional > Unaffected — active margin):** One-sided paired Wilcoxon signed-rank test across $n = 26$ PL–NL pairs yields $p < 0.05$ with paired Hedges' $g_z > 0$.
- **H1d (Unpaired Lesional > Healthy Controls):** One-sided Mann-Whitney $U$ test across 24 lesional vs 27 healthy biopsies yields $p < 0.05$ and $\text{AUROC} > 0.50$.

### H2 — Cross-Cohort Generalization Across 4 Independent Bulk Cohorts
Seven pre-registered primary contrasts are evaluated:
1. `GSE311770` paired LS vs NL ($n = 24$ pairs) — primary cohort contrast
2. `GSE311770` paired PL vs NL ($n = 26$ pairs)
3. `GSE311770` unpaired LS vs HC ($24$ vs $27$)
4. `GSE65127` paired LS vs NL ($n = 10$ pairs) — primary cohort contrast
5. `GSE65127` paired PL vs NL ($n = 10$ pairs)
6. `GSE75819` paired LS vs NL ($n = 15$ pairs) — primary cohort contrast
7. `GSE53146` unpaired LS vs HC ($5$ vs $5$) — primary cohort contrast

To avoid double-counting samples within a study, the **cross-cohort meta-analysis** uses exactly **one primary contrast per independent cohort** (contrasts 1, 4, 6, and 7):
- **Stouffer combined one-sided $Z$-test** across the 4 independent cohort one-sided $p$-values (clipping $p$ at $10^{-15}$ and $1 - 10^{-15}$ to avoid infinite $Z$).
- **Effect-size summary:** Paired Hedges' $g_z$ (for paired contrasts) and unpaired Hedges' $g$ (for unpaired contrasts), plus exact AUROC (unpaired) and fraction of pairs with $\Delta S_{\text{TRM}} > 0$ (paired).

### Decision Rule
- **Full Pass (Sealed $S_{\text{TRM}}$ Validated for 1 mm Bulk Biopsies):**
  1. **H1a passes** (1 mm transcript detection feasibility confirmed), AND
  2. **Both H1b and H1c pass** ($p < 0.05$ one-sided in `GSE311770` paired LS–NL and PL–NL), AND
  3. **At least 3 of 4 independent cohorts** show positive directional effect (Hedges' $g > 0$) on their primary contrast, AND
  4. **Stouffer cross-cohort combined one-sided $p < 0.01$**.
- **Domain-Shift / Partial Outcome:** If H1a passes but sealed $S_{\text{TRM}}$ fails H1b, H1c, or the cross-cohort gate, sealed $S_{\text{TRM}}$ is **not modified retroactively**; instead, the pre-registered secondary diagnostic analyses below identify the exact biological or mathematical driver (e.g., dermal `S1PR1` endothelial inflation vs arithmetic-mean dominance) to inform whether clinical trials should retain epidermal suction blisters or pre-register a separate bulk-adapted `v2` signature.
- **Assay Failure:** If H1a fails, 1 mm punch biopsy RNA-seq at ~4M reads is underpowered for the 11-gene core panel and deeper sequencing, targeted qPCR/NanoString, or suction-blister sampling is required.

---

## 5. Pre-Registered Secondary & Diagnostic Analyses (Non-Decisive)

These diagnostics are locked in advance to make failure modes interpretable, and **cannot override** the primary pass/fail gate above:
1. **Sub-component decomposition:** Report $\log_2(1 + \bar{E}_{\text{TRM}})$, $\log_2(1 + \bar{E}_{\text{circ}})$, and $\log_2(1 + \bar{E}_{\text{norm}})$ separately for every contrast, testing whether circulating/egress elevation (specifically vascular endothelial `S1PR1` in whole-skin biopsies) dampens or inverts $S_{\text{TRM}}$.
2. **Per-gene 1 mm biopsy feasibility table (`GSE311770`):** Median CPM, proportion of samples with $\text{CPM} > 0$ and $\text{CPM} \ge 1.0$, paired $\log_2$ fold-change (`log2((CPM_case + 0.5) / (CPM_ctrl + 0.5))`), and one-sided paired Wilcoxon $p$-value for each of the 17 panel genes (LS vs NL and PL vs NL).
3. **Pre-specified sensitivity scores (diagnostic only, never replacing sealed $S_{\text{TRM}}$):**
   - $S_{\text{core}}$: core-only housekeeping-normalized score $\log_2(1 + \bar{E}_{\text{TRM}}) / \max(\log_2(1 + \bar{E}_{\text{norm}}), 10^{-6})$ (removes dermal `S1PR1`/`SELL`/`CCR7` subtraction).
   - $S_{\text{geom}}$: geometric/log-mean balanced score $\left(\frac{1}{|G_{\text{TRM}}^+|} \sum \log_2(1 + E_g) - \frac{1}{|G_{\text{circ}}^-|} \sum \log_2(1 + E_g)\right) / \max\left(\frac{1}{|G_{\text{norm}}|} \sum \log_2(1 + E_g), 10^{-6}\right)$ (prevents single high-abundance genes from dominating arithmetic means).
   - $S_{\text{core,geom}}$: geometric/log-mean core-only score $\frac{1}{|G_{\text{TRM}}^+|} \sum \log_2(1 + E_g) / \max\left(\frac{1}{|G_{\text{norm}}|} \sum \log_2(1 + E_g), 10^{-6}\right)$.
4. **Positive-control lesion integrity check:** Mean $\log_2(1 + E_g)$ across the 5 melanocyte pigment genes (`TYR`, `TYRP1`, `DCT`, `PMEL`, `MLANA`) to verify every cohort cleanly captures depigmentation (expected sharply lower in lesional skin vs unaffected/healthy controls).
5. **Lesional vs Perilesional spatial gradient (`GSE311770` $n = 23$ pairs, `GSE65127` $n = 10$ pairs):** Two-sided paired Wilcoxon comparison of $S_{\text{TRM}}(\text{PL})$ vs $S_{\text{TRM}}(\text{LS})$ to inspect whether the active advancing border carries higher $T_{\text{RM}}$/chemokine load than established central lesions.

---

## 6. Scope Boundary (What This Validation Does Not Test)

Cross-cohort bulk skin validation tests **biological construct validity** (whether $S_{\text{TRM}}$ distinguishes diseased/margin skin from unaffected and healthy skin across independent cohorts and platforms) and **1 mm punch biopsy assay feasibility**. It does **not** test whether $S_{\text{TRM}}$ measured in *repigmented skin at treatment withdrawal* predicts clinical relapse within 52 weeks. That prospective clinical test remains governed exclusively by `PREREG-TRM-2026-V1` and seal `2c102804`.

---

## Amendments

None yet.
