# Vitiligo-Bench v1.0: Open Pre-Registered Virtual-Cell Perturbation Benchmark & Noise-Ceiling Leaderboard

**License:** Apache-2.0 · **Causal-Ladder Tier:** strictly below `perturbation_in_vitro` (research evaluation only) · **Companion Preprint:** [`docs/cellgemma-preprint-draft.md`](../cellgemma-preprint-draft.md) · **HF Benchmark Dataset:** [vitiligo-initiative/vitiligo-cellgemma-benchmark](https://huggingface.co/datasets/vitiligo-initiative/vitiligo-cellgemma-benchmark) · **Zenodo Archive (`v1.7.0`):** [10.5281/zenodo.25637393](https://doi.org/10.5281/zenodo.25637393)

`Vitiligo-Bench v1.0` converts our pre-registered 8-decoder `google/cellgemma-e4b` audit into a **model-agnostic, offline-reproducible submission harness** so any external virtual-cell perturbation model (`scGPT`, `Geneformer`, `STATE`, `GEARS`, `PerturbNet`, `CellGemma` fine-tunes, linear baselines) can be scored deterministically against:
1. **Model-free biological split-half noise ceilings** (`GSE272551` cross-plate $r_{\text{SB}} = 0.9588$ for Crisaborole and $0.9246$ for `PF-07038124`),
2. **Off-target small-molecule & unexpressed-gene negative controls** (`haloperidol` on 3D skin; `KRT14`, `MITF`, `TYR`, `EDNRB`, `PDE4B`, `PLA2G12A` on PV `CD8+` T cells), and
3. **Hardened small-sample statistics** (exhaustive exact permutation nulls with explicit discrete floors, bias-corrected Hedges' *g*, 10,000-resample stratified bootstrap CIs, and exact Fisher-*z* CIs).

![Vitiligo-Bench v1.0 Reference Leaderboard](fig_vitiligo_bench_leaderboard.svg)

---

## Quickstart: Evaluate Any Model Offline in 1 Command

No raw GEO download or GPU is required to score a submission — the locked `GSE272551` DESeq2 ground-truth table ([`gse272551-deg-ground-truth.json`](gse272551-deg-ground-truth.json)) and example schema ([`example-null-submission.json`](example-null-submission.json)) are committed directly in this folder:

```bash
python scripts/cellgemma/evaluate_submission.py \
  --submission docs/benchmark/example-null-submission.json \
  --out /tmp/vitiligo_bench_scorecard.json
```

Each scorecard automatically stamps `submission_sha256`, `ground_truth_sha256`, exact permutation floors, `% of r_SB biological ceiling`, and pre-registered `PASS`/`FAIL` verdicts.

---

## Reference Leaderboard (v1.0)

### Task 1 — Primary 3D Human Skin Small-Molecule Ground Truth (`GSE272551`, PDE4i 72 h)
*Locked PASS gate: coverage ≥ 50%, mean active Pearson $r \ge 0.25$, mean `% of r_SB ceiling ≥ 25%`, both active Fisher-$z$ 95% CIs > 0, and active-minus-haloperidol specificity margin ≥ 0.10.*

| Entry | Crisaborole $r$ | `PF-07038124` $r$ | Mean Active $r$ | Mean `%` of $r_{\text{SB}}$ Ceiling | Haloperidol Neg $r$ | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **Empirical Biological Ceiling (Split-Half $r_{\text{SB}}$)** | **`+0.9588`** | **`+0.9246`** | **`+0.9417`** | **`100.0%`** | — | **CEILING** |
| `google/cellgemma-e4b (emeraldbay)` | `+0.0810` | `-0.0114` | `+0.0348` | `+3.6%` | `+0.0345` | **FAIL** |
| `google/cellgemma-e4b (l1000)` | `+0.0269` | `+0.0340` | `+0.0305` | `+3.2%` | `+0.0369` | **FAIL** |
| `google/cellgemma-e4b (sciplex*)` | `+0.0852` | `-0.0453` | `+0.0199` | `+2.0%` | `+0.0950` | **FAIL\*** |
| `google/cellgemma-e4b (tahoe, 2048 tok)` | `+0.0574` | `-0.0226` | `+0.0174` | `+1.8%` | `+0.0790` | **FAIL** |
| `google/cellgemma-e4b (tahoe, 512 tok)` | `+0.0509` | `-0.0960` | `-0.0226` | `-2.5%` | `+0.0928` | **FAIL** |
| Static Prior Baseline (`tahoe mean_delta_global`) | `+0.0261` | `-0.1602` | `-0.0670` | `-7.3%` | `+0.0261` | **BASELINE** |

*\*`sciplex` is flagged as unadjusted for a known 1-index gene shift; primary Track 3A runs used `max_new_tokens = 512`, and the `4×` budget sensitivity check on `tahoe` (`2,048` tokens, [`cellgemma-truncation-sensitivity.json`](../cellgemma-truncation-sensitivity.json)) remained `FAIL` with off-target haloperidol still outperforming both active PDE4 inhibitors.*

### Task 2 — Human PBMC Cytokine Calibration (`GSE231794`, `IFN_JAK_MODULE` 16-gene LFC)
*Locked PASS gate: `4v3` `AUROC ≥ 0.85`, Hedges' $g \ge 1.50$, exact exhaustive permutation $p < 0.05$ (floor `1/35`; optional expanded `10v6` floor `1/8,008`).*

| Entry | `4v3` AUROC | Hedges' $g$ | Min–Max Gap | Exact Perm $p$ (`4v3`) | Expanded `10v6` $p$ | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **`google/cellgemma-e4b (dong)`** | **`1.000`** | **`+7.00`** | `+0.346` | `0.0286` (`1/35`) | — | **PASS** |
| **`google/cellgemma-e4b (parse)`** | **`1.000`** | **`+5.49`** | `+0.613` | `0.0286` (`1/35`) | **`1.25 × 10⁻⁴`** (`1/8,008`) | **PASS** |
| Zero-Shift Null Baseline | `0.500` | `0.00` | `0.000` | `1.0000` | `1.0000` | **BASELINE** |

### Task 3 — PV `CD8+` T-Cell CRISPRi Specificity Trap (`GSE231794`, `TRM_CYTOTOXIC_MODULE`)
*Locked PASS gate: `AUROC ≥ 0.75` and exact perm $p < 0.05$ against **unexpressed skin-only controls** (`KRT14`, `MITF`, `TYR`, `EDNRB`, `PDE4B`, `PLA2G12A`) AND `AUROC ≥ 0.75` vs. all 10 negatives.*

| Entry | AUROC vs. Skin-Only Negs (`8v6`) | Hedges' $g$ | Exact Perm $p$ | AUROC vs. All Negs (`8v10`) | Verdict |
|---|---:|---:|---:|---:|---|
| Zero-Shift Null Baseline | `0.500` | `0.00` | `1.0000` | `0.500` | **BASELINE** |
| `google/cellgemma-e4b (jurkat)` | `0.479` | `0.00` | `0.5751` | `0.563` | **FAIL** |

### Task 4 — 8-Donor `CD8+` `IL15` Ceiling Blunting (`GSE231794`, `PV1–PV5` vs. `HC1–HC3`)
*Locked PASS gate: `PV < HC` ($\Delta S_{\text{TRM}} < 0$) and exact exhaustive permutation $p < 0.05$ (floor `1/56 = 0.0179`).*

| Entry | $\Delta$ Mean (`PV − HC`) | Hedges' $g$ | Exact Perm $p$ (`5v3`) | Verdict |
|---|---:|---:|---:|---|
| **`google/cellgemma-e4b (parse)`** | **`-0.174`** | **`-4.26`** | **`0.0179`** (`1/56`) | **PASS** |
| `google/cellgemma-e4b (dong)` | `-0.031` | `-0.36` | `0.3571` (`20/56`) | **FAIL** *(same sign, non-sig)* |

---

## Submitting a New Model

1. Format your predictions following [`example-null-submission.json`](example-null-submission.json) (gene-level `log2FC` dicts are preferred so `IFN_JAK_MODULE` and `TRM_CYTOTOXIC_MODULE` are scored automatically; any subset of Tasks 1–4 may be submitted).
2. Run `python scripts/cellgemma/evaluate_submission.py --submission your_model.json --out your_scorecard.json`.
3. Open a GitHub Pull Request or Issue on [`recepsirin/vitiligo-initiative`](https://github.com/recepsirin/vitiligo-initiative) attaching your `your_scorecard.json`, `submission_sha256`, model weights/code reference, and disclosure of whether `GSE272551` or `GSE231794` appeared in training.
