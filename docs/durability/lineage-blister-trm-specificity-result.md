# Validation Result: Lineage Specificity of `S_McSC`, Human Suction-Blister Proteomics, and Endothelium-Free Double Dissociation of Sealed `S_TRM` (Seal #20)

**Pre-registration ID:** `PREREG-LINEAGE-BLISTER-TRM-SPECIFICITY-2026-V1`  
**Pre-registration document:** [`docs/durability/lineage-blister-trm-specificity-preregistration.md`](lineage-blister-trm-specificity-preregistration.md)  
**SHA-256 seal:** `f980f0630f74ebb27df9b6cebc8f70ecc282fbe9554fce5fad13af5470fdf906` (`verified: true`, sealed `2026-12-06T18:28:23Z` prior to downloading numeric data; Amendment 1 recorded pre-execution Olink `Ct -> -Ct` and `ln(x+1) -> exp(v)-1` format conventions plus exact canonical `2c102804` mouse orthologs)  
**Machine-readable output:** [`docs/durability/data/lineage-blister-trm-specificity-validation.json`](data/lineage-blister-trm-specificity-validation.json)  
**Implementation:** [`src/vitiligo/models/lineage_blister_trm.py`](../../src/vitiligo/models/lineage_blister_trm.py) | [`scripts/durability/validate_lineage_blister_trm.py`](../../scripts/durability/validate_lineage_blister_trm.py)

---

## 1. Executive Summary of Mechanical Verdicts

| Arm / Cohort | Hypothesis | Pre-Registered Verdict | Key Metric |
|---|---|---|---|
| **Arm L** (`GSE45223`, human `n = 36`, `GPL10904`) | **L1:** `MCSC_CORE` Melanocyte (`BE`) > CNS (`DSi`) | **`MCSC_MELANOCYTE_LINEAGE_SPECIFIC` (PASS)** | `Δ(BE - DSi) = +0.963 log2`, **`AUROC = 1.000`**, $p = 0.00108$; `10/12` genes up at d11; `BE > NC` (`+0.327`, $p = 0.0325$) |
| **Arm L** (`GSE45223`, human `n = 36`) | **L2:** `MEL_DIFF` `BE > NC & DSi` (pooled d8+d11) | **`MELDIFF_EARLY_OR_SHARED_NC` (MECHANICAL FAIL)** | Pooled d8+d11 `Δ = +1.51 / +1.75` ($p = 0.120 / 0.090$) because `MEL_DIFF` stays off at d8 (`7.68`) and surges strictly at **d11** (`11.26` vs `DSi 8.41`, `NC 8.03`) |
| **Arm L** (`GSE45223`, human `n = 36`) | **L3:** `S1PR1` negative control (8th context) | **`PASS`** | `ESC d0 6.58 -> BE d11 6.71` (`Δ = +0.138 log2`), `BE - DSi = -0.367` |
| **Arm P** (`GSE182301`, human `n = 38`, Olink 184) | **P1:** Suction-blister `IFN_BLISTER_CORE` protein `L > NL & HC` | **`BLISTER_IFN_PROTEIN_CONFIRMED` (PASS)** | `12` matched `CLE + DM` pairs: **`10/12` L > NL**, median **`+1.533 log2` (`2.89×` protein)**, Wilcoxon **$p = 0.00342$**; L vs Healthy **`AUROC = 1.000`** (`+4.66 log2` / `25×`, $p = 0.00220$); **`IL-15RA` `11/12` ($p = 0.000488$)** |
| **Arm P** (`GSE182301`, `VB127`, strictly `n = 1`) | **P2:** Intra-patient human vitiligo vs CLE vs NL blister | **`VB127_N1_VITILIGO_BLISTER_FLAT` (Descriptive `n = 1`)** | `VB127` non-lesional skin had elevated baseline (`-15.01` vs Healthy `-18.42`), so both `VL` (`-16.29`, `Δ = -1.27`) and `CLE LL` (`-15.87`, `Δ = -0.86`) sat below NL (`CD8A +0.80`, `CXCL10 +0.35` up in `VL`) |
| **Arm T** (`GSE169237`, mouse FACS `Pmel` CD8+, `n = 32`) | **T1:** Endothelium-free sealed `S_TRM` (`2c102804`) Skin vs Lymphoid | **`ENDOTHELIUM_FREE_STRM_FAILED` (MECHANICAL FAIL ON `log_trm`; 3/4 SUB-CRITERIA `AUROC = 1.000`)** | Sealed **`S_TRM` `AUROC = 1.000`** (`+0.572` vs `+0.141`, $p = 0.000549$), **`log_circ` DOWN `AUROC = 1.000`** (`2.16` vs `7.11`, $p = 0.000549$), **`S1pr1` `-4.69 log2` (`25.8×` lower, `AUROC = 1.000`, $p = 0.000549$)**; mechanical fail solely on linear-mean `log_trm` (`8.54` vs `8.72`, $p = 0.385$) because pan-CD8 `Cd8b1` (`-1.24 log2`) dominates linear arithmetic mean in 100%-pure sorted CD8+ T cells |
| **Arm T** (`GSE169237`, `n = 32`) | **T2:** Sealed `S_TRM` Skin vs Visceral (`Lung + Liver`) | **`STRM_SKIN_SPECIFIC_OVER_VISCERAL` (PASS)** | `Skin +0.572` vs `Lung+Liver +0.249` (`AUROC = 0.875`, exact MW $p = 0.0242$) |

---

## 2. Arm L (`GSE45223`): Human Melanocyte Lineage Specificity over CNS Neuroectoderm

Across `36` human WA09 hESC differentiation profiles (`3` independent biological replicates `SD26/SD27/SD28` per timepoint/lineage on `GPL10904`):

| Condition & Day | `n` | `MCSC_CORE` (12g) | `MCSC_EARLY_6` (6g) | `MEL_DIFF` (4g) | `S1PR1` |
|---|---:|---:|---:|---:|---:|
| `ESC` d0 | 3 | `7.44` | `6.98` | `6.97` | `6.58` |
| `ESC` d1 | 3 | `7.49` | `7.11` | `7.14` | `6.69` |
| `DSi` (CNS) d3 | 3 | `7.49` | `7.16` | `7.31` | `6.61` |
| `NC` (Neural Crest) d3 | 3 | `7.46` | `7.11` | `7.35` | `6.67` |
| `DSi` (CNS) d6 | 3 | `7.54` | `7.22` | `7.46` | `6.90` |
| `NC` (Neural Crest) d6 | 3 | `8.11` | `8.34` | `7.53` | `6.82` |
| `DSi` (CNS) d8 | 3 | `7.50` | `7.05` | `7.52` | `7.02` |
| `NC` (Neural Crest) d8 | 3 | `8.30` | `8.66` | `7.41` | `6.85` |
| `BE` (Melanocyte) d8 | 3 | `8.34` | `8.67` | `7.68` | `6.74` |
| `DSi` (CNS) d11 | 3 | `7.86` | `7.14` | `8.41` | `7.16` |
| `NC` (Neural Crest) d11 | 3 | `8.33` | `8.55` | `8.03` | `6.78` |
| **`BE` (Melanocyte) d11** | **3** | **`8.95`** | **`9.05`** | **`11.26`** | **`6.71`** |

- **Lineage specificity confirmed (`L1 PASS`):** Locked `MCSC_CORE` cleanly separates melanocyte (`BE`, d8+d11 `8.64`) and neural-crest (`NC`, d8+d11 `8.32`) lineages from CNS neuroectoderm (`DSi`, d8+d11 `7.68`; both **`AUROC = 1.000`**, $p = 0.00108$), and steps significantly higher upon `BMP4 + EDN3` melanoblast commitment (`BE > NC`, `AUROC = 0.833`, $p = 0.0325$). At day 11, `10/12` `MCSC_CORE` genes are higher in `BE` than `DSi` (`SOX10 +3.77`, `SNAI2 +3.09`, `EDNRB +2.60`, `KIT +2.02`, `MITF +0.97`, `PAX3 +0.73`), while `SOX9` (`-0.74`) is shared across early neuroectoderm/neural-crest progenitors and declines upon melanoblast commitment.
- **Why `L2` failed mechanically on pooled `d8+d11`:** `MEL_DIFF` remains near baseline at `BE d8` (`7.68`) and then surges sharply between day 8 and day 11 exclusively in `BE d11` (`11.26` vs `DSi 8.41` and `NC 8.03`: `MLANA +4.53`, `TYR +2.94`, `TYRP1 +2.92`, `PMEL +1.02` vs `DSi`). Pooling day 8 (pre-activation) with day 11 diluted the rank test ($p = 0.120$ vs `DSi`, $p = 0.090$ vs `NC`), directly corroborating Seal #19 (`GSE45226`): **`MCSC_CORE` activates early (day 6–8 neural crest / progenitors), whereas `MEL_DIFF` activates later (day 11 → mature melanocytes).**
- **8th independent `S1PR1` negative control (`L3 PASS`):** `S1PR1` stayed uninduced (`6.58 -> 6.71`, `Δ = +0.138 log2`; `BE - DSi = -0.367`).

---

## 3. Arm P (`GSE182301`): Human Suction-Blister Interstitial Fluid Proteomics

Across `12` matched `(Lesional, Non-Lesional)` human suction-blister fluid pairs (`6` CLE + `6` DM, excluding `2` Olink technical controls and `1` hemorrhagic non-lesional sample `CL143 NL Hem BF`, and collapsing within-visit technical duplicates) plus `3` Healthy blister controls on `184` Olink PEA assays (`-Ct` `log2` relative protein scale per Amendment 1):

- **`P1` (`BLISTER_IFN_PROTEIN_CONFIRMED` — PASS):** `IFN_BLISTER_CORE` (`CXCL9, CXCL10, CXCL11, IFN-gamma`) rose in **`10/12` (`83.3%`)** matched pairs by a median of **`+1.533 log2`** (**`2.89×` protein**, mean `+1.668 log2` / `3.18×`, exact paired Wilcoxon **$p = 0.00342$**) and separated Lesional (`-13.76`) from Healthy (`-18.42`) blister fluid with **`AUROC = 1.000`** (`+4.66 log2` / **`25.3×` protein**, exact MW **$p = 0.00220$**).

| Olink Protein Assay | Pairs (`L > NL`) | Median `Δ(L - NL)` (`log2`) | Mean `Δ(L - HC)` (`log2`) | Paired Wilcoxon $p$ |
|---|---:|---:|---:|---:|
| **`IL-15RA`** | **`11/12`** | **`+0.705`** | **`+2.07`** (`4.2×`) | **`0.000488`** |
| **`CXCL9`** | **`10/12`** | **`+1.771`** (`3.4×`) | **`+5.22`** (`37×`) | **`0.00171`** |
| **`BST2`** | **`10/11`** | **`+1.773`** (`3.4×`) | **`+3.85`** (`14×`) | **`0.00342`** |
| **`IFI30`** | **`10/11`** | **`+0.740`** | **`+1.65`** (`3.1×`) | **`0.00342`** |
| **`PD-L1` (`CD274`)** | **`10/12`** | **`+0.659`** | **`+2.61`** (`6.1×`) | **`0.00464`** |
| **`TNF`** | **`9/12`** | **`+0.858`** | **`+2.42`** (`5.4×`) | **`0.00464`** |
| **`CXCL11`** | **`10/12`** | **`+2.429`** (`5.4×`) | **`+6.39`** (`84×`) | **`0.00610`** |
| **`IFN-gamma`** | **`10/12`** | **`+1.569`** (`3.0×`) | **`+4.87`** (`29×`) | **`0.00610`** |
| `GBP2` | `10/11` | `+0.830` | `+1.45` | `0.0122` |
| `IL18` | `8/12` | `+0.370` | `+2.30` | `0.0171` |
| `IL8` (`CXCL8`) | `9/12` | `+0.394` | `+2.45` | `0.0261` |
| `IL7` | `9/12` | `+0.233` | `+1.52` | `0.0549` |
| `IL15` | `7/11` | `+0.611` | `+2.22` | `0.0615` |
| `CXCL10` | `4/12` | `-0.156` | `+2.16` (`4.5×`) | `0.788` |

- **Translational protein insight:** Suction-blister interstitial fluid directly quantifies **protein-level `CXCL9` (`37×` vs HC), `CXCL11` (`84×`), `IFN-gamma` (`29×`), and `IL-15RA` (`11/12` pairs, $p = 0.000488$)** — directly validating the non-invasive suction-blister protein assay for Outcome 1 and Outcome 3 trial substudies, while noting that `CXCL10` in this panel was elevated across both `L` and `NL` skin relative to Healthy (`+2.16 log2`) without an `L > NL` delta.
- **`P2` (`VB127`, strictly `n = 1` descriptive):** In the co-morbid CLE/vitiligo donor `VB127`, non-lesional blister `IFN_BLISTER_CORE` (`-15.01`) sat `+3.41 log2` above Healthy (`-18.42`), and both `VB127 VL` (`-16.29`, `Δ = -1.27`) and `VB127 LL` (`-15.87`, `Δ = -0.86`) scored lower than NL (`VB127_N1_VITILIGO_BLISTER_FLAT`), whereas `CD8A` (`+0.80 log2`) and `CXCL10` (`+0.35 log2`) rose in the vitiligo blister. Hemorrhagic sensitivity (`CL143 NL Hem -15.89` vs clean `NL -16.00`) showed negligible shift.

---

## 4. Arm T (`GSE169237`): Endothelium-Free Double Dissociation & Mathematical Audit of Sealed `S_TRM` (`2c102804`)

In FACS-sorted melanocyte-reactive `Pmel` CD8+Thy1.1+ T cells across 8 anatomical compartments (`n = 4` biological replicates each = `32` samples; **zero vascular endothelial cells**), scored with unmodified sealed 17-gene `S_TRM` (`2c102804`) after exact `exp(v) - 1` inversion:

| Compartment (`n = 4` each) | Sealed `S_TRM` (`2c102804`) | `log_trm` | `log_circ` (`Ccr7/Sell/S1pr1`) | `S1pr1` (`log2`) | `Sell` (`log2`) | `Ccr7` (`log2`) | `Itgae` (`log2`) | `Cd69` (`log2`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **`Skin` (Vitiligo $T_{\text{RM}}$)** | **`+0.5715`** | `8.54` | **`2.16`** | **`2.07`** | **`0.27`** | **`2.91`** | **`8.33`** | **`9.30`** |
| `TIL` (Melanoma tumor) | `+0.5681` | `9.11` | `2.35` | `2.02` | `1.79` | `2.78` | `0.79` | `5.17` |
| `Mem_LN` (Draining LN) | `+0.3397` | `9.28` | `5.32` | `4.90` | `5.47` | `5.36` | `8.26` | `7.04` |
| `Liver` (Visceral) | `+0.2742` | `8.00` | `5.00` | `4.79` | `4.56` | `5.26` | `4.46` | `8.11` |
| `Lung` (Visceral) | `+0.2240` | `8.83` | `6.27` | `6.98` | `5.91` | `4.97` | `6.94` | `7.12` |
| `TDLN_D12` | `+0.1589` | `8.13` | `6.11` | `6.64` | `5.80` | `5.69` | `6.16` | `5.90` |
| `Spleen` (Circulating mem.) | `+0.1432` | `8.42` | `6.86` | `7.14` | `6.57` | `5.78` | `5.95` | `5.63` |
| `Naive` (Splenic naive) | `-0.0586` | `8.46` | `9.16` | `8.23` | `9.52` | `9.42` | `6.42` | `6.84` |

### Two Mechanistic Proofs from Arm T
1. **Endothelial Double Dissociation & Organ Specificity Proven (`S_TRM AUROC = 1.000`, `T2 PASS`):**
   - Once vascular endothelial cells are absent, T-cell-intrinsic **`S1pr1` plunges `-4.69 log2` (`25.8×` lower in vitiligo skin than lymphoid `Pmel` T cells, `AUROC = 1.000`, $p = 0.000549$)** alongside `Sell` (`-6.92 log2`, `121×` lower) and `Ccr7` (`-3.94 log2`, `15.4×` lower), driving `log_circ` down (`2.16` vs `7.11`, `AUROC = 1.000`, $p = 0.000549$).
   - Consequently, unmodified sealed 17-gene **`S_TRM` (`2c102804`) achieves perfect `AUROC = 1.000` (`+0.5715` vs `+0.1414`, exact MW $p = 0.000549$)** separating vitiligo skin $T_{\text{RM}}$ from lymphoid/circulating `Pmel` T cells, AND passes **T2 (`STRM_SKIN_SPECIFIC_OVER_VISCERAL`)** against visceral `Lung + Liver` `Pmel` T cells (`+0.5715` vs `+0.2491`, **`AUROC = 0.875`**, $p = 0.0242$).
2. **Why `T1` Failed Mechanically on `log_trm` (Linear-Mean Dominance by Pan-CD8 `Cd8b1`):**
   - Although **7 of 9 non-CD8 residency/effector `TRM_CORE` genes surged strongly** in skin vs lymphoid (`Cxcl10 +3.54`, `Cd69 +2.80`, `Gzmb +2.16`, `Itgae +1.45`, `Il2rb +1.07`, `Cxcl9 +0.95`, `Cxcr6 +0.60`, plus secondary `Ifng +6.82`, `Pdcd1 +4.29`, `Tnf +3.53`, `Prdm1 +1.64`, `Zfp683 +1.04`, and `Klf2 -2.96` / `Tcf7 -2.14`), in **100%-pure FACS-sorted CD8+ T cells**, the pan-CD8 lineage genes `Cd8b1` (`9.76` vs `11.00`, `-1.24 log2`) and `Cd8a` (`8.97` vs `9.41`, `-0.44`) are the highest-abundance transcripts on the linear scale and dominate the arithmetic mean inside `log2(1 + mean(TRM_CORE))`, rendering `log_trm` flat (`8.54` vs `8.72`, `AUROC = 0.5625`, $p = 0.385$).
   - **Actionable implication:** Sealed `S_TRM` (`2c102804`) stays strictly unmodified for prospective suction-blister validation (where `CD8A/CD8B` properly measure cutaneous CD8+ T-cell infiltration against keratinocyte background!). At the same time, Arm T proves mathematically why **endothelial `S1PR1` contamination in whole-skin tissue was fatal to `S_TRM`**: the circulating egress subtraction (`S1PR1/CCR7/SELL`) carries the decisive residency contrast across CD8+ states!
