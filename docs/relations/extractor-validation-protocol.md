# Relation Extractor Structural Audit & Blinded 400-Relation Dual-Annotator Validation Protocol

**Model audited:** `biored-biomedbert-silver-gold` ([`vitiligo-initiative/vitiligo-relation-extractor`](https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor))  
**Scope:** All `21,138` extracted KG edges (`44,004` quoted evidence snippets) in `data/vitiligo.db`  
**Artifacts:**
- Automated structural & cross-database audit ledger: [`extractor-structural-audit.json`](extractor-structural-audit.json)
- Blinded 400-relation annotation sheet (for Annotator A & Annotator B): [`extractor-validation-blind-sheet.csv`](extractor-validation-blind-sheet.csv)
- Standalone offline HTML Dual-Annotator & Adjudication Workbench (zero CDN / strictly blinded): [`annotator-workbench.html`](annotator-workbench.html)
- Sealed stratification & calibration key (withheld from annotators): [`extractor-validation-key.json`](extractor-validation-key.json)
- Audit, validation & scoring CLI: [`scripts/review/run_extractor_validation_audit.py`](../../scripts/review/run_extractor_validation_audit.py) ([`src/vitiligo/relations/validation_audit.py`](../../src/vitiligo/relations/validation_audit.py), [`src/vitiligo/relations/annotator_workbench.py`](../../src/vitiligo/relations/annotator_workbench.py))

![Automated Structural, Cross-Database & Provenance Audit of vitiligo-relation-extractor](../figures/methods/fig19_extractor_audit.svg)

---

## 1. Strict Separation: Automated Structural Audit vs. Human Precision

Our prior v1 manual spot-check (`45 / 60 = 75.0%`, Wilson 95% CI `[62.8%, 84.2%]`; vitiligo-anchored `15 / 17 = 88.2%`, `[65.7%, 96.7%]`) was single-annotator and underpowered for per-predicate precision reporting in a Knowledge Graph manuscript.

This package separates two complementary layers cleanly so automated heuristics are **never** conflated with human ground-truth precision:
1. **Full-Corpus Automated Structural, Cross-Database & Linguistic Audit** (complete below across all `21,138` edges / `44,004` snippets).
2. **Stratified Blinded Dual-Annotator Human Validation Pack (`N = 400`)** ready for two independent human annotators (`Annotator A` and `Annotator B`), with an offline deterministic CLI computing exact unweighted/linear-weighted/binary Cohen's $\kappa$, per-predicate Wilson 95% CIs, section-stratified precision, confidence calibration, and error-taxonomy counts.

---

## 2. Full-Corpus Automated Structural Audit (`21,138` Edges, `44,004` Snippets)

### 2.1 Cross-Database Independent Corroboration & Linguistic Flags by Predicate

Curated corroboration checks independent presence of the exact triple in `ChEMBL`, `DrugCentral`, `ClinicalTrials.gov` / `EUCTR` / `ICTRP` / `ISRCTN`, `posted_result` / `curated_result`, `WikiPathways`, `GO`, `GWAS`, `GEO` / `expression`, or `OpenTargets`; independent text-mining corroboration checks `PubTator 3.0`.

| Predicate | Edges | Snippets | Curated DB corrob. | PubTator 3.0 corrob. | Any indep. corrob. (Wilson 95% CI) | Polarity conflicts | Primary section | Both entities in snippet | Negation cue | Hedging cue |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|
| **`TREATS`** | `359` | `3,780` | **`33.1%`** (`119`) | **`52.1%`** (`187`) | **`56.8%`** `[51.7%, 61.9%]` | `1` | `34.4%` | `79.8%` | `3.3%` | `12.8%` |
| **`CAUSES`** | `1,448` | `2,231` | `0.2%` (`3`) | `20.6%` (`299`) | `20.8%` `[18.8%, 23.0%]` | `18` | `17.4%` | `50.3%` | `2.8%` | `16.2%` |
| **`TARGETS`** | `49` | `67` | `0.0%` (`0`) | `18.4%` (`9`) | `18.4%` `[10.0%, 31.4%]` | `0` | `9.0%` | `38.8%` | `6.0%` | `16.4%` |
| **`ACTIVATES`** | `744` | `1,073` | `0.1%` (`1`) | `16.4%` (`122`) | `16.5%` `[14.0%, 19.4%]` | `1` | `28.1%` | `24.4%` | `2.0%` | `19.9%` |
| **`ASSOCIATED_WITH`** | `16,792` | `33,706` | `2.1%` (`345`) | `15.6%` (`2,620`) | `16.4%` `[15.9%, 17.0%]` | `0` | `17.5%` | `26.6%` | `1.6%` | `20.0%` |
| **`INHIBITS`** | `1,746` | `3,147` | `2.0%` (`35`) | `11.2%` (`195`) | `12.3%` `[10.8%, 13.9%]` | `4` | `14.3%` | `34.0%` | `1.6%` | `14.5%` |
| **All extracted edges** | **`21,138`** | **`44,004`** | **`2.4%`** (`503`) | **`16.2%`** (`3,432`) | **`17.1%`** `[16.6%, 17.6%]` | **`24`** | **`19.0%`** | **`32.8%`** | **`1.8%`** | **`18.8%`** |

### 2.2 Monotonic Score Calibration Against Independent Corroboration

Higher BiomedBERT probabilities strongly and monotonically predict independent external agreement (**`4.1×`** overall lift; **`19.3×`** curated-database lift from the lowest to highest bin):

| Max extractor probability bin | Edges | Curated DB corrob. | Any independent corrob. | Wilson 95% CI |
|---|---:|---:|---:|---|
| `[0.80, 0.90)` | `6,408` | `0.4%` (`28`) | `8.9%` (`568`) | `[8.2%, 9.6%]` |
| `[0.90, 0.95)` | `4,501` | `0.6%` (`29`) | `12.2%` (`549`) | `[11.3%, 13.2%]` |
| `[0.95, 0.99)` | `6,242` | `1.7%` (`108`) | `16.8%` (`1,046`) | `[15.9%, 17.7%]` |
| **`[0.99, 1.00]`** | **`3,987`** | **`8.5%`** (`338`) | **`36.2%`** (`1,442`) | **`[34.7%, 37.7%]`** |

### 2.3 Key Structural Findings & Systematic Failure Modes Identified

1. **Secondary-section provenance dominance (`81.0%`):** Nearly three quarters of all full-text extracted snippets originate in `INTRO` (`47.3%`, `20,793`) and `DISCUSS` (`24.2%`, `10,629`), plus `METHODS` (`7.6%`) and `CONCL` (`2.1%`), whereas only **`19.0%`** (`8,339`) come from primary empirical sections (`RESULTS` `13.9%`, `ABSTRACT` `2.4%`, `CASE` `1.4%`, `REGISTRY` `1.2%`). Hedging cues peak in `CONCL` (`29.4%`) and `DISCUSS` (`25.2%`) vs. `RESULTS` (`14.0%`).
2. **Rare `TARGETS` confidence ceiling:** All `49` `TARGETS` edges sit below `0.95` probability (`44` in `[0.80, 0.90)`, `5` in `[0.90, 0.95)`), with `0/49` in curated databases. Our blinded pack therefore performs a **100% census (`49 / 49`)** of `TARGETS`.
3. **24 curated polarity conflicts reflect both real biological duality and schema traps:**
   - **Genuine dual-role pharmacology:** TNF/IL-17/IL-23 biologics (`adalimumab`, `secukinumab`, `tildrakizumab`, `etanercept`) both have exploratory vitiligo `TREATS` records and documented paradoxical vitiligo induction (`CAUSES`); `hydroquinone` and `phenol` both induce chemical depigmentation (`CAUSES`) and are used for depigmentation therapy in universal vitiligo (`TREATS`); `fingolimod` (`S1PR1` functional antagonist) and `plerixafor` (`CXCR4`) reflect agonist-vs-functional-antagonist ambiguity.
   - **BioRED `Negative_Correlation` → `TREATS` mapping trap:** Inspection of the blinded sheet (`EXT-007`, `EXT-008`) exposes a concrete schema bug: endogenous metabolites *depleted in vitiligo skin* (`chenodeoxycholic acid`, `ubiquinol`) trigger BioRED `Negative_Correlation(Chemical, Disease)` and get mapped to `TREATS`. Downstream human validation will quantify the exact prevalence of this error mode via `DIRECTION_OR_POLARITY_ERROR` / `WRONG_DIRECTION`.

---

## 3. Blinded Dual-Annotator Validation Protocol (`N = 400`)

### 3.1 Stratified Sampling Design (`seed = 2026`)
- **`400` unique extracted edges** (`EXT-001` through `EXT-400`), randomized in order:
  - `TARGETS`: **`49`** (`100%` census)
  - `TREATS`: **`71`**
  - `INHIBITS`: **`70`**
  - `CAUSES`: **`70`**
  - `ACTIVATES`: **`70`**
  - `ASSOCIATED_WITH`: **`70`**
- Balanced across **section tiers** (`182` primary, `218` secondary) and **confidence tiers** (`120` high `>= 0.98`, `113` mid `0.92–0.98`, `167` low `< 0.92`).
- **Precision power:** `n = 70` per major predicate provides a Wilson 95% CI half-width of `±9.0` pp at `80%` precision (`±3.9` pp across `N = 400`).
- **Strict blinding:** `extractor-validation-blind-sheet.csv` withholds `model_score`, `score_bin`, `raw_biored_relation`, `corroborated_curated`, `corroborated_pubtator3`, `curated_polarity_conflict`, and `linguistic_flags`.

### 3.2 Annotation Instructions, Offline Workbench & Rubric

**Fastest workflow (recommended):** Double-click [`annotator-workbench.html`](annotator-workbench.html) directly in any browser (works 100% offline with zero external network calls and zero withheld key metadata). Pick your profile (`Annotator A` or `Annotator B`), annotate with keyboard shortcuts (`1`–`4` label, `q`/`w`/`e`/`r`/`t`/`y` error code, `←`/`→` navigate, `u` next unlabeled, `f` flag, `?` rubric), and click **Export CSV** when finished.

Alternatively, each of **two independent human annotators** can copy [`extractor-validation-blind-sheet.csv`](extractor-validation-blind-sheet.csv) to `annotator_a.csv` and `annotator_b.csv` without discussing labels until both finish all 400 rows. Judge each row strictly from the quoted `snippet` (and, if truncated, the linked `source_id` full text).

| `label` (required, choose 1) | Definition |
|---|---|
| **`CORRECT`** | The snippet explicitly supports the extracted `(subject, predicate, object)` relation in the stated direction (for `TREATS`, active therapeutic intent or benefit in vitiligo, not endogenous metabolite depletion). |
| **`NEGATED_OR_HEDGED`** | The relation is explicitly negated (no effect / no association / failed trial) or purely speculative/hypothetical without empirical or established support. |
| **`DIRECTION_OR_POLARITY_ERROR`** | Both entities interact in the snippet, but the predicate polarity or causal direction is wrong (e.g., drug *causes* vitiligo labeled `TREATS`; metabolite *depleted* in vitiligo labeled `TREATS`; `B -> A` reversed as `A -> B`; `INHIBITS` vs `ACTIVATES` flipped). |
| **`FALSE_POSITIVE_UNRELATED`** | Co-mention without the asserted relation, wrong entity normalization/alias collision, multi-disease cross-sentence confusion, or table/boilerplate noise. |

For every row where `label != CORRECT`, assign one primary `error_code` (`NONE` when `label == CORRECT`):
- `NEGATION` — explicit negation or null/failed outcome
- `SPECULATION` — hedged hypothesis (`may`, `could`, `proposed`) without claim of effect
- `CO_ADMINISTRATION` — effect attributed to a combination partner rather than the subject alone
- `WRONG_DIRECTION` — causal direction reversed, polarity flipped (`TREATS`↔`CAUSES`, `INHIBITS`↔`ACTIVATES`), or endogenous depletion mapped to `TREATS`
- `ENTITY_MISMATCH` — entity name/species/disease normalization error or cross-sentence disease confusion
- `TABLE_OR_NOISE` — unparseable fragment, bibliography, or unrelated co-occurrence

### 3.3 Blinded Preflight Check, Adjudication & Offline Scoring Commands

Before unblinding, either annotator can validate their CSV for completeness (`400/400`) and label/error-code consistency without touching the withheld key:

```bash
python scripts/review/run_extractor_validation_audit.py validate --csv path/to/annotator_a.csv
```

Once both annotators finish independently, score pre-adjudication agreement (`4-way` unweighted/linear-weighted & binary Cohen's $\kappa$), unweighted + post-stratified corpus-weighted precision (with finite-population correction on the `49/49` `TARGETS` census), per-predicate Wilson 95% CIs, corroboration concordance, and emit the exact list of disagreements to adjudicate:

```bash
python scripts/review/run_extractor_validation_audit.py score \
  --annotator-a path/to/annotator_a.csv \
  --annotator-b path/to/annotator_b.csv \
  --out-json docs/relations/extractor-human-validation-result.json \
  --out-md docs/relations/extractor-human-validation-report.md
```

To resolve disagreements jointly in minutes, open the **2. Adjudicate A vs B** tab inside [`annotator-workbench.html`](annotator-workbench.html), load both CSVs locally, step through only the disagreements (`a` / `b` or custom consensus), and export `adjudicated.csv`. Then re-run `score` with `--adjudicated` and `--svg-out` to generate the final publication-ready JSON, Markdown table, and vector figure:

```bash
python scripts/review/run_extractor_validation_audit.py score \
  --annotator-a path/to/annotator_a.csv \
  --annotator-b path/to/annotator_b.csv \
  --adjudicated path/to/adjudicated.csv \
  --out-json docs/relations/extractor-human-validation-result.json \
  --out-md docs/relations/extractor-human-validation-report.md \
  --svg-out docs/figures/methods/fig22_extractor_human_validation.svg
```
