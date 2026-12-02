# Pre-Registration: Vitiligo Cytokine Escape-Driver & Combinatorial `IFNG+IL15` Rescue Screen

**The Vitiligo Initiative | Outcome 3 (Durability) & Outcome 2 (Repigmentation) — Curative Pathway Synthesis**  
**Document ID:** `PREREG-CELLGEMMA-CURE-2026-V3`  
**Status:** Pre-Registered (locked prior to running Screen 3A / 3B `google/cellgemma-e4b` inference)  
**Date:** 2026-12-02  
**Validated Foundation Modality:** `google/cellgemma-e4b` (`decoders/parse/` PBMC cytokines — passed Gate 2A with AUROC `1.000`, $p = 0.0286$ on `IFN_JAK_MODULE` and sealed $\Delta S_{\text{TRM}}$; [`docs/cellgemma-immune-result.md`](cellgemma-immune-result.md))

---

## 1. Core Translational Questions

Current JAK inhibitors halt inflammation during continuous dosing, yet **34–40% of vitiligo patients relapse within 12 months of withdrawal** due to persistent epidermal $\text{CD8}^+ T_{\text{RM}}$ memory anchored by keratinocyte IL-15. Meanwhile, anti-IL-15 monotherapy (`AMG 714` / `IBI3013`) targets a single cytokine axis.

Using **exclusively the Gate-2A-validated `decoders/parse/` human PBMC modality** of `google/cellgemma-e4b`, triangulated against human vitiligo lesional skin (`GSE311770` 105 biopsies, `GSE203262` scRNA-seq, `GSE298871` cell-type enrichments, `GSE256271` NB-UVB non-responders), human GWAS (`vitiligo.db`), our 18,308-entity Knowledge Graph, and 2,239 vitiligo clinical trials, this study asks two pre-registered questions:

1. **Axis 3A — Relapse / Escape Driver Map:** Beyond `IFNG` and `IL15`, which common-$\gamma$-chain ($\gamma_c$), Type I/III interferon, or innate cytokines redundantly activate the pathogenic `IFN_JAK_MODULE` (`CXCL9`, `CXCL10`, `CXCL11`, `STAT1`, `IDO1`, `HLA-A/B/C`) and sealed $S_{\text{TRM}}$ signature in human PBMCs — representing potential bypass mechanisms for anti-IL-15 or selective JAK1 monotherapy?
2. **Axis 3B — Combinatorial `IFNG + IL15` Counter-Reprogramming / Rescue Screen:** When healthy human PBMCs (`GSE231794` `HC1`–`HC3`) are driven into an active vitiligo storm by combinatorial `IFNG + IL15` (measured in Gate 2A at `IFN/JAK LFC = +1.2640`, 14/16 genes up, $\Delta S_{\text{TRM}} = +0.140$), which counter-regulatory or tolerogenic cytokine signals (`X`) measurably **attenuate** the storm (`IFNG + IL15 + X` vs. `IFNG + IL15`), and how do the top counter-signals act directly on real progressive vitiligo patient PBMCs (`GSE231794` `PV1`–`PV5`, 76,256 cells)?

**Causal-ladder discipline:** All CellGemma perturbation readouts remain **below `perturbation_in_vitro`**. Triangulation against human vitiligo GWAS reaches `human_genetics`, and lesional skin transcriptomics sits at `association`. Every candidate pathway/combination requires wet-lab co-culture/explant validation before clinical translation.

---

## 2. Pre-Registered Perturbation Panels (`decoders/parse/`)

### Axis 3A — Escape-Driver Panel on `gse231794_hc_pbmc_all` (16 cytokines: 4 cached + 12 new)
* **Already cached from Gate 2A (4):** `IFNG`, `IL15`, `IFNB1`, `TNF`
* **New escape candidates (12):**
  * $\gamma_c$-chain / $T_{\text{RM}}$ survival family: `IL7`, `IL2`, `IL21`
  * Th1 / IL-12-superfamily / IFN-$\gamma$ inducers: `IL12A`, `IL12B`, `IL18`, `IL27`
  * Type I / III interferons: `IFNA2`, `IFNL1`
  * Innate / Th17 inflammatory comparators: `IL1B`, `IL6`, `IL17A`
* **Classification rule (locked):**
  * **High-Potency Escape Driver:** `IFN_JAK_MODULE mean LFC >= +0.50` AND `>= 6` `+` module hits (or `>= +0.05` $\Delta S_{\text{TRM}}$ with `>= 4` `+` IFN hits).
  * **Moderate Amplifier:** `IFN_JAK_MODULE mean LFC` in `[+0.20, +0.50)`.
  * **Minimal / Non-Driver:** `IFN_JAK_MODULE mean LFC < +0.20`.

### Axis 3B — Combinatorial `IFNG + IL15` Rescue & Progressive-Vitiligo Reprogramming Panel
* **Part 1 — Combinatorial Storm Rescue (`IFNG + IL15 + X` vs. cached `IFNG + IL15` on `gse231794_hc_pbmc_all`, 10 perturbations):**
  `IL10`, `IL4`, `IL13`, `TGFB1`, `IL1RN`, `TSLP`, `IL33`, `IL22`, `CSF2`, `TNF`
* **Rescue metric (locked):**
  $$\Delta_{\text{rescue}}^{\text{IFN}}(X) = \text{LFC}_{\text{IFN/JAK}}(\text{IFNG+IL15+}X) - \text{LFC}_{\text{IFN/JAK}}(\text{IFNG+IL15})$$
  $$\Delta_{\text{rescue}}^{\text{TRM}}(X) = \Delta S_{\text{TRM}}(\text{IFNG+IL15+}X) - \Delta S_{\text{TRM}}(\text{IFNG+IL15})$$
  Negative values denote active attenuation of the `IFNG + IL15` vitiligo storm; positive values denote exacerbation.
  * **Meaningful In-Silico Rescue Bar:** $\Delta_{\text{rescue}}^{\text{IFN}}(X) \le -0.15$ (at least ~12% suppression of the `+1.264` storm) OR $\Delta_{\text{rescue}}^{\text{TRM}}(X) \le -0.03$ without inducing cytotoxic effector genes (`GZMB`, `PRF1`).
* **Part 2 — Direct Progressive-Vitiligo Patient PBMC Reprogramming (`gse231794_pv_pbmc_all`, 76,256 cells across `PV1`–`PV5`, 6 perturbations):**
  `IL10`, `IL4`, `IL13`, `TGFB1`, `IL1RN`, `IL2`

---

## 3. Multi-Evidence Triangulation Rules

Each cytokine ligand and its cognate receptor subunits (mapped in code) are automatically cross-referenced against:
1. **Human lesional skin RNA-seq (`GSE311770`, 105 1mm biopsies: 51 lesional vs. 31 healthy):** measured `log2FC` of ligand + receptor(s).
2. **Human skin scRNA-seq cell-type enrichment (`GSE298871`, `exports/hf_space/genes.json`):** enrichment in cutaneous $T_{\text{RM}}$, Treg, McSC, and keratinocytes.
3. **Human vitiligo GWAS (`data/vitiligo.db` `genetic_associations`):** minimum GWAS $p$-value and odds ratio across the ligand + receptor axis (`human_genetics` causal rung).
4. **Knowledge Graph drugs & clinical trials (`data/vitiligo.db`):** approved / clinical-stage modulators (`DRUG` edges) and count of registered vitiligo trials testing agents on that axis.

---

## 4. Inference Settings

Exact `google/cellgemma-e4b` prompt format (`PREAMBLE`, `<bos><|turn>user\n...`, `add_special_tokens=False`), `decoders/parse/`, `do_sample=True`, `temperature=0.7`, `seed=42`, `max_new_tokens=512`, `batch_size=2` on Apple M3 Pro MPS (`bfloat16`), with immediate SHA-256 disk caching (`data/cache/cellgemma/predictions/`).
