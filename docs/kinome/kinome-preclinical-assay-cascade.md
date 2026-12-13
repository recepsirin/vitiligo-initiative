# Preclinical Kinome Assay-Cascade Protocol (`VAL-KINOME-2026-V1`)

> **Status:** Laboratory-ready *in vitro* / *ex vivo* translational protocol derived strictly from pre-registered **Seal #24** ([`alphafold-kinome-vitiligo-result.md`](alphafold-kinome-vitiligo-result.md)), **Seal #25** ([`kinome-chembl-repurposing-result.md`](kinome-chembl-repurposing-result.md)), **Seal #26** ([`kinome-singlecell-spatial-result.md`](kinome-singlecell-spatial-result.md)), **Seal #27** ([`kinome-structure-genetics-escape-result.md`](kinome-structure-genetics-escape-result.md): 3D AFDB v6 steric accessibility, human `gnomAD`/MGI genetics, causal `GSE234070` `JAK1`-siRNA escape, & `105`-biopsy clinical borders), the **Peer-Review Hardening Audit** ([`kinome-hardening-audit.md`](kinome-hardening-audit.md)), and the **ClinicalTrials.gov v2 Posted AE Safety Audit** ([`kinome-clinical-safety-audit.md`](kinome-clinical-safety-audit.md)).  
> **Causal-Ladder Rung:** Every kinase–substrate pair and drug candidate currently sits **strictly below `perturbation_in_vitro`** (`in_silico_structural_prediction` / `in_silico_repurposing_hypothesis`). This protocol defines the exact wet-lab falsification gates required to promote any candidate to `perturbation_in_vitro` and `perturbation_ex_vivo`.  
> **License Boundary:** Upstream signaling edges derive from EMBL-EBI / Google DeepMind AlphaFold Kinome (`CC BY-NC 4.0`) and bioactivity/clinical pharmacology from ChEMBL 37 (`CC BY-SA 3.0`); kept strictly outside the Apache-2.0 / `CC BY 4.0` Knowledge Graph and Zenodo releases.

![AlphaFold Kinome x ChEMBL 37 Signaling & Clinical Repurposing Summary](figures/fig_kinome_signaling_and_repurposing.svg)

---

## 1. Experimental Hypothesis Architecture

Across Seals #17–#23, our primary human perturbation cohorts established two quantitative translational bottlenecks that JAK1 blockade alone does not resolve:

1. **Incomplete IFN-$\gamma$ reversal under selective `JAK1` knockdown (`GSE234070`):** `67.8%` `JAK1` siRNA knockdown reversed only `15.3%` of the acute IFN-$\gamma$ surge, leaving `IL1B`, `PDE4B`, and `LAMC2` unreversed.
2. **Direct melanocyte-autonomous IFN-$\gamma$ dedifferentiation (`GSE129921`):** IFN-$\gamma$ directly suppresses `MEL_DIFF` (`-1.35 log2`) and `MCSC_CORE` (`-0.64 log2`) while triggering `5.6x` `PDE4B` and `6.2x` `ITGA6` induction inside pure human melanocytes.

Seals #24 and #25 mapped `50` evolutionarily conserved, human-skin-expressed Ser/Thr kinases upstream of these exact vitiligo substrates, pruned non-skin false positives (retinal `GRK1`, testis `GRK4`, neural `PRKCG`/`CAMK2A/B`/`PAK5`, melanocyte-absent `PRKCQ`), excluded `43` oncology-only and `3` withdrawn drugs, and partitioned strict zero-oncology (`Zero-Onc`) clinical repurposing candidates and Open Targets `26.09` validated chemical probes into three testable experimental tiers.

---

## 2. Prioritized Compound & Chemical-Probe Test Panel (`15` Compounds + `3` Controls)

### Tier 1A — JAK1-Escape & Innate Immune/Barrier Arm (`CLEAN_AXIS_SELECTIVE_IMMUNE`)
Tests whether blocking JAK1-independent Ser/Thr phosphorylation of `STAT1 S727`, `IL1B`/`STAT1`, `PDE4B`, or `NLRP3` closes the unreversed `84.7%` escape gap without touching melanocyte regenerative hubs (`CTNNB1`, `MITF`, `SOX9`, `SOX10`).

| Priority | Compound | Type & Clinical Stage | Primary Kinase (pChEMBL) | Predicted Vitiligo Substrate(s) | Dose Range (*in vitro*) | Key Safety / Assay Watchpoint |
|---|---|---|---|---|---|---|
| **1A-1** | **`BMS-582949`** (`CHEMBL1230065`) | Clinical Ph2 (**psoriasis**, RA; `Zero-Onc`, full-proteome clean: `1` ext `MAPK11`; `0` posted CT.gov AE tables) | `MAPK14` (`7.89`) | `STAT1` (`727S`, exact `0 aa` homolog) | `10 nM – 10 µM` (6-pt) | Oral p38$\alpha$ class shows systemic tachyphylaxis, LFTs, and rash -> test **topical** delivery & synergy with `100 nM` `ruxolitinib` on `STAT1 pS727` |
| **1A-2** | **`Losmapimod`** (`CHEMBL1088752`) | Clinical Ph3 (`Zero-Onc`, `MW 383.5`; CT.gov `12` trials, `N = 3,333` active: `16.5%` SAE, `21` LFT [incl. `3` DILI], `49` rash, `2` pigment) | `MAPK14` (`8.07`) | `STAT1` (`727S`, exact `0 aa` homolog) | `10 nM – 10 µM` | Head-to-head vs. `BMS-582949` (`MAPK11`/`STK24`/`MAPKAPK2` <=10x); systemic LFT/rash/pigment history mandates **topical-only** delivery |
| **1A-3** | **`ARRY-797`** (`CHEMBL1088750`) | Clinical Ph3 (`Zero-Onc`, `0` ext <=10x, `MW 416.5`; CT.gov `3` trials, `N = 54` active, `1` LFT, `0` pigment) | `MAPK14` (`8.35`) | `STAT1` (`727S`, exact `0 aa` homolog) | `10 nM – 10 µM` | Ultra-selective high-potency topical comparator (`4.5 nM`, `0` external hits) |
| **1A-4** | **`BI 605906`** *(OT Probe)* | Validated chemical probe (no clean topical Ph2 `IKBKB` drug) | `IKBKB` | `IL1B`, `STAT1`, `STAT3` | `30 nM – 10 µM` | Monitor skin-rash / NF-$\kappa$B cytoprotection threshold |
| **1A-5** | **`BAY-985`** *(OT Probe)* | Validated chemical probe | `IKBKE` (`TBK1` counter-screen) | `IL1B`, `STAT1` (`708S`) | `30 nM – 10 µM` | Verify `STAT1 pS708` reduction & `ISG_INNATE_12` suppression |
| **1A-6** | **`Ofirnoflast`** + **`NK7-902`** | Clinical Ph2 (`Zero-Onc`, systemic) + OT probe | `NEK7` (`6.65`) | `PDE4B` (conserved) | `100 nM – 10 µM` | Direct test of whether `NEK7` regulates IFN-$\gamma$-induced melanocyte `PDE4B` / `IL1B` |

### Tier 1B — Melanocyte Regenerative & Phosphosite-Sign Resolution Arm (`CLEAN_AXIS_SELECTIVE_REGENERATIVE`)
Because AlphaFold Kinome predicts structural phosphorylation without sign, Tier 1B explicitly tests **whether inhibiting destruction-complex or cytoskeletal kinases activates follicular/Wnt repigmentation (`MCSC_CORE`, `MEL_DIFF`, nuclear $\beta$-catenin) or impairs melanocyte survival**.

| Priority | Compound | Type & Clinical Stage | Primary Kinase (pChEMBL) | Predicted Regenerative Substrate(s) | Dose Range (*in vitro*) | Mechanistic Sign Hypothesis to Falsify |
|---|---|---|---|---|---|---|
| **1B-1** | **`Netarsudil`** (`CHEMBL4594250`) | **FDA-approved topical** (`Zero-Onc`; CT.gov `23` trials, `N = 3,758` active: `1.9%` vs. `2.5%` ctrl SAE, `0` LFT, `0` pigment, `2` non-ocular rash) | `ROCK2` (`8.10`), `ROCK1` (`7.7`) | `CTNNB1` | `10 nM – 3 µM` | Cleanest human denominator (`N = 4,360` pooled ROCKi); test melanocyte dendrite/adhesion rescue & basal `ITGA6`/`CTNNB1` stabilization |
| **1B-2** | **`Ripasudil`** (`CHEMBL3426621`) | Ph3 / Japan-approved topical (`Zero-Onc`, `MW 323`; CT.gov `2` trials, `N = 602` active: `1.8%` SAE, `0` LFT, `0` pigment, `0` rash) | `ROCK2` (`7.72`), `ROCK1` (`7.3`) | `CTNNB1` | `30 nM – 10 µM` | Lower lipophilicity (`cLogP 1.75`) comparator to `netarsudil` |
| **1B-3** | **`Indirubin`** (`CHEMBL1276127`) | Clinical Ph2 (**psoriasis**, `Zero-Onc`, `MW 262`; CT.gov `NCT01445886` topical `N = 33` active vs. `33` calcipotriol: `0` SAE/LFT/rash; **`CDK2` `8.5` + purple staining**) | `GSK3B` (`8.35`) | `CTNNB1` (`33S/37S/41T`), `SOX9` | `10 nM – 3 µM` | Inhibiting `GSK3B` blocks $\beta$-catenin destruction -> test `MCSC_CORE`/`MITF` activation; control for `CDK2` cell-cycle arrest & topical staining |
| **1B-4** | **`Tideglusib`** (`CHEMBL3545157`) | Clinical Ph2 (`Zero-Onc`, `MW 334`; CT.gov `2` trials `N = 44`: `0` LFT/pigment; published oral AD/PSP trials reported reversible LFTs) | `GSK3B` (`7.22`) | `CTNNB1`, `SOX9` | `100 nM – 10 µM` | Irreversible non-ATP-competitive `GSK3B` comparator; track OT carcinogenicity/mitochondrial flags -> pulsed topical only |
| **1B-5** | **`JNJ-6204`** + **`PF-4800567`** *(OT Probes)* | Validated chemical probes (IFN-$\gamma$-inducible CK1 hub) | `CSNK1D` / `CSNK1E` | `CTNNB1`, `MITF`, `SOX9`, `SOX10` | `30 nM – 10 µM` | Critical 4-hub sign test: does CK1 inhibition derepress Wnt/`MITF` or impair `MITF`/`SOX10` stability? |

### Tier 2 — PKC / `JAK1 228S` & Dual-Axis Conflict Resolution Arm (`POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT`)
> **Hardening, Seal #26 Single-Cell, & Seal #27 3D/Genetics Refinement ([`kinome-hardening-audit.md`](kinome-hardening-audit.md) · [`kinome-singlecell-spatial-result.md`](kinome-singlecell-spatial-result.md) · [`kinome-structure-genetics-escape-result.md`](kinome-structure-genetics-escape-result.md)):** Exact Needleman–Wunsch alignment confirmed `PRKCA`/`PRKCB`/`PRKCI`/`PRKCZ` → **`JAK1 228S`** is an **exact `0 aa` homologous site** (`17/17` primary pairs = `100%` exact), and **Seal #27 3D AlphaFold DB v6 coordinates** proved `JAK1 228S` is **surface-exposed (`RSA = 0.361`) and an experimentally curated UniProtKB `Phosphoserine`**, whereas **`CTNNB1 179S`** (`RSA = 0.000`, `pLDDT = 96.1`, unannotated) is **completely buried inside folded Armadillo repeat 1** (dismantling the predicted direct PKC→$\beta$-catenin phosphorylation conflict; `IL1B 133S` [`RSA = 0.018`, `pLDDT = 98.2`] is likewise buried). Simultaneously, **Seal #26** proved **`PRKCQ` (`0.0%` mel)** and **`PRKCB` (`0.9%` mel, `6.4x` T/Mel)** are immune-restricted whereas `PRKCA`/`PRKCD`/`PRKD1` co-express in melanocytes, and **Seal #27** revealed **`PRKCD` carries a `0.90` human Mendelian ALPS autoimmune score** (whereas `PRKCB` has psoriasis `0.54` / UC `0.74` GWAS and `ruboxistaurin` showed `0` rash / `0` pigment in `N = 1,068` CT.gov patients). Stage 1 still retains mandatory `MEL_DIFF` safety testing comparing **`ruboxistaurin` vs. `sotrastaurin`** (`decernotinib` demoted out of the Ser/Thr tier).

| Priority | Compound | Type & Clinical Stage | Co-Engaged Kinases (pChEMBL) | Exact-Homologous Substrates | Dose Range (*in vitro*) | Mandatory Conflict Counter-Screen |
|---|---|---|---|---|---|---|
| **2-1** | **`Sotrastaurin`** (`AEB071`, `CHEMBL565612`) | Clinical Ph2 (**psoriasis**, uveitis, UC; `MW 438.5`; **CT.gov caveat:** sole posted trial `NCT01801358` [`N = 38`] is **uveal melanoma + `MEK162`/binimetinib combo** [`50%` SAE, `60` rash, `20` LFT] missed by ChEMBL 37 `Zero-Onc`) | `PRKCA` (`8.7`), `PRKCB` (`8.7`), `PRKCD` (`8.9`), `PRKCI`, `PRKD1`, `PRKCQ` (`9.0`) | `JAK1` (`228S`, `0 aa`), `PDE4B`, `NLRP3` **vs.** `CTNNB1` | `10 nM – 3 µM` | **Go/No-Go:** Must suppress T-cell `IFNG`/`GZMB` (`PRKCQ`/`JAK1`) & `NLRP3` (`PRKD1`) while keeping `MEL_DIFF` and `CTNNB1` intact (`>= 85%` viability) |
| **2-2** | **`Ruboxistaurin`** (`CHEMBL91829`) | Clinical Ph3 (`Zero-Onc`, `MW 468.6`; CT.gov `4` trials `N = 1,068` active: `31.0%` vs. `31.6%` placebo SAE, `0` rash, `0` pigment, `1` hepatic; `PRKCB`/`PRKCQ` immune-restricted, Seal #26) | `PRKCB` (`8.23`), `PRKCQ` (`8.6`), weaker `PRKCA` (`7.6`) | `JAK1` (`228S`, `0 aa`) **vs.** reduced melanocyte `CTNNB1` risk (`PRKCB` `0.9%` mel) | `10 nM – 10 µM` | **Head-to-head vs. `sotrastaurin`:** Both Seal #26 single-cell segregation and CT.gov human safety (`0` rash / `0` pigment in `N = 1,068`) predict a wider safety window for `ruboxistaurin` |

### Mandatory Experimental Controls
- **Positive JAK Control:** `Ruxolitinib` (`100 nM` sub-maximal for combination synergy; `1 µM` maximal benchmark).
- **Vehicle Control:** `0.1% DMSO` (matched across all wells; verified neutral in `GSE129921`, `MEL_DIFF -0.08`).
- **Vascular Pleiotropy Comparator (`S1PR1` Negative Control):** `CCG258747` (Open Targets validated `GRK2` probe) tested strictly in explant endothelial/dermal readout to confirm vascular `S1PR1` dissociation from epidermal melanocyte rescue.

---

## 3. Three-Stage Quantitative Falsification Cascade (`VAL-DOSSIER-2026-V1` Alignment)

| Stage | Human Biological Model | Primary Transcriptomic / Protein Readout | Quantitative Go Threshold (Pre-Specified) | Hard No-Go / Kill Trigger |
|---|---|---|---|---|
| **Stage 1: Primary Human Melanocytes** (`GSE129921` analog, `n >= 3` independent donors) | Normal human epidermal melanocytes (NHEM) ± `10 ng/mL` rhIFN-$\gamma$ (24 h & 72 h) | CellTiter-Glo viability; qPCR/RNA-seq for **`MEL_DIFF`** (`TYR`, `DCT`, `MLANA`, `PMEL`, `MITF`), **`MCSC_CORE`**, **`PDE4B`**, **`ITGA6`**, **`CXCL10`**; Western blot for **`STAT1 pS727`** (Tier 1A) & **total/active $\beta$-catenin** (Tier 1B/2) | **Tier 1A:** `>= 50%` reduction in `STAT1 pS727` or `PDE4B`/`CXCL10` **and** `>= 30%` rescue of IFN-$\gamma$-suppressed `MEL_DIFF` at `<= 1 µM`. **Tier 1B:** `>= +0.50 log2` increase in `MCSC_CORE` or `MEL_DIFF` without inducing `ISG_INNATE_12`. | Viability `< 85%` at `1 µM`, OR `> 0.50 log2` drop in basal `MEL_DIFF`/`MITF` (confirms melanocyte conflict liability -> **KILL**). |
| **Stage 2: *Ex Vivo* Full-Thickness Human Skin Explants** (`GSE234070` analog, `n >= 4` donors) | Fresh human surgical skin explants ± IFN-$\gamma$ cocktail ± topical/basolateral compound ± `100 nM` `ruxolitinib` (48 h) | Bulk RNA-seq + Luminex/Olink supernatant **`CXCL9`**, **`CXCL10`**, **`IL1B`**, **`IL-15RA`**; epidermal IHC for `SOX10+`/`MITF+` basal retention & `LAMC2`; **dermal `S1PR1` negative control** | **Combination Gate:** Tier 1A + sub-maximal `ruxolitinib` increases `IFN_JAK_MODULE` reversal from baseline `~15–40%` by **`>= +25 percentage points`** and reduces unreversed **`IL1B`/`PDE4B`/`LAMC2`** by `>= 40%` ($p < 0.05$ paired donor Wilcoxon). | Epidermal necrosis/acantholysis on H&E, loss of `SOX10+` basal melanocytes, OR `> 2x` induction of `IL1B`/`CXCL8` (phenolic UPR stress failure mode, Seal #19). |
| **Stage 3: Human Skin CD8+ $T_{\text{RM}}$ / Blister Co-Culture** (`GSE176487` / `GSE182301` analog) | Autologous vitiligo or healthy skin-derived `CD8+ CD69+ CD103+` $T_{\text{RM}}$ stimulated with `IL-15` + `IL-7` (72 h) | Flow cytometry (`GZMB`, `IFNG`, `CD69`, `CD103`, `pSTAT5`, Annexin V) + secreted `CXCL10` / `IL-15RA` | **Tier 2 (`Sotrastaurin`/`Ruboxistaurin`):** `>= 50%` suppression of `IL-15`/`IL-7`-driven `CD8+` $T_{\text{RM}}$ `IFNG`/`GZMB` at doses proven safe in Stage 1 melanocytes (`therapeutic index >= 5x`). | Non-selective pan-cell toxicity or `therapeutic index < 3x` between $T_{\text{RM}}$ suppression and melanocyte `MEL_DIFF` impairment. |

---

## 4. Reporting & Evidence-Promotion Rule

Any compound passing Stage 1–2 with reproducible multi-donor data ($n \ge 3$ donors) is eligible for promotion in [`curation/mechanisms.json`](../../curation/mechanisms.json) from `in_silico_repurposing_hypothesis` to `perturbation_in_vitro` / `perturbation_ex_vivo` with full raw count deposition and negative results published identically alongside positive hits.
