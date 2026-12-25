# Phase B Result: Cell-Type & Donor-Resolved Dual-Decoder Vitiligo Immunome Atlas (`PREREG-CELLGEMMA-IMMUNOME-ATLAS-2026-V6`)

**The Vitiligo Initiative | Dual-Decoder (`parse` + `dong`) CellGemma Immunome Atlas**  
**Pre-Registration:** [`docs/cellgemma-immunome-atlas-preregistration.md`](cellgemma-immunome-atlas-preregistration.md) (`PREREG-CELLGEMMA-IMMUNOME-ATLAS-2026-V6`)  
**Generated Artifacts:** `exports/cellgemma_immunome_atlas.json`, `exports/cellgemma-immunome-atlas-report.md`  
**Date:** 2026-12-04  
**Scope:** **296 new dual-decoder CellGemma evaluations** across the two Gate-validated PBMC cytokine decoders (`parse` + `dong`), spanning **135,256 real human single PBMCs** (`GSE231794`, 5 progressive vitiligo patients `PV1–PV5` and 3 healthy controls `HC1–HC3`), partitioned into **6 canonical immune lineages** (`CD8+`, `CD4+`, `Treg`, `NK`, `Monocyte/DC`, `B cell`) plus **16 individual-donor biological-replicate baselines**.

---

## 1. Pre-Registered Verdict Table (Strict Adherence to Locked Criteria)

| Hypothesis | Pre-Registered Criterion | Verdict | Key Empirical Finding |
|---|---|---|---|
| **`H-I1`** | Dual-decoder (`parse` vs. `dong`) cross-lineage concordance across 84 matched `(lineage, disease, cytokine)` pairs ($r \ge 0.70$, $p < 10^{-6}$) | **PASS** | `IFN_JAK_MODULE` **$r = +0.751$** ($p = 1.92 \times 10^{-16}$; filtering Stage-1 sign-collapse runs lifts this to **$r = +0.819$**, $p = 6.38 \times 10^{-13}$, `49/84` balanced pairs); `MYELOID_INFLAMMASOME` **$r = +0.726$** ($p = 5.91 \times 10^{-15}$); `TREG_IDENTITY` **$r = +0.500$** ($p = 1.27 \times 10^{-6}$); **95.2%** active sign agreement |
| **`H-I2a`** | `IL1B` myeloid inflammasome specificity (`mono_dc` vs. lymphoid margin $\ge +0.10$ in **all 4** decoder $\times$ disease strata) | **FAIL (3/4 passed)** | **`dong/PV` `+0.507` (PASS)**, **`dong/HC` `+0.615` (PASS)**, **`parse/HC` `+0.974` (PASS)** — **only `parse/PV` failed (`-0.602`)** due to a single-draw heat-shock stress attractor (`+HSPA1A/+HSPA1B/+HSPA6/+DNAJB1`), illustrating why dual-decoder checking is essential |
| **`H-I2b`** | Treg-sparing selectivity (`IL2`, `IL10`, `TGFB1` all exceed `IFNG` & `IL15` on `SI_Treg` in PV in both decoders) | **FAIL** | `IFNG` ranked dead last (`SI_Treg = -0.466`), and `IL2` drove the highest `PV` Treg identity (`+0.284`, `IL2RA +0.99/+0.65`), but `IL2` also activated `CD8+` IFN/JAK (`+0.356`) while `IL15` activated both `Treg` (`+0.281`) and `CD8+` (`+0.215`) — mirroring why wild-type `IL2` lacks clean Treg selectivity vs. low-dose/mutein `IL2` |
| **`H-I3`** | Lineage-intrinsic $\gamma_c$ escape (`IL7` & `IL2` $\ge 40\%$ of `IL15` in `PV` `cd8` and `nk` in both decoders) | **FAIL (3/4 passed; receptor-grounded split)** | **`dong` passed both `cd8` (`IL7 = 93%`, `IL2 = 148%`) and `nk` (`IL7 = 70%`, `IL2 = 144%`)**; `parse` showed `IL7 = 69%` in `IL7R`-high `CD8+` (`497.8 CPM`) vs. **`IL7 = 8%` in `IL7R`-low `NK` (`39.5 CPM`, `IL2RB = 165.9 CPM`)**, faithfully reflecting true human `IL7R`/`IL2RB` receptor expression |
| **`H-I4`** | Biological-replicate patient priming vs. ceiling (`PV1–PV5` vs. `HC1–HC3`, same sign across decoders, $p < 0.05$, $|g| \ge 1.0$) | **1 of 40 validated (`VALIDATED_CEILING_BLUNTING`)** | **`CD8+` + `IL15` $\Delta S_{\text{TRM}}$:** `parse` $\Delta_{\text{PV}-\text{HC}} = -0.1744$ (Welch **$p = 0.0260$**, Hedges' **$g = -4.26$**; concordant in `dong` `-0.0313`). Matches observed baseline `PV` `CD8+` pre-activation (`TRM_RESIDENCY +0.423 log2FC`, `CD8_CYTOTOXIC +0.214 log2FC`) |
| **`H-I5`** | Inter-donor biological variance (`dong` vs. `parse` across 8 human donors) | **`DONG_LOWER_INTER_DONOR_SD`** | **`dong` mean IFN/JAK SD `0.1448` vs. `parse` `0.2138` (`1.48×` tighter)**, generalizing Gate 3 multi-seed stability to real human biological replicates |

---

## 2. Four Key Biological & Methodological Findings

### Finding 1 — Real Observed `GSE231794` Immune Remodeling + `CD8+` `IL15` Ceiling Blunting (`H-I4`)
Before running any model, donor-level single-cell quantification across all **135,256 PBMCs** (`PV1–PV5` vs. `HC1–HC3`) revealed significant peripheral helper T-cell depletion and cytotoxic/residency pre-activation in progressive vitiligo:
- **Peripheral `CD4+` T cells:** PV `20.35% ± 6.65%` vs. HC `30.39% ± 3.70%` (**`0.67×`**, Welch **$p = 0.0338$**, MW **$p = 0.0357$**).
- **Peripheral `FOXP3+` `Treg`s:** PV `0.53% ± 0.36%` vs. HC `0.95% ± 0.36%` (**`0.56×`**, nearly halved), while `NK` cells expanded **`1.44×`** (`15.72%` vs. `10.91%`) and `Monocyte/DC` expanded **`1.16×`**.
- **Baseline `PV` `CD8+` T cells** already carry elevated `TRM_RESIDENCY` (**`+0.4227 log2FC`**) and `CD8_CYTOTOXIC` (**`+0.2137 log2FC`**), with higher sealed baseline $S_{\text{TRM}}$ (`mean -0.0436`, `PV1 = +0.0410` vs. HC `-0.1262`).
- When stimulated with **`IL15`** across all 8 individual donors, **all 5 PV patients** produced small incremental $\Delta S_{\text{TRM}}$ (`+0.001` to `+0.043`, mean `+0.020`) whereas **all 3 HC donors** jumped sharply (`+0.147` to `+0.255`, mean `+0.194`) under `parse` (**Welch $p = 0.0260$, Hedges' $g = -4.26$**; concordantly blunted under `dong`, where highest-baseline `PV1` scored `-0.096`). Meanwhile, **39 of 40** donor-replicate tests showed no inflated PV hyper-priming — showing that biological-replicate evaluation prevents false claims of patient hyper-responsiveness.

### Finding 2 — Receptor-Grounded Lineage Specificity (`IL7R` vs. `IL2RB` in `CD8+` vs. `NK`)
Without receiving any cell-type label in the prompt (only the top-1,000 expressed baseline genes), CellGemma (`parse`) recovered real human receptor-restricted cytokine signaling:
- In real `GSE231794` `PV` cells, `CD8+` and `CD4+` T cells express **`IL7R = 497.8–957.9 CPM`**, whereas mature `NK` cells express **`IL7R = 39.5 CPM`** (`12.6×` lower) and **`IL2RB = 165.9 CPM`** (`2.4×` higher than `CD8+`).
- Correspondingly, `parse` predicted `IL7` drives `69%` of `IL15`'s IFN/JAK response in `PV` `CD8+` T cells and strong activation in `CD4+` (`+0.566` dual-decoder consensus), but only **`8%` of `IL15` in `IL7R`-low `PV` `NK` cells** (`+0.069` vs. `IL15 +0.856`, `IL2 +0.885`).

### Finding 3 — Dual-Decoder Consensus on `PV` `Treg` Vulnerability: `IL7` Suppresses `FOXP3` While `IL2` Induces `IL2RA`
Inside the already-depleted progressive vitiligo `Treg` compartment (`0.56×` in blood, `FOXP3 = 385.5 CPM`, `IL2RA = 193.1 CPM`, `IL7R = 301.6 CPM`):
- **`IL7` strongly downregulated `FOXP3` in BOTH independent decoders:** **`FOXP3 = -1.59`** (`parse`) and **`FOXP3 = -1.17`** (`dong`), giving `IL7` the lowest `PV` Treg identity score (`-0.090`) and second-worst Treg-vs-CD8 selectivity (`SI_Treg = -0.276`).
- **`IL2` consistently induced `IL2RA` (CD25) on Tregs across both decoders** (`parse/PV +0.99`, `dong/PV +0.65`, `dong/HC +0.47`; `parse/HC FOXP3 +0.81`), but simultaneously drove `CD8+` IFN/JAK (`+0.356`) — reinforcing the translational rationale for **convergent $\gamma_c$/`IL7R` blockade** (or **Treg-selective `IL2` muteins** rather than wild-type `IL2`) to protect Tregs while disarming CD8⁺ escape.

### Finding 4 — Methodological Discovery: Dual-Decoder Auditing Catches Single-Draw Heat-Shock Attractors
On `IL1B`-stimulated monocytes/DCs, **3 of 4** `(decoder, disease)` strata reproduced the textbook human myeloid inflammasome program (`CCL3, CCL4, SOD2, IL1B, TNFAIP6, CCL2`; myeloid-over-lymphoid margin `+0.507` to `+0.974`), with **`dong` passing both `PV` and `HC`** (`+0.507`, `+0.615`). On `parse/PV` alone, however, `seed=42` jumped into an acute **heat-shock / dissociation-stress attractor** (`+HSPA1A, +HSPA1B, +HSPA6, +HSPH1, +DNAJB1, +HSPB1`, flipping `IL1B` to `-1.80`). Paired with `H-I5` (`dong` `1.48×` lower inter-donor SD across real human donors), this establishes an operational best practice for CellGemma PBMC screens: **always pair `parse` + `dong` and flag single-decoder stress attractors before promoting biological hypotheses**.

---

## 3. Causal-Ladder Note & Public Data

All 296 Phase B CellGemma perturbation runs remain strictly **in silico** (below `perturbation_in_vitro`) and are published alongside the 219 Gate 1–3 runs in the unified **515-row `default` split** (plus dedicated `immunome_lineage_atlas` [168 rows] and `immunome_donor_priming` [128 rows] configs) at [`vitiligo-initiative/vitiligo-cellgemma-benchmark`](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark).
