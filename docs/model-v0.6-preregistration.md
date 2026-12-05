# Scenario model v0.6 (baseline severity): pre-registration

Written 2026-12-05, after extracting arm-level baseline severity from ClinicalTrials.gov (`src/vitiligo/reports/baseline_severity.py`) and **before** implementing v0.6 in `src/vitiligo/models/jak_mbma.py` or running any v0.6 fit or severity-vs-response correlation. The SHA-256 of this file is recorded in `forecasts/v0.6-preregistration.sha256`. Any later change is listed under *Amendments*.

## Why

Roadmap item 0.3 notes that the scenario model (`v0.2`) ignores baseline disease severity: population differences enter only as unstructured trial baselines (`μ_t`) and per-arm random effects (`ε_a`). Yet baseline severity differs substantially across JAK vitiligo trials:

- Topical phase 3 trials (TRuE-V1 `NCT04052425`, TRuE-V2 `NCT04057573`) cap enrollment at ≤ 10% BSA, with arm mean baseline F-VASI `0.834–0.999` and T-VASI `6.424–7.022`.
- Topical phase 2 (`NCT03099304`) had no 10% BSA cap, with arm mean baseline F-VASI `1.190–1.450` and T-VASI `14.570–20.550`.
- Oral phase 2 trials enroll extensive vitiligo: upadacitinib (`NCT04927975`) arm mean F-VASI `1.021–1.159`, T-VASI `20.993–22.322`; povorcitinib (`NCT04818346`) arm mean T-VASI `22.650–28.310`.

This pre-registration tests one isolated structural hypothesis on top of `v0.2`: whether adding registry-posted arm-level baseline severity improves held-out prediction on trials the model has not seen.

## Baseline severity extraction (locked data)

Arm-level baseline severity is extracted deterministically from local ClinicalTrials.gov v2 study JSON via `vitiligo.reports.baseline_severity.extract_baseline_severity()`:

1. Primary source: `resultsSection.baselineCharacteristicsModule` (mean baseline score per study arm; `"Total"` summary groups, site-excluded subsets such as `"without Noncompliant Site"`, genital-only BSA, non-vitiligo conditions, and categorical counts are excluded).
2. Strict fallback: `resultsSection.outcomeMeasuresModule` rows whose class title is `"Baseline"`, used **only** when `baselineCharacteristicsModule` does not report that metric for the trial and the outcome is not an extension study/period (this adds `NCT05247489`, which posts baseline F-VASI `0.91–1.00` and T-VASI `6.58–6.87` inside its post-baseline change outcomes).
3. Matching to model arms: exact normalized arm label within trial, falling back to unique canonical regimen key `(source_id, active, agent, daily_dose, dose_unit, loading_dose, phototherapy)`.

No numbers are hand-curated from papers. Instrument-matched coverage on the `v0.2` registry dataset (same population, retention, and design-annotation rules as `v0.2`):

- **F-VASI model (baseline F-VASI):** 15 of 21 arms across 5 of 6 trials (`NCT03099304`, `NCT04052425`, `NCT04057573`, `NCT04927975`, `NCT05247489`). Missing: `NCT03715829` (6 arms; CT.gov omits baseline VASI).
- **T-VASI model (baseline T-VASI):** 10 of 17 arms across 4 of 6 trials (`NCT04052425`, `NCT04057573`, `NCT04818346`, `NCT05247489`). Missing: `NCT03715829` (6 arms) and `NCT05750823` (1 uncontrolled arm; posts genital BSA only).

## The change (v0.2 → v0.6)

Everything in `v0.2` is unchanged (registry-only dataset, priors, cut-points anchored at `c_50 = 0`, route-specific `alpha_route` and `T50`, unpooled baseline for uncontrolled trials), except two baseline-severity slope parameters on the probit scale using a fixed, clinically anchored log2 covariate:

```
x_a = log2(s_a / s_ref)   if arm a has observed baseline severity s_a > 0
x_a = 0                   if arm a has no registry baseline severity
```

where the fixed clinical reference is:

- `s_ref = 1.0` for **F-VASI** (1 unit = a doubling of baseline facial VASI; observed arms span `−0.26` to `+0.54`).
- `s_ref = 10.0` for **T-VASI** (the clinical boundary separating ≤ 10% limited from extensive vitiligo; observed arms span `−0.64` to `+1.50`).

Using a fixed clinical reference eliminates fold-to-fold data leakage and prevents standardization SD collapse when holding out the highest-severity trial in a sparse fold (notably `NCT04818346` in T-VASI). Arms without posted baseline severity sit at `x_a = 0`, contributing zero gradient to the severity slopes and reverting cleanly to `v0.2` behavior.

Two weakly informative slopes enter the ordered-probit linear predictor:

- **Prognostic severity slope (all arms):** `ψ_base ~ Normal(0, 0.5)`, shifting the arm's baseline response propensity across both active and control arms.
- **Treatment-by-severity interaction (active arms only):** `ψ_tx ~ Normal(0, 0.5)`, added to `arm_term` and multiplied by `h(w)` (zero at week 0, building with treatment exposure).

Full linear predictor for arm `a` in trial `t` at week `w`:

```
η_{a,w} = μ_t + ψ_base · x_a + π · (h(w) − 1) + (D_a^{v0.2} + ψ_tx · x_a) · I[active_a] · h(w)
```

For a new trial prediction (`Scenario` with `baseline_severity` and optional `control_baseline_severity`, defaulting to `baseline_severity` when omitted), active draws use `x(baseline_severity)` and control draws use `x(control_baseline_severity)`.

**Sampler settings (identical for v0.6 and matched v0.2 comparator):** `draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`. Both models use `target_accept = 0.995` (the v0.3–v0.5 setting that resolved v0.2's single divergence on the `NCT03099304` fold) so sampler tuning cannot confound the model comparison.

**Convergence gate:** `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`.

## Evaluation

All evaluations compare `v0.6` head-to-head against matched `v0.2` on the exact same held-out observations.

**Scoring rule.** Every `(arm, week)` observation `o` with nested thresholds `k_1 < ... < k_m` and cumulative responder counts `r_1 >= ... >= r_m` out of `n` is scored by its exact conditional-binomial (multinomial) log predictive probability averaged over all `S = 6,000` posterior predictive draws:

```
log_score(o) = log( (1/S) Σ_s Π_j Binom(r_j | r_{j-1}, clip(p_j^(s) / p_{j-1}^(s), 1e-12, 1 − 1e-12)) )
```

with `r_0 = n` and `p_0^(s) = 1`. This matches the exact model likelihood and avoids double-counting nested VASI thresholds. Marginal per-threshold MAE (pp) and 80% / 95% predictive interval coverage are reported alongside.

**E1, unseen-trial leave-one-trial-out (primary — decides adoption).** For every controlled trial `t` that posts baseline severity in the registry (F-VASI: 4 trials `NCT03099304`, `NCT04052425`, `NCT04057573`, `NCT04927975`; T-VASI: 3 trials `NCT04052425`, `NCT04057573`, `NCT04818346`):

- Drop **both** active and control arms of trial `t` from the training data.
- Refit `v0.2` and `v0.6` on the remaining trials.
- Predict all held-out active and control observations of trial `t` as a **new unseen trial** (`trial = None`), providing each arm's baseline severity `s_a` to `v0.6` (ignored by `v0.2`).
- Sum conditional-binomial log predictive scores across all held-out observations per instrument (and report equal-trial-weighted mean log score, active-only vs. control-only breakdown, MAE, and 80%/95% coverage).

**E2, control-kept leave-one-trial-out, time extrapolation, and Manski bounds (secondary).**

- Run standard `backtest_leave_one_trial_out` (all controlled trials, including `NCT03715829` with `x = 0`, keeping each trial's control arm) for both `v0.2` and `v0.6`, reporting conditional-binomial log score, MAE (pp), and 80%/95% PI coverage.
- Run `backtest_time_extrapolation` (weeks ≤ 24 → later) and `check_against_bounds` (TRuE-V week-52 Manski brackets) for both `v0.2` and `v0.6`.

**Adoption rule (v0.6 replaces v0.2 only if ALL hold):**

- **(a) E1 unseen-trial log score:** `v0.6` has strictly higher summed E1 log score than matched `v0.2` on **both** instruments (F-VASI and T-VASI), with combined gain `Δ log_score (F-VASI + T-VASI) ≥ +2.0` nats.
- **(b) E2 calibration and non-degradation:** `v0.6` achieves control-kept LOTO 80% PI coverage ≥ 0.75 on both instruments, does not worsen overall control-kept LOTO MAE by more than `0.5 pp` on either instrument, and does not lose more than `1.0` nat on control-kept LOTO log score on either instrument.
- **(c) Convergence:** every `v0.6` fit (E1 folds, E2 folds, time extrapolation, and full-data fits) passes the convergence gate (`max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`).

If any criterion fails, **`v0.2` stays the default model**, no `v0.6` forecasts replace `v0.2`, and the full evaluation (including per-trial breakdowns and posterior estimates of `ψ_base` and `ψ_tx`) is recorded honestly in `docs/model-v0.6-result.md`.

## Disclosure

- This is a retrospective held-out evaluation on already-posted ClinicalTrials.gov results (the same trials that informed `v0.1`/`v0.2` development). It tests whether baseline severity generalizes across held-out trials better than `v0.2`, not prospectively on unreported trials.
- None of the 7 pending prospective scoreboard trials currently post arm-level baseline VASI in ClinicalTrials.gov (`has_results = false`), so prospective testing of `v0.6` against `v0.2` on unreported trials requires trials to post baseline characteristics or publish Table 1 before results resolve.
- In T-VASI, only 3 controlled trials post baseline T-VASI (`NCT04052425`, `NCT04057573` near `6.7`; `NCT04818346` near `25.5`), so holding out `NCT04818346` leaves very narrow baseline T-VASI spread (`6.4–7.0`) in the training fold. This data sparsity is a genuine limitation of the registry corpus, not masked by post-hoc pooling.

## Amendments

None yet.
