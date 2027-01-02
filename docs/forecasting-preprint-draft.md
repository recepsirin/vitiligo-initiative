# Sealed Forecasts and Pre-Registered Models: An Open, Self-Checking Evaluation of JAK-Inhibitor Evidence in Vitiligo

**Version:** v0.3 (December 2026) — `medRxiv`-scoped companion clinical trial forecasting manuscript with model equations, priors, resolved prospective STOP-V T-VASI50 results, `v0.6`–`v0.8` structural isolation series, prospective simple baselines, and data-generated vector figures. Every number cites its source file in the repository. Companion to the evidence-engine manuscript ([`methods-preprint-draft.md`](methods-preprint-draft.md)).  
**Author:** Recep Sirin (Independent Researcher, The Vitiligo Initiative)  
**Repository & Archive:** https://github.com/recepsirin/vitiligo-initiative (Apache 2.0) · Zenodo Archive (`v1.6.1`): https://doi.org/10.5281/zenodo.25452855 (Concept DOI: https://doi.org/10.5281/zenodo.25288392)

---

## Abstract

**Background.** Phase 2 outcomes routinely anchor expectations for Phase 3 Janus kinase (JAK) inhibitor programs in non-segmental vitiligo, yet model-based meta-analyses (MBMAs) are rarely validated on unseen trials and almost never fixed before results become public. We built an open, automated pipeline that harmonizes multi-registry vitiligo trial data, seals predictive distributions for unreported trials ahead of readout, governs every model change by pre-registered cryptographic seals, and scores predictions automatically as structured results post.

**Methods.** We linked every registered vitiligo study of a JAK-family agent across global registries into one arm-by-endpoint-by-week table, enforced strict analysis-population and arm-retention filters, and supplemented posted registry tables with source-linked journal and press-release toplines. A Bayesian ordered-probit MBMA (`v0.2` default) forecasts facial (F-VASI) and whole-body (T-VASI) responder rates by drug, dose, route, phototherapy use, and week. Each forecast is sealed with a SHA-256 digest covering its Monte Carlo draws (`.npz`), input data fingerprint, git commit, and a written check for already-public results. Six sequential structural challengers (`v0.3`–`v0.8`), two prospective simple log-odds baselines (`baseline-pooled` and `baseline-effect`), a value-of-information (VoI) engine, a mechanistic simulator, a durability transfer forecast, and sixteen companion Apache-2.0 transcriptomic, proteomic, repertoire, perturbation, compartment-deconvolution, spatial-interactome, human-genetics, and topical-potency validations covering all 40 viable expression GEO cohorts in the corpus were each SHA-256 pre-registered prior to first execution (`27/27` Apache-2.0/CC-BY seals; `32/32` repo-wide verified seals including segregated `CC BY-NC` Kinome and `HAI-DEF` EmbeddingGemma companions).

**Results.** The harmonized atlas covers 45 studies of 14 JAK-family drugs, including 14 studies with posted results yielding 830 comparable arm-endpoint-week rows. Auditing our initial 15 sealed forecasts uncovered a major operational hazard: 12 already had public press-release or conference toplines despite showing no posted results on ClinicalTrials.gov, and one sponsor's Phase 3 F-VASI75 readouts had gone unnoticed for six months. Across oral Phase 3 programs (ritlecitinib Tranquillo/Tranquillo 2, upadacitinib Viti-Up, povorcitinib STOP-V1/V2), default `v0.2` over-predicted week-48/52 F-VASI75 by 13 to 34 percentage points (pp) and placebo response by 9–15% versus 2–7% observed. Adding hierarchical Phase 3 variance without Phase 3 oral training data (`v0.3`) failed adoption (summed log score −54.29 vs −54.13). Challengers trained on oral Phase 3 toplines (`v0.4`, `v0.5`) improved leave-one-program-out log score to −49.23 and −49.18 (report only) and generalized post hoc to povorcitinib F-VASI75 (−16.0 and −15.9 vs −17.5). On the first resolved prospective sealed test (STOP-V1/V2 week-52 T-VASI50, sealed 2026-10-21 and published 2026-11-02 in *Nature Medicine*), `v0.5` defeated `v0.2` by +4.19 nats (Bayes factor ≈ 66:1; −14.81 vs −19.00; predicted 19.8% active / 5.1% placebo vs observed 18.4%/12.9% active and 6.5%/4.8% placebo). Three subsequent structural isolations (`v0.6` baseline severity: −2.79 nats; `v0.7` phototherapy half-time `T50_photo`: −76% facial Manski ceiling overshoot; `v0.8` `T50_photo` plus week-24-saturated placebo drift: 8/8 facial Manski brackets inside with +0.00 pp overshoot and +1.64 nats T-VASI gain, but 4/8 T-VASI brackets slightly undershot) did not qualify under pre-registered gates, identifying an empirical data wall caused by zero post-week-24 controlled placebo observations. A mechanistic simulator failed its locked exam (−170.6 vs −124.0), an online FDR discovery loop confirmed 4 comparisons (topical ruxolitinib vs vehicle) before abstaining on all 188 open comparisons for insufficient power, and the VoI engine passed its retrospective gate narrowly (Spearman $\rho = 0.53$ pre-registered; $0.68$ after a post-hoc shared-effect fix). Sixty sealed records (59 response-rate forecasts including 18 prospective simple-baseline seals, plus 1 randomized-withdrawal durability forecast) remain tracked automatically, with 0/59 posted to ClinicalTrials.gov as of 2026-12-20.

**Conclusions.** Cryptographic sealing and pre-registered decision rules converted plausible modeling refinements into transparent, auditable negative results while documenting a substantial Phase 2 to Phase 3 efficacy contraction for oral JAK inhibitors in vitiligo. The pipeline provides a reproducible baseline, a live prospective scoreboard comparing hierarchical MBMAs against simple pooling baselines, and a quantitative ranking of which pending readouts will most reduce clinical uncertainty.

---

## 1. Introduction

Model-based meta-analysis (MBMA) is widely used in drug development to extrapolate Phase 2 dose-response curves into Phase 3 expectations, bridge populations, and compare agents across disconnected trials. In dermatology, ordered-probit MBMAs are standard for nested threshold endpoints such as PASI50/75/90 in psoriasis and Facial and Total Vitiligo Area Scoring Index (F-VASI and T-VASI) responder rates in non-segmental vitiligo. Yet published MBMAs share two structural weaknesses. First, validation is almost exclusively retrospective: model structure, covariates, and inclusion rules are refined while viewing the same historical trials used to report accuracy, inflating apparent calibration. Second, when prospective forecasts are made, their exact predictive distributions and underlying datasets are rarely time-stamped and cryptographically locked before readouts appear, leaving no verifiable line between genuine prediction and post-hoc adjustment.

Vitiligo provides an unusually sharp testbed for prospective evidence evaluation. Following the approval of topical ruxolitinib cream in 2022, multiple oral JAK inhibitors (including ritlecitinib, upadacitinib, povorcitinib, and zasocitinib) entered global Phase 3 trials anchored on week-48 or week-52 F-VASI75 and T-VASI50 endpoints. However, published controlled Phase 2 registry data for both topical and oral agents largely terminate at week 24, forcing any week-52 prediction to extrapolate both drug accrual and placebo drift beyond the randomized control window. Moreover, trial results routinely leak into press releases, investor filings, and conference late-breakers months or years before structured tables post on ClinicalTrials.gov, rendering registry status alone an unreliable indicator of whether an endpoint is truly unreported.

To address these gaps, we constructed an open, self-checking forecasting and model-evaluation pipeline for vitiligo JAK inhibitors with four core contributions:

1. **A harmonized, auditable multi-registry evidence pipeline** with explicit rules preventing analysis-population mixing and arm-attrition distortion, paired with worst-case Manski bounds for excluded continuation visits.
2. **Cryptographically sealed prospective forecasts** locking predictive draws, input data hashes, git commit hashes, and written public-results audits prior to readout, scored automatically against ClinicalTrials.gov.
3. **A complete pre-registered model-evolution ledger (`v0.2`–`v0.8` plus prospective simple baselines)** governed by SHA-256-verified decision rules that record negative, partial, and positive results alike without retrospective retuning.
4. **A pre-registered value-of-information (VoI) engine** validated retrospectively on historical updates and deployed prospectively to rank pending trials by their expected reduction in clinical uncertainty.

---

## 2. Methods

### 2.1 Multi-Registry Evidence Base and Harmonization

Every registered clinical study of a JAK-family inhibitor in vitiligo was linked across ClinicalTrials.gov, EU Clinical Trials Information System (CTIS), EudraCT, and WHO ICTRP into a single trial atlas (`vitiligo report jak`; [`docs/findings.md`](findings.md)). Posted structured results from ClinicalTrials.gov were parsed into a harmonized arm-by-endpoint-by-week table (`vitiligo report jak-arms`; [`docs/jak-scenario-model.md`](jak-scenario-model.md)). To capture randomized evidence reported only outside structured registry tables, we maintained three strictly separated curation layers ([`curation/README.md`](../curation/README.md)):

- **Journal paper rows (`curation/paper-results.json`):** manually extracted responder counts anchored to printed table cells and tagged with their exact analysis population (`nri` for non-responder imputation versus `as_observed`).
- **Frozen Phase 3 toplines (`curation/topline-results.json`):** public week-48/52 oral Phase 3 rates for Tranquillo (`NCT05583526`), Tranquillo 2 (`NCT06072183`), and Viti-Up Studies 1 and 2 (`NCT06118411`), used exclusively by challengers `v0.4` and `v0.5`.
- **Unmodeled pending toplines (`curation/topline-pending.json`):** public readouts excluded from all model training (notably Incyte's STOP-V1 and STOP-V2 week-52 F-VASI75 rates), preserved solely for out-of-sample auditing.

Two formal data-hygiene filters enforce longitudinal validity across all post-correction fits (`ModelFilters` in [`src/vitiligo/models/jak_mbma.py`](../src/vitiligo/models/jak_mbma.py)):

1. **Analysis-population anchor rule:** A trial's time course is valid only if consecutive visits use the same missing-data estimand. Across 69 posted VASI responder measures, 35 report as-observed completers, 3 report non-responder imputation (NRI), and 12 report multiple imputation. Because TRuE-V1/V2 (`NCT04052425`, `NCT04057573`) report imputed rates over all randomized patients at week 24 (e.g., 30.9% of 222) but as-observed completers at week 52 (48.0% of 177), each trial contributes only observations matching the analysis population at its reference week (week 24 or nearest primary endpoint). Subgroup rows and post-reassignment extension periods (such as `NCT03099304` after week 24) are excluded.
2. **80% arm-retention rule:** Within each assessor type (central reads preferred over local reads), any observation whose denominator falls below 80% of the largest group reported for that arm and endpoint is dropped to prevent survivorship-bias inflation (e.g., `NCT05247489` dropping from $n = 16$ at week 4 to $n = 6$ at week 48).

Where a continuation period is excluded from model fitting for switching to an as-observed denominator (specifically TRuE-V1/V2 week 52), the excluded rows remain informative through assumption-free **Manski partial-identification bounds** ([`src/vitiligo/reports/bounds.py`](../src/vitiligo/reports/bounds.py)). If $r$ of $n_{\text{obs}}$ assessed patients respond out of $N_{\text{ref}}$ patients in the arm's week-24 reference cohort, the true response rate over $N_{\text{ref}}$ is strictly bounded by $[r / N_{\text{ref}},\; (r + N_{\text{ref}} - n_{\text{obs}}) / N_{\text{ref}}]$, regardless of why unassessed patients left. Any model prediction falling above the ceiling or below the floor fails a deterministic logical bound without requiring any missing-at-random assumption.

### 2.2 Bayesian Ordered-Probit Scenario Model (`v0.2` through `v0.8`)

Following NICE Technical Support Document conventions for nested dermatology responder thresholds, each instrument (F-VASI and T-VASI) is modeled independently using a Bayesian hierarchical ordered-probit MBMA ([`src/vitiligo/models/jak_mbma.py`](../src/vitiligo/models/jak_mbma.py)). For arm $a$ in trial $t$ evaluated at week $w$, the latent probability of achieving at least threshold $k \in \{25, 50, 75, 90\}$ is:

$$P(\text{improvement} \ge k \mid a, t, w) = \Phi\!\Big(\mu_t + \pi \cdot g(w) + D_a \cdot h_a(w) - c_k\Big)$$

where $\Phi$ is the standard normal cumulative distribution function, $c_k$ are ordered cut-points shared across trials (anchored at $c_{50} = 0$ with positive increments $\Delta c_j > 0$), $\mu_t$ is the trial baseline at week 24, $\pi \cdot g(w)$ models placebo/vehicle drift over time (zero at week 24), and $D_a \cdot h_a(w)$ is the active treatment effect along a saturating Emax-style time course normalized to unity at week 24:

$$h(w; T_{50}) = \frac{w}{w + T_{50}} \cdot \frac{24 + T_{50}}{24}, \qquad h(24; T_{50}) = 1$$

In the default specification (`v0.2`), $g(w) = h_{\text{route}(t)}(w) - 1$, $h_a(w) = h_{\text{route}(t)}(w)$ with route-specific half-times $T_{50,\text{oral}}$ and $T_{50,\text{topical}}$, and the active treatment predictor ($D_a = 0$ for control arms) decomposes as:

$$D_a = \alpha_{\text{agent}(a)} + \beta_{\text{agent}(a)} \log\!\left(\frac{\text{dose}_a}{\text{dose}_{\text{ref}}}\right) + \lambda \cdot \mathbb{I}[\text{loading}_a] + \phi \cdot \mathbb{I}[\text{phototherapy}_a] + \varepsilon_a$$

where agent effects $\alpha_{\text{agent}}$ are partially pooled around route-specific class means $\alpha_{\text{route}}$ (oral vs topical), dose slopes $\beta_{\text{agent}}$ scale against each agent's highest studied daily dose (concentration $\times$ daily applications for creams), and uncontrolled single-arm trials receive unpooled baselines $\mu_t \sim \mathcal{N}(-1.5, 2.5)$ so they inform time-course curvature and within-trial contrasts without distorting absolute drug effects. Because nested responder bands observed at the same arm and visit are mutually dependent (every F-VASI90 responder is also an F-VASI75 responder), the likelihood factorizes as an exact chain of conditional binomials equivalent to a multinomial over disjoint response intervals.

Table 1 lists the exact prior distributions for `v0.2` and every pre-registered challenger `v0.3` through `v0.8`.

| Model | Scope / Structural Addition | Exact Parameterization & Priors | Pre-Registration |
|---|---|---|---|
| **`v0.2` (default)** | Core ordered-probit MBMA; route-specific $T_{50}$ | $\mu_0 \sim \mathcal{N}(-1.5, 1.0)$; $\sigma_\mu \sim \text{HN}(1.0)$; unpooled $\mu_t \sim \mathcal{N}(-1.5, 2.5)$; $\pi \sim \mathcal{N}(0, 1.0)$; $\Delta c \sim \text{HN}(1.5)$; $\alpha_{\text{route}} \sim \mathcal{N}(1.0, 1.0)$; $\omega_\alpha \sim \text{HN}(0.5)$; $\beta_{\text{class}} \sim \mathcal{N}(0.3, 0.3)$; $\omega_\beta \sim \text{HN}(0.3)$; $\lambda, \phi \sim \mathcal{N}(0, 0.5)$; $\tau \sim \text{HN}(0.3)$; $T_{50,\text{route}} \sim \text{LogNormal}(\log 20, 0.7)$ | Post-backtest default ([`jak-scenario-model.md`](jak-scenario-model.md)) |
| **`v0.3`** | Trial-by-treatment variance + Phase 3 shift + NRI paper rows (no Phase 3 oral toplines) | Adds $\gamma_t \sim \mathcal{N}(0, \sigma_\gamma)$, $\sigma_\gamma \sim \text{HN}(0.5)$ and $\kappa_{\text{route}} \cdot \mathbb{I}[\text{Ph3}]$, $\kappa_{\text{route}} \sim \mathcal{N}(0, 0.5)$ to $D_a$; `target_accept = 0.995` (amended prior to scoring) | [`model-v0.3-preregistration.md`](model-v0.3-preregistration.md) |
| **`v0.4`** | `v0.3` trained with frozen Phase 3 oral toplines | Identical structure and priors to `v0.3`; includes `curation/topline-results.json` | [`model-v0.4-preregistration.md`](model-v0.4-preregistration.md) |
| **`v0.5`** | `v0.4` with route-specific placebo/vehicle baselines | Replaces shared $\mu_0$ with $\mu_{0,\text{route}} \sim \mathcal{N}(-1.5, 1.0)$ for oral placebo vs topical vehicle | [`model-v0.5-preregistration.md`](model-v0.5-preregistration.md) |
| **`v0.6`** | `v0.2` + arm-level baseline VASI severity covariates | Adds $\psi_{\text{base}} x_a + \psi_{\text{tx}} x_a \cdot h(w)$ where $x_a = \log_2(s_a / s_{\text{ref}})$; $\psi_{\text{base}}, \psi_{\text{tx}} \sim \mathcal{N}(0, 0.5)$ | [`model-v0.6-preregistration.md`](model-v0.6-preregistration.md) |
| **`v0.7`** | `v0.2` + separate phototherapy time-course half-time | Adds $T_{50,\text{photo}} \sim \text{LogNormal}(\log 20, 0.7)$ for `phototherapy == True` arms, decoupling monotherapy $T_{50,\text{route}}$ | [`model-v0.7-preregistration.md`](model-v0.7-preregistration.md) |
| **`v0.8`** | `v0.7` + week-24-saturated route placebo drift | Keeps $T_{50,\text{photo}}$ strictly on active `h_arm(w, a)` and sets $g(w) = \mathbb{I}[w < 24]\,(h_{\text{route}}(w) - 1)$, holding placebo flat past week 24 | [`model-v0.8-preregistration.md`](model-v0.8-preregistration.md) |

All fits sample 4 NUTS chains $\times$ 1,500 posterior draws in PyMC and must pass a strict automated convergence gate: $\max \hat{R} \le 1.01$, minimum bulk effective sample size (ESS) $\ge 400$, and $0$ divergent transitions. If any criterion fails, the prediction interface refuses to emit a forecast.

### 2.3 Prospective Simple Baselines (`baseline-pooled` and `baseline-effect`)

A hierarchical MBMA justifies its complexity only if it outperforms elementary statistical pooling on unseen trials. Because earlier back-test comparisons against simple baselines were conducted post hoc ([`docs/jak-scenario-model.md`](jak-scenario-model.md#compared-with-simple-baselines)), we pre-registered two NumPy-only Student-$t$ predictive pooling baselines on the log-odds scale ([`docs/baseline-prospective-preregistration.md`](baseline-prospective-preregistration.md); [`src/vitiligo/models/baseline.py`](../src/vitiligo/models/baseline.py)), fitted over Jeffreys-corrected proportions $(r + 0.5) / (n + 1)$ from the filtered dataset (`model_inputs_v03` with toplines and papers, restricted via pre-commit amendment to mature visits `week >= 24` so early zero-response visits do not corrupt mature primary endpoints):

1. **`baseline-pooled`:** draws independent control and active rates from route-matched (and week-matched where $m_a \ge 2$) Student-$t$ predictive distributions $p = \text{expit}(\bar{z} + s\sqrt{1 + 1/m}\,t_{m-1})$, with no dose-response, time-course, agent hierarchy, or active-control correlation.
2. **`baseline-effect`:** draws a pooled control log-odds $z_c$ plus a pooled within-trial active-minus-control log-odds lift $\delta$, setting $p_{\text{active}} = \text{expit}(z_c + \delta)$ to preserve trial correlation without modeling dose, time, or drug identity.

Both baselines sealed $N = 6{,}000$ predictive draws (`seed = 20261204`) for all 9 remaining unreported targets (the 7 deciding scoreboard targets plus 2 China Phase 3 povorcitinib targets; STOP-V1/V2 were excluded as already public) under an explicit decision rule: if a simple baseline achieves a higher summed log predictive score than the winning Bayesian MBMA on resolved targets (or on the whole-body T-VASI subset), the MBMA has not earned its complexity on that endpoint.

### 2.4 Cryptographic Sealing, Public-Results Auditing, and Pre-Registration Governance

Forecast targets are derived automatically from registered designs (`registry_targets`) requiring a randomized active arm, a matched placebo or vehicle arm, a disclosed numeric dose, and a VASI responder endpoint. Each forecast writes two linked artifacts via `write_forecast`: a compressed `.npz` array of predictive draws and a `.json` envelope containing the SHA-256 hash of the draws, the `data_sha256` fingerprint of the exact training table, model priors and diagnostics, a mandatory written audit for already-public results (`--public-results-check`), the git commit SHA (enforced since 2026-10-21; sealing aborts if model code is dirty), and an outer content SHA-256 seal.

Every methodological plan is sealed in `forecasts/*.sha256` (or `lab/simulator/results/preregistration.sha256`) before its first fit or evaluation. Later clarifications are permitted strictly as appended `## Amendments` entries, and `scripts/model/verify_preregistrations.py` strips the amendments section back to `"None yet."` to verify all **23 cryptographic seals** automatically (Table 2).

| # | Pre-Registration Document | Scope | Verification Seal | Outcome |
|---:|---|---|---|---|
| 1 | [`lab/simulator/PREREGISTRATION.md`](../lab/simulator/PREREGISTRATION.md) | Mechanistic patient-level simulator | `lab/simulator/results/preregistration.sha256` | Failed locked exam |
| 2 | [`docs/model-v0.3-preregistration.md`](model-v0.3-preregistration.md) | MBMA `v0.3` (Phase 3 structure, no toplines) | `forecasts/v0.3-preregistration.sha256` | Not adopted |
| 3 | [`docs/model-v0.4-preregistration.md`](model-v0.4-preregistration.md) | MBMA `v0.4` (`v0.3` + oral toplines) | `forecasts/v0.4-preregistration.sha256` | Challenger (pending 7 targets) |
| 4 | [`docs/model-v0.5-preregistration.md`](model-v0.5-preregistration.md) | MBMA `v0.5` (`v0.4` + route baselines) | `forecasts/v0.5-preregistration.sha256` | Challenger (won sealed STOP-V) |
| 5 | [`docs/model-v0.6-preregistration.md`](model-v0.6-preregistration.md) | MBMA `v0.6` (arm baseline VASI slopes) | `forecasts/v0.6-preregistration.sha256` | Not adopted |
| 6 | [`docs/model-v0.7-preregistration.md`](model-v0.7-preregistration.md) | MBMA `v0.7` (separate `T50_photo`) | `forecasts/v0.7-preregistration.sha256` | Not adopted |
| 7 | [`docs/model-v0.8-preregistration.md`](model-v0.8-preregistration.md) | MBMA `v0.8` (`T50_photo` + saturated $\pi$) | `forecasts/v0.8-preregistration.sha256` | Not qualified |
| 8 | [`docs/voi-preregistration.md`](voi-preregistration.md) | Retrospective VoI gate | `forecasts/voi-preregistration.sha256` | Passed narrowly |
| 9 | [`docs/voi-ranking-preregistration.md`](voi-ranking-preregistration.md) | Prospective VoI ranking of pending trials | `forecasts/voi-ranking-preregistration.sha256` | Sealed, pending readouts |
| 10 | [`docs/durability-forecast-preregistration.md`](durability-forecast-preregistration.md) | Tranquillo LTE randomized withdrawal | `forecasts/durability-forecast-preregistration.sha256` | Sealed, pending readout |
| 11 | [`docs/durability/trm-cross-cohort-preregistration.md`](durability/trm-cross-cohort-preregistration.md) | 1 mm biopsy $S_{\text{TRM}}$ validation | `forecasts/trm-cross-cohort-preregistration.sha256` | Assay detection failure (1 mm) |
| 12 | [`docs/durability/trm-singlecell-deconvolution-preregistration.md`](durability/trm-singlecell-deconvolution-preregistration.md) | `GSE298871` single-cell `S1PR1` / $S_{\text{McSC}}$ deconvolution | `forecasts/trm-singlecell-deconvolution-preregistration.sha256` | Endothelial `S1PR1` proven (90.7%); $S_{\text{McSC}}$ replicated |
| 13 | [`docs/repigmentation/follicular-reservoir-preregistration.md`](repigmentation/follicular-reservoir-preregistration.md) | 1 mm biopsy $S_{\text{McSC}}$ validation | `forecasts/follicular-reservoir-preregistration.sha256` | Passed (`MCSC_1MM_BULK_READY`) |
| 14 | [`docs/baseline-prospective-preregistration.md`](baseline-prospective-preregistration.md) | Prospective simple log-odds baselines | `forecasts/baseline-prospective-preregistration.sha256` | Sealed, pending readouts |
| 15 | [`docs/spread/blood-biomarker-preregistration.md`](spread/blood-biomarker-preregistration.md) | 4-cohort peripheral blood biomarker audit | `forecasts/blood-biomarker-preregistration.sha256` | Null bulk (`0/4`); blood exploratory |
| 16 | [`docs/durability/spatial-visium-preregistration.md`](durability/spatial-visium-preregistration.md) | 8 µm Visium HD spatial proof (`GSE326094`) | `forecasts/spatial-visium-preregistration.sha256` | Vascular `S1PR1` (`19.4x`, `46` vs `0`); $S_{\text{McSC}}$ `6th` cohort |
| 17 | [`docs/durability/human-perturbation-preregistration.md`](durability/human-perturbation-preregistration.md) | Causal human perturbations (`GSE234070`, `GSE129921`) | `forecasts/human-perturbation-preregistration.sha256` | `JAK1` KD `68%` (`15.3%` rev.); melanocyte dediff. & `5.6x` `PDE4B` |
| 18 | [`docs/durability/multi-context-human-preregistration.md`](durability/multi-context-human-preregistration.md) | Multi-context human TCRβ, neutrophils, HCQ, `n=1` skin | `forecasts/multi-context-human-preregistration.sha256` | Skin TCR `69.4x` vs blood (`0/2,160` public); neutrophil `PDE4B -1.10` |
| 19 | [`docs/repigmentation/melanocyte-staging-phenol-preregistration.md`](repigmentation/melanocyte-staging-phenol-preregistration.md) | Melanocyte staging (`GSE45226`) & phenols (`GSE31641`) | `forecasts/melanocyte-staging-phenol-preregistration.sha256` | Progenitor $S_{\text{McSC}}$ vs mature `MEL_DIFF`; phenol UPR orthogonal |
| 20 | [`docs/durability/lineage-blister-trm-specificity-preregistration.md`](durability/lineage-blister-trm-specificity-preregistration.md) | Lineage $S_{\text{McSC}}$, blister Olink, FACS `Pmel` $S_{\text{TRM}}$ | `forecasts/lineage-blister-trm-specificity-preregistration.sha256` | Ectodermal `AUROC 1.00`; `IL-15RA 11/12`; FACS `S1pr1 -4.69` |
| 21 | [`docs/repigmentation/mitf-niche-uvb-vitiligo-preregistration.md`](repigmentation/mitf-niche-uvb-vitiligo-preregistration.md) | `Mitf`–ISG McSC, skin niche, 3× UVB, hairless vitiligo | `forecasts/mitf-niche-uvb-vitiligo-preregistration.sha256` | `Mitf+/-` `12/12` ISGs; myeloid `Il1b 179x`; hairless `AUROC 1.00` |
| 22 | [`docs/durability/human-trm-fluoxetine-microbiome-preregistration.md`](durability/human-trm-fluoxetine-microbiome-preregistration.md) | Human 4-tissue `CD8+` scRNA+scTCR, fluoxetine, microbiome | `forecasts/human-trm-fluoxetine-microbiome-preregistration.sha256` | `78.4%` skin clones absent in blood; `ABX` rescue; ear skin `AUROC 1.00` |
| 23 | [`docs/durability/pmel-sctrm-tolerance-uvb-canine-preregistration.md`](durability/pmel-sctrm-tolerance-uvb-canine-preregistration.md) | Multi-organ `Pmel` scTRM, tolerance, UVB scMyeloid, canine | `forecasts/pmel-sctrm-tolerance-uvb-canine-preregistration.sha256` | Splenic tolerance distinct; UVB myeloid `Il1b 10.8x`; canine `AUROC 1.00` |

Forecasts are scored automatically by `vitiligo discover check-forecasts forecasts` using the exact log predictive probability of observed active and control responder counts averaged across sealed Monte Carlo draws:

$$\text{LogScore} = \log\!\left(\frac{1}{S}\sum_{s=1}^{S} \text{Binom}(r_a \mid n_a, p_{a,s})\,\text{Binom}(r_c \mid n_c, p_{c,s})\right)$$

Under the pre-registered `v0.4`/`v0.5` governance rule, only the **7 deciding scoreboard targets** (pediatric ruxolitinib cream `NCT06548360` and `NCT06804811`, Tranquillo week 24, and Tranquillo 2 50 mg week 52) govern replacement of the `v0.2` default once at least 4 targets scored by every compared model post structured results. Forecasts sealed later (including STOP-V T-VASI50 and China Phase 3 povorcitinib `NCT07865312`) are scored transparently on record without altering the deciding rule.

### 2.5 Value-of-Information Engine and Weekly Automated Watch

To prioritize which pending trials will most reduce decision uncertainty, we implemented an importance-reweighting VoI engine (`src/vitiligo/discovery/voi.py`; [`forecasts/voi/README.md`](../forecasts/voi/README.md)) estimating the expected variance reduction (EVR) of fixed oral and topical Phase 3 response-rate questions under hypothetical trial outcomes drawn from the posterior predictive distribution. Following a post-hoc bug fix verified against exact Beta-Binomial integration (`v1.1`), arm log-likelihoods within the same hypothetical trial are summed across shared new-trial random effects ($\mu_{\text{new}}, \gamma_{\text{new}}$) prior to Monte Carlo averaging. A second diagnostic computes the **mutual information** (in nats) between a pending trial's outcome and model identity among `{v0.2, v0.4, v0.5}` directly from sealed predictive draws.

Every week, an automated workflow runs `vitiligo discover check-forecasts` and `vitiligo discover watch`, which recomputes model-discrimination rankings at registered arm sizes, scans Europe PMC preprints/papers, ClinicalTrials.gov trial updates, and SEC EDGAR filings for new readouts, and logs every lead in [`forecasts/watch-triage.md`](../forecasts/watch-triage.md).

### 2.6 Companion Pre-Registered Evaluations: Simulator, Discovery Loop, and Durability Transfer

Three companion studies share the same cryptographic pre-registration infrastructure:

- **Mechanistic simulator (`lab/simulator/`):** a patient-level simulation of melanocyte repigmentation evaluated on a locked historical exam against the `v0.2` MBMA benchmark.
- **Online FDR-controlled discovery loop (`docs/discovery-loop-plan.md`, `forecasts/ledger-export.json`):** an alpha-investing hypothesis ledger testing clinical comparisons on held-out trials with explicit power gating so underpowered comparisons abstain without consuming error budget.
- **Durability transfer forecast (`docs/durability-forecast-preregistration.md`):** tests whether topical ruxolitinib randomized-withdrawal retention (TRuE-V, `NCT04052425`/`NCT04057573`) transfers to oral ritlecitinib withdrawal in **Tranquillo LTE** (`NCT06163326`, primary completion estimated 2027-03). Two TRuE-V bounding analogs (Analog A: loss of F-VASI90, 1-year retention 0.274, HR 0.316; Analog B: relapse below F-VASI75 from $\ge$ F-VASI90, 1-year retention 0.734, HR 0.422) were combined 2:1 on the logit and log-HR scales with added topical-to-oral transfer uncertainty ($\text{SD}_{\text{logit}} = 0.5$, $\text{SD}_{\log\text{HR}} = 0.4$), sealing 20,000 draws (`seed = 20261023`) to be scored against an uninformed $\log\text{HR} \sim \mathcal{N}(0, 1)$ benchmark.

---

## 3. Results

### 3.1 Registry Status Is an Unreliable Marker of Unreported Trials

Auditing our initial batch of 15 forecasts sealed on 2026-10-14 ([`forecasts/TOPLINE-CHECK-2026-10-14.md`](../forecasts/TOPLINE-CHECK-2026-10-14.md)) revealed that **12 of 15 already had public topline results** via sponsor press releases or conference late-breakers (AbbVie Viti-Up release 2025-10-29; Pfizer Tranquillo release 2026-07-30 and EADV 2026 LB-161 on 2026-10-03), even though none had posted results on ClinicalTrials.gov. A follow-up SEC Form 8-K audit on 2026-10-21 further uncovered Incyte's STOP-V1 and STOP-V2 week-52 F-VASI75 toplines (published 2026-04-28), which had remained unnoticed for six months because ClinicalTrials.gov masked the dose as "Dose A" and showed no posted results. All 12 contaminated forecasts were immediately reclassified as non-prospective on record, and a mandatory `--public-results-check` audit covering press releases, conference abstracts, and filings was added to the sealing gate.

### 3.2 The Phase 2 to Phase 3 Oral JAK Gap and Leave-One-Program-Out Calibration

Across every oral JAK inhibitor Phase 3 program with week-48 or week-52 readouts, observed efficacy fell well below Phase 2-anchored expectations from default `v0.2` (Figure 1; [`forecasts/TOPLINE-CHECK-2026-10-14.md`](../forecasts/TOPLINE-CHECK-2026-10-14.md), [`forecasts/povorcitinib-phase3/README.md`](../forecasts/povorcitinib-phase3/README.md)):

- **Facial over-prediction:** `v0.2` over-predicted oral Phase 3 F-VASI75 medians by **13 to 34 percentage points**: Tranquillo 50 mg (45.8% predicted vs 12.5% observed, outside the 80% interval 14–84%), Tranquillo 2 100 mg (56.0% vs 21.9%), Viti-Up Studies 1 and 2 15 mg (37.9% vs 25.2% and 23.4%), and STOP-V1/V2 povorcitinib 30 mg (46.6% vs 18.9% in both trials, a 28 pp overshoot). In contrast, topical ruxolitinib cream showed no Phase 2 to Phase 3 contraction (~30% F-VASI75 at week 24 in both phases).
- **Placebo over-extrapolation:** `v0.2` extrapolated week-48/52 oral placebo rates to **9–15%** (15.5–15.7% on T-VASI50) versus **2–7%** observed across all six trials, causing `v0.2` to mispredict the active-versus-placebo direction on ritlecitinib T-VASI50 ($P(\text{active} > \text{placebo}) = 0.37$ and $0.49$).

Adding trial-by-treatment variance ($\gamma_t$) and a Phase 3 shift ($\kappa_{\text{route}}$) without Phase 3 oral training data (`v0.3`) failed its pre-registered adoption gate (summed E1 log score **−54.29** vs `v0.2`'s **−54.13** across the 6 pairs with draw-based `v0.2` scores; [`forecasts/v0.3/README.md`](../forecasts/v0.3/README.md)): model structure alone cannot learn a systematic bias absent from its training data. When trained with the frozen ritlecitinib and upadacitinib toplines, `v0.4` and `v0.5` improved leave-one-program-out (LOPO, report-only) log score by nearly +5 nats (**−49.23** and **−49.18** vs **−54.13**; `forecasts/v0.4/lopo.json`, `forecasts/v0.5/lopo.json`). On a third oral program whose facial data neither model had seen (STOP-V1/V2 F-VASI75, computed post hoc on 2026-10-21), `v0.4` (median 29.6% / 5.5%, log score **−16.0**) and `v0.5` (25.9% / 4.0%, **−15.9**) again outperformed `v0.2` (46.6% / 9.4%, **−17.5**), confirming cross-program generalization of the Phase 3 shift.

![Figure 1. Oral Phase 3 Calibration: v0.2 Default vs. v0.4 and v0.5 Challengers](figures/forecasting/fig1_oral_phase3_forecast_vs_observed.svg)

**Figure 1.** Forecast medians and 80% predictive intervals for active (solid circles, solid bars) and placebo (hollow circles, dashed bars) arms across six oral JAK inhibitor Phase 3 trials for default `v0.2` (blue) and challengers `v0.4` (amber) and `v0.5` (emerald), compared against observed responder rates (black solid and hollow diamonds). **A.** Week-48/52 F-VASI75; Tranquillo and Viti-Up panels show leave-one-program-out predictions, and STOP-V1/V2 show out-of-sample post-hoc checks (no model contains povorcitinib facial data). **B.** Week-48/52 T-VASI50; green-highlighted STOP-V1 and STOP-V2 rows mark the first resolved prospectively sealed head-to-head test (`v0.5` beat `v0.2` by +4.19 nats). Generated directly from committed JSON outputs by [`scripts/model/make_forecasting_figures.py`](../scripts/model/make_forecasting_figures.py).

### 3.3 Resolved Prospective Test: STOP-V1 and STOP-V2 Week-52 T-VASI50

On 2026-10-21, when Incyte's SEC filing reported STOP-V1 and STOP-V2 T-VASI50 only as statistically significant without numeric rates, we cryptographically sealed week-52 T-VASI50 forecasts for both trials under `v0.2`, `v0.4`, and `v0.5` ([`forecasts/povorcitinib-phase3/sealed/`](../forecasts/povorcitinib-phase3/sealed/)). On 2026-11-02, the primary *Nature Medicine* publication (Ezzedine et al., DOI `10.1038/s41591-026-04739-2`) disclosed the exact week-52 T-VASI50 responder rates: **18.4% vs 6.5%** ($P = 0.0003$) in STOP-V1 (`NCT06113445`, $N = 467$) and **12.9% vs 4.8%** ($P < 0.0001$) in STOP-V2 (`NCT06113471`, $N = 449$).

Evaluated on the sealed Monte Carlo draws under the registered 1:1 allocation (`forecasts/povorcitinib-phase3/check.json`), **`v0.5` won decisively by +4.19 nats (Bayes factor ≈ 66:1)** over default `v0.2`:

| Model | Sealed Active Median (80% PI) | Sealed Placebo Median (80% PI) | STOP-V1 Log Score | STOP-V2 Log Score | Combined Log Score (1:1) | $\Delta$ vs `v0.2` |
|---|---|---|---:|---:|---:|---:|
| **`v0.5` (challenger)** | **19.8%** (4.4–49.9%) | **5.1%** (2.1–11.9%) | **−7.61** | **−7.20** | **−14.81** | **+4.19 nats** |
| **`v0.4` (challenger)** | 21.5% (5.0–53.9%) | 6.3% (2.6–14.3%) | −7.65 | −7.38 | −15.04 | +3.96 nats |
| **`v0.2` (default)** | 16.7% (3.1–51.7%) | 15.7% (8.7–28.3%) | −9.41 | −9.58 | −19.00 | 0.00 nats |

The calibration contrast is stark. Under `v0.5`, observed STOP-V1 active response (18.4%) landed at the 46.5th percentile of the predictive distribution (median 19.8%), and STOP-V2 placebo response (4.8%) landed at the 45.1st percentile (median 5.1%). Under `v0.2`, extrapolated placebo drift (median 15.7%) pushed both observed placebo arms into the extreme lower tails (4.6th and 2.5th percentiles) and eliminated nearly all predicted active-over-placebo separation (16.7% vs 15.7%). Because exact per-arm denominators are not yet posted in ClinicalTrials.gov, sensitivity scoring across 2:1 and 3:1 allocation ratios confirmed that `v0.5` retains a **+3.95 nat** and **+3.49 nat** advantage over `v0.2`. Because STOP-V was sealed outside the original 7-target deciding set, `v0.2` remains the repository default until at least 4 of those 7 targets post structured results.

### 3.4 Pre-Registered Structural Isolation Series (`v0.6`–`v0.8`) and Manski Bounds

Following the 2026-10-25 analysis-population correction, TRuE-V1/V2 week-52 as-observed rows were excluded from model fitting and repurposed as assumption-free Manski partial-identification checks ([`docs/jak-scenario-model.md`](jak-scenario-model.md#checked-against-what-the-data-can-bound)). Default `v0.2` passed **8/8** whole-body T-VASI brackets but overshot **all 8/8** informative facial F-VASI brackets above their deterministic ceilings by **+2.6 to +16.7 pp** (mean **+9.70 pp**). To diagnose and test candidate structural explanations without post-hoc fishing, we executed three strictly sequential, SHA-256 pre-registered structural isolations (Figure 2):

1. **`v0.6` (arm-level baseline VASI severity; [`docs/model-v0.6-result.md`](model-v0.6-result.md)):** Using deterministically extracted baseline F-VASI and T-VASI tables across 8 vitiligo trials (64 arm-metric rows), adding prognostic ($\psi_{\text{base}}$) and treatment-interaction ($\psi_{\text{tx}}$) severity slopes degraded unseen-trial LOTO log score by **−2.79 nats combined** (−0.59 F-VASI, −2.20 T-VASI) because only 3–4 controlled trials post baseline VASI, leaving both slopes unidentifiable (95% credible intervals straddling zero). **Verdict: not adopted.**
2. **`v0.7` (isolated phototherapy half-time `T50_photo`; [`docs/model-v0.7-result.md`](model-v0.7-result.md)):** Decoupling phototherapy combination arms (`NCT05247489` ruxolitinib + NB-UVB, the sole remaining F-VASI observations past week 24) dropped topical monotherapy $T_{50,\text{topical}}$ from 30.0 to 18.6 weeks on F-VASI (25.1 to 15.4 weeks on T-VASI; $P(T_{50,\text{photo}} > T_{50,\text{topical}}) = 0.897$), cut mean TRuE-V facial ceiling overshoot by **76%** (**+9.70 to +2.37 pp**, moving `2/8` brackets inside while preserving `8/8` T-VASI inside), and improved T-VASI week-24-to-48 time MAE by 1.81 pp (7.14 to 5.33 pp). However, `v0.7` lost −1.29 nats (F-VASI) and −1.69 nats (T-VASI) on E1 LOTO and left 6/8 facial brackets +1.3 to +6.7 pp above ceiling because placebo drift $\pi \cdot (h(w) - 1)$ ($\pi \approx 1.63$, estimated purely from weeks 4–24) continued extrapolating beyond week 24. **Verdict: not adopted.**
3. **`v0.8` (`T50_photo` plus week-24-saturated route placebo drift; [`docs/model-v0.8-result.md`](model-v0.8-result.md)):** Holding placebo drift flat past week 24 ($g(w) = 0$ for $w \ge 24$) and decoupling $\pi$ from `T50_photo` eliminated 100% of TRuE-V facial ceiling overshoot (**8/8 facial brackets inside**, **+0.00 pp** overshoot; TRuE-V1/V2 F-VASI75 predicted 47.3% / 48.4%) and beat `v0.2` by **+1.64 nats** on unseen-trial T-VASI E1. However, completely zeroing placebo drift past week 24 slightly undershot 4 of 8 whole-body T-VASI brackets by −0.9 to −2.8 pp (`4/8` inside) and lost −2.52 nats on F-VASI E1 (driven by the `NCT03715829` fold). **Verdict: not qualified.**

Taken together, `v0.7` and `v0.8` bracket the exact functional cause of week-52 extrapolation error while proving an empirical identifiability wall: with **zero** controlled placebo observations beyond week 24 in posted registry data, neither constant placebo drift (`v0.7`) nor hard saturation at week 24 (`v0.8`) can be tuned reliably from existing data. Following our pre-registered governance discipline, we halted structural iteration (no retrospective `v0.9` tuning on the same six trials) and await Phase 3 week-48/52 controlled tables.

![Figure 2. Pre-Registered Model Evolution (v0.3–v0.8): Log-Score Ledger and Week-52 Extrapolation](figures/forecasting/fig2_preregistered_model_timeline.svg)

**Figure 2.** Pre-registered model-evolution ledger (`v0.3`–`v0.8`). **A.** Held-out and prospective $\Delta$ log predictive score versus default `v0.2` (in nats; positive values favor the challenger). Every structural refinement was SHA-256 sealed prior to fitting; amber bars denote report-only LOPO evaluations for pending challengers `v0.4`/`v0.5`, the emerald bar marks `v0.5`'s resolved prospective STOP-V T-VASI50 victory (+4.19 nats, BF ≈ 66), red bars denote rejected structural changes (`v0.3`, `v0.6`, `v0.7`, `v0.8` F-VASI), and the blue bar notes `v0.8`'s isolated T-VASI E1 gain (+1.64 nats). **B.** Mean ceiling overshoot across all 8 informative TRuE-V1/V2 week-52 facial Manski brackets, falling from +9.70 pp (`0/8` inside, `v0.2`) to +2.37 pp (`2/8` inside, `v0.7`, −76%) and +0.00 pp (`8/8` inside, `v0.8`, −100%).

### 3.5 Prospective Simple Baselines and Pending Scoreboard

As of 2026-12-20, **60 sealed forecast records** exist in the repository: **59 response-rate forecasts** (15 initial `v0.2`, 14 `v0.4`/`v0.5` deciding scoreboard seals, 6 sealed STOP-V T-VASI50 forecasts, 6 China Phase 3 povorcitinib `NCT07865312` forecasts, and 18 prospective `baseline-pooled` / `baseline-effect` forecasts sealed 2026-12-04) plus **1 randomized-withdrawal durability forecast**. Live checking via `vitiligo discover check-forecasts forecasts` on 2026-12-20 verified all seals intact and **0/59** posted to ClinicalTrials.gov. Table 3 summarizes the 7-target deciding scoreboard.

| Deciding Target (F-VASI75 unless noted) | `v0.2` (default) | `v0.4` | `v0.5` | `baseline-pooled` | `baseline-effect` |
|---|---|---|---|---|---|
| Ruxolitinib 1.5% cream, children, wk 24 (`NCT06548360`) | 24.0% (6–57) / 2.8% | 12.8% (3–34) / 1.9% | 20.3% (6–44) / 4.2% | 34.6% (22–51) / 9.4% | 30.3% (5–79) / 9.4% |
| Ruxolitinib 0.75% cream, children, wk 24 (`NCT06804811`) | 20.3% (5–53) / 2.8% | 9.8% (2–29) / 1.9% | 16.0% (5–38) / 4.2% | 34.5% (21–50) / 9.4% | 30.6% (5–80) / 9.4% |
| Ruxolitinib 1.5% cream, children, wk 24 (`NCT06804811`) | 24.0% (6–57) / 2.8% | 12.8% (3–34) / 1.9% | 20.3% (6–44) / 4.2% | 34.5% (21–50) / 9.3% | 30.3% (4–76) / 9.3% |
| Ritlecitinib 50 mg, wk 24 (Tranquillo, `NCT05583526`) | 16.6% (3–49) / 2.9%* | 8.0% (2–25) / 1.9% | 5.4% (1–17) / 1.2% | 7.6% (4–15) / 5.8% | 5.0% (1–30) / 5.8% |
| Ritlecitinib 50 mg, T-VASI50 wk 24 (`NCT05583526`) | 5.0% (1–18) / 6.9%* | 7.9% (2–23) / 3.7% | 6.7% (1–20) / 2.9% | 7.5% (5–12) / 4.8% | 6.8% (2–25) / 4.8% |
| Ritlecitinib 50 mg, wk 52 (Tranquillo 2, `NCT06072183`) | 45.8% (14–84) / 9.5% | 22.7% (7–51) / 5.6% | 18.1% (6–42) / 4.0% | 8.6% (4–20) / 5.7% | 4.9% (1–29) / 5.7% |
| Ritlecitinib 50 mg, T-VASI50 wk 52 (`NCT06072183`) | 11.2% (2–41) / 15.5% | 14.4% (4–38) / 6.3% | 12.4% (3–35) / 5.1% | 8.6% (4–16) / 4.6% | 6.7% (1–25) / 4.6% |

Entries report active median (80% predictive interval) / placebo median. \*Two initial Tranquillo week-24 `v0.2` records were sealed prior to saving `.npz` predictive draws and therefore do not enter draw-based `v0.2` log-score sums (leaving 5 targets for `v0.2` vs challengers and all 7 among `v0.4`, `v0.5`, and baselines). Notably, the route-separated baseline in `v0.5` restores pediatric topical ruxolitinib predictions (20.3%) closer to adult TRuE-V performance (~30%) after `v0.4`'s shared baseline pulled topical predictions down to 12.8%, while the simple baselines predict substantially sharper pediatric rates (34.5%) and much lower oral week-52 F-VASI75 rates (4.9–8.6%) because they pool without dose-response or time-course escalation.

### 3.6 Value-of-Information Validation and Pending Trial Ranking

On the pre-registered retrospective gate across 11 historical evidence additions (`forecasts/voi/gate.json`), the VoI engine passed both criteria: **G1** separated every Phase 3 oral topline above every historical paper item (by more than 200-fold on F-VASI), and **G2** narrowly met the rank-correlation threshold (**Spearman $\rho = 0.53$** vs threshold $\ge 0.50$). Diagnostic surprise ratios ($\text{realized shift}^2 / \text{predicted EVR}$, ideal $\approx 1$) were well calibrated on F-VASI (0.29–1.25) but severely over-predicted on T-VASI (0.02–0.13). Auditing that discrepancy uncovered the arm-independence bug fixed in `v1.1` (post-hoc Spearman $\rho = 0.68$, F-VASI surprise ratios 0.34–1.28, reweighted shifts matching full MCMC refits within 0.01 across all 11 items), while demonstrating that residual T-VASI over-estimation stems from the wide Phase 3 shift prior $\kappa$ in the registry-only base model; accordingly, T-VASI EVR estimates are explicitly reported as upper bounds.

Applying the validated engine under a separate pre-registration ([`docs/voi-ranking-preregistration.md`](voi-ranking-preregistration.md)) ranked 7 pending randomized trials on expected variance reduction (Figure 3). Pediatric topical ruxolitinib trials (`NCT06804811` and `NCT06548360`) lead on both F-VASI75 and T-VASI50 because topical Phase 3 uncertainty dominates combined variance, followed by STOP-V1/V2 and China Phase 3 povorcitinib (`NCT07865312`), zasocitinib (`NCT07108283`), and Tranquillo 2's 50 mg arm. Running 5 additional Monte Carlo seeds (`monte-carlo-2026-10-22.json`) exposed substantial sampling noise at the top of the F-VASI75 ranking: STOP-V's pre-registered single-seed EVR ($15.1 \times 10^{-4}$) sat above its 5-seed Monte Carlo range ($9.4\text{–}12.8 \times 10^{-4}$) due to low minimum effective sample size ($\text{min ESS} = 3.1$). Model-discrimination mutual information (`forecasts/voi/discrimination.json`) further showed that no single pending trial resolves `{v0.2, v0.4, v0.5}` alone: the most informative single target, Tranquillo 2 T-VASI50, carries 0.30 of a theoretical 1.10 nats, and each pediatric trial carries ~0.09 nats.

![Figure 3. Pre-Registered Value-of-Information Ranking of Pending Trials with 6-Seed MC Noise](figures/forecasting/fig3_voi_ranking_mc.svg)

**Figure 3.** Pre-registered value-of-information (VoI) ranking of pending vitiligo JAK inhibitor trials by expected variance reduction ($\times 10^{-4}$) of combined oral plus topical Phase 3 response-rate questions. Filled diamonds mark the pre-registered single-seed draw (`ranking-2026-10-22.json`); shaded bars and hollow circles mark the min–max range and mean across 5 additional Monte Carlo seeds (`monte-carlo-2026-10-22.json`). **A.** F-VASI75 (prior variance $155.1 \times 10^{-4}$). **B.** T-VASI50 upper bound (prior variance $159.9 \times 10^{-4}$).

### 3.7 Master Summary of All Pre-Registered Evaluations

Table 4 consolidates all quantitative outcomes across the forecasting, structural, discovery, mechanistic, and biomarker pre-registrations in the repository.

| Evaluation | Headline Result | Source Artifact |
|---|---|---|
| Initial sealing prospective audit | 12 of 15 already had public toplines; STOP-V missed 6 months | [`forecasts/TOPLINE-CHECK-2026-10-14.md`](../forecasts/TOPLINE-CHECK-2026-10-14.md) |
| `v0.2` on oral Phase 3 toplines | F-VASI75 +13 to +34 pp too high; placebo 9–15% vs 2–7% observed | same; [`povorcitinib-phase3/README.md`](../forecasts/povorcitinib-phase3/README.md) |
| `v0.3` (structure only, no toplines) | E1 −54.29 vs `v0.2` −54.13 (−0.16 nats); **not adopted** | [`forecasts/v0.3/README.md`](../forecasts/v0.3/README.md) |
| `v0.4`, `v0.5` oral LOPO (report only) | −49.23 and −49.18 vs `v0.2` −54.13 (+4.90, +4.95 nats) | `forecasts/v0.4/lopo.json`, `v0.5/lopo.json` |
| STOP-V1/V2 F-VASI75 (post hoc) | `v0.4` −16.0, `v0.5` −15.9 vs `v0.2` −17.5; all inside 80% PIs | [`forecasts/povorcitinib-phase3/README.md`](../forecasts/povorcitinib-phase3/README.md) |
| **STOP-V1/V2 T-VASI50 (sealed, resolved)** | **`v0.5` −14.81, `v0.4` −15.04 vs `v0.2` −19.00 (+4.19 nats; BF ≈ 66:1)** | [`forecasts/povorcitinib-phase3/check.json`](../forecasts/povorcitinib-phase3/check.json) |
| `v0.6` (baseline VASI severity) | E1 −2.79 nats combined vs `v0.2`; **not adopted** | [`docs/model-v0.6-result.md`](model-v0.6-result.md) |
| `v0.7` (separate `T50_photo`) | Facial Manski overshoot −76% (+9.70 → +2.37 pp, 2/8); E1 −2.98 nats; **not adopted** | [`docs/model-v0.7-result.md`](model-v0.7-result.md) |
| `v0.8` (`T50_photo` + wk-24 sat. $\pi$) | Facial Manski **8/8 inside** (+0.00 pp); T-VASI E1 +1.64 nats; T-VASI B1 4/8; **not qualified** | [`docs/model-v0.8-result.md`](model-v0.8-result.md) |
| Prospective simple baselines | 18 forecasts sealed (`baseline-pooled`, `baseline-effect`); 0/9 posted | [`docs/baseline-prospective-preregistration.md`](baseline-prospective-preregistration.md) |
| Mechanistic simulator locked exam | Log score −170.6 vs `v0.2` −124.0; 80% coverage 0.56 vs 0.80; **failed** | [`lab/simulator/README.md`](../lab/simulator/README.md) |
| Alpha-investing discovery loop | v0.1: 4 discoveries (ruxolitinib > vehicle); v1: 0/188 run (all underpowered) | [`docs/discovery-loop-plan.md`](discovery-loop-plan.md) |
| VoI retrospective gate & ranking | Gate passed (ρ = 0.53; 0.68 post hoc); pediatric ruxolitinib & STOP-V lead | [`forecasts/voi/README.md`](../forecasts/voi/README.md) |
| Durability transfer (Tranquillo LTE) | Sealed: 1-yr stop retention 42% (80%: 14–76%), HR 0.35 (0.17–0.69); pending | [`docs/durability/README.md`](durability/README.md) |
| Companion skin biomarkers (3 modalities) | $S_{\text{TRM}}$ failed 1 mm bulk detection (7/11 genes; vascular `S1PR1` proven across 1 mm `96.1%`, scRNA-seq `90.7%`, and 8 µm Visium HD `46` vs `0` bins, `115 µm` depth); $S_{\text{McSC}}$ confirmed across 6/6 cohorts | [`spatial-visium-result.md`](durability/spatial-visium-result.md), [`follicular-reservoir-result.md`](repigmentation/follicular-reservoir-result.md) |
| Companion peripheral blood biomarkers | `IFN_JAK` ($p=0.895$) & `Treg` ($p=0.673$) null across bulk cohorts (`0/4`); nuclear vs 3' batch effect on `CD4+` (`GSE282793` vs `GSE231794`) -> blood stays exploratory | [`blood-biomarker-result.md`](spread/blood-biomarker-result.md) |
| Companion causal human perturbations | `GSE234070` `si3033` `68%` `JAK1` KD (`IL15RA -32%`, `15.3%` `IFN_JAK` rev., flat `S1PR1`); `GSE129921` direct melanocyte dediff. (`MEL_DIFF -1.35`, `MCSC -0.64`) & `5.6x` `PDE4B` | [`human-perturbation-result.md`](durability/human-perturbation-result.md) |

### 3.8 Reproducibility, Data Correction Audit, and Archival Provenance

Auditing early sealed records (`scripts/model/reproduce_sealed.py`, [`forecasts/reproducibility-2026-10-21.json`](../forecasts/reproducibility-2026-10-21.json)) uncovered that the 2026-10-14 `v0.2` and `v0.4` forecasts had been sealed on uncommitted code prior to the commit-lock guard. Refitting on committed code reproduced `v0.5` identically (0.0 pp drift) and matched `v0.2` and `v0.4` within 0.6 pp at the median (1.4 pp at the 10th/90th quantiles), leaving every forecast interpretation unchanged.

Separately, enforcing the analysis-population and arm-retention filters on 2026-10-25 reduced the F-VASI model table from 55 to 46 observations (and altered leave-one-trial-out errors solely by removing mismatched denominators, not by improving the model). In keeping with prospective integrity, the October 2026 sealed draws were left completely untouched and their corpus shift was logged as a formal amendment to the `v0.3`–`v0.5` pre-registrations. All 27 Apache-2.0/CC-BY pre-registration hashes (plus 4 segregated `CC BY-NC 4.0` AlphaFold Kinome and 1 segregated `HAI-DEF` EmbeddingGemma companion seals, `32/32` total) pass `scripts/model/verify_preregistrations.py`, and deterministic Apache-2.0 release snapshots bundle every forecast, Apache-2.0 seal, figure, and SHA-256 manifest via `scripts/release/build_zenodo_snapshot.py`.

---

## 4. Discussion

Three substantive and methodological findings emerge from this open, self-checking pipeline.

First, **the Phase 2 to Phase 3 efficacy contraction for oral JAK inhibitors is real, substantial, and generalizes across independent compounds**. Across ritlecitinib, upadacitinib, and povorcitinib, week-48/52 Phase 3 F-VASI75 rates (12.5% to 25.2%) fell 13 to 34 percentage points below Phase 2-trained predictions, while week-52 placebo rates stayed at 2% to 7% rather than climbing along an extrapolated curve. Crucially, the first resolved prospective sealed test (STOP-V1/V2 week-52 T-VASI50) confirmed that encoding route-specific baselines and Phase 3 oral calibration (`v0.5`) delivered a +4.19 nat (Bayes factor ≈ 66:1) gain on unseen Phase 3 data. Whether this contraction is driven by stricter Phase 3 disease-activity eligibility, broader geographic recruitment, longer baseline disease duration, lower concomitant sun exposure, or stricter NRI handling cannot be determined from aggregate tables alone and requires patient-level data and clinical investigator review.

Second, **pre-registered negative and partial results expose true empirical limits rather than modeling defects**. Without cryptographic pre-registration, `v0.3` (structure without Phase 3 data), `v0.6` (baseline severity), `v0.7` (`T50_photo`), `v0.8` (saturated placebo drift), and the mechanistic simulator would likely have been tweaked silently until retrospective metrics improved or discarded unreported. Instead, the sequence `v0.6` → `v0.7` → `v0.8` isolated the exact mechanism behind TRuE-V week-52 facial over-prediction (phototherapy contamination of $T_{50,\text{topical}}$ accounted for 76% of the overshoot; extrapolated placebo drift past week 24 accounted for the remaining 24%) while proving that zero post-week-24 controlled placebo observations create an identifiability barrier that no further parameter tuning on the same six trials can legitimately cross. Stopping at `v0.8` rather than inventing a post-hoc `v0.9` preserves the statistical integrity of the prospective scoreboard.

Third, **operational governance is as consequential as statistical architecture**. Registry status alone failed on 80% (12/15) of our first sealed forecasts and delayed recognition of STOP-V's F-VASI75 results by six months. Honest prospective evaluation therefore requires three non-negotiable engineering controls: automated code-provenance locking (refusing uncommitted model code), explicit recorded searches of press releases, conference abstracts, and SEC filings before sealing, and prospective simple pooling baselines (`baseline-pooled`, `baseline-effect`) sealed alongside hierarchical models to test whether Bayesian complexity genuinely earns its keep on out-of-sample readouts.

---

## 5. Limitations

Several limitations bound interpretation of these results:

1. **Small, concentrated evidence base and slow resolution.** Only 14 of 45 registered JAK vitiligo studies have posted registry results, concentrated heavily in ruxolitinib cream and ritlecitinib. Deciding Phase 3 trials reach primary completion between 2026 and mid-2028, and ClinicalTrials.gov structured result posting typically lags primary completion by 6 to 18 months.
2. **Topline estimand and allocation assumptions.** For oral Phase 3 toplines not yet posted to ClinicalTrials.gov, responder counts are derived assuming non-responder imputation and registered allocation ratios (though STOP-V sensitivity checks across 1:1, 2:1, and 3:1 splits preserved `v0.5`'s +3.49 to +4.19 nat margin).
3. **Unmodeled population and geographic covariates.** None of the models includes region, Fitzpatrick skin phototype, baseline disease activity, or prior phototherapy terms; consequently, China Phase 3 povorcitinib (`NCT07865312`) receives identical forecasts to global STOP-V, an assumption that its 2028 readout will directly test.
4. **Pre- vs post-correction baseline comparability.** The Bayesian models (`v0.2`, `v0.4`, `v0.5`) were sealed in October 2026 prior to the 2026-10-25 population/retention correction, whereas `baseline-pooled` and `baseline-effect` were sealed on 2026-12-04 on the corrected table while all 9 targets remained unpublished; prospective comparisons must therefore report this corpus disclosure transparently.
5. **T-VASI VoI upper bounds and Monte Carlo variance.** T-VASI expected variance reductions reflect the wide uncalibrated Phase 3 shift prior in the registry-only base model and remain upper bounds until prospective readouts test calibration; single-seed VoI estimates at low minimum ESS exhibit meaningful Monte Carlo noise.
6. **Author awareness prior to challenger design.** Challengers `v0.3`–`v0.5` were designed after observing `v0.2` miss the Tranquillo and Viti-Up toplines; only truly prospective targets (the resolved STOP-V T-VASI50 test and the pending 7-target scoreboard plus China Phase 3) provide clean out-of-sample model tests.

---

## 6. Reproducibility and Availability

All source code, harmonized tables, curation records, sealed forecasts, and verification scripts are open source under Apache 2.0 at https://github.com/recepsirin/vitiligo-initiative, and the `v1.6.1` SHA-256-verified reproducibility snapshot is archived on Zenodo at https://doi.org/10.5281/zenodo.25452855 (concept DOI for all versions: https://doi.org/10.5281/zenodo.25288392; `344` checksummed Apache-2.0 files). Key verification commands:

```bash
# Verify all SHA-256 pre-registration seals (27 Apache-2.0 + 4 CC BY-NC + 1 HAI-DEF = 32/32)
python scripts/model/verify_preregistrations.py

# Verify all 59 sealed response-rate forecasts and score any newly posted CT.gov tables
vitiligo discover check-forecasts forecasts

# Regenerate Figures 1–3 strictly from committed JSON outputs
python scripts/model/make_forecasting_figures.py

# Build a SHA-256-manifested archival snapshot for Zenodo deposit
python scripts/release/build_zenodo_snapshot.py --tarball
```

---

## 7. Declarations

- **Author Contributions:** Recep Sirin conceived the study, harmonized the trial tables, implemented the Bayesian ordered-probit MBMA, simple baselines, VoI engine, and cryptographic sealing pipeline, ran all evaluations, and wrote the manuscript.
- **Funding:** This work received no external funding and was conducted independently on a non-commercial, open-science basis.
- **Competing Interests:** The author declares no competing financial or non-financial interests.
- **Ethics Approval & Data Governance:** This study analyzed exclusively publicly available, de-identified aggregate clinical trial summary tables from ClinicalTrials.gov, EU CTIS/EudraCT, WHO ICTRP, and peer-reviewed publications/public sponsor press releases. No individual patient-level data or protected health information were accessed, and IRB approval was not required.
- **Research-Only Disclaimer:** Sealed forecasts and VoI rankings are methodological research outputs and do not represent clinical prescribing guidance or regulatory efficacy determinations.

---

## 8. References

1. Rosmarin D, Passeron T, Pandya AG, et al. Two phase 3, randomized, controlled trials of ruxolitinib cream for vitiligo (`TRuE-V1/V2`). *N Engl J Med*. 2022;387(16):1445–1455. doi:10.1056/NEJMoa2118828. PMID:36260792.
2. Ezzedine K, Peeva E, Yamaguchi Y, et al. Efficacy and safety of oral ritlecitinib for the treatment of active nonsegmental vitiligo: a randomized phase 2b clinical trial. *J Am Acad Dermatol*. 2023;88(2):395–403. doi:10.1016/j.jaad.2022.11.005. PMID:36370907.
3. Ezzedine K, Lui H, Eleftheriadou V, et al. Povorcitinib for nonsegmental vitiligo: two randomized, controlled, phase 3 STOP-V trials. *Nat Med*. 2026. doi:10.1038/s41591-026-04739-2. PMID:42972109.
4. Thomas KS, Batchelor JM, Akram P, et al. Randomized controlled trial of topical corticosteroid and home-based narrowband ultraviolet B for active and limited vitiligo: results of the HI-Light Vitiligo Trial (`ISRCTN17160087`). *Br J Dermatol*. 2021;184(5):828–839. doi:10.1111/bjd.19592. PMID:33006767.
5. Passeron T, Lebwohl M, Lynde C, et al. Vitiligo biomarker CXCL10 correlates with clinical response to ruxolitinib cream in the phase 2 randomized TRuE-V mechanism-of-action trial (`NCT04896385`). *J Invest Dermatol*. 2026. doi:10.1016/j.jid.2026.09.857. PMID:42869214.
6. Manski CF. Nonparametric bounds on treatment effects. *Am Econ Rev*. 1990;80(2):319–323.
7. Frisoli ML, Essien K, Harris JE. Vitiligo: mechanisms of pathogenesis and treatment. *Annu Rev Immunol*. 2020;38:621–648. doi:10.1146/annurev-immunol-100919-023531. PMID:32017656.
8. Richmond JM, Strassner JP, Zapata L Jr, et al. Antibody blockade of IL-15 signaling has the potential to durably reverse vitiligo. *Sci Transl Med*. 2018;10(450):eaam7710. doi:10.1126/scitranslmed.aam7710. PMID:30021889.
9. Shiu J, Zhang L, Lentsch G, et al. Multimodal analyses of vitiligo skin identify tissue characteristics of stable disease (`GSE203262`). *JCI Insight*. 2022;7(13):e154585. doi:10.1172/jci.insight.154585. PMID:35653192.
10. Tang Q, Fakih HH, Zain Ul Abideen M, et al. Rational design of a JAK1-selective siRNA inhibitor for the modulation of autoimmunity in the skin (`GSE234070`). *Nat Commun*. 2023;14(1):7099. doi:10.1038/s41467-023-42714-4. PMID:37925520.
11. Brunner PM, David E, Del Duca E, et al. Transcriptomic profiling of vitiligo patients shows polar immune dysregulation in involved and uninvolved skin (`GSE298871`). *J Allergy Clin Immunol*. 2025;156(4):993–1007. doi:10.1016/j.jaci.2025.06.002. PMID:40513622.
12. Berrevoet D, Belpaire A, Van Caelenberg E, et al. Minimally invasive 1 mm skin biopsies capture site-specific transcriptomic heterogeneity in vitiligo (`GSE311770`). *Front Immunol*. 2026;17:1829996. doi:10.3389/fimmu.2026.1829996. PMID:42220516.
13. Yang F, Yang L, Lai S, et al. Aberrant laminin signaling drives melanocyte dedifferentiation and unveils a tractable therapeutic axis in vitiligo (`GSE326094`). *Nat Commun*. 2026;17. doi:10.1038/s41467-026-72064-w. PMID:41997929.
14. Sirin R. Vitiligo Initiative `v1.6.1`: open evidence engine, knowledge graph, pre-registered validations, and wet-lab power package (`Apache-2.0`). *Zenodo*. 2026. doi:10.5281/zenodo.25452855.
