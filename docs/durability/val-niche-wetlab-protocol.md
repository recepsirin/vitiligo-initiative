# Empirically Powered Ex-Vivo Wet-Lab Validation Protocol (`VAL-NICHE-2026-V1`)

- **License:** `Apache-2.0` (reproducible from public GEO cohorts `GSE234070`, `GSE129921`, `GSE272551` + Seals #31–#32)
- **Causal Ladder Ceiling:** Strictly `< perturbation_in_vitro` — preclinical laboratory assay blueprint & statistical analysis plan (SAP); **not** clinical dosing or medical advice.
- **Anchored Seals:** Seal #31 (`be92477aa5e7`) + Seal #32 (`96aee903a2d0`)
- **Generated:** `2026-12-20T13:22:39Z`
- **Summary Figure:** [`fig17_val_niche_wetlab_power.svg`](../figures/methods/fig17_val_niche_wetlab_power.svg)
- **Machine-Readable Power Package:** [`val-niche-wetlab-power.json`](data/val-niche-wetlab-power.json)

---

## 1. Key Quantitative Power Takeaways (Exact Non-Central *t* Distribution)

- **Composite PD vs. single-gene qPCR in ex vivo skin (`GSE234070`):** Under `IFN-γ`, single-gene `CXCL9` carries biological replicate `SD = 1.451` log2 units (requiring **`N = 35`/arm** unpaired at `α = 0.05` for `80%` power to detect a `50%` drop). Switching to the locked 16-gene `IFN_JAK_16g` composite cuts replicate SD **`2.86×`** to **`0.508` log2**, needing only **`N = 7` donor-matched explants** at multi-arm `α = 0.01` (`Bonferroni` for 5 leads) — reaching **`94.4%`** exact power at recommended `N = 8` donors.
- **Primary human melanocyte safety counter-screen (`GSE129921`):** Using the 5-gene melanocyte trophic composite (`TROPHIC_5g`: `KIT/MET/EDNRB/FZD1/CDH1`, paired donor `SD = 0.230` log2), **`N = 6` paired human donors** reaches **`84.8%`** exact power at `α = 0.01` (`>99%` at `α = 0.05`) to detect a `>= 30%` drug-induced trophic loss (guarded by `PAZOPANIB` positive toxicity control).
- **Plate blocking in 3D pigmented epidermis (`GSE272551`, `MEL-300-B`):** Blocking treatments within each `MEL-300-B` lot reduces `MEL_DIFF_5g` SD from **`0.154`** (unblocked cross-plate) to **`0.062`** log2 units.

![Four-panel empirically powered ex-vivo wet-lab validation design](../figures/methods/fig17_val_niche_wetlab_power.svg)

---

## 2. Three-Stage Go/No-Go Preclinical Cascade

| Stage | Human Model System | Recommended `N` | Primary Endpoint | Empirical SD (`log2`) | Pre-Specified Go/No-Go Gate |
|---|---|---:|---|---:|---|
| **Stage 1 — Primary Human Melanocyte Paired-Donor KIT/Trophic Safety Counter-Screen** | `GSE129921` | `6` | TROPHIC_5g (KIT/MET/EDNRB/FZD1/CDH1) & MEL_DIFF_5g (TYR/DCT/PMEL/MLANA/MITF) | `0.230` | PASS if at 10x ChEMBL median IC50: (a) TROPHIC_5g & MEL_DIFF_5g decline < 30% (delta > -0.515 log2) vs DMSO, (b) cell viability >= 85% (CellTiter-Glo), and (c) positive control Pazopanib suppresses KIT/MEL_DIFF >= 30%. |
| **Stage 2 — 3D Pigmented Human Epidermis (MEL-300-B) Topical Permeation & Barrier Rescue** | `GSE272551` | `6` | MEL_DIFF_5g, TROPHIC_5g, epidermal Fontana-Masson melanin, & Franz/tissue drug concentration | `0.062` | PASS for topical small molecules (MAVORIXAFOR passive vehicle; MARAVIROC enhanced vehicle) if epidermal tissue free concentration >= 10x ChEMBL IC50 at 24h without barrier/melanin loss (MEL_DIFF_5g within 20% of vehicle). |
| **Stage 3 — Ex Vivo Human Skin Explants: JAK1-Escape Add-On & Receptor Preservation** | `GSE234070` | `8` | IFN_JAK_16g composite PD suppression & TROPHIC_5g melanocyte receptor restoration | `0.508` | PASS (promotes lead from < perturbation_in_vitro to ex-vivo human validated) if add-on reduces residual IFN_JAK_16g >= 35% (delta <= -0.62 log2, p < 0.01) beyond sub-maximal ruxolitinib OR restores TROPHIC_5g >= +0.50 log2 while preserving epidermal CDH1/KIT. |

---

## 3. Empirical Variance & Exact Non-Central *t* Sample-Size Calibration

| Cohort | Readout Endpoint | Design | Empirical Δ (`log2`) | Empirical SD (`log2`) | `N` (`50%` drop, `α=0.05`) | `N` (`50%` paired, `α=0.01`) | `N` (`30%` tox paired, `α=0.01`) | MDE @ `N=6` (`α=0.05`, linear %) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `GSE234070` | Explant IFN/JAK 16-gene PD module | `two_sample` | `-0.684` | `0.508` | `6` | `7` | `15` | `46.9%` |
| `GSE234070` | Explant single-gene CXCL9 | `two_sample` | `-0.710` | `1.451` | `35` | `28` | `>80` | `83.6%` |
| `GSE234070` | Explant single-gene CXCL10 | `two_sample` | `-1.113` | `1.149` | `22` | `19` | `62` | `76.1%` |
| `GSE234070` | Explant melanocyte trophic 5-receptor panel (KIT/MET/EDNRB/FZD1/CDH1) | `two_sample` | `+0.067` | `0.204` | `3` | `4` | `6` | `22.4%` |
| `GSE234070` | Explant melanocyte differentiation 5-gene panel (TYR/DCT/PMEL/MLANA/MITF) | `two_sample` | `+0.085` | `0.197` | `3` | `4` | `6` | `21.8%` |
| `GSE129921` | Primary melanocyte trophic 5-receptor panel (KIT/MET/EDNRB/FZD1/CDH1) | `paired` | `-1.033` | `0.230` | `3` | `4` | `6` | `20.4%` |
| `GSE129921` | Primary melanocyte pigment 5-gene panel (TYR/DCT/PMEL/MLANA/MITF) | `paired` | `-1.351` | `0.298` | `3` | `5` | `8` | `25.7%` |
| `GSE129921` | Primary melanocyte single-gene KIT | `paired` | `-1.143` | `0.600` | `6` | `8` | `20` | `44.9%` |
| `GSE129921` | Primary melanocyte IFN/JAK 16-gene response | `paired` | `+6.092` | `0.529` | `5` | `7` | `16` | `40.9%` |
| `GSE272551` | 3D pigmented skin (MEL-300-B) MEL_DIFF 5-gene panel | `two_sample` | `+0.381` | `0.062` | `2` | `3` | `3` | `7.4%` |
| `GSE272551` | 3D pigmented skin (MEL-300-B) trophic 5-receptor panel | `two_sample` | `+0.067` | `0.048` | `2` | `3` | `3` | `5.8%` |
| `GSE272551` | 3D pigmented skin (MEL-300-B) IFN/JAK 16-gene baseline | `two_sample` | `-0.110` | `0.058` | `2` | `3` | `3` | `6.9%` |

---

## 4. `ChEMBL 37`-Anchored Reagent, Dose-Ladder, & Control Portfolio

| Compound | Target | Protocol Role | Stages | MW (Da) | `log10 Kp` | `ChEMBL 37` `IC50` | Preclinical Dose Ladder | `KIT` `pChEMBL` | CT.gov Pigment AEs |
|---|---|---|---|---:|---:|---|---|---:|---|
| `MAVORIXAFOR` | `CXCR4` | `TEST_LEAD_TIER_A_PASSIVE_TOPICAL` | Stage 1 -> 2 -> 3 | `349.5` | `-2.31` | `22.91 nM` | 22.91 nM (1x), 229.1 nM (10x), 2291.0 nM (100x) | clean | — |
| `MARAVIROC` | `CCR5` | `TEST_LEAD_TIER_B_ENHANCED_TOPICAL` | Stage 1 -> 2 -> 3 | `513.7` | `-1.63` | `1.29 nM` | 1.29 nM (1x), 12.9 nM (10x), 129.0 nM (100x) | clean | `0/2,732` |
| `AXATILIMAB` | `CSF1R` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | — | — | Biologic/Ref | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | clean | `0/279` |
| `BASILIXIMAB` | `IL2RG` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | — | — | Biologic/Ref | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | clean | `0/2,346` |
| `EMAPALUMAB` | `IFNG` | `TEST_LEAD_TIER_C_SELECTIVE_BIOLOGIC` | Stage 1 -> 3 | — | — | Biologic/Ref | 1 ug/mL, 10 ug/mL, 50 ug/mL (isotype IgG matched) | clean | `0/202` |
| `RUXOLITINIB` | `JAK1/JAK2` | `BENCHMARK_APPROVED_TOPICAL_VITILIGO` | Stage 2 & 3 positive efficacy benchmark + add-on backbone | `306.4` | `-2.13` | `3.30 nM` | 30 nM (sub-maximal add-on), 300 nM (full JAK1 blockade), 1.5% cream ref | clean | — |
| `IGURATIMOD` | `MIF` | `DOWNGRADED_WATCH_SECONDARY` | Stage 1 toxicity check only | `374.4` | `-3.21` | `6760.83 nM` | 6760.83 nM (1x), 67608.3 nM (10x), 676083.0 nM (100x) | clean | — |
| `PAZOPANIB` | `CSF1R` | `POSITIVE_CONTROL_KIT_DEPIGMENTATION` | Stage 1 & 2 positive toxicity control | `437.5` | `-3.16` | `33.88 nM` | 33.88 nM (1x), 338.8 nM (10x), 3388.0 nM (100x) | **`8.74`** | `76/1,525` |
| `EDICOTINIB` | `CSF1R` | `BLOCKED_HIDDEN_KIT_COLLISION` | Blocked (do not advance) | `461.6` | `-1.29` | `10.00 nM` | 10.0 nM (1x), 100.0 nM (10x), 1000.0 nM (100x) | **`7.70`** | — |
| `LINIFANIB` | `CSF1R` | `BLOCKED_HIDDEN_KIT_COLLISION` | Optional Stage 1 validation of Seal #32 catch | `375.4` | `-1.53` | `3.20 nM` | 3.2 nM (1x), 32.0 nM (10x), 320.0 nM (100x) | **`8.77`** | `0/30` |

---

## 5. Statistical Analysis Plan (SAP) Guardrails

1. **Donor-matched blocking is mandatory:** Every treatment arm (vehicle, ruxolitinib benchmark, candidate, and positive toxicity control) must be allocated to punches/wells from the **same human donor** so inter-donor baseline expression cancels out via paired differences (`Δ_i = y_treated,i - y_control,i`).
2. **Composite primary endpoints beat single-gene qPCR:** Lock `IFN_JAK_16g` (or a minimum 6-gene qPCR panel: `CXCL9, CXCL10, STAT1, IRF1, GBP1, HLA-DRA`) and `TROPHIC_5g` (`KIT, MET, EDNRB, FZD1, CDH1`) as co-primary endpoints to avoid underpowered single-gene `CXCL9` noise.
3. **Multiplicity control:** Apply Dunnett or Bonferroni adjustment across active test arms vs. matched control (`α_adj = 0.01` for `k = 5` qualified leads); report exact paired effect sizes (`log2` + linear `%`) and `95%` confidence intervals regardless of significance.
4. **Suction-blister / epidermal separation for `S1PR1` / `S_TRM` assays:** Per Seal #29–#30, do not infer epidermal `S1PR1` or `S_TRM` changes from unseparated full-thickness 1 mm bulk biopsies (`90.7%` dermal endothelium); separate epidermis enzymatically (dispase) or use spatial / single-cell readouts.
