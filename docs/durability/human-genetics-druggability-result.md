# Pre-Registered Human Genetics, `gnomAD` Constraint, Directional `Zero-Onc` Repurposing, & ClinicalTrials.gov Human Safety Audit (Seal #31)

- **Protocol:** `PREREG-HUMAN-GENETICS-DRUGGABILITY-SAFETY-NICHE-2026-V1` (Seal #31, SHA-256 `be92477aa5e7...`, sealed `2026-12-20T07:51:21Z`, verified `True`)
- **License:** `Apache-2.0` (Open Targets Platform `26.09` [CC0], ClinicalTrials.gov v2 [Public Domain], HGNC; zero `CC BY-NC` Kinome or `HAI-DEF` EmbeddingGemma dependencies)
- **Generated:** `2026-12-20T07:56:27Z`
- **Overall Gate Tally:** **`5/6` PASS** (`G1a, G1b, G3, G4, G5` PASS; `G2` FAIL)

---

## Executive Gate Summary (`G1a–G5`)

| Gate | Scope | Verdict | Primary Quantitative Result |
|---|---|---|---|
| **G1a** | Mendelian Pigmentation Anchor (Class 1 vs Class 2) | **`PASS`** | Class 1: **`7/23`** Mendelian hypopigmentation genes (`DCT, EDN3, EDNRB, KIT, KITLG, MITF, TYR`, incl. `4` Seal #30 receptor-blindness genes) vs. Class 2: `1/34` (Fisher $p = 5.34e-03$) |
| **G1b** | Human Autoimmune GWAS Anchor (Classes 2+3 vs Class 1) | **`PASS`** | Immune/checkpoint Classes 2+3: **`22/45`** autoimmune GWAS genes vs. Class 1: `4/23` (Fisher $p = 0.0102$) |
| **G2** | Human `gnomAD` `LOEUF` Constraint Stratification | **`GENETIC_CONSTRAINT_STRATIFICATION_WEAK`** | Class 1 median `LOEUF = 0.607` (constrained) vs. Class 2 **`0.892`** (MW $p = 1.50e-02$); **`19`** LOF-tolerant systemic-safe Class 2 immune genes |
| **G3** | Directional `Zero-Onc` Repurposing & Wrong-Direction Guard | **`PASS`** | Surfaced **`29`** distinct `Zero-Onc` correct-direction Phase >= 2/Approved drugs for zero-trial `JAK1`-escape axes; mechanically blocked **`56`** wrong-direction antagonists on trophic receptors |
| **G4** | ClinicalTrials.gov v2 Posted Human Safety Audit | **`PASS`** | Extracted posted human AE tables (`N_active >= 100`) for **`6/10`** top `Zero-Onc` escape leads alongside locked wrong-direction controls (`imatinib`, `bosentan`) |
| **G5** | Unified 5-Tier Delivery & Preclinical Decision Matrix | **`PASS`** | **`5`** actionable `JAK1`-escape repurposing circuits with CT.gov safety + **`3`** Mendelian-anchored Tier-3 trophic-stabilization circuits (`NO_ANTAGONIST`) |

![Four-panel human genetics, gnomAD constraint, directional Zero-Onc repurposing, and ClinicalTrials.gov safety audit](../figures/methods/fig15_human_genetics_druggability_safety.svg)

*Figure 15. Pre-registered human genetics, `gnomAD` `LOEUF` constraint, directional `Zero-Onc` repurposing, and ClinicalTrials.gov v2 posted human safety audit (Seal #31, `Apache-2.0`) across all 78 vitiligo niche and convergence targets.*

---

## Arm 3 & 4 — Top Discovered `Zero-Onc` Escape-Axis Repurposing Leads & Posted ClinicalTrials.gov v2 Human Safety

| Drug | Target | Stage | Target `LOEUF` | Melanocyte Off-Target | Boxed Warning | CT.gov Trials | Active `N` | SAE % | Hepatic AE | Serious Inf. | Pigment / Vitiligo AE |
|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| `IGURATIMOD` | `MIF` | `APPROVAL` | `2.16` | `None` | `No` | `0` | `0` | `—` | `0` | `0` | **`0`** |
| `EMAPALUMAB` | `IFNG` | `APPROVAL` | `1.00` | `None` | `No` | `8` | `202` | `70.8%` | `27` | `110` | **`0`** |
| `MAVORIXAFOR` | `CXCR4` | `APPROVAL` | `0.53` | `None` | `No` | `0` | `0` | `—` | `0` | `0` | **`0`** |
| `MOTIXAFORTIDE` | `CXCR4` | `APPROVAL` | `0.53` | `None` | `No` | `0` | `0` | `—` | `0` | `0` | **`0`** |
| `AXATILIMAB` | `CSF1R` | `APPROVAL` | `0.47` | `None` | `No` | `2` | `279` | `43.0%` | `173` | `89` | **`0`** |
| `MARAVIROC` | `CCR5` | `APPROVAL` | `—` | `None` | `YES` | `18` | `2,732` | `18.3%` | `288` | `158` | **`0`** |
| `BASILIXIMAB` | `IL2RG` | `APPROVAL` | `—` | `None` | `YES` | `17` | `2,346` | `52.6%` | `145` | `408` | **`0`** |
| `BALIXAFORTIDE` | `CXCR4` | `PHASE_3` | `0.53` | `None` | `No` | `1` | `218` | `28.4%` | `24` | `20` | **`0`** |
| `LINIFANIB` | `CSF1R` | `PHASE_3` | `0.47` | `None` | `No` | `1` | `30` | `53.3%` | `25` | `3` | **`0`** |
| `LERONLIMAB` | `CCR5` | `PHASE_3` | `—` | `None` | `No` | `6` | `543` | `28.2%` | `3` | `3` | **`0`** |
| `PAZOPANIB` *(KIT-COLLISION)* | `CSF1R` | `APPROVAL` | `0.47` | **`KIT`** (BLOCK) | `YES` | `23` | `1,525` | `31.1%` | `366` | `92` | **`76`** |
| `SUNITINIB` *(KIT-COLLISION)* | `CSF1R` | `APPROVAL` | `0.47` | **`KIT`** (BLOCK) | `YES` | `15` | `1,009` | `44.8%` | `164` | `108` | **`3`** |
| `PEXIDARTINIB` *(KIT-COLLISION)* | `CSF1R` | `APPROVAL` | `0.47` | **`KIT`** (BLOCK) | `YES` | `8` | `480` | `15.4%` | `272` | `1` | **`14`** |
| `VATALANIB` *(KIT-COLLISION)* | `CSF1R` | `PHASE_3` | `0.47` | **`KIT`** (BLOCK) | `No` | `3` | `211` | `38.4%` | `106` | `17` | **`1`** |
| `IMATINIB` *(WRONG-DIR CTRL)* | `KIT` | `BLOCKED` | — | **`KIT`** | — | `12` | `569` | `37.6%` | `50` | `51` | **`0`** |
| `BOSENTAN` *(WRONG-DIR CTRL)* | `EDNRB` | `BLOCKED` | — | **`EDNRB`** | — | `17` | `1,436` | `35.8%` | `139` | `152` | **`0`** |

---

## Arm 5 — Unified 5-Tier Translational Delivery & Preclinical Decision Matrix (`18` White-Space Circuits)

| Circuit / Target | Category | Direction | Min `LOEUF` | Mendelian Pigment | Autoimmune GWAS | `Zero-Onc` Drugs | Blocked Wrong-Dir | Tier & Delivery Guidance |
|---|---|---|---:|---|---|---:|---:|---|
| `CXCL9->CXCR3` | `JAK1_ESCAPE` | `ANTAGONIZE` | `1.23` | `no` | `no` | `0` | `0` | **`TIER_4_NOVEL_DISCOVERY_NO_CLINICAL_DRUG`** — De novo probe / biologic discovery (0 Zero-Onc Phase >= 2 drugs) |
| `CCL5->CCR5` | `JAK1_ESCAPE` | `ANTAGONIZE` | `1.16` | `no` | `YES` | `10` (MARAVIROC (APPROVAL, CCR5), LERONLIMAB (PHASE_3, CCR5)) | `0` | **`TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`** — Topical / skin-localized repurposing required (genetic constraint or organ liability) |
| `CXCL12->CXCR4` | `JAK1_ESCAPE` | `ANTAGONIZE` | `0.53` | `no` | `no` | `5` (MAVORIXAFOR (APPROVAL, CXCR4), MOTIXAFORTIDE (APPROVAL, CXCR4)) | `0` | **`TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`** — Topical / skin-localized repurposing required (genetic constraint or organ liability) |
| `MIF->CD74` | `JAK1_ESCAPE` | `ANTAGONIZE` | `0.78` | `no` | `no` | `1` (IGURATIMOD (APPROVAL, MIF)) | `0` | **`TIER_1_SYSTEMIC_OR_TOPICAL_REPURPOSABLE_ESCAPE`** — Systemic or topical repurposing viable (LOF-tolerant target) |
| `CSF1->CSF1R` | `JAK1_ESCAPE` | `ANTAGONIZE` | `0.32` | `no` | `no` | `10` (AXATILIMAB (APPROVAL, CSF1R), LINIFANIB (PHASE_3, CSF1R)) | `0` | **`TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`** — Topical / skin-localized repurposing required (genetic constraint or organ liability) |
| `IFNG->IFNGR1` | `JAK1_ESCAPE` | `ANTAGONIZE` | `0.92` | `no` | `YES` | `2` (EMAPALUMAB (APPROVAL, IFNG), FONTOLIZUMAB (PHASE_2, IFNG)) | `0` | **`TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`** — Topical / skin-localized repurposing required (genetic constraint or organ liability) |
| `KITLG->KIT` | `TROPHIC_DEFICIT` | `PROTECT_OR_AGONIZE` | `0.23` | `YES` | `YES` | `0` | `35` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `EDN1->EDNRB` | `TROPHIC_DEFICIT` | `PROTECT_OR_AGONIZE` | `0.57` | `YES` | `YES` | `0` | `7` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `EDN3->EDNRB` | `TROPHIC_DEFICIT` | `PROTECT_OR_AGONIZE` | `0.57` | `YES` | `YES` | `0` | `7` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `WNT5A->FZD1` | `TROPHIC_DEFICIT` | `PROTECT_OR_AGONIZE` | `0.37` | `no` | `no` | `0` | `0` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `CDH1->CDH1` | `TROPHIC_DEFICIT` | `PROTECT_OR_AGONIZE` | `0.55` | `no` | `no` | `0` | `0` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `IL15RA (Matrix)` | `MATRIX_ZERO_KG` | `ANTAGONIZE` | `1.49` | `no` | `no` | `0` | `0` | **`TIER_4_NOVEL_DISCOVERY_NO_CLINICAL_DRUG`** — De novo probe / biologic discovery (0 Zero-Onc Phase >= 2 drugs) |
| `IL7R (Matrix)` | `MATRIX_ZERO_KG` | `ANTAGONIZE` | `1.06` | `no` | `YES` | `0` | `0` | **`TIER_4_NOVEL_DISCOVERY_NO_CLINICAL_DRUG`** — De novo probe / biologic discovery (0 Zero-Onc Phase >= 2 drugs) |
| `IL2RG (Matrix)` | `MATRIX_ZERO_KG` | `ANTAGONIZE` | `—` | `no` | `no` | `1` (BASILIXIMAB (APPROVAL, IL2RG)) | `0` | **`TIER_2_TOPICAL_OR_LOCAL_RESTRICTED_ESCAPE`** — Topical / skin-localized repurposing required (genetic constraint or organ liability) |
| `IL21R (Matrix)` | `MATRIX_ZERO_KG` | `ANTAGONIZE` | `0.53` | `no` | `YES` | `0` | `0` | **`TIER_4_NOVEL_DISCOVERY_NO_CLINICAL_DRUG`** — De novo probe / biologic discovery (0 Zero-Onc Phase >= 2 drugs) |
| `IL1RN (Matrix)` | `MATRIX_ZERO_KG` | `PROTECT_OR_AGONIZE` | `1.24` | `no` | `YES` | `0` | `0` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `ITGA6 (Matrix)` | `MATRIX_ZERO_KG` | `PROTECT_OR_AGONIZE` | `0.58` | `no` | `no` | `0` | `0` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |
| `LAMC2 (Matrix)` | `MATRIX_ZERO_KG` | `PROTECT_OR_AGONIZE` | `0.82` | `no` | `no` | `0` | `0` | **`TIER_3_TROPHIC_STABILIZATION_NO_ANTAGONIST`** — Upstream IFN-gamma shielding or melanocyte agonist/stabilizer (ANTAGONISTS BLOCKED) |

---

## Governance & Translational Caveats

- All repurposing leads above remain **preclinical computational hypotheses** (`< perturbation_in_vitro` in human vitiligo skin), requiring ex-vivo human skin explant and primary melanocyte validation before clinical consideration.
- Wrong-direction antagonists on melanocyte trophic deficit receptors (`KIT`, `EDNRB`, `MET`, `FZD1`, `CDH1`) are strictly blocked (`WRONG_DIRECTION_DEPIGMENTATION_RISK`) because human germline loss-of-function of these exact genes causes congenital hypopigmentation (piebaldism, Waardenburg syndrome) and clinical `KIT` inhibition (`imatinib`) carries documented depigmentation risk.
