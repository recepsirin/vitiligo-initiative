# Pre-Registration: Multi-Seed Statistical Robustness, Triple-Storm (`IFNG+IL15+IL1B`) Rescue, and Dual-Rescue Synergy Validation

**The Vitiligo Initiative | Outcome 3 (Durability) — Curative Pathway Synthesis Statistical Audit**  
**Document ID:** `PREREG-CELLGEMMA-ROBUSTNESS-2026-V4`  
**Status:** Pre-Registered (locked prior to running multi-seed `google/cellgemma-e4b` inference)  
**Date:** 2026-12-02  
**Validated Foundation Modality:** `google/cellgemma-e4b` (`decoders/parse/` PBMC cytokines — passed Gate 2A with AUROC `1.000`, $p = 0.0286$; [`docs/cellgemma-immune-result.md`](cellgemma-immune-result.md))

---

## 1. Motivation & Epistemic Standard

Screen V3 (`PREREG-CELLGEMMA-CURE-2026-V3`, [`docs/vitiligo-cure-pathway-synthesis.md`](vitiligo-cure-pathway-synthesis.md)) identified three combinatorial rescuers of the `IFNG+IL15` vitiligo storm on healthy human PBMCs (`GSE231794` `HC1`–`HC3`, `decoders/parse/`):

- **`IFNG+IL15+IL1RN` (IL-1RA / anakinra):** `-25.0%` IFN/JAK storm reduction (`-0.3162` LFC), `-33.0%` $\Delta S_{\text{TRM}}$ (`-0.04622`)
- **`IFNG+IL15+IL22`:** `-18.3%` IFN/JAK storm reduction (`-0.2313` LFC), `-34.9%` $\Delta S_{\text{TRM}}$ (`-0.04878`)
- **`IFNG+IL15+IL4`:** `-15.8%` IFN/JAK storm reduction (`-0.1999` LFC)

However, Screen V3 used a **single stochastic decoding draw** (`seed=42`, `temperature=0.7`). Because CellGemma Stage-1 generation is stochastic (`do_sample=True`), a single draw cannot distinguish reproducible perturbation biology from sampling variance. Moreover, V3 did not directly test three critical translational questions:

1. **Multi-seed reproducibility:** Do `IL1RN`, `IL22`, and `IL4` rescues replicate across **5 independent stochastic seeds** with tight 95% confidence intervals and statistical significance ($p < 0.05$)?
2. **Triple-storm (`IFNG+IL15+IL1B`) mechanistic rescue (direct *in silico* test of Regimen 1):** In human vitiligo skin (`GSE298871`), Langerhans cells are enriched `35.1x` for `IL1B`, and V3 ranked `IL1B` as a high-potency escape driver (`+0.5324` IFN/JAK LFC, $\Delta S_{\text{TRM}} = +0.1267$). Does `IL1RN` still rescue the storm when exogenous `IL1B` is explicitly co-present (`IFNG+IL15+IL1B+IL1RN` vs. `IFNG+IL15+IL1B`)?
3. **Dual-rescue synergy & specificity:** Does combining the top two non-overlapping rescuers (`IFNG+IL15+IL1RN+IL22`) produce additive or synergistic suppression beyond either single agent, while a pro-inflammatory $\gamma_c$ comparator (`IFNG+IL15+IL7`) fails to rescue?

**Causal-ladder discipline:** All CellGemma perturbation metrics remain **in silico (below `perturbation_in_vitro`)**. Passing multi-seed robustness confirms computational stability — not wet-lab or clinical efficacy.

---

## 2. Locked Experimental Design (`decoders/parse/`)

- **Baseline:** `gse231794_hc_pbmc_all` (healthy human PBMCs, `HC1`–`HC3`, 59,000 cells, `GSE231794`).
- **Independent Seeds ($N = 5$ per arm):** `42, 101, 202, 303, 404` (`do_sample=True`, `temperature=0.7`, `max_new_tokens=512`, `batch_size=2`). Cached `seed=42` runs from Screen V3 are reused identically for the 4 overlapping arms (`IFNG+IL15`, `IFNG+IL15+IL1RN`, `IFNG+IL15+IL22`, `IFNG+IL15+IL4`), yielding 40 total evaluations (4 cached + 36 new draws).
- **8 Pre-Registered Arms:**

| Arm | Cytokine Prompt | Role |
|---|---|---|
| `IFNG+IL15` | `IFNG`, `IL15` | Active vitiligo storm baseline |
| `IFNG+IL15+IL1RN` | `IFNG`, `IL15`, `IL1RN` | Primary Regimen 1 single rescuer (IL-1RA / anakinra) |
| `IFNG+IL15+IL22` | `IFNG`, `IL15`, `IL22` | Secondary barrier/epithelial rescuer (IL-22) |
| `IFNG+IL15+IL4` | `IFNG`, `IL15`, `IL4` | Type-2 STAT6 brake comparator (IL-4) |
| `IFNG+IL15+IL1RN+IL22` | `IFNG`, `IL15`, `IL1RN`, `IL22` | Dual-rescue additivity / synergy test |
| `IFNG+IL15+IL1B` | `IFNG`, `IL15`, `IL1B` | Triple vitiligo storm (Th1 + $\gamma_c$ + Langerhans IL-1$\beta$) |
| `IFNG+IL15+IL1B+IL1RN` | `IFNG`, `IL15`, `IL1B`, `IL1RN` | Direct IL-1RA rescue of the `IL1B`-amplified triple storm |
| `IFNG+IL15+IL7` | `IFNG`, `IL15`, `IL7` | $\gamma_c$-chain escape co-stimulation / specificity negative control |

---

## 3. Pre-Registered Endpoints, Statistics & Stop / Downgrade Rules

### Endpoints (computed identically per seed via `score_immune_prediction`)
1. `IFN_JAK_MODULE` mean `log2FC` (16 genes) and `+` hit count (`n_up_hits`).
2. Sealed $\Delta S_{\text{TRM}}$ (`src/vitiligo/models/trm_score.py`).
3. `TRM_CYTOTOXIC_MODULE` mean `log2FC` and binary safety check: **zero seeds** induce `+GZMB` or `+PRF1`.
4. **Gene-level stability frequency ($k / 5$ seeds)** across key vitiligo effectors (`+CXCL9`, `+CXCL10`, `+CXCL11`, `+IDO1`, `+ISG15`, `+STAT1`, `+GBP1`, `-S100A9`, `-CCL3`, `-CCL4`).

### Statistical Estimators
- For every arm: mean, sample SD ($ddof=1$), and 95% Student-$t$ confidence interval ($df = N - 1 = 4$).
- For every pairwise contrast (each arm vs. `IFNG+IL15`, `IFNG+IL15+IL1B+IL1RN` vs. `IFNG+IL15+IL1B`, and `IFNG+IL15+IL1RN+IL22` vs. best single rescuer):
  - Mean difference $\Delta$ and percent reduction relative to reference arm mean.
  - Two-sided **Welch's $t$-test** $p$-value (`scipy.stats.ttest_ind(..., equal_var=False)`).
  - Exact two-sided **Mann-Whitney $U$** $p$-value (`scipy.stats.mannwhitneyu(..., method="exact")`).

### Locked Hypotheses & Decision Rules

1. **H1 — Multi-Seed Single-Rescuer Replication (`IL1RN`, `IL22`, `IL4` vs. `IFNG+IL15`):**
   - **PASS (`REPLICATED`):** Mean $\Delta_{\text{IFN}} \le -0.15$ OR mean $\Delta_{\text{TRM}} \le -0.03$, AND two-sided Welch's $p < 0.05$ on that passing endpoint, AND `0/5` seeds induce `+GZMB`/`+PRF1`.
   - **STOP / DOWNGRADE RULE:** Any rescuer that fails H1 (including `IL1RN`) **must be downgraded** from "statistically robust in-silico rescuer" to "unreplicated single-seed signal" in all reports, synthesis docs, and the static Hugging Face Space.
2. **H2 — Triple-Storm Rescue (`IFNG+IL15+IL1B+IL1RN` vs. `IFNG+IL15+IL1B`):**
   - **PASS (`TRIPLE_STORM_RESCUED`):** Mean $\Delta_{\text{IFN}} \le -0.15$ (or mean $\Delta_{\text{TRM}} \le -0.03$) with Welch's $p < 0.05$ and `0/5` cytotoxic inductions.
   - **FAIL:** If `IL1RN` cannot rescue when `IL1B` is explicitly present, record honestly as a boundary condition on Regimen 1's mechanism.
3. **H3 — Dual Rescue Synergy (`IFNG+IL15+IL1RN+IL22` vs. single agents):**
   - Compute additive excess: $\text{Excess} = \Delta_{\text{IFN}}(\text{IL1RN+IL22}) - [\Delta_{\text{IFN}}(\text{IL1RN}) + \Delta_{\text{IFN}}(\text{IL22})]$.
   - **SYNERGISTIC:** Dual mean beats best single agent with Welch's $p < 0.05$ and $\text{Excess} < -0.05$.
   - **IMPROVED_ADDITIVE:** Dual mean beats best single agent by $\ge 0.05$ LFC (more negative $\Delta_{\text{IFN}}$).
   - **REDUNDANT_CEILING:** Dual mean is within $\pm 0.05$ LFC of the best single agent.
   - **ANTAGONISTIC:** Dual mean is worse than the best single agent by $> 0.05$ LFC.
4. **H4 — Specificity Control (`IFNG+IL15+IL7` vs. `IFNG+IL15`):**
   - **PASS (`SPECIFIC`):** `IFNG+IL15+IL7` does **not** meet the rescue bar (mean $\Delta_{\text{IFN}} > -0.15$). If `IL7` unexpectedly rescues the storm by $\ge 0.15$ LFC with $p < 0.05$, flag a prompt-dilution artifact across all 3-cytokine prompts and halt combinatorial rescue claims.
