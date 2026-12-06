# Stopping spread: what is measured, and what is known

Outcome 1 of [what success means](../success.md): no new or growing lesions in patients whose disease is active. This page maps the evidence (updated 2026-12-06).

## Trials rarely measure it

**Registered outcomes** (recomputed deterministically via [`scripts/spread/audit_activity_endpoints.py`](../../scripts/spread/audit_activity_endpoints.py); full JSON in [`data/activity-endpoints.json`](data/activity-endpoints.json)):
- Across **1,050 registered vitiligo trials** (`857` interventional across ClinicalTrials.gov, EU CTIS, WHO ICTRP, and ISRCTN), only **83 interventional trials (`9.7%`)** measure spread or disease activity directly (`39` as primary, `51` as secondary; plus `22` observational studies). By instrument/wording across interventional trials: `VIDA` (`34`), `VETF` (`28`), stabilization/arrest/new-lesion outcomes (`28`), and `VSAS` (`13`).
- On ClinicalTrials.gov specifically (`331` vitiligo trials, `266` interventional), **28 interventional trials (`10.5%`)** measure activity or spread (`8` primary, `21` secondary; `VETF` `16`, stabilization/arrest `9`, `VIDA` `6`, `VSAS` `4`).
- **Posted results: 3 across all registries** (`NCT02809976`, `NCT03099304`, and `ISRCTN86347020`), with the two CT.gov trials reporting VETF spreading/progression score changes.
- **None posted the share of patients whose disease stopped spreading.**

**No common definition.** Measures in use include:
- disease activity reported by the patient (VIDA);
- clinical signs of activity (VSAS: confetti-like lesions, trichrome, Koebner phenomenon);
- the extent of involvement (VES);
- "no new lesions in the past 30 days".

## What is known

| Evidence | Design | Result |
|---|---|---|
| Ritlecitinib 50 mg vs placebo, Tranquillo (EADV 2026 late-breaker LB-161, as reported by [HCPLive](https://www.hcplive.com/view/ritlecitinib-stabilizes-vitiligo-tranquillo-trial-iltefat-hamzavi-md), 2026-10-05) | Phase 3, randomized; active **and** stable disease enrolled | "Roughly 80% of patients receiving ritlecitinib remained stable compared with about 60% with placebo." Definition and timepoint not public |
| Dexamethasone oral mini-pulse (J Cutan Med Surg 2013, PMID 23815959) | Retrospective, 444 patients with progressive disease, no control | Activity arrested in 91.8% after a mean of 13 weeks; 12% relapsed in activity during follow-up |
| Methotrexate 10 mg weekly vs dexamethasone mini-pulse (Dermatology 2015, PMID 26278124) | Randomized, open-label, 52 patients | New lesions over 24 weeks in 6 of 25 vs 7 of 25; no difference |
| Mycophenolate vs dexamethasone mini-pulse (Arch Dermatol Res 2021, PMID 32737577) | Randomized, investigator-blinded, 50 patients with active disease | Disease activity fell in both by day 90, then **rose again after stopping** |
| Tofacitinib vs corticosteroid mini-pulse (J Am Acad Dermatol 2026, PMID 42628800) | Randomized, assessor-blinded, 24 weeks | No abstract available |

**What this shows:**
- **There is no placebo-controlled trial in active disease with published results.** Mini-pulse steroids are the standard, and are compared only with other active drugs.
- **In mixed populations, most placebo patients stay stable** (about 60% in Tranquillo). Measuring arrest needs patients whose disease is active at entry.
- **Arrest fades when treatment stops** (mycophenolate), as repigmentation does (durability, [outcome 3](../durability/README.md)).

## What is coming

Ritlecitinib's other phase 3 trials register "proportion of participants achieving disease stabilization": Tranquillo 2 ([NCT06072183](https://clinicaltrials.gov/study/NCT06072183), to week 104) and Tranquillo LTE ([NCT06163326](https://clinicaltrials.gov/study/NCT06163326)). Neither has posted structured results. Protocol audit (`2026-12-06`): ClinicalTrials.gov records define stabilization only qualitatively ("the difference in the proportion of participants with stable disease at all timepoints"), while EADV 2026 LB-161 already publicized ~75%–80% freedom from progression on ritlecitinib vs ~60% on placebo across Tranquillo/Tranquillo 2; because the operational scoring rubric is undisclosed and headline proportions are partially public, we do not seal a Tranquillo 2 stabilization forecast as prospective.

Not about spread, despite its name: the deucravacitinib trial's primary endpoint "rate of depigmentation" ([NCT06327321](https://clinicaltrials.gov/study/NCT06327321)) is 50% improvement of facial depigmentation, a repigmentation measure.

## Gaps

- **A shared, patient-relevant definition:** drafted for clinical reviewer comment in [`arrest-definition-draft.md`](arrest-definition-draft.md) (Roadmap 1.2: mandatory active entry gate `VIDA >= +2` + `VSAS >= 2`, sustained zero-new-lesion / no-enlargement landmark arrest Week 12 → Week 52 under blinded photography, mandatory 24-week off-treatment durability follow-up, and NRI + Manski bounds).
- **A placebo- or vehicle-controlled trial in active disease**, and a check on whether the arrest lasts after stopping.
