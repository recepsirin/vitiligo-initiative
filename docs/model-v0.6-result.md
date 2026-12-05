# Scenario model v0.6 (baseline severity): evaluation result (2026-12-05)

- **Pre-registration:** [`docs/model-v0.6-preregistration.md`](model-v0.6-preregistration.md) (SHA-256 sealed in [`forecasts/v0.6-preregistration.sha256`](../forecasts/v0.6-preregistration.sha256) prior to implementing `v0.6` or running any fit)
- **Code:** [`src/vitiligo/reports/baseline_severity.py`](../src/vitiligo/reports/baseline_severity.py), [`src/vitiligo/models/jak_mbma.py`](../src/vitiligo/models/jak_mbma.py), [`scripts/model/evaluate_v06.py`](../scripts/model/evaluate_v06.py)
- **Artifacts:** [`forecasts/v0.6/evaluation.json`](../forecasts/v0.6/evaluation.json), [`forecasts/v0.6/decision.json`](../forecasts/v0.6/decision.json) (arm-level baseline severity table regenerable via `vitiligo report baseline-severity`)
- **Decision:** **Not adopted (`adopt_v06: false`). `v0.2` remains the default model.**

## Baseline severity extraction summary

`vitiligo report baseline-severity` extracts **64 arm-metric rows across 8 vitiligo ClinicalTrials.gov trials** (`NCT03099304`, `NCT04052425`, `NCT04057573`, `NCT04338581`, `NCT04811131`, `NCT04818346`, `NCT04927975`, `NCT05247489`), excluding non-vitiligo conditions, `"Total"` summary rows, site-excluded subsets (`"without Noncompliant Site"`), genital-only BSA, and extension outcomes:

| Metric | Arms | Trials | Range | Source breakdown |
|---|---:|---:|---|---|
| `F-VASI` | 21 | 7 | `0.656–1.450` | 19 `baseline_module`, 2 `outcome_baseline` (`NCT05247489`) |
| `T-VASI` | 21 | 7 | `6.424–28.310` | 19 `baseline_module`, 2 `outcome_baseline` (`NCT05247489`) |
| `F-BSA` | 11 | 4 | `0.920–1.670%` | 9 `baseline_module`, 2 `outcome_baseline` (`NCT05247489`) |
| `T-BSA` | 11 | 4 | `7.000–24.810%` | 9 `baseline_module`, 2 `outcome_baseline` (`NCT05247489`) |

Coverage on the `v0.2` registry-only MBMA datasets:

- **F-VASI:** 15 of 21 arms across 5 of 6 trials (missing: `NCT03715829`, 6 arms).
- **T-VASI:** 10 of 17 arms across 4 of 6 trials (missing: `NCT03715829`, 6 arms; `NCT05750823`, 1 arm).

## Pre-registered decision table

Both `v0.6` and the matched `v0.2` comparator ran with identical NUTS settings (`draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`).

| Criterion | Threshold | Result | Verdict |
|---|---|---|---|
| (a) E1 unseen-trial LOTO log score | Beats `v0.2` on both instruments and combined gain `≥ +2.0` nats | F-VASI `−93.79` vs `−93.20` (`−0.59` nats); T-VASI `−54.87` vs `−52.67` (`−2.20` nats); combined **`−2.79` nats** | **Failed** |
| (b) E2 control-kept LOTO calibration & non-degradation | 80% PI `≥ 0.75`, `ΔMAE ≤ +0.5 pp`, `Δlog ≥ −1.0` nat on both instruments | F-VASI: cov80 `0.949`, `ΔMAE +0.25 pp`, `Δlog −0.90`; T-VASI: cov80 `0.924`, `ΔMAE +0.49 pp`, `Δlog +3.41` | Passed |
| (c) Convergence gate (`v0.6` all fits) | `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `0` divergences across all fits | 19 of 20 `v0.6` fits passed; 1 divergent transition in F-VASI E2 `NCT03715829` fold | **Failed** |

## E1: Unseen-trial leave-one-trial-out (active + control arms held out)

Exact conditional-binomial log predictive score across nested thresholds (higher is better), plus marginal MAE and 80% / 95% predictive interval coverage.

### F-VASI (4 severity-observed trials, 13 observations, 29 threshold points)

| Held-out trial | `v0.2` log score | `v0.6` log score | `Δ log` | `v0.2` MAE | `v0.6` MAE |
|---|---:|---:|---:|---:|---:|
| `NCT03099304` (ruxolitinib Ph2) | `−15.57` | `−16.19` | `−0.61` | `13.56 pp` | `17.42 pp` |
| `NCT04052425` (TRuE-V1) | `−27.28` | `−27.30` | `−0.02` | `9.15 pp` | `9.56 pp` |
| `NCT04057573` (TRuE-V2) | `−29.95` | `−29.78` | `+0.17` | `8.59 pp` | `9.49 pp` |
| `NCT04927975` (upadacitinib Ph2) | `−20.39` | `−20.52` | `−0.12` | `4.66 pp` | `6.03 pp` |
| **Total / overall** | **`−93.20`** | **`−93.79`** | **`−0.59`** | **`8.52 pp`** (`1.000` / `1.000`) | **`9.92 pp`** (`0.966` / `1.000`) |

### T-VASI (3 severity-observed trials, 8 observations, 20 threshold points)

| Held-out trial | `v0.2` log score | `v0.6` log score | `Δ log` | `v0.2` MAE | `v0.6` MAE |
|---|---:|---:|---:|---:|---:|
| `NCT04052425` (TRuE-V1) | `−19.46` | `−19.81` | `−0.35` | `1.88 pp` | `2.83 pp` |
| `NCT04057573` (TRuE-V2) | `−23.66` | `−23.89` | `−0.23` | `1.53 pp` | `1.59 pp` |
| `NCT04818346` (povorcitinib Ph2) | `−9.55` | `−11.16` | `−1.61` | `2.91 pp` | `4.67 pp` |
| **Total / overall** | **`−52.67`** | **`−54.87`** | **`−2.20`** | **`1.94 pp`** (`1.000` / `1.000`) | **`2.70 pp`** (`1.000` / `1.000`) |

## E2: Control-kept LOTO, time extrapolation, and Manski bounds

| Back-test | Instrument | `v0.2` (matched) | `v0.6` |
|---|---|---|---|
| Control-kept LOTO (all folds) | F-VASI (99 pts / 29 obs) | `log −127.88`, MAE `2.86 pp`, cov80 `0.960` | `log −128.78` (`−0.90`), MAE `3.11 pp`, cov80 `0.949` |
| Control-kept LOTO (all folds) | T-VASI (131 pts / 35 obs) | `log −119.03`, MAE `2.40 pp`, cov80 `0.939` | `log −115.62` (`+3.41`*), MAE `2.89 pp`, cov80 `0.924` |
| Weeks ≤ 24 → later | F-VASI (6 pts) | MAE `2.26 pp`, cov80 `1.000` | MAE `2.77 pp`, cov80 `1.000` |
| Weeks ≤ 24 → later | T-VASI (9 pts) | MAE `7.14 pp`, cov80 `0.889` | MAE `7.14 pp`, cov80 `0.889` |
| TRuE-V week-52 Manski bounds | F-VASI / T-VASI | `4/13` inside / `8/8` inside | `4/13` inside / `8/8` inside |

\* The `+3.41` nat net gain on T-VASI control-kept LOTO came entirely from `NCT03715829` (`+4.84` nats), which has **no** posted baseline T-VASI (`x = 0`): adding `ψ_tx` slightly widened and shifted the oral class prior learned from `NCT04818346`. On every trial that actually had baseline T-VASI, `v0.6` lost log score (`NCT04052425` `−0.18`, `NCT04057573` `−0.14`, `NCT04818346` `−1.11`; `−1.43` nats combined).

## Full-data posterior parameter estimates

| Instrument | Parameter | Posterior median (95% CI) | `P(param > 0)` | `σ_μ` (`v0.2` → `v0.6`) |
|---|---|---|---|---|
| **F-VASI** | `ψ_base` (prognostic per doubling) | `−0.184` (`−0.962` to `+0.612`) | `0.324` | `0.478` → `0.475` |
| **F-VASI** | `ψ_tx` (drug interaction per doubling) | `+0.346` (`−0.390` to `+1.089`) | `0.819` | — |
| **T-VASI** | `ψ_base` (prognostic per doubling) | `−0.132` (`−0.600` to `+0.306`) | `0.243` | `0.151` → `0.197` |
| **T-VASI** | `ψ_tx` (drug interaction per doubling) | `−0.105` (`−0.932` to `+0.704`) | `0.399` | — |

## Why v0.6 failed

1. **The registry corpus cannot yet identify baseline-severity slopes.** With only 4 controlled F-VASI trials and 3 controlled T-VASI trials posting arm-level baseline VASI, all four posterior 95% intervals span zero widely and stay close to the `Normal(0, 0.5)` prior. Neither instrument sees a reduction in between-trial baseline variance (`σ_μ` stays `0.478 → 0.475` on F-VASI and rises `0.151 → 0.197` on T-VASI).
2. **Unidentified slopes add variance on held-out trials.** When predicting unseen trials whose baseline severity lies away from the clinical reference (`NCT03099304` F-VASI `1.19–1.45`; `NCT04818346` T-VASI `22.65–28.31`), uncertain `ψ_base` and `ψ_tx` draws smear predictive mass and degrade both log score (`−0.61` and `−1.61` nats) and MAE (`+3.86 pp` and `+1.76 pp`).
3. **What would change this verdict.** Re-testing baseline severity makes sense only once additional Phase 3 oral and pediatric JAK trials (`NCT05583526`, `NCT06072183`, `NCT06118411`, `NCT06113445`, `NCT06113471`, `NCT06548360`, `NCT06804811`) post their `BaselineCharacteristicsModule` tables on ClinicalTrials.gov, creating real within-route severity spread across trials. Until then, `v0.2` stays the default model.
