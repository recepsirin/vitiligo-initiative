# Pre-Registration #19: Human Melanocyte Developmental Staging (`GSE45226`) & Chemical-Vitiligo Phenolic Stress (`GSE31641`)

- **Pre-Registration ID:** `PREREG-MELANOCYTE-STAGING-PHENOL-2026-V1`
- **Date sealed:** `2026-12-06` (prior to downloading or inspecting any numeric expression value from either series)
- **Seal file:** [`forecasts/melanocyte-staging-phenol-preregistration.sha256`](../../forecasts/melanocyte-staging-phenol-preregistration.sha256)
- **Linked Outcomes & Mechanisms:** Outcome 2 (`follicular-reservoir-limits-repigmentation`, `pde4b-barrier-non-responder`, `laminin332-melanocyte-dedifferentiation`), Outcome 3 (`trm-il15-relapse` endothelial/non-melanocyte `S1PR1` specificity)
- **Zero-Peeking Attestation:** Prior to sealing, only NCBI GEO GSM sample labels, platform IDs (`GPL10904`, `GPL570`), data-processing lines, and series-matrix row-1 headers were inspected. Zero numeric expression values were downloaded or read.

---

## 1. Scientific Rationale & Cohort Designs

Two untouched human melanocyte GEO cohorts directly test construct validity and mechanistic specificity of our Outcome 2 melanocyte/follicular signatures (`S_McSC` vs `S_mel_diff`, `PDE4B`, `ITGA6`, `LAMC2`) without T cells:

| Arm | GEO Series | Human Biological Question | Platform & Samples (`n = 31` total) |
|---|---|---|---|
| **M** | `GSE45226` (`PMID 23583175`) | Human melanocyte lineage developmental staging: undifferentiated ESCs (`day 0`) → melanocyte progenitors (`day 11`) → mature melanocytes (`ESC-derived`, `primary HEMn/HEMa`, `iPSC-derived`) | Illumina HumanHT-12 v4 (`GPL10904`, `34,694` probes; `n = 24`: `2` ESC, `3` Progenitor, `19` Mature [including `3` WT ESC-Mel + `4` Primary HEM + `12` iPSC-Mel]) |
| **C** | `GSE31641` | Chemical-vitiligo phenolic stress time-course in primary neonatal human epidermal melanocytes (`250 µM` 4-TBP and `250 µM` MBEH [monobenzone] at `3 h`, `6 h`, `24 h` vs untreated `0 h`) | Affymetrix HG-U133 Plus 2.0 (`GPL570`, `54,675` probes; `n = 7`: `1` untreated `0 h`, `3` 4-TBP, `3` MBEH) |

---

## 2. Locked Gene Panels

- **`MCSC_CORE` (12 genes; sealed `PREREG-MCSC-2026-V1`):** `DCT`, `PAX3`, `MITF`, `KIT`, `SOX10`, `KCTD10`, `CTNNB1`, `EDNRB`, `SNAI2`, `LGR5`, `RHOA`, `SOX9`.
  - **Early Neural-Crest / Progenitor Subset (`MCSC_EARLY_6`):** `PAX3`, `SOX10`, `KIT`, `EDNRB`, `SNAI2`, `SOX9`.
- **`MEL_DIFF` (4 genes; sealed `PREREG-MCSC-2026-V1`):** `TYR`, `TYRP1`, `PMEL`, `MLANA`.
- **`IFN_JAK_MODULE` (16 genes):** `STAT1`, `IRF1`, `CXCL9`, `CXCL10`, `GBP1`, `GBP4`, `GBP5`, `ISG15`, `MX1`, `OAS1`, `IFIT1`, `IFIT3`, `B2M`, `HLA-A`, `HLA-B`, `TAP1`.
- **Chemical ER-Stress / UPR / Oxidative-Stress Positive Control Panel (`UPR_STRESS_8`):** `DDIT3`, `HSPA5`, `ATF4`, `XBP1`, `HMOX1`, `SQSTM1`, `GDF15`, `IL6` (plus `CXCL8` / `IL8` inflammatory chemoattractant diagnostic).
- **Barrier / ECM / Negative-Control Mechanism Targets:** `PDE4B`, `ITGA6`, `LAMC2`, `IL15RA`, `IL1B`, `S1PR1`.

---

## 3. Pre-Registered Preprocessing, Scale Detection & Decision Rules

### Shared Microarray Parsing & Scale Rule
- Map platform probes (`GPL10904` -> `Symbol` / `ILMN_Gene`; `GPL570` -> primary `Gene Symbol` before ` /// `) to uppercase HGNC gene symbols; collapse multiple probes per gene by arithmetic mean on log2 scale.
- **Automatic scale detection (identical to prior seals):** Compute median across all positive finite matrix entries (`med_pos`). If `med_pos > 30.0`, classify as `linear` and transform via `log2(max(x, 0.0) + 1.0)`; otherwise classify as `already_log2` and use directly. For calling exact sealed `compute_follicular_score` (`S_McSC`, `S_mel_diff`), restore linear non-negative intensities via `max(2^v - 1, 0)`.

### Arm M — `GSE45226` (Human Melanocyte Developmental Staging, `n = 24`)

- **Group definitions (from GSM `cell stage` metadata):**
  - `ESC` (`n = 2`): `GSM1099440`, `GSM1099441`.
  - `Progenitor` (`n = 3`): `GSM1099442`, `GSM1099443`, `GSM1099444` (day 11 ESC-derived melanocyte progenitors).
  - `Mature_All` (`n = 19`): `GSM1099445`–`GSM1099463` (plus WT-only sensitivity `Mature_WT` `n = 7`: `3` ESC-derived WT `GSM1099445`–`47` + `4` Primary `HEMn`/`HEMa` `GSM1099448`–`51`).
- **Hypothesis M1a (Early Progenitor Activation of `MCSC_CORE` / `MCSC_EARLY_6`):**
  - Compare mean log2 expression of `MCSC_CORE` (`12` genes) and `MCSC_EARLY_6` (`6` genes) in `Progenitor (n=3)` vs `ESC (n=2)`, reporting `delta_prog_vs_esc` (`Progenitor - ESC`) and exact one-sided Mann-Whitney $p$ (`min = 0.10` for `3 vs 2`), plus paired gene-level one-sample Wilcoxon across the `12` `MCSC_CORE` genes (`Progenitor - ESC > 0`).
  - **Pass criterion M1a:** `Progenitor > ESC` for `MCSC_CORE` mean log2 (`delta > +0.30`) AND `MCSC_EARLY_6` mean log2 (`delta > +0.50`, `>= 4/6` genes up) AND gene-level `MCSC_CORE` `Progenitor - ESC` one-sided Wilcoxon $p < 0.05$.
- **Hypothesis M1b (Terminal Pigment Specificity of `MEL_DIFF` vs `MCSC_CORE`):**
  - Compare `Mature_All (n=19)` vs `Progenitor (n=3)` (and `Mature_WT (n=7)` vs `Progenitor (n=3)`) on both `MEL_DIFF` mean log2 and `MCSC_CORE` mean log2 (and sealed `S_mel_diff` vs `S_McSC`).
  - **Pass criterion M1b:** `MEL_DIFF` `Mature_All > Progenitor` with `AUROC >= 0.90`, exact one-sided Mann-Whitney $p < 0.01$, `delta_MEL_DIFF(Mature - Progenitor) >= +1.50 log2`, AND `delta_MEL_DIFF(Mature - Progenitor) > delta_MCSC_CORE(Mature - Progenitor)` (confirming that `MEL_DIFF` marks terminal pigmentation while `MCSC_CORE` turns on earlier at the progenitor stage!).
- **Hypothesis M1c (`S1PR1` Melanocyte-Lineage Negative Control):**
  - Verify `S1PR1` is not induced across melanocyte specification (`|Mature_All - ESC| < 1.0` and `|Progenitor - ESC| < 1.0` log2).
- **Verdict M:**
  - `MCSC_PROGENITOR_VS_MELDIFF_MATURE_CONFIRMED` if M1a and M1b both pass;
  - `MELDIFF_MATURE_CONFIRMED_MCSC_LATE` if M1b passes without M1a;
  - `MELANOCYTE_STAGING_DISCORDANT` otherwise.

### Arm C — `GSE31641` (Chemical-Vitiligo Phenolic Stress `4-TBP` & `MBEH`, `n = 7`)

- **Scope disclosure:** `n = 1` array per compound × timepoint (`0 h` shared baseline `GSM785853`; `4-TBP` at `3/6/24 h` `GSM785854`–`56`; `MBEH` at `3/6/24 h` `GSM785857`–`59`). Inference relies on **dual-agent concordance (`4-TBP` and `MBEH`) and across-gene module statistics**, with peak-late response defined as `mean(6 h, 24 h) - 0 h` per agent (also reporting `3 h`, `6 h`, `24 h` trajectories individually).
- **Hypothesis C1 (Positive Control — Chemical ER-Stress / UPR Activation):**
  - Locked `UPR_STRESS_8` (`DDIT3`, `HSPA5`, `ATF4`, `XBP1`, `HMOX1`, `SQSTM1`, `GDF15`, `IL6`): mean `log2FC(mean_6_24h - 0h) >= +0.80` AND `>= 6/8` genes up in **both** `4-TBP` and `MBEH`, AND Pearson correlation between `4-TBP` and `MBEH` late `log2FC` across all tracked genes (`UPR_STRESS_8 + MEL_DIFF + MCSC_CORE + IFN_JAK_MODULE + mechanism targets`) $r \ge 0.60$.
- **Hypothesis C2 (Mechanistic Comparison vs IFN-γ in Primary Melanocytes `GSE129921`):**
  - **C2a (`PDE4B` Convergence vs IFN-γ Specificity):** If `PDE4B` late `log2FC >= +1.0` in **both** `4-TBP` and `MBEH` -> `PDE4B_CONVERGENT_IFN_AND_PHENOL`; else `PDE4B_IFN_SPECIFIC_NOT_PHENOL_DRIVEN`.
  - **C2b (`IFN_JAK_MODULE` Autonomy vs UPR Independence):** If `IFN_JAK_MODULE` mean late `log2FC >= +1.0` in **both** `4-TBP` and `MBEH` -> `PHENOL_ACTIVATES_CELL_INTRINSIC_IFN`; else `PHENOL_UPR_INDEPENDENT_OF_IFN_JAK`.
  - **C2c (Phenolic Dedifferentiation Check):** Record `MEL_DIFF` and `MCSC_CORE` late `log2FC` (`6–24 h` and `24 h`) in both `4-TBP` and `MBEH`, plus `ITGA6`, `LAMC2`, `IL1B`, `IL6`, `CXCL8`/`IL8`, and `S1PR1` negative control (`|log2FC| < 1.0` in both agents).

---

## 4. Reporting Commitment

All results (passing, null, or opposite-direction) across Arms M and C will be written verbatim to `docs/repigmentation/data/melanocyte-staging-phenol-validation.json` (strict RFC 8259 JSON, `allow_nan=False`) and `docs/repigmentation/melanocyte-staging-phenol-result.md` without modifying text above `## Amendments`.

## Amendments

None yet.
