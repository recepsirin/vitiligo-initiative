# Scenario model v0.7 (phototherapy time-course separation): pre-registration

Written 2026-12-06, **before** implementing `v0.7` in `src/vitiligo/models/jak_mbma.py` or running any `v0.7` fit. The SHA-256 of this file is recorded in `forecasts/v0.7-preregistration.sha256`. Any later change is listed under *Amendments*.

## Why

After enforcing analysis-population consistency and arm retention (2026-10-25, [v0.3 amendment 2](model-v0.3-preregistration.md#amendments)), TRuE-V's as-observed week-52 rows were excluded from fitting and instead checked via assumption-free Manski bounds ([`docs/jak-scenario-model.md`](jak-scenario-model.md#checked-against-what-the-data-can-bound)). On that check, `v0.2` fails every informative facial week-52 bracket (`0 of 8` inside; posterior means overshoot TRuE-V1 and TRuE-V2 ceilings by `+2.6` to `+16.7 pp`), while passing `8 of 8` informative whole-body (T-VASI) brackets.

The contrast localized a structural fault deferred by amendment 2 for its own pre-registration:

- In `v0.2` F-VASI, every fitted topical monotherapy observation sits at week 24 (`NCT03099304`, `NCT04052425`, `NCT04057573`) or weeks 4 and 8 (`NCT05247489` monotherapy). The **only** topical facial observations at weeks 12, 16, 32, and 40 come from `NCT05247489`'s 35-patient arm receiving **ruxolitinib cream plus NB-UVB phototherapy**.
- Because `v0.2` shares one half-time `T50_route` across both monotherapy and phototherapy arms of the same route, `NCT05247489`'s phototherapy arm pulls `T50_topical` up to median `30.0` weeks (mean `33.7`), extrapolating a steep post-week-24 climb onto topical monotherapy alone.
- In T-VASI, `NCT05750823` provides a monotherapy topical arm at weeks 24 and 48, partially anchoring `T50_topical` (`25.1` weeks), and `8 of 8` TRuE-V week-52 T-VASI brackets pass.

This pre-registration tests one isolated structural fix on top of `v0.2`: giving phototherapy-combination arms their own time-course half-time `T50_photo`, decoupling monotherapy `T50_route` from phototherapy arms.

## The change (v0.2 → v0.7)

Everything in `v0.2` is unchanged (registry-only dataset, population and retention rules, cut-points anchored at `c_50 = 0`, unpooled baselines for uncontrolled trials, route-specific `alpha_route` and `T50`, `lambda`, `phi`, `pi`, and priors), except one parameter:

- Add a separate half-time for phototherapy-combination arms:
  ```
  T50_photo ~ LogNormal(log 20, 0.7)
  ```
  (the same weakly informative prior as `T50_route`).
- For each observation of arm `a` at week `w`:
  ```
  T50_obs(a) = T50_photo             if arm a receives phototherapy (phototherapy == True)
  T50_obs(a) = T50[route(trial(a))]  otherwise (monotherapy active and control arms)
  h(w, a)    = [w / (w + T50_obs(a))] · [(24 + T50_obs(a)) / 24]
  ```
- At week 24, `h(24, a) = 1` for both curves, so `φ` retains its exact interpretation as the week-24 phototherapy level shift, while post-week-24 monotherapy extrapolation uses `T50[route]` without borrowing `NCT05247489`'s NB-UVB trajectory.
- At prediction time, a `Scenario` with `phototherapy=True` uses `T50_photo`; a `Scenario` with `phototherapy=False` uses `T50[route]`.

**Sampler settings (identical for v0.7 and matched v0.2 comparator):** `draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`.

**Convergence gate:** `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`.

## Evaluation

All evaluations compare `v0.7` head-to-head against matched `v0.2` on the exact same registry datasets and observations.

**B1, TRuE-V week-52 Manski bounds check (targets the measured failure).** Run `check_against_bounds` on the full F-VASI and T-VASI fits, conditioned on each trial's own baseline. Informative brackets are the 8 TRuE-V1 (`NCT04052425`) and TRuE-V2 (`NCT04057573`) week-52 brackets per instrument (thresholds 25, 50, 75, 90; widths `20.2–21.8 pp`). Report count inside bracket (`mean` inside `[floor, ceiling]`), count whose 95% PI overlaps the bracket, and mean overshoot above the ceiling across all 8 informative facial brackets.

**E1, unseen-trial leave-one-trial-out (all controlled trials).** Hold out both active and control arms of every controlled trial (F-VASI: 5 trials `NCT03099304`, `NCT03715829`, `NCT04052425`, `NCT04057573`, `NCT04927975`; T-VASI: 4 trials `NCT03715829`, `NCT04052425`, `NCT04057573`, `NCT04818346`), fit matched `v0.2` and `v0.7`, and score every held-out `(arm, week)` observation by its exact conditional-binomial log predictive score across nested thresholds, plus marginal MAE and 80%/95% PI coverage.

**E2, control-kept leave-one-trial-out and time extrapolation.** Run `backtest_leave_one_trial_out` (all controlled trials, control kept) and `backtest_time_extrapolation` (weeks ≤ 24 → later) for matched `v0.2` and `v0.7`.

**Adoption rule (v0.7 earns adoption over v0.2 on the measured bounds failure only if ALL hold):**

- **(a) B1 Manski bounds fix:** On informative TRuE-V week-52 brackets, `v0.7` lands **at least 6 of 8** facial brackets inside (up from `0 of 8` in `v0.2`), strictly reduces mean facial ceiling overshoot, and keeps **8 of 8** T-VASI brackets inside.
- **(b) E1 and E2 non-degradation:**
  - E1 unseen-trial LOTO log score: `Δ log_score (v0.7 − v0.2) ≥ −1.0` nat on **both** F-VASI and T-VASI.
  - E2 control-kept LOTO: 80% PI coverage `≥ 0.75`, `ΔMAE ≤ +0.5 pp`, and `Δ log_score ≥ −1.0` nat on **both** F-VASI and T-VASI.
  - Time extrapolation: T-VASI MAE does not worsen by more than `1.0 pp` (F-VASI time extrapolation is reported for diagnostics only, as all 6 points are `NCT05247489`'s NB-UVB arm).
- **(c) Convergence:** every `v0.7` fit (full fits, E1 folds, E2 folds, time extrapolation) passes the convergence gate (`max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `divergences == 0`).

If any criterion fails, **`v0.2` stays the default model**, the failure (including whether `T50_photo` alone is insufficient because placebo drift `π` also extrapolates past week 24) is recorded honestly in `docs/model-v0.7-result.md`, and no prospective `v0.7` forecasts replace `v0.2`.

## Disclosure

- B1 (TRuE-V week-52 facial bounds failure) was measured prior to designing `v0.7` and motivated this exact change; it is a diagnostic verification test of the localized fault, not a first-look prospective test.
- Because `v0.2` F-VASI has no monotherapy topical observations after week 24, separating `T50_photo` means `T50_topical` on F-VASI rests mainly on early monotherapy visits (`NCT05247489` weeks 4 and 8) and the `LogNormal(log 20, 0.7)` prior. This test checks honestly whether decoupling phototherapy alone resolves the week-52 facial overshoot or whether the remaining overshoot stems from `π · (h(w) − 1)` extrapolating week 4–24 placebo drift beyond week 24.

## Amendments

None yet.
