# Pre-Registration: Follicular Melanocyte Stem-Cell Reservoir Signature ($S_{\text{McSC}}$) and Cross-Cohort 1 mm Biopsy Feasibility

**The Vitiligo Initiative | Outcome 2: Restore Pigment (Repigmentation)**  
**Document ID:** `PREREG-MCSC-2026-V1`  
**Date:** 2026-12-06  
**Hypothesis ID:** [`follicular-reservoir-limits-repigmentation`](../mechanisms/README.md)  
**Governing Documents:** [`docs/roadmap.md`](../roadmap.md) (Roadmap Item 2.1), [`docs/repigmentation/README.md`](README.md), [`curation/mechanisms.json`](../../curation/mechanisms.json)

---

## 1. Scientific Rationale & Blinding Attestation

Immunosuppressive therapies (topical ruxolitinib, oral JAK inhibitors) suppress the IFN-$\gamma$ / $T_{\text{RM}}$ autoimmune attack, yet whole-body and acral repigmentation lags far behind facial repigmentation (`T-VASI50` `9.0%–21.5%` across Phase 3 oral JAK trials). Mechanistic hypothesis `follicular-reservoir-limits-repigmentation` states that where the hair-follicle bulge melanocyte stem-cell (McSC) reservoir is absent or unmobilized, stopping autoimmunity is insufficient to restore pigment.

`curation/mechanisms.json` specifies deriving a quantitative follicular-reservoir score from `GSE150954` (laser-captured human hair-follicle bulge melanocyte and keratinocyte precursors from untreated vs NB-UVB-repigmenting vitiligo skin; Goldstein et al.), fixing its genes and direction in advance, comparing it against a mature epidermal melanocyte differentiation score (Competing Explanation #2), checking it against `GSE256271` as a first check only, and verifying assay feasibility in 1 mm stitchless punch biopsies (`GSE311770`) and independent bulk skin cohorts before prospective clinical trial use.

**Blinding attestation:** Prior to sealing this document, the score genes and formula were derived exclusively from `GSE150954` (`MCBG` and `KCBG` tables). For all five target validation cohorts (`GSE256271`, `GSE311770`, `GSE65127`, `GSE75819`, `GSE53146`), only binary presence/absence of the gene symbols in each platform index was verified (`12/12` core genes, `4/4` differentiation comparator genes, and `3/3` housekeeping genes present in all five cohorts). **Zero** expression values for any $S_{\text{McSC}}$ gene and **zero** $S_{\text{McSC}}$ scores were computed or inspected in any validation cohort prior to sealing.

---

## 2. Derivation from `GSE150954` and Locked Mathematical Formula

### A. Core Follicular Bulge Precursor & Mobilization Panel ($G_{\text{McSC}}^{+}$, 12 genes)
Selected from canonical human hair-follicle bulge McSC identity, survival, and `GSE150954` NB-UVB mobilization pathways (WNT/$\beta$-catenin, endothelin, EMT/migration, RHO-GTPase, and KCTD10) that show concordant upregulation in `GSE150954` laser-captured bulge melanocyte precursors (`MCBG`) and/or keratinocyte bulge niche (`KCBG`):

1. `DCT` — Dopachrome tautomerase (canonical amelanotic bulge McSC marker; `MCBG` $1.96\times$, `KCBG` $1.77\times$)
2. `PAX3` — Neural-crest / McSC lineage factor (`MCBG` $4.82\times$, `KCBG` $2.15\times$)
3. `MITF` — Master melanocyte lineage transcription factor (`MCBG` $1.61\times$, `KCBG` $2.31\times$, $p = 0.058$)
4. `KIT` — c-KIT stem-cell factor receptor (`MCBG` $1.74\times$, `KCBG` $1.79\times$)
5. `SOX10` — Melanoblast / McSC lineage survival factor (`MCBG` $1.24\times$, `KCBG` $3.36\times$)
6. `KCTD10` — Headline `GSE150954` bulge mobilization regulator (`MCBG` $9.69\times$, $p = 0.00119$)
7. `CTNNB1` — $\beta$-catenin WNT effector (`MCBG` $1.95\times$, $p = 0.0199$)
8. `EDNRB` — Endothelin receptor B (`MCBG` $2.56\times$, $p = 0.0508$; `KCBG` $5.84\times$, $p = 0.0317$)
9. `SNAI2` — Slug migration/mobilization transcription factor (`MCBG` $1.56\times$; `KCBG` $2.62\times$, $p = 0.0170$)
10. `LGR5` — Hair-follicle bulge stem-cell niche marker (`MCBG` $3.06\times$, $p = 0.0443$; `KCBG` $2.71\times$, $p = 0.0657$)
11. `RHOA` — Headline `GSE150954` RHO-GTPase motility axis (`MCBG` $1.36\times$; `KCBG` $2.40\times$, $p = 0.00228$)
12. `SOX9` — Outer root sheath / bulge niche regulator (`MCBG` $1.13\times$; `KCBG` $1.92\times$, $p = 0.0126$)

### B. Mature Epidermal Melanocyte Differentiation Comparator ($G_{\text{mel}}$, 4 genes)
Explicitly separated from $G_{\text{McSC}}^{+}$ to distinguish follicular precursor reserve from mature epidermal melanogenesis (Competing Explanation #2 of `follicular-reservoir-limits-repigmentation`):
- `TYR`, `TYRP1`, `PMEL`, `MLANA`

### C. Housekeeping Normalizers ($G_{\text{norm}}$, 3 genes)
Identical to `PREREG-TRM-2026-V1`:
- `ACTB`, `GAPDH`, `RPLP0`

### D. Balanced Geometric / Log-Mean Formula (Locked)
To avoid single high-abundance genes dominating an arithmetic mean and avoid dermal subtraction confounding (lessons from `PREREG-TRM-CROSSCOHORT-2026-V1`), for any sample with non-negative linear expression $E(g)$ (CPM, FPKM, TPM, normalized counts, or linearized microarray intensity):

$$S_{\text{McSC}} = \frac{\frac{1}{|G_{\text{McSC}}^{+} \cap \mathcal{G}|} \sum_{g \in G_{\text{McSC}}^{+} \cap \mathcal{G}} \log_2(1 + \max(E(g), 0))}{\max\!\left(\frac{1}{|G_{\text{norm}} \cap \mathcal{G}|} \sum_{h \in G_{\text{norm}} \cap \mathcal{G}} \log_2(1 + \max(E(h), 0)),\ \epsilon\right)}$$

$$S_{\text{mel\_diff}} = \frac{\frac{1}{|G_{\text{mel}} \cap \mathcal{G}|} \sum_{g \in G_{\text{mel}} \cap \mathcal{G}} \log_2(1 + \max(E(g), 0))}{\max\!\left(\frac{1}{|G_{\text{norm}} \cap \mathcal{G}|} \sum_{h \in G_{\text{norm}} \cap \mathcal{G}} \log_2(1 + \max(E(h), 0)),\ \epsilon\right)}$$

where $\epsilon = 10^{-6}$.

### E. In-Sample Derivation Benchmark (`GSE150954`)
- **`MCBG` (6 untreated vs 6 NB-UVB repigmenting):** $S_{\text{McSC}}$ median `0.7281 → 0.7755`, **$\text{AUROC} = 0.833$**, one-sided Mann-Whitney $p = 0.0325$, **`4/4`** paired patients (`1, 2, 7, 8`) higher under NB-UVB (vs $S_{\text{mel\_diff}}$ $\text{AUROC} = 0.778$, $p = 0.0660$, `3/4` pairs).
- **`KCBG` (6 untreated vs 6 NB-UVB repigmenting):** $S_{\text{McSC}}$ median `0.5096 → 0.6439`, **$\text{AUROC} = 0.861$**, one-sided Mann-Whitney $p = 0.0206$, **`4/4`** paired patients higher under NB-UVB (vs $S_{\text{mel\_diff}}$ $\text{AUROC} = 0.667$, $p = 0.197$).

---

## 3. Locked Validation Cohorts & Input Normalization

| Cohort | Role | Samples ($N$) | Locked Scale Normalization $E(g)$ |
|---|---|---:|---|
| **`GSE311770`** | Primary 1 mm punch biopsy detection feasibility + bulk depletion + spatial gradient | 105 (`24` LS, `27` PL, `27` NL, `27` HC) | CPM over all HGNC-mapped RSEM counts (same locked regex/pairing as `PREREG-TRM-CROSSCOHORT-2026-V1`) |
| **`GSE65127`** | Independent bulk microarray construct validity + spatial gradient | 40 (`10` LS, `10` PL, `10` NL, `10` HC) | Linearize $\log_2$ RMA values: $E(g) = 2^{x_g}$ |
| **`GSE75819`** | Independent paired bulk microarray construct validity | 30 (`15` paired LS–NL) | Floor negative background at zero: $E(g) = \max(x_g, 0)$ |
| **`GSE53146`** | Independent unpaired bulk microarray construct validity | 10 (`5` LS vs `5` HC) | Strictly positive linear intensity: $E(g) = \max(x_g, 0)$ |
| **`GSE256271`** | First check only (paired NB-UVB responding vs non-responding FFPE scrapes; NOT an independent prospective test) | 8 (`4` paired Resp vs Non-Resp) | Normalized TempO-Seq counts from `GSE256271_deseq_table_Normalized_all_IE_Final.csv.gz` (`max(x_g, 0)`) |

---

## 4. Pre-Registered Hypotheses & Pass/Fail Gates

### F1 — 1 mm Stitchless Punch Biopsy Detection Feasibility (`GSE311770`)
- **F1a (Assay sensitivity gate):** At least `10 of 12` $S_{\text{McSC}}$ genes exhibit median $\text{CPM} \ge 1.0$ across lesional or perilesional 1 mm punch biopsies (`GSE311770`), AND at least `90%` of lesional/perilesional samples (`n = 51`) detect $\ge 10$ of 12 $S_{\text{McSC}}$ genes at $\text{CPM} > 0$.

### F2 — Cross-Cohort Construct Validity (Lesional Depletion Across 4 Bulk Cohorts)
One-sided directional tests ($H_1$: $S_{\text{McSC}}(\text{LS}) < S_{\text{McSC}}(\text{control})$):
1. `GSE311770` paired LS < NL (`n = 24` pairs, paired Wilcoxon) — primary cohort contrast
2. `GSE311770` unpaired LS < HC (`24 vs 27`, Mann-Whitney U)
3. `GSE65127` paired LS < NL (`n = 10` pairs) — primary cohort contrast
4. `GSE75819` paired LS < NL (`n = 15` pairs) — primary cohort contrast
5. `GSE53146` unpaired LS < HC (`5 vs 5`) — primary cohort contrast

- **Construct validity gate:** At least `3 of 4` independent cohorts show negative effect size (Hedges' $g < 0$, LS < control) on their primary contrast (contrasts 1, 3, 4, 5), AND Stouffer combined one-sided $p < 0.01$.

### F3 — Perilesional Margin Spatial Gradient (`GSE311770` $n = 23$ triads, `GSE65127` $n = 10$ triads)
- Two-sided paired Wilcoxon comparing perilesional vs central lesional skin ($S_{\text{McSC}}(\text{PL})$ vs $S_{\text{McSC}}(\text{LS})$) and $S_{\text{mel\_diff}}(\text{PL})$ vs $S_{\text{mel\_diff}}(\text{LS})$.

### F4 — First Check on Paired NB-UVB Responders vs Non-Responders (`GSE256271`, $n = 4$ pairs)
- One-sided paired Wilcoxon ($H_1$: $S_{\text{McSC}}(\text{Responding}) > S_{\text{McSC}}(\text{Non-Responding})$) plus pair concordance (`n_pos / 4`) and paired Hedges' $g_z$, evaluated alongside $S_{\text{mel\_diff}}$ and per-gene zero-count diagnostics. Because $n = 4$ pairs has a minimum possible exact one-sided Wilcoxon $p = 0.0625$ and `GSE256271` exhibits FFPE TempO-Seq zero-inflation, F4 is explicitly recorded as an exploratory first check and does **not** gate bulk assay readiness.

### Overall Decision Gate (1 mm Bulk Assay Readiness for Prospective Trials)
- **Full Pass (`MCSC_1MM_BULK_READY`):** F1a passes, `GSE311770` paired LS < NL reaches one-sided $p < 0.05$ ($g_z < 0$), at least `3 of 4` independent cohorts show LS < control ($g < 0$), AND Stouffer combined one-sided $p < 0.01$.
- **Partial / Diagnostic Outcome:** If F1a passes (1 mm punches detect the bulge panel) but bulk depletion fails F2 (e.g., because ubiquitous keratinocyte/stromal expression of `CTNNB1`/`RHOA`/`SOX9`/`KCTD10` masks McSC-specific depletion in whole skin), report the exact per-gene breakdown (McSC-specific `DCT`/`PAX3`/`MITF`/`KIT`/`SOX10`/`EDNRB`/`LGR5` vs niche/ubiquitous `CTNNB1`/`RHOA`/`SOX9`/`KCTD10`/`SNAI2`) without modifying the locked formula retroactively.
- **Assay Failure:** If F1a fails, shallow 1 mm punch RNA-seq cannot reliably quantify the 12-gene follicular reservoir panel.

---

## 5. Prospective Clinical Falsification Rule (`follicular-reservoir-limits-repigmentation`)

For future pre-treatment biopsies of lesions matched for treatment within the same patient (prospective paired-lesion series or baseline trial biopsies):
- **Supported:** Higher baseline $S_{\text{McSC}}$ predicts greater repigmentation (higher % lesion repigmentation or $\ge 50\%$ repigmentation), surviving adjustment for body site and hair-follicle density, and providing incremental signal beyond mature epidermal melanocyte abundance ($S_{\text{mel\_diff}}$).
- **Refuted:** Baseline $S_{\text{McSC}}$ shows no association with repigmentation ($\le 0$ effect) or loses all signal once body site/delivery or mature epidermal $S_{\text{mel\_diff}}$ is accounted for.

---

## Amendments

None yet.
