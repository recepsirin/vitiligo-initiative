# Pre-Registration: Causal Human Perturbation Validation of `IFN_JAK`, `IL15`/`IL1B` Escape, `S_McSC`, `PDE4B`, and Laminin-332 Across Ex Vivo Human Skin (`GSE234070`, `JAK1` siRNA) and Primary Human Melanocytes (`GSE129921`, IFN-$\gamma$)

- **Pre-registration ID:** `PREREG-HUMAN-PERTURBATION-2026-V1`
- **Date written:** `2026-12-06` (prior to opening any expression value in `GSE234070_RAW.tar` or `GSE129921_tpm.mel.csv.gz`)
- **Seal file:** `forecasts/human-perturbation-preregistration.sha256`
- **Outcomes addressed:** Outcome 3 ([`docs/durability/README.md`](README.md), [`curation/mechanisms.json`](../../curation/mechanisms.json)) and Outcome 2 ([`docs/repigmentation/README.md`](../repigmentation/README.md))

---

## 1. Scientific Rationale

Pre-registrations #12 through #16 evaluated our locked transcriptional modules (`S_TRM`, `S_McSC`, `IFN_JAK_MODULE`, `TREG_IDENTITY_GENES`, `LAM332`) across **observational** human skin and blood cohorts. Two completely untouched **causal human perturbation cohorts** reside in `data/geo/` and have never been scored by any pipeline in this repository:
1. **`GSE234070` (2023, *ex vivo* human skin explants, `n = 28` RSEM RNA-seq libraries):** Factorial 4-day experiment (`4` replicates per arm × `7` arms) testing sequence-specific `JAK1` siRNA (`si3033`) versus non-targeting siRNA (`siNTC`), `PBS`, and `Naive` controls with and without IFN-$\gamma$ stimulation (`GSM7445026`–`GSM7445053`).
2. **`GSE129921` (2020, primary human neonatal foreskin melanocytes, `n = 12` libraries):** Four matched human melanocyte donors (`NFS_19, NFS_21, NFS_22, NFS_23`) exposed to `IFNg` vs `PBS` (plus `DMSO` solvent controls across `NFS_19, 20, 21, 22`).

Prior to sealing, only GEO sample titles and file column headers (confirming HGNC gene symbols and RSEM `TPM` format) were inspected; **zero numeric expression values were read**.

---

## 2. Locked Data Representation & Gene Panels (Zero Tuning)

- **Expression scale:**
  - `GSE234070`: sum RSEM isoform `TPM` per uppercase `gene_id` within each sample, then transform via $y_g = \log_2(1 + \max(\text{TPM}_g, 0))$.
  - `GSE129921`: use `GSE129921_tpm.mel.csv.gz` gene-level `TPM`, collapsing duplicate uppercase symbols by sum if present, transformed via $y_g = \log_2(1 + \max(\text{TPM}_g, 0))$.
- **Locked gene panels (imported verbatim from `src/vitiligo/`):**
  1. `IFN_JAK_MODULE` (`16` genes, `vitiligo.cellgemma.benchmark`): `CXCL9, CXCL10, CXCL11, STAT1, IRF1, GBP1, GBP2, ISG15, MX1, OAS1, B2M, HLA-A, HLA-B, HLA-C, SOCS1, IDO1`. Module score: mean $y_g$ across all 16 genes.
  2. `MCSC_CORE_GENES` (`12` genes, `vitiligo.models.follicular_score`) and `MEL_DIFF_GENES` (`4` genes: `TYR, TYRP1, PMEL, MLANA`): scored via unmodified `compute_follicular_score` (on linear TPM) and raw mean $y_g$.
  3. `TRM_CORE_GENES` (`11` genes) & `CIRCULATING_EGRESS_GENES` (`S1PR1, CCR7, SELL`) & `HOUSEKEEPING_GENES` (`ACTB, GAPDH, RPLP0`): scored via unmodified `compute_trm_score` (on linear TPM).
  4. `JAK_FAMILY_GENES`: `JAK1, JAK2, JAK3, TYK2`.
  5. `ESCAPE_CYTOKINE_GENES`: `IL15, IL15RA, IL7, IL7R, IL1B, IL1R1, IL1RN, TNF`.
  6. `BARRIER_ECM_GENES`: `PDE4B`, `LAM332` (`LAMA3, LAMB3, LAMC2`), `ITGA6, ITGB4`.

---

## 3. Pre-Registered Causal Hypotheses & Mechanical Decision Gates

1. **P1 — Selective `JAK1` Silencing & Pharmacodynamic `IFN_JAK_MODULE` Reversal (`GSE234070`):**
   - **P1a (Target selectivity):** `JAK1` $y_g$ in `si3033_Stimulated` ($n=4$) is lower than `siNTC_Stimulated` ($n=4$) by $\ge 1.0\ \log_2$ unit ($\ge 50\%$ knockdown, exact one-sided Mann-Whitney $p < 0.05$) AND `si3033_Unstimulated` < `siNTC_Unstimulated` ($p < 0.05$), while off-target `JAK2`, `JAK3`, and `TYK2` each retain `log2FC > -1.0` in `si3033_Unstimulated` vs `siNTC_Unstimulated`.
   - **P1b (`IFN_JAK_MODULE` induction & causal reversal):**
     - Induction: `siNTC_Stimulated` > `siNTC_Unstimulated` on mean `IFN_JAK_MODULE` $y_g$ (exact MW $p < 0.05$, $\Delta \ge +1.0$).
     - Reversal: `si3033_Stimulated` < `siNTC_Stimulated` on `IFN_JAK_MODULE` (exact MW $p < 0.05$) with $\ge 40\%$ reversal of the IFN-$\gamma$-induced shift:
       $$\text{Reversal\%} = \frac{\bar{y}(\text{siNTC\_Stim}) - \bar{y}(\text{si3033\_Stim})}{\bar{y}(\text{siNTC\_Stim}) - \bar{y}(\text{siNTC\_Unstim})} \ge 0.40$$

2. **P2 — Escape Cytokine Sensitivity vs. `JAK1`-Independent Resistance (`GSE234070`):**
   - Test `IL15`, `IL15RA`, `IL7`, `IL1B`, `IL1RN`, and `TNF` for IFN-$\gamma$ induction (`siNTC_Stim` vs `siNTC_Unstim`) and `si3033` suppression (`si3033_Stim` vs `siNTC_Stim`, exact one-sided MW).
   - **Pre-registered check:** Evaluate whether `IL15`/`IL15RA` is suppressed by `si3033` (exact one-sided MW $p < 0.05$ for either gene) while innate `IL1B` escapes `JAK1`-only silencing (`log2FC(si3033_Stim - siNTC_Stim) > -1.0` or exact one-sided MW $p \ge 0.05$).

3. **P3 — Direct Cell-Autonomous IFN-$\gamma$ Action in Primary Human Melanocytes (`GSE129921`, `n = 4` Matched Donors):**
   - **P3a (Melanocyte `IFN_JAK_MODULE` activation):** `4/4` matched donors (`NFS_19, 21, 22, 23`) increase `IFN_JAK_MODULE` under `IFNg` vs `PBS`, with mean paired $\Delta \ge +2.0$ and paired one-sided $t$-test $p < 0.01$.
   - **P3b (Direct melanocyte pigment / $S_{\text{McSC}}$ suppression):** Test whether `IFNg` suppresses `MEL_DIFF` (`TYR, TYRP1, PMEL, MLANA`) and/or `MCSC_CORE` (`12` genes) cell-autonomously (`4/4` donors `IFNg < PBS` AND paired one-sided $t$-test $p < 0.05$).
   - **P3c (Solvent negative control):** Across the 3 matched donors (`NFS_19, 21, 22`), `DMSO` vs `PBS` produces $|\text{mean }\Delta(\text{IFN\_JAK})| < 0.5$.

4. **P4 — Causal Diagnostic of `PDE4B` and Laminin-332 (`LAMA3/LAMB3/LAMC2`) Across Both Perturbation Systems:**
   - Report exact `log2FC`, mean `TPM`, and exact Mann-Whitney / paired $t$-tests for `PDE4B`, `LAM332` (`LAMA3, LAMB3, LAMC2`), and `ITGA6/ITGB4` under (a) IFN-$\gamma$ and (b) `si3033` in human skin explants (`GSE234070`), and (c) direct IFN-$\gamma$ in primary human melanocytes (`GSE129921`) without presupposing direction.

5. **P5 — Explant `S1PR1` Constancy Diagnostic (`GSE234070`):**
   - Report `S1PR1` `TPM` and `log2FC` across `siNTC_Stim` vs `siNTC_Unstim` and `si3033_Stim` vs `siNTC_Stim` alongside `CXCL9`/`CXCL10`, verifying whether full-thickness explant `S1PR1` remains constant (`|log2FC| < 0.5`) despite dramatic IFN-$\gamma$ / `JAK1` perturbation.

### Mechanical Verdicts

- **JAK1 siRNA Causal PD Verdict:** `JAK1_SIRNA_CAUSAL_PD_CONFIRMED` if P1a and P1b both pass; otherwise `JAK1_SIRNA_PD_INCOMPLETE`.
- **Innate `IL1B` Escape Verdict:** `IL1B_JAK1_INDEPENDENT_ESCAPE_CONFIRMED` if P1b passes AND `IL1B` is not suppressed $\ge 50\%$ (`log2FC > -1.0` or one-sided MW $p \ge 0.05$) in `si3033_Stim` vs `siNTC_Stim`; otherwise `IL1B_SUPPRESSED_BY_JAK1_SIRNA`.
- **Melanocyte Cell-Autonomous Verdict:** `MELANOCYTE_AUTONOMOUS_IFN_DEDIFFERENTIATION` if P3a passes AND P3b passes on `MEL_DIFF` or `MCSC_CORE`; `MELANOCYTE_IFN_RESPONSE_ONLY` if P3a passes and P3b fails on both; otherwise `MELANOCYTE_PERTURBATION_FAILED`.

No gene panel, normalization rule, or statistical threshold will be altered after opening any numeric count or TPM value in `GSE234070` or `GSE129921`.

## Amendments

None yet.
