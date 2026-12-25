# Trial concept: stop or step down after JAK-induced repigmentation?

A concept for an investigator-initiated trial, aimed at outcome 3 of [what success means](../success.md). **Not a protocol.** It needs a clinical lead, sites, ethics approval and funding.

## The question

After repigmentation on ruxolitinib cream, does a **light maintenance regimen** keep the response better than **stopping**?

**Why this question:**
- **Every responder faces it.** Patients and clinicians must decide whether to continue a costly cream indefinitely.
- **No trial answers it.** The one randomized withdrawal study compared stopping with continuing full treatment ([TRuE-V extension](README.md)). Nothing has tested a step-down.
- **The one maintenance trial was tiny.** Twice-weekly tacrolimus after other treatments had 35 patients, and its intention-to-treat result was inconclusive ([evidence](README.md#across-treatments-durability-is-poor-and-maintenance-may-help)).

## Design

| | |
|---|---|
| **Who** | Adults and adolescents with nonsegmental vitiligo who reached F-VASI75 on ruxolitinib 1.5% cream, approved in the US and EU, after at least 52 weeks |
| **Randomization** | 1:1, double-blind: **twice-weekly tacrolimus 0.1% ointment** on previously affected facial areas vs **vehicle ointment** (stopping) |
| **Primary endpoint** | Time to loss of F-VASI75, over 52 weeks: the TRuE-V definition, so results are comparable |
| **Secondary endpoints** | Loss of F-VASI90; loss of T-VASI50 in those with it; patient-reported noticeability (Vitiligo Noticeability Scale); rescue treatment; cost |
| **Size** | **Event-driven: 66 losses of response** give 80% power to detect a hazard ratio of 0.5 (two-sided 5%). That means about 64–185 patients per arm, depending on how often responses are lost after stopping |
| **Analysis** | Log-rank test and Cox model, pre-registered before enrolment. The result is forecast and sealed beforehand by our models, as a prospective test |

**Choices made, with the alternatives:**
- **Tacrolimus as the maintenance agent.** It is generic and cheap, has one maintenance trial, and its blinding is simple. The cost model ([`maintenance_cost.py`](../../scripts/durability/maintenance_cost.py), shown in the [Translational Discovery Suite](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#economics)) puts twice-weekly tacrolimus at $45 a year against $14,658 for continuous ruxolitinib, 99.7% less drug cost for a facial responder. Per relapse prevented that is $166–$340 against $47,747–$100,271, across the range of relapse after stopping the evidence allows, but the tacrolimus figure rests on one small trial whose effect was not significant once patients' several patches were allowed for. The alternative, twice-weekly ruxolitinib cream, tests a step-down of the same drug; it costs $2,094/year, and no trial gives its effect. A third arm would cover both, at about 1.5 times the size.
- **Facial F-VASI75 as the primary endpoint.** The face matters most to patients and is the most comparable with TRuE-V. Body response is secondary because it fades more and starts lower.
- **Ruxolitinib cream primary cohort + optional oral upadacitinib cohort (updated Dec 2026).** Ruxolitinib 1.5% cream has been in US/EU clinical use since 2022–2023 and supplies the largest pool of stable Week-52+ responders right now. Following **FDA approval of oral upadacitinib for nonsegmental vitiligo (November 2026)** and positive Phase 3 STOP-V1/V2 results for **oral povorcitinib (November 2026)**, a parallel stratified cohort of oral JAK responders can be enrolled under the same event-driven stop-vs-tacrolimus design—where avoiding continuous systemic immunosuppression carries both higher safety value and even steeper pharmacoeconomic savings.
- **Optional biomarker substudy (4-modality biopsy assay constraint, updated 2026-12-20).** Pre-registered validations across four orthogonal modalities—105 stitchless 1 mm punch biopsies (`GSE311770`, [`trm-cross-cohort-result.md`](trm-cross-cohort-result.md)), dissociated whole-skin scRNA-seq (`GSE298871`, [`trm-singlecell-deconvolution-result.md`](trm-singlecell-deconvolution-result.md)), intact 8 µm Visium HD spatial transcriptomics (`GSE326094`, [`spatial-visium-result.md`](spatial-visium-result.md)), and non-circular single-cell NNLS compartment deconvolution across all 105 1 mm punches (`PREREG-BIOPSY-COMPARTMENT-DECONV-GSE311770-2026-V1`, Seal #29, [`biopsy-compartment-deconv-result.md`](biopsy-compartment-deconv-result.md))—proved that untargeted shallow (~4M-read) 1 mm bulk RNA-seq carries a `6.1%` median dermal mRNA share (`AUROC = 1.000` vs `0.0%` in epidermal suction blisters), drops out intraepidermal $S_{\text{TRM}}$ genes (`7/11` core genes median CPM ≥ 1), and sweeps dermal vascular `S1PR1` from the papillary plexus (`90.7%` endothelial UMIs in scRNA-seq; `19.4x` vascular enrichment, `46` endothelial vs `0` T-cell 8 µm bins, median depth `115.4 µm` in Visium HD) directly into bulk denominators. Crucially, Seal #29 (`D3 = COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`) proved that even with an `r = 0.979` ambient-purified reference, statistical dermal/endothelial residualization cannot rescue paired `LS vs NL` $S_{\text{TRM}}$ in shallow untargeted 1 mm punches (`AUROC 0.573 -> 0.566`, $p = 0.292$). Moreover, standard 18,085-gene Visium HD FFPE probe sets omit `ITGAE`, `CD8B`, `GAPDH`, and `RPLP0` (while covering `12/12` follicular $S_{\text{McSC}}$ genes). Therefore, a translational $S_{\text{TRM}}$ substudy should collect **epidermal suction-blister roofs** (matching `GSE203262`, `0 µm` lamina lucida) or, if keeping 1 mm punches or FFPE sections, use **physical epidermal–dermal separation** or a **targeted high-sensitivity panel / custom FFPE spike-in (`ITGAE`, `CD8B`, `GAPDH`, `RPLP0`)**, sampling the **perilesional/repigmenting margin** as well as the repigmented center (`PL > LS` in `78.3%` of patients, $p = 0.0024$).

## Sample size

From `scripts/durability/maintenance_trial_size.py` ([`maintenance-trial-size.json`](data/maintenance-trial-size.json)): 80% power, two-sided 5%, 15% dropout, proportional hazards.

| One-year loss after stopping | HR 0.4 | HR 0.5 | HR 0.6 |
|---|---|---|---|
| 27% (TRuE-V, relapse below F-VASI75 after stopping the cream) | 114 per arm | 185 | 321 |
| 58% (sealed oral forecast's median) | 51 | 83 | 144 |
| 73% (TRuE-V, losing a threshold patients sit just above) | 39 | 64 | 112 |

- **The loss rate after stopping is the main unknown.** It depends on how close responders sit to the F-VASI75 threshold. That is why the trial counts events rather than patients.
- **Patients who just cross F-VASI75 lose it more readily** than TRuE-V's near-complete responders did, which favours the top two rows.

## What it would settle

If maintenance halves the risk of relapse, responders can keep most of their repigmentation with a cheap twice-weekly ointment instead of daily cream.
- **A positive result** answers a decision every responder faces.
- **A null result** is also useful: stopping would cost little.

## What is needed

- A clinical lead and sites that treat with ruxolitinib cream.
- Ethics approval, funding, trial registration.
- A statistician.

**Our part:** design support, the pre-registered analysis, and sealed forecasts of the result.
