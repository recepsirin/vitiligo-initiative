# Draft Shared Definition: Disease Arrest in Active Non-Segmental Vitiligo

**Status:** Draft for clinical advisor review (Roadmap Item 1.2; Outcome 1 of [`docs/success.md`](../success.md))  
**Date:** 2026-12-06  
**Companion Evidence Map:** [`docs/spread/README.md`](README.md) · [`docs/spread/data/activity-endpoints.json`](data/activity-endpoints.json)

---

## 1. Why a Shared Operational Definition Is Needed

Our reproducible audit of **1,050 registered vitiligo trials** (`857` interventional across ClinicalTrials.gov, EU CTIS, WHO ICTRP, and ISRCTN; [`activity-endpoints.json`](data/activity-endpoints.json)) shows that only **83 interventional trials (`9.7%`; 28 of 266 on ClinicalTrials.gov, `10.5%`)** measure disease spread or activity directly, split across four incompatible constructs (`VIDA` in 34, `VETF` in 28, unstandardized stabilization/new-lesion wordings in 28, and `VSAS` in 13). Only three have posted registry results, and **none** has posted the proportion of patients whose disease stopped spreading.

Two empirical findings from the literature explain why unstandardized "stabilization" endpoints fail clinicians and patients:
1. **Mixed active/stable enrolment inflates placebo stabilization:** In Tranquillo (`NCT05583526`, EADV 2026 late-breaker LB-161), enrolling both active and stable patients yielded ~60% placebo "stabilization" vs. ~75–80% on ritlecitinib, with the operational threshold still unpublished on ClinicalTrials.gov. Any endpoint that does not verify active disease at baseline measures background stability rather than true arrest.
2. **Short-term arrest rebounds after stopping:** In the randomized mycophenolate vs. dexamethasone mini-pulse trial (`PMID 32737577`), disease activity dropped in both arms by day 90 and then **rose again after treatment cessation**. Arrest measured only at 12–24 weeks on active drug misses post-withdrawal rebound.

---

## 2. Proposed Operational Definition (For Reviewer Comment)

### A. Mandatory Entry Gate (Confirming Active Disease at Baseline)
A patient is eligible for an **arrest** primary endpoint only if **both** clinical history and objective physical signs confirm active progression at randomization:
1. **Patient-reported recent activity:** `VIDA >= +2` (new or enlarging lesions within the past 6 months; preferably `VIDA >= +3`, within the past 3 months, for acute-arrest trials), **AND**
2. **Investigator-verified clinical signs of activity:** Total **Vitiligo Signs of Activity Score (`VSAS`) `>= 2`** across body regions (assessing confetti-like depigmentation, trichrome/hypochromic borders, and Koebner phenomenon) **OR** standardized photographic documentation of at least one new or measurably enlarging depigmented lesion during a pre-randomization run-in or prior 3-month clinic visit.

*Rationale:* Enforcing objective entry activity prevents the ~60% placebo ceiling observed in mixed populations and aligns trial eligibility with the patients who actually face urgent spread.

### B. Primary Endpoint: Sustained Clinical Arrest at 52 Weeks (Binary Responder)
A participant achieves **Sustained Disease Arrest** at Week 52 if **all three** criteria hold from the post-induction landmark (Week 12) through Week 52 under standardized full-body Wood's-lamp / cross-polarized photography adjudicated centrally (blinded to arm):
1. **Zero new lesions:** No new depigmented macules ($\ge 3\text{ mm}$ diameter) appearing on previously unaffected skin between Week 12 and Week 52.
2. **No clinically meaningful enlargement:** Total affected body surface area (`T-BSA` / `VES`) does not increase by $\ge 10\%$ relative to Week 12 (or $\ge 0.25\%$ absolute BSA in patients with baseline BSA $< 2.5\%$, preventing measurement noise from triggering false progression).
3. **Resolution of active-edge signs:** `VSAS <= 1` at Week 52 (reduction of confetti/trichrome/Koebner signs to absent or trace) with **zero rescue systemic corticosteroids**.

*Why Week 12 → Week 52 (with Week 24 key secondary)?* Systemic and topical immunomodulators take 4–12 weeks to suppress ongoing keratinocyte chemokine production (`PMID 23815959` oral mini-pulse mean arrest time = 13 weeks). Counting a new lesion in Week 2 as a 52-week failure penalizes lag-time kinetics; reporting **both** Week 0–52 (strict) and Week 12–52 (landmark arrest) plus **time to first progression event** separates onset latency from failure to arrest.

### C. Required Off-Treatment Durability Secondary Endpoint
Because arrest fades upon withdrawal (`PMID 32737577`), every acute-arrest trial should pre-specify a **24-week off-treatment or step-down durability phase** reporting:
- **Relapse-free arrest rate at 24 weeks post-withdrawal** (proportion still meeting the zero-new-lesion / no-enlargement criteria without rescue), and
- **Kaplan–Meier time to recurrence of disease activity** (`VSAS >= 2`, new lesion, or rescue).

### D. Missing Data & Handling of Intercurrent Events (Estimand)
Consistent with our nonparametric reporting rules ([`docs/jak-scenario-model.md`](../jak-scenario-model.md#data-rules)):
- **Primary estimand (Composite / NRI):** Treatment discontinuation for lack of efficacy, initiation of rescue systemic corticosteroids, or missing Week 52 photography is counted as **failure to arrest** (non-responder imputation).
- **Mandatory transparency:** Trials must report both the primary NRI proportion and **Manski worst-case / best-case bounds** over all randomized participants so attrition cannot masquerade as stabilization.

---

## 3. Why Blood Transcriptomics Is Kept Exploratory (Not Required in the Clinical Definition)

Roadmap item 1.2 notes checking whether a peripheral blood activity marker (`GSE231794`) should be embedded in the arrest definition. Based on our repository's pre-registered multi-cohort blood audits ([`blood-biomarker-preregistration.md`](blood-biomarker-preregistration.md), [`blood-biomarker-result.md`](blood-biomarker-result.md), [`blood-biomarker-validation.json`](data/blood-biomarker-validation.json)):
- **Bulk peripheral blood and purified T-cell transcriptomes fail across 4/4 cohorts:** Earlier reanalysis of whole blood (`GSE80009` 8 vs 4; `GSE90880` 8 vs 6) in [`src/vitiligo/models/expression.py`](../../src/vitiligo/models/expression.py) found **zero genes passing FDR 0.05**. Our pre-registered out-of-sample replication (`PREREG-BLOOD-ACTIVITY-2026-V1`, 15th seal) across paired PBMC RNA-seq (`GSE186928`, 5 matched pairs) and purified peripheral T cells (`GSE205751`, 3 NSV vs 3 HC) confirmed null/negative separation for locked `IFN_JAK_MODULE` (`Stouffer Z = -1.25, p = 0.8947`, mechanical verdict `KEEP_BLOOD_EXPLORATORY_IN_OUTCOME1`), `TREG_IDENTITY_GENES` (`Stouffer Z = -0.45, p = 0.6733`, `BLOOD_TREG_DEPLETION_NOT_REPLICATED`), and `TRM_CORE_GENES` (`Stouffer Z = -1.31, p = 0.9048`).
- **Single-cell PBMC shifts do not transfer across assay chemistries (`GSE282793` vs `GSE231794`):** While `GSE231794` (`134,864` QC 3' whole PBMCs) showed peripheral `CD4+` (`0.67×`, Welch $p = 0.0338$) and `Treg` (`0.56×`) reductions in progressive vitiligo (`PV1–PV5` vs `HC1–HC3`), testing 11 independent NSV donors in `GSE282793` (`48,173` QC 10x Multiome nuclei) failed primary `CD4+` replication (`med 0.424` vs `GSE231794` HC `0.345`, $p = 0.7720$; `SC_CD4_DEPLETION_INCONSISTENT_OR_BATCH_CONFOUNDED`) due to nuclear-vs-cytoplasmic transcript capture bias (though secondary `FOXP3+` `Treg` share stayed low at `0.00573` vs `0.00558` PV and `0.01133` HC, $p = 0.0192$). Notably, the Phase 2 systemic IL-2 mutein `Treg` expander **MK-6194 (`NCT06113328`)** was also terminated for lack of efficacy (`Week-24 F-VASI -4.55% / -12.13% vs -4.01% placebo`; [`docs/safety-access/README.md`](../safety-access/README.md)).
- **Recommendation:** Keep **clinical/photographic arrest as the sole primary regulatory endpoint** so trials remain executable in routine dermatology clinics worldwide, while collecting standardized **serum `CXCL9`/`CXCL10` ELISA and optional PBMC flow cytometry** as exploratory pharmacodynamic biomarkers rather than mandatory eligibility gates.

---

## 4. Open Questions for Clinical Advisors (Gate A Review)

1. **Landmark window:** Is Week 12 → Week 52 the right primary window to separate pharmacodynamic onset lag from true treatment failure, or should regulators require Week 0 → Week 52?
2. **Enlargement noise floor:** Is a `< 10%` relative `VES`/`T-BSA` increase (with `0.25%` absolute floor for low-BSA disease) tight enough to be meaningful to patients yet above photographic inter-rater noise?
3. **Entry threshold:** Does `VSAS >= 2` plus `VIDA >= +2` strike the right balance between enriching for true progressors and keeping Phase 2/3 recruitment feasible?
4. **Minimal lesion size:** Should "new lesion" be defined as $\ge 3\text{ mm}$ under Wood's lamp, or any Wood's-lamp-confirmed depigmented macule verified by two blinded readers?
