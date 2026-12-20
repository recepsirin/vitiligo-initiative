# Scientific Brief — Vitiligo State of the Art

**Status:** Draft v0.4 (December 2026 — synchronized with `30/30` verified SHA-256 pre-registration seals [`25` Apache-2.0/CC-BY + `4` segregated `CC BY-NC 4.0` AlphaFold Kinome × ChEMBL 37 seals + `1` segregated `HAI-DEF` EmbeddingGemma multimodal seal], `6/6` verified mechanisms, and `100%` completion of all `40` viable expression GEO cohorts)  
**Audience:** Advisors, collaborators, funders  
**Purpose:** Current disease biology, treatments, pre-registered translational findings, and open evidence gaps as the scientific basis for the initiative.

---

## Executive summary

Vitiligo is an autoimmune disease characterized by loss of epidermal melanocytes, leading to depigmented macules and patches. For most patients the priority is twofold: **stop active spread** (especially in non-segmental vitiligo, NSV) and **restore pigment** on cosmetically and functionally important sites (face, hands, genitals).

The field has moved rapidly since ~2020: the **IFN-γ / CXCL10 / JAK–STAT axis** is now the dominant mechanistic frame for NSV, and **topical ruxolitinib** is approved in the US for NSV. Multiple **oral and topical JAK inhibitors** are in Phase 2–3. NB-UVB and topical corticosteroids remain first-line in many guidelines, but sequencing, combination, durability, and segmental vs non-segmental subtypes remain poorly standardized.

The initiative's tools (see the [README](../README.md)) are built to speed up evidence synthesis and hypothesis ranking, not to replace clinical judgment or peer review.

---

## Disease overview

### Subtypes

| Subtype | Approx. share | Course | Notes |
|---------|---------------|--------|-------|
| **Non-segmental vitiligo (NSV)** | ~85–90% | Often progressive, bilateral, autoimmune | Primary target for systemic and topical JAK programs |
| **Segmental vitiligo (SV)** | ~10–15% | Often stable after initial spread | Different pathophysiology (suggested neurogenic / local immune); fewer large trials |
| **Mixed / focal variants** | Minority | Overlap phenotypes | Evidence often pooled in trials — a known limitation |

### Core biology (working model)

1. **Melanocyte stress** → danger signals and antigen release  
2. **Adaptive immunity** → autoreactive CD8⁺ T cells in lesional skin  
3. **IFN-γ signaling** → JAK1/JAK2 → STAT1 → **CXCL10** recruitment loop  
4. **Melanocyte destruction** → clinical depigmentation  

Other axes remain active research areas: innate immunity, oxidative stress, microbiome, neural factors (especially SV), and genetics (PTPN22, NLRP1, etc.).

### What “success” means clinically

- **Spread arrest** — no new lesions / VASI activity score stable or improving  
- **Repigmentation** — often graded by **VASI**, **T-VASI**, **F-VASI**, or **Patient Global Assessment**  
- **Durability** — relapse after treatment stop is common; maintenance strategies are understudied  
- **Site difficulty** — acral (hands/feet) and leukotrichic vitiligo repigment poorly  

The initiative’s design goal aligns with these endpoints: candidates and combinations should be ranked by plausible effect on **spread control** and **repigmentation**, with explicit evidence level.

---

## Current treatment landscape

### Established / guideline-supported

| Modality | Role | Evidence level | Limitations |
|----------|------|----------------|-------------|
| **Topical corticosteroids / calcineurin inhibitors** | First-line topical | RCTs, long use | Skin atrophy, incomplete response, not durable alone |
| **NB-UVB phototherapy** | First-line for widespread NSV | Multiple RCTs | Access, time burden, variable response, acral sites |
| **Combination topical + phototherapy** | Common practice | Mixed RCT / observational | Optimal sequencing not settled |
| **Depigmentation** | Extensive refractory NSV | Established option | Irreversible; niche |

### Emerging / approved (JAK pathway)

| Agent | Route | Stage (vitiligo) | Notes |
|-------|-------|------------------|-------|
| **Ruxolitinib cream** | Topical | **Approved (US)** for NSV | Phase 3 data; EU Phase 3 active in corpus |
| **Povorcitinib** | Oral | Phase 3 | Incyte; NSV programs in EU CTR + CT.gov |
| **Upadacitinib** | Oral | Phase 3 | AbbVie; active EU trials |
| **Ritlecitinib** | Oral | Phase 3 | Pfizer |
| **Topical ruxolitinib variants** | Topical | Multiple trial arms | Dose/formulation comparisons in registry |

*Source in engine:* Open Targets disease `EFO_0004208` (`241` pharmacological/genetic priors), GWAS Catalog (`157` associations, `129` at $p < 5 \times 10^{-8}$), ClinicalTrials.gov, EU CTIS, and WHO ICTRP (`2,239` vitiligo trials total, including `45` JAK-family trials across `14` agents and `830` harmonized arm-endpoint-week rows).

### Repurposing and older candidates in corpus

The priors and trial registry also surface: **methotrexate**, **afamelanotide**, **tacrolimus**, **excimer laser**, **microneedling + topical**, **stem cell / melanocyte transplant** protocols, and numerous device / procedural studies.

---

## Evidence gaps & what the initiative has resolved vs. what remains open

1. **Combination and sequencing** — JAK + NB-UVB (`NCT05247489` open-label add-on), JAK + topical maintenance, and post-repigmentation withdrawal; addressed by our JAK atlas, sealed MBMA (`v0.2`–`v0.8`, with `v0.5` winning resolved prospective STOP-V T-VASI50 by `+4.19` nats), and HEOR maintenance comparisons ([`durability/README.md`](durability/README.md)).
2. **Subtype-specific and spread-arrest endpoints** — Our global Outcome 1 audit (`1,050` registered trials / `857` interventional; [`spread/README.md`](spread/README.md)) found only `83` (`9.7%`) measure disease activity or spread and `0` post arrest proportions; we drafted a consensus arrest rubric ([`spread/arrest-definition-draft.md`](spread/arrest-definition-draft.md)).
3. **Durability and relapse** — Randomized withdrawal data remain limited to topical ruxolitinib (`NCT04530344`, median F-VASI90 loss 195 days off drug); oral withdrawal (`NCT06163326` Tranquillo LTE) is prospectively sealed and pending 2027 readout.
4. **Biomarkers of response & relapse** — Across `12` pre-registered omics/proteomics/repertoire/perturbation seals covering **100% of all `40` viable expression GEO cohorts** in our corpus ([`methods-preprint-draft.md`](methods-preprint-draft.md) `v1.6`), we proved across 3 modalities (1 mm bulk, scRNA-seq, 8 µm Visium HD spatial) that dermal vascular `S1PR1` confounds untargeted whole-skin $S_{\text{TRM}}$ while endothelium-free `CD8+` $T_{\text{RM}}$ cleanly separate in mouse and human, validated 12-gene follicular $S_{\text{McSC}}$ across 6/6 human cohorts + staging/lineage controls, proved bulk blood transcriptomics fails (`0/4` cohorts) alongside private skin-locked TCR repertoires (`69.4x` enrichment, `0/2,160` public), and confirmed 3rd-species canine Type-1 IFN conservation (`GSE154024`). Prospective post-withdrawal epidermal biopsies and paired baseline-to-repigmentation biopsies remain the deciding clinical gaps.
5. **Acral / recalcitrant sites & enzymatic barriers** — Causal human melanocyte perturbations (`GSE129921`) proved IFN-$\gamma$ directly drives cell-autonomous dedifferentiation alongside melanocyte-specific `5.6x` `PDE4B` and `6.2x` `ITGA6` induction, distinct from chemical-phenol UPR (`GSE31641`) and `Mitf`-loss innate ISGs (`GSE102271`); bilateral clinical validation of PDE4 / follicular-mobilization co-targets remains open.
6. **Safety tradeoffs & global access** — Deterministic audit of all `30` CT.gov vitiligo trials with posted adverse events ([`safety-access/README.md`](safety-access/README.md)) quantified topical vs. oral JAK AESI profiles and a 99.7% annual drug-cost gap (\$45/yr generic tacrolimus vs. \$14,658/yr topical ruxolitinib).
7. **Mechanistic causal ladder** — Six falsifiable hypotheses pass `vitiligo mechanism verify` (`6/6`, [`mechanisms/README.md`](mechanisms/README.md)), separating demonstrated animal/in-vitro perturbations from unverified clinical claims.
8. **Ser/Thr kinome repurposing hypotheses (`CC BY-NC 4.0 / CC BY-SA 3.0`, `< perturbation_in_vitro`)** — Two segregated pre-registered audits (**Seals #24–#25** + Hardening Checks 1–4, [`kinome/README.md`](kinome/README.md)) mapped `50` evolutionarily conserved, human-skin-expressed Ser/Thr kinases across `11,764` ChEMBL 37 clinical small molecules (`46/50` kinases with Phase $\ge 2$ inhibitors, `18/22` `Zero-Onc` leads confirmed on-target proteome-wide, `111/112` sensitivity sites verified topologically accessible with `ITGA6 592T` eliminated as extracellular, `0/38` self-bias), packaged into the wet-lab falsification cascade [`VAL-KINOME-2026-V1`](kinome/kinome-preclinical-assay-cascade.md).

---

## Suggested reading (canonical entry points)

- Harris JE. Vitiligo and alopecia areata: apples and oranges? *Exp Dermatol* — shared JAK–IFN framing.  
- Rashighi M et al. CXCL10 is critical for IFN-γ–mediated autoreactivity in vitiligo. *Sci Transl Med*.  
- Rodrigues et al. Current and emerging therapies for vitiligo — review landscape.  
- FDA approval summary: Opzelura (ruxolitinib cream) for non-segmental vitiligo.  
- Open Targets Platform: vitiligo (`EFO_0004208`) association scores.  

*(Full bibliography to be maintained as a Zotero collection linked from the public site.)*

---

## Open scientific questions for advisors

1. Which **3–5 hypotheses** should we prioritize for first lab validation?  
2. Is **public Evidence Engine launch** acceptable before peer-reviewed methods paper, or should we run a **closed advisor beta** first?  
3. Minimum **graph quality bar** before citing graph relations in external materials?  
4. Preferred **outcome measures** for our first validation proposals (VASI vs activity scores vs transcriptomic surrogates)?  

---

*This brief is a living document. Corrections and additions from KOL review are expected before any external publication.*
