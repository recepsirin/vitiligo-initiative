# Multi-Evidence Curative Pathway Synthesis for Vitiligo

**The Vitiligo Initiative | Translational Discovery Dossier (v1.1 — Post-V4 Multi-Seed Audit)**  
**Date:** 2026-12-03  
**Status:** Computational & multi-omics hypothesis synthesis for preclinical & clinical collaboration (*not clinical advice or validated efficacy*)  
**Evidence Inputs:**
- Pre-registered CellGemma (`google/cellgemma-e4b`, `decoders/parse/`) PBMC perturbation screens: [Gate 2A PASS](cellgemma-immune-result.md) (AUROC `1.000`, $p = 0.0286$), [Screen V3](cellgemma-cure-screen-preregistration.md), and **[V4 5-Seed Statistical Audit](cellgemma-robustness-result.md)**
- Human vitiligo lesional skin bulk RNA-seq (`GSE311770`, 105 punch biopsies), suction-blister scRNA-seq (`GSE203262`, 20,550 cells), lineage scRNA-seq (`GSE298871`, 17 skin libraries), NB-UVB non-responder RNA-seq (`GSE256271`), and hair-follicle bulge McSC RNA-seq (`GSE150954`)
- Verified local corpus literature (`pubmed:24734946`, `pubmed:32754591`, `pubmed:28082234`, `pubmed:37777018`, `pubmed:42144579`, `pubmed:29152150`), human vitiligo GWAS Catalog (`GCST004785`, `GCST90455548`), Knowledge Graph (`vitiligo-initiative/vitiligo-knowledge-graph`), Relational GNN (`vitiligo-initiative/vitiligo-relational-gnn`), and 2,239 registered/published vitiligo trials

> **V4 Multi-Seed Audit Notice (2026-12-03):** Following `PREREG-CELLGEMMA-ROBUSTNESS-2026-V4` (5 independent seeds × 8 arms = 40 runs; [`docs/cellgemma-robustness-result.md`](cellgemma-robustness-result.md)), **single-seed combinatorial `IFNG+IL15+X` rescue claims from Screen V3 (`seed=42`) did not replicate at $p < 0.05$**: `IL22` (`-18.3%` single-seed → `+0.8%` 5-seed, $p = 0.89$) and `IL4` (`-15.8%` → `-0.3%`, $p = 0.94$) collapsed to null and are retracted; `IL1RN` showed bimodal attractor switching (`3/5` seeds suppressed, `2/5` full storm; 5-seed mean `-8.0%`, $p = 0.331$ on `IFNG+IL15` and `-17.8%`, $p = 0.255$ on `IFNG+IL15+IL1B`) and is **downgraded** from a replicated *in silico* rescuer to an unreplicated bimodal trend. Conversely, **single-cytokine escape-driver screening** (Gate 2A + Axis 3A) and **5-seed storm co-amplification** (`IFNG+IL15+IL1B`: `+1.255 ± 0.030`, `5/5` core ISG seeds; `IFNG+IL15+IL7`: `+1.247 ± 0.042`, `H4 SPECIFIC`) proved tightly reproducible. All Regimen 1–3 priorities below reflect this corrected evidence hierarchy.

---

## 1. Executive Synthesis: Why Monotherapy Hits a Ceiling

Every major vitiligo monotherapy fails at least one of three biological walls:
1. **Durability wall (34–40% 12-month relapse after stopping JAKi):** Epidermal $\text{CD8}^+ T_{\text{RM}}$ cells survive treatment withdrawal via local survival cytokines (`trm-il15-relapse`, sealed in `curation/mechanisms.json`).
2. **Escape-pathway redundancy wall:** Single-cytokine blockade (e.g., anti-IL-15 alone, `NCT04338581`) leaves parallel common-$\gamma$-chain (`IL7`, `IL2`, `IL21`), `TYK2`-driven Th1 (`IL12A/B`, `IL27`, Type I IFN), and cutaneous inflammasome `IL1B` amplifiers open.
3. **Body & acral repigmentation ceiling (`T-VASI50` ~9–21.5% across Phase 3 oral JAK programs):** Suppressing autoimmunity alone does not mobilize follicular melanocyte stem cells (`GSE150954`) or overcome hypothesized intrinsic melanogenic blocks such as `PDE4B` cAMP hydrolysis (exploratory `+9.10 log2FC` DESeq2 signal in `GSE256271` `n = 4` FFPE pairs, failing permutation/limma FDR due to zero-inflation; supported *in vitro* by `pubmed:39182565`, `pubmed:37069030`).

---

## 2. Four Mechanistic Findings from Multi-Evidence Triangulation

### Finding A — Complete $\gamma_c$-Chain Redundancy Explains Why Anti-IL-15 Monotherapy Faces Escape (`gamma-c-redundancy-il7-escape`)
* **In-distribution single-cytokine PBMC screen (Gate 2A + Axis 3A):** All four $\gamma_c$-chain cytokines (`IL15 +1.036`, `IL2 +0.767`, `IL7 +0.674`, `IL21 +0.356`) independently activated `IFN_JAK_MODULE` in human PBMCs. In the 5-seed V4 audit, `IFNG+IL15+IL7` tightly sustained/amplified the storm across all 5 seeds (`+1.247 ± 0.042`, Cohen's $d = +0.91$, `H4 SPECIFIC`).
* **Human vitiligo skin, genetics & clinical corroboration (`human_genetics` rung):**
  * **`IL7`** is upregulated **`+0.41 log2FC`** in vitiligo lesional skin (`GSE311770`) alongside `IL2RB` (`+0.49`) and `IL15RA` (`+0.21`), while **`IL7R` is `13.9×` enriched** and `IL2RG` is `19.9×` enriched on cutaneous $\text{CD8}^+ T_{\text{RM}}$ (`GSE298871`).
  * **`IL2RA`** carries one of the strongest immune-receptor vitiligo GWAS signals (**$p = 7.0 \times 10^{-27}$**, OR `1.30`, `GCST004785`; `24.0×` enriched on cutaneous Tregs) — and directly on progressive vitiligo PBMCs (`PV1`–`PV5`), unselective `IL2` triggered a strong `+0.8286` IFN/JAK burst (`+CXCL9`, `+CXCL10`, `+STAT1`, `+GBP1`, $\Delta S_{\text{TRM}} = +0.074$), cautioning against non-Treg-selective IL-2 dosing in active disease.
  * **`IL21R`** sits at the **`IL4R - IL21R`** human vitiligo GWAS locus (**$p = 9.0 \times 10^{-9}$**, OR `0.838`, `GCST90455548`), and serum IL-21 is elevated nearly 4-fold in NSV (`pubmed:42144579`).
  * Oral JAK3/TEC blockade (`ritlecitinib`, `NCT03715829`, `pubmed:37777018`) simultaneously downregulated `IL-2`, `IL2RA`, and `IL-15` in lesional skin ($p < 0.05$) alongside melanocyte restoration, whereas single-ligand anti-IL-15 (`AMG 714`, `NCT04338581`) missed its Week 24 induction endpoint.
* **Implication for durability:** Closing the shared downstream bottleneck (`JAK3/TEC`, `JAK1/3`, or dual `IL-15 + IL-7R` blockade) shuts down all four $\gamma_c$ survival signals at once.

### Finding B — `TYK2`-Driven Th1 Inducers (`IL12A/B`, `IL27`, Type I IFNs) Form an Upper-Tier Bypass Around Selective JAK1/JAK3 Blockade
* **`IL12A` (`+1.281`, #1 overall)**, **`IL27` (`+0.959`)**, **`IFNB1` (`+0.881`)**, **`IFNA2` (`+0.850`)**, and **`IL12B` (`+0.838`, $\Delta S_{\text{TRM}} = +0.159$)** all drove maximal `IFN_JAK_MODULE` activation via **`TYK2` / `JAK2`**.
* **Negative clinical calibration confirms single-cytokine model specificity:** **`IL17A` (`+0.041`, rank #14/16)**, **`IL18` (`-0.009`, #15/16)**, and **`TNF` (`-0.057`, #16/16, `0/16` hits)** showed no IFN/JAK induction — matching the real-world clinical failures of anti-IL-17A (`secukinumab`) and anti-TNF (`etanercept`/`infliximab`) in vitiligo trials.

### Finding C — Cutaneous Inflammasome `IL1B` Amplifies the Vitiligo Microenvironment (`nlrp1-il1b-trm-amplification`) — *With V4 CellGemma Combinatorial Downgrade*
* **Verified human tissue, in-vitro & genetic evidence (`perturbation_in_vitro` rung — independent of CellGemma):**
  * **Perilesional progression (`pubmed:24734946`):** NLRP1 (`p = 0.009`) and IL-1$\beta$ (`p = 0.04`) immunostaining in perilesional margins significantly tracked active spreading NSV, outperforming lymphocytic infiltrate counts; serum/epidermal IL-1$\beta$ was elevated specifically in active disease (`pubmed:28082234`).
  * **Direct melanocyte killing (`pubmed:32754591`, `perturbation_in_vitro`):** Keratinocyte-derived IL-1$\beta$ under oxidative stress directly increased human melanocyte apoptosis and impaired melanogenesis/melanosome transfer; blocking inflammasome IL-1$\beta$ release with tranilast rescued melanocytes.
  * **Human skin omics & genetics:** `IL1B` is **35.1× enriched** in epidermal Langerhans/cDC1 cells (`GSE298871`); `IL1RN` (`+0.48`), `IL1R1` (`+0.38`), and `IL1RAP` (`+0.31`) are elevated in lesional biopsies (`GSE311770`); `IL1RAPL1` is a European vitiligo GWAS hit (`rs73456411`, $p = 7\times 10^{-10}$, OR `1.77`, `GCST004785`), bounded by a null meta-analysis of candidate `NLRP1` SNPs alone (`pubmed:29152150`).
* **CellGemma perturbation audit (V3 + V4):**
  * **Confirmed (tight 5-seed signal):** `IL1B` alone acted as a high-potency PBMC escape driver (`+0.5324` IFN/JAK, $\Delta S_{\text{TRM}} = +0.1267$), and triple-storm `IFNG+IL15+IL1B` produced the tightest, highest storm signature across all 5 seeds (`+1.2547 ± 0.0300`, `5/5` seeds on every core effector `CXCL9/10/11/IDO1/ISG15/STAT1/GBP1`, $\Delta S_{\text{TRM}} = +0.1511 \pm 0.0075$, Cohen's $d = +1.09$ vs `IFNG+IL15`).
  * **Downgraded under V4 stop rule:** Single-seed `IFNG+IL15+IL1RN` rescue (`-25.0%` at `seed=42`) did **not** reach significance across 5 seeds due to bimodal mode-switching (`3/5` suppressed seeds `+0.95–0.99`, `2/5` full-storm seeds `+1.29–1.30`; mean `-8.0%`, Welch $p = 0.331$; triple-storm `IFNG+IL15+IL1B+IL1RN` vs `IFNG+IL15+IL1B` mean `-17.8%`, $p = 0.255$, `1/5` seed cytotoxic). Accordingly, **anakinra / IL-1R1 blockade remains an untested human-biology hypothesis requiring ex-vivo validation, not a replicated CellGemma combinatorial rescue.**

### Finding D — Direct `IL4` Suppression on Patient PBMCs Explains Dupilumab-Induced Vitiligo (*Combinatorial `IL22`/`IL4` Storm Rescues Retracted*)
* **Retained single-cytokine finding (in-distribution):** On real progressive vitiligo patient PBMCs (`GSE231794` `PV1`–`PV5`, 76,256 cells), single-agent `IL4` directly suppressed `-IRF1`, `-B2M`, `-HLA-C`, and `TRM Cyto LFC = -0.2759`, aligning with the **`IL4R - IL21R` GWAS locus ($p = 9\times 10^{-9}$)** and systematic clinical reviews of dupilumab (anti-IL-4R$\alpha$) unmasking vitiligo (`pubmed:42973098`, `pubmed:40251869`).
* **Retracted under V4 audit:** Single-seed combinatorial storm reductions for `IFNG+IL15+IL22` (`-18.3%`) and `IFNG+IL15+IL4` (`-15.8%`) did not replicate across 5 seeds (`+0.8%`, $p = 0.89$ and `-0.3%`, $p = 0.94$), and `IFNG+IL15+IL4` raised $\Delta S_{\text{TRM}}$ (`+0.0830`, $p = 0.051$).

---

## 3. Three Prioritized Multi-Pillar Preclinical Regimens (Re-Ranked Post-V4)

All three combinations remain **computational / multi-omics hypotheses** requiring wet-lab confirmation before human evaluation:

| Priority | Proposed Regimen | Biological Axes Covered | Supporting Evidence Layers (Highest Rung) | Recommended Preclinical Falsification Assay |
|---|---|---|---|---|
| **1 (Refractory Body / Acral Triad — Strongest Multi-Rung Anchor)** | **Topical Ruxolitinib** (`JAK1/2`) **+ Topical Roflumilast** (`PDE4B`) **+ NB-UVB / Afamelanotide** (`McSC`) | Pillar 1 (`IFNG`/`IL15`/`IL12` JAK1/2) **+** Pillar 3 (exploratory `PDE4B` cAMP block) **+** Pillar 2 (`MITF`/`TYR`/`EDNRB` bulge mobilization) | `perturbation_in_vitro` (`pubmed:39182565`, `pubmed:37069030`, `GSE272551`) + `association` (`GSE150954`; exploratory `GSE256271` `n=4` FFPE zero-inflation caveat) + `NCT05247489` / `PMID 41386328` (open-label Rux+NB-UVB add-on anchor) + GNN Pair Matrix | 3D pigmented human skin equivalent (`MEL-300-B`) + autologous $\text{CD8}^+$ T cells under `IFNG+IL15`: measure `MITF`/`TYR` melanin index & Bliss synergy vs. each monotherapy |
| **2 (Escape-Proof Immune Durability — $\gamma_c$ + `TYK2` Closure)** | **Convergent `JAK3/TEC` (`ritlecitinib`) or Dual `TYK2/JAK1` (`brepocitinib`/`cerdulatinib`)** **+ Topical PDE4i** (`roflumilast`/`crisaborole`) | Closes all 4 $\gamma_c$ drivers (`IL15`, `IL7`, `IL2`, `IL21`) and/or `TYK2`-axis drivers (`IL12A/B`, `IL27`, `IFNA2`/`IFNB1`) **+** Pillar 3 `PDE4B` barrier | `human_genetics` (`IL2RA` $p=7\times 10^{-27}$, `IL4R-IL21R` $p=9\times 10^{-9}$) + `GSE298871` (`IL7R` 13.9× on $T_{\text{RM}}$) + `GSE311770` + `pubmed:37777018` + Gate-2A-validated CellGemma Axis 3A + GNN Reranker | Ex-vivo vitiligo skin explants & sorted $T_{\text{RM}}$ under saturating anti-IL-15 ± physiological `IL7` (`1–10 ng/mL`) or `IL12+IL27+IFNA2`: measure $T_{\text{RM}}$ survival, `CXCL9/10`, and sealed $S_{\text{TRM}}$ |
| **3 (Exploratory Innate-Adaptive Reset — Human-Tissue Grounded)** | **Ritlecitinib** (`JAK3/TEC`) **+ Anakinra / Tranilast** (`IL-1R1` / inflammasome `IL-1beta` blockade) | Closes $\gamma_c$ survival (`IL15`/`IL7`/`IL2`/`IL21`) **+** perilesional `NLRP1`/`NLRP3`/`IL1B` melanocyte-killing axis (`35.1×` Langerhans) | `perturbation_in_vitro` (`pubmed:32754591`) + `human_genetics` (`IL1RAPL1` $p=7\times 10^{-10}$) + `association` (`pubmed:24734946`, `pubmed:28082234`, `GSE298871`, `GSE311770`) + tight 5-seed CellGemma `IFNG+IL15+IL1B` amplification *(CellGemma `IL1RN` rescue downgraded to bimodal trend, $p = 0.331$)* | Active-edge human vitiligo skin explants stimulated with `IFNG+IL15+IL1B`: compare JAKi alone vs JAKi + anakinra on `CXCL9/10/11`, sealed $S_{\text{TRM}}$, and cleaved-caspase-3/Melan-A survival |

---

## 4. Explicit Stop Rules & Next Steps

1. **No clinical claims before wet-lab validation:** Each regimen above names a concrete ex-vivo/co-culture falsification test and corresponds to a verified, corpus-checked record in [`curation/mechanisms.json`](../curation/mechanisms.json) (`vitiligo mechanism verify`: 5/5 passing).
2. **Enforced computational stop rules:** We dropped `tahoe` small-molecule drug scoring (Gate 1 FAIL), withheld `jurkat` CRISPRi target rankings (Gate 2B FAIL), retracted `IL22`/`IL4` combinatorial storm rescues (V4 FAIL), and downgraded `IL1RN` combinatorial rescue to a bimodal trend (V4 FAIL).
3. **Immediate non-code bottleneck (`Gate A`):** Share this audited dossier alongside the KOL review pack (`./scripts/review/kol-share-pack.sh`) and the live Space (`https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite`) with translational vitiligo labs.
