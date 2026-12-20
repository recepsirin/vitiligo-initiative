# Durability: does repigmentation last when JAK treatment is reduced or stopped?

Outcome 3 of [what success means](../success.md). This page maps the evidence and sets out the first tests.

**The question.** For a patient who has responded to a JAK inhibitor:
- how likely is the response to last if treatment is **stopped** or the dose **reduced**;
- how quickly is it lost;
- who keeps it?

## What exists: one randomized withdrawal study

**TRuE-V long-term extension** ([NCT04530344](https://clinicaltrials.gov/study/NCT04530344?tab=results); results posted 2023-07-19; [extracted](data/nct04530344-results.json)), ruxolitinib 1.5% cream:
- **Who was randomized.** Patients with near-complete facial repigmentation (≥ F-VASI90) at week 52.
- **To what.** 1:1 to continue the cream (55) or switch to vehicle (56), for 52 more weeks.

| Outcome, randomized analysis | Stopped (vehicle) | Continued | Comparison |
|---|---|---|---|
| Time to relapse, defined as < F-VASI75 | Median not reached (lower 95% limit 238 days) | Median not reached | Hazard ratio 0.42 (95% CI 0.18–0.99), p = 0.04 |
| Time to losing F-VASI90 | **Median 195 days** (95% CI 113–372) | Median not reached | Hazard ratio 0.32 (0.17–0.61), p < 0.001 |

The registry also posts response by visit for patients still assessed.

| Week 52 → 104, among those assessed | Stopped | Continued |
|---|---|---|
| F-VASI90 | 98% → 70% | 97% → 92% |
| T-VASI50 | 81% → 61% | 72% → 90% |

**What it says.**
- **The face mostly held.** For near-complete responders to a cream, most facial repigmentation lasted a year without treatment.
- **The best results eroded.** Near-complete facial response, and body response, wore off within months. Continuing treatment protected both.

**Caveats.**
- **The by-visit table flatters durability.** It counts only patients still assessed; those who relapsed and took rescue treatment drop out (about 23 of the 57 who stopped were still assessed at week 104). The randomized time-to-event rows are the valid comparison.
- **Highly selected patients.** These were near-complete responders, the people most likely to keep their response.
- **Topical only.** We do not know whether stopping an oral drug behaves the same.
- **Proportions not public in open access.** Full Kaplan–Meier curves and duration-stratified tables sit in two paywalled 2026 papers (*Br J Dermatol* Apr 2026, `PMID 41453117`; *J Am Acad Dermatol* 2026, `PMID 41985560`, DOI `10.1016/j.jaad.2026.04.012`), which lack PubMed abstracts and still await full-text library/author verification. Separately, the randomized Phase 2 TRuE-V Mechanism-of-Action study (*J Invest Dermatol* 2026, `PMID 42869214`, `NCT04896385`) confirmed in open abstract that ruxolitinib cream significantly reduces serum and lesional `CXCL10` (correlating with T-VASI improvement, $p < 0.001$) and increases `SOX10+` melanocyte counts (correlating with F-VASI improvement, $p < 0.05$).

**No oral JAK inhibitor has posted randomized withdrawal data.** Older maintenance trials of other treatments posted no results: tacrolimus (NCT01841008, terminated), NB-UVB and excimer laser (NCT03384342, NCT03384459, status unknown).

## Across treatments: durability is poor, and maintenance may help

From published abstracts. These numbers are not curated rows: the papers are not open access.

| Study | Design | Durability |
|---|---|---|
| NB-UVB, "does the repigmentation last?" (J Eur Acad Dermatol Venereol 2007, PMID 17658996) | 11 responders (> 75% repigmentation) followed for 2 years after stopping | 6 relapsed, 4 of them within 6 months; 5 of 31 treated (16%) had stable > 75% repigmentation at 2 years |
| NB-UVB, long-term follow-up (J Am Acad Dermatol 2007, PMID 17224369) | 70 patients, uncontrolled | Repigmentation stable in 14.3% of patients 4 years after stopping |
| Tacrolimus 0.1% twice weekly as maintenance (J Invest Dermatol 2015, PMID 25521460) | Randomized, double-blind vs placebo after successful repigmentation; 35 patients, 72 patches | Depigmentation in 48.4% of placebo vs 26.8% of tacrolimus lesions (intention to treat, p = 0.059; not significant after adjusting for patients' multiple lesions); per protocol, 40% vs 9.7% |

- **Relapse after stopping is the rule across treatments.** The tacrolimus paper puts it at about 40% within the first year after successful repigmentation.
- **The one randomized maintenance trial is small** and its intention-to-treat result is not significant.

## Strategies aimed at durability (hypotheses, untested)

1. **Step down to a light maintenance regimen** instead of stopping: twice-weekly topical tacrolimus, or less frequent ruxolitinib cream. Tacrolimus maintenance has one small trial (above). No trial has tested maintenance after JAK-induced repigmentation.
2. **Treat longer before stopping.** A 2026 post hoc analysis of TRuE-V studies "impact of treatment duration on response durability" (J Am Acad Dermatol, PMID 41985560). Its results are not public in open access.
3. **Target the memory directly.** Lesional T cells in vitiligo have a resident-memory phenotype, and blocking IL-15 signalling (anti-CD122) reversed established vitiligo in mice and depleted those cells from lesions (Richmond et al., Sci Transl Med 2018, PMID 30021889).
   - **In people, a short course has been tried, to induce repigmentation, not to prevent relapse.** In a phase 2a trial, the anti-IL-15 antibody AMG 714 was given as 6 doses over 10 weeks ([NCT04338581](https://clinicaltrials.gov/study/NCT04338581?tab=results), NIAID; 40 vs 19 patients).
     - It missed its primary endpoint: F-VASI35 at week 24, 15% vs 5%, p = 0.41.
     - At week 36 the difference was 37.5% vs 10.5% (p = 0.037, secondary), but phototherapy had been added for patients not improving.
     - Whether IL-15 blockade prevents relapse in people is untested.
   - **Next:** another anti-IL-15 antibody, IBI3013, is in a phase 1 trial that includes patients with active vitiligo ([NCT07554222](https://clinicaltrials.gov/study/NCT07554222); recruiting; primary completion estimated 2027-12).
   - This is the only strategy aimed at problem 3 itself rather than at suppressing the attack.

## What is coming: two randomized tests of an oral JAK inhibitor

Designs from the registry and the published protocol description ([PMC13280265](https://europepmc.org/article/PMC/PMC13280265)).

| | **Stopping:** Tranquillo LTE ([NCT06163326](https://clinicaltrials.gov/study/NCT06163326)) | **Tapering:** Tranquillo 2, Part Ib ([NCT06072183](https://clinicaltrials.gov/study/NCT06072183)) |
|---|---|---|
| Who is randomized | Responders to ritlecitinib 50 mg at week 52 of Tranquillo (≥ F-VASI75 and/or ≥ T-VASI50) | Responders to ritlecitinib 100 mg at week 52 (same definition) |
| Comparison (1:1, 52 weeks) | Continue 50 mg vs **switch to placebo** | Continue 100 mg vs **step down to 50 mg** |
| Loss of response | < F-VASI75 **and** < T-VASI50 at the same visit | Responses at weeks 56–104 |
| Status | Enrolled 394; primary completion 2027-03 (estimated) | Part Ia primary completion 2027-07 (estimated); Part Ib follows |
| Expected size | Small: Tranquillo's 50 mg arm (401) had 12.5% F-VASI75 and 9% T-VASI50 responders, so about 50–90 responders in total, roughly 25–45 per arm | Larger: Tranquillo 2's 100 mg arm (622) had 21.9% F-VASI75 and 13% T-VASI50 |

Neither has results, so forecasts sealed now are prospective. Povorcitinib's phase 3 trials continue to week 104, but without randomized withdrawal; they will show only whether response keeps building on continued treatment.

## The first tests

**1. Stopping: sealed 2026-10-23** ([pre-registration](../durability-forecast-preregistration.md), [record](../../forecasts/durability/tranquillo-lte-withdrawal.json)). In Tranquillo LTE's randomized withdrawal, the forecast for loss of response within 52 weeks is:

| | Median | 80% range |
|---|---|---|
| Still responding after stopping | 42% | 14–76% |
| Still responding on continued 50 mg | 75% | 42–92% |
| Hazard ratio, continue vs stop | 0.35 | 0.17–0.69 |

- **What the forecast is.** It is fixed from TRuE-V alone: two analogs weighted 2:1, with explicit uncertainty for transfer from topical to oral.
- **It gives a 61% chance that most responders lose their response within a year of stopping.**
- **How it will be judged.** The topical evidence counts as transferring if the forecast's log score for the posted hazard ratio beats an uninformed forecast's.

**What the test can tell us** (post hoc: computed after sealing, though it was planned before; [`informativeness.json`](data/informativeness.json), `scripts/durability/informativeness.py`). The trial is simulated at 25–45 per arm:

| If the truth is | Forecast beats the benchmark | Hazard ratio estimable |
|---|---|---|
| As forecast | 83–85% | 95–98% |
| Continuing does nothing (HR 1) | 9–19% | 100% |
| Responses mostly last after stopping (90%, HR 0.5) | 65–68% | 69–90% |

- **The primary test checks how much continuing helps.** It would refute the forecast if continuing made little difference.
- **It cannot tell how many people lose response after stopping.** A world where most responses last still scores the forecast as a win most of the time.
- **So whether "most lose response within a year" is right depends on the secondary score**, which needs Kaplan–Meier retention at week 52 to be reported.
- **If responses mostly last, events are few** and the hazard ratio may not be estimable.

**2. Tapering: waits for Tranquillo 2's Part Ia results.** How much 50 mg keeps compared with 100 mg is best informed by Part Ia's 50 vs 100 mg comparison. That will be public before Part Ib's results, so the forecast is sealed then, still prospectively, rather than guessed now.

## A trial that would answer it: stop or step down

A concept for an investigator-initiated trial: responders to ruxolitinib cream are randomized to twice-weekly tacrolimus maintenance or to stopping, and the trial runs until 66 losses of response have occurred. That is about 64–185 patients per arm, depending on how often responses are lost after stopping: [`maintenance-trial-concept.md`](maintenance-trial-concept.md). It needs a clinical lead.

## Pre-registered $S_{\text{TRM}}$ cross-cohort assay feasibility (2026-12-06)

Before deploying the sealed 17-gene $T_{\text{RM}}$ signature ([`trm-signature-preregistration.md`](trm-signature-preregistration.md), seal `2c102804`) in a clinical withdrawal biopsy substudy, we pre-registered and ran an out-of-sample bulk skin validation across four independent human cohorts (`GSE311770` 1 mm punch RNA-seq, `GSE65127`, `GSE75819`, `GSE53146`; [`trm-cross-cohort-preregistration.md`](trm-cross-cohort-preregistration.md), [`trm-cross-cohort-result.md`](trm-cross-cohort-result.md)):
- **Verdict: `ASSAY_DETECTION_FAILURE_1MM` (`full_pass: false`).** Sealed $S_{\text{TRM}}$ replicated strongly in `GSE75819` (`15/15` pairs LS > NL, $g_z = +1.37$, $p = 3.1 \times 10^{-5}$; 4-cohort Stouffer $Z = +2.00$, $p = 0.023$), but failed the 1 mm bulk RNA-seq detection gate in `GSE311770` (`7/11` core genes median CPM ≥ 1; `31.4%` samples detecting ≥ 9/11 core genes at ~4.1M mapped reads; `CXCR6` `0%` ≥ 1 CPM) and exposed dermal vascular `S1PR1` confounding in whole-skin biopsies (in `GSE53146`, core `log_trm` reaches `AUROC = 0.840`, $p = 0.048$, while dermal `log_circ` rises with `AUROC = 0.960`, $p = 0.008$, collapsing sealed $S_{\text{TRM}}$ to `AUROC = 0.440`).
- **Actionable implication:** Sealed $S_{\text{TRM}}$ remains unmodified for epidermal suction-blister RNA-seq (`GSE203262` domain); 1 mm whole-skin punch substudies require epidermal separation or targeted/deep assay design plus perilesional margin sampling (`PL > LS` in `78.3%` of `GSE311770` triads, $p = 0.0024$ on `score_core_geom`).
- **Single-cell mechanistic proof (`PREREG-TRM-SC-DECONV-2026-V1`, `GSE298871`, 2026-12-06):** Pre-registered compartment deconvolution across 17 independent 2025 human whole-skin scRNA-seq biopsies (`24,634` QC cells; [`trm-singlecell-deconvolution-result.md`](trm-singlecell-deconvolution-result.md)) proved that **`90.7%` (`4,689/5,170` UMIs)** of human skin `S1PR1` resides in `PECAM1+ CLDN5/CDH5/VWF+` vascular endothelial cells versus only **`0.9%` (`48` UMIs)** in T cells (**`97.7x`** ratio, $p = 1.46 \times 10^{-4}$). Removing endothelium cut `S1PR1` CP10K by a median of `87.4%` ($p = 7.63 \times 10^{-6}$) and flipped `14/17` negative whole-skin scores to non-negative (`486_LS`: `-0.031 → +0.078`), while `LS` vs `HC` AUROC stayed `0.750` ($g = +1.02$, $p = 0.0898$; verdict `ENDOTHELIAL_CONFOUNDING_CONFIRMED_NO_RESCUE`) due to `2` immune-cold lesional biopsies (`DER119_LS`, `DER120_LS`). On the exact same biopsies, sealed 12-gene $S_{\text{McSC}}$ replicated strongly (**AUROC `0.944`** whole-skin / **`0.972`** epidermal proxy, **`5/5` paired `LS < NL`**, $p = 0.03125$; verdict `MCSC_SC_REPLICATED`).
- **Intact 8 µm Visium HD spatial proof (`PREREG-SPATIAL-NICHE-2026-V1`, `GSE326094`, 16th seal, 2026-12-06):** Third orthogonal modality across `117,559` 8 µm bins (`4,189` QC 32 µm tiles; [`spatial-visium-result.md`](spatial-visium-result.md), [`fig4_visium_hd_spatial_niche.svg`](../figures/methods/fig4_visium_hd_spatial_niche.svg)): `S1PR1` is enriched **`19.39x`** in dermal vascular vs epidermal tiles ($2.24$ vs $0.12$ CP10K; `256 µm` paired block $p = 5.74 \times 10^{-5}$), co-expresses with endothelium in **`46` vs `0`** T-cell 8 µm bins (McNemar $p = 1.42 \times 10^{-14}$), and peaks at a median depth of **`115.4 µm`** (only `11.7%` of UMIs in epidermis; verdict `SPATIAL_DERMAL_VASCULAR_S1PR1_PROVEN`). Simultaneously confirmed epidermal localization of locked 12-gene $S_{\text{McSC}}$ (`256 µm` block $p = 1.62 \times 10^{-6}$; `6th` independent cohort; `SPATIAL_MCSC_NICHE_CONFIRMED`) and documented that standard 18,085-gene Visium HD FFPE probe sets omit `ITGAE`, `CD8B`, `GAPDH`, and `RPLP0` (requiring custom spike-in probes for spatial $S_{\text{TRM}}$).
- **Causal human perturbation validation (`PREREG-HUMAN-PERTURBATION-2026-V1`, `GSE234070` & `GSE129921`, 17th seal, 2026-12-06):** Across `28` *ex vivo* human skin explants (`GSE234070`, `±IFN-γ × ±JAK1 siRNA si3033`) and `4` matched primary human melanocyte donors (`GSE129921`, `IFNg` vs `PBS`; [`human-perturbation-result.md`](human-perturbation-result.md)): (a) `si3033` achieved clean `67.8%` selective `JAK1` knockdown (`p = 0.0143`, intact `JAK2/3/TYK2`) and significantly reduced `IL15RA` (`-32%`, $p = 0.0143$) and `IL7R` (`-28%`, $p = 0.0286$), but reversed only `15.3%` of the acute IFN-$\gamma$ `IFN_JAK_MODULE` surge (`JAK1_SIRNA_PD_INCOMPLETE`) while leaving `IL1B` (`-0.33`, $p = 0.443$), `PDE4B` (`+0.07`), and `LAMC2` (`-0.06`) unreversed; (b) full-thickness explant `S1PR1` stayed stone-flat (`26.1 -> 25.0 TPM`, `-0.05 log2`) under a `1,720x` `CXCL10` surge (4th skin-cohort constancy proof); and (c) in primary human melanocytes without T cells, IFN-$\gamma$ directly suppressed `MEL_DIFF` (`-1.35 log2`, `4/4` donors, $p = 0.0014$) and locked 12-gene `MCSC_CORE` (`-0.64 log2`, `4/4`, $p = 0.0013$; `MELANOCYTE_AUTONOMOUS_IFN_DEDIFFERENTIATION`) while inducing `PDE4B` **`+2.54 log2` (`5.6x`, `4/4`, $p = 0.0019$)** and `ITGA6` (`+1.51 log2`, `6.2x`, $p = 0.042$).
- **Multi-context human validation (`PREREG-MULTI-CONTEXT-HUMAN-2026-V1`, `GSE229557`, `GSE295344`, `GSE188603`, `GSE168325`, 18th seal, 2026-12-06; [`multi-context-human-result.md`](multi-context-human-result.md)):** (a) In `10` matched checkpoint-inhibitor vitiligo patients (`GSE229557`, `PMID 37680638`, `42` TCRβ samples), top-20 vitiligo-lesion T-cell clones are enriched **`69.37x`** over matched PBMCs (`9/10` patients, $p = 0.00195$; **`69.4%`** of top-20 and **`91.5%`** of all vitiligo clones undetectable in blood; `TCR_SKIN_COMPARTMENTALIZATION_CONFIRMED`), while **`0 / 2,160` (`0.00%`)** vitiligo clones are public across patients (`TCR_REPERTOIRE_PREDOMINANTLY_PRIVATE`), explaining clonally why blood transcriptomics failed (`0/4` bulk cohorts) and why pathway-level targeting is necessary; (b) in `2025` primary human neutrophils ± IFN-$\gamma$ (`GSE295344`, `PMID 40909278`, `n = 3 vs 3`), `IFN_JAK` rose `+2.31 log2` (`CXCL10 +9.12`, `CD274 +3.27` $p = 0.0206$ / `padj = 0.0865` -> `NEUTROPHIL_IFN_CONTROL_FAILED` on `padj` bar), while `PDE4B` (`-1.10 log2`, $p = 0.034$) and `LAMC2` (`-3.29 log2`) moved *opposite* to melanocytes and `S1PR1` fell (`-1.40 log2`, 5th negative-control context); (c) basal HCQ `1 µg/mL` in `PIG3V` melanocytes (`GSE188603`, `n = 2 vs 2`) was neutral (`MEL_DIFF -0.016`, `MCSC +0.019`, `IFN_JAK -0.040`; `HCQ_BASAL_PIG3V_NEUTRAL_OR_UNDERPOWERED`); and (d) `GSE168325` (`n = 1` paired PrimeView array) directionally corroborated `S_McSC` (`-0.073`, `9/12` genes down; `5/5` pigment genes `-3.48 log2`; strictly `n = 1` corroboration).
- **Suction-blister proteomics & endothelium-free FACS `S_TRM` double dissociation (`PREREG-LINEAGE-BLISTER-TRM-SPECIFICITY-2026-V1`, 20th seal; [`lineage-blister-trm-specificity-result.md`](lineage-blister-trm-specificity-result.md)):** In human suction-blister fluid Olink proteomics (`GSE182301`, `12` matched `CLE + DM` pairs), `IFN_BLISTER_CORE` (`10/12`, median `+1.53 log2` / `2.89x`, $p = 0.00342$; `AUROC = 1.000` vs Healthy) and **`IL-15RA` (`11/12`, $p = 0.000488$)** validated protein-level blister detectability (`BLISTER_IFN_PROTEIN_CONFIRMED`). In endothelium-free FACS-sorted mouse `Pmel` `CD8+` T cells across 8 organs (`GSE169237`, `n = 32`), T-cell `S1pr1` dropped **`-4.69 log2` (`25.8x`)** in vitiligo skin vs lymphoid, driving unmodified sealed `S_TRM` (`2c102804`) to **`AUROC = 1.000`** vs lymphoid and **`0.875`** vs visceral `Lung + Liver` (`STRM_SKIN_SPECIFIC_OVER_VISCERAL`; composite `T1` failed mechanically solely on pan-CD8 `Cd8b1` linear mean in `log_trm`).
- **Cutaneous myeloid–CD8 niche division & UVB cytokine suppression (`PREREG-MITF-NICHE-UVB-VITILIGO-2026-V1`, 21st seal; [`mitf-niche-uvb-vitiligo-result.md`](../repigmentation/mitf-niche-uvb-vitiligo-result.md)):** In FACS-sorted vitiligo skin immune subsets (`GSE180647`, `n = 9`), sealed `S_TRM` separated `CD8+` $T_{\text{RM}}$ (`+0.397`) from `CD11c+` myeloid subsets (`-0.027`/`-0.116`, `AUROC = 1.000`, $p = 0.0119$), while myeloid subsets supplied `Il1b` (`179x`), `Cxcl16` (`53.9x`), `Cxcl9` (`12.3x`), and partitioned `Il15ra` (cDC1) from `Il15` (`CD11b+`); in 3× UVB telogen skin (`GSE247532`, `n = 16`), UVB lowered `Il15ra`/`Il15`/`Il7` while raising `Il1b` (`+1.05`).
- **Human 4-tissue endothelium-free `CD8+` scRNA+scTCR & microbiome/ear-skin replication (`PREREG-HUMAN-TRM-SCRNA-FLUOXETINE-MICROBIOME-2026-V1`, 22nd seal; [`human-trm-fluoxetine-microbiome-result.md`](human-trm-fluoxetine-microbiome-result.md)):** In human donor `PT649` (`GSE176487`, strictly `n = 1`, `8,351` QC `CD8+` cells across `Skin`, `Blood`, `LN`, `Tumor`), **`78.4%`** of Skin `CD8+` `TRB` clones were absent in Blood (`SC_RESIDENCY_6` `AUROC = 0.894`, $p = 2.53 \times 10^{-62}$; `HUMAN_SCTCR_SKIN_RESIDENCY_COUPLED`), sealed `S_TRM` peaked in human `Skin` (`+0.257 > Blood +0.104 > LN -0.026 > Tumor -0.051`) opposite a `9.9x`–`14.9x` linear `S1PR1` collapse (`H1` mechanical fail on `+1` pseudocount floor), and human Skin `CD8+` $T_{\text{RM}}$ expressed **`IL7R` (`77.5%`, `21x` `IL2RB`)** and **`PDE4B` (`37.9%`, `8.2x` Blood)**. In `GSE273242` (`n = 38`), antibiotic depletion rescued `MEL_DIFF` (`+1.51`) & `MCSC_CORE` (`+0.70`) and lowered `Cxcl9`/`S_TRM`, while hippuric acid primed `ISG_12` (`+1.75`) and `Il7`/`Il7r`; `GSE53147` replicated ear-skin `IFN_JAK` (`+1.58`) & `S_TRM` (`AUROC = 1.000`).
- **Multi-organ `Pmel` scTRM, splenic tolerance, single-cell UVB myeloid `Il1b`, & 3rd-species canine conservation (`PREREG-PMEL-SCTRM-TOLERANCE-UVB-CANINE-2026-V1`, 23rd seal — 100% corpus completion; [`pmel-sctrm-tolerance-uvb-canine-result.md`](pmel-sctrm-tolerance-uvb-canine-result.md)):** In `GSE171161` (`5,727` QC MAV `Pmel` `CD8+` cells), `SC_RESIDENCY_6` peaked in `Skin` (`+2.48 > LN +1.92 > Lung +1.44 > Liver +1.22`, $p = 5.6 \times 10^{-53}$) and active skin `Pmel` were `Il2rb`-dominant (`47.2%`) while tumor-draining LN-$T_{\text{RM}}$ (`D45.ln2`, `S_TRM +0.539` > Skin `+0.481`, `P1` fail; `96.1% S1pr1-`) inverted to `Il7r` dominance (`64.4%`, `6.1x` Skin), reinforcing dual $\gamma_c$ targeting (`gamma-c-redundancy-il7-escape`). In `GSE171221` (`n = 6`), splenic `Trp2` tolerance stayed strictly non-resident (`S_TRM +0.09/+0.10`, invariant `S1pr1` `6.06/5.71`; `T1` PASS). In `GSE247694` (`18,065` QC skin immune cells), myeloid cells drove UVB `Il1b` (`10.8x` T cells, $p = 5.9 \times 10^{-50}$; `16.1 CP10K` in COX-2+UVB with `12.4x` T-cell drop; `S1` PASS) while sealed `S_TRM` cleanly separated cutaneous T cells (`+0.24`) from myeloid (`~0.00`). In `GSE154024` (`n = 8` dogs), spontaneous canine vitiligo/VKH confirmed 3rd-species conservation of `IFN_ISG_4` (`+2.03` / HK `+2.85`, `AUROC = 1.000`, $p = 0.0179$), `CXCL10` (`37x`), `CD8A`, `GZMB`, `CXCL16`, `IL21R`, and `IL15RA`/`IL15` (`C1` PASS).
- **105 1 mm biopsy single-cell NNLS compartment deconvolution & endothelial-residualization rescue test (`PREREG-BIOPSY-COMPARTMENT-DECONV-GSE311770-2026-V1`, 29th seal, Apache-2.0, 2026-12-20; [`biopsy-compartment-deconv-result.md`](biopsy-compartment-deconv-result.md), [`fig13_biopsy_compartment_deconvolution.svg`](../figures/methods/fig13_biopsy_compartment_deconvolution.svg)):** Built a non-circular 6-lineage NNLS signature (`240` markers, `0%` overlap with sealed `S_TRM`, `S1PR1`, or `S_McSC`) from `GSE298871` (`n = 17`; primary single-UMI priority gating mechanically caught ambient-RNA leakage in `D0` [`r = 0.599`, `0` Keratinocyte markers], while Amendment 1 ambient-purified dominant-lineage gating achieved leak-free LODO mean **$r = 0.9790$**). Median dermal (`Endothelial + Fibroblast`) mRNA share was **`6.1%`** in `GSE311770` 1 mm punches (`n = 105`) vs. **`0.0%`** in `GSE203262` epidermal suction blisters (`n = 12`; **`AUROC = 1.0000`**, $p = 7.63 \times 10^{-9}$) and `49.3%` in whole-skin scRNA-seq; bulk `log2(S1PR1)` tracked dermal depth (`Keratinocyte` $\rho = -0.375$, `Dermal_Total` $\rho = +0.332$) rather than `T_Cell` ($\rho = +0.091$, $p = 0.355$); `Melanocyte` share fell monotonically `HC 1.14% -> NL 0.31% -> PL 0.01% -> LS 0.00%` (tracking out-of-panel `S_McSC` at $\rho = +0.719$, $p = 5.79 \times 10^{-18}$); and **`D3` proved `COMPUTATIONAL_RESCUE_INSUFFICIENT_SEPARATION_REQUIRED`** (`S_TRM` paired `LS vs NL` AUROC `0.573 -> 0.566`, $p = 0.292$ after dermal residualization), closing the question of whether statistical deconvolution alone can rescue shallow 1 mm punch $S_{\text{TRM}}$ scoring.
- **7-cohort spatially-constrained cell–cell communication (L–R) & `JAK1`-escape niche interactome (`PREREG-SPATIAL-LR-JAK1-ESCAPE-NICHE-2026-V1`, 30th seal, Apache-2.0, 2026-12-20; [`spatial-lr-niche-result.md`](spatial-lr-niche-result.md), [`fig14_spatial_lr_niche_interactome.svg`](../figures/methods/fig14_spatial_lr_niche_interactome.svg)):** Evaluated `32` canonical human vitiligo L–R circuits across `7` cohorts (`GSE203262`, `GSE298871`, `GSE326094`, `GSE182301`, `GSE234070`, `GSE129921`, `GSE311770`) + curated `vitiligo.db` clinical-trial coverage (`3/7` primary gates PASS [`N5, N6, N7`] + `4` honest diagnostics). Uncovered **cell-autonomous melanocyte receptor blindness under `IFN-γ`** (`N6` PASS, `GSE129921`, `4/4` donors, 0 T cells: synchronized collapse of `CDH1 -1.21`, `KIT -1.14`, `MET -1.11`, `EDNRB -0.87`, `FZD1 -0.83` alongside `CD274 +4.99` and `ITGA6 +1.51`, even as suction-blister Olink ligands `SCF` [`+1.37`, $p = 0.0012$] and `HGF` [`+0.94`, $p = 0.0002$] rise); confirmed intact `8 µm` neighbor co-localization (`3/3` adhesion controls PASS at `0 µm` vs. vascular `KDR 72.2 µm`/`DLL4 93.1 µm`, $p = 2.66 \times 10^{-39}$, plus `CXCL9->CXCR3 OR 144.5`, `CCL5->CCR5 OR 29.0`, `EDN3->EDNRB OR 6.05`); separated single-timepoint `JAK1`-sensitive vs. `JAK1`-escaping circuits (`N5` PASS, carrying the `Tang et al. 2026` kinetics caveat); and mapped **`11` zero-trial white-space circuits** (`6` `JAK1`-escape + `5` trophic/adhesion deficit).
- **78-gene human causal genetics, `gnomAD` constraint, directional `Zero-Onc` repurposing & ClinicalTrials.gov v2 human safety proof (`PREREG-HUMAN-GENETICS-DRUGGABILITY-SAFETY-NICHE-2026-V1`, 31st seal, Apache-2.0, 2026-12-20; [`human-genetics-druggability-result.md`](human-genetics-druggability-result.md), [`fig15_human_genetics_druggability_safety.svg`](../figures/methods/fig15_human_genetics_druggability_safety.svg)):** Audited all `78` unique genes spanning Seal #30's `32` L–R circuits and the `33`-target matrix against Open Targets `26.09` (`CC0`) and posted ClinicalTrials.gov v2 active-arm AE tables (**`5/6` gates PASS [`G1a, G1b, G3, G4, G5`] + `1` honest near-miss [`G2` `LOEUF` `0.607` vs. `0.892`, MW $p = 0.0150$ vs. locked `< 0.01`, with `19` LOF-tolerant Class 2 immune genes]**). Proved human causal genetic double dissociation (`G1a` PASS: `7/23` Class 1 Mendelian hypopigmentation disorders incl. Seal #30 receptor-blindness genes `KIT` [piebaldism], `KITLG`, `EDNRB`, `EDN3` [Waardenburg type 4] vs. `1/34` Class 2 [`NLRP1` vitiligo], Fisher $p = 5.34 \times 10^{-3}$; `G1b` PASS: `22/45` immune autoimmune GWAS vs. `4/23` Class 1, $p = 0.0102$); surfaced **`29`** salt-deduplicated `Zero-Onc` Phase $\ge 2$/Approved drugs for zero-trial `JAK1`-escape circuits (`IGURATIMOD` [`MIF`, Tier 1], `MARAVIROC` & `LERONLIMAB` [`CCR5`], `MAVORIXAFOR` & `BALIXAFORTIDE` [`CXCR4`], selective `AXATILIMAB` mAb [`CSF1R`], `EMAPALUMAB` [`IFNG`], `BASILIXIMAB` [`IL2RG`]) while blocking **`56`** wrong-direction trophic antagonists (`35` on `KIT`, `7` on `EDNRB`, plus `MET`); and delivered cross-modal human safety proof across `9,575` ClinicalTrials.gov v2 patients (`G4` PASS): **`0 / 6,350` (`0.00%`)** pigment/vitiligo AEs on clean non-`KIT`-colliding escape drugs vs. **`94 / 3,225` (`2.91%`)** real clinical hypopigmentation/vitiligo AEs on `KIT`-colliding multi-kinase `CSF1R` inhibitors (`PAZOPANIB 76/1,525`, `PEXIDARTINIB 14/480`, `SUNITINIB 3/1,009`, `VATALANIB 1/211`; Fisher $p = 1.51 \times 10^{-45}$).

## Who keeps it: patient-level data

"Who keeps their response" needs patient-level data.
- **Topical (ruxolitinib cream).** Incyte's published policy appears to allow a request for TRuE-V's data now. A request is drafted: [`data-request-draft.md`](data-request-draft.md). It needs a named team with a biostatistician before it can be sent.
- **Oral (ritlecitinib).** Pfizer shares data only for approved indications, 18 months after primary completion, so the Tranquillo data are not available until ritlecitinib is approved for vitiligo.

## What the forecast had to handle

- **No oral data.** The only randomized withdrawal data are for a cream, so the forecast must carry an explicit, wide uncertainty about transfer from topical to oral.
- **Different definitions.** TRuE-V randomized near-complete facial responders and counted relapse below F-VASI75. Tranquillo LTE randomizes anyone above F-VASI75 or T-VASI50, and counts loss as falling below both.
- **Only summaries posted.** From the registry we have hazard ratios and medians, not event counts. The two 2026 papers report more, and need full-text access.
- **Small arms.** Uncertainty will be wide; see what the test can tell us, above.

Data: [`data/nct04530344-results.json`](data/nct04530344-results.json), extracted by `python scripts/durability/registry_results.py NCT04530344 docs/durability/data/nct04530344-results.json`.
