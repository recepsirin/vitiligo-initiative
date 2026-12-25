# Lab & CRO Execution Package: `VAL-NICHE-2026-V1` (SOW, Reagent BOM & Blinded Plates)

- **License:** `Apache-2.0` · **Randomization Seed:** `2026`
- **Purpose:** Turnkey Statement of Work (SOW), reagent Bill of Materials (BOM), donor-matched blinded plate randomization, and RFQ checklist for academic dermatology labs or human-skin CROs to test whether FDA-approved, `KIT`-clean `JAK1`-escape leads (`MAVORIXAFOR`, `MARAVIROC`, `AXATILIMAB`, `BASILIXIMAB`, `EMAPALUMAB`) suppress residual `IFN-γ` pathology and preserve melanocyte trophic receptors (`KIT`/`MET`/`EDNRB`/`FZD1`/`CDH1`).
- **Anchored Power Analysis:** [`val-niche-wetlab-protocol.md`](val-niche-wetlab-protocol.md) (`Seal #31 be92477aa5e7` + `Seal #32 96aee903a2d0`) · Machine-readable package: [`val-niche-sow-and-plates.json`](data/val-niche-sow-and-plates.json)
- **Scope Notice:** Preclinical *in vitro* / *ex vivo* human tissue laboratory blueprint (`< perturbation_in_vitro`); not clinical dosing or medical advice.

---

## 1. Executive Study Design & Fast Go/No-Go Staging

To minimize capital risk, **Stage 1 runs standalone first** (3–4 weeks) as a rapid paired-donor melanocyte `KIT`/trophic safety gate (`N = 6` donors, `84.8%` power at `α = 0.01`). Only leads passing Stage 1 advance to **Stage 2** (3D `MEL-300-B` topical permeation & melanin preservation) and **Stage 3** (`N = 8` donor-matched *ex vivo* human skin explants on a `30 nM` sub-maximal ruxolitinib backbone, `94.4%` power at `α = 0.01`).

| Stage | Samples / Wells | Duration | Illustrative Academic Core* | Illustrative CRO Quote Range* | Primary Deliverables |
|---|---:|---|---|---|---|
| Stage 1: Primary Human Melanocytes (N=6 paired donors, 12 arms, +/- IFNG) | `144` | 3-4 weeks | $6,000 - $12,000 | $15,000 - $28,000 | CellTiter-Glo viability + RT-qPCR (TROPHIC_5g, MEL_DIFF_5g, IFN_JAK_6g) + raw Ct CSV |
| Stage 2: 3D Pigmented Epidermis MEL-300-B (N=6 plate-blocked inserts/arm, 6 arms) | `36` | 3-4 weeks | $9,000 - $16,000 | $22,000 - $38,000 | Epidermal free drug LC-MS/MS (24h) + Fontana-Masson melanin + MEL_DIFF_5g/TROPHIC_5g RT-qPCR |
| Stage 3: Ex Vivo Human Skin Explants (N=8 matched donors, 9 arms, dispase epidermis) | `72` | 4-6 weeks | $12,000 - $22,000 | $30,000 - $55,000 | Bulk RNA-seq or 29-gene RT-qPCR (IFN_JAK_16g + TROPHIC_5g + MEL_DIFF_5g) + CDH1/KIT IF optional |

*Illustrative planning ranges only; obtain binding itemized quotes via Section 5 RFQ checklist.*

---

## 2. Reagent & Control Bill of Materials (BOM)

All working concentrations are anchored deterministically to `ChEMBL 37` human median `IC50` values (`Seal #32`). `EDICOTINIB` is excluded from advancement (`KIT pChEMBL = 7.70`); `LINIFANIB` (`KIT 8.77`) is retained strictly as an optional Stage 1 confirmation of Seal #32's hidden-`KIT` catch alongside positive control `PAZOPANIB` (`KIT 8.74`, `76/1,525` CT.gov pigment AEs).

| Compound | Target | Role | Stages | Working Dose Ladder | Stock Preparation & DMSO Cap | Procurement Qty |
|---|---|---|---|---|---|---|
| **`MAVORIXAFOR`** | `CXCR4` | `TEST_LEAD_TIER_A_PASSIVE_TOPICAL` | Stage 1 -> 2 -> 3 | 22.91 nM (1x), 229.1 nM (10x), 2291.0 nM (100x) | 10 mM in cell-culture DMSO (3.49 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |
| **`MARAVIROC`** | `CCR5` | `TEST_LEAD_TIER_B_ENHANCED_TOPICAL` | Stage 1 -> 2 -> 3 | 1.29 nM (1x), 12.9 nM (10x), 129.0 nM (100x) | 10 mM in cell-culture DMSO (5.14 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |
| **`AXATILIMAB`** | `CSF1R` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | 5 mg/mL sterile PBS (low-endotoxin < 0.1 EU/mg); store 4 C; match human IgG1/IgG4 isotype control | 500 ug research-grade low-endotoxin biosimilar/mAb |
| **`BASILIXIMAB`** | `IL2RG` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | 5 mg/mL sterile PBS (low-endotoxin < 0.1 EU/mg); store 4 C; match human IgG1/IgG4 isotype control | 500 ug research-grade low-endotoxin biosimilar/mAb |
| **`EMAPALUMAB`** | `IFNG` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | 5 mg/mL sterile PBS (low-endotoxin < 0.1 EU/mg); store 4 C; match human IgG1/IgG4 isotype control | 500 ug research-grade low-endotoxin biosimilar/mAb |
| **`RUXOLITINIB`** | `JAK1/JAK2` | `BENCHMARK_APPROVED_TOPICAL_VITILIGO` | Stage 2 & 3 positive efficacy benchmark + add-on backbone | 30 nM (sub-maximal add-on), 300 nM (full JAK1 blockade), 1.5% cream ref | 10 mM in cell-culture DMSO (3.06 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |
| **`IGURATIMOD`** | `MIF` | `DOWNGRADED_WATCH_SECONDARY` | Stage 1 toxicity check only | 6760.83 nM (1x), 67608.3 nM (10x), 676083.0 nM (100x) | 10 mM in cell-culture DMSO (3.74 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |
| **`PAZOPANIB`** | `CSF1R` | `POSITIVE_CONTROL_KIT_DEPIGMENTATION` | Stage 1 & 2 positive toxicity control | 33.88 nM (1x), 338.8 nM (10x), 3388.0 nM (100x) | 10 mM in cell-culture DMSO (4.38 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |
| **`LINIFANIB`** | `CSF1R` | `BLOCKED_HIDDEN_KIT_COLLISION` | Optional Stage 1 validation of Seal #32 catch | 3.2 nM (1x), 32.0 nM (10x), 320.0 nM (100x) | 10 mM in cell-culture DMSO (3.75 mg/mL); store -20 C single-use aliquots; final DMSO <= 0.1% | 5 mg research-grade (>=98% HPLC, CoA required) |

---

## 3. Locked Gene-Expression Readout Panels (RT-qPCR / Bulk RNA-seq)

Per `VAL-NICHE-2026-V1` power calibration, **never** power explants on single-gene `CXCL9` (`SD = 1.451` log2, requiring `N = 35`/arm). Lock composite scores below (using **dispase-separated epidermis** in Stage 3 to avoid `90.7%` dermal vascular `S1PR1` dilution):

- **`IFN_JAK_6g_min_core` (6 genes):** `CXCL9, CXCL10, STAT1, IRF1, GBP1, HLA-DRA`
- **`IFN_JAK_16g_full` (16 genes):** `CXCL9, CXCL10, CXCL11, STAT1, IRF1, GBP1, GBP5, IDO1, HLA-DRA, ISG15, MX1, OAS1, IFIT1, IFIT3, IFITM1, SOCS1`
- **`TROPHIC_5g_receptor_blindness` (5 genes):** `KIT, MET, EDNRB, FZD1, CDH1`
- **`MEL_DIFF_5g_pigment_identity` (5 genes):** `TYR, DCT, PMEL, MLANA, MITF`
- **`EPIDERMAL_HOUSEKEEPING_3g` (3 genes):** `PPIA, RPL13A, B2M`

---

## 4. Donor-Matched Blinded Randomization Summary (`seed = 2026`)

Full well-by-well donor orders and the sealed `blind_code -> compound` unblinding keys are stored in [`val-niche-sow-and-plates.json`](data/val-niche-sow-and-plates.json). Keep the lab operator blinded to treatment identities (`S1-ARM-01`..`S3-ARM-09`) until raw Ct / FASTQ tables are locked and transmitted.

### Stage 1 — Primary Human Melanocytes (`N = 6` paired donors × `12` blinded arms × `± IFN-γ`)

| Blind Code | Compound | Dose | Protocol Role |
|---|---|---|---|
| `S1-ARM-01` | DMSO Vehicle (0.1%) | 0.1% v/v | Vehicle neutral |
| `S1-ARM-02` | MAVORIXAFOR | 2,291 nM (100x IC50) | Tier A therapeutic window check |
| `S1-ARM-03` | PAZOPANIB | 339 nM (10x IC50) | Positive KIT depigmentation toxicity control |
| `S1-ARM-04` | RUXOLITINIB | 300 nM (full JAK1) | Approved vitiligo benchmark |
| `S1-ARM-05` | EMAPALUMAB | 10 ug/mL | Tier C anti-IFNG benchmark biologic |
| `S1-ARM-06` | MAVORIXAFOR | 22.9 nM (1x IC50) | Tier A passive topical lead |
| `S1-ARM-07` | MARAVIROC | 12.9 nM (10x IC50) | Tier B enhanced topical lead |
| `S1-ARM-08` | LINIFANIB | 32.0 nM (10x IC50) | Optional Seal #32 hidden-KIT validation control |
| `S1-ARM-09` | BASILIXIMAB | 10 ug/mL | Tier C selective IL2RA/IL2RG biologic |
| `S1-ARM-10` | AXATILIMAB | 10 ug/mL | Tier C selective CSF1R biologic |
| `S1-ARM-11` | MAVORIXAFOR | 229 nM (10x IC50) | Tier A passive topical lead (primary gate) |
| `S1-ARM-12` | Recombinant hIFN-gamma | 10 ng/mL | Cytokine receptor-blindness positive control |

### Stage 2 — 3D Pigmented Epidermis `MEL-300-B` (`N = 6` plate-blocked inserts × `6` blinded arms)

| Blind Code | Compound | Dose | Protocol Role |
|---|---|---|---|
| `S2-ARM-01` | Matched Topical Cream/Hydrogel Vehicle | 10 uL/cm2 | Plate-blocked vehicle control |
| `S2-ARM-02` | RUXOLITINIB 1.5% cream / 300 nM ref | 10 uL/cm2 | Approved vitiligo topical benchmark |
| `S2-ARM-03` | MARAVIROC 1.0% permeation-enhanced gel | 10 uL/cm2 | Tier B enhanced topical formulation |
| `S2-ARM-04` | MAVORIXAFOR 0.5% passive topical gel | 10 uL/cm2 | Tier A passive topical formulation |
| `S2-ARM-05` | MAVORIXAFOR 1.5% passive topical gel | 10 uL/cm2 | Tier A passive topical high-strength |
| `S2-ARM-06` | PAZOPANIB 0.5% topical control | 10 uL/cm2 | Positive KIT pigment-loss toxicity control |

### Stage 3 — Ex Vivo Human Skin Explants (`N = 8` donor-matched split-skin × `9` blinded arms)

| Blind Code | Compound | Dose | Protocol Role |
|---|---|---|---|
| `S3-ARM-01` | hIFN-gamma + RUXOLITINIB (sub-max backbone) | 30 nM | Incomplete JAK1 blockade comparator |
| `S3-ARM-02` | Backbone (IFNG + RUX 30 nM) + MARAVIROC | 12.9 nM (10x) | Tier B enhanced topical add-on |
| `S3-ARM-03` | Unstimulated + Vehicle (0.1% DMSO) | 0.1% v/v | Matched donor healthy skin baseline |
| `S3-ARM-04` | Backbone (IFNG + RUX 30 nM) + BASILIXIMAB | 10 ug/mL | Tier C IL2RA/IL2RG biologic add-on |
| `S3-ARM-05` | Backbone (IFNG + RUX 30 nM) + AXATILIMAB | 10 ug/mL | Tier C selective CSF1R biologic add-on |
| `S3-ARM-06` | hIFN-gamma (10 ng/mL) + Vehicle | 10 ng/mL | Untreated inflammatory injury control |
| `S3-ARM-07` | hIFN-gamma + RUXOLITINIB (maximal JAK1) | 300 nM | Full JAK1 suppression benchmark |
| `S3-ARM-08` | Backbone (IFNG + RUX 30 nM) + MAVORIXAFOR | 229 nM (10x) | Tier A passive topical add-on |
| `S3-ARM-09` | Backbone (IFNG + RUX 30 nM) + EMAPALUMAB | 10 ug/mL | Tier C anti-IFNG neutralization control |

---

## 5. CRO & Academic Lab Technical RFQ Checklist

Send these 8 questions alongside [`val-niche-wetlab-protocol.md`](val-niche-wetlab-protocol.md) to candidate execution partners (**Genoskin**, **MatTek**, **StratiCELL**, **Bioalternatives**, **QIMA Life Sciences**, or academic dermatology cores):

1. Can you source N=6-8 de-identified human skin donors (Fitzpatrick phototypes III-V preferred for basal melanin signal) with matched paired punches allocated across all arms within each donor?
2. What is your validated viability window (48h vs 72h) for ex vivo human skin explants (4-6 mm punches) stimulated with recombinant hIFN-gamma (10 ng/mL)?
3. Can you perform enzymatic epidermal-dermal separation (dispase) prior to RNA extraction so epidermal S_TRM / TROPHIC_5g readouts are not diluted by dermal endothelium (90.7% S1PR1 confounding per Seal #29)?
4. For Stage 2 (MatTek MEL-300-B or equivalent reconstructed pigmented epidermis), can you plate-block all 6 arms within each tissue lot and quantify 24h free epidermal tissue drug concentration by LC-MS/MS?
5. Can you execute blinded arm codes (S1-ARM-01..S3-ARM-09) provided by sponsor and return raw, unnormalized RT-qPCR Ct tables / FASTQ counts + viability spreadsheets under an open Apache-2.0 data-release agreement?
6. Do you confirm strict vehicle parity (<= 0.1% DMSO final concentration across all small-molecule arms and matched IgG isotype for biologic arms)?
7. Will positive controls (Pazopanib 339 nM KIT toxicity in Stage 1/2; Ruxolitinib 30 nM vs 300 nM in Stage 3) be run on every donor plate with pre-specified QC pass thresholds?
8. What is the exact itemized pricing and lead time to run Stage 1 standalone first as a fast Go/No-Go gate before committing budget to Stages 2 and 3?

---

## 6. Optional Seal #33 Receptor-Rescue Stage-3 Extension (`ROFLUMILAST` / `NETARSUDIL`)

Pre-registered **Seal #33** ([`trophic-receptor-rescue-result.md`](../repigmentation/trophic-receptor-rescue-result.md), SHA-256 `f6dbc7a062db`) showed that `JAK1` knockdown restores `KIT` (`+0.735 log2`) but leaves `EDNRB` (`−0.289`) unrescued, whereas topical PDE4 inhibition selectively rescues `EDNRB` (`+0.490 log2`) + `MEL_DIFF_5g` (`+0.510 log2`), and `ChEMBL 37` + `Potts–Guy` qualified two immediately accessible FDA-approved topical small molecules (`MW <= 500`, `KIT`-clean, `0` CT.gov depigmentation AEs): **`ROFLUMILAST`** (`PDE4B/D`, `IC50 = 0.69 nM`, `log10 Kp −1.61`; optional Stage 3 arm at `6.9 nM` `10×` on top of `RUXOLITINIB 30 nM + MAVORIXAFOR 229 nM`) and **`NETARSUDIL`** (`ROCK1/2`, `IC50 = 17.8 nM`, `log10 Kp −2.02`; optional `178 nM` `10×` arm). Add 1–2 donor-matched punches per donor in Stage 3 if budget allows testing immune-shield + receptor-rescue synergy in a single run.
