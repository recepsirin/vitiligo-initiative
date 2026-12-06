# Cross-Cohort Validation Result: Follicular Melanocyte Stem-Cell Reservoir Signature ($S_{\text{McSC}}$) Across 1 mm Punch Biopsies and Independent Bulk Skin Cohorts (2026-12-06)

- **Pre-registration:** [`docs/repigmentation/follicular-reservoir-preregistration.md`](follicular-reservoir-preregistration.md) (`PREREG-MCSC-2026-V1`, SHA-256 sealed in [`forecasts/follicular-reservoir-preregistration.sha256`](../../forecasts/follicular-reservoir-preregistration.sha256) prior to computing any validation score)
- **Code:** [`src/vitiligo/models/follicular_score.py`](../../src/vitiligo/models/follicular_score.py), [`scripts/repigmentation/validate_follicular_score.py`](../../scripts/repigmentation/validate_follicular_score.py)
- **Full JSON Output:** [`docs/repigmentation/data/follicular-reservoir-validation.json`](data/follicular-reservoir-validation.json)
- **Verdict:** **`MCSC_1MM_BULK_READY` (`full_pass: true`) — Every pre-registered 1 mm punch biopsy detection and cross-cohort construct validity gate passed.**

---

## 1. Pre-Registered Decision Gates

| Gate | Pre-Registered Criterion | Observed Result | Verdict |
|---|---|---|---|
| **F1a (1 mm Assay Detection)** | `≥ 10/12` $S_{\text{McSC}}$ genes median CPM `≥ 1.0` in LS or PL (`GSE311770`) AND `≥ 90%` LS/PL biopsies detect `≥ 10/12` genes (`CPM > 0`) | **`12/12`** core genes median CPM `≥ 1.0`; **`92.2%`** (`47/51`) of LS/PL biopsies detect `≥ 10/12` genes | **Passed** |
| **F2 (`GSE311770` LS < NL)** | One-sided paired Wilcoxon `p < 0.05` and `g_z < 0` (`n = 24` pairs) | **`g_z = -1.393`**, **`p = 8.35e-7`** (`87.5%` pairs LS < NL) | **Passed** |
| **F2 Directionality** | `≥ 3/4` independent bulk cohorts with `Hedges' g < 0` (LS < control) | **`4/4` cohorts depleted** (`GSE311770`, `GSE65127`, `GSE75819`, `GSE53146`) | **Passed** |
| **F2 Cross-Cohort Meta** | Stouffer combined one-sided `p < 0.01` across 4 independent cohorts | **`Z = +6.166`**, **`p = 3.50e-10`** | **Passed** |
| **Overall Decision** | All gates required for 1 mm bulk assay readiness | **`full_pass = true`** | **`MCSC_1MM_BULK_READY`** |

---

## 2. Cross-Cohort Construct Validity (`F2`: Lesional Depletion)

| Cohort | Platform / Protocol | Contrast | $n$ | LS Median | Ctrl Median | Hedges' $g$ | One-sided $p$ | Concordance / AUROC |
|---|---|---|---:|---:|---:|---:|---:|---:|
| **`GSE311770`** | 1 mm punch RNA-seq | LS vs NL (paired)* | 24 pairs | `0.3644` | `0.4622` | **`-1.393`** | **`8.35e-7`** | **`87.5%`** pairs LS < NL |
| **`GSE311770`** | 1 mm punch RNA-seq | LS vs HC (unpaired) | 24 vs 27 | `0.3644` | `0.4931` | **`-2.508`** | **`3.57e-8`** | **`AUROC = 0.941`** |
| **`GSE65127`** | GPL570 array (stable) | LS vs NL (paired)* | 10 pairs | `0.6984` | `0.7652` | **`-2.178`** | **`0.000977`** | **`100.0%`** (10/10) |
| **`GSE75819`** | GPL6884 array | LS vs NL (paired)* | 15 pairs | `0.5368` | `0.5399` | **`-0.862`** | **`0.00131`** | **`80.0%`** (12/15) |
| **`GSE53146`** | GPL10558 array (active) | LS vs HC (unpaired)* | 5 vs 5 | `0.7947` | `0.9076` | `-1.155` | `0.0754` | `AUROC = 0.800` |

*\*Primary independent cohort contrasts entering 4-cohort Stouffer meta-analysis: $Z = +6.166$, one-sided $p = 3.50 \times 10^{-10}$.*

### Sub-Partition Biology (`s_mcsc_lineage` vs `s_mcsc_niche` vs `s_mel_diff`)

| Metric | Genes | 4-Cohort Stouffer $Z$ ($p$) | `GSE311770` LS vs HC AUROC | Biological Interpretation |
|---|---|---:|---:|---|
| **`s_mcsc` (locked primary)** | 12 bulge precursor + niche | **`+6.166`** (`3.50e-10`) | `0.941` | Combined follicular bulge reserve & mobilization potential |
| **`s_mcsc_lineage`** | `DCT`, `PAX3`, `MITF`, `KIT`, `SOX10`, `EDNRB`, `LGR5` | **`+6.750`** (`7.41e-12`) | `0.960` | Selectively depleted in vitiligo lesions across all 4 cohorts (`GSE65127` 100%, `GSE75819` 93.3%, `GSE53146` `p = 0.048`) |
| **`s_mcsc_niche`** | `KCTD10`, `CTNNB1`, `SNAI2`, `RHOA`, `SOX9` | `+0.167` (`0.434`) | `0.576` | **Structural bulge signaling machinery remains intact** in depigmented skin, awaiting mitogenic mobilization (NB-UVB / WNT) |
| **`s_mel_diff` (comparator)** | `TYR`, `TYRP1`, `PMEL`, `MLANA` | **`+7.154`** (`4.22e-13`) | `0.965` | Mature epidermal pigment — collapses to **zero floor** (`median = 0.0121`) in central lesional 1 mm punches |

---

## 3. Why 1 mm Punch Biopsies Work for $S_{\text{McSC}}$ (Contrast with $S_{\text{TRM}}$)

In the exact same `GSE311770` 1 mm punch RNA-seq dataset (~4.1M mapped reads) where sealed $S_{\text{TRM}}$ failed detection (`7/11` core genes median CPM $\ge 1.0$, `31.4%` samples; [`trm-cross-cohort-result.md`](../durability/trm-cross-cohort-result.md)), **$S_{\text{McSC}}$ passes cleanly (`12/12` core genes median CPM $\ge 1.0$, `92.2%` of LS/PL biopsies detecting $\ge 10/12$ genes)**.

Crucially, inside completely depigmented central lesions (`LS`) where mature epidermal pigment markers (`TYR`, `TYRP1`, `MLANA`, `PMEL`) collapse to a zero floor (`median 0.0–0.3 CPM`), key follicular stem-cell / precursor markers remain robustly quantified above zero across 1 mm punches:

| Gene | Sub-panel | Med CPM (LS) | Med CPM (PL) | Med CPM (NL) | Med CPM (HC) | `> 0` (LS+PL) | `≥ 1` (LS+PL) | Paired LFC (LS/NL, $p$) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`KIT`** | McSC lineage | **50.0** | 65.8 | 70.6 | 119.9 | **100.0%** | **100.0%** | `-1.10` (`2.56e-6`) |
| **`MITF`** | McSC lineage | **26.4** | 34.3 | 40.9 | 59.6 | **100.0%** | **100.0%** | `-0.69` (`0.00022`) |
| **`EDNRB`** | McSC lineage | **5.2** | 12.0 | 12.1 | 16.3 | **100.0%** | **100.0%** | `-1.06` (`4.54e-5`) |
| **`LGR5`** | McSC lineage | **2.2** | 4.0 | 2.3 | 3.3 | **90.2%** | **78.4%** | `-0.17` (`0.271`) |
| **`DCT`** | McSC lineage | `0.0` | **112.4** | 208.4 | 372.4 | 72.5% | 62.7% | `-6.63` (`1.83e-5`) |
| **`PAX3`** | McSC lineage | `0.5` | **1.4** | 1.6 | 3.6 | 78.4% | 47.1% | `-1.07` (`0.00070`) |
| **`SOX10`** | McSC lineage | `0.5` | **1.9** | 2.4 | 5.0 | 72.5% | 54.9% | `-1.43` (`0.00019`) |
| `KCTD10` / `CTNNB1` / `SNAI2` / `RHOA` / `SOX9` | Bulge niche | `8.4–338` | `13.4–360` | `14.9–307` | `13.9–356` | **100.0%** | **96–100%** | Retained in LS |
| `TYR` / `TYRP1` / `PMEL` / `MLANA` | Mature pigment | **`0.0–0.3`** | `2.1–12.3` | `3.0–23.6` | `6.4–36.4` | `53–77%` | `45–63%` | `-2.34` to `-4.00` |

This dynamic range shows why baseline 1 mm punch biopsies can measure **residual follicular precursor reserve (`MITF`, `KIT`, `EDNRB`, `LGR5`, `SOX9`) inside depigmented lesions** where mature epidermal melanocyte counts (`TYR/TYRP1/MLANA`) hit zero.

---

## 4. Perilesional Spatial Gradient (`F3`) & Exploratory First Check (`F4`)

- **Perilesional > Central Lesional (`F3`, two-sided paired Wilcoxon):**
  - `GSE311770` ($n = 23$ triads): $S_{\text{McSC}}$ **`PL = 0.4586` vs `LS = 0.3594`**, $g_z = +1.124$, **$p = 0.000128$** (`78.3%` pairs; `s_mcsc_lineage` $p = 1.31 \times 10^{-5}$, `87.0%`).
  - `GSE65127` ($n = 10$ triads): $S_{\text{McSC}}$ **`PL = 0.7610` vs `LS = 0.6984`**, **`100.0%` (10/10) pairs**, $g_z = +2.587$, **$p = 0.00195$**.
- **Exploratory First Check (`F4`, `GSE256271`, $n = 4$ paired NB-UVB FFPE epidermal scrapes):**
  - $S_{\text{McSC}}$: Responding median `0.8008` vs Non-Responding `0.5342` ($\Delta = +0.2441$, $g_z = +0.704$, **`3/4` pairs Responding > Non-Responding**, one-sided Wilcoxon $p = 0.125$; `s_mcsc_lineage`: `3/4` pairs, $g_z = +0.640$, $p = 0.125$).
  - $S_{\text{mel\_diff}}$: Responding median `0.6965` vs Non-Responding `0.1858` ($\Delta = +0.4285$, $g_z = +1.770$, **`4/4` pairs**, $p = 0.0625$ — minimum possible exact one-sided Wilcoxon $p$ for $n = 4$).
  - **Honest interpretation:** `GSE256271` biopsied superficial `1.0 mm²` FFPE epidermal scrapes *after* NB-UVB repigmentation had already occurred in responding lesions (and suffers small-$n$ zero-inflation), so mature epidermal pigment (`S_mel_diff`) is trivially higher post-response. Testing whether **baseline** $S_{\text{McSC}}$ predicts *future* repigmentation independently of `S_mel_diff` and hair-follicle density requires pre-treatment 1 mm biopsies in a prospective paired-lesion study (per `follicular-reservoir-limits-repigmentation`).
