# Multi-Evidence Curative Pathway Synthesis for Vitiligo

**The Vitiligo Initiative | Translational Discovery Dossier (v1.0)**  
**Date:** 2026-12-02  
**Status:** Computational hypothesis synthesis for preclinical & clinical collaboration (*not clinical advice or validated efficacy*)  
**Evidence Inputs:**
- Pre-registered CellGemma (`google/cellgemma-e4b`, `decoders/parse/`) PBMC perturbation screens ([Gate 2A PASS](cellgemma-immune-result.md), AUROC `1.000`, $p = 0.0286$; [Screen V3](cellgemma-cure-screen-preregistration.md))
- Human vitiligo lesional skin bulk RNA-seq (`GSE311770`, 105 punch biopsies), suction-blister scRNA-seq (`GSE203262`, 20,550 cells), lineage scRNA-seq (`GSE298871`, 17 skin libraries), NB-UVB non-responder RNA-seq (`GSE256271`), and hair-follicle bulge McSC RNA-seq (`GSE150954`)
- Human vitiligo GWAS Catalog associations (`data/vitiligo.db`, `human_genetics` rung)
- Vitiligo Knowledge Graph (`re-cep/vitiligo-knowledge-graph`), Relational GNN (`re-cep/vitiligo-relational-gnn`), and 2,239 registered/published vitiligo trials

---

## 1. Executive Synthesis: Why Monotherapy Hits a Ceiling

Every major vitiligo monotherapy fails at least one of three biological walls:
1. **Durability wall (34–40% 12-month relapse after stopping JAKi):** Epidermal $\text{CD8}^+ T_{\text{RM}}$ cells survive treatment withdrawal via local survival cytokines.
2. **Escape-pathway redundancy wall:** Single-cytokine blockade (e.g., anti-IL-15 alone) leaves parallel common-$\gamma$-chain (`IL7`, `IL2`, `IL21`), `TYK2`-driven Th1 (`IL12A/B`, `IL27`, Type I IFN), and `NLRP1`/`IL1B` innate amplifiers open.
3. **Body & acral repigmentation ceiling (`T-VASI50` ~13–25%, `H-VASI50` < 8%):** Suppressing autoimmunity does not mobilize follicular melanocyte stem cells (`GSE150954`) or clear the `+9.09 log2FC` `PDE4B` cAMP-hydrolysis barrier found in non-responding lesions (`GSE256271`).

Triangulating our validated in-distribution CellGemma PBMC perturbation atlas (`PREREG-CELLGEMMA-CURE-2026-V3`) with human vitiligo skin omics, GWAS, and the Knowledge Graph yields **four mechanistic findings** and **three concrete, untested multi-pillar regimens** prioritized for preclinical assay validation.

---

## 2. Four Mechanistic Findings from Multi-Evidence Triangulation

### Finding A — `IL1RN` (IL-1 Receptor Antagonist / Anakinra) Is the #1 Combinatorial Rescuer of the `IFNG + IL15` Storm
* **Escape driver (`Axis 3A`):** `IL1B` independently drove `IFN_JAK_MODULE LFC = +0.5324` (`8/16` genes up) and **$\Delta S_{\text{TRM}} = +0.12667$** (3rd highest among 16 tested cytokines).
* **Human vitiligo skin (`GSE298871` & `GSE311770`):** `IL1B` is **35.1× enriched** in epidermal Langerhans / dendritic cells in vitiligo skin, while `IL1R1` (`+0.38 log2FC`), `IL1RAP` (`+0.31 log2FC`), and `IL1RN` (`+0.48 log2FC`) are elevated in lesional biopsies.
* **Human genetics (`human_genetics` rung):** `NLRP1` (an established vitiligo GWAS susceptibility gene) activates caspase-1 processing of pro-IL-1$\beta$ into bioactive `IL1B`.
* **Combinatorial rescue (`Axis 3B`):** Adding `IL1RN` directly onto the live combinatorial `IFNG + IL15` storm (`+1.2640 LFC`, 14/16 up, $\Delta S_{\text{TRM}} = +0.140$) achieved the **#1 attenuation of all 10 tested counter-signals**:
  * Cut the `IFNG + IL15` IFN/JAK storm by **`-25.0%` (`-0.3162 LFC`)**, extinguishing `+CXCL11`, `+IDO1`, and `+ISG15` from the storm.
  * Cut sealed $\Delta S_{\text{TRM}}$ by **`-33.0%` (`-0.04622`)** (`+0.140` → `+0.094`).
  * Top downregulated residuals: **`-S100A9`, `-CCL3`, `-CCL4`, `-IER2`** (the exact keratinocyte/myeloid alarmin + CD8⁺ T-cell chemokine recruitment signature).
  * Directly on progressive vitiligo patient PBMCs (`GSE231794` `PV1`–`PV5`, 76,256 cells), `IL1RN` suppressed `-IRF1`, `-S100A9`, `-CCL3` (`TRM Cyto LFC = -0.0847`).
* **Translational gap:** FDA-approved IL-1 blockers (**anakinra** [recombinant human `IL1RN`], **canakinumab**, **rilonacept**) have virtually no randomized vitiligo clinical trials in the 2,239-trial corpus.

### Finding B — Complete $\gamma_c$-Chain Redundancy Explains Why Anti-IL-15 Monotherapy Faces Escape
* **All four $\gamma_c$-chain cytokines** (`IL15 +1.036`, `IL2 +0.767`, `IL7 +0.674`, `IL21 +0.356`) independently activated `IFN_JAK_MODULE` in human PBMCs.
* **Human vitiligo skin & GWAS corroboration:**
  * **`IL7`** is upregulated **`+0.41 log2FC`** in vitiligo lesional skin (`GSE311770`), and **`IL7R` is `13.9×` enriched** in cutaneous $\text{CD8}^+ T_{\text{RM}}$ (`GSE298871`; `IL2RG` is `19.9×` enriched).
  * **`IL2RA`** carries one of the strongest immune-receptor vitiligo GWAS signals (**$p = 7.0 \times 10^{-27}$**, OR `1.30`, `24.0×` enriched in cutaneous Tregs) — and directly on progressive vitiligo PBMCs (`PV1`–`PV5`), unselective `IL2` triggered a strong `+0.8286` IFN/JAK burst (`+CXCL9`, `+CXCL10`, `+STAT1`, `+GBP1`, $\Delta S_{\text{TRM}} = +0.074$), cautioning against non-Treg-selective IL-2 dosing in active disease.
  * **`IL21R`** sits at the **`IL4R - IL21R`** human vitiligo GWAS locus (**$p = 9.0 \times 10^{-9}$**, OR `0.838`).
* **Implication for durability trials (`IBI3013`, `AMG 714`):** Blocking `IL15` alone leaves `IL7`/`IL7R` (`13.9×` on $T_{\text{RM}}$) and `IL21` open. Closing the shared downstream bottleneck (`JAK3/TEC` via **ritlecitinib**, `JAK1/3`, or dual `IL-15 + IL-7R` blockade) shuts down all four $\gamma_c$ survival signals at once.

### Finding C — `TYK2`-Driven Th1 Inducers (`IL12A/B`, `IL27`, Type I IFNs) Form an Upper-Tier Bypass Around Selective JAK1/JAK3 Blockade
* **`IL12A` (`+1.281`, #1 overall)**, **`IL27` (`+0.959`)**, **`IFNB1` (`+0.881`)**, **`IFNA2` (`+0.850`)**, and **`IL12B` (`+0.838`, $\Delta S_{\text{TRM}} = +0.159$)** all drove maximal `IFN_JAK_MODULE` activation via **`TYK2` / `JAK2`**.
* **Negative clinical calibration confirms model specificity:** **`IL17A` (`+0.041`, rank #14/16)**, **`IL18` (`-0.009`, #15/16)**, and **`TNF` (`-0.057`, #16/16, `0/16` hits)** showed no IFN/JAK induction — matching the real-world clinical failures of anti-IL-17A (`secukinumab`) and anti-TNF (`etanercept`/`infliximab`) in vitiligo trials.

### Finding D — `IL4` and `IL22` Reveal Dual Counter-Regulatory & Barrier-Protective Axes
* **`IL22`** was the **#2 combinatorial rescuer** of `IFNG + IL15` (`-18.3%` IFN/JAK storm, `-0.04878` $\Delta S_{\text{TRM}}$, `-34.9%`), stripping `+CXCL11` and `+IDO1` and suppressing `-S100A8`.
* **`IL4`** was the **#1 direct IFN/JAK suppressor on progressive vitiligo patient PBMCs (`PV1`–`PV5`)** (`-0.1318`, `-IRF1`, `-B2M`, `-HLA-C`, `TRM Cyto LFC = -0.2759`, `-S100A9`, `-S100A8`) and cut the `IFNG + IL15` storm by `-15.8%`, directly explaining the **`IL4R - IL21R` GWAS protective signal ($p = 9\times 10^{-9}$)** and clinical reports of dupilumab (anti-IL-4R$\alpha$) unmasking vitiligo. However, `IFNG+IL15+IL4` raised $\Delta S_{\text{TRM}}$ (`+0.129`), arguing for preserving physiological IL-4R signaling rather than administering systemic IL-4.

---

## 3. Three Prioritized Multi-Pillar Preclinical Regimens (Untested in Vitiligo RCTs)

All three combinations remain **computational hypotheses (below `perturbation_in_vitro` for CellGemma/GNN links)** requiring wet-lab confirmation before human evaluation:

| Priority | Proposed Regimen | Biological Axes Covered | Supporting Evidence Layers | Recommended Preclinical Falsification Assay |
|---|---|---|---|---|
| **1 (Durability / Innate Reset)** | **Ritlecitinib** (`JAK3/TEC`) **+ Anakinra** (`IL1RN` / IL-1R antagonist) *(or Topical Ruxolitinib + IL-1 blockade)* | Closes all 4 $\gamma_c$ escape drivers (`IL15`, `IL7`, `IL2`, `IL21`) **+** cuts the `NLRP1`/`IL1B` (`35.1×` LC) storm amplifier (`-25%` IFN/JAK, `-33%` $\Delta S_{\text{TRM}}$) | CellGemma `parse` V3 (AUROC 1.000 gated) + `GSE298871` (`IL1B` 35.1×, `IL7R` 13.9×) + `GSE311770` + `NLRP1`/`IL2RA` GWAS | Ex-vivo human vitiligo lesional suction-blister / skin explant stimulated with `IFNG+IL15+IL1B`: measure `CXCL9/10`, `S100A9`, `CCL4`, and sealed $S_{\text{TRM}}$ after 7-day withdrawal vs. ritlecitinib alone |
| **2 (Refractory Body / Acral Triad)** | **Topical Ruxolitinib** (`JAK1/2`) **+ Topical Roflumilast** (`PDE4B`) **+ NB-UVB / Afamelanotide** (`McSC`) | Pillar 1 (`IFNG`/`IL15`/`IL12` JAK1/2) **+** Pillar 3 (`+9.09 log2FC` `PDE4B` cAMP block, `4.25×` McSC) **+** Pillar 2 (`MITF`/`TYR`/`EDNRB` bulge mobilization) | GNN Pair Matrix + `GSE256271` (`PDE4B` +9.09) + `GSE272551` (human MEL-300-B PDE4i melanization) + `NCT04052425` (Rux+NB-UVB clinical anchor) | 3D pigmented human skin equivalent (`MEL-300-B`) + autologous $\text{CD8}^+$ T cells under `IFNG+IL15`: measure `MITF`/`TYR` melanin index & Bliss synergy vs. each monotherapy |
| **3 (TYK2 / Type I IFN Escape Closure)** | **Dual `TYK2/JAK1` inhibitor** (e.g., brepocitinib / cerdulatinib) **+ Topical PDE4i** (`roflumilast` / `crisaborole`) | Closes the `IL12A/B` (`+1.28`/`+0.84`), `IL27` (`+0.96`), and `IFNA2/IFNB1` (`+0.85`/`+0.88`) `TYK2`-dependent escape cluster **+** Pillar 3 `PDE4B` barrier | CellGemma `parse` Axis 3A + GNN Stage-2 reranker (`cerdulatinib` #16, `roflumilast` #19) + `GSE256271` | Human vitiligo PBMC + keratinocyte co-culture stimulated with `IL12 + IL27 + IFNA2`: compare `CXCL9/10` + $S_{\text{TRM}}$ suppression vs. selective `JAK1` monotherapy |

---

## 4. Explicit Stop Rules & Next Steps

1. **No clinical claims before wet-lab validation:** Each regimen above names a concrete ex-vivo/co-culture falsification test; if adding `IL1RN` (anakinra) fails to reduce `CXCL9/10` or $S_{\text{TRM}}$ beyond ritlecitinib alone in `IFNG+IL15+IL1B`-stimulated human skin/PBMCs, Regimen 1 is dropped and the negative result recorded.
2. **Immediate non-code bottleneck (`Gate A`):** Share this dossier alongside the KOL review pack (`./scripts/review/kol-share-pack.sh`) and the live Space (`https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery`) with translational vitiligo labs (e.g., UMass/MGH Harris Lab for $T_{\text{RM}}$/IL-15 durability assays; UC Irvine Shiu Lab for epidermal/follicular repigmentation assays).
