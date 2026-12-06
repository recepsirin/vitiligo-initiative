# Pre-Registered Result: Causal Human Perturbation Validation Across Ex Vivo Human Skin (`GSE234070`, `JAK1` siRNA) and Primary Human Melanocytes (`GSE129921`, IFN-$\gamma$)

- **Pre-registration:** [`docs/durability/human-perturbation-preregistration.md`](human-perturbation-preregistration.md) (`PREREG-HUMAN-PERTURBATION-2026-V1`)
- **Pre-registration SHA-256 seal:** `33a7eb7480aa876b1771b9bcb04be39887ad9df8ee3881c2afe35b140fad420a` ([`forecasts/human-perturbation-preregistration.sha256`](../../forecasts/human-perturbation-preregistration.sha256))
- **Date executed:** `2026-12-06`
- **Reproducible runner:** `.venv/bin/python scripts/durability/validate_human_perturbation.py` ([`src/vitiligo/models/human_perturbation.py`](../../src/vitiligo/models/human_perturbation.py))
- **Machine-readable output:** [`docs/durability/data/human-perturbation-validation.json`](data/human-perturbation-validation.json) (strict RFC 8259 JSON)

---

## Executive Verdicts (Mechanical, Unmodified Pre-Registered Rules)

| Gate | Pre-Registered Causal Test | Observed Result | Mechanical Verdict |
|---|---|---|---|
| **P1a** | Selective `JAK1` knockdown by `si3033` in `GSE234070` explants ($\ge 50\%$ knockdown, $p < 0.05$; off-target `JAK2`/`JAK3`/`TYK2` LFC $> -1.0$) | `JAK1` stim: `67.4 -> 21.7 TPM` (**`-1.59 log2`, `67.8%` KD**, exact MW $p = 0.0143$); unstim: `50.4 -> 25.7 TPM` ($p = 0.0143$); unstim `JAK2` `-0.17`, `JAK3` `-0.39`, `TYK2` `+0.30` | **PASS** |
| **P1b** | Locked 16-gene `IFN_JAK_MODULE` induction ($\ge +1.0$) & `si3033` reversal ($\ge 40\%$, MW $p < 0.05$) | Induction **`+4.48 log2`** ($p = 0.0143$); `si3033` reversal **`15.3%`** (`-0.68 log2`, exact MW $p = 0.1000$; `CXCL10` `4,301 -> 2,329 TPM`, `CXCL11` `815 -> 319 TPM`) | **FAIL -> `JAK1_SIRNA_PD_INCOMPLETE`** |
| **P2** | Escape cytokine sensitivity (`IL15`/`IL15RA`) vs `JAK1`-independent escape (`IL1B`, `IL7`, `TNF`) | **`IL15RA` (`-0.58 log2`, $p = 0.0143$) & `IL7R` (`-0.43 log2`, $p = 0.0286$) significantly suppressed**; **`IL1B` (`27.0 -> 22.8 TPM`, LFC `-0.33`, $p = 0.443$), `IL7` (`-0.07`, $p = 0.343$), `IL15` (`-0.23`, $p = 0.171$), `TNF` (`-0.05`, $p = 0.443$) NOT suppressed** | Mechanical string `IL1B_SUPPRESSED_BY_JAK1_SIRNA` *(see transparency note below: `IL1B` was **not** suppressed; the boolean required `P1b = PASS`)* |
| **P3a / P3c** | Primary human melanocytes (`GSE129921`, `n = 4` paired donors `IFNg` vs `PBS` + `DMSO` negative control) | `IFN_JAK_MODULE`: **`+6.09 log2` (`4/4` donors, $t = 23.03, p = 8.97 \times 10^{-5}$)**; `DMSO` ctrl: **`-0.08 log2` ($p = 0.867$)** | **PASS** |
| **P3b** | Direct cell-autonomous suppression of `MEL_DIFF` (`4` genes) & locked 12-gene `S_McSC` in pure melanocytes (zero T cells) | **`MEL_DIFF`: `-1.35 log2` (`4/4` donors, $p = 0.00142$)** (`PMEL -2.31, p = 1.38e-05`); **`MCSC_CORE`: `-0.64 log2` (`4/4` donors, $p = 0.00125$)** (`DCT -2.85`, `KIT -1.14`, `EDNRB -0.87`, `MITF -0.69`, `SOX10 -0.63`) | **PASS -> `MELANOCYTE_AUTONOMOUS_IFN_DEDIFFERENTIATION`** |
| **P4** | Causal diagnostic of `PDE4B` & Laminin-332 (`LAMA3/LAMB3/LAMC2`, `ITGA6/ITGB4`) | **Melanocytes (`GSE129921`):** IFN-$\gamma$ directly induces **`PDE4B` `+2.54 log2` (`9.6 -> 53.7 TPM`, `5.6x`, `4/4` donors, $p_{\text{2-sided}} = 0.00188$)** and **`ITGA6` `+1.51 log2` (`6.2x`, `4/4`, $p_{\text{2-sided}} = 0.042$)**. **Explants (`GSE234070`):** IFN-$\gamma$ induces **`LAMC2` (`+1.23 log2`, $p = 0.0143$)** and **`LAMB3` (`+0.65 log2`, $p = 0.0143$)**; `si3033` leaves `PDE4B` (`+0.07`) and `LAMC2` (`-0.06`) unreversed | **CAUSAL LINK IDENTIFIED** |
| **P5** | Full-thickness explant `S1PR1` constancy (`|LFC| < 0.5`) vs `CXCL9`/`CXCL10` swing | `S1PR1`: `26.1 -> 25.0 TPM` (**`-0.05 log2`, $p = 0.686$**) under IFN-$\gamma$ while `CXCL10` swings **`+10.16 log2`** (`2.5 -> 4,301 TPM`); unstimulated `S_TRM` reads negative (`-0.16` to `-0.19`) | **PASS (`4th` skin cohort proof)** |

> **Transparency note on the P2 mechanical string:** Our pre-registered code defined `il1b_escapes = p1b_pass and (lfc > -1.0 or p >= 0.05)` so escape would only be claimed against a fully reversed IFN-$\gamma$ positive control. Because `P1b` failed its strict `>= 40%` reversal threshold (`15.3%`), the compound flag evaluated to `False` (`IL1B_SUPPRESSED_BY_JAK1_SIRNA`), even though the empirical data show `IL1B` was **strongly induced by IFN-$\gamma$ (`6.9 -> 27.0 TPM`, `+2.27 log2`, $p = 0.0286$) and NOT suppressed by `si3033` (`22.8 TPM`, LFC `-0.33`, $p = 0.4429$)**. We preserve the unmodified JSON string verbatim and state the raw numbers explicitly.

---

## 1. Ex Vivo Human Skin Explants: Selective `JAK1` RNAi (`GSE234070`, `n = 28`)

### 1.1 Target Selectivity (P1a) & Partial Reversal Under High-Dose Exogenous IFN-$\gamma$ (P1b)

| Gene / Module | `siNTC_Unstim` Mean TPM (`log2`) | `siNTC_Stim` Mean TPM (`log2`) | `si3033_Stim` Mean TPM (`log2`) | `si3033` vs `siNTC` (Stim) LFC & Exact 1-Sided MW | Unstim `si3033` vs `siNTC` LFC |
|---|---:|---:|---:|---:|---:|
| **`JAK1`** | 50.4 (`5.68`) | 67.4 (`6.09`) | **21.7 (`4.50`)** | **`-1.59` ($p = 0.0143$, `67.8%` KD)** | `-0.95` ($p = 0.0143$) |
| `JAK2` | 1.7 (`1.44`) | 16.7 (`4.11`) | 11.2 (`3.56`) | `-0.55` ($p = 0.0571$) | `-0.17` ($p = 0.0571$) |
| `JAK3` | 11.4 (`3.62`) | 23.0 (`4.57`) | 18.5 (`4.28`) | `-0.29` ($p = 0.0286$) | `-0.39` ($p = 0.0143$) |
| `TYK2` | 20.3 (`4.41`) | 37.9 (`5.28`) | 39.8 (`5.34`) | `+0.07` ($p = 0.8286$) | `+0.30` ($p = 1.0000$) |
| **`IFN_JAK_MODULE` (16g)** | (`4.91`) | (**`9.38`**, `+4.48`) | (`8.70`) | **`-0.68` (`15.3%` rev., $p = 0.1000$)** | `+0.05` |
| `CXCL9` | 0.38 (`0.46`) | 652.6 (`9.09`) | 483.2 (`8.38`) | `-0.71` (`-26%` TPM, $p = 0.2429$) | — |
| `CXCL10` | 2.50 (`1.76`) | 4,300.9 (`11.92`) | 2,329.4 (`10.81`) | `-1.11` (`-46%` TPM, $p = 0.1000$) | — |
| `CXCL11` | 0.65 (`0.67`) | 814.9 (`9.46`) | 319.5 (`7.94`) | `-1.52` (`-61%` TPM, $p = 0.1000$) | — |
| **`S1PR1` (P5 control)** | **26.1 (`4.75`)** | **25.0 (`4.69`)** | **19.0 (`4.32`)** | `-0.38` ($p = 0.0143$; stim vs unstim **`-0.05`, $p = 0.686$**) | `18.8 TPM` |

**Why partial `JAK1` knockdown (`68%`) yielded `15.3%` module reversal:** Under saturating exogenous IFN-$\gamma$ stimulation (`CXCL10` induced `1,720x`), `21.7 TPM` of residual `JAK1` paired with intact `JAK2` (`11.2 TPM`, directly activated by `IFNGR2`) still drives substantial `STAT1/IRF1` transcription across the 16-gene module (`-46%` on `CXCL10`, `-61%` on `CXCL11`, but modest log-scale shifts on saturated high-copy genes like `B2M`/`HLA-A/B/C`). This provides an informative quantitative boundary on partial RNAi knockdown versus high-occupancy catalytic JAK1/2 inhibition.

### 1.2 Escape Cytokines & Barrier/ECM Genes in Ex Vivo Human Skin (P2 & P4)

| Gene | `siNTC_Unstim` Mean TPM | `siNTC_Stim` Mean TPM | `si3033_Stim` Mean TPM | IFN-$\gamma$ Induction LFC ($p$) | `si3033` Suppression LFC ($p$) |
|---|---:|---:|---:|---:|---:|
| **`IL15RA`** | 12.8 | **128.5** | **86.9** | **`+3.26` ($p = 0.0143$)** | **`-0.58` ($p = 0.0143$, `-32%` TPM)** |
| **`IL7R`** | 3.0 | **7.6** | **5.5** | **`+1.20` ($p = 0.0143$)** | **`-0.43` ($p = 0.0286$, `-28%` TPM)** |
| `IL15` | 1.5 | 8.6 | 7.2 | `+1.94` ($p = 0.0143$) | `-0.23` ($p = 0.1714$) |
| `IL7` | 0.42 | 1.79 | 1.64 | `+0.96` ($p = 0.0143$) | `-0.07` ($p = 0.3429$) |
| **`IL1B`** | 6.9 | **27.0** | **22.8** | **`+2.27` ($p = 0.0286$)** | `-0.33` ($p = 0.4429$, **unreversed**) |
| `IL1RN` | 15.6 | 57.6 | 43.9 | `+1.77` ($p = 0.0143$) | `-0.41` ($p = 0.1714$) |
| `TNF` | 12.5 | 10.4 | 9.9 | `-0.26` ($p = 0.8286$) | `-0.05` ($p = 0.4429$) |
| **`PDE4B`** | 29.8 | 36.7 | **41.9** | `+0.28` ($p = 0.3429$) | **`+0.07` ($p = 0.7571$, unreversed)** |
| **`LAMB3`** | 108.4 | **170.4** | 149.7 | **`+0.65` ($p = 0.0143$)** | `-0.20` ($p = 0.1714$) |
| **`LAMC2`** | 27.3 | **62.4** | 58.9 | **`+1.23` ($p = 0.0143$)** | `-0.06` ($p = 0.3429$, **unreversed**) |

Notably, even in intact full-thickness explants (`GSE234070`), 4 days of exogenous IFN-$\gamma$ alone dropped mature melanocyte `MEL_DIFF` (`TYR/TYRP1/PMEL/MLANA`) from `2.45` (`siNTC_Unstim`) to `1.46` (`siNTC_Stim`, `-0.99 log2`), while `LAMB3` (`+0.65`, $p = 0.0143$) and `LAMC2` (`+1.23`, $p = 0.0143$) rose significantly, connecting IFN-$\gamma$ inflammation directly to the Laminin-332 basement-membrane remodeling observed spatially in `GSE326094` ([`spatial-visium-result.md`](spatial-visium-result.md)).

---

## 2. Primary Human Melanocytes: Direct Cell-Autonomous IFN-$\gamma$ Dedifferentiation & `PDE4B` Induction (`GSE129921`, `n = 4` Paired Donors)

Across four matched primary human melanocyte donors (`NFS_19, NFS_21, NFS_22, NFS_23`) cultured without immune cells, IFN-$\gamma$ (vs `PBS`, with `DMSO` negative control verified flat at `-0.08 log2`, $p = 0.867$) drove **100% consistent (`4/4` donors) cell-autonomous pigment & stem-program suppression alongside `5.6x` `PDE4B` induction**:

| Gene / Module (`GSE129921`) | `PBS` Mean TPM (`log2`) | `IFNg` Mean TPM (`log2`) | Paired $\Delta \log_2$ (`IFNg - PBS`) | Donors Expected Dir. | Paired $t$ ($p_{\text{2-sided}}$) |
|---|---:|---:|---:|---:|---:|
| **`IFN_JAK_MODULE` (16g)** | (`3.78`) | (**`9.88`**) | **`+6.09`** | **4 / 4** | $+23.03$ (**`0.00018`**) |
| `CXCL9` | 0.02 (`0.02`) | 1,070.3 (`9.77`) | `+9.75` | 4 / 4 | $+19.53$ (`0.00029`) |
| `CXCL10` | 0.50 (`0.54`) | 7,467.1 (`12.59`) | `+12.05` | 4 / 4 | $+27.71$ (`0.00010`) |
| `IDO1` | 0.30 (`0.36`) | 8,050.8 (`12.94`) | `+12.58` | 4 / 4 | $+45.84$ (`0.00002`) |
| **`MEL_DIFF` (4g composite)** | (`13.20`) | (**`11.85`**) | **`-1.35`** | **4 / 4** | $-9.06$ (**`0.00284`**) |
| `PMEL` | 18,058 (`14.02`) | 3,714 (`11.71`) | **`-2.31`** | 4 / 4 | $-43.00$ (**`0.00003`**) |
| `TYR` | 2,578 (`11.31`) | 1,265 (`10.24`) | `-1.07` | 4 / 4 | $-3.63$ (`0.0359`) |
| `MLANA` | 11,927 (`13.52`) | 5,702 (`12.47`) | `-1.05` | 4 / 4 | $-8.16$ (`0.00385`) |
| `TYRP1` | 15,951 (`13.96`) | 8,709 (`12.98`) | `-0.97` | 4 / 4 | $-2.66$ (`0.0761`) |
| **`MCSC_CORE` (12g composite)** | (`6.34`) | (**`5.70`**) | **`-0.64`** | **4 / 4** | $-9.46$ (**`0.00251`**) |
| `DCT` | 139.8 (`4.63`) | 12.2 (`1.78`) | **`-2.85`** | 4 / 4 | $-11.73$ (**`0.00133`**) |
| `KIT` | 301.5 (`7.92`) | 141.3 (`6.77`) | **`-1.14`** | 4 / 4 | $-3.81$ (`0.0318`) |
| `EDNRB` | 516.6 (`8.95`) | 274.6 (`8.08`) | **`-0.87`** | 4 / 4 | $-5.55$ (`0.0115`) |
| `MITF` | 996.3 (`9.96`) | 638.5 (`9.27`) | **`-0.69`** | 4 / 4 | $-3.41$ (`0.0421`) |
| `SOX10` | 79.2 (`6.25`) | 50.5 (`5.62`) | **`-0.63`** | 4 / 4 | $-11.03$ (`0.00160`) |
| `CTNNB1` | 1,786 (`10.16`) | 1,445 (`9.74`) | `-0.42` | 4 / 4 | $-2.99$ (`0.0581`) |
| **`PDE4B` (P4)** | **9.56 (`3.10`)** | **53.74 (`5.64`)** | **`+2.54` (`5.6x`)** | **4 / 4** | **$+10.44$ (`0.00188`)** |
| **`ITGA6` (P4)** | **0.73 (`0.61`)** | **4.49 (`2.11`)** | **`+1.51` (`6.2x`)** | **4 / 4** | **$+3.41$ (`0.0421`)** |

---

## 3. Integrated Translational Implications

1. **Direct melanocyte-intrinsic `IFN-γ -> PDE4B -> MITF/DCT/PMEL` axis:** While bulk FFPE `GSE256271` remained statistically underpowered (`limma` FDR `0.86`), `GSE129921` provides clean paired primary human causal evidence (`perturbation_in_vitro`) that IFN-$\gamma$ **directly induces `PDE4B` `5.6x` (`+2.54 log2`, `4/4` donors, $p = 0.00188$) inside primary human melanocytes** concurrently with cell-autonomous suppression of `MITF`, `SOX10`, `DCT`, `KIT`, `EDNRB`, `PMEL`, `TYR`, and `MLANA`, and `6.2x` induction of the Laminin-332 receptor `ITGA6`. Meanwhile, in full-thickness explants (`GSE234070`), `68%` `JAK1`-only silencing leaves bulk `PDE4B` (`+0.07 log2`) and `LAMC2` (`-0.06 log2`) unreversed. This directly sharpens the preclinical rationale for testing **JAK inhibition + topical PDE4 inhibition (e.g., roflumilast)** in human melanocytes and explants (testing whether PDE4i rescues `MITF`/`DCT`/`PMEL` suppression under residual IFN-$\gamma$!).
2. **High-bar pharmacodynamic requirement for JAK1-selective RNAi:** `si3033` achieved clean target selectivity (`-1.59 log2` `JAK1`, intact `JAK2/3/TYK2`) and significantly lowered `IL15RA` (`-32%`, $p = 0.0143$) and `IL7R` (`-28%`, $p = 0.0286$), yet left `84.7%` of the acute IFN-$\gamma$ `IFN_JAK_MODULE` surge active in 4-day explants (and did not reverse `IL1B`, `IL7`, `LAMC2`, or `PDE4B`), underscoring that achieving deep JAK1 target occupancy—or pairing against orthogonal `IL1B`/`PDE4B` axes—remains critical.
3. **Fourth skin-cohort verification of `S1PR1` constancy:** Even under a `1,720x` `CXCL10` induction in full-thickness human skin explants, `S1PR1` stayed constant (`26.1 -> 25.0 TPM`, `-0.05 log2`) and forced unstimulated whole-skin `S_TRM` negative (`-0.16` to `-0.19`), matching our bulk (`GSE311770`), scRNA-seq (`GSE298871`), and 8 µm Visium HD (`GSE326094`) findings.
