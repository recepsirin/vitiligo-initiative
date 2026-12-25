# Seal #34 Result: Topical Co-Formulation Flux, Viable-Epidermis Margin, Cutaneous ADME & openFDA Safety Audit

- **Protocol ID:** `PREREG-TOPICAL-COFORMULATION-EXPOSURE-SAFETY-2026-V1` (Seal #34 · SHA-256 `b64e01f17e46` · verified=`True`)
- **Overall Scoreboard:** **`5/5` Primary Gates PASS**
- **License:** Apache-2.0 (`ChEMBL 37` `CC BY-SA 3.0`; US FDA openFDA labels/FAERS public domain)
- **Causal-Ladder Ceiling:** Strictly `< perturbation_in_vitro` (computational biopharmaceutics, public human skin transcriptomics, and spontaneous FAERS pharmacovigilance; never clinical proof).

## 1. Pre-Registered Gate Scoreboard

| Gate | Domain | Verdict | Quantitative Evidence |
|---|---|---|---|
| **F1** | Stratum-Corneum Flux Calibration ($J_{\max}$) | **`PASS`** | Classic `<=500 Da` topicals (`n=8`, med $\log_{10} J_{\max}$ `-0.60`) vs. non-passive controls (`n=4`, `-5.74`): **AUROC `1.0000`**, MWU $p = 0.0020$ |
| **F2** | Viable-Epidermis Free Margin ($C_{\text{u,epi}} / \text{IC}_{50} \ge 10\times$) | **`PASS`** | Backbone `RUXOLITINIB` **`148.8x`**; **`2/5`** add-on leads clear $\ge 10\times$: `ROFLUMILAST`, `VILAZODONE` |
| **F3** | Human Vitiligo Skin Esterases vs. `CYP3A4` (`GSE311770`, `n=105`) | **`PASS`** | Active `PL`/`LS` median `CES1` **`22.93`** & `CES2` **`105.24`** CPM vs. `CYP3A4` **`0.267`** CPM (paired Wilcoxon $p = 2.92e-19$) |
| **F4** | Live openFDA FAERS `KIT` Depigmentation Calibration | **`PASS`** | **`3/4`** `KIT` controls flagged (`IMATINIB`, `PAZOPANIB`, `PEXIDARTINIB`) vs. **`0/5`** add-on leads flagged |
| **F5** | Unified `RUXOLITINIB` Co-Formulation Matrix | **`PASS`** | `5` complete pair cards; single-vehicle compatible lead(s): `ROFLUMILAST` |

## 2. Arm 1 — Stratum-Corneum Maximum Flux ($J_{\max}$) & Viable-Epidermis Margin

| Drug | Role | MW (Da) | cLogP | ESOL $S_{\text{aq}}$ (µg/mL) | $J_{\max}$ (µg/cm²/h) | $f_{\text{u,epi}}$ | $C_{\text{u,epi}}$ (nM) | $\text{IC}_{50}$ (nM) | Margin ($C_{\text{u,epi}}/\text{IC}_{50}$) | Amines / Esters |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `RUXOLITINIB` | `TOPICAL_BACKBONE` | 306.4 | 3.47 | 23.81 | 0.1773 | 0.085 | 490.9 | 3.30 | **148.8x** | 0A / 0E |
| `ROFLUMILAST` | `TOPICAL_CONTROL_AND_LEAD` | 403.2 | 5.03 | 1.65 | 0.0406 | 0.015 | 15.2 | 0.69 | **22.0x** | 0A / 0E |
| `CRISABOROLE` | `TOPICAL_CONTROL` | 251.1 | 1.57 | 478.68 | 0.3483 | 0.452 | 6,267.6 | 134.90 | **46.5x** | 0A / 0E |
| `DELGOCITINIB` | `TOPICAL_CONTROL` | 310.4 | 1.30 | 564.54 | 0.1150 | 0.529 | 1,960.7 | 2.80 | **700.2x** | 1A / 0E |
| `TAPINAROF` | `TOPICAL_CONTROL` | 254.3 | 4.39 | 8.96 | 0.6297 | 0.031 | 765.8 | 100.00 | **7.7x** | 0A / 0E |
| `CLOBETASOL PROPIONATE` | `TOPICAL_CONTROL` | 467.0 | 4.10 | 4.10 | 0.0091 | 0.043 | 8.3 | 1.50 | **5.5x** | 0A / 1E |
| `TRETINOIN` | `TOPICAL_CONTROL` | 300.4 | 5.60 | 3.76 | 1.0013 | 0.008 | 261.8 | 10.00 | **26.2x** | 0A / 0E |
| `MINOXIDIL` | `TOPICAL_CONTROL` | 209.2 | -0.13 | 10844.65 | 0.8841 | 0.834 | 35,222.1 | — | — | 3A / 0E |
| `TACROLIMUS` | `NON_PASSIVE_CONTROL` | 804.0 | 4.64 | 0.04 | 0.0000 | 0.024 | 0.0 | 0.50 | **0.0x** | 0A / 1E |
| `PIMECROLIMUS` | `NON_PASSIVE_CONTROL` | 810.5 | 5.72 | 0.01 | 0.0000 | 0.007 | 0.0 | 2.00 | **0.0x** | 0A / 1E |
| `AFAMELANOTIDE` | `NON_PASSIVE_CONTROL` | 1646.9 | -4.10 | 76.92 | 0.0000 | 0.834 | 0.0 | 0.87 | **0.0x** | 3A / 0E |
| `PAZOPANIB` | `NON_PASSIVE_AND_KIT_CTRL` | 437.5 | 3.14 | 8.70 | 0.0060 | 0.119 | 16.4 | 74.00 | **0.2x** | 2A / 0E |
| `IMATINIB` | `KIT_FAERS_CONTROL` | 493.6 | 4.59 | 0.76 | 0.0026 | 0.025 | 1.3 | 100.00 | **0.0x** | 3A / 0E |
| `SUNITINIB` | `KIT_FAERS_CONTROL` | 398.5 | 3.33 | 23.45 | 0.0387 | 0.097 | 94.4 | 13.00 | **7.3x** | 1A / 0E |
| `PEXIDARTINIB` | `KIT_FAERS_CONTROL` | 417.8 | 5.23 | 0.49 | 0.0136 | 0.012 | 3.9 | 12.00 | **0.3x** | 1A / 0E |
| `MAVORIXAFOR` | `ADDON_LEAD` | 349.5 | 3.58 | 20.84 | 0.1014 | 0.075 | 219.0 | 22.90 | **9.6x** | 2A / 0E |
| `NETARSUDIL` | `ADDON_LEAD` | 453.5 | 4.89 | 0.81 | 0.0078 | 0.018 | 3.0 | 17.78 | **0.2x** | 1A / 1E |
| `VILAZODONE` | `ADDON_LEAD` | 441.5 | 4.03 | 3.86 | 0.0108 | 0.046 | 11.3 | 0.40 | **28.3x** | 2A / 0E |
| `MARAVIROC` | `ADDON_LEAD` | 513.7 | 5.95 | 0.18 | 0.0041 | 0.005 | 0.4 | 1.29 | **0.3x** | 1A / 0E |
| `IGURATIMOD` | `DOWNGRADED_WATCH` | 374.4 | 2.52 | 57.82 | 0.0356 | 0.215 | 204.3 | 6760.80 | **0.0x** | 0A / 0E |

## 3. Arm 2 — Cutaneous Drug-Metabolism & Transport Panel in Human Vitiligo Skin

| Gene | GSE311770 PL/LS Med CPM | PL/LS % >=1 CPM | GSE298871 Keratinocyte (% pos) | Melanocyte (% pos) | Myeloid (% pos) | GSE234070 IFN-γ Stim TPM |
|---|---:|---:|---:|---:|---:|---:|
| `CES1` | 22.93 | 100.0% | 2.0% | 22.7% | 1.1% | 48.70 |
| `CES2` | 105.24 | 100.0% | 14.1% | 4.5% | 5.0% | 22.21 |
| `CYP3A4` | 0.27 | 21.6% | 0.1% | 0.0% | 0.0% | 0.00 |
| `CYP3A5` | 61.56 | 100.0% | 9.7% | 0.7% | 1.1% | 2.44 |
| `CYP2C9` | 0.58 | 39.2% | 0.0% | 0.0% | 0.0% | 0.05 |
| `CYP2D6` | 0.00 | 3.9% | 1.7% | 1.0% | 0.7% | 1.46 |
| `CYP1A1` | 0.23 | 31.4% | 1.1% | 0.3% | 0.0% | 31.40 |
| `CYP1B1` | 55.59 | 100.0% | 7.3% | 7.1% | 1.1% | 35.64 |
| `CYP2E1` | 2.64 | 84.3% | 2.2% | 0.0% | 2.0% | 0.84 |
| `UGT1A1` | 6.09 | 100.0% | 0.3% | 0.0% | 0.0% | 0.00 |
| `ABCB1` | 5.00 | 94.1% | 16.8% | 14.9% | 14.4% | 1.58 |
| `ABCG2` | 1.49 | 58.8% | 0.4% | 0.0% | 0.7% | 0.44 |

## 4. Arm 3 — Live openFDA FAERS Pharmacovigilance (Background: `21,053,772` Total Reports; `5,547` Depigmentation Cluster)

| Drug | Total FAERS | Depig. Reports | Depig. ROR (95% CI) | Fisher $p$ | Irrit./Contact Derm. | Irrit. ROR |
|---|---:|---:|---|---:|---:|---:|
| `PAZOPANIB` | 26,971 | 84 | 12.02 (9.69–14.92) | 4.91e-59 | 3 | 0.03 |
| `IMATINIB` | 41,786 | 55 | 5.04 (3.87–6.58) | 2.64e-21 | 5 | 0.04 |
| `SUNITINIB` | 39,145 | 26 | 2.53 (1.72–3.72) | 2.86e-05 | 9 | 0.07 |
| `PEXIDARTINIB` | 717 | 9 | 48.31 (25.02–93.29) | 6.75e-13 | 2 | 0.85 |
| `RUXOLITINIB` | 73,257 | 193 | 10.35 (8.96–11.95) | 4.60e-121 | 224 | 0.93 |
| `ROFLUMILAST` | 7,259 | 3 | 1.57 (0.51–4.87) | 3.00e-01 | 44 | 1.85 |
| `MAVORIXAFOR` | 8 | 0 | 0.00 (0 events; N=8) | 1.00e+00 | 0 | 0.00 |
| `NETARSUDIL` | 2,917 | 1 | 1.30 (0.18–9.24) | 5.36e-01 | 5 | 0.52 |
| `MARAVIROC` | 2,292 | 0 | 0.00 (0 events; N=2,292) | 1.00e+00 | 1 | 0.13 |
| `VILAZODONE` | 9,233 | 3 | 1.23 (0.40–3.83) | 4.39e-01 | 16 | 0.53 |
| `CRISABOROLE` | 9,605 | 22 | 8.74 (5.75–13.29) | 5.61e-14 | 1,621 | 63.18 |
| `TAPINAROF` | 1,974 | 3 | 5.78 (1.86–17.94) | 1.59e-02 | 275 | 49.40 |
| `TACROLIMUS` | 160,104 | 59 | 1.40 (1.09–1.81) | 8.05e-03 | 168 | 0.32 |

## 5. Arm 4 — Unified Pre-Clinical Co-Formulation Matrix (`RUXOLITINIB` 1.5% Backbone)

| Pair | Classification | Margin (Sens. Range) | FAERS Depig. | Key Flags & Vehicle Mitigation |
|---|---|---|---:|---|
| **`RUXOLITINIB + ROFLUMILAST`** | `SINGLE_VEHICLE_COMPATIBLE_LEAD` | 22.0x (11.0–44.0x) | 3 | **Flags:** None. Neutral/weakly ionizable <=500 Da molecule compatible with pH 5.0-5.5 aqueous O/W cream (mirrors FDA-approved Opzelura & Zoryve emulsion vehicles); candidate for single-tube or layered Stage 2/3 test. |
| **`RUXOLITINIB + MAVORIXAFOR`** | `LOW_EXPOSURE_OR_SAFETY_BLOCKED` | 9.6x (4.8–19.1x) | 0 | **Flags:** LOW_PASSIVE_EPIDERMAL_MARGIN, POLYBASIC_AMINE_PH5_DRAG (2 basic amines). Requires chemical penetration enhancer or higher non-aqueous loading. Protonates at pH 4.5-5.5 acid-mantle cream pH (reducing unionized partitioning); test sequential dosing or pH 6.5-7.5 / fatty-acid ion-pair vehicle separately from Ruxolitinib pH 5 cream. |
| **`RUXOLITINIB + NETARSUDIL`** | `LOW_EXPOSURE_OR_SAFETY_BLOCKED` | 0.2x (0.1–0.3x) | 1 | **Flags:** LOW_PASSIVE_EPIDERMAL_MARGIN, ESTER_PRODRUG_HYDROLYSIS_RISK (1 ester). Requires chemical penetration enhancer or higher non-aqueous loading. Susceptible to aqueous hydrolysis in O/W emulsions; formulate in anhydrous/low-water vehicle or apply sequentially (epidermal CES1/CES2 bioactivates locally to active metabolite). |
| **`RUXOLITINIB + VILAZODONE`** | `SEQUENTIAL_OR_PH_TUNED_VEHICLE_NEEDED` | 28.3x (14.2–56.7x) | 3 | **Flags:** POLYBASIC_AMINE_PH5_DRAG (2 basic amines). Protonates at pH 4.5-5.5 acid-mantle cream pH (reducing unionized partitioning); test sequential dosing or pH 6.5-7.5 / fatty-acid ion-pair vehicle separately from Ruxolitinib pH 5 cream. |
| **`RUXOLITINIB + MARAVIROC`** | `LOW_EXPOSURE_OR_SAFETY_BLOCKED` | 0.3x (0.2–0.7x) | 0 | **Flags:** LOW_PASSIVE_EPIDERMAL_MARGIN, MW_GT_500_DA. Requires chemical penetration enhancer or higher non-aqueous loading. Exceeds 500 Da Bos-Meinardi rule; use permeation enhancer or sequential delivery. |

## 6. Key Methodological & Pharmacovigilance Caveats

- **FAERS indication confounding (`RUXOLITINIB` / `CRISABOROLE`):** `RUXOLITINIB` (`193/73,257`, ROR `10.35`) is an FDA-approved vitiligo therapy (`Opzelura`), so spontaneous FAERS reports frequently log `Vitiligo` / disease progression as a reaction term (confounding by indication). By contrast, `PAZOPANIB` (`84/26,971`, ROR `12.02`), `IMATINIB` (`55/41,786`, ROR `5.04`), `PEXIDARTINIB` (`9/717`, ROR `48.31`), and `SUNITINIB` (`26/39,145`, ROR `2.53`) are oncology/TGCT drugs not indicated for vitiligo, isolating true `KIT`-mediated de novo depigmentation.
- **Sparse post-marketing denominator (`MAVORIXAFOR`):** `MAVORIXAFOR` (`Xolremdi`, FDA-approved 2024 for WHIM syndrome) currently has only `8` total FAERS reports (`0` depigmentation); its safety profile remains anchored primarily on Phase 3 / clinical trial monitoring and requires standard Stage 1 primary human melanocyte counter-screening (`VAL-NICHE-2026-V1`).
- **Cutaneous CYP substitution (`CYP3A5` & `CYP1B1`):** While hepatic `CYP3A4` is trace/absent in vitiligo skin (`0.27 CPM`, `0.00 TPM` in `GSE234070`), human vitiligo biopsies strongly express `CYP3A5` (`61.56 CPM`, `100%` of `PL`/`LS`), `CYP1B1` (`55.59 CPM`), and `ABCB1` (`16.8%` keratinocytes / `14.9%` melanocytes), warranting direct Stage 2 LC-MS/MS free-drug quantification in `MEL-300-B`.

![Figure 21 — Seal #34 Topical Co-Formulation Flux, Cutaneous ADME & openFDA FAERS Safety](../figures/methods/fig21_topical_coformulation_safety.svg)
