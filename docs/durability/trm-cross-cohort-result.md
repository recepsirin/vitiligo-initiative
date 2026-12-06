# Cross-Cohort Validation Result: Sealed $S_{\text{TRM}}$ Across 1 mm Punch Biopsies and Independent Human Bulk Skin Cohorts (2026-12-06)

- **Pre-registration:** [`docs/durability/trm-cross-cohort-preregistration.md`](trm-cross-cohort-preregistration.md) (`PREREG-TRM-CROSSCOHORT-2026-V1`, SHA-256 sealed in [`forecasts/trm-cross-cohort-preregistration.sha256`](../../forecasts/trm-cross-cohort-preregistration.sha256) prior to computing any cross-cohort $S_{\text{TRM}}$ score)
- **Code:** [`src/vitiligo/models/trm_validation.py`](../../src/vitiligo/models/trm_validation.py), [`scripts/durability/validate_trm_cohorts.py`](../../scripts/durability/validate_trm_cohorts.py)
- **Full JSON Output:** [`docs/durability/data/trm-cross-cohort-validation.json`](data/trm-cross-cohort-validation.json)
- **Verdict:** **`ASSAY_DETECTION_FAILURE_1MM` (`full_pass: false`) — Sealed $S_{\text{TRM}}$ does NOT pass bulk 1 mm punch biopsy readiness as currently specified, uncovering three actionable assay and biological constraints before clinical trial deployment.**

---

## 1. Pre-Registered Decision Gates

| Gate | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **H1a (1 mm Assay Detection)** | `≥ 10/11` core genes median CPM `≥ 1.0` in LS or PL (`GSE311770`) AND `≥ 90%` LS/PL samples detect `≥ 9/11` core genes (`CPM > 0`) | **`7/11`** core genes median CPM `≥ 1.0`; only **`31.4%`** (`16/51`) of LS/PL biopsies detect `≥ 9/11` core genes | **Failed** |
| **H1b (`GSE311770` LS > NL)** | One-sided paired Wilcoxon `p < 0.05` and `g_z > 0` (`n = 24` pairs) | `g_z = +0.113`, `p = 0.220` (`58.3%` pairs LS > NL) | **Failed** |
| **H1c (`GSE311770` PL > NL)** | One-sided paired Wilcoxon `p < 0.05` and `g_z > 0` (`n = 26` pairs) | `g_z = +0.247`, `p = 0.119` (`57.7%` pairs PL > NL) | **Failed** |
| **H1d (`GSE311770` LS > HC)** | One-sided Mann-Whitney `p < 0.05` and `AUROC > 0.50` (`24 vs 27`) | `AUROC = 0.630`, `g = +0.302`, `p = 0.0575` | **Failed** (borderline) |
| **H2 Directionality** | `≥ 3/4` independent cohorts with `Hedges' g > 0` on primary LS-vs-control contrast | **`3/4` positive** (`GSE311770`, `GSE75819`, `GSE53146`; `GSE65127` negative) | **Passed** |
| **H2 Cross-Cohort Meta** | Stouffer combined one-sided `p < 0.01` across 4 independent cohorts | `Z = +1.996`, **`p = 0.0229`** | **Failed** (`p ≥ 0.01`) |
| **Overall Decision** | All gates required for bulk 1 mm readiness | **`full_pass = false`** | **Not Ready for Unmodified Bulk 1 mm RNA-seq** |

**Positive control (melanocyte loss `TYR`, `TYRP1`, `DCT`, `PMEL`, `MLANA`):** Passed strongly across **every single cohort** (`GSE311770` LS–NL $g = -1.76, p = 4.2 \times 10^{-7}$; `GSE311770` LS–HC $g = -3.23, p = 8.6 \times 10^{-9}$; `GSE65127` $g = -2.71, p = 9.8 \times 10^{-4}$; `GSE75819` $g = -1.16, p = 3.1 \times 10^{-5}$; `GSE53146` $g = -2.32, p = 4.0 \times 10^{-3}$). Thus, tissue labels and sample integrity are verified across all four cohorts; the failures reflect genuine assay-sensitivity and compartment domain-shift physics, not label noise.

---

## 2. Primary Sealed $S_{\text{TRM}}$ Across All 7 Pre-Registered Contrasts

| Cohort | Platform / Protocol | Contrast | $n$ | Case Median | Ctrl Median | Hedges' $g$ | One-sided $p$ | Concordance / AUROC |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **`GSE311770`** | 1 mm punch RNA-seq | LS vs NL (paired)* | 24 pairs | `+0.0609` | `+0.0558` | `+0.113` | `0.220` | `58.3%` pairs > 0 |
| **`GSE311770`** | 1 mm punch RNA-seq | PL vs NL (paired) | 26 pairs | `+0.0983` | `+0.0558` | `+0.247` | `0.119` | `57.7%` pairs > 0 |
| **`GSE311770`** | 1 mm punch RNA-seq | LS vs HC (unpaired) | 24 vs 27 | `+0.0609` | `+0.0419` | `+0.302` | `0.0575` | `AUROC = 0.630` |
| **`GSE65127`** | GPL570 array (stable) | LS vs NL (paired)* | 10 pairs | `+0.0905` | `+0.0931` | `-0.121` | `0.652` | `40.0%` pairs > 0 |
| **`GSE65127`** | GPL570 array (stable) | PL vs NL (paired) | 10 pairs | `+0.0925` | `+0.0931` | `-0.066` | `0.615` | `50.0%` pairs > 0 |
| **`GSE75819`** | GPL6884 array | LS vs NL (paired)* | 15 pairs | **`+0.1076`** | `+0.0548` | **`+1.373`** | **`3.05e-5`** | **`100.0%` (15/15)** |
| **`GSE53146`** | GPL10558 array (active) | LS vs HC (unpaired)* | 5 vs 5 | `-0.0402` | `-0.0306` | `+0.025` | `0.655` | `AUROC = 0.440` |

*\*Primary independent cohort contrasts entering the 4-cohort Stouffer meta-analysis ($Z = +1.996$, one-sided $p = 0.0229$).*

---

## 3. Pre-Registered Diagnostic Findings: Why Sealed $S_{\text{TRM}}$ Failed in Whole-Skin 1 mm Punches

The pre-registered secondary diagnostic decompositions explain the failure cleanly across three independent mechanisms:

### Finding A — Severe Shallow-Sequencing Dropout in 1 mm Punch Biopsies (`GSE311770`)
At ~4.1M mapped reads per 1 mm punch biopsy (range `1.52M–6.55M`), rare intraepidermal $T_{\text{RM}}$ transcripts are diluted by bulk keratinocyte and dermal RNA:

| Gene | Panel | Med CPM (LS) | Med CPM (PL) | Med CPM (NL) | Med CPM (HC) | `> 0` (LS+PL) | `≥ 1` (LS+PL) | Paired LFC (LS/NL, $p$) | Paired LFC (PL/NL, $p$) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`ITGAE` (CD103)** | Core | **12.1** | **10.5** | 6.7 | 12.8 | **100.0%** | **98.0%** | **`+0.71` (`0.0069`)** | **`+0.80` (`0.00042`)** |
| **`IL2RB` (CD122)** | Core | **2.9** | **2.5** | 2.0 | 2.1 | 84.3% | 70.6% | `+0.53` (`0.058`) | `+0.50` (`0.272`) |
| `IL15RA` | Core | 4.2 | 4.8 | 3.7 | 5.3 | 96.1% | 92.2% | `+0.03` (`0.697`) | `+0.30` (`0.335`) |
| `CXCL9` | Core | 0.4 | **7.2** | 2.2 | 0.6 | 80.4% | 47.1% | `-1.50` (`0.998`) | `+0.59` (`0.156`) |
| `CXCL10` | Core | 0.0 | **1.9** | 0.6 | 0.0 | 56.9% | 37.3% | `-0.92` (`0.972`) | `+0.59` (`0.169`) |
| `CD8A` | Core | 0.5 | 1.6 | 1.4 | 1.0 | 72.5% | 49.0% | `-0.76` (`0.990`) | `-0.00` (`0.719`) |
| `CD8B` | Core | 0.9 | 1.6 | 1.3 | 0.6 | 90.2% | 52.9% | `-0.31` (`0.930`) | `-0.03` (`0.510`) |
| `CD69` | Core | 0.3 | 0.7 | 0.5 | 0.3 | 68.6% | 25.5% | `-0.11` (`0.705`) | `+0.15` (`0.112`) |
| `GZMB` | Core | 0.0 | **0.4** | 0.0 | 0.0 | 43.1% | 21.6% | `-0.41` (`0.995`) | **`+0.32` (`0.0427`)** |
| `PRF1` | Core | 0.0 | 0.0 | 0.0 | 0.0 | 33.3% | 11.8% | `-0.16` (`0.789`) | `+0.20` (`0.190`) |
| `CXCR6` | Core | 0.0 | 0.0 | 0.0 | 0.0 | **15.7%** | **0.0%** | `-0.11` (`0.827`) | `+0.14` (`0.131`) |
| **`S1PR1`** | **Circulating** | **2.3** | **3.4** | **2.9** | **3.1** | **96.1%** | **88.2%** | `-0.25` (`0.932`) | `-0.05` (`0.490`) |
| `SELL` | Circulating | 0.2 | 0.3 | 0.0 | 0.5 | 60.8% | 19.6% | `-0.24` (`0.812`) | `+0.16` (`0.263`) |
| `CCR7` | Circulating | 0.0 | 0.2 | 0.0 | 0.0 | 45.1% | 7.8% | `-0.42` (`0.993`) | `+0.02` (`0.548`) |
| `ACTB` / `GAPDH` / `RPLP0` | Housekeeping | 1632 / 511 / 2520 | 2064 / 533 / 2417 | 1963 / 527 / 2386 | 2060 / 538 / 2681 | 100% | 100% | — | — |

Key takeaways:
- `CXCR6`, `PRF1`, `GZMB`, and `CD69` suffer severe zero-dropout at ~4M reads in 1 mm punches (`CXCR6` hits `0.0%` at `≥ 1` CPM).
- By contrast, the two canonical skin-anchoring/IL-15 retention transcripts **`ITGAE` (CD103)** (`100%` detected; LS vs NL $p = 0.0069$; **PL vs NL $p = 0.00042$**) and **`IL2RB` (CD122)** (`84.3%` detected; LS vs NL $p = 0.058$) are consistently elevated in 1 mm punches.

### Finding B — Dermal Endothelial `S1PR1` & Infiltrating T-Cell Confounding in Whole-Skin Biopsies
In `GSE203262` epidermal suction-blister roofs (no dermis), `S1PR1` and `CCR7` were **0.0% detected**. In whole-skin biopsies containing dermis and microvasculature:
- In **`GSE311770`**, `S1PR1` is constitutively expressed in **96.1%** of samples (`2.3–3.4` CPM across all groups, exceeding `CD8A`, `CD8B`, `CD69`, `CXCR6`, `GZMB`, and `PRF1`).
- In **`GSE53146`** (active vitiligo punch biopsies, Rashighi 2014), the **core $T_{\text{RM}}$ term (`log_trm`) alone strongly separates vitiligo from healthy skin (`AUROC = 0.840`, $g = +1.363$, $p = 0.0476$)** — but the circulating/vascular subtraction term (`log_circ`) rises even more sharply in whole-skin biopsies (`AUROC = 0.960`, $g = +2.002$, $p = 0.0079$), **completely canceling out the true signal and collapsing sealed $S_{\text{TRM}}$ from `AUROC = 0.840` down to `0.440` ($p = 0.655$)!**
- Across all 4 independent cohorts, dropping the dermal-confounded `log_circ` subtraction (`log_trm` diagnostic) lifts cross-cohort Stouffer meta-analysis from $Z = +1.996$ ($p = 0.0229$) to **$Z = +2.340$ ($p = 0.0096$)** (`score_core`: $Z = +2.287$, $p = 0.0111$; `score_geom`: $Z = +2.300$, $p = 0.0107$).

### Finding C — Spatial Gradient: Perilesional Active Margin Significantly Exceeds Central Lesions in 1 mm Biopsies
Across the 23 complete within-patient LS/PL/NL triads in `GSE311770`:
- **`score_core_geom` (PL vs LS, two-sided paired Wilcoxon):** **`78.3%` (18/23)** patients score higher at the perilesional border than in the lesion center ($g_z = +0.580$, **$p = 0.0024$**).
- **`score_core` (PL vs LS, two-sided paired Wilcoxon):** **`78.3%` (18/23)** patients higher in perilesional skin ($g_z = +0.455$, **$p = 0.0101$**).
- Individual effector chemokines (`CXCL9`: median `7.2` PL vs `0.4` LS; `CXCL10`: `1.9` PL vs `0.0` LS) and `GZMB` (`0.4` PL vs `0.0` LS; PL > NL $p = 0.043$) concentrate at the active perilesional front, whereas central depigmented skin (where melanocytes are already absent) retains `ITGAE` (CD103) and `IL2RB` (CD122) without high acute IFN-$\gamma$ chemokines.

---

## 4. Actionable Consequences for Roadmap 3.5 & 3.6 (No Retroactive Seal Modification)

1. **Sealed hypothesis `trm-il15-relapse` (seal `2c102804`) and `src/vitiligo/models/trm_score.py` remain completely unmodified.** Its pre-registered prospective test in epidermal suction-blister roofs (`PREREG-TRM-2026-V1`) is untouched.
2. **Concrete protocol upgrade for Roadmap 3.5 ([`maintenance-trial-concept.md`](maintenance-trial-concept.md)):**
   - **Do NOT use untargeted shallow (~4M-read) bulk RNA-seq on whole-skin 1 mm punch biopsies** as the readout for sealed $S_{\text{TRM}}$ in a clinical withdrawal trial.
   - To run sealed $S_{\text{TRM}}$ reliably in the maintenance trial, **either** (a) use **epidermal suction-blister roofs** (matching `GSE203262` and eliminating dermal `S1PR1` vascular confounding), **or** (b) if keeping stitchless 1 mm punches for patient tolerability, perform **epidermal–dermal separation** (or targeted high-sensitivity RT-qPCR / NanoString / ≥30M-read RNA-seq for the 11 core genes) AND pre-register a separate bulk-adapted `S_TRM_bulk` signature (excluding dermal endothelial `S1PR1` and emphasizing `ITGAE`, `IL2RB`, `CXCL9`, `CXCL10`, `GZMB`) **before** any withdrawal biopsy is sequenced.
   - **Biopsy placement:** When sampling partially repigmented or active margins, sample the **perilesional/repigmenting border** alongside the repigmented center.
3. **Scope reminder:** This cross-cohort study tested untreated lesional/perilesional vs unaffected/healthy skin. Post-withdrawal relapse prediction in repigmented skin remains untested pending prospective clinical withdrawal biopsies.
