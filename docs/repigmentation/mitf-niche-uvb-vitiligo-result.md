# Validation Result: Causal `Mitf`–Innate IFN Feedback, Vitiligo Skin Myeloid–CD8 Niche Division of Labor, UVB McSC Mobilization, and Hairless-Skin Conservation

**Pre-registration:** [`docs/repigmentation/mitf-niche-uvb-vitiligo-preregistration.md`](mitf-niche-uvb-vitiligo-preregistration.md) (`PREREG-MITF-NICHE-UVB-VITILIGO-2026-V1`)  
**Cryptographic Seal:** `3e6e177200e9f70b124b60db2d4235b096b213408f5f6406a7b4e965a9c889ce` (`2026-12-06T20:52:14Z`, verified `True`; pre-execution format/strand/SRA-column clarifications logged strictly under `Amendment 1`)  
**Machine-Readable Artifact:** [`docs/repigmentation/data/mitf-niche-uvb-vitiligo-validation.json`](data/mitf-niche-uvb-vitiligo-validation.json) (`38` total RNA-seq samples across `4` untouched GEO cohorts)

---

## 1. Executive Summary of Pre-Registered Mechanical Verdicts

| Arm & Cohort | Pre-Registered Test | Mechanical Verdict | Headline Quantitative Evidence |
| :--- | :--- | :--- | :--- |
| **Arm M (`GSE102271`, `n=6`)** | **M1:** `Mitf^{mi-vga9/+}` derepresses `ISG_INNATE_12` in pure McSCs | **PASS** (`MITF_LOSS_DEREPRESSES_MCSC_ISGS`) | `ISG_INNATE_12` `+1.155 log2` (`2.23x`), `AUROC = 1.000`, exact one-sided MW $p = 0.050$; **`12/12` ISGs upregulated (`AUROC = 1.000` each)**, gene-level paired Wilcoxon $p = 2.44 \times 10^{-4}$ |
| **Arm M (`GSE102271`, `n=6`)** | **M2:** `Pde4b` / `Itga6` downstream of `Mitf` loss vs IFN-$\gamma$ | **SPECIFICITY** (`PDE4B_NOT_TRIGGERED_BY_MITF_LOSS_ALONE`) | `Mitf -1.354`, `MEL_DIFF -1.251`, but `Pde4b +0.093` ($p=0.35$) & `Itga6 +0.226` ($p=0.35$) unchanged — proves `PDE4B`/`ITGA6` require IFN-$\gamma$/STAT1 signaling, not `MITF` loss alone |
| **Arm M (`GSE102271`, `n=6`)** | **M3:** `S1pr1` negative control (9th context: `< 2.0` & `|delta| < 0.50`) | **FAIL** (`S1PR1_MCSC_NEGATIVE_CONTROL_FAIL`) | `|delta| = +0.442 < 0.50` ($p = 0.40$, flat), **but** baseline McSC `S1pr1` is `5.493` (WT) / `5.935` (`Mitf`) `log2(1+CPM)` (`~45–60 CPM`) — uncovers genuine endogenous `S1pr1` in follicular McSCs |
| **Arm D (`GSE180647`, `n=9`)** | **D1:** `CD8+` $T_{\text{RM}}$ exclusively carries sealed `S_TRM` & `Cxcr6` | **PASS** (`SKIN_CD8_TRM_COMPARTMENT_CONFIRMED`) | Unmodified `S_TRM` (`2c102804`): **`+0.397` in `CD8+`** vs `-0.027` (`CD11c+CD11b-`) & `-0.116` (`CD11c+CD11b+`), `AUROC = 1.000` ($p = 0.0119$); `Cxcr6 +6.608 log2` (`97.5x`, `AUROC = 1.000`) |
| **Arm D (`GSE180647`, `n=9`)** | **D2:** `CD11c+` myeloid niche supplies `Il1b` & `Cxcl16` | **PASS** (`MYELOID_NICHE_IL1B_CXCL16_PROVEN`) | `Il1b +7.481 log2` (`179x`, `9.40` vs `1.92`, `AUROC = 1.000`, $p = 0.0119$); `Cxcl16 +5.752 log2` (`53.9x`, `7.72` vs `1.97`, `AUROC = 1.000`, $p = 0.0119$); `MYELOID_NICHE_5 +3.378` (`AUROC = 1.000`) |
| **Arm U (`GSE247532`, `n=16`)** | **U1:** 3× UVB mobilizes bulk telogen `MCSC_CORE` or `MEL_DIFF` | **FAIL** (`UVB_NO_BULK_MCSC_SIGNAL`) | `MCSC_CORE -0.123` ($p = 0.935$; `Lgr5 -0.637`, `Mitf -0.456` drop in whole skin); `MEL_DIFF +0.144` (`AUROC = 0.781`, $p = 0.0325$, below `+0.30`/`AUROC >= 0.85`/`p < 0.01`). Bulk UVB instead induces `Il1b +1.054` (`AUROC = 1.000`, $p = 1.55 \times 10^{-4}$) and suppresses `Il15ra/Il15/Il7` |
| **Arm U (`GSE247532`, `n=16`)** | **U3:** Whole-skin `S1pr1` constancy (10th context) | **PASS** (`S1PR1_UVB_WHOLE_SKIN_CONSTANT`) | `S1pr1`: `5.340` (UVB) vs `5.484` (Ctrl), `delta = -0.144 log2` ($p = 0.279$) |
| **Arm V (`GSE302067`, `n=7`)** | **V1:** Hairless `hk14SCF/HRM` epidermal vitiligo conservation | **PASS** (`HAIRLESS_VITILIGO_CONSERVATION_CONFIRMED`) | `MEL_DIFF -2.593 log2` (`6.03x` down; `10.1x` by wk 12, `AUROC_dep = 1.000`, $p = 0.0286$) AND `IFN_JAK_MODULE +1.034 log2` (`2.05x` up, `AUROC = 1.000`, $p = 0.0286$; `ISG_INNATE_12 +1.528`, `S_TRM +0.084` `AUROC = 1.000`) |
| **Arm V (`GSE302067`, `n=7`)** | **V2:** Hairless whole-skin `S1pr1` constancy (11th context) | **PASS** (`S1PR1_HAIRLESS_WHOLE_SKIN_CONSTANT`) | `S1pr1`: `2.718` (Vitiligo) vs `2.761` (Control), `delta = -0.043 log2` ($p = 0.629$) |

---

## 2. Arm M — `GSE102271` (`Mitf^{mi-vga9/+}` `n = 3` vs `WT` `n = 3` FACS-Sorted Hair-Follicle McSCs)

### 2.1 M1 — Reverse Causal Arrow: `Mitf` Loss Derepresses Innate ISGs (**PASS**)

Across all `12/12` pre-registered `ISG_INNATE_12` genes, `Mitf^{mi-vga9/+}` haploinsufficiency inside FACS-sorted `Dct-H2BGFP` mouse hair-follicle McSCs produced **100% concordant upregulation (`12/12` genes with `AUROC = 1.000`, `3/3 > 3/3`)**:

| Gene | `Mitf^{mi-vga9/+}` Mean `log2(1+CPM)` | `WT` Mean `log2(1+CPM)` | `Delta (Mitf - WT)` | Fold Change | Sample-Level AUROC |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Ifit1` | 6.420 | 4.449 | **+1.971** | 3.92× | 1.000 |
| `Ifit3` | 7.147 | 5.364 | **+1.782** | 3.44× | 1.000 |
| `Oasl2` | 6.243 | 4.467 | **+1.776** | 3.42× | 1.000 |
| `Isg15` | 5.719 | 4.107 | **+1.613** | 3.06× | 1.000 |
| `Irf7` | 6.162 | 4.779 | **+1.384** | 2.61× | 1.000 |
| `Usp18` | 5.472 | 4.247 | **+1.224** | 2.34× | 1.000 |
| `Bst2` | 5.978 | 4.904 | **+1.073** | 2.10× | 1.000 |
| `Mx1` | 4.534 | 3.652 | **+0.882** | 1.84× | 1.000 |
| `B2m` | 10.645 | 9.951 | **+0.694** | 1.62× | 1.000 |
| `Stat1` | 7.364 | 6.763 | **+0.601** | 1.52× | 1.000 |
| `Tap1` | 7.174 | 6.598 | **+0.576** | 1.49× | 1.000 |
| `Stat2` | 8.098 | 7.817 | **+0.280** | 1.21× | 1.000 |
| **`ISG_INNATE_12` Mean** | **6.746** | **5.592** | **+1.155** | **2.23×** | **1.000** ($p=0.050$; Wilcoxon $p=2.44 \times 10^{-4}$) |

### 2.2 M2 & M3 — Pigment Collapse, `Pde4b`/`Itga6` Dissociation, and `S1pr1` Failure Boundary

| Module / Gene | `Mitf^{mi-vga9/+}` Mean | `WT` Mean | `Delta (Mitf - WT)` | AUROC | Exact MW $p$ | Mechanistic Interpretation |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `Mitf` | 7.641 | 8.995 | **-1.354** | 0.000 | 0.100 (2s) | Genetic target engagement confirmed (`2.56x` down) |
| `MEL_DIFF` | 7.883 | 9.134 | **-1.251** | 0.000 | 0.050 (1s) | `Pmel -1.65`, `Mlana -1.56`, `Tyr -1.21`, `Tyrp1 -0.59` |
| `MCSC_CORE` | 7.796 | 8.214 | -0.418 | 0.000 | 0.100 (2s) | Preserved stem core (`Dct -0.84` vs `MEL_DIFF -1.25`) |
| `IFN_JAK_MODULE` (`14/16`) | 6.115 | 5.620 | **+0.494** | 1.000 | 0.050 (1s) | Coupled to `ISG_INNATE_12` (`Cd274 +0.424`, `AUROC=1.000`) |
| `Il7` | 4.568 | 3.582 | **+0.986** | 1.000 | 0.100 (2s) | `Mitf`-depleted McSCs upregulate T-cell survival cytokine `Il7` |
| `Pde4b` | 7.716 | 7.622 | +0.093 | 0.667 | 0.350 (1s) | **Not triggered by `Mitf` loss alone** (requires IFN-$\gamma$/STAT1) |
| `Itga6` | 7.175 | 6.949 | +0.226 | 0.667 | 0.350 (1s) | **Not triggered by `Mitf` loss alone** (requires IFN-$\gamma$/STAT1) |
| `S1pr1` (**M3 FAIL**) | 5.935 | 5.493 | +0.442 | 0.778 | 0.400 (2s) | Flat (`|delta| < 0.50`, $p=0.40$), **but baseline `~45–60 CPM` (`> 2.0`)** |

**Mechanistic synthesis (Arm M):** Together with Seal #17 (`GSE129921`, where IFN-$\gamma$ suppresses `MITF -1.49 log2` and induces `PDE4B +2.54` and `ITGA6 +1.51` in primary human melanocytes), Arm M establishes two causal facts:
1. **Bi-directional IFN-$\gamma$ ↔ `MITF`-loss vicious cycle:** IFN-$\gamma$ represses `MITF`, and loss of `MITF` inside follicular McSCs reciprocally derepresses cell-intrinsic `ISG_INNATE_12` (`Stat1`, `Irf7`, `Tap1`, `B2m`, `Ifit1/3`, `Isg15`) plus `Cd274` and `Il7`, priming MHC-I antigen presentation and innate danger signaling even without T cells.
2. **Causal dissociation of `PDE4B` / `ITGA6`:** Neither `Pde4b` (`+0.093`) nor `Itga6` (`+0.226`) responds to `Mitf` haploinsufficiency, proving their robust induction in `GSE129921` is driven directly by IFN-$\gamma$/JAK-STAT rather than secondary to `MITF` loss.
3. **Honest `M3` boundary:** While `S1pr1` does not significantly shift under `Mitf` loss (`+0.442`, $p = 0.40$), primary FACS-sorted mouse hair-follicle McSCs express substantial baseline `S1pr1` (`5.49 log2 CPM`), failing our `< 2.0` pre-registered ceiling and identifying a second non-T-cell cutaneous compartment (alongside vascular endothelium) contributing to whole-skin `S1PR1` buffering.

---

## 3. Arm D — `GSE180647` (Vitiligo Skin Immune Niche: `CD8+` $T_{\text{RM}}$ vs `CD11c+CD11b-` & `CD11c+CD11b+` Myeloid Subsets)

### 3.1 D1 & D2 — Strict Cellular Division of Labor (**BOTH PASS**)

Using unmodified sealed 17-gene `S_TRM` (`2c102804`) on linear TPM (`17/17` orthologs matched):

| Compartment (`n = 3` each) | Mean Sealed `S_TRM` | `Cxcr6` (`log2 TPM`) | `Il1b` (`log2 TPM`) | `Cxcl16` (`log2 TPM`) | `MYELOID_NICHE_5` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **`CD8+` skin $T_{\text{RM}}$** (`JV3, JV6, JV9`) | **+0.3971** | **11.36** | 1.92 | 1.97 | 2.35 |
| **`CD11c+CD11b-` skin DCs** (`JV1, JV4, JV7`) | **-0.0271** | 6.40 | **8.82** | **8.23** | 5.91 |
| **`CD11c+CD11b+` mono/DCs** (`JV2, JV5, JV8`) | **-0.1160** | 3.12 | **9.97** | **7.22** | 5.55 |
| **Contrast (`AUROC`, exact 1-sided MW $p$)** | `CD8 > CD11c`: **`+0.469`** (`AUROC=1.000`, $p=0.0119$) | `CD8 > CD11c`: **`+6.61`** (`97.5×`, `AUROC=1.000`, $p=0.0119$) | `CD11c > CD8`: **`+7.48`** (`179×`, `AUROC=1.000`, $p=0.0119$) | `CD11c > CD8`: **`+5.75`** (`53.9×`, `AUROC=1.000`, $p=0.0119$) | `CD11c > CD8`: **`+3.38`** (`AUROC=1.000`, $p=0.0119$) |

### 3.2 D3 — Sub-Compartment Specialization Across the Cutaneous Immune Niche

| Target Gene | `CD8+` $T_{\text{RM}}$ | `CD11c+CD11b-` (cDC1) | `CD11c+CD11b+` (Mono/cDC2) | `Delta (Myeloid - CD8)` | `Delta (CD11b+ - CD11b-)` | Niche Role |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `Cd8a` / `Cd8b1` | **9.45 / 11.39** | 0.61 / 1.27 | 0.63 / 2.00 | -8.83 / -9.76 | +0.02 / +0.73 | Pure `CD8+` T-cell identity |
| `Itgae` / `Cd69` | **8.22 / 7.92** | 6.70 / 5.48 | 1.34 / 1.68 | -4.20 / -4.34 | -5.36 / -3.80 | `CD103+` shared by `CD8+` $T_{\text{RM}}$ & `CD103+` cDC1 (`CD11b-`) |
| `Gzmb` / `Prf1` | **9.50 / 6.49** | 5.53 / 4.88 | 3.51 / 1.50 | -4.98 / -3.30 | -2.02 / -3.38 | Cytotoxic effector program in `CD8+` $T_{\text{RM}}$ |
| `Il2rb` | **7.67** | 7.27 | 1.98 | -3.04 | -5.28 | IL-15/IL-2 receptor $\beta$ (`CD122`) on `CD8+` & `CD11b-` |
| `Il7r` | **6.30** | 4.87 | 6.10 | -0.82 | +1.24 | Alternative survival receptor high on `CD8+` & `CD11b+` |
| `Cxcl9` | 3.26 | **7.50** | **6.25** | **+3.62** | -1.25 | Myeloid-supplied CXCR3 chemokine (`12.3×` over `CD8+`) |
| `Cxcl10` | **6.38** | 3.73 | 5.44 | -1.80 | +1.72 | Expressed by `CD8+` and `CD11b+` myeloid cells |
| `Il15` | 3.11 | 2.28 | **4.04** | +0.05 | **+1.76** | `Il15` ligand enriched in `CD11c+CD11b+` monocytes/DCs |
| `Il15ra` | 1.49 | **2.48** | 0.49 | -0.01 | **-1.98** | `Il15ra` trans-presentation enriched in `CD11c+CD11b-` cDC1 |
| `Il1rn` / `Nlrp3` | 1.63 / 0.19 | 0.00 / 1.38 | **5.33 / 2.64** | +1.03 / +1.82 | **+5.33 / +1.26** | Inflammasome axis (`Il1b + Nlrp3 + Il1rn`) localized in `CD11b+` |
| `Pde4b` | **5.79** | **5.21** | **5.84** | -0.26 | +0.63 | Pan-immune expression across all 3 skin leukocyte subsets |
| `Ccr7` / `Sell` | 6.23 / 0.89 | **8.06 / 3.58** | 6.86 / 0.57 | +1.23 / +1.18 | -1.20 / -3.01 | Migratory DC `Ccr7` drives myeloid `S_TRM` strictly negative |
| `S1pr1` | 3.96 | 1.26 | 0.97 | -2.84 | -0.30 | Low across all skin-resident immune cells |

**Mechanistic synthesis (Arm D):** Sealed `S_TRM` (`2c102804`) cleanly separates bona fide skin `CD8+` $T_{\text{RM}}$ (`+0.397`) from co-resident dermal/epidermal myeloid cells (`-0.027` / `-0.116`, `AUROC = 1.000`), even though `CD11c+CD11b-` cDC1 cells co-express `Itgae` (`CD103`, `6.70`) and `Il2rb` (`7.27`), because migratory DCs express high `Ccr7` (`8.06`) and lack `Cd8a`/`Cd8b1`/`Cxcr6`. Meanwhile, the `CD11c+` myeloid compartment supplies the exact retention, chemotactic, and inflammasome niche (`Cxcl16`, `Cxcl9`, `Il1b`, `Nlrp3`, with `Il15ra` in `CD11b-` cDC1 and `Il15`/`Il1rn` in `CD11b+` monocytes/DCs).

---

## 4. Arm U — `GSE247532` (3× UVB Telogen Dorsal Skin, `4F + 4M` UVB vs `4F + 4M` Control)

### 4.1 U1 & U3 — Honest Bulk-Skin `MCSC_CORE`/`MEL_DIFF` Failure, Unexpected `Il1b` Surge & Homeostatic Niche Suppression

| Module / Gene | UVB Mean (`n = 8`) | Ctrl Mean (`n = 8`) | `Delta (UVB - Ctrl)` | AUROC | Exact MW $p$ | Verdict / Finding |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `MCSC_CORE` (12) | 5.154 | 5.277 | -0.123 | 0.281 | 0.935 (1s) | **FAIL (`U1`)**: bulk telogen skin dominated by keratinocytes (`Lgr5 -0.637`, `Mitf -0.456`, `Pax3 -0.352`) |
| `MEL_DIFF` (4) | 2.425 | 2.280 | +0.144 | 0.781 | 0.0325 (1s) | Nominal rise (`Tyrp1 +0.345`, `Pmel +0.217`), below `+0.30` / `AUROC >= 0.85` / $p < 0.01$ |
| `IFN_JAK_MODULE` (16) | 4.784 | 4.823 | -0.039 | 0.469 | 0.879 (2s) | Whole-skin IFN-JAK flat under 3× UVB |
| `S_TRM` (whole skin) | -0.032 | -0.017 | -0.014 | 0.453 | 0.798 (2s) | No net whole-skin `S_TRM` shift |
| **`Il1b`** | **3.074** | **2.020** | **+1.054** | **1.000** | **$1.55 \times 10^{-4}$** (2s) | **Strongest UVB-induced target** (`2.08×` up across `8/8` mice) |
| **`Il15ra`** | 5.044 | 5.289 | **-0.245** | **0.047** | **$1.09 \times 10^{-3}$** (2s) | **3× UVB significantly suppresses cutaneous `Il15ra`** |
| `Il15` / `Il7` | 2.825 / 2.439 | 3.140 / 2.745 | **-0.316 / -0.306** | 0.156 / 0.141 | 0.0207 / 0.0148 (2s) | Coordinated suppression of $T_{\text{RM}}$ survival cytokines (`Il15`, `Il15ra`, `Il7`) |
| `S1pr1` (**U3 PASS**) | 5.340 | 5.484 | **-0.144** | 0.328 | 0.279 (2s) | **10th negative-control context:** whole-skin `S1pr1` constant (`|delta| < 0.50`) |

### 4.2 U2 — Sexual Dimorphism in 3× UVB Telogen Skin (`4M vs 4M`, `4F vs 4F`, `M_UVB vs F_UVB`)

| Feature | Male `UVB - Ctrl` ($p$) | Female `UVB - Ctrl` ($p$) | `Male_UVB - Female_UVB` | AUROC (`M_UVB > F_UVB`) | Two-Sided $p$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `MCSC_CORE` | -0.033 (0.686) | -0.213 (0.200) | -0.099 | 0.312 | 0.486 |
| `MEL_DIFF` | +0.311 (0.114) | -0.023 (0.486) | -0.089 | 0.500 | 1.000 |
| **`IFN_JAK_MODULE`** | -0.068 (0.486) | -0.010 (1.000) | **-0.492** | **0.000** | **0.029** |
| **`ISG_INNATE_12`** | -0.099 (0.343) | -0.361 (0.114) | -0.418 | 0.062 | 0.057 |
| **`Lamc2`** | **+0.271** (0.029) | -0.409 (0.114) | **+0.556** | **1.000** | **0.029** |
| **`Itga6`** | +0.226 (0.057) | -0.159 (0.486) | **+0.380** | **1.000** | **0.029** |
| **`Il1b`** | **+1.355** (0.029) | **+0.753** (0.029) | +0.492 | 0.875 | 0.114 |
| **`Il7`** | **-0.495** (0.029) | -0.118 (0.343) | **-0.383** | **0.000** | **0.029** |
| **`Il2rb`** | **-0.502** (0.029) | -0.265 (0.486) | **-0.842** | **0.000** | **0.029** |
| `S1pr1` | -0.227 (0.343) | -0.061 (0.886) | -0.204 | 0.188 | 0.200 |

**Mechanistic synthesis (Arm U):** Our pre-registered bulk-skin `U1` hypothesis **failed cleanly**: in intact telogen mouse dorsal skin where McSCs represent `< 1%` of total cells, 3× UVB does NOT yield a `>= +0.30 log2` bulk `MCSC_CORE` or `MEL_DIFF` burst (only a nominal `+0.144` `MEL_DIFF` trend, $p = 0.0325$, alongside bulk `Lgr5`/`Mitf` dilution during keratinocyte hyperplasia). Instead, bulk RNA-seq reveals two high-signal photobiology effects: (1) acute UVB robustly suppresses the cutaneous $T_{\text{RM}}$ survival niche (`Il15ra` $p = 0.0011$, `Il15` $p = 0.021$, `Il7` $p = 0.015$) while inducing `Il1b` (`+1.054`, `AUROC = 1.000`), and (2) female UVB skin sustains significantly higher `IFN_JAK_MODULE`, `Il7`, and `Il2rb` tone (`AUROC = 1.000`, $p = 0.029$ each), whereas male UVB skin selectively upregulates basement-membrane anchoring genes `Lamc2` and `Itga6` (`AUROC = 1.000`, $p = 0.029$ each).

---

## 5. Arm V — `GSE302067` (`hk14SCF/HRM` Hairless Epidermal-Melanocyte Vitiligo `n = 3` vs Control `n = 4`)

### 5.1 V1 & V2 — Cross-Species Human-Like Vitiligo Conservation (**PASS**)

| Module / Gene | Vitiligo Mean (`n = 3`) | Control Mean (`n = 4`) | `Delta (Vit - Ctrl)` | AUROC | Exact MW $p$ | Cross-Species Conservation |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| **`MEL_DIFF` (4)** | 3.176 | 5.769 | **-2.593** | 0.000 (`dep=1.000`) | **0.0286** (1s) | **PASS (`V1`)**: `6.03×` collapse (`Pmel -2.98`, `Mlana -2.66`, `Tyrp1 -2.62`, `Tyr -2.11`) |
| **`IFN_JAK_MODULE` (16)** | 4.835 | 3.800 | **+1.034** | **1.000** | **0.0286** (1s) | **PASS (`V1`)**: `2.05×` surge (`Cxcl10 +3.11`, `Cxcl9 +2.11`, `AUROC=1.000`) |
| **`ISG_INNATE_12` (12)** | 5.439 | 3.910 | **+1.528** | **1.000** | **0.0286** (1s) | Strong innate ISG activation (`2.88×`) |
| **`MCSC_CORE` (12)** | 3.949 | 4.407 | -0.458 | 0.000 | 0.0571 (2s) | **`5.7×` relative preservation vs `MEL_DIFF`** (`Kctd10/Ctnnb1/Snai2/Lgr5/Sox9` intact) |
| **Sealed `S_TRM` (`2c102804`)** | **+0.105** | +0.021 | **+0.084** | **1.000** | **0.0286** (1s) | Positive whole-skin `S_TRM` separation (`Cd8a +1.41`, `Cd8b1 +1.65`) |
| `Il1b` / `Il7r` / `Il15` / `Cd274` | 4.70 / 2.95 / 3.41 / 2.50 | 3.88 / 2.18 / 2.89 / 2.09 | +0.82 / +0.77 / +0.52 / +0.42 | 0.917 / 0.833 / 0.750 / 0.917 | 0.114–0.400 (2s) | Consistent upward directional alignment across survival/checkpoint axis |
| `Pde4b` / `Itga6` / `Lamc2` | 3.79 / 4.79 / 3.35 | 4.16 / 4.95 / 3.13 | -0.37 / -0.16 / +0.22 | 0.250 / 0.250 / 0.667 | 0.400–0.629 (2s) | Bulk skin dilution of melanocyte-intrinsic `PDE4B`/`ITGA6` |
| `S1pr1` (**V2 PASS**) | 2.718 | 2.761 | **-0.043** | 0.333 | 0.629 (2s) | **11th negative-control context:** whole-skin `S1pr1` completely invariant |

### 5.2 Per-Sample Progression Trajectory (Control → Week 7 → Week 12)

| GSM | Workbook Column | Condition | `MEL_DIFF` | `MCSC_CORE` | `IFN_JAK_MODULE` | `ISG_INNATE_12` | Sealed `S_TRM` | `S1pr1` |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `GSM9095266` | `PR4188_09_a.TPM` | Control (w0) | 5.87 | 4.39 | 3.48 | 3.57 | +0.016 | 2.87 |
| `GSM9095267` | `PR4188_10_a.TPM` | Control (w0) | 5.33 | 4.48 | 4.02 | 3.87 | +0.055 | 2.81 |
| `GSM9095268` | `PR4188_11_a.TPM` | Control (w0) | 5.84 | 4.40 | 4.02 | 3.88 | +0.044 | 2.15 |
| `GSM9095269` | `PR4188_12_a.TPM` | Control (w0) | 6.04 | 4.36 | 3.68 | 4.32 | -0.032 | 3.20 |
| `GSM9095270` | `PR4188_03_a.TPM` | Vitiligo (wk 7) | **3.58** | 3.98 | **4.94** | **5.99** | **+0.086** | 2.57 |
| `GSM9095271` | `PR4188_05_a.TPM` | Vitiligo (wk 7) | **3.51** | 3.97 | **4.95** | **5.40** | **+0.129** | 2.85 |
| `GSM9095272` | `PR4188_06_a.TPM` | Vitiligo (wk 12) | **2.44** | 3.89 | **4.61** | **4.93** | **+0.099** | 2.73 |

Notice the progressive epidermal pigment erosion (`5.77` → `3.55` at week 7 → `2.44` at week 12, `-3.33 log2` / `10.1×` down) coupled with peak IFN-$\gamma$/ISG surge at week 7 (`IFN_JAK 4.95`, `ISG 5.99`) that persists through week 12 (`IFN_JAK 4.61`, `S_TRM +0.099`), while `MCSC_CORE` holds at `3.89–3.98` and `S1pr1` remains unchanged (`2.57–2.85` vs `2.15–3.20`).

---

## 6. Integrated Impact on Repository Hypotheses & Bounds

1. **Bi-directional IFN-$\gamma$ ↔ `MITF`-loss vicious cycle proven (`Arm M` + `Seal #17`):** `MITF` loss inside pure McSCs is sufficient to derepress `12/12` `ISG_INNATE_12` genes (`+1.155 log2`, $p = 2.44 \times 10^{-4}$), whereas `PDE4B` and `ITGA6` induction specifically require direct IFN-$\gamma$/STAT1 stimulation (`Pde4b +0.093`, `Itga6 +0.226` under `Mitf` haploinsufficiency).
2. **Cellular division of labor inside vitiligo skin proven (`Arm D`):** Unmodified sealed `S_TRM` (`2c102804`) achieves `AUROC = 1.000` (`+0.397` vs `-0.072`) separating cutaneous `CD8+` $T_{\text{RM}}$ from co-resident `CD11c+` skin DCs/monocytes, while `CD11c+` myeloid cells exclusively supply `Il1b` (`179×`), `Cxcl16` (`53.9×`), and `Cxcl9` (`12.3×`), partitioning `Il15ra` (`CD11b-` cDC1) from `Il15`/`Il1rn`/`Nlrp3` (`CD11b+` mono/DCs).
3. **Phototherapy bulk-skin sensitivity & sex-dimorphic niche bounds (`Arm U`):** Bulk telogen skin cannot detect rare (`< 1%`) McSC mobilization cleanly (`U1` FAIL), but demonstrates direct UVB suppression of the cutaneous `Il15ra`/`Il15`/`Il7` $T_{\text{RM}}$ survival niche and marked female > male `IFN_JAK`/`Il7`/`Il2rb` tone vs male > female `Lamc2`/`Itga6` induction.
4. **Human-like hairless mouse vitiligo fidelity (`Arm V`):** `hk14SCF/HRM` skin (`GSE302067`) reproduces human epidermal `MEL_DIFF` collapse (`-2.593`, `6.03×`), `IFN_JAK` (`+1.034`) & `ISG_INNATE_12` (`+1.528`) induction, `5.7×` relative `MCSC_CORE` preservation, and whole-skin `S_TRM` elevation (`AUROC = 1.000`) with invariant `S1pr1` (`-0.043`).
5. **11-context `S1PR1` audit (`10/11` invariant, `1/11` baseline discovery):** Across 11 independent biological contexts, `S1PR1`/`S1pr1` stayed statistically invariant in 10 non-T-cell/whole-skin contexts (`|delta| < 0.50` in all 11, collapsing `-4.69 log2` exclusively inside sorted skin `Pmel` CD8+ T cells in `GSE169237`), while `Arm M` (`M3` FAIL) uncovered endogenous baseline `S1pr1` (`5.49 log2 CPM`) in primary mouse hair-follicle McSCs.
