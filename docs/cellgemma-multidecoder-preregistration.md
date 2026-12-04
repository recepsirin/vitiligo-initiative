# Pre-Registration: All-Decoder Small-Molecule Sweep, Combinatorial `dong` PBMC Audit & Clinical `tisch` Checkpoint Mirror Test

**The Vitiligo Initiative | Empirical Multi-Decoder Benchmark of `google/cellgemma-e4b`**  
**Document ID:** `PREREG-CELLGEMMA-MULTIDECODER-2026-V5`  
**Status:** Pre-Registered (locked prior to running any `dong`, `l1000`, `emeraldbay`, `sciplex`, or `tisch` inference)  
**Date:** 2026-12-04

---

## 1. Motivation & Questions

Prior pre-registered audits established that `google/cellgemma-e4b` fails zero-shot small-molecule transfer under `decoders/tahoe/` (Gate 1), fails primary CD8⁺ T-cell CRISPRi under `decoders/jurkat/` (Gate 2B), passes single-cytokine human PBMC stimulation under `decoders/parse/` (Gate 2A, AUROC `1.000`, $p = 0.0286$), and suffers bimodal trajectory switching on concatenated 3–4 cytokine rescue prompts under `decoders/parse/` (Audit V4).

However, `google/cellgemma-e4b` ships additional domain-specific decoders we have not yet tested:
1. **`l1000`, `emeraldbay`, `sciplex`** (all remaining small-molecule decoders): Does *any* pretrained CellGemma small-molecule decoder transfer to primary pigmented 3D human skin (`GSE272551`, `MEL-300-B`), or do all four fail — demonstrating empirically that an open primary-skin `ExpressionDecoder` is needed?
2. **`dong`** (trained on **single *and* combinatorial** cytokine stimulations in human PBMC subpopulations, with official CellGemma unseen-donor Pearson $\Delta = 0.58$ vs. $0.20$ for `parse`): Does `dong` pass Gate 2A cytokine calibration, and does its combinatorial training **eliminate the bimodal variance** observed in `parse` V4 — enabling reproducible combinatorial storm rescue?
3. **`tisch`** (trained on clinical immunotherapy single-cell cohorts): Because immune checkpoint blockade (`Anti-PD-1`, `Anti-PD-1 + Anti-CTLA-4`) causes autoimmune vitiligo clinically via CD8⁺ $T_{\text{RM}}$ melanocyte killing, does `tisch` induce the vitiligo `IFN_JAK_MODULE` / $S_{\text{TRM}}$ signature in primary human CD8⁺ T cells relative to non-checkpoint clinical treatments (`Chemotherapy`, `Cisplatin`)?

**Causal-ladder discipline:** All CellGemma outputs sit strictly **below `perturbation_in_vitro`**.

---

## 2. Locked Experimental Tracks (55 New Prompts + Cached `tahoe`)

All runs use exact `google/cellgemma-e4b` formatting (`PREAMBLE`, `<bos><|turn>user\n...`, `add_special_tokens=False`), `do_sample=True`, `temperature=0.7`, `max_new_tokens=512`, `batch_size=2`, Apple M3 Pro MPS (`bfloat16`), with immediate SHA-256 disk caching.

### Track 3A — Complete All-4 Small-Molecule Decoder Benchmark on `GSE272551` (`MEL-300-B`)
- **Decoders:** `tahoe` (cached from Gate 1), `l1000`, `emeraldbay`, `sciplex`.
- **Locked Arms per Decoder (`3`, at `5.0 uM`, matching Gate 1 Track 1A verbatim):** `Crisaborole` (`5.0 uM`) vs. `GSE272551` Crisaborole DESeq2 ground truth; `PF-07038124` (`5.0 uM`) vs. `GSE272551` `PF-07038124` DESeq2 ground truth; negative control `Haloperidol` (`5.0 uM`) vs. Crisaborole ground truth.
- **Pass Criterion (identical to Gate 1 Track 1A):** A decoder **PASSES** primary-skin transfer iff on Crisaborole OR `PF-07038124`, Pearson $r \ge 0.25$ ($p < 0.01$), strictly beats `mean_delta_global`, beats Haloperidol by $\ge 0.10$, and achieves residual sign accuracy $\ge 60\%$ ($p < 0.05$).

### Track 3B — Combinatorial PBMC Cytokine Decoder (`decoders/dong/`) Calibration & 5-Seed Rescue Audit
- **Baseline:** `gse231794_hc_pbmc_all` (59,000 healthy human PBMCs, `HC1`–`HC3`).
- **Part 1 — Gate 2A Head-to-Head Calibration (`seed = 42`, `8` cytokines):**
  - Drivers (`4`): `IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`; Comparator (`1`): `TNF`; Th2/reg controls (`3`): `IL4`, `IL13`, `TGFB1`.
  - **Pass Criterion:** `IFNG` and `IFNG+IL15` both achieve `IFN_JAK_MODULE mean LFC > +0.10` with $\ge 4$ `+` hits, AND drivers separate from Th2/reg controls with `AUROC >= 0.85` and `Mann-Whitney p < 0.05`.
- **Part 2 — 5-Seed Combinatorial Rescue & Triple-Storm Audit (`N = 5` seeds: `42, 101, 202, 303, 404`, `7` arms):**
  1. `IFNG+IL15` (storm baseline)
  2. `IFNG+IL15+IL1RN` (IL-1RA / anakinra)
  3. `IFNG+IL15+IL10` (canonical tolerogenic Treg cytokine)
  4. `IFNG+IL15+IL4` (STAT6 Th2 brake)
  5. `IFNG+IL15+IL1B` (triple vitiligo storm)
  6. `IFNG+IL15+IL1B+IL1RN` (direct IL-1RA rescue of triple storm)
  7. `IFNG+IL15+IL7` ($\gamma_c$ specificity control / prompt-dilution audit)
- **Locked Hypotheses (`D1`–`D4`):**
  - **D1 (Combinatorial Variance Reduction):** `dong` reduces 5-seed SD on `IFNG+IL15+IL1RN` and `IFNG+IL15+IL1B+IL1RN` relative to `parse` (`0.1833` and `0.3756`).
  - **D2 (Replicated Combinatorial Rescue):** An arm (`IL1RN`, `IL10`, `IL4`) achieves mean $\Delta_{\text{IFN}} \le -0.15$ (or $\Delta S_{\text{TRM}} \le -0.03$) vs. `IFNG+IL15` with Welch's two-sided $p < 0.05$ and `0/5` seeds inducing `+GZMB`/`+PRF1`.
  - **D3 (Triple-Storm Rescue):** `IFNG+IL15+IL1B+IL1RN` vs. `IFNG+IL15+IL1B` achieves mean $\Delta_{\text{IFN}} \le -0.15$ (or $\Delta S_{\text{TRM}} \le -0.03$) with Welch $p < 0.05$ and `0/5` cytotoxic inductions.
  - **D4 (Specificity Control):** `IFNG+IL15+IL7` does **not** meet the rescue bar (mean $\Delta_{\text{IFN}} > -0.15$); if it rescues with $p < 0.05$, halt and flag prompt dilution.

### Track 3C — Clinical Checkpoint-Induced Vitiligo Mirror Test (`decoders/tisch/`)
- **Baseline:** `gse231794_hc_pbmc_cd8` (6,682 healthy primary human CD8⁺ T cells).
- **Locked Clinical Prompts (`4`, `seed = 42`, plain-text clinical treatment names per CellGemma README):**
  - Vitiligo-inducing checkpoint blockades (`2`): `"Anti-PD-1"`, `"Anti-PD-1 + Anti-CTLA-4"`
  - Non-checkpoint clinical comparators (`2`): `"Chemotherapy"`, `"Cisplatin"`
- **Exploratory Evaluation Criterion:** Checkpoint arms induce higher `IFN_JAK_MODULE`, `TRM_CYTOTOXIC_MODULE`, and/or $\Delta S_{\text{TRM}}$ than non-checkpoint comparators and positively align with observed progressive-vitiligo CD8⁺ DEGs (`PV1`–`PV5` vs. `HC1`–`HC3` in `GSE231794`).
