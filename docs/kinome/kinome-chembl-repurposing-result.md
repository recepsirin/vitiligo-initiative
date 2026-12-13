# AlphaFold Kinome x ChEMBL 37 Clinical Repurposing & Selectivity Audit (Seal #25)

> **Pre-registration:** `PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1` (SHA-256 `f553fe5c9436`, sealed `2026-12-13T00:04:33Z`, verified `True`)  
> **Upstream Sources:** `ChEMBL_37` (`2026-05-01`), Open Targets `26.09`, and `2257` local vitiligo clinical trials (`data/vitiligo.db`).  
> **License & Causal Rung:** CC BY-NC 4.0 (upstream AlphaFold Kinome) / CC BY-SA 3.0 (ChEMBL 37); excluded from the Apache-2.0 / CC BY 4.0 Knowledge Graph and Zenodo releases. All candidates sit strictly **below `perturbation_in_vitro`** (`in_silico_repurposing_hypothesis`).

## Headline Verdicts

| Arm / Gate | Mechanical Verdict | Key Metric |
|---|---|---|
| **Arm 1 — Clinical Coverage (`R1`)** | **`KINOME_CLINICAL_REPURPOSING_GAP_CONFIRMED`** | **`46/50`** (`92.0%`, **`11.5x`** vs `4/50` local KG) have Phase >= 2 inhibitors (`9/9` immune-selective); `132` distinct inhibitors (`0` pure activators separated) |
| **Arm 2 — Safety, Topical & Novelty (`R2`)** | **`NON_ONCOLOGY_TOPICAL_CANDIDATES_IDENTIFIED`** | `86` non-oncology viable (`43` oncology-only excluded, `3` withdrawn); **`41`** novel-for-vitiligo topically approved/feasible (`3` already topical) |
| **Arm 3 — 50-Kinase Selectivity (`R3`)** | **`CLEAN_AXIS_SELECTIVE_PORTFOLIO_FOUND`** | **`13`** `CLEAN_AXIS_SELECTIVE_IMMUNE` (`8` strict 0%-oncology) & **`18`** `CLEAN_AXIS_SELECTIVE_REGENERATIVE` (`7` strict 0%-oncology) novel topical candidates; **`14.7%`** (`5/34`) of peak-immune viable drugs reclassified to cross-axis conflict by 50-kinase polypharmacology |
| **Arm 4 — Probes & Safety (`R4`)** | **Assay Cascade Paired** | `24/50` kinases paired with validated Open Targets high-quality chemical probes; `31/50` carry target-level Open Targets safety liabilities |

---

## 1. Clean Axis-Selective Immune/Barrier Repurposing Candidates (`CLEAN_AXIS_SELECTIVE_IMMUNE`, Non-Oncology, Topical, Novel for Vitiligo)

| Drug | Phase | Peak Kinase (pChEMBL) | Vitiligo Substrates | Topical Class (MW / LogP / PSA) | Non-Oncology Indications | Flags |
|---|---|---|---|---|---|---|
| **ARRY-797** (`CHEMBL1088750`) | Phase 3 | `MAPK14` (`MAPK14` 8.35) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (416.5 / 4.05 / 59.4) | dilated cardiomyopathy, ankylosing spondylitis, osteoarthritis, knee | Curated-MoA, Zero-Onc |
| **LOSMAPIMOD** (`CHEMBL1088752`) | Phase 3 | `MAPK14` (`MAPK14` 8.07) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (383.5 / 3.86 / 71.1) | acute coronary syndrome, neuropathic pain, focal segmental glomerulosclerosis | Curated-MoA, Zero-Onc |
| **PH-797804** (`CHEMBL1088751`) | Phase 2 | `MAPK14` (`MAPK14` 8.41) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (477.3 / 4.43 / 60.3) | rheumatoid arthritis, chronic obstructive pulmonary disease, postherpetic neuralgia | Curated-MoA, Zero-Onc |
| **VX-702** (`CHEMBL1090090`) | Phase 2 | `MAPK14` (`MAPK14` 8.29) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (404.3 / 3.62 / 102.3) | rheumatoid arthritis | Curated-MoA, Zero-Onc |
| **BMS-582949** (`CHEMBL1230065`) | Phase 2 | `MAPK14` (`MAPK14` 7.89) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (406.5 / 3.12 / 100.4) | psoriasis, vascular disease, rheumatoid arthritis | Curated-MoA, Zero-Onc |
| **ACUMAPIMOD** (`CHEMBL5314397`) | Phase 2 | `MAPK14` (`MAPK14` MoA) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (385.4 / 2.76 / 113.8) | chronic obstructive pulmonary disease | Curated-MoA, Zero-Onc |
| **DILMAPIMOD** (`CHEMBL2103838`) | Phase 2 | `MAPK14` (`MAPK14` MoA) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (456.4 / 2.94 / 100.3) | chronic obstructive pulmonary disease, acute lung injury, rheumatoid arthritis | Curated-MoA, Zero-Onc |
| **MW-150** (`CHEMBL4129018`) | Phase 2 | `MAPK14` (`MAPK14` 6.64) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (381.5 / 4.11 / 45.1) | Alzheimer disease | Biochem-pChEMBL, Zero-Onc |
| **LENVATINIB** (`CHEMBL1289601`) | Approved (Ph4) | `MAPK14` (`MAPK14` 6.66) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (426.9 / 4.07 / 115.6) | leptomeningeal metastasis | Biochem-pChEMBL, Mixed-Onc-Caution |
| **RAVOXERTINIB** (`CHEMBL3544964`) | Phase 2 | `MAPK1`, `MAPK3` (`MAPK1` 8.48) | `STAT1`, `STAT3` | `TOPICAL_PHYSCHEM_FEASIBLE` (440.9 / 3.16 / 97.9) | — | Curated-MoA, Ind-Unannotated |
| **PAMAPIMOD** (`CHEMBL1090089`) | Phase 2 | `MAPK14` (`MAPK14` 8.37) | `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (406.4 / 1.94 / 109.5) | — | Curated-MoA, Ind-Unannotated |
| **MIRDAMETINIB** (`CHEMBL507361`) | Phase 2 | `MAPK1` (`MAPK1` 7.60) | `STAT1`, `STAT3` | `TOPICAL_PHYSCHEM_FEASIBLE` (482.2 / 2.47 / 90.8) | neurofibromatosis type 1 | Biochem-pChEMBL, Mixed-Onc-Caution |
| **IODOQUINOL** (`CHEMBL86754`) | Phase 2 | `MAPK1` (`MAPK1` 6.53) | `STAT1`, `STAT3` | `TOPICAL_PHYSCHEM_FEASIBLE` (396.9 / 3.15 / 33.1) | — | Biochem-pChEMBL, Ind-Unannotated |

---

## 2. Clean Axis-Selective Regenerative/McSC Repurposing Candidates (`CLEAN_AXIS_SELECTIVE_REGENERATIVE`, Non-Oncology, Topical, Novel for Vitiligo)

| Drug | Phase | Co-Engaged Kinase(s) (Peak pChEMBL) | Regenerative Substrates | Topical Class (MW / LogP / PSA) | Non-Oncology Indications | Flags |
|---|---|---|---|---|---|---|
| **NETARSUDIL** (`CHEMBL4594250`) | Approved (Ph4) | `ROCK1`, `ROCK2` (`ROCK2` 8.10) | `CTNNB1` | `TOPICAL_APPROVED_OR_FORMULATED` (453.5 / 4.89 / 94.3) | Fuchs endothelial corneal dystrophy, corneal edema, Fuchs' endothelial dystrophy | Biochem-pChEMBL, Zero-Onc |
| **RIPASUDIL** (`CHEMBL3426621`) | Phase 3 | `ROCK1`, `ROCK2` (`ROCK2` 7.72) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (323.4 / 1.75 / 62.3) | Fuchs endothelial corneal dystrophy, corneal edema, glaucoma | Curated-MoA, Zero-Onc |
| **FASUDIL** (`CHEMBL38380`) | Phase 3 | `ROCK1`, `ROCK2` (`ROCK2` 6.80) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (291.4 / 1.22 / 62.3) | cardiovascular disease, retinal vein occlusion, retinopathy of prematurity | Curated-MoA, Zero-Onc |
| **VEROSUDIL** (`CHEMBL3545065`) | Phase 2 | `ROCK1`, `ROCK2` (`ROCK2` 8.70) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (327.4 / 2.83 / 65.2) | ocular hypertension, glaucoma | Curated-MoA, Zero-Onc |
| **TIDEGLUSIB** (`CHEMBL3545157`) | Phase 2 | `GSK3B` (`GSK3B` 7.22) | `CTNNB1`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (334.4 / 3.26 / 44.0) | autism spectrum disorder, Alzheimer disease, amyotrophic lateral sclerosis | Curated-MoA, Zero-Onc |
| **INDIRUBIN** (`CHEMBL1276127`) | Phase 2 | `GSK3B` (`GSK3B` 8.35) | `CTNNB1`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (262.3 / 2.66 / 58.2) | psoriasis, psoriasis vulgaris | Biochem-pChEMBL, Zero-Onc |
| **TANZISERTIB** (`CHEMBL1950289`) | Phase 2 | `GAK` (`GAK` 6.81) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (448.4 / 3.66 / 97.1) | idiopathic pulmonary fibrosis | Biochem-pChEMBL, Zero-Onc |
| **DASATINIB ANHYDROUS** (`CHEMBL1421`) | Approved (Ph4) | `GAK` (`GAK` 8.59) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (488.0 / 3.31 / 106.5) | chronic kidney disease, systemic mastocytosis, brain disease | Biochem-pChEMBL, Mixed-Onc-Caution |
| **ERLOTINIB** (`CHEMBL553`) | Approved (Ph4) | `GAK` (`GAK` 8.51) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (393.4 / 3.41 / 74.7) | psoriasis, ependymoma, Thymoma | Biochem-pChEMBL, Mixed-Onc-Caution |
| **EPALRESTAT** (`CHEMBL56337`) | Approved (Ph4) | `GSK3B` (`GSK3B` 7.68) | `CTNNB1`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (319.4 / 2.92 / 57.6) | Charcot-Marie-Tooth disease | Biochem-pChEMBL, Mixed-Onc-Caution |
| **AFATINIB** (`CHEMBL1173655`) | Approved (Ph4) | `GAK` (`GAK` 7.10) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (485.9 / 4.39 / 88.6) | chordoma | Biochem-pChEMBL, Mixed-Onc-Caution |
| **VANDETANIB** (`CHEMBL24828`) | Approved (Ph4) | `GAK` (`GAK` 7.07) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (475.4 / 4.43 / 62.7) | oligoastrocytoma, anaplastic astrocytoma, metastasis | Biochem-pChEMBL, Mixed-Onc-Caution, BBW |
| **PAZOPANIB** (`CHEMBL477772`) | Approved (Ph4) | `GAK` (`GAK` 6.70) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (437.5 / 3.14 / 119.0) | macular degeneration, hereditary hemorrhagic telangiectasia, lymphedema | Biochem-pChEMBL, Mixed-Onc-Caution, BBW |
| **CANERTINIB** (`CHEMBL31965`) | Phase 3 | `GAK` (`GAK` 7.00) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (485.9 / 4.39 / 88.6) | — | Biochem-pChEMBL, Ind-Unannotated |
| **CC-115** (`CHEMBL3586573`) | Phase 2 | `PRKDC` (`PRKDC` 7.86) | `CTNNB1`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (336.4 / 1.41 / 112.6) | — | Curated-MoA, Ind-Unannotated |
| **ELRAGLUSIB** (`CHEMBL483465`) | Phase 2 | `GSK3B` (`GSK3B` MoA) | `CTNNB1`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (404.4 / 3.36 / 82.7) | metastasis, myelofibrosis | Curated-MoA, Mixed-Onc-Caution |
| **MILCICLIB** (`CHEMBL564829`) | Phase 2 | `GAK` (`GAK` 8.52) | `CTNNB1` | `TOPICAL_PHYSCHEM_FEASIBLE` (460.6 / 2.57 / 91.2) | Thymoma | Biochem-pChEMBL, Mixed-Onc-Caution |
| **SELICICLIB** (`CHEMBL14762`) | Phase 2 | `CSNK1D`, `CSNK1E` (`CSNK1E` 6.65) | `CTNNB1`, `MITF`, `SOX10`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (354.5 / 3.2 / 87.9) | pituitary-dependent Cushing's disease, cystic fibrosis | Biochem-pChEMBL, Mixed-Onc-Caution |

---

## 3. Polypharmacology Dual-Axis Conflict & White-Space Bridge Spotlight (Non-Oncology, Topical, Novel)

These non-oncology clinical inhibitors engage vitiligo targets (including zero-KG white-space bridges `PRKCA` -> `IL2RG`/`ITGA6`, `PRKCB` -> `IL2RG`, `PRKAA1` -> `IL7R`) but carry **dual-axis conflict liabilities** (`CTNNB1`/`SOX9`/`SOX10` cross-engagement) requiring functional wet-lab sign/toxicity testing before clinical consideration:

| Drug | Phase | Co-Engaged Kinases (Peak pChEMBL) | Immune vs. Regen Substrates | Topical Class | Non-Oncology Indications | Flags |
|---|---|---|---|---|---|---|
| **RUBOXISTAURIN** (`CHEMBL91829`) | Phase 3 | `PRKCA`, `PRKCB`, `PRKCD` (`PRKCB` 8.23) | `CTNNB1`, `IL2RG`, `ITGA6`, `JAK1`, `TYK2` | `TOPICAL_PHYSCHEM_FEASIBLE` (468.6 / 3.51 / 68.5) | diabetic retinopathy, diabetes mellitus, diabetic neuropathy | Curated-MoA, Zero-Onc, WS:PRKCA/PRKCB |
| **SOTRASTAURIN** (`CHEMBL565612`) | Phase 2 | `PRKCA`, `PRKCB`, `PRKCD`, `PRKCI` (`PRKCD` 8.89) | `CTNNB1`, `IL2RG`, `ITGA6`, `JAK1`, `NLRP3`, `PDE4B`, `TYK2` | `TOPICAL_PHYSCHEM_FEASIBLE` (438.5 / 2.43 / 94.2) | ulcerative colitis, posterior uveitis, psoriasis | Curated-MoA, Zero-Onc, WS:PRKCA/PRKCB |
| **SAR-407899 FREE BASE** (`CHEMBL1667969`) | Phase 2 | `PRKACA`, `PRKCD`, `PRKG1`, `ROCK1` (`PRKG1` 8.40) | `CTNNB1`, `NLRP3` | `TOPICAL_PHYSCHEM_FEASIBLE` (244.3 / 1.66 / 54.1) | erectile dysfunction, coronary artery disease | Curated-MoA, Zero-Onc |
| **DECERNOTINIB** (`CHEMBL3039513`) | Phase 2 | `PRKCA`, `PRKCD` (`PRKCD` 7.17) | `CTNNB1`, `IL2RG`, `ITGA6`, `JAK1`, `TYK2` | `TOPICAL_PHYSCHEM_FEASIBLE` (392.4 / 3.28 / 95.6) | rheumatoid arthritis | Biochem-pChEMBL, Zero-Onc, WS:PRKCA |
| **SUNITINIB** (`CHEMBL535`) | Approved (Ph4) | `CSNK1A1`, `CSNK1D`, `CSNK1E`, `CSNK2A1` (`CSNK1E` 7.89) | `CTNNB1`, `IL1B`, `IL7R`, `KIT`, `LGR5`, `MITF`, `SOX10`, `SOX9`, `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (398.5 / 3.33 / 77.2) | Thymoma, Ascites, adrenal gland pheochromocytoma | Biochem-pChEMBL, Mixed-Onc-Caution, BBW, WS:PRKAA1 |
| **MOMELOTINIB** (`CHEMBL1078178`) | Approved (Ph4) | `IKBKE`, `ROCK2` (`IKBKE` 6.70) | `CTNNB1`, `IL1B`, `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (414.5 / 2.98 / 103.2) | essential thrombocythemia, primary myelofibrosis, myelofibrosis | Biochem-pChEMBL, Mixed-Onc-Caution |
| **LESTAURTINIB** (`CHEMBL603469`) | Phase 3 | `CHUK`, `GAK`, `IKBKB`, `IKBKE` (`PDPK1` 8.47) | `CTNNB1`, `IL1B`, `IL7R`, `KIT`, `NLRP3`, `SOX10`, `STAT1`, `STAT3` | `TOPICAL_PHYSCHEM_FEASIBLE` (439.5 / 3.47 / 88.7) | psoriasis, essential thrombocythemia | Biochem-pChEMBL, Mixed-Onc-Caution, WS:PRKAA1 |
| **DOVITINIB** (`CHEMBL522892`) | Phase 3 | `RPS6KA2`, `TBK1`, `ULK1` (`ULK1` 7.26) | `CTNNB1`, `IL1B`, `SOX9`, `STAT1` | `TOPICAL_PHYSCHEM_FEASIBLE` (392.4 / 2.54 / 94.0) | von Hippel-Lindau disease, adrenal gland pheochromocytoma | Biochem-pChEMBL, Mixed-Onc-Caution |
| **AFURESERTIB** (`CHEMBL2219422`) | Phase 3 | `PRKACA`, `PRKACB` (`PRKACA` 6.88) | `CTNNB1`, `NLRP3`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (427.3 / 3.89 / 72.9) | Langerhans Cell Histiocytosis | Biochem-pChEMBL, Mixed-Onc-Caution |
| **CC-401** (`CHEMBL1614713`) | Phase 2 | `CSNK1D`, `CSNK1E`, `PRKD2` (`PRKD2` 7.25) | `CTNNB1`, `MITF`, `NLRP3`, `SOX10`, `SOX9` | `TOPICAL_PHYSCHEM_FEASIBLE` (388.5 / 3.88 / 82.7) | — | Biochem-pChEMBL, Ind-Unannotated |

---

## 4. Arm 4: Priority Kinase Preclinical Assay-Cascade & Chemical-Probe Matrix

All `9` `AXIS_SELECTIVE_IMMUNE_BARRIER` kinases, `3` zero-KG white-space bridge kinases (`PRKCA`, `PRKCB`, `PRKAA1`), and key melanocyte regenerative hubs (`CSNK1A1/D/E`, `GSK3B`, `ROCK1/2`, `GRK2`):

| Kinase | Seal #24 Triage | Vitiligo Substrates | Non-Oncology Clinical Inhibitors (Top 3) | High-Quality Chemical Probes (Open Targets) | Open Targets Safety Liabilities |
|---|---|---|---|---|---|
| **`IKBKB`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `IL1B`, `STAT1`, `STAT3` | **BARDOXOLONE METHYL** (Phase 3), **DEXAMETHASONE** (Approved (Ph4), pChEMBL 9.3), **LESTAURTINIB** (Phase 3, pChEMBL 7.9) | `BI 605906` | skin rash |
| **`IKBKE`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `IL1B`, `STAT1` | **MOMELOTINIB** (Approved (Ph4), pChEMBL 6.7), **LESTAURTINIB** (Phase 3, pChEMBL 8.0), **R-406** (Phase 2, pChEMBL 7.3) | `BAY-985` | cardiac arrhythmia, diarrhea, skin rash |
| **`MAPK1`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT1`, `STAT3` | **TAK-715** (Phase 2, pChEMBL 8.2), **RAVOXERTINIB** (Phase 2, pChEMBL 8.5), **MIRDAMETINIB** (Phase 2, pChEMBL 7.6) | `SCH772984` | heart disease, regulation of catalytic activity |
| **`MAPK14`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT1` | **ARRY-797** (Phase 3, pChEMBL 8.3), **LOSMAPIMOD** (Phase 3, pChEMBL 8.1), **PH-797804** (Phase 2, pChEMBL 8.4) | `DORAMAPIMOD`, `FS-694`, `PAMAPIMOD` | None listed in OT |
| **`MAPK3`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT1`, `STAT3` | **RAVOXERTINIB** (Phase 2, pChEMBL 8.2), **SORAFENIB** (Approved (Ph4), pChEMBL 7.7) | `ERKi` | heart disease, regulation of catalytic activity |
| **`NEK7`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `PDE4B` | **OFIRNOFLAST** (Phase 2, pChEMBL 6.7), **R-406** (Phase 2, pChEMBL 8.0) | `NK7-902` | None listed in OT |
| **`PDPK1`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `STAT3` | **LESTAURTINIB** (Phase 3, pChEMBL 8.5) | `GSK2334470` | heart disease |
| **`PRKD1`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `NLRP3` | **SOTRASTAURIN** (Phase 2), **LESTAURTINIB** (Phase 3, pChEMBL 7.8) | None in OT | None listed in OT |
| **`PRKD2`** | `AXIS_SELECTIVE_IMMUNE_BARRIER` | `NLRP3` | **LESTAURTINIB** (Phase 3, pChEMBL 8.1), **CC-401** (Phase 2, pChEMBL 7.2), **DABRAFENIB** (Approved (Ph4), pChEMBL 7.5) | None in OT | cardiac arrhythmia |
| **`PRKAA1`** | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL7R`, `STAT1`, `SOX10` | **ACADESINE** (Phase 3), **SUNITINIB** (Approved (Ph4), pChEMBL 7.7), **LESTAURTINIB** (Phase 3, pChEMBL 7.6) | None in OT | heart disease, regulation of catalytic activity |
| **`PRKCA`** | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL2RG`, `ITGA6`, `JAK1`, `TYK2`, `CTNNB1` | **RUBOXISTAURIN** (Phase 3, pChEMBL 7.6), **SOTRASTAURIN** (Phase 2, pChEMBL 8.7), **DECERNOTINIB** (Phase 2, pChEMBL 6.9) | None in OT | heart disease |
| **`PRKCB`** | `DUAL_AXIS_CONFLICT_LIABILITY` | `IL2RG`, `JAK1`, `CTNNB1` | **RUBOXISTAURIN** (Phase 3, pChEMBL 8.2), **SOTRASTAURIN** (Phase 2, pChEMBL 8.7), **MIDOSTAURIN** (Approved (Ph4)) | None in OT | hyperglycemia |
| **`CSNK1A1`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1`, `MITF`, `SOX10`, `SOX9` | **PYRVINIUM** (Approved (Ph4), pChEMBL 9.0), **SUNITINIB** (Approved (Ph4), pChEMBL 7.0) | None in OT | regulation of catalytic activity |
| **`CSNK1D`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1`, `MITF`, `SOX10`, `SOX9` | **SELICICLIB** (Phase 2, pChEMBL 6.6), **SUNITINIB** (Approved (Ph4), pChEMBL 7.8), **CC-401** (Phase 2, pChEMBL 6.5) | `JNJ-6204`, `MU1742` | regulation of catalytic activity |
| **`CSNK1E`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1`, `MITF`, `SOX10` | **SELICICLIB** (Phase 2, pChEMBL 6.7), **SUNITINIB** (Approved (Ph4), pChEMBL 7.9), **CC-401** (Phase 2, pChEMBL 6.5) | `PF-4800567` | heroin dependence |
| **`GRK2`** | `AXIS_SELECTIVE_REGENERATIVE` | `EDNRB`, `LGR5`, `MITF`, `S1PR1` | None (clinical white space) | `CCG258747` | heart disease |
| **`GSK3B`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1`, `SOX9` | **TIDEGLUSIB** (Phase 2, pChEMBL 7.2), **INDIRUBIN** (Phase 2, pChEMBL 8.3), **LITHIUM CITRATE ANHYDROUS** (Approved (Ph4)) | `AZ2858`, `LY-2090314`, `PF-367` | Carcinogenicity, Mitochondrial toxicity, abnormal bone development |
| **`ROCK1`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1` | **NETARSUDIL** (Approved (Ph4), pChEMBL 7.7), **RIPASUDIL** (Phase 3, pChEMBL 7.3), **FASUDIL** (Phase 3, pChEMBL 6.6) | `BAY-549` | Anxiety, GI inflammation, anxiety |
| **`ROCK2`** | `AXIS_SELECTIVE_REGENERATIVE` | `CTNNB1` | **NETARSUDIL** (Approved (Ph4), pChEMBL 8.1), **RIPASUDIL** (Phase 3, pChEMBL 7.7), **FASUDIL** (Phase 3, pChEMBL 6.8) | None in OT | Anxiety, GI disorder, Memory impairment |

---

## 5. Governance, Limitations & Next Wet-Lab Gates

- **Oncology exclusion transparency:** `43` Phase >= 2 oncology-only kinase inhibitors and `3` withdrawn drugs were mechanically excluded from vitiligo repurposing recommendations, and `0` pure kinase activators (e.g., AMPK activators) were separated from inhibitors.
- **Phosphosite & assay-direction uncertainty:** AlphaFold Kinome identifies structural kinase-substrate pairing (`< perturbation_in_vitro`), not phosphosite sign; likewise, ChEMBL/Open Targets rows can occasionally include pathway or allosteric modulators (for example, `PYRVINIUM` is a literature-established allosteric *activator* of `CSNK1A1`, `ACADESINE` [AICAR] is a canonical `PRKAA1`/AMPK *activator* via Open Targets clinical mapping, and `DEXAMETHASONE` modulates NF-kappaB via glucocorticoid receptor signaling rather than direct ATP-competitive `IKBKB` blockade). Furthermore, candidates flagged `Mixed-Onc-Caution` (e.g., `L01` antineoplastics with isolated non-oncology Phase 2 trials such as `DASATINIB`, `MIRDAMETINIB`, `ELRAGLUSIB`, `DOVITINIB`) or `Ind-Unannotated` (`0` ChEMBL indication rows) require manual oncology clearance; prioritize **`Zero-Onc`** candidates (`0%` oncology indications, non-`L01` ATC, >= 1 non-oncology Phase >= 2 indication) for vitiligo translation.
- **Preclinical assay gate (`VAL-DOSSIER-2026-V1`):** Every shortlisted non-oncology inhibitor and chemical probe must first pass IFN-gamma-challenged primary human melanocytes (`GSE129921` assay analog: rescuing `MEL_DIFF` while suppressing `PDE4B`/`ITGA6`) and *ex vivo* human skin explants (`GSE234070` assay analog) before any clinical proposal.
- **License boundary:** CC BY-NC 4.0 (upstream AlphaFold Kinome) / CC BY-SA 3.0 (ChEMBL 37); strictly segregated from the Apache-2.0 / CC BY 4.0 Knowledge Graph and Zenodo releases.
