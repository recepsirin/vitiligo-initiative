# Safe and Reachable: Long-Term Safety and Global Access

Outcome 4 of [what success means](../success.md): acceptable for years of use, and accessible worldwide. Updated `2026-12-06` with a deterministic audit of all **30 ClinicalTrials.gov vitiligo trials** posting structured `adverseEventsModule` data ([`scripts/safety/audit_safety_events.py`](../../scripts/safety/audit_safety_events.py); full JSON in [`data/trial-safety-audit.json`](data/trial-safety-audit.json)).

---

## 1. Registry-Grounded Trial Safety Audit (30 Posted CT.gov Vitiligo Trials)

All 30 vitiligo studies posting structured adverse-event tables on ClinicalTrials.gov were extracted deterministically via `src/vitiligo/reports/safety_audit.py` (**15 targeted immunomodulator trials**: 10 topical JAK, 3 oral JAK, 2 targeted biologics; plus 15 phototherapy/surgical/other vitiligo trials). Aggregate `"Total"` rows are excluded to prevent double-counting, primary controlled periods are strictly separated from extension or open-label re-exposure arms, and comparisons anchor on **serious adverse events (SAEs) and all-cause mortality**, which always carry a mandatory `0%` reporting threshold on ClinicalTrials.gov (unlike non-serious `otherEvents`, whose reporting threshold varies between `0%` and `5%`, causing `TRuE-V1` `NCT04052425` to display `0/311` other AEs at a 5% cutoff).

| Modality | Exposure Period | Arm Role | Trials | Arms | SAEs Affected / At Risk | Crude SAE % | Deaths |
|---|---|---|---:|---:|---:|---:|---:|
| **Topical JAK** | Primary controlled* | Active | 5 | 9 | 22 / 1,012 | 2.17% | 0 |
| **Topical JAK** | Primary controlled* | Vehicle | 5 | 6 | 1 / 317 | 0.32% | 0 |
| **Topical JAK** | Extension / open-label | Active | 5 | 6 | 17 / 572 | 2.97% | 0 |
| **Topical JAK** | Extension / withdrawal | Vehicle | 1 | 1 | 0 / 58 | 0.00% | 0 |
| **Oral JAK (Ph2)** | Primary controlled | Active | 3 | 11 | 9 / 635 | 1.42% | **1** |
| **Oral JAK (Ph2)** | Primary controlled | Placebo | 3 | 3 | 3 / 154 | 1.95% | 0 |
| **Oral JAK (Ph2)** | Extension / Period 2 | Active | 2 | 10 | 5 / 459 | 1.09% | 0 |
| **Targeted Biologics** (`AMG 714`, `MK-6194`) | Primary controlled | Active | 2 | 3 | 6 / 153 | 3.92% | 0 |
| **Targeted Biologics** | Primary controlled | Placebo | 2 | 2 | 0 / 75 | 0.00% | 0 |
| **Targeted Biologics** (`MK-6194`) | Extension | Active | 1 | 4 | 1 / 130 | 0.77% | 0 |
| **Other vitiligo trials** | Primary controlled | Active | 15 | 33 | 2 / 838 | 0.24% | 0 |
| **Other vitiligo trials** | Primary controlled | Control | 4 | 6 | 0 / 139 | 0.00% | 0 |

*\*Person-time asymmetry warning:* On ClinicalTrials.gov, TRuE-V1 (`NCT04052425`) and TRuE-V2 (`NCT04057573`) report active ruxolitinib 1.5% BID (`n = 311` and `n = 326`) across up to 52 weeks (including week-24 vehicle crossovers), whereas Vehicle Cream BID (`n = 109` and `n = 115`) covers only the 24-week controlled period. Crude arm proportions therefore overstate active-vs-vehicle differences relative to exposure-adjusted person-year rates (Section 2).

### Boxed-Warning Adverse Events of Special Interest (AESIs) in Posted SAE Tables

Every posted MedDRA SAE term matching FDA JAK boxed-warning domains (mortality, MACE/cardiovascular, venous thromboembolism, malignancy, serious infection/herpes zoster) across targeted vitiligo trials:

- **Oral JAK Phase 2 (`NCT03715829` ritlecitinib/brepocitinib, `NCT04818346` povorcitinib, `NCT04927975` upadacitinib):**
  - **Mortality (1):** 1 death on upadacitinib 22 mg Period 1 (`NCT04927975`, `1/43`).
  - **MACE / Cardiovascular (2):** coronary artery arteriosclerosis (`Upa 6 mg`, `1/49`) and ischaemic stroke (`Upa 11 mg Period 2`, `1/45`) in `NCT04927975`.
  - **Malignancy (1):** invasive lobular breast carcinoma (`Upa 11 mg Period 2`, `1/45`) in `NCT04927975`.
  - **Serious infection / zoster (3):** disseminated varicella zoster virus infection (`brepocitinib PF-06700841` extension, `1/55` in `NCT03715829`), COVID-19 pneumonia (`Upa 22 mg`, `1/43`), and COVID-19 (`povorcitinib 75 mg`, `1/114`).
  - **VTE (0)** posted across Phase 2 oral trials; Phase 3 oral trials (`Tranquillo`, `Tranquillo 2`, `Viti-Up`, `STOP-V1/V2`) have not yet posted structured CT.gov AE tables.
- **Topical JAK (`NCT04052425`, `NCT04057573`, `NCT04530344`, `NCT03099304`, `NCT04896385`, `NCT03468855`):**
  - **Mortality (0)** across all 1,584 active topical JAK exposures (`1,012` primary + `572` extension/open-label).
  - **Sporadic events (low absolute incidence):** 6 cardiovascular SAEs (coronary artery stenosis, coronary artery occlusion, acute coronary syndrome, angina pectoris, myocarditis, and 1 acute MI on `ATI-50002`), 3 malignancies (prostate cancer, papillary thyroid cancer, breast cancer), 4 serious infections (appendicitis, appendiceal abscess, infectious mononucleosis hepatitis, COVID-19 pneumonia), and 0 VTEs.
- **Targeted Biologics — Terminated IL-2 Mutein (`NCT06113328`, MK-6194) vs. Anti-IL-15 (`NCT04338581`, AMG 714):**
  - **`NCT06113328` (MK-6194, Phase 2, TERMINATED):** Expanded regulatory T cells via an IL-2 mutein failed its primary Week-24 F-VASI endpoint (`-4.55%` on 3 mg Q2W, `-12.13%` on 3 mg Q4W vs `-4.01%` placebo; T-VASI `-1.69%` / `-9.08%` vs `+0.78%`) while increasing SAEs (`6/112`, `5.4%` vs `0/57` placebo; including appendicitis, hepatic enzyme elevation, injection-site rash, papular rash) and AE-driven treatment discontinuations (`14/112`, `12.5%` vs `1/57`, `1.8%` placebo).
  - **`NCT04338581` (AMG 714, Phase 2a):** 0/41 SAEs vs 0/18 placebo (missed Week-24 primary F-VASI35 induction endpoint; relapse prevention untested).

---

## 2. Published Exposure-Adjusted Safety Evidence

| Evidence | Design | Result |
|---|---|---|
| Ruxolitinib cream, integrated Phase 3 safety ([Dermatol Ther 2025, PMC12619853](https://europepmc.org/article/PMC/PMC12619853)) | TRuE-V1, TRuE-V2, and LTE: 637 patients over 104 weeks, **867.9 person-years** | No serious treatment-related adverse events. Malignancies, serious infections, and thromboembolic events were rare (`0.7`, `0.5`, and `0.2` per 100 person-years), none deemed treatment-related; 0 MACE or deaths. Most common: nasopharyngitis (`7.2%`) and application-site acne (`6.0%`). |
| JAK inhibitors in skin diseases, meta-analysis (*JAMA Dermatol* 2024, `PMID 37910098`) | 35 Phase 3 RCTs, 20,651 patients, mean age 38.5 | No significant difference vs comparators in MACE and death (OR `0.83`, 95% CI `0.44–1.57`) or VTE (OR `0.52`, `0.26–1.04`). **Mean follow-up 4.9 months.** |

- **Class warning transferability remains unresolved:** The FDA boxed warning on oral and topical JAK inhibitors stems from ORAL Surveillance (tofacitinib in rheumatoid arthritis patients aged ≥50 with cardiovascular risk factors). Skin-disease RCTs have far shorter mean follow-up (4.9 months) and younger cohorts; topical ruxolitinib has 2 years of integrated safety, whereas oral JAK inhibitors have **no multi-year vitiligo safety data yet**.
- **Durability is also a safety strategy:** Every avoided year of continuous systemic or daily topical JAK therapy lowers cumulative exposure and cost, reinforcing the stop-or-step-down maintenance trial concept ([`docs/durability/maintenance-trial-concept.md`](../durability/maintenance-trial-concept.md)).

---

## 3. Global Regulatory and Access Map

Access to approved targeted vitiligo therapy (currently only topical ruxolitinib 1.5% cream, Opzelura; **no oral JAK inhibitor is approved for vitiligo globally** as of December 2026) splits sharply by geography and payer health-technology assessment (HTA):

| Region / Jurisdiction | Regulatory Status (Ruxolitinib 1.5% Cream) | Pricing & Reimbursement Access |
|---|---|---|
| **United States (FDA)** | Approved **July 2022** (NSV, ages ≥12, up to 10% BSA). | Cash price ~$2,100–$2,800 per 60 g tube (WAC ~$2,094; ~$14,658/yr continuous maintenance in HEOR model); commercial access depends on insurer prior authorization and manufacturer copay assistance. |
| **European Union (EMA)** | Centralized EC approval **April 2023** (NSV **with facial involvement**, ages ≥12). | Fragmented member-state HTA reimbursement: rapid commercial availability in Germany, slower rolling national HTA reviews in France (HAS) and the Netherlands (ZIN) with strict clinical-benefit thresholds. |
| **England / UK (NICE)** | Recommended under NICE [**TA1140**](https://www.nice.org.uk/guidance/ta1140) (**17 March 2026**). | Funded for facial NSV (ages ≥12) **only after first-line topicals fail or are unsuitable**, with confidential commercial discount off £657 per 100 g tube list price (following initial Jan 2024 rejection, appeal, TA1088, and rapid review). |
| **Canada (Health Canada)** | Approved **October 2024** (NSV, ages ≥12). | Post-approval public formulary HTA queue (Canada's Drug Agency and provincial plans such as BC PharmaCare); coverage varies across private vs public plans. |
| **Japan (PMDA)** | Exclusive licensing/development alliance with **Maruho Co., Ltd.** (signed April 2022). | Progressing through local clinical and PMDA regulatory review; not yet widely reimbursed commercially for vitiligo. |
| **Australia (TGA / PBAC)** | Commercialization partnership with **Specialised Therapeutics** (**September 2026**). | Formal TGA registration and PBAC subsidy submissions underway; prior patient access restricted to special access schemes or compounding. |
| **India, China & LMICs** | **No approved commercial Opzelura access** (local JAK Phase 2/3 trials active: China `NCT07865312`, ivarmacitinib, etc.). | Real-world care relies on generic **topical tacrolimus 0.1% ointment (~$45/year)**, potent topical corticosteroids, oral mini-pulse steroids, and clinic/home **NB-UVB phototherapy**. |

**Oral JAK filing horizon:** Incyte expects to submit **povorcitinib** (30 mg QD) for regulatory review in H1 2027 following STOP-V1/V2; Pfizer (`ritlecitinib` Tranquillo) and AbbVie (`upadacitinib` Viti-Up) have not yet received vitiligo approvals.

**Maintenance pharmacoeconomics (Roadmap 4.1):** In the [Translational Discovery Suite (Pharmacoeconomics)](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#economics) (`docs/durability/data/maintenance-cost.json`), proactive twice-weekly generic tacrolimus 0.1% ointment costs **$45/year** vs **$14,658/year** for continuous ruxolitinib 1.5% cream (**99.7% lower drug cost**, or **$166–$340** vs **$47,747–$100,271 per relapse prevented** across 27%–73% one-year off-treatment relapse rates; caveat: tacrolimus's HR of 0.47 rests on one small 35-patient RCT, `PMID 25521460`).

---

## 4. Open Gaps

- **Multi-year Phase 3 oral JAK safety:** Structured adverse-event tables for Tranquillo, Tranquillo 2, Viti-Up, and STOP-V1/V2 (including 104-week extensions) have not yet posted to ClinicalTrials.gov; re-run `scripts/safety/audit_safety_events.py` as soon as they post.
- **Head-to-head maintenance safety & cost-effectiveness:** Requires a randomized step-down trial comparing twice-weekly generic tacrolimus or reduced-frequency ruxolitinib against stopping ([`docs/durability/maintenance-trial-concept.md`](../durability/maintenance-trial-concept.md)).
- **Patient-level exposure denominators:** Converting crude CT.gov arm counts into person-year incidence rates across all 30 trials requires published exposure durations alongside posted tables.
- **Global recruiting trial-access geography & standalone trial finder:** See [`trial-access-geography-audit.md`](trial-access-geography-audit.md) ([`data/trial-access-geography-audit.json`](data/trial-access-geography-audit.json) · [`figures/fig_trial_access_geography.svg`](figures/fig_trial_access_geography.svg)) for the deduplicated global recruiting audit (`216` open trials across `51` countries, `68.5%` outside ClinicalTrials.gov, `0` open trials in Sub-Saharan Africa, and `45.8%` stale `<=2023` registry records flagged for live verification).
