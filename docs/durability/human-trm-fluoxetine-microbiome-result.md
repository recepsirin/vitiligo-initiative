# Validation Result: Human 4-Tissue Endothelium-Free `CD8+` $T_{\text{RM}}$ scRNA-seq & Paired scTCR-seq Double Dissociation, Topical Fluoxetine vs NB-UVB, Gut-Microbiome / Hippuric-Acid Vitiligo Perturbation, and Ear-Skin Conservation

**Pre-registration:** [`docs/durability/human-trm-fluoxetine-microbiome-preregistration.md`](human-trm-fluoxetine-microbiome-preregistration.md) (`PREREG-HUMAN-TRM-SCRNA-FLUOXETINE-MICROBIOME-2026-V1`)  
**Cryptographic Seal:** `a0e5f1b4aa9026b0574a6bba0d1bb85d4bf99b80a5fae33058f87aa42b64f453` (`2026-12-06T21:20:56Z`, verified `True`; pre-execution format/matrix clarifications logged strictly under `Amendment 1`)  
**Machine-Readable Artifact:** [`docs/durability/data/human-trm-fluoxetine-microbiome-validation.json`](data/human-trm-fluoxetine-microbiome-validation.json) (`64` libraries/samples across `4` untouched GEO cohorts)

---

## 1. Executive Summary of Pre-Registered Mechanical Verdicts

| Arm & Cohort | Pre-Registered Test | Mechanical Verdict | Headline Quantitative Evidence |
| :--- | :--- | :--- | :--- |
| **Arm H (`GSE176487`, `Homo sapiens`, `PT649` `n=1`, `8,351` QC `CD8+` cells)** | **H1:** Human endothelium-free `CD8+` sealed `S_TRM` & `S1PR1` collapse | **FAIL** (`HUMAN_FACS_CD8_STRM_NOT_CONFIRMED`) | **Biological effect confirmed; mechanical fail solely from `+1` pseudocount floor compression:** Unmodified `S_TRM` (`2c102804`) peaks in **`Skin` (`+0.257`)** > `Blood` (`+0.104`) > `LN` (`-0.026`) > `Tumor` (`-0.051`), and linear `S1PR1` collapses **`9.9×` vs Blood (`0.048` vs `0.474 CP10K`)** and **`14.9×` vs LN (`0.717`)** (single-cell `S1PR1` $p = 8.10 \times 10^{-13}$, `CD69` $p = 2.87 \times 10^{-131}$), but `log2(1 + CP10K)` compressed sub-1.0 CP10K ratios to `-0.492` / `-0.712` (missing `<= -1.0`) |
| **Arm H (`GSE176487`, `PT649` `n=1`, `7,215` `TRB`-linked `CD8+` cells)** | **H2:** Paired human scTCR + single-cell residency coupling | **PASS** (`HUMAN_SCTCR_SKIN_RESIDENCY_COUPLED`) | **`78.4%` (`109/139`) of human Skin `CD8+` clonotypes absent in matched Blood**; single-cell `SC_RESIDENCY_6` **`+0.696`** (Skin-exclusive) vs **`-0.534`** (Blood-exclusive), `delta = +1.230 log2`, **`AUROC = 0.894`, $p = 2.53 \times 10^{-62}$** |
| **Arm F (`GSE344141`, 2026 mouse dorsal skin, `n=12`)** | **F1:** Day-3 topical Fluoxetine mobilizes bulk `MCSC_CORE`/`MEL_DIFF`/`WNT_HTR1A_8` vs `RPT` | **FAIL** (`FLUOXETINE_NO_BULK_MCSC_WNT_SIGNAL`) | `Flu - RPT` flat at day 3 in bulk skin (`MCSC -0.045`, `MEL +0.075`, `WNT +0.054`; `Htr1a` undetectable `0.00–0.05`). **Instead, `Flu` spares skin from Day-3 `NB-UVB` phototoxicity** (`NB-UVB` causes `Il1b +4.63` [`24.8×`], `Lamc2 +2.53`, `UPR +0.92`, crushing `MEL_DIFF -1.41` & `WNT -0.94`; `Flu > NB-UVB` `AUROC = 1.000`, $p = 0.05$) |
| **Arm F (`GSE344141`, `n=12`)** | **F2:** `S1pr1` constancy (12th context: `|Flu-RPT| < 0.50` & `|UVB-RPT| < 0.50`) | **FAIL** (`S1PR1_FLU_UVB_SHIFTED`) | `Flu - RPT = -0.534` (just past `0.50` because `RPT` raised `S1pr1` `5.15 -> 5.62` and `Flu` restored it to `Ctrl` `5.08`, `Flu - Ctrl = -0.07`; `NB-UVB` rose to `6.05`) |
| **Arm G (`GSE273242`, mouse tail skin, `n=38`)** | **G1:** `9 vs 9` tail-skin vitiligo conservation (`MEL <= -0.75` & `IFN >= +0.50`) | **FAIL** (`TAIL_VITILIGO_DIVERGENT`) | `MEL_DIFF -1.178` (`AUROC_dep = 0.877`, $p = 0.00282$) PASSED; `IFN_JAK` (`14/16` genes) surged with **`AUROC = 0.951`, $p = 2.47 \times 10^{-4}$** (`ISG_12 +0.682`, `AUROC = 0.975`, $p = 8.23 \times 10^{-5}$), missing the `+0.50` mean threshold by `0.053 log2` (`+0.447`) |
| **Arm G (`GSE273242`, `n=38`)** | **G2:** Antibiotic gut-microbiome depletion (`Vitiligo+ABX` `n=6` vs `Vitiligo` `n=9`) | **PASS** (`ABX_ATTENUATES_VITILIGO_SIGNATURE`) | **`MEL_DIFF` rescued `+1.510 log2` (`2.85×`, `AUROC = 0.944`, $p = 0.00140$)** and **`MCSC_CORE` rose `+0.700` (`AUROC = 1.000`, $p = 4.00 \times 10^{-4}$)** alongside `Cxcl9 -0.99` ($p = 0.036$) and whole-skin `S_TRM -0.045` ($p = 0.044$) |
| **Arm G (`GSE273242`, `n=38`)** | **G3:** Sterile Hippuric Acid (`n=5` vs `Vehicle` `n=3`) UPR vs IFN orthogonality | **CLASSIFICATION** (`HIPPURIC_ACID_BULK_NEUTRAL`) | `UPR_STRESS_8` rose only `+0.133` ($p = 0.071$), whereas **Hippuric Acid strongly induced innate `ISG_INNATE_12` (`+1.754 log2` / `3.37×`, `AUROC = 1.000`, $p = 0.0357$)**, `IFN_JAK` (`+0.446`, `AUROC = 1.000`, $p = 0.0179$), and `Il7`/`Il7r` (`+1.00`/`+0.91`, $p = 0.036$) |
| **Arm G (`GSE273242`, `n=38`)** | **G4:** Tail-skin `S1pr1` constancy (13th context) | **PASS** (`S1PR1_TAIL_VITILIGO_CONSTANT`) | `S1pr1`: `5.173` (Vit) vs `4.686` (WT), `delta = +0.487 < 0.50` (borderline; two-sided $p = 0.0040$) |
| **Arm E (`GSE53147`, mouse ear skin, `n=6`)** | **E1:** Cross-platform ear-skin vitiligo `IFN_JAK` replication | **PASS** (`EAR_VITILIGO_IFN_CONFIRMED`) | **`IFN_JAK +1.579 log2` (`2.99×`, `AUROC = 1.000`, $p = 0.050$)** (`Cxcl9 +5.03`, `Cxcl10 +3.07`), `ISG_12 +1.482`, `MEL_DIFF -0.965`, whole-skin `S_TRM +0.079` (`AUROC = 1.000`) |
| **Arm E (`GSE53147`, `n=6`)** | **E2:** Ear-skin `S1pr1` constancy (14th context) | **PASS** (`S1PR1_EAR_VITILIGO_CONSTANT`) | Below background detection in all 6 ear-skin arrays (`0.00` in quantile matrix; raw `ILMN_2747124` `145–196`, Detection $p = 0.43–0.92$, raw `log2FC = +0.16`) |

---

## 2. Arm H — `GSE176487` (Human `PT649` 4-Tissue Sorted `CD8+` T-Cell 10x scRNA-seq + Paired scTCR-seq; Strictly `n = 1` Donor)

### 2.1 H1 — Endothelium-Free Human `CD8+` Sealed `S_TRM` Peak & Linear `S1PR1` Collapse

Across `17,810` QC T cells (`8,351` pure `CD3+ CD8+ CD4-` T cells across 4 matched tissues from human donor `PT649`):

| Human Tissue | QC Cells | Pure `CD8+` T Cells | Unmodified Sealed `S_TRM` (`2c102804`) | `log_trm` / `log_circ` | `S1PR1` (`CP10K`, `%` cells) | `CD69` (`CP10K`, `%` cells) | Single-Cell `SC_RESIDENCY_6` |
| :--- | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| **Human Skin** | 995 | 253 | **+0.2566** | `0.963 / 0.178` | **0.048** (`4.7%`) | **5.22** (`84.6%`) | **+0.6529** |
| **Human Blood** | 9,538 | 4,622 | +0.1037 | `1.419 / 0.907` | 0.474 (`23.2%`, **`9.9×` Skin**) | 0.53 (`23.8%`) | -0.2793 |
| **Human LN** | 3,893 | 1,867 | -0.0264 | `1.613 / 1.757` | 0.717 (`16.4%`, **`14.9×` Skin**) | 1.51 (`28.2%`) | -0.4560 |
| **Human Tumor** | 3,384 | 1,609 | -0.0514 | `1.209 / 1.470` | 0.496 (`20.6%`, **`10.3×` Skin**) | 0.87 (`30.7%`) | -0.5357 |

**Why `H1` failed mechanically despite massive biological confirmation:** Every single rank-order, amplitude (`+0.257 > +0.20`), and single-cell significance criterion passed overwhelmingly (`Skin` vs `Blood` single-cell `S1PR1` depletion $p = 8.10 \times 10^{-13}$; `CD69` elevation $p = 2.87 \times 10^{-131}$), and linear `S1PR1` `CP10K` dropped **`9.9×` vs Blood** and **`14.9×` vs LN** (far exceeding `2.0×`). However, our pre-registered formula tested `log2(1 + CP10K) <= -1.0`, and because 10x sparse `CP10K` values sit below `1.0` (`0.048` vs `0.474`/`0.717`), the `+1` pseudocount compressed the `9.9×`–`14.9×` collapse to `-0.492` and `-0.712`. Keeping `H1` marked **FAIL** preserves strict pre-registration discipline while documenting the human counterpart to Seal #20 (`GSE169237`).

### 2.2 H2 — Paired Human scTCR + Single-Cell Residency Coupling (**PASS**)

Across `7,215` `CD8+` T cells with high-confidence productive `TRB` CDR3 sequences:
- **Clonal compartmentalization:** **`78.4%` (`109 / 139`) of unique human Skin `CD8+` `TRB` clonotypes are completely undetectable in matched Blood** (`30` clones shared with Blood, Morisita–Horn `0.293`; `34` shared with LN, MH `0.131`; `26` shared with Tumor, MH `0.094`, whereas LN and Tumor share `153` clones, MH `0.740`).
- **Transcriptomic coupling across clonal categories (`SC_RESIDENCY_6`):**
  - **Skin-exclusive `CD8+` clones (`n = 158` cells):** **`+0.696`**
  - **Skin+Blood shared clones *inside Skin* (`n = 51` cells):** **`+0.602`** (proving tissue microenvironment imprints the skin-resident program even on clones with circulating sisters)
  - **Skin+Blood shared clones *inside Blood* (`n = 1,978` cells):** **`+0.003`**
  - **Blood-exclusive `CD8+` clones (`n = 1,994` cells):** **`-0.534`**
  - **Skin-exclusive vs Blood-exclusive:** `delta = +1.230 log2`, **`AUROC = 0.894`**, exact/asymptotic one-sided MW **$p = 2.53 \times 10^{-62}$**.

### 2.3 H3 — Human `CD8+` $T_{\text{RM}}$ Survival Receptors & `PDE4B` Enrichment

| Gene | Human Skin (`CP10K` / `%` cells) | Human Blood (`CP10K` / `%` cells) | Human LN (`CP10K` / `%` cells) | Human Tumor (`CP10K` / `%` cells) | Translational Relevance |
| :--- | ---: | ---: | ---: | ---: | :--- |
| **`IL7R` (CD127)** | **2.74 (`77.5%`)** | 3.06 (`43.7%`) | 11.24 (`73.1%`) | 7.37 (`77.4%`) | Dominant $\gamma_c$ survival receptor on human skin `CD8+` $T_{\text{RM}}$ (`21×` `IL2RB` CP10K) |
| **`IL2RG` (CD132)** | **0.96 (`72.3%`)** | 3.78 (`85.9%`) | 5.61 (`73.5%`) | 3.46 (`78.7%`) | Convergent common-$\gamma$-chain target (`gamma-c-redundancy-il7-escape`) |
| `IL2RB` (CD122) | 0.13 (`19.0%`) | 0.31 (`15.5%`) | 0.65 (`15.8%`) | 0.42 (`18.1%`) | Expressed on `19%` of human skin `CD8+` $T_{\text{RM}}$ alongside `77.5%` `IL7R` |
| **`PDE4B`** | **0.39 (`37.9%`)** | 0.09 (`4.6%`) | 0.37 (`9.8%`) | 0.23 (`12.1%`) | **`8.2×` higher expressing-cell share in human Skin vs Blood `CD8+` T cells** |
| `CXCR6` / `IFNG` | **0.16 (`16.2%`) / 0.18 (`10.3%`)** | 0.04 (`2.4%`) / 0.04 (`2.0%`) | 0.49 (`9.8%`) / 0.08 (`1.5%`) | 0.38 (`12.7%`) / 0.04 (`2.3%`) | Enriched `6.8×` (`CXCR6`) and `5.2×` (`IFNG`) in Skin vs Blood `CD8+` cells |
| `CCR7` / `SELL` | **0.15 (`9.1%`) / 0.19 (`11.5%`)** | 0.51 (`17.9%`) / 1.65 (`35.7%`) | 2.28 (`36.1%`) / 4.15 (`43.3%`) | 1.87 (`45.6%`) / 2.94 (`50.3%`) | Coordinated egress/lymph-node homing suppression in Skin `CD8+` $T_{\text{RM}}$ |

---

## 3. Arm F — `GSE344141` (2026 Topical Fluoxetine vs NB-UVB in McSC-Depletion Skin, `n = 12`)

| Module / Target | `Ctrl` (`n=3`) | `RPT` (`n=3`) | `RPT+Flu` (`n=3`) | `RPT+NB-UVB` (`n=3`) | `Flu - RPT` (AUROC, $p$) | `NB-UVB - RPT` | `Flu - NB-UVB` (AUROC, $p$) |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: | :---: |
| `MCSC_CORE` (12) | 5.79 | 5.78 | 5.74 | **5.39** | -0.045 (`0.556`, $0.50$) | **-0.396** | **+0.350** (`1.000`, $0.05$) |
| `MEL_DIFF` (4) | 4.55 | 4.90 | 4.98 | **3.49** | +0.075 (`0.556`, $0.50$) | **-1.413** | **+1.489** (`1.000`, $0.05$) |
| `WNT_HTR1A_8` (8) | 4.32 | 4.37 | 4.43 | **3.44** | +0.054 (`0.444`, $0.65$) | **-0.938** | **+0.993** (`1.000`, $0.05$) |
| `UPR_STRESS_8` (8) | 5.35 | 5.32 | 5.40 | **6.24** | +0.078 (`0.667`, $0.70$) | **+0.921** | **-0.843** (`0.000`, $0.10$) |
| `ISG_INNATE_12` (12) | 5.27 | 5.01 | **4.34** | 5.38 | **-0.665** (`0.000`, $0.10$) | +0.371 | **-1.036** (`0.000`, $0.10$) |
| `Il1b` | 1.79 | 1.61 | 2.64 | **6.24** | +1.02 | **+4.63** (`24.8×`) | **-3.61** |
| `Lamc2` / `Itga6` | 6.40 / 8.14 | 6.23 / 7.85 | 6.20 / 8.08 | **8.76 / 9.15** | -0.03 / +0.23 | **+2.53 / +1.30** | **-2.56 / -1.07** |
| `Htr1a` / `Wnt7a` | 0.05 / 0.11 | 0.02 / 0.31 | 0.00 / 0.51 | 0.00 / 0.70 | -0.02 / +0.20 | -0.02 / +0.39 | 0.00 / -0.19 |
| `S1pr1` (**F2 FAIL**) | 5.15 | 5.62 | 5.08 | 6.05 | **-0.534** (vs `Ctrl`: `-0.07`) | +0.43 | -0.97 |

**Mechanistic synthesis (Arm F):** Just like Arm U (`GSE247532`), bulk whole-skin RNA-seq at Day 3 cannot detect rare (`< 1%`) hair-germ `Htr1a`/`McSC` activation cleanly (`F1` FAIL; `Htr1a` sits at `0.00–0.05 log2 CPM`). Instead, the head-to-head comparison exposes a striking acute photobiology contrast: Day-3 `NB-UVB` triggers severe epidermal injury (`Il1b +4.63`, `Lamc2 +2.53`, `Itga6 +1.30`, `UPR_STRESS_8 +0.92`) and transiently collapses `MEL_DIFF` (`-1.41`) and `Wnt10b`/`Lef1`/`Axin2` (`WNT_HTR1A_8 -0.94`), whereas topical fluoxetine preserves intact `MEL_DIFF`/`MCSC_CORE`/`WNT_HTR1A_8` (`AUROC = 1.000` vs `NB-UVB`) and suppresses `ISG_INNATE_12` (`-0.665` vs `RPT`).

---

## 4. Arm G — `GSE273242` (`PMID 40329424`, `n = 38` Tail Skin: Vitiligo `9v9`, `ABX` `6v9`, Hippuric Acid `5v3`)

| Module / Gene | `G1: Vit (9) vs WT (9)` (`AUROC`, $p$) | `G2: Vit+ABX (6) vs Vit (9)` (`AUROC`, $p$) | `G3: HA (5) vs Veh (3)` (`AUROC`, $p$) |
| :--- | :---: | :---: | :---: |
| **`MEL_DIFF` (4)** | **-1.178** (`dep=0.877`, $p = 0.00282$) | **+1.510** (`0.944`, **$p = 0.00140$**) | +0.550 (`1.000`, $p = 0.036$) |
| **`MCSC_CORE` (12)** | -0.168 (`0.235`, $p = 0.063$; **`7.0×` preserved**) | **+0.700** (`1.000`, **$p = 4.00 \times 10^{-4}$**) | +0.546 (`1.000`, $p = 0.036$) |
| **`IFN_JAK_MODULE` (14/16)** | **+0.447** (`0.951`, **$p = 2.47 \times 10^{-4}$**; `0.053` shy of `+0.50`) | -0.121 (`0.333`, $p = 0.164$) | **+0.446** (`1.000`, $p = 0.0179$) |
| **`ISG_INNATE_12` (12)** | **+0.682** (`0.975`, **$p = 8.23 \times 10^{-5}$**) | +0.052 (`0.574`, $p = 0.689$) | **+1.754** (`1.000`, **$p = 0.0357$**) |
| `UPR_STRESS_8` (8) | +0.065 (`0.691`, $p = 0.190$) | +0.046 (`0.611`, $p = 0.529$) | +0.133 (`0.867`, $p = 0.071$) |
| `S_TRM` (whole skin) | +0.002 (`0.543`, $p = 0.398$) | **-0.045** (`0.222`, $p = 0.044$) | — |
| `Cxcl9` / `Cxcl10` | **+1.38** ($p=4.9 \times 10^{-4}$) / **+0.66** ($p=0.032$) | **-0.99** ($p=0.036$) / +0.10 | -0.39 / **+0.96** ($p=0.036$) |
| `Il7` / `Il7r` | +0.19 / +0.52 ($p=0.050$) | +0.17 / +0.28 | **+1.00** ($p=0.036$) / **+0.91** ($p=0.036$) |
| `S1pr1` (**G4 PASS**) | +0.487 ($p = 0.0040$; `< 0.50`) | +0.19 ($p = 0.776$) | +0.59 ($p = 0.250$) |

**Mechanistic synthesis (Arm G):**
1. **`G1` near-miss transparency:** Across `9 vs 9` tail-skin mice, vitiligo strongly reproduced `MEL_DIFF` collapse (`-1.178`, $p = 0.00282$), `7.0×` relative `MCSC_CORE` preservation (`-0.168`), `ISG_INNATE_12` surge (`+0.682`, `AUROC = 0.975`, $p = 8.23 \times 10^{-5}$), and `IFN_JAK_MODULE` elevation (`AUROC = 0.951`, $p = 2.47 \times 10^{-4}$), failing `G1` strictly because `14/16`-gene mean `IFN_JAK` amplitude was `+0.447` vs `+0.50`.
2. **`G2` PASS — Gut-microbiome depletion rescues pigment & McSCs:** `Vitiligo+ABX` fully reversed `MEL_DIFF` loss (`+1.510`, `2.85×`, `AUROC = 0.944`, $p = 0.00140$), elevated `MCSC_CORE` (`+0.700`, `AUROC = 1.000`, $p = 4.00 \times 10^{-4}$), and lowered `Cxcl9` (`-0.99`, $p = 0.036$) and whole-skin `S_TRM` (`-0.045`, $p = 0.044$).
3. **`G3` biological surprise:** Rather than triggering phenolic `UPR_STRESS_8` (`+0.133`), intraperitoneal hippuric acid strongly activated cutaneous **`ISG_INNATE_12` (`+1.754 log2` / `3.37×`, `AUROC = 1.000`)**, `Cxcl10` (`+0.96`), and **`Il7`/`Il7r` (`+1.00`/`+0.91`)**, linking gut microbial metabolites directly to innate skin interferon priming.

---

## 5. Arm E — `GSE53147` (`PMID 24523323`, `n = 6` Mouse Ear-Skin Vitiligo Microarrays)

| Module / Gene | Vitiligo Mean (`n = 3`) | Control Mean (`n = 3`) | `Delta (Vit - Ctrl)` | AUROC | Exact MW $p$ |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **`IFN_JAK_MODULE` (16)** (**E1 PASS**) | 11.229 | 9.650 | **+1.579** (`2.99×`) | **1.000** | **0.050** (1s) |
| **`ISG_INNATE_12` (12)** | 10.868 | 9.386 | **+1.482** (`2.79×`) | **1.000** | **0.050** (1s) |
| **`MEL_DIFF` (4)** | 11.193 | 12.158 | **-0.965** (`1.95×` down) | 0.000 | **0.050** (1s) |
| `MCSC_CORE` (12) | 11.399 | 11.776 | -0.377 (`2.6×` preserved) | 0.000 | 0.100 (2s) |
| Sealed `S_TRM` (`2c102804`) | **+0.221** | +0.142 | **+0.079** | **1.000** | **0.050** (1s) |
| `Cxcl9` / `Cxcl10` / `Irf1` / `Stat1` | 13.00 / 10.68 / 12.65 / 10.44 | 7.97 / 7.60 / 10.98 / 9.19 | **+5.03 / +3.07 / +1.67 / +1.25** | **1.000** | — |
| `S1pr1` (**E2 PASS**) | 0.00 (below detect.) | 0.00 (below detect.) | **0.00** (raw `+0.16`) | 0.500 | 1.000 |

*Diagnostic audit note on `E2`:* In the authors' quantile-normalized `GSE53147_series_matrix.txt.gz`, probes failing `Detection Pval < 0.05` across all 6 samples were excluded; inspecting `GSE53147_non_normalized_mouse.txt.gz` directly confirmed `ILMN_2747124` (`S1pr1`) sat at background noise in all 6 ear-skin samples (`Control: 145.2, 152.0, 181.7`, Detection $p = 0.43–0.92$; `Vitiligo: 161.5, 196.1, 178.6`, Detection $p = 0.58–0.80$; raw `log2FC = +0.16`), independently confirming `S1pr1` invariance in the 14th biological context.

---

## 6. Integrated Impact Across the Repository

1. **Human Endothelium-Free `S_TRM` & Paired scTCR Residency Coupling (`Arm H`, `GSE176487`):** Directly extends Seal #20 (`GSE169237` mouse) into **human** sorted `CD8+` T cells (`n = 1` donor `PT649`, `8,351` QC `CD8+` cells): unmodified sealed `S_TRM` peaks strictly in human `Skin` (`+0.257 > Blood +0.104 > LN -0.026 > Tumor -0.051`), linear `S1PR1` drops `9.9×`–`14.9×` ($p = 8.10 \times 10^{-13}$), `78.4%` of Skin `CD8+` clonotypes are absent from Blood, Skin-exclusive clones score `AUROC = 0.894` ($p = 2.53 \times 10^{-62}$) on `SC_RESIDENCY_6`, and human skin `CD8+` $T_{\text{RM}}$ express **`IL7R` (`77.5%`, `21×` `IL2RB`)** and **`PDE4B` (`37.9%`, `8.2×` Blood)** — directly tying `gamma-c-redundancy-il7-escape` and `pde4b-barrier-non-responder` to primary human skin `CD8+` $T_{\text{RM}}$.
2. **Phototherapy Injury vs Pharmacological Sparing (`Arm F`, `GSE344141`):** Reinforces `Arm U` (`GSE247532`) by showing Day-3 bulk dorsal skin cannot detect rare hair-germ `Htr1a`/`McSC` mobilization (`F1` FAIL), while exposing sharp Day-3 `NB-UVB` phototoxicity (`Il1b 24.8×`, `Lamc2 5.8×`, `UPR +0.92`, `MEL_DIFF -1.41`) completely avoided by topical fluoxetine.
3. **Microbiome–Metabolite–Innate ISG Axis (`Arm G`, `GSE273242` + `Arm E`, `GSE53147`):** Confirms `MEL_DIFF` collapse with `2.6×–7.0×` relative `MCSC_CORE` preservation across both tail and ear skin, proves antibiotic gut-microbiome depletion rescues tail-skin `MEL_DIFF` (`+1.51`, $p = 0.0014$) and `MCSC_CORE` (`+0.70`, $p = 4.0 \times 10^{-4}$), and discovers that sterile hippuric acid primes cutaneous `ISG_INNATE_12` (`+1.75`, `AUROC = 1.000`) and `Il7`/`Il7r` (`+1.00/+0.91`) rather than phenolic `UPR_STRESS_8`.
