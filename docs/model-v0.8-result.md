# Scenario model v0.8 (phototherapy T50 + week-24-saturated placebo drift): evaluation result (2026-12-06)

- **Pre-registration:** [`docs/model-v0.8-preregistration.md`](model-v0.8-preregistration.md) (SHA-256 sealed in [`forecasts/v0.8-preregistration.sha256`](../forecasts/v0.8-preregistration.sha256) prior to implementing `v0.8` or running any fit)
- **Code:** [`src/vitiligo/models/jak_mbma.py`](../src/vitiligo/models/jak_mbma.py), [`scripts/model/evaluate_v08.py`](../scripts/model/evaluate_v08.py)
- **Artifacts:** [`forecasts/v0.8/evaluation.json`](../forecasts/v0.8/evaluation.json), [`forecasts/v0.8/decision.json`](../forecasts/v0.8/decision.json)
- **Decision:** **Not qualified (`qualify_v08: false`). No `v0.8` prospective forecasts are sealed; `v0.2` remains the default model.**

## Pre-registered qualification table

Both `v0.8` and matched `v0.2` ran with identical NUTS settings (`draws = 1500`, `tune = 2000`, `chains = 4`, `target_accept = 0.995`, `random_seed = 20261014`).

| Criterion | Threshold | Result | Verdict |
|---|---|---|---|
| (a) B1 Manski bounds fix | `≥ 6/8` TRuE-V facial brackets inside, mean overshoot `< +2.37 pp` (`v0.7`), and `8/8` T-VASI inside | F-VASI **`8/8` inside** (`+0.00 pp` overshoot, `−0.00 pp` undershoot); T-VASI `4/8` inside (4 brackets undershot by `−0.9` to `−2.8 pp`) | **Failed** (T-VASI `4/8 < 8/8`) |
| (b) E1 & E2 non-degradation | E1 `Δlog ≥ −1.0` both; E2 cov80 `≥ 0.75`, `ΔMAE ≤ +0.5 pp`, `Δlog ≥ −1.0` both; T-VASI time `ΔMAE ≤ +1.0 pp` | E1 F-VASI `−2.52`, T-VASI **`+1.64`**; E2 F-VASI `−0.21` (`+0.17 pp`), T-VASI `−1.22` (`+0.41 pp`); T-VASI time improved (`−0.38 pp`) | **Failed** (F-VASI E1 `−2.52`, T-VASI E2 `−1.22`) |
| (c) Convergence gate (`v0.8` all fits) | `max_rhat ≤ 1.01`, `min_ess_bulk ≥ 400`, `0` divergences across all 22 `v0.8` fits | **22/22 passed** (`max_rhat ≤ 1.003`, `min_ess_bulk ≥ 1,576`, `0` divergences) | **Passed** |

## Progression across `v0.2` → `v0.7` → `v0.8` on TRuE-V week-52 Manski brackets

### F-VASI (8 informative brackets)

| Trial | Endpoint | Bracket over week-24 group | `v0.2` mean | `v0.7` mean (`T50_photo`) | `v0.8` mean (`+ sat π`) | `v0.8` 95% PI |
|---|---|---:|---:|---:|---:|---:|
| TRuE-V1 (`NCT04052425`) | F-VASI25 | `70.1–91.9%` | `94.6%` (`+2.7`) | `90.1%` (in) | **`81.2%` (in)** | `66.2–94.6%` |
| TRuE-V1 | F-VASI50 | `58.8–80.5%` | `89.0%` (`+8.5`) | `82.1%` (`+1.6`) | **`69.2%` (in)** | `51.0–88.7%` |
| TRuE-V1 | F-VASI75 | `41.2–62.9%` | `74.8%` (`+11.9`) | `64.5%` (`+1.6`) | **`47.3%` (in)** | `28.5–73.0%` |
| TRuE-V1 | F-VASI90 | `25.8–47.5%` | `53.7%` (`+6.2`) | `42.7%` (in) | **`25.8%` (in)** | `11.7–50.4%` |
| TRuE-V2 (`NCT04057573`) | F-VASI25 | `65.8–86.0%` | `94.8%` (`+8.8`) | `90.5%` (`+4.5`) | **`81.9%` (in)** | `67.5–95.2%` |
| TRuE-V2 | F-VASI50 | `59.0–79.3%` | `89.5%` (`+10.2`) | `82.6%` (`+3.3`) | **`70.2%` (in)** | `52.2–89.8%` |
| TRuE-V2 | F-VASI75 | `38.3–58.6%` | `75.5%` (`+16.9`) | `65.3%` (`+6.7`) | **`48.4%` (in)** | `29.5–75.1%` |
| TRuE-V2 | F-VASI90 | `22.1–42.3%` | `54.6%` (`+12.3`) | `43.6%` (`+1.3`) | **`26.7%` (in)** | `12.5–52.2%` |
| **Summary** | **8 facial brackets** | — | **`0/8`** (`+9.70 pp`) | **`2/8`** (`+2.37 pp`) | **`8/8`** (`+0.00 pp`) | **`8/8` overlap** |

### T-VASI (8 informative brackets)

| Trial | Endpoint | Bracket over week-24 group | `v0.2` mean | `v0.7` mean | `v0.8` mean | `v0.8` diff vs floor |
|---|---|---:|---:|---:|---:|---:|
| TRuE-V1 (`NCT04052425`) | T-VASI25 | `60.6–82.4%` | `78.8%` (in) | `72.3%` (in) | **`66.3%` (in)** | — |
| TRuE-V1 | T-VASI50 | `41.6–63.3%` | `54.3%` (in) | `45.9%` (in) | `39.5%` (below) | `−2.1 pp` |
| TRuE-V1 | T-VASI75 | `15.8–37.6%` | `23.7%` (in) | `17.7%` (in) | `14.1%` (below) | `−1.7 pp` |
| TRuE-V1 | T-VASI90 | `2.7–24.4%` | `8.9%` (in) | `6.0%` (in) | **`4.6%` (in)** | — |
| TRuE-V2 (`NCT04057573`) | T-VASI25 | `61.3–81.5%` | `78.6%` (in) | `72.1%` (in) | **`66.0%` (in)** | — |
| TRuE-V2 | T-VASI50 | `39.2–59.5%` | `54.1%` (in) | `45.8%` (in) | **`39.3%` (in)** | — |
| TRuE-V2 | T-VASI75 | `16.7–36.9%` | `23.5%` (in) | `17.5%` (in) | `13.9%` (below) | `−2.8 pp` |
| TRuE-V2 | T-VASI90 | `5.4–25.7%` | `8.8%` (in) | `5.9%` (in) | `4.5%` (below) | `−0.9 pp` |
| **Summary** | **8 body brackets** | — | **`8/8`** | **`8/8`** | **`4/8`** (`8/8` 95% overlap) | max `−2.8 pp` |

## Full-data time-course posteriors (`T50`, `T50_photo`, `π`, `φ`)

| Instrument | `T50_topical` (`v0.2` → `v0.8`) | `T50_photo` (`v0.8`, 95% CI) | `π` (`v0.2` → `v0.8`) | `φ` (`v0.2` → `v0.8`) |
|---|---:|---:|---:|---:|
| **F-VASI** | `30.0` → **`20.8 wk`** | `44.7 wk` (`16.5–126.0`) | `1.67` → `1.58` | `0.02` → **`+0.35`** |
| **T-VASI** | `25.1` → `31.3 wk` | `39.4 wk` (`13.9–121.4`) | `1.40` → `1.47` | `0.59` → `+0.69` |

## E1 & E2: Held-out cross-validation summary

| Back-test | Instrument | `v0.2` (matched) | `v0.8` | `Δ` (`v0.8 − v0.2`) |
|---|---|---|---|---|
| E1 Unseen-trial LOTO (all 5 trials) | F-VASI (37 obs / 101 pts) | `log −185.69`, MAE `7.20 pp`, cov80 `0.931` | `log −188.21`, MAE `7.48 pp`, cov80 `0.911` | `−2.52` nats (`+0.28 pp`) |
| E1 Unseen-trial LOTO (all 4 trials) | T-VASI (44 obs / 128 pts) | `log −143.87`, MAE `2.70 pp`, cov80 `0.969` | **`log −142.23`, MAE `2.62 pp`, cov80 `0.992`** | **`+1.64` nats (`−0.08 pp`)** |
| E2 Control-kept LOTO (all 5 trials) | F-VASI (29 obs / 99 pts) | `log −127.88`, MAE `2.86 pp`, cov80 `0.960` | `log −128.09`, MAE `3.03 pp`, cov80 `0.949` | `−0.21` nats (`+0.17 pp`) |
| E2 Control-kept LOTO (all 4 trials) | T-VASI (35 obs / 131 pts) | `log −119.03`, MAE `2.40 pp`, cov80 `0.939` | `log −120.25`, MAE `2.81 pp`, cov80 `0.931` | `−1.22` nats (`+0.41 pp`) |
| Time extrapolation (wks ≤ 24 → later) | F-VASI (6 pts, NB-UVB arm) | MAE `2.26 pp`, cov80 `1.000` | MAE `14.15 pp`, cov80 `0.500` | `+11.89 pp` |
| Time extrapolation (wks ≤ 24 → later) | T-VASI (9 pts, incl. wk-48 mono) | MAE `7.14 pp`, cov80 `0.889` | MAE `6.76 pp`, cov80 `0.778` | `−0.38 pp` |

## Synthesis across `v0.6`, `v0.7`, and `v0.8` — stopping point

Across three pre-registered, isolated structural experiments on top of `v0.2`, we have mapped the exact identifiability boundary of the current 6-trial ClinicalTrials.gov registry dataset:

1. **Baseline severity (`v0.6`):** With only 3–4 controlled trials posting baseline VASI, severity slopes (`ψ_base`, `ψ_tx`) are not identifiable above prior noise (`−2.79` nats E1).
2. **Phototherapy time-course separation (`v0.7`):** Genuine and reproducible — isolating `T50_photo` removes 76% of `v0.2`'s TRuE-V facial week-52 ceiling overshoot (`+9.70 → +2.37 pp`) and improves T-VASI week-48 extrapolation (`7.14 → 5.33 pp`), while revealing residual extrapolated placebo drift `π`.
3. **Hard week-24 placebo saturation (`v0.8`):** Completely eliminates TRuE-V facial week-52 overshoot (**`8/8` inside, `+0.00 pp` overshoot**, restoring TRuE-V1/V2 F-VASI75 means to `47.3%` and `48.4%` vs. as-observed `52.6%` and `48.0%`) and improves T-VASI unseen-trial LOTO by `+1.64` nats — but hard-zeroing post-week-24 placebo drift slightly undershoots 4 of 8 whole-body T-VASI week-52 brackets (`−0.9` to `−2.8 pp`) and penalizes the held-out `NCT03715829` F-VASI fold (`−2.65` nats).

**Why we stop iterating here rather than tuning a `v0.9` on the same 6 trials.** The registry corpus contains **zero** controlled placebo/vehicle observations beyond week 24 and **zero** monotherapy topical facial observations beyond week 24. Tuning a partial post-week-24 placebo decay factor to thread the needle between TRuE-V's 8 facial and 8 body brackets would be post-hoc overfitting to the exact 8 brackets being checked. Model structure updates wait for genuinely new post-week-24 controlled Phase 3 trial results (Tranquillo, Tranquillo 2, Viti-Up, STOP-V1/V2) to post on ClinicalTrials.gov. Until then, **`v0.2` stays the default model** with its post-week-24 facial extrapolation caveat explicitly flagged.
