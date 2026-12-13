# Peer-Review Hardening Audit: Selectivity, Homology, Residue Topology & Self-Bias

> **Scope:** Additive post-hoc robustness audit accompanying **Seal #24** (`PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1`) and **Seal #25** (`PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1`). No sealed pre-registrations or primary verdicts were modified.  
> **License & Causal Rung:** CC BY-NC 4.0 (upstream AlphaFold Kinome) / CC BY-SA 3.0 (ChEMBL 37); strictly `< perturbation_in_vitro` and excluded from Apache-2.0 / CC BY 4.0 Knowledge Graph & Zenodo releases.

## Headline Summary

| Hardening Check | Question Addressed | Quantitative Result |
|---|---|---|
| **Check 1 — Full-Proteome ChEMBL 37 Selectivity** | Are our `19` strict `Zero-Onc` topical leads (+ `3` systemic comparators) truly selective across *all* human proteins in ChEMBL 37, not just our 50-kinase vitiligo panel? | **`18/22`** confirmed **`ON_TARGET_SELECTIVE_LEAD`**; `1` broad polypharmacology; **`3`** transparently demoted to **`EXTERNAL_PRIMARY_TARGET_REPURPOSING`** (primary target outside our 50-kinase panel) |
| **Check 2 — Exact Human-Mouse Residue Homology** | Do Seal #24's conserved human-mouse kinase-substrate pairs map to the *exact aligned homologous Ser/Thr residue* (Needleman-Wunsch global alignment)? | Primary (`>=0.50`): **`17/17` (`100.0%`)** exact same residue (**`17/17`** [`100.0%`] within `+/-2` aa). Sensitivity (`>=0.25`): **`94/112` (`83.9%`)** exact residue (**`94/112`** [`83.9%`] within `+/-2` aa) |
| **Check 3 — UniProtKB Residue Topology & Ectokinase Gate** | Are predicted phosphosites topologically accessible to cytosolic kinases (excluding `Extracellular`, `Lumenal`, `Transmembrane`, and `Signal` residues unless paired with a secretory ectokinase)? | Primary (`>=0.50`): **`17/17` (`100.0%`)** accessible (`0` flagged). Sensitivity (`>=0.25`): **`111/112` (`99.1%`)** accessible (`1` topology-inaccessible/flagged across `112` edges) |
| **Check 4 — Kinase Self-Assignment Bias Audit** | Do any of our 38 locked vitiligo substrates trigger AlphaFold Kinome's Ser/Thr kinase self-assignment bias? | **`ZERO_SELF_ASSIGNMENT_LEAKAGE`**: `0/38` locked substrates present in AF-Kinome's Ser/Thr catalog; `0` top-1 and `0` any-rank self-hits across our `5` tyrosine-kinase substrates (`JAK1`, `JAK2`, `JAK3`, `TYK2`, `KIT`) |

---

## 1. Check 1: Full Human Proteome Selectivity Audit (`22` Zero-Onc & Systemic Leads)

| Drug | Seal #25 Class | Panel-50 Peak (pChEMBL) | Whole-Proteome Verdict | External Curated MoA | External Hits <=10x Peak |
|---|---|---|---|---|---|
| **ARRY-797** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (8.35) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **LOSMAPIMOD** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (8.07) | **`ON_TARGET_SELECTIVE_LEAD`** | MAPK11 (INHIBITOR) | `STK24` (8.0), `MAPK11` (7.6), `MAPKAPK2` (7.6) (3) |
| **PH-797804** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (8.41) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **VX-702** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (8.29) | **`EXTERNAL_PRIMARY_TARGET_REPURPOSING`** | — | `MAPKAPK2` (9.5), `ALK` (8.7), `MYLK` (8.5) (3) |
| **BMS-582949** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (7.89) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `MAPK11` (7.2) (1) |
| **ACUMAPIMOD** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (MoA) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **DILMAPIMOD** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (MoA) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **MW-150** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (6.64) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **NETARSUDIL** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `ROCK2` (8.10) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **RIPASUDIL** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `ROCK2` (7.72) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **FASUDIL** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `ROCK2` (6.80) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `PKN3` (7.0), `CLK1` (6.8) (2) |
| **VEROSUDIL** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `ROCK2` (8.70) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **TIDEGLUSIB** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `GSK3B` (7.22) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **INDIRUBIN** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `GSK3B` (8.35) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `CDK2` (8.5) (1) |
| **TANZISERTIB** | `CLEAN_AXIS_SELECTIVE_REGENERATIVE` | `GAK` (6.81) | **`EXTERNAL_PRIMARY_TARGET_REPURPOSING`** | MAPK8 (INHIBITOR), MAPK9 (INHIBITOR), MAPK10 (INHIBITOR) | `MAPK10` (8.2), `MAPK9` (8.2) (2) |
| **RUBOXISTAURIN** | `POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT` | `PRKCB` (8.23) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `PRKCQ` (8.6), `PRKCE` (8.0), `PIM3` (7.9) (3) |
| **SOTRASTAURIN** | `POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT` | `PRKCD` (8.89) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `PRKCQ` (9.0), `PRKD3` (8.7), `PRKCE` (8.2), `PRKCH` (8.2) (4) |
| **SAR-407899 FREE BASE** | `POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT` | `PRKG1` (8.40) | **`ON_TARGET_BROAD_POLYPHARMACOLOGY`** | — | `PKN2` (8.1), `CDC42BPA` (8.0), `AAK1` (7.9), `Uncharacterized protein FLJ45252` (7.9) (7) |
| **DECERNOTINIB** | `POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT` | `PRKCD` (7.17) | **`EXTERNAL_PRIMARY_TARGET_REPURPOSING`** | JAK3 (INHIBITOR) | `JAK3` (8.6), `TYK2` (8.0), `JAK1` (7.8), `JAK2` (7.8) (4) |
| **NEFLAMAPIMOD** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `MAPK14` (7.77) | **`ON_TARGET_SELECTIVE_LEAD`** | — | `MAPK11` (7.0) (1) |
| **OFIRNOFLAST** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `NEK7` (6.65) | **`ON_TARGET_SELECTIVE_LEAD`** | — | None (0) |
| **BARDOXOLONE METHYL** | `CLEAN_AXIS_SELECTIVE_IMMUNE` | `IKBKB` (MoA) | **`ON_TARGET_SELECTIVE_LEAD`** | PPARG (ANTAGONIST), NFE2L2 (INHIBITOR) | None (0) |

### Key Clinical & Class Caveats Highlighted for Reviewers

- **Oral `MAPK14` (p38alpha) class history:** Systemic oral p38alpha inhibitors (`losmapimod`, `BMS-582949`, `VX-702`, `PH-797804`, `ARRY-797`, `acumapimod`, `dilmapimod`) showed tachyphylaxis / modest efficacy or liver-enzyme elevations in systemic RA/COPD monotherapy trials. Their vitiligo rationale is strictly localized topical delivery and/or sub-maximal JAK1 combination targeting JAK1-independent `STAT1 S727`.
- **Kinobeads co-complex pulldown & ChEMBL MoA caveats:** In ChEMBL 37, `VX-702`'s apparent `MAPKAPK2` `pChEMBL 9.52` (`Kd_app = 0.3 nM`, and `losmapimod`'s `MAPKAPK2` `7.6`) comes from cell-lysate **Kinobeads pulldown assays**, where `MAPK14` (p38alpha) physically heterodimerizes with `MAPKAPK2` (MK2) — classic co-complex displacement rather than direct ATP-pocket inhibition of `MAPKAPK2` (while `VX-702`'s Kinobeads `ALK` `2 nM` and `MYLK` `3 nM` still warrant counter-screening vs. direct `MAPK14` `Kd = 3.7 nM`). Similarly, ChEMBL `mechanism.json` lists `BARDOXOLONE METHYL` as `NFE2L2 (INHIBITOR)`, whereas pharmacologically it covalently inhibits `KEAP1` to *activate* `NRF2`/`NFE2L2` alongside `IKBKB` inhibition.
- **External-primary-target demotions:** Any drug flagged `EXTERNAL_PRIMARY_TARGET_REPURPOSING` (for example, `DECERNOTINIB` [primary `JAK3` inhibitor], `TANZISERTIB` [primary `JNK1/2/3` inhibitor], or `INDIRUBIN` [multi-`CDK` / dye liability]) must NOT be marketed as a clean Ser/Thr-selective probe without accounting for its primary non-panel target.

---

## 2. Check 2: Exact Human-Mouse Homologous Residue Alignment

### 2.1 Primary Sealed Conserved Pairs (`score >= 0.50`, `17` Pairs)

| Substrate | Identity | Kinase | Human Site | Mouse Site | Aligned Expected Mouse Pos | Delta (aa) | Homology Verdict |
|---|---:|---|---|---|---:|---:|---|
| `JAK1` | 94.4% | **`PRKCA`** | `228S` | `228S` | 228 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `JAK1` | 94.4% | **`PRKCB`** | `228S` | `228S` | 228 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `JAK1` | 94.4% | **`PRKCI`** | `228S` | `228S` | 228 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `JAK1` | 94.4% | **`PRKCZ`** | `228S` | `228S` | 228 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `STAT1` | 92.3% | **`PLK1`** | `735S` | `735S` | 735 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `EDNRB` | 88.7% | **`GRK1`** | `435S` | `435S` | 435 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `EDNRB` | 88.7% | **`GRK2`** | `435S` | `435S` | 435 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `EDNRB` | 88.7% | **`GRK4`** | `435S` | `435S` | 435 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `EDNRB` | 88.7% | **`GRK5`** | `435S` | `435S` | 435 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `EDNRB` | 88.7% | **`GRK6`** | `435S` | `435S` | 435 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `S1PR1` | 94.2% | **`GRK2`** | `351S` | `351S` | 351 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `S1PR1` | 94.2% | **`GRK3`** | `351S` | `351S` | 351 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `S1PR1` | 94.2% | **`GRK4`** | `351S` | `351S` | 351 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `S1PR1` | 94.2% | **`GRK5`** | `351S` | `351S` | 351 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `S1PR1` | 94.2% | **`GRK6`** | `353S` | `353S` | 353 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `CTNNB1` | 99.9% | **`CSNK1A1`** | `45S` | `45S` | 45 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |
| `CTNNB1` | 99.9% | **`CSNK1D`** | `45S` | `45S` | 45 | 0 | `EXACT_HOMOLOGOUS_RESIDUE` |

### 2.2 Zero-KG White-Space Bridge Pairs (`score >= 0.25`)

| White-Space Target | Identity | Kinase | Human Site | Mouse Site | Aligned Expected Mouse Pos | Delta (aa) | Homology Verdict |
|---|---:|---|---|---|---:|---:|---|
| **`IL7R`** | 64.3% | **`PRKAA1`** | `366S` | `292T` | 366 | 74 | `NON_HOMOLOGOUS_DIFFERENT_SITE` |
| **`IL2RG`** | 70.9% | **`PRKCA`** | `326S` | `352S` | 326 | 26 | `NON_HOMOLOGOUS_DIFFERENT_SITE` |
| **`IL2RG`** | 70.9% | **`PRKCB`** | `326S` | `352S` | 326 | 26 | `NON_HOMOLOGOUS_DIFFERENT_SITE` |
| **`IL2RG`** | 70.9% | **`PRKCG`** | `326S` | `352S` | 326 | 26 | `NON_HOMOLOGOUS_DIFFERENT_SITE` |
| **`ITGA6`** | 89.9% | **`PRKCA`** | `592T` | `1050S` | 553 | 497 | `NON_HOMOLOGOUS_DIFFERENT_SITE` |

---

## 3. Check 3: Automated UniProtKB Residue Topology & Ectokinase Gate

- **UniProtKB accessions audited:** `36` (all human & mouse orthologs across the `112` conserved sensitivity edges).
- **Ectokinase allowlist on extracellular/lumenal residues:** `FAM20B, FAM20C, FJX1, PKDCC, POMK`.
- **Primary (`>= 0.50`):** `17/17` (`100.0%`) accessible (`0` human topology-inaccessible, `0` mouse-only inaccessible).
- **Sensitivity (`>= 0.25`):** `111/112` (`99.1%`) accessible (`1` human topology-inaccessible, `0` mouse-only inaccessible, `0` unannotated).

### Flagged / Topology-Inaccessible Conserved Edges (`score >= 0.25`)

| Substrate | Kinase | Human Site | Human UniProtKB Topology | Mouse Site | Mouse UniProtKB Topology | Homology | Topology Verdict |
|---|---|---|---|---|---|---|---|
| **`ITGA6`** | **`PRKCA`** | `592T` | `Extracellular(24-1050)` | `1050S` | `Cytoplasmic(1038-1091)` | `NON_HOMOLOGOUS_DIFFERENT_SITE` | **`TOPOLOGY_INACCESSIBLE`** |

---

## 4. Check 4: Kinase Self-Assignment Bias Audit

All 5 kinase substrates in our 38-target vitiligo panel (JAK1, JAK2, JAK3, TYK2, KIT) are tyrosine kinases outside AlphaFold Kinome's 372-human / 338-mouse Ser/Thr kinase catalog, yielding 0/5 self-assignment leakage (in contrast to the 64.1% Self-Top-1 bias observed on Ser/Thr kinase substrates in Sun16z/alphafold-kinome-audit). Any future expansion querying Ser/Thr kinases as substrates must explicitly mask self-pairs.

| Kinase Substrate | Kinase Class | Human UniProt | In AF-Kinome Ser/Thr Catalog | Human Sites | Mouse Sites | Self Top-1 | Self Any-Rank |
|---|---|---|---|---:|---:|---:|---:|
| **`JAK1`** | Tyrosine kinase (TK) | `P23458` | `False` | 16 | 5 | 0 | 0 |
| **`JAK2`** | Tyrosine kinase (TK) | `O60674` | `False` | 24 | 7 | 0 | 0 |
| **`JAK3`** | Tyrosine kinase (TK) | `P52333` | `False` | 13 | 9 | 0 | 0 |
| **`TYK2`** | Tyrosine kinase (TK) | `P29597` | `False` | 18 | 4 | 0 | 0 |
| **`KIT`** | Tyrosine kinase (TK) | `P10721` | `False` | 19 | 10 | 0 | 0 |
