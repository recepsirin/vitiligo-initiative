# Global Vitiligo Recruiting Clinical Trial Access & Registry Coverage Audit

**Scope:** Deterministic, zero-LLM audit of all open-to-enrollment vitiligo clinical trials across 20 global trial registries (`ClinicalTrials.gov`, `WHO ICTRP`, `EU CTIS`, `ISRCTN`, `CTRI`, `ChiCTR`, `IRCT`, `DRKS`, `UMIN/jRCT`, `TCTR`, `PACTR`, `ReBEC`) harmonized in `data/vitiligo.db` (registry snapshot through `2026-11-09`).

**Strict Safety & Separation Principle:** The companion standalone Recruiting Trial Finder (`exports/hf_space/trial-finder.html` + `src/vitiligo/trials/matcher.py`) indexes **exclusively official public clinical-trial registry records** and is intentionally decoupled from all preclinical knowledge-graph / GNN drug-repurposing rankings.

---

## 1. Headline Empirical Findings

| Metric | Verified Count / Share | Clinical & Public-Health Interpretation |
|---|---:|---|
| **Deduplicated open-enrollment vitiligo trials** | **`216`** (`186` Recruiting, `30` Not yet recruiting) | Excludes `22` Active-not-recruiting, `4` Enrolling-by-invitation, `1` EU CTIS rollover-only study (`2024-520107-12-00`), and legacy EudraCT `"Authorised"` records (`2004`, `2021`); merges **`18` cross-registry open/authorised twins** (`EU CTIS`, `DRKS`, `ChiCTR` → canonical `NCT`) |
| **Interventional vs. Observational** | **`178`** Interventional / **`38`** Observational | Separating interventional treatment trials from observational/biobank/dermoscopy studies avoids burying treatment seekers |
| **ClinicalTrials.gov blind spot (global)** | **`68.5%`** (`148/216` non-CTGov) | Over two-thirds of open global vitiligo trials are invisible on ClinicalTrials.gov alone (`91.1%` in South Asia, `78.4%` in MENA, `62.7%` in East & SE Asia, `33.3%` in Europe) |
| **ClinicalTrials.gov blind spot (recent 2024+ interventional)** | **`43.2%`** (`41/95` non-CTGov) | Even restricting strictly to recently updated interventional trials, more than 2 in 5 live outside ClinicalTrials.gov |
| **Sub-Saharan Africa trial access desert** | **`0 / 216`** (`0.0%`) | All `3` open `PACTR` records enroll exclusively in Egypt (North Africa); Sub-Saharan Africa has zero open vitiligo trials across all 20 registries |
| **Registry staleness hazard (`<= 2023`)** | **`45.8%`** (`99/216`) | Nearly half of trials still marked `Recruiting` or `Not yet recruiting` have no update since `<= 2023` (predominantly legacy WHO ICTRP entries) and are explicitly badged for live verification |
| **Pediatric eligibility (`< 18` years)** | **`72`** eligible (`7` pediatric-only), **`84`** adult-only, **`60`** unspecified | Significant regional pediatric gaps (e.g., `1` pediatric-eligible trial among `52` open trials in India; `3` among `10` in the United States) |
| **Open site footprint** | **`551`** open sites across **`51`** countries & **`368`** cities | Closed/completed/withdrawn hospital sites on multi-site trials are strictly excluded from open recruiting site lists |

![Global Vitiligo Recruiting Clinical Trial Access and Registry Coverage Audit](figures/fig_trial_access_geography.svg)

---

## 2. Defensive Parsing & Anti-Error Guardrails (`src/vitiligo/trials/matcher.py`)

Real-world clinical trial feeds contain four subtle hazards that silently break naive matchers; every guardrail below is enforced deterministically and covered by unit tests ([`tests/unit/test_trial_matcher.py`](../../tests/unit/test_trial_matcher.py)):

1. **Cross-registry deduplication without promoting closed trials:** `16` of `18` `EU CTIS` `"Authorised"` vitiligo records mirror `ClinicalTrials.gov` trials (including closed Phase 3 trials such as `STOP-V1`/`STOP-V2`, `M19-044`, `B7981080`, `TAK-279`), plus `DRKS00037867 -> NCT07136467` and `ChiCTR` mirrors. Merging on normalized title, 65-char title prefix + shared country (catching the `NNbUVB` typo in `2025-524709-34-00` vs. `NCT07557693`), and EU CTIS protocol codes preserves `ClinicalTrials.gov`'s live site-level status while linking the twin ID transparently.
2. **Age-bound traps (`"65+"` and `"0 N/A (No limit)"`):** Maximum-age values ending in `+` (e.g., `"65+"`) or containing `"no limit"` (`"0 N/A (No limit)"`) are explicitly parsed as **`no_limit`** rather than capping adults at `65` or `0`. Trials with blank/unspecified age bounds (`60/216`) are **never silently excluded** when a user enters an age — they remain visible with a clear `"Age not specified in registry — verify directly"` flag unless the user opts into strict-bounds-only mode.
3. **Section- and negation-aware subtype/activity parsing:** Eligibility text is split strictly at `Exclusion Criteria` headings and `"non- segmental"` hyphen-space typos are normalized *before* scanning for standalone `segmental`, preventing non-segmental trials that *exclude* segmental vitiligo from ever matching segmental queries (`Non-segmental: 67`, `Both: 6`, `Segmental only: 2`, `Unspecified: 141`).
4. **Site-level & freshness hygiene:** Facilities marked `COMPLETED`, `WITHDRAWN`, `TERMINATED`, `SUSPENDED`, or `ACTIVE_NOT_RECRUITING` are filtered out of open site lists, and all records without a `2024+` update or future completion date (`99/216`) are visibly badged for live confirmation.

---

## 3. Reproducibility & Artifacts

- **Matcher & Audit Module:** [`src/vitiligo/trials/matcher.py`](../../src/vitiligo/trials/matcher.py)
- **Exporter & SVG Generator:** [`scripts/trials/export_trial_finder.py`](../../scripts/trials/export_trial_finder.py)
- **Committed Geography Audit JSON:** [`docs/safety-access/data/trial-access-geography-audit.json`](data/trial-access-geography-audit.json)
- **Vector Audit Figure:** [`docs/safety-access/figures/fig_trial_access_geography.svg`](figures/fig_trial_access_geography.svg)
- **Unit Tests:** [`tests/unit/test_trial_matcher.py`](../../tests/unit/test_trial_matcher.py)
- **Standalone Trial Finder UI (zero preclinical rankings):** `exports/hf_space/trial-finder.html` + `exports/hf_space/trial-finder.js` + `exports/hf_space/trial_finder.json(.gz)`
