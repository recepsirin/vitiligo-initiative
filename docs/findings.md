# JAK inhibitors in vitiligo: what we found (October 2026)

Open research by the Vitiligo Initiative, for expert review. Not medical advice.

## What we built

- **Atlas.** 45 vitiligo studies of 14 JAK-family drugs, linked across registries. 14 have posted results.
- **Arm table.** Those results turned into 830 comparable rows (arm × endpoint × week), plus results that only papers report, each tied to its printed table cell.
- **Scenario model.** Predicts responder rates by drug, dose and week. It is judged only on trials it has not seen, and its forecasts are sealed before we look at their results.
- **Discovery loop.** Tests claims on held-out trials with false-discovery-rate control.
- **Simulator trial run.** A mechanistic, patient-level model of repigmentation, searched under a pre-registered plan.
- **Evidence watch and ranking.** A weekly search for new trials, papers and filings, and a pre-registered ranking of pending results by how much they would change the model's answers ([ranking](../forecasts/voi/ranking/README.md)).

Every forecast, test and model change is recorded, including the ones that failed.

## What we found

1. **Phase 3 oral programmes responded far less than phase 2 suggested.**
   - Upadacitinib F-VASI75: at least 51% at week 52 in phase 2, about 25% at week 48 in phase 3.
   - Povorcitinib 30 mg F-VASI75 at week 52: 18.9% in both phase 3 trials (placebo 6.8% and 3.1%).
   - Our v0.2 model forecast the oral phase 3 trials 13–34 points too high, and povorcitinib 28 points too high.
   - Topical ruxolitinib shows no such gap (about 30% at week 24 in both phases).
2. **Response appears to keep rising after week 24, but much of the rise is the denominator.** Ruxolitinib 1.5% BID F-VASI75 reads 30% at week 24 and 52% at week 52 — and the trials measure those two weeks differently. Week 24 imputes missing results over all 222 randomised; week 52 counts only the 177 still assessed. Over the group that started, week 52 is between **38% and 59%**, and nothing in the record narrows it. The later figures (74% and 89% at weeks 104 and 156) come from arms down to 19 and 9 patients, where the rate climbs as the denominator collapses. Response does build after week 24 — the week-52 floor of 38% is above the week-24 figure — but not by as much as the published numbers suggest ([scenario model](jak-scenario-model.md#data-rules)).
3. **Placebo response at one year is low,** 2–7% in phase 3, below what models extrapolate from week 24.
4. **Phase 2 dose comparisons are too small to settle dose questions.** On the current data the discovery loop abstained on all 188 open comparisons (drug vs placebo, dose vs dose, regimen vs regimen), because no test had a reasonable chance of a valid discovery.
5. **Registry status misses public results.** 12 of our 15 sealed forecasts turned out to have public toplines before sealing, and povorcitinib's phase 3 toplines went unnoticed for six months. Sealing now requires recording a search of press releases and conference abstracts.
6. **Model structure alone could not learn the phase 3 gap.** A pre-registered v0.3, fitted without phase 3 oral data, did no better than v0.2, so it was not adopted. Two challengers trained on the toplines (v0.4, v0.5) now forecast beside v0.2 and are scored as results post. Their median forecasts differ most for ruxolitinib cream in children (24%, 13% and 20% F-VASI75 at week 24), but their intervals overlap, so it will take several results to tell them apart ([scoreboard](../forecasts/README.md#scoreboard)).
   - **First outside check:** on povorcitinib, an oral programme none of them has facial data for, v0.4 and v0.5 beat v0.2 by about 1.5 nats ([check](../forecasts/povorcitinib-phase3/README.md)). This was computed after the results were public, so it does not count toward the pre-registered comparison.
   - **Resolved prospective test (2026-11-02):** when STOP-V1 and STOP-V2 week-52 T-VASI50 results published in *Nature Medicine* (`18.4%` vs `6.5%`; `12.9%` vs `4.8%`), sealed `v0.5` beat `v0.2` by **`+4.19` nats** (`19.8%` active / `5.1%` placebo predicted vs `v0.2`'s `16.7%` / `15.7%`).
7. **Structural follow-up (`v0.6`–`v0.8`, December 2026):** three pre-registered isolations tested arm-level baseline VASI severity (`v0.6`, `−2.79` nats E1, not adopted), phototherapy `T50_photo` separation (`v0.7`, cut TRuE-V facial week-52 overshoot 76%, not adopted), and `T50_photo` + week-24-saturated placebo drift (`v0.8`, resolved `8/8` TRuE-V facial Manski brackets with `+0.00 pp` overshoot and `+1.64` nats T-VASI E1, but undershot 4/8 T-VASI brackets, not qualified). `v0.2` remains default until controlled week-48/52 Phase 3 tables post.
8. **1 mm biopsy assay feasibility for durability (`PREREG-TRM-CROSSCOHORT-2026-V1`, December 2026):** pre-registered cross-cohort validation of the sealed 17-gene $S_{\text{TRM}}$ score across 105 stitchless 1 mm punch biopsies (`GSE311770`) and three microarray cohorts found that shallow (~4.1M-read) untargeted 1 mm bulk RNA-seq drops out rare intraepidermal $T_{\text{RM}}$ transcripts (`7/11` core genes median CPM ≥ 1) and introduces dermal vascular `S1PR1` confounding (`96.1%` detected in whole skin vs `0%` in epidermal suction blisters), while `ITGAE` and perilesional margins remain strongly enriched ([result](durability/trm-cross-cohort-result.md)).

Details: [forecasts and scoreboard](../forecasts/README.md) · [topline check](../forecasts/TOPLINE-CHECK-2026-10-14.md) · [povorcitinib check](../forecasts/povorcitinib-phase3/README.md) · [`v0.6`](model-v0.6-result.md) / [`v0.7`](model-v0.7-result.md) / [`v0.8`](model-v0.8-result.md) · [$S_{\text{TRM}}$ feasibility](durability/trm-cross-cohort-result.md) · [curated paper results](../curation/README.md) · [scenario model](jak-scenario-model.md) · [simulator](../lab/simulator/README.md) · [discovery loop](discovery-loop-plan.md)

## What we need from experts

1. **The phase 2 → 3 gap for oral drugs.** Is it real, and what drives it? For example, the active/stable disease mix, disease extent, prior therapy, or how responders were counted.
2. **Ruxolitinib phase 2 (NCT03099304).** Did the 1.5% BID arm continue unchanged through week 52? We assume it did.
3. **Topline numbers.** Do sponsors count missing patients as non-responders, or impute them? We assume non-responders.
4. **The question that matters most.** Tapering, stopping, maintenance or combinations: which should a model try to answer first?
5. **Missing data.** Which trials, sponsor datasets or registries are we not seeing?
