# Scenario model v0.8 (phototherapy T50 + week-24-saturated placebo drift): pre-registration

Written 2026-12-06, after evaluating `v0.7` ([`docs/model-v0.7-result.md`](model-v0.7-result.md)) and **before** implementing `v0.8` in `src/vitiligo/models/jak_mbma.py` or running any `v0.8` fit. The SHA-256 of this file is recorded in `forecasts/v0.8-preregistration.sha256`. Any later change is listed under *Amendments*.

## Why

The `v0.7` evaluation isolated two distinct causes of `v0.2`'s post-week-24 over-prediction (`0/8` informative TRuE-V week-52 facial Manski brackets passing; plus `v0.2` forecasting week-52 oral placebo T-VASI50 at `15.5–15.7%`, exceeding active ritlecitinib 50 mg at `11.2%`):

1. **Phototherapy contamination of `T50_topical`:** Separating `T50_photo` in `v0.7` dropped `T50_topical` from `30.0 → 18.6` weeks on F-VASI (`25.1 → 15.4` weeks on T-VASI, `P(T50_photo > T50_topical) = 0.897`), cut mean TRuE-V facial week-52 ceiling overshoot by **76%** (`+9.70 → +2.37 pp`), and improved T-VASI week-24-to-48 time extrapolation (`7.14 → 5.33 pp`).
2. **Unbounded post-week-24 placebo drift `π · (h(w) − 1)`:** Even in `v0.7`, `π` remained `+1.63` on F-VASI (`+1.41` on T-VASI), estimated entirely from weeks `4–24` where placebo climbs from ~0% to ~3–7%. Extending `π · (h(w) − 1)` beyond week 24 — where **zero** controlled placebo observations exist — added `+0.49` probit units to both vehicle and active arms at week 52, leaving 6 of 8 TRuE-V facial brackets `+1.3` to `+6.7 pp` above ceiling and inflating week-52 placebo predictions. Furthermore, `v0.7` evaluated `π · (h(w) − 1)` on `T50_photo` for phototherapy arms rather than on the route's placebo curve `T50_route`, coupling `π` to `T50_photo` during the `NCT03715829` hold-out fold.

This pre-registration tests the exact joint fix (`v0.8`): separate `T50_photo` for active phototherapy treatment build, combined with route-based placebo drift that saturates at week 24 (`h_route(w) − 1` for `w < 24`, `0` for `w ≥ 24`).

## The change (v0.2 → v0.8)

Everything in `v0.2` is unchanged (registry-only dataset, population and retention rules, cut-points anchored at `c_50 = 0`, unpooled baselines for uncontrolled trials, route-specific `alpha_route` and `T50`, `lambda`, `phi`, `pi`, and priors), except two coupled time-course terms:

1. **Separate phototherapy treatment half-time:**
   ```
   T50_photo ~ LogNormal(log 20, 0.7)
   h_route(w) = [w / (w + T50[route])] · [(24 + T50[route]) / 24]
   h_arm(w, a) = _h(w, T50_photo) if phototherapy_a else h_route(w)
   ```
2. **Week-24-saturated placebo drift on the route curve:**
   ```
   drift_term(w) = π · (h_route(w) − 1)   if w < 24
   drift_term(w) = 0                      if w ≥ 24
   ```
   Because `h_route(w)` is strictly increasing with `h_route(24) = 1`, `drift_term(w) = π · min(h_route(w) − 1, 0)` everywhere, while the `w < 24` mask is fixed by data and smooth ($C^\infty$) in all parameters.

Full linear predictor for arm `a` in trial `t` at week `w`:

```
η_{a,w} = μ_t + π · I[w < 24] · (h_route(w) − 1) + D_a^{v0.2} · I[active_a] · h_arm(w, a)
```

At `w ≤ 24`, placebo drift is identical in form to `v0.2` and strictly decoupled from `T50_photo`. At `w > 24`, placebo holds at its week-24 level `Φ(μ_t − c_k)` while active drug response continues building along `h_arm(w, a)`.

**Sampler settings (identical for v0.8 and matched v0.2 comparator):** `draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`.

**Convergence gate:** `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`.

## Evaluation

All evaluations compare `v0.8` head-to-head against matched `v0.2` on the exact same registry datasets and observations.

**B1, TRuE-V week-52 Manski bounds check.** Run `check_against_bounds` on the full F-VASI and T-VASI fits, conditioned on each trial's own baseline. Informative brackets are the 8 TRuE-V1 (`NCT04052425`) and TRuE-V2 (`NCT04057573`) week-52 brackets per instrument (thresholds 25, 50, 75, 90).

**E1, unseen-trial leave-one-trial-out (all controlled trials).** Hold out both active and control arms of every controlled trial (F-VASI: 5 trials; T-VASI: 4 trials), fit matched `v0.2` and `v0.8`, and score every held-out `(arm, week)` observation by exact conditional-binomial log predictive score across nested thresholds, plus marginal MAE and 80%/95% PI coverage.

**E2, control-kept leave-one-trial-out and time extrapolation.** Run `backtest_leave_one_trial_out` (all controlled trials, control kept) and `backtest_time_extrapolation` (weeks ≤ 24 → later) for matched `v0.2` and `v0.8`.

**Qualification rule (`v0.8` qualifies as a validated challenger and seals prospective forecasts for the 9 currently unreported targets only if ALL hold):**

- **(a) B1 Manski bounds fix:** On informative TRuE-V week-52 brackets, `v0.8` lands **at least 6 of 8** facial brackets inside (up from `0/8` in `v0.2` and `2/8` in `v0.7`), strictly reduces mean facial ceiling overshoot below `v0.7`'s `+2.37 pp`, and keeps **8 of 8** T-VASI brackets inside.
- **(b) E1 and E2 non-degradation:**
  - E1 unseen-trial LOTO log score: `Δ log_score (v0.8 − v0.2) ≥ −1.0` nat on **both** F-VASI and T-VASI.
  - E2 control-kept LOTO: 80% PI coverage `≥ 0.75`, `ΔMAE ≤ +0.5 pp`, and `Δ log_score ≥ −1.0` nat on **both** F-VASI and T-VASI.
  - Time extrapolation: T-VASI MAE does not worsen by more than `1.0 pp`.
- **(c) Convergence:** every `v0.8` fit (full fits, E1 folds, E2 folds, time extrapolation) passes the convergence gate (`max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`).

**Default-model governance:** Even if `v0.8` passes `(a)–(c)`, **`v0.2` stays the default model** until prospective targets resolve under the scoreboard rule ([`forecasts/README.md`](../forecasts/README.md)). Passing `(a)–(c)` promotes `v0.8` to seal prospective forecasts (`forecasts/v0.8/`) on the 9 genuinely unreported targets for clean prospective scoring alongside `v0.2`, `v0.4`, `v0.5`, `baseline-pooled`, and `baseline-effect`. If any criterion fails, `v0.8` is not promoted and no `v0.8` forecasts are sealed.

## Disclosure

- Both components of `v0.8` were motivated by retrospective diagnostic observations (`v0.2`'s `0/8` TRuE-V week-52 facial bounds failure and `v0.7`'s `+2.37 pp` residual overshoot with `π = 1.63`). Therefore B1, E1, and E2 are retrospective verification checks, not first-look prospective tests.
- Only prospective forecasts sealed after passing `(a)–(c)` (scored against trials whose results are not public at sealing) constitute a clean prospective test.

## Amendments

None yet.
