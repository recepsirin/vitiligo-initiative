# Zero-Leakage Frozen-Cutoff Temporal Backtest of the Vitiligo Relational GNN

**Status:** Retrospective frozen-cutoff temporal audit (`study_design: retrospective_frozen_temporal_backtest`; causal ladder tier strictly below `perturbation_in_vitro`)  
**Machine-readable ledger:** [`docs/gnn-temporal-backtest.json`](gnn-temporal-backtest.json)  
**Reproducibility script:** [`scripts/model/run_temporal_gnn_backtest.py`](../scripts/model/run_temporal_gnn_backtest.py) (`src/vitiligo/gnn/temporal_backtest.py`)  
**License:** Apache-2.0

![Zero-Leakage Frozen-Cutoff Temporal Backtest of the Vitiligo Relational GNN](figures/methods/fig18_gnn_temporal_backtest.svg)

---

## 1. Executive Summary (Honest Empirical Verdict)

Random-split knowledge-graph link prediction metrics (`RelationalGNN` test filtered MRR `0.1051`, `TREATS` MRR `0.4823`) **do not prove prospective clinical drug-discovery utility**, because random splits allow a model to memorize hub degree and cross-predicate edges (`TESTED_IN`, `CHANGES`, `CAUSES`) attached to drugs already in vitiligo clinical trials.

To test whether the Vitiligo Relational GNN (`RGAT + ComplEx`, matching production training hyperparameters in `src/vitiligo/gnn/train.py`) genuinely forecasts **strictly unseen future human vitiligo clinical-trial entrants**, we constructed a zero-leakage frozen-cutoff temporal benchmark at **`<= 2020`** (primary, `n = 8` unseen 2021–2026 trial entrants among `234` untested mechanistic drugs), **`<= 2022`** (sensitivity, `n = 5` unseen 2023–2026 entrants among `246` untested drugs), and **Leave-Upadacitinib-Out `<= 2020`** (masking FDA-approved `upadacitinib` / `ABT-494` from all vitiligo links). Every cutoff was benchmarked head-to-head against a zero-neural **2-hop shared-target Adamic-Adar** baseline and a **node-degree hub** confounder control, with `10,000`-resample stratified bootstrap 95% CIs and exact permutation p-values.

**Three core findings emerge:**

1. **Pure structure-only frozen `RGAT+ComplEx` (`node_features=None`) does not outperform deterministic 2-hop target overlap or node-degree popularity on strictly unseen future clinical trials.**
   - **Primary cutoff `<= 2020` (`n = 8 / 234` future trial entrants):** Frozen 3-seed GNN achieves AUROC **`0.576`** (`95% CI [0.373, 0.771]`, one-sided permutation `p = 0.236`, Hedges' `g = +0.233`, median percentile `57.0%`, per-seed AUROC `[0.434, 0.490, 0.693]`), trailing zero-neural **2-hop Adamic-Adar** (**AUROC `0.638`**, `[0.431, 0.821]`, `p = 0.0935`, `g = +0.374`, median percentile **`75.0%`**) and matching **node-degree hub** (**AUROC `0.573`**, `p = 0.239`, **AUPR `0.189` / `5.53x`**, **Top-20 `3/8` / `4.39x`, `p = 0.0228`**).
   - **Broader post-2020 vitiligo mentions (`n = 66 / 234`):** 2-hop Adamic-Adar achieves statistically significant separation (**AUROC `0.604`**, `[0.526, 0.684]`, **`p = 0.0067`**), whereas the frozen GNN is indistinguishable from chance (**AUROC `0.518`**, `[0.438, 0.601]`, `p = 0.335`).
   - **Sensitivity cutoff `<= 2022` (`n = 5 / 246` future trial entrants):** Frozen GNN AUROC **`0.593`** (`[0.446, 0.759]`, `p = 0.246`) again trails both **2-hop Adamic-Adar** (**`0.626`**, `p = 0.171`, AUPR `6.12x`) and **node-degree hub** (**`0.660`**, `p = 0.109`, AUPR `17.46x`).
2. **Leave-Upadacitinib-Out exposes a severe hub-degree confounder trap.**
   - With all `upadacitinib` / `ABT-494` vitiligo clinical, VASI outcome, and vitiligo-trial AE edges removed at `<= 2020`, the frozen GNN ranks FDA-approved `upadacitinib` **`#5 / 235` (`98.3rd` percentile)** and 2-hop target overlap ranks it **`#13 / 235` (`94.9th` percentile)**.
   - However, the blind **node-degree hub baseline ranks `upadacitinib` `#1 / 235` (`100.0th` percentile)** purely because `upadacitinib` already carried 1,143 non-vitiligo clinical-trial adverse-event and autoimmune edges (`RA`, `Atopic Dermatitis`, `Alopecia Areata`, `Psoriasis`) by 2020. Reporting Leave-One-Drug-Out GNN ranks without a hub-degree control creates an illusion of disease-specific forecasting.
3. **Cold-start and novel-mechanism entrants bound what any static KG can predict.**
   - Four post-2020 clinical-trial drugs (`anifrolumab`, `ivarmacitinib`, `pioglitazone`, `tanshinone`) had **0 pre-2021 mechanistic target edges** in the KG and are disclosed separately as cold-start exclusions rather than quietly dropped.
   - Among evaluable entrants, drugs sharing established pre-2021 targets (`deucravacitinib`, `abrocitinib`, `povorcitinib`, `beclomethasone`, `desoximetasone`) are already placed in the top quartile by deterministic 2-hop overlap (median `75.0th` percentile), whereas mechanism-novel entrants (`fluoxetine` via `SLC6A4`, `trimeprazine` via `HRH1`, `roflumilast` via `PDE4B/C/D`) rank near or below chance before those pathways enter the KG.

---

## 2. Four Hidden Leakage Traps Audited & Programmatically Eliminated

Naive temporal edge splitting (`edge_year <= cutoff`) leaks future clinical trial identity through four subtle channels discovered during construction of this audit:

| Leakage channel | Concrete trap uncovered in `data/vitiligo.db` | Programmatic safeguard in `temporal_backtest.py` |
|---|---|---|
| **1. Investigational code-name aliases** | `INCB054707` entered Phase 2b vitiligo trial `NCT04818346` in **2021** prior to INN `povorcitinib` Phase 3 (`2023`), leaving `povorcitinib` looking unseen at `<= 2022` | Canonicalizes code names (`INCB054707->povorcitinib`, `ABT-494->upadacitinib`, `BMS-986165->deucravacitinib`, `PF-06651600->ritlecitinib`, `SHR0302/ARQ-252->ivarmacitinib`, `INCB018424->ruxolitinib`, `TAK-279->zasocitinib`) before cutoff filtering |
| **2. Vitiligo outcome & trial-AE edges** | `povorcitinib --[CHANGES]--> T-VASI50` (`2021`) and `upadacitinib --[CHANGES]--> F-VASI50/F-VASI75` + `ctgov:NCT04927975` adverse-event edges survive if only `TREATS`/`TESTED_IN` are masked | Resolves evidence items individually; masks all `DISEASE=Vitiligo` (any predicate), vitiligo `TRIAL`, vitiligo `OUTCOME` (`VASI`/`Repigmentation`/`VES`/`VIDA`), and vitiligo-trial-sourced `CHANGES` edges |
| **3. Undated clinical priors** | `OpenTargets` (`2026` snapshot) and undated `ICTRP` `TREATS`/`TESTED_IN` edges lack publication years and would survive a naive `year is None` pass-through | Drops **all** undated edges with clinical predicates (`TREATS`, `TESTED_IN`, `INVESTIGATES`); permits undated edges **only** for timeless non-clinical pharmacology/biology (`chembl`, `drugcentral`, `wikipathways`, `go`, `cell_ontology`, `gwas`) |
| **4. Post-cutoff multimodal node features** | Production `node_features` include `biomedbert-silver-gold` (trained on 2026 corpus) and 2025–2026 human RNA-seq (`GSE311770`, `GSE344141`) | Sets **`node_features = None`** across all frozen training and scoring runs (`node_features_masked_zero_leakage = true`) |

Every frozen graph build executes a hard runtime assertion verifying **`verified_clinical_leakage_edges == 0`** across all four classes before a single training epoch starts.

---

## 3. Complete Head-to-Head Benchmark Results

### 3.1 Primary Cutoff `<= 2020` (`64,221 / 95,238` edges retained; `0` leaked edges; `234` untested mechanistic drugs)

| Evaluation task | Method | `n` pos | AUROC (95% CI) | Hedges' `g` | Perm `p` (1-sided) | AUPR (lift) | Top-20 (`p`) | Top-50 (`p`) | Med Pct |
|---|---|---:|---|---:|---:|---|---:|---:|---:|
| **Future clinical trials (`2021–2026`)** | Frozen GNN (3-seed RGAT+ComplEx) | 8 | `0.576` `[0.373, 0.771]` | `+0.233` | `0.2359` | `0.055` (`1.61x`) | `1/8` (`0.516`) | `3/8` (`0.231`) | `57.0%` |
| **Future clinical trials (`2021–2026`)** | **2-Hop Shared Target (Adamic-Adar)** | 8 | **`0.638`** `[0.431, 0.821]` | `+0.374` | `0.0935` | `0.073` (`2.12x`) | `1/8` (`0.516`) | `2/8` (`0.539`) | **`75.0%`** |
| **Future clinical trials (`2021–2026`)** | Node-Degree Hub (`log1p(deg)`) | 8 | `0.573` `[0.330, 0.823]` | `+1.041` | `0.2389` | **`0.189` (`5.53x`)** | **`3/8` (`0.023`)** | `3/8` (`0.231`) | `57.5%` |
| **All post-2020 vitiligo mentions** | Frozen GNN (3-seed RGAT+ComplEx) | 66 | `0.518` `[0.438, 0.601]` | `+0.026` | `0.3346` | `0.285` (`1.01x`) | `5/66` (`0.716`) | `14/66` (`0.579`) | `53.2%` |
| **All post-2020 vitiligo mentions** | **2-Hop Shared Target (Adamic-Adar)** | 66 | **`0.604`** `[0.526, 0.684]` | `+0.204` | **`0.0067`** | `0.353` (`1.25x`) | `6/66` | `15/66` | **`63.2%`** |
| **All post-2020 vitiligo mentions** | Node-Degree Hub (`log1p(deg)`) | 66 | `0.555` `[0.475, 0.636]` | `+0.181` | `0.0918` | `0.387` (`1.37x`) | `5/66` | `15/66` | `57.0%` |

*Disclosed cold-start exclusions (`0` pre-2021 mechanistic target edges in KG):* `anifrolumab`, `ivarmacitinib`, `pioglitazone`, `tanshinone`.  
*Frozen GNN per-seed AUROC on future clinical trials:* `0.4336` (seed 42), `0.4895` (seed 101), `0.6930` (seed 202).

### 3.2 Sensitivity Cutoff `<= 2022` (`71,594 / 95,238` edges retained; `0` leaked edges; `246` untested mechanistic drugs)

| Evaluation task | Method | `n` pos | AUROC (95% CI) | Hedges' `g` | Perm `p` (1-sided) | AUPR (lift) | Top-20 | Top-50 | Med Pct |
|---|---|---:|---|---:|---:|---|---:|---:|---:|
| **Future clinical trials (`2023–2026`)** | Frozen GNN (3-seed RGAT+ComplEx) | 5 | `0.593` `[0.446, 0.759]` | `+0.309` | `0.2460` | `0.031` (`1.54x`) | `0/5` | `1/5` | `47.6%` |
| **Future clinical trials (`2023–2026`)** | 2-Hop Shared Target (Adamic-Adar) | 5 | `0.626` `[0.429, 0.831]` | `+0.844` | `0.1709` | `0.124` (`6.12x`) | `1/5` | `1/5` | `59.3%` |
| **Future clinical trials (`2023–2026`)** | **Node-Degree Hub (`log1p(deg)`)** | 5 | **`0.660`** `[0.383, 0.917]` | `+1.304` | `0.1094` | **`0.355` (`17.46x`)** | **`2/5`** | **`2/5`** | `58.5%` |
| **All post-2022 vitiligo mentions** | Frozen GNN (3-seed RGAT+ComplEx) | 43 | `0.597` `[0.513, 0.681]` | `+0.304` | `0.0198` | `0.219` (`1.25x`) | `3/43` | `9/43` | `60.6%` |
| **All post-2022 vitiligo mentions** | 2-Hop Shared Target (Adamic-Adar) | 43 | `0.564` `[0.473, 0.655]` | `+0.278` | `0.0900` | `0.242` (`1.38x`) | `7/43` | `8/43` | `56.9%` |
| **All post-2022 vitiligo mentions** | **Node-Degree Hub (`log1p(deg)`)** | 43 | **`0.629`** `[0.532, 0.723]` | `+0.513` | **`0.0029`** | `0.358` (`2.05x`) | `6/43` | `16/43` | `68.3%` |

*Disclosed cold-start exclusions (`0` pre-2023 target edges):* `anifrolumab`, `ivarmacitinib`.  
*Frozen GNN per-seed AUROC on future clinical trials:* `0.7004` (seed 42), `0.5627` (seed 101), `0.4647` (seed 202).

### 3.3 Per-Drug Zero-Shot Ranks at Primary Cutoff `<= 2020` (+ Leave-Upadacitinib-Out)

| Held-out clinical drug | First trial year | Pre-2021 targets | Frozen GNN rank (`pct`) | 2-Hop Target rank (`pct`) | Node-Degree Hub rank (`pct`) |
|---|---:|---:|---:|---:|---:|
| **`upadacitinib*` (LOO, FDA-approved Nov 2026)** | 2019 (masked) | 3 (`JAK1`, `JAK2`, `SYK`) | `#5 / 235` (`98.3%`) | `#13 / 235` (`94.9%`) | **`#1 / 235` (`100.0%`)** |
| `abrocitinib` | 2025 | 2 (`JAK1`, `SYK`) | `#11 / 234` (`95.7%`) | `#34 / 234` (`85.9%`) | `#4 / 234` (`98.7%`) |
| `deucravacitinib` | 2024 | 6 (`TYK2`/`JAK1`/`STAT1/3`) | `#33 / 234` (`86.3%`) | **`#6 / 234` (`97.9%`)** | `#2 / 234` (`99.6%`) |
| `beclomethasone` | 2025 | 2 (`NR3C1`, `PGR`) | `#40 / 234` (`83.3%`) | `#57 / 234` (`76.1%`) | `#104 / 234` (`56.0%`) |
| `desoximetasone` | 2022 | 1 (`NR3C1`) | `#91 / 234` (`61.5%`) | `#62 / 234` (`73.9%`) | `#180 / 234` (`23.5%`) |
| `povorcitinib` (`INCB054707`) | 2021 | 1 (`JAK1`) | `#112 / 234` (`52.6%`) | `#54 / 234` (`77.4%`) | `#11 / 234` (`95.7%`) |
| `roflumilast` | 2025 | 3 (`PDE4B/C/D`) | `#148 / 234` (`37.2%`) | `#98 / 234` (`58.5%`) | `#97 / 234` (`59.0%`) |
| `trimeprazine` | 2025 | 1 (`HRH1`) | `#149 / 234` (`36.8%`) | `#163 / 234` (`30.8%`) | `#227 / 234` (`3.4%`) |
| `fluoxetine` | 2025 | 1 (`SLC6A4`) | `#219 / 234` (`6.8%`) | `#215 / 234` (`8.5%`) | `#186 / 234` (`20.9%`) |

---

## 4. Scientific Implications & Boundaries

1. **Do not cite the Relational GNN as a validated prospective repurposing oracle.** Under strict temporal isolation, pure graph-structure `RGAT+ComplEx` provides **zero statistically significant lift** over deterministic 2-hop Adamic-Adar overlap (`p > 0.23` at both cutoffs) and displays substantial random-seed variance (`0.43–0.70`).
2. **Why convergent multi-omic pipelines remain necessary.** Graph link scores should be treated strictly as an exploratory graph-navigation prior (`< perturbation_in_vitro`), never as standalone therapeutic evidence. Drug prioritization in the Vitiligo Initiative therefore requires independent triangulation across human lesional RNA-seq (`GSE256271`, `GSE311770`, `GSE344141`), structural AlphaFold kinome docking, clinical safety/FAERS audits, and pre-registered wet-lab perturbation tests.
3. **Reproducibility.** Re-run the complete 9-seed temporal audit and regenerate `docs/gnn-temporal-backtest.json` and `docs/figures/methods/fig18_gnn_temporal_backtest.svg` from `data/vitiligo.db`:

```bash
python scripts/model/run_temporal_gnn_backtest.py
```
