# AlphaFold Kinome & Clinical Repurposing Module (`docs/kinome/`)

> **License & Governance Boundary:** All analyses in this directory build on EMBL-EBI / Google DeepMind **AlphaFold Kinome** predictions (**CC BY-NC 4.0**, non-commercial research only) and **ChEMBL 37** (**CC BY-SA 3.0**) / Open Targets `26.09`. Everything under `docs/kinome/` is strictly segregated from our Apache-2.0 / `CC BY 4.0` Knowledge Graph and Zenodo releases, and all structural/repurposing predictions sit **strictly below `perturbation_in_vitro`** until validated in primary human skin models.

![AlphaFold Kinome x ChEMBL 37 Signaling & Clinical Repurposing Audit](figures/fig_kinome_signaling_and_repurposing.svg)

## Contents

| Document / Artifact | Purpose | Status |
|---|---|---|
| [`alphafold-kinome-vitiligo-preregistration.md`](alphafold-kinome-vitiligo-preregistration.md) | **Seal #24 (`PREREG-ALPHAFOLD-KINOME-VITILIGO-2026-V1`):** Locked 4-arm audit protocol across 12 canonical vitiligo Ser/Thr controls and 38 human + 38 mouse ortholog substrates. | SHA-256 verified (`e50016faa7ce`) |
| [`alphafold-kinome-vitiligo-result.md`](alphafold-kinome-vitiligo-result.md) · [JSON](data/alphafold-kinome-vitiligo-validation.json) | **Seal #24 Results:** Gate 1 **`AF_KINOME_VITILIGO_CALIBRATED`** (`7/12` top-15, median rank `9.0`, $p = 0.00195$, `0` Tyr), Gate 2 **`HUMAN_MOUSE_KINOME_CONSERVED`** (`OR = 52.8`, $p = 1.79 \times 10^{-11}$), Gate 3 retinal `GRK1`/testis `GRK4` pruning, and exploratory `score >= 0.25` discovery map (`50` conserved skin-expressed kinases). | Reproducible offline (`--offline`) |
| [`kinome-chembl-repurposing-preregistration.md`](kinome-chembl-repurposing-preregistration.md) | **Seal #25 (`PREREG-KINOME-CHEMBL-REPURPOSING-2026-V1`):** Locked 4-arm ChEMBL 37 (`11,764` clinical small molecules) × Open Targets `26.09` repurposing, topicality, oncology-exclusion, and 50-kinase selectivity protocol. | SHA-256 verified (`f553fe5c9436`) |
| [`kinome-chembl-repurposing-result.md`](kinome-chembl-repurposing-result.md) · [JSON](data/kinome-chembl-repurposing-validation.json) | **Seal #25 Results:** `46/50` kinases (`11.5x` vs. local KG) with `132` Ph$\ge 2$ inhibitors, `43` oncology-only excluded, **`8`** strict `Zero-Onc` clean immune `MAPK14` drugs (`BMS-582949`, `losmapimod`, `ARRY-797`), **`7`** strict `Zero-Onc` clean regenerative drugs (`netarsudil`, `ripasudil`, `tideglusib`, `indirubin`), white-space PKC bridges (`sotrastaurin`, `ruboxistaurin`), & `24/50` Open Targets chemical probes. | Reproducible offline (`--offline`) |
| [`kinome-preclinical-assay-cascade.md`](kinome-preclinical-assay-cascade.md) | **Protocol `VAL-KINOME-2026-V1`:** Laboratory-ready 3-stage wet-lab falsification cascade (primary human melanocytes -> *ex vivo* human skin explants -> skin `CD8+` $T_{\text{RM}}$ co-culture) with explicit go/no-go criteria and dual-axis conflict counter-screens. | Ready for wet-lab review |
| [`kinome-hardening-audit.md`](kinome-hardening-audit.md) · [JSON](data/kinome-hardening-audit.json) | **Peer-Review Hardening Audit (Checks 1–4):** Full-proteome ChEMBL 37 selectivity across all `22` `Zero-Onc`/systemic leads (`18/22` on-target; demotes `decernotinib` [`JAK3`], `tanzisertib` [`JNK`], `VX-702`), Needleman–Wunsch exact residue alignment (`17/17` [`100%`] primary `0 aa`; `94/112` [`83.9%`] sensitivity), automated UniProtKB residue topology + ectokinase gate (`17/17` primary & `111/112` [`99.1%`] sensitivity accessible across `36` orthologs; mechanically isolates `ITGA6 592T` in `Extracellular 24–1050`), and `0/38` kinase self-assignment audit (`5` Tyr-kinase substrates). | Reproducible offline (`--offline`) |
| [`kinome-singlecell-spatial-preregistration.md`](kinome-singlecell-spatial-preregistration.md) · [`kinome-singlecell-spatial-result.md`](kinome-singlecell-spatial-result.md) · [JSON](data/kinome-singlecell-spatial-validation.json) | **Seal #26 (`PREREG-KINOME-SINGLECELL-SPATIAL-CORESIDENCY-2026-V1`):** Single-cell (`43,635` QC human vitiligo skin cells: `GSE298871` + `GSE203262`) & 8 µm Visium HD spatial (`GSE326094`, `117,559` bins) co-residency audit — `4/4` arms PASS (`S1PR1–GRK2/5/6` `92.3%` endothelial & `15.7×` vascular/epi; `16/16` `VAL` leads co-resident; `11` bulk edges reclassified; `PRKCQ` `0.0%` & `PRKCB` `0.9%` immune-restricted vs `PRKCA`/`PRKCD`/`PRKD1` in melanocytes; `4/4` Tier 1A in `11/11` LS; regen `2.69×` epidermis/vascular). | SHA-256 verified (`0bf7fbafb76c`) |
| [`kinome-clinical-safety-audit.md`](kinome-clinical-safety-audit.md) · [JSON](data/kinome-clinical-safety-audit.json) | **ClinicalTrials.gov v2 Posted AE Safety Audit (`18` On-Target Leads):** Deterministic human safety denominators across **`13/18`** leads, **`69`** unique posted trials (`11,466` active vs. `7,089` comparator exposures; `3` active vs. `0` control pigmentation events): topical ROCKi (`N = 4,360`) shows `<2%` SAE / `0` LFT / `0` pigment; oral p38$\alpha$ confirms LFT/rash/pigment class liabilities (grounding topical-only rule); `ruboxistaurin` (`N = 1,068`) matches placebo SAE with `0` rash/pigment, whereas `sotrastaurin`'s sole posted CT.gov trial (`NCT01801358`) is a MEK162 uveal-melanoma combo. | Reproducible offline (`--offline`) |
| [`kinome-structure-genetics-escape-preregistration.md`](kinome-structure-genetics-escape-preregistration.md) · [`kinome-structure-genetics-escape-result.md`](kinome-structure-genetics-escape-result.md) · [JSON](data/kinome-structure-genetics-escape-validation.json) | **Seal #27 (`PREREG-KINOME-STRUCTURE-GENETICS-ESCAPE-2026-V1`):** 3D AlphaFold DB v6 Shrake–Rupley RSA + pLDDT (`RSA 0.711` vs. `0.497`, $p = 5.39 \times 10^{-4}$; `MOD_RES` `OR = 10.46`; confirms `JAK1 228S` exposed/curated while killing buried `CTNNB1 179S` [`0.000`] & `IL1B 133S` [`0.018`]), `51`-kinase `gnomAD`/MGI genetics (`5/6` Tier 1B constrained -> topical delivery; honest `8/14` `SG2b` miss; `PRKCD` ALPS `0.90`), causal `GSE234070` `JAK1`-siRNA escape (`4/4` Tier 1A `94.5–114.6%` retained vs. `JAK1` `32.2%`), & `105`-biopsy `GSE311770` border (`12/14` >= 5 CPM; `ROCK1`/`ROCK2` elevated in `PL`, $p < 0.007$). | SHA-256 verified (`ecd9cb0fa3b8`) |
| [`kinome-preprint-draft.md`](kinome-preprint-draft.md) | **Standalone Technical Note Draft (`v1.1`, `CC BY-NC 4.0 / CC BY-SA 3.0`):** Self-contained publication manuscript synthesizing Seals #24–#27, Hardening Checks 1–4, all three 3-panel vector SVGs, the `69`-trial CT.gov AE safety audit, and `VAL-KINOME-2026-V1` (renders to offline HTML/PDF via `scripts/review/render_preprints.py`). | Ready for review / PDF rendered |
| [`data/kinome-space-summary.json`](data/kinome-space-summary.json) · [`figures/fig_kinome_signaling_and_repurposing.svg`](figures/fig_kinome_signaling_and_repurposing.svg) · [`figures/fig_kinome_singlecell_spatial.svg`](figures/fig_kinome_singlecell_spatial.svg) · [`figures/fig_kinome_structure_genetics_escape.svg`](figures/fig_kinome_structure_genetics_escape.svg) | Pure-Python data-driven 3-panel vector figures (`make_kinome_figure.py`, `make_kinome_sc_spatial_figure.py`, `make_kinome_sge_figure.py`) & compact Space summary (`export_space_kinome.py`), published live as segregated `CC BY-NC 4.0` Hugging Face Dataset ([`vitiligo-initiative/vitiligo-alphafold-kinome-audit`](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-alphafold-kinome-audit), `9` configs, `405` rows) and interactive visual card in [`vitiligo-initiative/vitiligo-discovery-suite#methods-validations`](https://huggingface.co/spaces/vitiligo-initiative/vitiligo-discovery-suite#methods-validations). | Visually verified & live |

## Reproducibility Commands

```bash
# Re-run Seal #24 offline from cached AlphaFold Kinome responses
python scripts/kinome/validate_alphafold_kinome.py --offline

# Re-run Seal #25 offline from cached ChEMBL 37 + Open Targets 26.09 responses
python scripts/kinome/validate_kinome_repurposing.py --offline

# Run the peer-review hardening audit offline (Checks 1-4: selectivity, homology, topology, self-bias)
python scripts/kinome/run_hardening_audit.py --offline

# Export compact segregated Space summary JSON
python scripts/kinome/export_space_kinome.py

# Run Seal #26 single-cell (GSE298871/GSE203262) & 8 um Visium HD spatial (GSE326094) co-residency audit
python scripts/kinome/validate_kinome_singlecell_spatial.py

# Run deterministic ClinicalTrials.gov v2 posted AE safety audit offline across 18 leads
python scripts/kinome/run_clinical_safety_audit.py --offline

# Run Seal #27 offline (3D AFDB v6 RSA/pLDDT, gnomAD/MGI genetics, JAK1-siRNA escape & 105-biopsy border)
python scripts/kinome/validate_kinome_structure_genetics_escape.py --offline

# Regenerate all three 3-panel vector SVG figures
python scripts/kinome/make_kinome_figure.py
python scripts/kinome/make_kinome_sc_spatial_figure.py
python scripts/kinome/make_kinome_sge_figure.py

# Verify all 27 cryptographic pre-registration seals
python scripts/model/verify_preregistrations.py
```
