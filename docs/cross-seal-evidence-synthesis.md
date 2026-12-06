# Cross-Seal Translational Evidence Synthesis (`v1.2.0`)

> **Deterministic Master Audit.** Generated strictly from committed validation JSON artifacts by [`scripts/review/export_cross_seal_synthesis.py`](../scripts/review/export_cross_seal_synthesis.py) (zero hardcoded statistics, zero LLM calls). Machine-readable companion: [`docs/cross-seal-evidence-synthesis.json`](cross-seal-evidence-synthesis.json).

## 1. Corpus Completion & Cryptographic Seal Integrity

- **Pre-registration SHA-256 seals:** **`23/23` verified** (`all_verified = True`)
- **Omics / proteomics / repertoire / perturbation seals (`#12-#23`):** **`12` seals** covering **`37` unique GEO series** plus **`3` foundational derivation/CellGemma cohorts** (`GSE203262`, `GSE169238`, `GSE272551`) = **`40` audited viable cohorts (`100%` completion)**
- **Explicitly categorized excluded / wrapper GEO series:** `17` (`40 + 17 = 57` total GEO series in SQLite corpus accounted for)
- **Mammalian species audited:** *Canis lupus familiaris*, *Homo sapiens*, *Mus musculus*
- **Transparent mechanical verdicts recorded:** `52` across `12` seals (all passing, failing, and classification outcomes retained without retrospective editing)

## 2. All 12 Pre-Registered Omics, Proteomics, Repertoire & Perturbation Seals

| Seal | Pre-Registration ID | GEO Cohorts | Species | Mechanical Verdicts | Dossier |
| ---: | :--- | :--- | :--- | :--- | :--- |
| **#12** | `PREREG-TRM-CROSSCOHORT-2026-V1` | `GSE311770`, `GSE65127`, `GSE75819`, `GSE53146` | Homo sapiens | `ASSAY_DETECTION_FAILURE_1MM` | [`result`](durability/trm-cross-cohort-result.md) |
| **#13** | `PREREG-MCSC-2026-V1` | `GSE150954`, `GSE311770`, `GSE65127`, `GSE75819`, `GSE53146`, `GSE256271` | Homo sapiens | `MCSC_1MM_BULK_READY` | [`result`](repigmentation/follicular-reservoir-result.md) |
| **#14** | `PREREG-TRM-SC-DECONV-2026-V1` | `GSE298871` | Homo sapiens | `ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE`; `MCSC_SC_REPLICATED` | [`result`](durability/trm-singlecell-deconvolution-result.md) |
| **#15** | `PREREG-BLOOD-ACTIVITY-2026-V1` | `GSE186928`, `GSE205751`, `GSE282793`, `GSE231794`, `GSE80009`, `GSE90880` | Homo sapiens | `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`; `BLOOD_TREG_DEPLETION_NOT_REPLICATED`; `SC_CD4_DEPLETION_INCONSISTENT_OR_BATCH_CONFOUNDED` | [`result`](spread/blood-biomarker-result.md) |
| **#16** | `PREREG-SPATIAL-NICHE-2026-V1` | `GSE326094` | Homo sapiens | `SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN`; `SPATIAL_MCSC_NICHE_CONFIRMED`; `SPATIAL_IMMUNE_DIFFUSE_OR_SPARSE` | [`result`](durability/spatial-visium-result.md) |
| **#17** | `PREREG-HUMAN-PERTURBATION-2026-V1` | `GSE234070`, `GSE129921` | Homo sapiens | `JAK1_SIRNA_PD_INCOMPLETE`; `IL1B_SUPPRESSED_BY_JAK1_SIRNA`; `MELANOCYTE_AUTONOMOUS_IFN_DEDIFFERENTIATION` | [`result`](durability/human-perturbation-result.md) |
| **#18** | `PREREG-MULTI-CONTEXT-HUMAN-2026-V1` | `GSE229557`, `GSE295344`, `GSE188603`, `GSE168325` | Homo sapiens | `TCR_SKIN_COMPARTMENTALIZATION_CONFIRMED`; `TCR_COMPARTMENT_SIMILARITY_EQUIVALENT`; `TCR_REPERTOIRE_PREDOMINANTLY_PRIVATE`; `NEUTROPHIL_IFN_CONTROL_FAILED`; `HCQ_BASAL_PIG3V_NEUTRAL_OR_UNDERPOWERED`; `GSE168325_N1_MCSC_DIRECTIONAL_CONFIRMED` | [`result`](durability/multi-context-human-result.md) |
| **#19** | `PREREG-MELANOCYTE-STAGING-PHENOL-2026-V1` | `GSE45226`, `GSE31641` | Homo sapiens | `MCSC_PROGENITOR_VS_MELDIFF_MATURE_CONFIRMED`; `PHENOL_UPR_POSITIVE_CONTROL_CONFIRMED`; `PDE4B_IFN_SPECIFIC_NOT_PHENOL_DRIVEN`; `PHENOL_UPR_INDEPENDENT_OF_IFN_JAK` | [`result`](repigmentation/melanocyte-staging-phenol-result.md) |
| **#20** | `PREREG-LINEAGE-BLISTER-TRM-SPECIFICITY-2026-V1` | `GSE45223`, `GSE182301`, `GSE169237` | Homo sapiens, Mus musculus | `MCSC_MELANOCYTE_LINEAGE_SPECIFIC`; `MELDIFF_EARLY_OR_SHARED_NC`; `BLISTER_IFN_PROTEIN_CONFIRMED`; `VB127_N1_VITILIGO_BLISTER_FLAT`; `ENDOTHELIUM_FREE_STRM_FAILED`; `STRM_SKIN_SPECIFIC_OVER_VISCERAL` | [`result`](durability/lineage-blister-trm-specificity-result.md) |
| **#21** | `PREREG-MITF-NICHE-UVB-VITILIGO-2026-V1` | `GSE102271`, `GSE180647`, `GSE247532`, `GSE302067` | Mus musculus | `MITF_LOSS_DEREPRESSES_MCSC_ISGS`; `PDE4B_NOT_TRIGGERED_BY_MITF_LOSS_ALONE`; `S1PR1_MCSC_NEGATIVE_CONTROL_FAIL`; `SKIN_CD8_TRM_COMPARTMENT_CONFIRMED`; `MYELOID_NICHE_IL1B_CXCL16_PROVEN`; `UVB_NO_BULK_MCSC_SIGNAL`; `S1PR1_UVB_WHOLE_SKIN_CONSTANT`; `HAIRLESS_VITILIGO_CONSERVATION_CONFIRMED`; `S1PR1_HAIRLESS_WHOLE_SKIN_CONSTANT` | [`result`](repigmentation/mitf-niche-uvb-vitiligo-result.md) |
| **#22** | `PREREG-HUMAN-TRM-SCRNA-FLUOXETINE-MICROBIOME-2026-V1` | `GSE176487`, `GSE344141`, `GSE273242`, `GSE53147` | Homo sapiens, Mus musculus | `HUMAN_FACS_CD8_STRM_NOT_CONFIRMED`; `HUMAN_SCTCR_SKIN_RESIDENCY_COUPLED`; `FLUOXETINE_NO_BULK_MCSC_WNT_SIGNAL`; `S1PR1_FLU_UVB_SHIFTED`; `TAIL_VITILIGO_DIVERGENT`; `ABX_ATTENUATES_VITILIGO_SIGNATURE`; `HIPPURIC_ACID_BULK_NEUTRAL`; `S1PR1_TAIL_VITILIGO_CONSTANT`; `EAR_VITILIGO_IFN_CONFIRMED`; `S1PR1_EAR_VITILIGO_CONSTANT` | [`result`](durability/human-trm-fluoxetine-microbiome-result.md) |
| **#23** | `PREREG-PMEL-SCTRM-TOLERANCE-UVB-CANINE-2026-V1` | `GSE171161`, `GSE171221`, `GSE247694`, `GSE154024` | Mus musculus, Canis lupus familiaris | `SC_PMEL_SKIN_STRM_NOT_CONFIRMED`; `SPLENIC_TOLERANCE_DISTINCT_FROM_SKIN_TRM`; `SC_UVB_MYELOID_IL1B_COMPARTMENT_CONFIRMED`; `CANINE_AUTOIMMUNE_IFN_CONSERVATION_CONFIRMED` | [`result`](durability/pmel-sctrm-tolerance-uvb-canine-result.md) |

## 3. Sixteen-Context `S1PR1` Constancy & Vascular-Confounding Ledger

| # | Seal | GEO | Species | Compartment | Observed Metric | Mechanistic Role |
| ---: | ---: | :--- | :--- | :--- | :--- | :--- |
| 1 | #12 | `GSE311770` | *Homo sapiens* | 1 mm whole-skin bulk punch (105 biopsies) | `frac_gt0=96.1%` | Vascular confounding exposed (96.1% in 1 mm vs 0% in suction blisters) |
| 2 | #14 | `GSE298871` | *Homo sapiens* | Whole-skin scRNA-seq (24,634 QC cells, 17 biopsies) | `endo=90.7% vs T-cell=0.9%` | Single-cell proof: 90.7% of skin S1PR1 UMIs are vascular endothelial |
| 3 | #16 | `GSE326094` | *Homo sapiens* | Intact 8 um Visium HD FFPE skin (117,559 bins) | `19.39x vasc/epi; 46:0 bins; depth=115.4 um` | Spatial proof: papillary vascular plexus (115 um depth), 0 T-cell bins |
| 4 | #17 | `GSE234070` | *Homo sapiens* | Ex vivo human skin explants (+/- IFN-gamma, n=28) | `LFC=-0.05` | Invariant under 1,720x CXCL10 induction (PASS) |
| 5 | #18 | `GSE295344` | *Homo sapiens* | Primary human neutrophils (+/- IFN-gamma, n=6) | `LFC=-1.40` | Non-induced / suppressed under IFN-gamma (PASS) |
| 6 | #19 | `GSE45226` | *Homo sapiens* | hPSC melanocyte developmental staging (n=24) | `ESC=6.50 -> Prog=6.64 -> Mat=6.57` | Invariant across melanocyte differentiation (PASS) |
| 7 | #19 | `GSE31641` | *Homo sapiens* | Primary human melanocytes + 4-TBP / MBEH phenols (n=7) | `4-TBP=+0.08, MBEH=+0.88` | Non-induced near floor under chemical phenolic UPR stress (PASS) |
| 8 | #20 | `GSE45223` | *Homo sapiens* | WA09 hESC ectodermal lineage timecourse (n=36) | `BE11-ESC0=+0.14` | Invariant across CNS/NC/melanocyte specification (PASS) |
| 9 | #21 | `GSE102271` | *Mus musculus* | FACS hair-follicle McSCs (Mitf+/- vs WT, n=6) | `WT=5.49, delta=+0.44` | M3 FAIL (>2.0 floor): endogenous baseline McSC S1pr1, flat to Mitf loss |
| 10 | #21 | `GSE247532` | *Mus musculus* | 3x UVB telogen dorsal whole skin (n=16) | `delta=-0.14` | Invariant whole-skin S1pr1 under 3x UVB (PASS) |
| 11 | #21 | `GSE302067` | *Mus musculus* | Hairless hk14SCF/HRM vitiligo whole skin (n=7) | `delta=-0.04` | Invariant whole-skin S1pr1 despite 6.0x MEL_DIFF loss (PASS) |
| 12 | #22 | `GSE344141` | *Mus musculus* | Day-3 topical fluoxetine vs NB-UVB dorsal skin (n=12) | `Flu-RPT=-0.53, UVB-RPT=+0.43` | F2 borderline FAIL (-0.53 vs RPT; Flu-Ctrl=-0.07) |
| 13 | #22 | `GSE273242` | *Mus musculus* | Tail-skin vitiligo +/- ABX / hippuric acid (n=38) | `Vit-WT=+0.49` | Invariant below 0.50 cutoff in tail vitiligo (PASS) |
| 14 | #22 | `GSE53147` | *Mus musculus* | Ear-skin vitiligo microarrays (n=6) | `delta=+0.00 (below floor)` | Below detection floor in all 6 ear arrays (PASS) |
| 15 | #23 | `GSE171221` | *Mus musculus* | Splenic Trp2 CD8+ T cells (WT tolerant vs Dct-/-, n=6) | `WT=6.06, KO=5.71, delta=+0.34` | High invariant splenic S1pr1 regardless of self-tolerance (PASS) |
| 16 | #23 | `GSE247694` | *Mus musculus* | 10x immune-enriched UVB +/- COX-2 dorsal skin (18,065 cells) | `WTctrl=0.19 -> WTUV=0.24 -> RPUV=0.30 CP10K` | Low & flat across single-cell UVB +/- COX-2 libraries |

## 4. Endothelium-Free `CD8+` $T_{\text{RM}}$ Double Dissociation (`S_TRM` vs. `S1PR1`)

| Seal | GEO | Species | Design | Skin `S_TRM` | Comparator `S_TRM` | AUROC | `S1PR1` Collapse | Diagnostic Note |
| ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| #20 | `GSE169237` | Mus musculus | FACS Pmel CD8+ across 8 organs (n=32 bulk) | `+0.572` | `+0.141` | `1.000` | -4.69 log2 (25.8x down) | Visceral AUROC=0.875; T1 log_trm mech. fail via pan-CD8 Cd8b1 |
| #21 | `GSE180647` | Mus musculus | FACS vitiligo skin CD8+ TRM vs CD11c+ myeloid (n=9) | `+0.397` | `-0.027` | `1.000` | Compartment-pure CD8+ vs CD11c+ myeloid | D1 PASS (AUROC=1.000, p=0.0119); Cxcr6 97.5x in CD8+ |
| #22 | `GSE176487` | Homo sapiens (PT649, strictly n=1 donor) | 4-tissue sorted CD8+ scRNA+scTCR (8,351 QC CD8+ cells) | `+0.257` | `+0.104` | `0.894` | 9.9x vs Blood / 14.9x vs LN (linear CP10K; sc p=8.1e-13) | H2 scTCR PASS (78.4% Skin clones absent in Blood); H1 +1 floor mech. fail |
| #23 | `GSE171161` | Mus musculus | 4-organ MAV Pmel CD8+ scRNA-seq (5,727 QC cells) | `+0.481` | `+0.539` | `0.667` | 2.82x vs LN / 18.2x Lung / 26.3x Liver | P1 FAIL: D45.ln2 is LN-TRM (+0.539) & Il7r-high (64%); SC_RESIDENCY_6 Skin>all p=5.6e-53 |

## 5. Multi-Modality Follicular $S_{\text{McSC}}$ Validation Ladder

| Seal | Cohorts & Modality | Species | Quantified Evidence |
| ---: | :--- | :--- | :--- |
| #13 | GSE150954 + 4 bulk cohorts (GSE311770 1mm, GSE65127, GSE75819, GSE53146) | *Homo sapiens* | 12/12 genes >=1 CPM in 1 mm punches; 4/4 bulk cohorts depleted, Stouffer Z=+6.17 (p=3.50e-10) |
| #14 | GSE298871 (5th human tissue cohort, whole-skin scRNA-seq, n=17) | *Homo sapiens* | AUROC=0.944 whole-skin / 0.972 epi proxy; 5/5 paired LS < NL |
| #16 | GSE326094 (6th human tissue cohort, 8 um Visium HD spatial) | *Homo sapiens* | Epidermal median=0.273 vs stroma 0.000 (256 um block p=1.62e-06) |
| #17 | GSE129921 (causal primary human melanocytes + IFN-gamma, n=4 donors) | *Homo sapiens* | Cell-autonomous MCSC_CORE=-0.64 & MEL_DIFF=-1.35 log2 |
| #19 | GSE45226 (hPSC ESC -> Progenitor -> Mature staging, n=24) | *Homo sapiens* | Progenitor MCSC_CORE=+1.59 (12/12 up) vs Mature MEL_DIFF=+2.15 (AUROC=1.000) |
| #20 | GSE45223 (WA09 hESC ectoderm lineage specificity, n=36) | *Homo sapiens* | BE vs CNS DSi=+0.96 log2 (AUROC=1.000, p=0.0011) |
| #21 | GSE302067 (hairless hk14SCF/HRM epidermal vitiligo, n=7) | *Mus musculus* | MEL_DIFF=-2.59 vs MCSC_CORE=-0.46 (5.7x relative preservation) |
| #22 | GSE273242 (tail-skin vitiligo +/- antibiotic rescue, n=38) | *Mus musculus* | Vit+ABX rescues MEL_DIFF=+1.51 & MCSC_CORE=+0.70 (AUROC=1.000) |

## 6. Cross-Context Causal Target Specificity Matrix (`PDE4B`, `ITGA6`, `LAMC2`, `IL1B`)

| Biological Context | `PDE4B` | `ITGA6` | `LAMC2` | `IL1B` / `IL1` | Mechanistic Takeaway |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Primary human melanocytes + IFN-gamma (GSE129921, Seal #17) | `+2.54` | `+1.51` | `-0.01` | — | Melanocyte-autonomous IFN-gamma induces PDE4B (5.6x) & ITGA6 (6.2x) |
| Ex vivo human skin explants + IFN-gamma (GSE234070, Seal #17) | `+0.28` | `+0.38` | `+1.23` | `+2.27` | IFN-gamma induces LAMC2 (+1.23) & IL1B (+2.27); 68% JAK1 KD leaves both unreversed |
| Primary human neutrophils + IFN-gamma (GSE295344, Seal #18) | `-1.10` | `-0.09` | `-3.29` | `+1.97` | Opposite PDE4B (-1.10) & LAMC2 (-3.29) proves lineage specificity |
| Primary human melanocytes + 4-TBP / MBEH phenols (GSE31641, Seal #19) | `+0.24` | `-0.66` | `+0.07` | `+0.85` | Chemical UPR induces innate IL1B/CXCL8 without IFN_JAK or ITGA6 |
| FACS mouse Mitf+/- vs WT McSCs (GSE102271, Seal #21) | `+0.09` | `+0.23` | `+0.28` | `+0.37` | Mitf loss derepresses 12/12 ISGs (+1.15) without triggering Pde4b/Itga6 |
| FACS vitiligo skin CD11c+ myeloid vs CD8+ TRM (GSE180647, Seal #21) | — | — | — | `+7.48` | Myeloid cells exclusively supply skin Il1b (179x) & Cxcl16 (53.9x); Pde4b pan-immune |
| Day-3 NB-UVB vs RPT dorsal skin (GSE344141, Seal #22) | `+0.27` | `+1.30` | `+2.53` | `+4.63` | Acute NB-UVB phototoxicity spikes Il1b (+4.63) & Lamc2 (+2.53), spared by fluoxetine |
| Single-cell UVB skin Myeloid vs T cells (GSE247694, Seal #23) | — | — | — | `10.8x` | Single-cell proof: Myeloid Il1b 10.8x T cells (p=5.9e-50; 16.1 CP10K in COX-2+UVB) |
| 3rd-species spontaneous canine vitiligo/VKH (GSE154024, Seal #23) | — | — | — | `-0.87` | Type-1 IFN_ISG_4 (+2.03, CXCL10 +5.21, AUROC=1.00) conserved; innate IL1/IL6 down |

## 7. Explicit Accounting of the 17 Non-Viable / Wrapper Corpus GEO Series

| GEO Accession | Exclusion / Wrapper Category |
| :--- | :--- |
| `GSE160306` | Non-vitiligo diabetic retinopathy |
| `GSE160308` | Non-vitiligo diabetic retinopathy |
| `GSE160310` | Non-vitiligo diabetic retinopathy |
| `GSE141655` | miRNA/ncRNA profiling (no mRNA matrix) |
| `GSE197415` | Exosomal circRNA/miRNA profiling |
| `GSE198956` | Exosomal miRNA profiling |
| `GSE211008` | Exosomal miRNA profiling |
| `GSE245757` | Serum exosomal miRNA profiling |
| `GSE109563` | ChIP-seq (not expression matrix) |
| `GSE268076` | Non-mammalian Danio rerio (zebrafish) |
| `GSE234691` | Cavia porcellus CO2 laser injury (non-autoimmune) |
| `GSE182300` | Olink Neurology half of GSE182301 blister cohort |
| `GSE42598` | Bach2 thymocyte differentiation (non-vitiligo) |
| `GSE226869` | Underpowered n=2 atezolizumab MOS ex vivo slice |
| `GSE169239` | SuperSeries wrapper (subseries GSE169237 & GSE169238 audited) |
| `GSE182302` | SuperSeries wrapper (subseries GSE182301 audited) |
| `GSE53148` | SuperSeries wrapper (subseries GSE53146 & GSE53147 audited) |
