# Pre-Registered Result: Intact 8 µm Visium HD Spatial Proof of Dermal Vascular `S1PR1` Compartmentalization, Epidermal $S_{\text{McSC}}$ Localization, and Laminin-332 Microenvironment in Human Vitiligo Skin (`GSE326094`)

- **Pre-registration:** [`docs/durability/spatial-visium-preregistration.md`](spatial-visium-preregistration.md) (`PREREG-SPATIAL-NICHE-2026-V1`)
- **Pre-registration SHA-256 seal:** `87b4087692cf723feb555c5ec11b2d6cb334a2c367613a9b295765f899b5f65e` ([`forecasts/spatial-visium-preregistration.sha256`](../../forecasts/spatial-visium-preregistration.sha256))
- **Date executed:** `2026-12-06`
- **Reproducible runner:** `.venv/bin/python scripts/durability/validate_spatial_visium.py` ([`src/vitiligo/models/spatial_visium.py`](../../src/vitiligo/models/spatial_visium.py))
- **Machine-readable output:** [`docs/durability/data/spatial-visium-validation.json`](data/spatial-visium-validation.json) (`130.5 KB`, strict RFC 8259 JSON)
- **Companion Vector Figure:** [`docs/figures/methods/fig4_visium_hd_spatial_niche.svg`](../figures/methods/fig4_visium_hd_spatial_niche.svg)

---

## Executive Verdicts (Mechanical, Unmodified Pre-Registered Rules)

| Gate | Pre-Registered Spatial Test (`GSE326094`, `117,559` 8 µm bins / `4,189` QC 32 µm tiles) | Observed Result | Mechanical Verdict |
|---|---|---|---|
| **S1a** | Dermal vascular vs epidermal `S1PR1` CP10K ($\ge 3\times$, MW $p < 10^{-6}$, `256 µm` block $p < 0.01$) | `2.24` vs `0.12` CP10K (**`19.39x`**), MW $p = 1.21 \times 10^{-40}$, `256 µm` paired block $p = 5.74 \times 10^{-5}$ (`n = 29` blocks, `69.0%` $> 0$) | **PASS** |
| **S1b** | Native 8 µm subcellular `S1PR1+` bin co-expression (`ENDO` vs `TCELL`, $\ge 3\times$, McNemar $p < 10^{-6}$) | `169` `S1PR1+` bins: **`46` (`27.2%`) vascular endothelium vs `0` (`0.0%`) T cells** (exact McNemar binomial $p = 1.42 \times 10^{-14}$) | **PASS** |
| **S1c** | Epidermal `S1PR1` UMI share (`< 20%`) & dermal depth (`> 32 µm`) | Epidermis holds **`11.7%`** (`22/188` UMIs); `dermal_vascular` holds **`51.6%`** (`97/188`); median depth **`115.4 µm`** (mean `222.0 µm`) | **PASS -> `SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN`** |
| **S2a** | Locked 12-gene `S_McSC_spatial` in `epidermis` vs `dermal_stroma` (MW $p < 10^{-6}$, `256 µm` block $p < 0.01$) | Med **`0.273`** (mean `0.296`) vs med **`0.000`** (mean `0.149`), MW $p = 2.64 \times 10^{-66}$, `256 µm` block $p = 1.62 \times 10^{-6}$ (`n = 41` blocks, `78.0%` $> 0$) | **PASS -> `SPATIAL_MCSC_NICHE_CONFIRMED`** |
| **S2b** | Pigment-depleted (`789` tiles, `MEL_DIFF = 0`) vs pigment-retained (`114` tiles, `MEL_DIFF >= 2`) epidermis | Med `S_McSC_spatial`: `0.224` vs `0.560` (MW $p = 1.19 \times 10^{-30}$); `SOX9` (`2.7x` higher) and `LGR5` (`2.0x` higher) persist in pigment-depleted epidermis | **CONFIRMED** |
| **S3** | Dermal chemokine+ (`CXCL9+CXCL10+CD8A >= 1`) proximity to epidermis (MW $p < 0.01$ AND `256 µm` block $p < 0.05$) | `24` dermal chemokine+ tiles sit `2.7x` closer to epidermis (med `71.6 µm` vs `194.6 µm`, MW $p = 4.48 \times 10^{-4}$), but sparse `256 µm` within-block test $p = 0.262$ (`n = 15` blocks) | **FAIL -> `SPATIAL_IMMUNE_DIFFUSE_OR_SPARSE`** |
| **S4** | Laminin-332 (`LAMA3/LAMB3/LAMC2`) epidermal localization & `256 µm` block correlations | `2.44` vs `0.84` CP10K (`2.91x`, MW $p = 2.50 \times 10^{-134}$, `256 µm` block $p = 1.03 \times 10^{-3}$); block-level coupling with `S_McSC` ($\rho = +0.308, p = 0.053$) & `MEL_DIFF` ($\rho = +0.298, p = 0.062$); naive tile `PDE4B` correlation ($\rho = +0.081, p = 0.011$) vanishes under block control ($\rho = -0.042, p = 0.797$) | **LOCALIZED & BLOCK-DIAGNOSED** |

**Bottom line:** Intact 8 µm Visium HD spatial transcriptomics of human vitiligo skin (`GSE326094`, `GSM9622152`, `6.14M` UMIs across `117,559` bins) provides the **third independent orthogonal modality proof** (after shallow 1 mm bulk punch RNA-seq and dissociated whole-skin scRNA-seq) that dermal vascular `S1PR1` peaks **`115 µm` deep** in the papillary vascular plexus (`19.39x` above epidermis, `46` endothelial vs `0` T-cell 8 µm bins, $p = 1.42 \times 10^{-14}$), while independently confirming spatial epidermal localization of locked 12-gene $S_{\text{McSC}}$ (`6th` independent human cohort; `p = 1.62e-06` across `41` paired `256 µm` blocks).

---

## 1. Three-Modality Convergence: Why Biopsy Anatomy Dictates $S_{\text{TRM}}$ vs. $S_{\text{McSC}}$ Assay Physics

| Modality & Pre-Registration | Cohort & Scale | `S1PR1` Dermal Vascular Finding | Sealed 12-Gene $S_{\text{McSC}}$ Finding |
|---|---|---|---|
| **1. Bulk 1 mm Punch & Whole Skin** ([Seal #12](trm-cross-cohort-result.md) & [Seal #13](../repigmentation/follicular-reservoir-result.md)) | `GSE311770` (`105` 1 mm punches) + `GSE65127`, `GSE75819`, `GSE53146` | `S1PR1` detected in **`96.1%`** of 1 mm punches vs `0%` in epidermal suction blisters; collapsed `GSE53146` `S_TRM` AUROC from `0.840` to `0.440` | **`4/4` bulk cohorts** depleted in lesional skin (**Stouffer $Z = +6.17, p = 3.50 \times 10^{-10}$**); `12/12` genes median CPM $\ge 1$ in 1 mm punches |
| **2. Dissociated Whole-Skin scRNA-seq** ([Seal #14](trm-singlecell-deconvolution-result.md)) | `GSE298871` (`17` biopsies, `24,634` QC cells) | **`90.7%`** (`4,689/5,170` UMIs) in `PECAM1+ CLDN5/CDH5/VWF+` vascular endothelium vs **`0.9%`** (`48` UMIs) in T cells (**`97.7x`**, $p = 1.46 \times 10^{-4}$) | Replicated on **`5th` cohort** (`AUROC = 0.944` whole-skin, **`0.972`** epidermal proxy; `5/5` paired `LS < NL`, $p = 0.03125$) |
| **3. Intact 8 µm Visium HD Spatial** (**Seal #16**, this dossier) | `GSE326094` (`117,559` 8 µm bins, `4,189` QC 32 µm tiles) | **`19.39x`** vascular vs epidermal CP10K (`256 µm` block $p = 5.74 \times 10^{-5}$); **`46` vs `0`** 8 µm bins ($p = 1.42 \times 10^{-14}$); median depth **`115.4 µm`** (`11.7%` epidermal UMI) | Confirmed on **`6th` cohort** (`epidermis` med `0.273` vs `stroma` `0.000`, `256 µm` block $p = 1.62 \times 10^{-6}$); `SOX9`/`LGR5` persist inside `789` pigment-depleted tiles |

---

## 2. Physical Depth Gradient From Epidermis Into Deep Reticular Dermis (S1 & S3)

| Anatomical Depth Band (`32 µm` QC Tiles) | Tiles | Mean `S1PR1` CP10K | Mean `ENDO` CP10K | Mean `S_McSC_spatial` | Mean `MEL_DIFF` CP10K | Mean `LAM332` CP10K | Chemokine+ Tile Share |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Epidermis (`0 µm`)** | 986 | **0.115** | 0.84 | **0.296** | **1.524** | **2.441** | 0.30% |
| **Papillary 1 (`32–64 µm`)** | 729 | **0.982** (`8.5x`) | 5.80 | 0.179 | 0.555 | 1.882 | 1.23% |
| **Papillary 2 (`64–128 µm`)** | 491 | **1.348** (`11.7x`, peak) | **9.53** | 0.156 | 0.210 | 0.590 | **2.24%** (`18x` reticular) |
| **Upper Reticular (`128–256 µm`)** | 664 | 0.524 | 6.15 | 0.134 | 0.210 | 0.723 | 0.15% |
| **Mid Reticular (`256–512 µm`)** | 815 | 0.703 | 7.02 | 0.122 | 0.101 | 0.671 | 0.12% |
| **Deep Dermis (`>512 µm`)** | 504 | 0.673 | 9.72 | 0.102 | 0.188 | 1.258 | 0.40% |

**Physical interpretation:** Stepping just `32–128 µm` below the dermo-epidermal junction triggers an **`8.5x–11.7x` jump in `S1PR1`** exactly matching the superficial papillary vascular plexus (`PECAM1/CLDN5/CDH5/VWF` `5.80 → 9.53` CP10K). Suction-blister roofing separates cleanly along the lamina lucida (`0 µm`), excluding `88.3%` of tissue `S1PR1` UMIs, whereas any full-thickness 1 mm punch biopsy traverses the `64–128 µm` vascular plexus and sweeps vascular `S1PR1` directly into the bulk denominator.

Notice also why **S3** failed the strict `256 µm` within-block gate despite strong tile-level junctional enrichment (`med 71.6 µm` vs `194.6 µm`, MW $p = 4.48 \times 10^{-4}$): dermal `CXCL9/CXCL10/CD8A` signal is very sparse (`24/3,203` dermal tiles = `0.75%`), yet peaks `18x` above mid-reticular dermis specifically in the `64–128 µm` superficial papillary dermis (`2.24%` vs `0.12%`). Because `256 µm` spatial blocks are already mostly confined to a single depth zone, within-block depth comparisons among only `15` sparse blocks had low power ($p = 0.262$).

---

## 3. Spatial Niche Separation of Follicular $S_{\text{McSC}}$ Inside Pigment-Depleted vs. Pigment-Retained Epidermis (S2b)

Inside the `986` epidermal 32 µm tiles of this single vitiligo biopsy, `789` tiles (`80.0%`) have zero detectable mature pigment (`MEL_DIFF = TYR + TYRP1 + PMEL + MLANA = 0`) while `114` tiles (`11.6%`) retain pigment (`MEL_DIFF >= 2` UMIs):

| `MCSC_CORE` Gene | Pigment-Depleted Epidermis (`n = 789`, `% pos` / Mean CP10K) | Pigment-Retained Epidermis (`n = 114`, `% pos` / Mean CP10K) | Spatial Niche Pattern |
|---|---|---|---|
| `DCT` | `5.1%` / `0.352` | `64.9%` / `3.817` | Tracks retained melanocytes (`10.8x` higher in retained) |
| `EDNRB` | `1.1%` / `0.039` | `18.4%` / `0.566` | Tracks retained melanocytes (`14.7x` higher) |
| `SOX10` | `0.9%` / `0.025` | `8.8%` / `0.205` | Tracks retained melanocytes (`8.2x` higher) |
| `MITF` | `5.8%` / `0.337` | `20.2%` / `0.624` | Partially preserved in depleted epidermis |
| `KIT` | `1.8%` / `0.101` | `10.5%` / `0.291` | Partially preserved in depleted epidermis |
| `PAX3` | `0.3%` / `0.007` | `4.4%` / `0.068` | Sparse at 32 µm FFPE depth |
| `SNAI2` | **`33.5%` / `1.556`** | `70.2%` / `2.950` | Abundant basal epidermal / niche factor |
| `CTNNB1` | **`22.2%` / `0.924`** | `32.5%` / `0.899` | Preserved Wnt/$\beta$-catenin niche baseline |
| `KCTD10` | **`14.3%` / `0.533`** | `26.3%` / `0.683` | Preserved in depleted epidermis |
| `RHOA` | **`49.8%` / `2.686`** | `77.2%` / `3.549` | Preserved across epidermis |
| **`SOX9`** | **`4.7%` / `0.320`** | `1.8%` / `0.037` | **`8.7x` HIGHER mean CP10K in pigment-depleted niches** |
| **`LGR5`** | **`1.0%` / `0.043`** | `0.9%` / `0.022` | **`2.0x` HIGHER mean CP10K in pigment-depleted niches** |

---

## 4. Laminin-332 Basement-Membrane Axis & Spatial Autocorrelation Control (S4)

| Epidermal Axis Correlated With `LAM332` (`LAMA3+LAMB3+LAMC2`) | Naive 32 µm Tile Spearman (`n = 986`) | `256 µm` Spatial-Block Spearman (`n = 40` blocks) | Interpretation |
|---|---:|---:|---|
| `S_McSC_spatial` (12 genes) | $\rho = +0.373$ ($p = 7.21 \times 10^{-34}$) | $\rho = +0.308$ ($p = 0.053$) | Consistent positive basement-membrane coupling |
| `MEL_DIFF` (`TYR/TYRP1/PMEL/MLANA`) | $\rho = +0.277$ ($p = 6.97 \times 10^{-19}$) | $\rho = +0.298$ ($p = 0.062$) | Consistent positive coupling with retained pigment |
| `CXCL9 + CXCL10` | $\rho = +0.044$ ($p = 0.170$) | $\rho = +0.033$ ($p = 0.838$) | Null (no epidermal laminin-chemokine coupling) |
| **`PDE4B`** (exploratory) | $\rho = +0.081$ ($p = 0.011$) | **$\rho = -0.042$ ($p = 0.797$)** | **Spatial autocorrelation artifact eliminated by `256 µm` blocking** |

---

## 5. Practical Visium HD FFPE Probe-Set Audit for Clinical Substudies

Inspecting the official 10x Visium HD Human v2 FFPE 18,085-gene probe manifest (`features.tsv.gz`) documents two immediate protocol constraints for Roadmap 3.5 / 2.1 clinical biopsy substudies:
1. **`MCSC_CORE_GENES` (`12/12`), `MEL_DIFF_GENES` (`4/4`), and `CIRCULATING_EGRESS_GENES` (`3/3`) are 100% covered natively** on standard Visium HD FFPE arrays.
2. **`TRM_CORE_GENES` is missing `ITGAE` (`CD103`) and `CD8B`, and `HOUSEKEEPING_GENES` is missing `GAPDH` and `RPLP0`** on the standard Visium HD FFPE probe panel. Any future clinical study deploying Visium HD FFPE to score unmodified 17-gene $S_{\text{TRM}}$ must therefore order a small **custom spike-in probe panel** (`ITGAE`, `CD8B`, `GAPDH`, `RPLP0`) or compute epidermal CP10K scores directly on isolated epidermal zones (`0 µm`) where vascular `S1PR1` is physically excluded.
