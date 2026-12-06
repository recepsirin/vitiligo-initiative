# Scenario model v0.7 (phototherapy time-course separation): evaluation result (2026-12-06)

- **Pre-registration:** [`docs/model-v0.7-preregistration.md`](model-v0.7-preregistration.md) (SHA-256 sealed in [`forecasts/v0.7-preregistration.sha256`](../forecasts/v0.7-preregistration.sha256) prior to implementing `v0.7` or running any fit)
- **Code:** [`src/vitiligo/models/jak_mbma.py`](../src/vitiligo/models/jak_mbma.py), [`scripts/model/evaluate_v07.py`](../scripts/model/evaluate_v07.py)
- **Artifacts:** [`forecasts/v0.7/evaluation.json`](../forecasts/v0.7/evaluation.json), [`forecasts/v0.7/decision.json`](../forecasts/v0.7/decision.json)
- **Decision:** **Not adopted (`adopt_v07: false`). `v0.2` remains the default model.**

## Pre-registered decision table

Both `v0.7` and the matched `v0.2` comparator ran with identical NUTS settings (`draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`).

| Criterion | Threshold | Result | Verdict |
|---|---|---|---|
| (a) B1 Manski bounds fix | `≥ 6/8` informative TRuE-V facial brackets inside, strictly lower mean overshoot, `8/8` T-VASI inside | F-VASI `2/8` inside (up from `0/8`; mean overshoot cut **76%**, `+9.70 → +2.37 pp`; 95% PI overlap `8/8`); T-VASI `8/8` inside | **Failed** (`2/8 < 6/8`) |
| (b) E1 & E2 non-degradation | E1 `Δlog ≥ −1.0` both; E2 cov80 `≥ 0.75`, `ΔMAE ≤ +0.5 pp`, `Δlog ≥ −1.0` both; T-VASI time `ΔMAE ≤ +1.0 pp` | E1 F-VASI `−1.29`, T-VASI `−1.69`; E2 F-VASI `−0.15` (`+0.08 pp`), T-VASI `−1.86` (`+0.13 pp`); T-VASI time **improved** (`−1.81 pp`, `7.14 → 5.33 pp`) | **Failed** (`NCT03715829` fold) |
| (c) Convergence gate (`v0.7` all fits) | `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `0` divergences across all 22 `v0.7` fits | **22/22 passed** (`max_rhat ≤ 1.003`, `min_ess_bulk ≥ 1,751`, `0` divergences) | **Passed** |

## B1: TRuE-V week-52 Manski bounds check (informative facial brackets)

| Trial | Endpoint | Bracket over week-24 group | `v0.2` mean (overshoot) | `v0.7` mean (overshoot) | `v0.7` 95% PI |
|---|---|---:|---:|---:|---:|
| TRuE-V1 (`NCT04052425`) | F-VASI25 | `70.1–91.9%` | `94.6%` (`+2.7`) | **`90.1%` (inside)** | `75.1–99.3%` |
| TRuE-V1 | F-VASI50 | `58.8–80.5%` | `89.0%` (`+8.5`) | `82.1%` (`+1.6`) | `61.1–98.0%` |
| TRuE-V1 | F-VASI75 | `41.2–62.9%` | `74.8%` (`+11.9`) | `64.5%` (`+1.6`) | `37.5–92.9%` |
| TRuE-V1 | F-VASI90 | `25.8–47.5%` | `53.7%` (`+6.2`) | **`42.7%` (inside)** | `17.6–80.6%` |
| TRuE-V2 (`NCT04057573`) | F-VASI25 | `65.8–86.0%` | `94.8%` (`+8.8`) | `90.5%` (`+4.5`) | `76.0–99.4%` |
| TRuE-V2 | F-VASI50 | `59.0–79.3%` | `89.5%` (`+10.2`) | `82.6%` (`+3.3`) | `62.1–98.4%` |
| TRuE-V2 | F-VASI75 | `38.3–58.6%` | `75.5%` (`+16.9`) | `65.3%` (`+6.7`) | `38.5–93.7%` |
| TRuE-V2 | F-VASI90 | `22.1–42.3%` | `54.6%` (`+12.3`) | `43.6%` (`+1.3`) | `18.3–82.4%` |
| **Mean overshoot** | **8 facial brackets** | — | **`+9.70 pp`** (`0/8` inside) | **`+2.37 pp`** (`2/8` inside) | **`8/8` overlap** |

On **T-VASI**, `v0.7` kept **`8/8`** informative TRuE-V week-52 brackets inside (`+0.0 pp` overshoot) and pulled means toward bracket centers (e.g. TRuE-V2 T-VASI50 `[39.2–59.5%]`: `v0.2 54.1%` → `v0.7 45.8%`).

## Full-data time-course posteriors (`T50`, `T50_photo`, `π`)

| Instrument | `v0.2` `T50_topical` | `v0.7` `T50_topical` | `v0.7` `T50_photo` (95% CI) | `P(T50_photo > T50_topical)` | `π` (`v0.2` → `v0.7`) |
|---|---:|---:|---:|---:|---:|
| **F-VASI** | `30.0 wk` | **`18.6 wk`** | `29.8 wk` (`14.6–71.9`) | `0.767` | `1.67` → `1.63` |
| **T-VASI** | `25.1 wk` | **`15.4 wk`** | `33.7 wk` (`14.8–92.5`) | `0.897` | `1.40` → `1.41` |

## E1 & E2: Held-out cross-validation summary

| Back-test | Instrument | `v0.2` (matched) | `v0.7` | `Δ` (`v0.7 − v0.2`) |
|---|---|---|---|---|
| E1 Unseen-trial LOTO (all 5 trials) | F-VASI (37 obs / 101 pts) | `log −185.69`, MAE `7.20 pp`, cov80 `0.931` | `log −186.97`, MAE `7.34 pp`, cov80 `0.911` | `−1.29` nats (`+0.14 pp`) |
| E1 Unseen-trial LOTO (all 4 trials) | T-VASI (44 obs / 128 pts) | `log −143.87`, MAE `2.70 pp`, cov80 `0.969` | `log −145.56`, MAE `2.98 pp`, cov80 `0.969` | `−1.69` nats (`+0.28 pp`) |
| E2 Control-kept LOTO (all 5 trials) | F-VASI (29 obs / 99 pts) | `log −127.88`, MAE `2.86 pp`, cov80 `0.960` | `log −128.03`, MAE `2.94 pp`, cov80 `0.960` | `−0.15` nats (`+0.08 pp`) |
| E2 Control-kept LOTO (all 4 trials) | T-VASI (35 obs / 131 pts) | `log −119.03`, MAE `2.40 pp`, cov80 `0.939` | `log −120.88`, MAE `2.53 pp`, cov80 `0.931` | `−1.86` nats (`+0.13 pp`) |
| Time extrapolation (wks ≤ 24 → later) | F-VASI (6 pts, NB-UVB arm) | MAE `2.26 pp`, cov80 `1.000` | MAE `3.88 pp`, cov80 `1.000` | `+1.62 pp` |
| Time extrapolation (wks ≤ 24 → later) | T-VASI (9 pts, incl. wk-48 mono) | MAE `7.14 pp`, cov80 `0.889` | **MAE `5.33 pp`, cov80 `1.000`** | **`−1.81 pp`** |

## What v0.7 localized

1. **Phototherapy contamination of `T50_topical` was real and accounted for ~76% of the facial overshoot.** Decoupling `T50_photo` dropped `T50_topical` from `30.0 → 18.6` weeks on F-VASI (`T50_photo = 29.8` wk) and `25.1 → 15.4` weeks on T-VASI (`T50_photo = 33.7` wk, `P(T50_photo > T50_topical) = 0.897`), cutting TRuE-V facial week-52 ceiling overshoot from `+9.70 pp` to `+2.37 pp` and cutting T-VASI week-24-to-48 time-extrapolation MAE from `7.14 pp` to `5.33 pp`.
2. **A second independent fault remains: extrapolated placebo drift `π · (h(w) − 1)`.** Even with `T50_topical = 18.6` wk, `π` remains `+1.63` (estimated entirely from weeks 4–24 where placebo rises from ~0% to ~3–7%) and continues adding `+0.49` probit units to both vehicle and active arms from week 24 to week 52 — leaving 6 of 8 TRuE-V facial brackets `+1.3` to `+6.7 pp` above ceiling.
3. **Why E1/E2 lost log score exclusively on `NCT03715829`.** On every topical and other oral trial fold (`NCT03099304`, `NCT04052425`, `NCT04057573`, `NCT04927975`, `NCT04818346`), `v0.7` was within `−0.07` to `+0.26` nats of `v0.2`. Nearly the entire E1/E2 log-score penalty (`−1.46` F-VASI, `−1.72` / `−1.71` T-VASI) occurred when holding out `NCT03715829` — the sole multi-week controlled trial — where separating `T50_photo` leaves fewer early-week observations to pin `π`.

Any future revision targeting post-week-24 facial extrapolation must jointly address **both** phototherapy time-course separation (`T50_photo`) and bounding/saturating placebo drift `π` beyond week 24 (where no controlled placebo data exist). Until such a model passes a pre-registered evaluation, **`v0.2` stays the default model**.
