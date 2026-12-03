# Prospective Simple Baselines (Roadmap 0.1): Pre-Registration

Written 2026-12-04, before sealing any prospective baseline forecast. The SHA-256 of this file is recorded in `forecasts/baseline-prospective-preregistration.sha256`. No result for any of the 9 sealed targets below was public or posted on ClinicalTrials.gov at the time of writing.

## Why

Back-test comparisons between the Bayesian ordered-probit scenario model (`jak_mbma`) and simple log-odds pooling baselines ([`docs/jak-scenario-model.md`](jak-scenario-model.md#compared-with-simple-baselines)) are post hoc: the baselines were written after reading the model's back-test errors, and on whole-body T-VASI the crudest baseline was level with the model. Under Roadmap item 0.1, a complex hierarchical model must beat simple prospective baselines on **unseen trials sealed in advance** to justify its complexity.

## Two Prospective Simple Baselines (`src/vitiligo/models/baseline.py`)

Both baselines are NumPy-only Student-$t$ predictive pools on the log-odds scale using Jeffreys-corrected observed proportions `(r + 0.5) / (n + 1)` over the exact curated arm table (`model_inputs_v03(with_toplines=True, with_papers=True)`) filtered by the same population-anchor and arm-retention rules (`ModelFilters`, `usable`):

1. **`baseline-pooled`** (independent route-matched pooled active & pooled control rates):
   - Control probability draws: $p_{\text{control}} = \text{expit}(\bar{z}_c + s_c \sqrt{1 + 1/m_c}\, t_{m_c - 1})$ from usable control arms for `(instrument, threshold)` — preferring same route (`route`) if $m_c \ge 2$, else all routes (`any_route`), one largest-population control arm per `(trial, week)`.
   - Active probability draws: $p_{\text{active}} = \text{expit}(\bar{z}_a + s_a \sqrt{1 + 1/m_a}\, t_{m_a - 1})$ from usable active arms for `(instrument, threshold)` — preferring `(route, week)` if $m_a \ge 2$, else `route` (all weeks) if $m_a \ge 2$, else all routes (`any_route`).
   - No dose-response curve, no time-course curve, no agent hierarchy, and no active/control correlation.

2. **`baseline-effect`** (pooled control rate + pooled within-trial active-minus-control log-odds lift):
   - Control log-odds draws: $z_c = \bar{z}_c + s_c \sqrt{1 + 1/m_c}\, t_{m_c - 1}$, $p_{\text{control}} = \text{expit}(z_c)$.
   - Treatment lift draws: $\delta = \bar{\delta} + s_\delta \sqrt{1 + 1/m_\delta}\, t_{m_\delta - 1}$ pooled across `effect_samples(...)` for `(instrument, threshold)` — preferring same `route` if $m_\delta \ge 2$, else all routes (`any_route`).
   - Active probability draws: $p_{\text{active}} = \text{expit}(z_c + \delta)$, preserving within-trial active/control correlation with zero dose-response, time-course, or agent-level structure.

Each forecast seals $N = 6{,}000$ predictive draws (`seed = 20261204`) into `.npz` and `.json` via `write_forecast`, scored identically by `vitiligo discover check-forecasts forecasts` on exact binomial $\times$ binomial log predictive score (`_log_score`).

## Targets (9 Unreported Targets as of 2026-12-04)

- **7 `PREREGISTERED_COMPARISON` targets** (`NCT06548360` 1.5% F-VASI75 wk 24; `NCT06804811` 0.75% & 1.5% F-VASI75 wk 24; `NCT05583526` 50 mg F-VASI75 & T-VASI50 wk 24; `NCT06072183` 50 mg F-VASI75 & T-VASI50 wk 52).
- **2 China Phase 3 povorcitinib targets** (`NCT07865312` 30 mg F-VASI75 & T-VASI50 wk 52, primary completion estimated 2028-05).
- **Excluded (already public):** STOP-V1 and STOP-V2 (`NCT06113445`, `NCT06113471`), whose T-VASI50 results published on 2026-11-02 (*Nature Medicine*), are **excluded** from prospective baseline sealing.

## Decision Rule

Once at least 4 of the 7 `PREREGISTERED_COMPARISON` targets (and separately across all 9 resolved targets) have posted ClinicalTrials.gov results, compare summed log predictive score (`compare_models`) of the winning Bayesian scenario model (`v0.2` / `v0.4` / `v0.5`) against `baseline-pooled` and `baseline-effect`:
- If a simple baseline achieves a higher summed log predictive score than the default scenario model across the resolved targets (or specifically on the whole-body T-VASI subset), the scenario model has **not** earned its complexity on that endpoint and the simpler baseline becomes the default benchmark.

## Disclosure

The Bayesian forecasts (`v0.2`, `v0.4`, `v0.5`) were sealed on 2026-10-14 / 2026-10-22 prior to the 2026-10-25 analysis-population/retention correction; these baselines are sealed on 2026-12-04 using the corrected filtering rules on `model_inputs_v03(with_toplines=True, with_papers=True)` while all 9 targets remain unpublished (verified via ClinicalTrials.gov API and web search on 2026-12-04).

## Amendments

1. **Mature-window filter (`min_week = 24`), 2026-12-04, prior to committing any sealed baseline files and with zero target results observed.** The first dry run revealed that pooling all weeks indiscriminately allowed early interim visits from `NCT03715829` (weeks 4, 8, 12, 16, and 20, where F-VASI75 and T-VASI50 are near 0% in both arms) to constitute ~80% of the oral effect pool (`61` rows), pulling `baseline-effect` active medians down to ~3.4% (below placebo!). When forecasting mature primary endpoints (`week >= 24`), `control_rate_samples`, fallback `active_rate_samples_any_week`, and `effect_samples` now restrict pooling to mature visits (`week >= 24`). No unreported target results existed or were consulted.
