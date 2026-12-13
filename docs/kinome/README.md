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
| [`kinome-hardening-audit.md`](kinome-hardening-audit.md) · [JSON](data/kinome-hardening-audit.json) | **Peer-Review Hardening Audit:** Full-proteome ChEMBL 37 off-target selectivity across all `22` `Zero-Onc`/systemic leads (`18/22` confirmed on-target; demotes `decernotinib` [`JAK3`], `tanzisertib` [`JNK`], `VX-702`) + Needleman–Wunsch exact human–mouse residue alignment (`17/17` [`100%`] primary exact `0 aa`; `94/112` [`83.9%`] sensitivity exact; catches `0/5` low-stringency white-space edges including extracellular `ITGA6 592T`). | Reproducible offline (`--offline`) |
| [`figures/fig_kinome_signaling_and_repurposing.svg`](figures/fig_kinome_signaling_and_repurposing.svg) | Pure-Python data-driven 3-panel vector figure generated deterministically by `scripts/kinome/make_kinome_figure.py`. | Visually verified |

## Reproducibility Commands

```bash
# Re-run Seal #24 offline from cached AlphaFold Kinome responses
python scripts/kinome/validate_alphafold_kinome.py --offline

# Re-run Seal #25 offline from cached ChEMBL 37 + Open Targets 26.09 responses
python scripts/kinome/validate_kinome_repurposing.py --offline

# Run the peer-review hardening audit offline (full-proteome selectivity + residue alignment)
python scripts/kinome/run_hardening_audit.py --offline

# Regenerate the 3-panel vector SVG figure
python scripts/kinome/make_kinome_figure.py

# Verify all 25 cryptographic pre-registration seals
python scripts/model/verify_preregistrations.py
```
