# Pre-Registered Result: Reversing IFN-γ Melanocyte Receptor Blindness (`TROPHIC_5g`) & Hairless/Acral Repigmentation (`Seal #33`)

- **Protocol:** `PREREG-TROPHIC-RECEPTOR-RESCUE-ACRAL-2026-V1` ([pre-registration](trophic-receptor-rescue-preregistration.md), SHA-256 `f6dbc7a062db`, sealed `2026-12-25T16:51:32Z` prior to evaluation)
- **License:** `Apache-2.0` (`ChEMBL 37` activities `CC BY-SA 3.0`; zero `CC BY-NC` or `HAI-DEF` contamination)
- **Machine-Readable Ledger:** [`docs/repigmentation/data/trophic-receptor-rescue-validation.json`](data/trophic-receptor-rescue-validation.json)
- **Reproducibility Script:** [`scripts/repigmentation/validate_trophic_receptor_rescue.py`](../../scripts/repigmentation/validate_trophic_receptor_rescue.py) ([`src/vitiligo/models/trophic_receptor_rescue.py`](../../src/vitiligo/models/trophic_receptor_rescue.py))

![Seal #33: Reversing IFN-gamma Melanocyte Receptor Blindness (TROPHIC_5g) & Acral Repigmentation](../figures/methods/fig20_trophic_receptor_rescue.svg)

---

## 1. Headline Verdict (`2/6` Locked Gates PASS + 4 High-Signal Mechanistic Diagnostics)

Every pre-registered threshold was evaluated verbatim without post-hoc adjustment. Together, the two passing gates (`R5`, `R6`) and four honest fails/partials (`R1`–`R4`) sharpen the translational strategy for [`VAL-NICHE-2026-V1`](../durability/val-niche-sow-and-bom.md):

| Gate | Cohort / Source | Primary Result | Locked Threshold | Verdict |
|---|---|---|---|---|
| **`R1`** | `GSE234070` *ex vivo* human skin (`JAK1` siRNA `si3033`) | `Δ TROPHIC_5g = +0.067 log2` (`p = 0.332`, `2/5` up: `KIT +0.735`, `FZD1 +0.160`, **`EDNRB −0.289`**, `MET −0.202`, `CDH1 −0.070`) | `Δ >= +0.30`, `p < 0.05`, `>= 3/5` up | **`FAIL`** (`JAK1_ALONE_INSUFFICIENT_FOR_TROPHIC_RESCUE`) |
| **`R2`** | `GSE272551` 3D pigmented skin (`Crisaborole` & `PF-07038124`) | `Crisaborole` `Δ = +0.067` (`p = 0.0145`, `3/5` up, **`EDNRB +0.308`**, `MEL_DIFF +0.457`); `PF-07038124` `Δ = +0.109` (`p = 0.0015`, `3/5` up, **`EDNRB +0.490`**, `MEL_DIFF +0.510`) | Both `Δ >= +0.20`, `p < 0.05`, `>= 3/5` up | **`FAIL`** (enzyme + `EDNRB` rescue without `FZD1`/`CDH1`) |
| **`R3`** | `GSE150954` NB-UVB (`MCBG`/`KCBG`) & `GSE256271` NB-UVB responders | **`R3a`**: `MCBG` `Δ = +0.583` (`4/5` up: `EDNRB +1.25`, `MET +1.17`, `KIT +0.78`, `CDH1 +0.20`, `FZD1 −0.49`) — missed `MCBG > KCBG` (`+1.031`). **`R3b` PASS**: responders vs non-responders **`Δ = +2.759 log2` (`AUROC = 0.9375`, `KIT +5.55`, `FZD1 +5.66`)** | Both `R3a` & `R3b` pass | **`PARTIAL`** (`R3b` PASS; `R3a` non-selective across bulge) |
| **`R4`** | `GSE302067` hairless `hk14SCF/HRM` vitiligo vs control | **`5/5` receptors down**, **`AUROC = 1.000`** (`p = 0.0286`), `Δ = −0.444 log2` (`Ednrb −1.204`, `Cdh1 −0.429`, `Kit −0.411`, `Met −0.108`, `Fzd1 −0.068`; `MEL_DIFF −2.110`) | `Δ <= −0.50`, `AUROC >= 0.90`, `>= 4/5` down | **`FAIL`** (near-miss by `0.056 log2`; `5/5` directionally confirmed) |
| **`R5`** | `GSE188603` (`HCQ`), `GSE344141` (`Fluoxetine`/`NB-UVB`), `GSE31641` (`4-TBP`/`MBEH`) | **`R5a` PASS**: basal `HCQ` flat (`+0.034 log2`). Diagnostics: `Fluoxetine` d3 `TROPHIC_5g −0.038` (`Kit +0.28`, `MEL_DIFF +0.31`); **`4-TBP` chemical phenol strips `TROPHIC_5g` by `−1.035 log2` (`KIT −2.83`, `CDH1 −1.14`, `EDNRB −0.92`)**, matching `IFN-γ` (`−1.033`) | `|Δ HCQ| < 0.25` | **`PASS`** |
| **`R6`** | `ChEMBL 37` + `RDKit` (`Potts–Guy`) + `CT.gov` safety (`14` candidates across `5` axes) | **`3/14` FDA-approved small molecules pass ALL 4 filters across `3` axes:** **`ROFLUMILAST`** (`PDE4`, `0.69 nM`, `Kp −1.61`), **`NETARSUDIL`** (`ROCK1/2`, `17.8 nM`, `Kp −2.02`), **`VILAZODONE`** (`HTR1A`, `0.40 nM`, `Kp −2.55`) — all `MW <= 500 Da`, `KIT`-clean, `0` CT.gov pigment AEs | `>= 2` axes with `>= 1` compound passing all 4 filters | **`PASS`** (`3` axes qualified) |

---

## 2. Four Mechanistic Insights Directly Advancing the Cure

1. **Clinical NB-UVB Non-Response Maps Directly to Melanocyte Receptor Blindness (`R3b`):** In human vitiligo lesions (`GSE256271`), lesions that fail NB-UVB phototherapy exhibit a **`−2.76 log2` (`6.8×`) collapse in `TROPHIC_5g` (`AUROC = 0.9375`)**, led by **`FZD1` (`−5.66 log2`)** and **`KIT` (`−5.55 log2`)**. Combined with `R4` (`5/5` trophic receptors down in hairless vitiligo, `AUROC = 1.000`, `Ednrb −1.20 log2`), receptor loss is a conserved hallmark of refractory and hairless/acral-like lesions.
2. **Complementary Receptor Coverage Between `JAK1` Inhibition and Topical `PDE4` Inhibition (`R1` + `R2`):**
   - `JAK1` knockdown (`GSE234070`) rescues **`KIT` (`+0.735 log2`)** but fails to rescue **`EDNRB` (`−0.289`)**, `MET` (`−0.202`), or `CDH1` (`−0.070`).
   - Both topical PDE4 inhibitors (`GSE272551`) robustly induce **`MEL_DIFF_5g` (`+0.46`/`+0.51 log2`)** and selectively upregulate **`EDNRB` (`+0.308`/`+0.490 log2`, `p = 0.0145`/`0.0015`)** — closing the exact `EDNRB` gap missed by `JAK1` blockade, while still leaving `FZD1` and `CDH1` unrescued.
3. **Chemical Phenol `4-TBP` Converges on the Same Receptor-Stripping Axis as `IFN-γ` (`R5c`):** Despite triggering UPR/`CXCL8` independently of `IFN_JAK` (Seal #19), `4-TBP` strips `TROPHIC_5g` by **`−1.035 log2`** (`KIT −2.83`, `CDH1 −1.14`, `EDNRB −0.92`) — identical in magnitude to direct `IFN-γ` exposure on primary human melanocytes (`−1.033 log2`).
4. **Immediate Stage-3 Dual-Arm Recommendation for `VAL-NICHE-2026-V1` (`R6`, strictly `< perturbation_in_vitro`):**
   - **`ROFLUMILAST`** (already FDA-approved as topical dermatologic foam/cream; `MW 403.2 Da`, `Potts–Guy log10 Kp −1.61`, `PDE4B/D IC50 = 0.69 nM`, `KIT`-clean) is the highest-priority **receptor-rescue & `PDE4B`-barrier partner** to test alongside `RUXOLITINIB` + `MAVORIXAFOR` in `VAL-NICHE-2026-V1` Stage 3 (`6.9 nM` = `10× IC50`).
   - **`NETARSUDIL`** (FDA-approved ophthalmic topical `ROCK1/2` inhibitor; `MW 453.5 Da`, `Kp −2.02`, `17.8 nM`, `KIT`-clean) is the primary orthogonal adhesion/migration partner (`178 nM` = `10× IC50`).
   - **`TIDEGLUSIB`** (`GSK3B`/WNT; `MW 334.4 Da`, `Kp −2.44`, `102.3 nM`, `KIT`-clean) missed the locked `100 nM` gate by `2.3 nM` and is recorded honestly as a non-qualifying near-miss WNT/`FZD1` tool comparator; peptide `AFAMELANOTIDE` (`1,646.9 Da`) and `DERSIMELAGON` (`675.8 Da`) failed passive topical `MW <= 500 Da`.

---

## 3. Complete `R6` ChEMBL 37 + `Potts–Guy` Portfolio Table (`14` Clinical Candidates)

| Compound | Axis | Clinical Status | MW (Da) | `log10 Kp` | Median `IC50` (nM) | `KIT` | CT.gov Pigment AEs | Qualified (`R6`) |
|---|---|---|---:|---:|---:|---|---:|---|
| **`ROFLUMILAST`** | `PDE4` | FDA-approved topical | `403.2` | **`−1.61`** | **`0.69`** | clean | `0` | **YES** |
| **`NETARSUDIL`** | `ROCK1_2` | FDA-approved topical (ophth) | `453.5` | **`−2.02`** | **`17.78`** | clean | `0` | **YES** |
| **`VILAZODONE`** | `HTR1A` | FDA-approved oral | `441.5` | **`−2.55`** | **`0.40`** | clean | `0` | **YES** |
| `TIDEGLUSIB` | `GSK3B_WNT` | Phase 2 | `334.4` | `−2.44` | `102.33` *(near-miss)* | clean | `0` | No (`>100 nM`) |
| `CRISABOROLE` | `PDE4` | FDA-approved topical | `251.1` | `−3.14` | `134.90` | clean | `0` | No (`Kp`, `IC50`) |
| `APREMILAST` | `PDE4` | FDA-approved oral | `460.5` | `−3.80` | `33.88` | clean | `0` (`40` trials) | No (`Kp`) |
| `RIPASUDIL` | `ROCK1_2` | PMDA-approved topical | `323.4` | `−3.45` | `33.11` | clean | `0` | No (`Kp`) |
| `BELUMOSUDIL` | `ROCK1_2` | FDA-approved oral | `452.5` | `−2.06` | `501.19` | clean | `0` | No (`IC50`) |
| `BUSPIRONE` | `HTR1A` | FDA-approved oral | `385.5` | `−3.59` | `19.95` | clean | `0` | No (`Kp`) |
| `TANDOSPIRONE` | `HTR1A` | Approved oral | `383.5` | `−4.06` | `13.49` | clean | `0` | No (`Kp`) |
| `FASUDIL` | `ROCK1_2` | Approved systemic | `291.4` | `−3.63` | `316.23` | clean | `0` | No (`Kp`, `IC50`) |
| `AFAMELANOTIDE` | `MC1R` | FDA-approved implant | `1646.9` | `−15.68` | `0.87` | clean | `0` (`2` trials) | No (`MW > 500`) |
| `DERSIMELAGON` | `MC1R` | Phase 3 oral | `675.8` | `−2.62` | `n/a` | clean | `0` | No (`MW > 500`) |
| `DIFAMILAST` | `PDE4` | PMDA-approved topical | `446.4` | `−1.85` | `n/a` | clean | `0` | No (`ChEMBL IC50 n/a`) |
