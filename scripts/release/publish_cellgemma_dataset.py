#!/usr/bin/env python3
"""Build and publish the Vitiligo CellGemma Benchmark dataset to Hugging Face.

Produces clean, Dataset-Viewer-compatible JSONL splits and a comprehensive Dataset Card
from `exports/cellgemma_gate1_benchmark.json` and `exports/cellgemma_immune_benchmark.json`.

Usage:
    python scripts/release/publish_cellgemma_dataset.py              # build local folder only
    python scripts/release/publish_cellgemma_dataset.py --upload     # build and push to HF Hub
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent.parent
GATE1_JSON = ROOT / "exports" / "cellgemma_gate1_benchmark.json"
GATE2_JSON = ROOT / "exports" / "cellgemma_immune_benchmark.json"
CURE_JSON = ROOT / "exports" / "cellgemma_cure_pathway_screen.json"
ROBUST_JSON = ROOT / "exports" / "cellgemma_robustness_validation.json"
OUT_DIR = ROOT / "exports" / "hf_cellgemma_benchmark"
DEFAULT_REPO_ID = "re-cep/vitiligo-cellgemma-benchmark"


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    lines = [json.dumps(row, ensure_ascii=False) for row in rows]
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def _build_dataset_card(g1: dict[str, Any], g2: dict[str, Any]) -> str:
    n_t1a = len(g1["track1a_gse272551"])
    n_t1b = len(g1["track1b_predictions"])
    n_t2a = len(g2["track2a_cytokines"])
    n_t2b = len(g2["track2b_knockdowns"])
    total_runs = n_t1a + n_t1b + n_t2a + n_t2b

    return f"""---
license: apache-2.0
language:
  - en
pretty_name: Vitiligo CellGemma Perturbation Benchmark (Gate 1 & Gate 2)
tags:
  - biology
  - single-cell
  - transcriptomics
  - perturbation-prediction
  - gene-expression
  - cellgemma
  - gemma4
  - vitiligo
  - autoimmune
  - immunology
  - dermatology
  - cytokines
  - crispr
  - drug-repurposing
  - benchmark
  - open-science
  - medical
task_categories:
  - tabular-classification
  - other
size_categories:
  - n<1K
configs:
  - config_name: gate1_gse272551_ground_truth
    data_files:
      - split: test
        path: data/gate1_gse272551.jsonl
  - config_name: gate1_small_molecules
    data_files:
      - split: test
        path: data/gate1_small_molecules.jsonl
  - config_name: gate2_pbmc_cytokines
    data_files:
      - split: test
        path: data/gate2_pbmc_cytokines.jsonl
  - config_name: gate2_jurkat_crispri
    data_files:
      - split: test
        path: data/gate2_jurkat_crispri.jsonl
  - config_name: cure_escape_drivers
    data_files:
      - split: test
        path: data/cure_escape_drivers.jsonl
  - config_name: cure_combinatorial_rescues
    data_files:
      - split: test
        path: data/cure_combinatorial_rescues.jsonl
  - config_name: cure_pv_reprogramming
    data_files:
      - split: test
        path: data/cure_pv_reprogramming.jsonl
  - config_name: robustness_multiseed_arms
    data_files:
      - split: test
        path: data/robustness_multiseed_arms.jsonl
  - config_name: robustness_multiseed_runs
    data_files:
      - split: test
        path: data/robustness_multiseed_runs.jsonl
---

# Vitiligo CellGemma Perturbation Benchmark (Gates 1-4)

Pre-registered, reproducible empirical benchmark of Google DeepMind's [`google/cellgemma-e4b`](https://huggingface.co/google/cellgemma-e4b) across **three primary human vitiligo cohorts** (`GSE272551`, `GSE231794`, `GSE203262`), **three perturbation modalities** (`tahoe` small molecules, `jurkat` T-cell CRISPRi, and `parse` PBMC cytokines), and a **5-seed statistical robustness & combinatorial audit** (40 multi-seed draws across 8 arms, in addition to {total_runs} Gate 1/2 runs, 32 Screen V3 runs, and the official `Panobinostat` A549 sanity check).

Built by **[The Vitiligo Initiative](https://github.com/recepsirin/vitiligo-initiative)** to establish empirically **where CellGemma generalizes cleanly, where assay/lineage mismatch breaks zero-shot transfer, and where single-seed combinatorial prompts suffer sampling variance** in primary autoimmune skin and blood cells.

- **Interactive Space:** [re-cep/vitiligo-curative-discovery](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#combinations-cytokines)
- **Vitiligo Knowledge Graph:** [re-cep/vitiligo-knowledge-graph](https://huggingface.co/datasets/re-cep/vitiligo-knowledge-graph)
- **Evaluated Model:** [google/cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)
- **Reproducible Code:** [`src/vitiligo/cellgemma/`](https://github.com/recepsirin/vitiligo-initiative/tree/master/src/vitiligo/cellgemma)

---

## Summary of Empirical Findings

| Modality & Decoder | Lineage / Assay Alignment | Pre-Registered Verdict | Key Metric | Interpretation |
|---|---|---|---|---|
| **Small molecules** (`tahoe` → primary skin & T cells) | Out-of-distribution (tumor cell lines → primary vitiligo) | **FAIL** (Gate 1) | `GSE272551` Crisaborole $r = +0.051$ ($p = 0.42$); JAKi vs. KG-hub AUROC `0.354-0.562` | Excluded from drug rankings; cancer-line small-molecule transfer fails on primary vitiligo tissue |
| **T-cell CRISPRi** (`jurkat` → primary CD8⁺ T cells) | Partial mismatch (non-cytotoxic CD4⁺ Jurkat → primary CD8⁺) | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479` (vs. expressed T neg `0.688`, $p = 0.166$) | Unexpressed skin controls (`KRT14` 0 counts, `EDNRB` 2 counts, `MITF` 40 counts) triggered cytotoxic regression toward Jurkat baseline; exploratory target rankings withheld |
| **Single PBMC Cytokines** (`parse` → primary human PBMCs) | **Exact in-distribution match** (Parse 10M PBMCs → `GSE231794` PBMCs) | **PASS** (Gate 2A & V3 Axis 3A) | **AUROC `1.000`** ($p = 0.0286$) on `IFN_JAK_MODULE` (`+1.052` vs. `+0.171`) and sealed $\\Delta S_{{\\text{{TRM}}}}$ (`+0.131` vs. `+0.010`); `IL17A`/`TNF` negative-calibrated | Clean biological specificity on single-cytokine stimulation, mapping redundant $\\gamma_c$ (`IL15`/`IL2`/`IL7`/`IL21`) and `TYK2` (`IL12A/B`/`IL27`/`IFNA2`/`IFNB1`) escape axes |
| **3-4 Cytokine Combinatorial Rescue** (`parse`, 5 seeds x 8 arms) | Combinatorially out-of-distribution (`\\n\\n`-joined opposing cytokines) | **H1/H2/H3 FAIL; H4 SPECIFIC** (Audit V4) | `IL22` ($p=0.89$) & `IL4` ($p=0.94$) collapsed to null; `IL1RN` bimodal (`3/5` suppressed vs `2/5` storm, `-8.0%`, $p=0.331$; triple storm `-17.8%`, $p=0.255$); `IL1B`/`IL7` storms tight (`SD=0.030/0.042`) | Enforced downgrade of single-seed rescue claims; demonstrates that multi-seed ensembles ($N \\ge 5$) are mandatory for combinatorial CellGemma prompts at `T=0.7` |

Official pipeline sanity check (`tahoe` Panobinostat `0.5 uM` on `controls_sample.json` A549 cell 0) **PASSED** (`249 up / 256 down`, reproducing 7/8 canonical HDACi markers: `+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`), confirming that Gate 1, Gate 2B, and V4 boundaries reflect domain/sampling properties rather than implementation bugs.

---

## Dataset Splits

| Config | File | Rows | Description |
|---|---|---:|---|
| `gate1_gse272551_ground_truth` | `data/gate1_gse272551.jsonl` | {n_t1a} | `GSE272551` 3D human epidermal + melanocyte (`MEL-300-B`) Crisaborole, `PF-07038124`, and negative-control Haloperidol vs. DESeq2 ground truth and `mean_delta_global` |
| `gate1_small_molecules` | `data/gate1_small_molecules.jsonl` | {n_t1b} | 14 locked drugs (6 JAKi, 4 other vitiligo actives, 4 KG-hub suspects) x 3 vitiligo scRNA-seq baselines (`GSE231794` PV PBMC CD8⁺, `GSE203262` lesional T cells & keratinocytes) |
| `gate2_pbmc_cytokines` | `data/gate2_pbmc_cytokines.jsonl` | {n_t2a} | 8 single and combinatorial cytokines (`IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`, `TNF`, `IL4`, `IL13`, `TGFB1`) x 2 healthy `GSE231794` PBMC baselines under `decoders/parse/` |
| `gate2_jurkat_crispri` | `data/gate2_jurkat_crispri.jsonl` | {n_t2b} | 30 single-gene CRISPRi knockdowns (8 positive vitiligo immune targets, 6 skin-only neg, 4 expression-matched T-cell neg, 12 exploratory) on `GSE231794` PV CD8⁺ T cells under `decoders/jurkat/` |
| `cure_escape_drivers` | `data/cure_escape_drivers.jsonl` | 16 | Screen V3 Axis 3A: 16 single cytokines on healthy human PBMCs triangulated with `GSE311770` skin RNA-seq, `GSE298871` scRNA-seq, GWAS, and KG drugs |
| `cure_combinatorial_rescues` | `data/cure_combinatorial_rescues.jsonl` | 10 | Archived single-seed (`seed=42`) combinatorial `IFNG+IL15+X` rescue screen (superseded by `robustness_multiseed_*`) |
| `cure_pv_reprogramming` | `data/cure_pv_reprogramming.jsonl` | 6 | Direct single-cytokine perturbations on progressive vitiligo patient PBMCs (`GSE231794` `PV1-PV5`, 76,256 cells) |
| `robustness_multiseed_arms` | `data/robustness_multiseed_arms.jsonl` | 8 | Audit V4 arm-level 5-seed summaries (Mean, SD, 95% t-CI, Welch p vs storm, per-gene reproducibility) |
| `robustness_multiseed_runs` | `data/robustness_multiseed_runs.jsonl` | 40 | Audit V4 individual per-seed runs across 8 arms x 5 independent seeds (`42, 101, 202, 303, 404`) |

Full nested audit payloads are also included under `raw/`.

---

## Pre-Registrations & Post-Mortems

- Gate 1: [`docs/cellgemma-gate1-preregistration.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-gate1-preregistration.md) · [`docs/cellgemma-gate1-result.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-gate1-result.md)
- Gate 2: [`docs/cellgemma-immune-preregistration.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-immune-preregistration.md) · [`docs/cellgemma-immune-result.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-immune-result.md)
- Screen V3: [`docs/cellgemma-cure-screen-preregistration.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-cure-screen-preregistration.md) · [`docs/vitiligo-cure-pathway-synthesis.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/vitiligo-cure-pathway-synthesis.md)
- Audit V4 (5-Seed Robustness): [`docs/cellgemma-robustness-preregistration.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-robustness-preregistration.md) · [`docs/cellgemma-robustness-result.md`](https://github.com/recepsirin/vitiligo-initiative/blob/master/docs/cellgemma-robustness-result.md)

---

## Usage

```python
from datasets import load_dataset

# Load the validated in-distribution PBMC cytokine perturbation atlas (Track 2A)
ds = load_dataset("re-cep/vitiligo-cellgemma-benchmark", "gate2_pbmc_cytokines", split="test")
for row in ds:
    if row["baseline_id"] == "gse231794_hc_pbmc_all":
        print(row["cytokine_label"], row["ifn_jak_mean_lfc"], row["delta_trm_score"], row["ifn_hits"])
```

**Research use only.** All CellGemma outputs sit below `perturbation_in_vitro` on the causal ladder and are not clinical advice or experimental validation. Licensed Apache-2.0.
"""


def build_bundle(out_dir: Path = OUT_DIR) -> Path:
    if not GATE1_JSON.is_file() or not GATE2_JSON.is_file():
        raise FileNotFoundError("Run Gate 1 and Gate 2 benchmarks before building dataset bundle.")

    g1 = json.loads(GATE1_JSON.read_text(encoding="utf-8"))
    g2 = json.loads(GATE2_JSON.read_text(encoding="utf-8"))

    data_dir = out_dir / "data"
    raw_dir = out_dir / "raw"
    data_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)

    # 1. Gate 1 Track 1A (GSE272551)
    t1a_rows = [
        {
            "drug_name": e["drug_name"],
            "ground_truth_arm": e["ground_truth_arm"],
            "concentration_um": e["concentration_um"],
            "n_overlap_degs": e["n_overlap_degs"],
            "pearson_cellgemma": e["pearson_cellgemma"],
            "pearson_pvalue": e["pearson_pvalue"],
            "pearson_mean_shift": e["pearson_mean_shift"],
            "spearman_cellgemma": e["spearman_cellgemma"],
            "n_residual_overlap": e["n_residual_overlap"],
            "n_residual_concordant": e["n_residual_concordant"],
            "residual_sign_accuracy": e["residual_sign_accuracy"],
            "residual_sign_pvalue": e["residual_sign_pvalue"],
            "beats_mean_shift": e["beats_mean_shift"],
            "n_up": e["prediction"]["n_up"],
            "n_down": e["prediction"]["n_down"],
            "top_up_genes": [x["gene"] for x in e["prediction"]["top_up"]],
            "top_down_genes": [x["gene"] for x in e["prediction"]["top_down"]],
        }
        for e in g1["track1a_gse272551"]
    ]
    _write_jsonl(data_dir / "gate1_gse272551.jsonl", t1a_rows)

    # 2. Gate 1 Track 1B (Small molecules across 3 vitiligo baselines)
    t1b_rows = [
        {
            "baseline_id": r["baseline_id"],
            "decoder": r["dataset"],
            "drug_name": r["perturbation_name"],
            "control_group": r["control_group"],
            "smiles": r["smiles"],
            "concentration_um": r["concentration_um"],
            "n_up": r["n_up"],
            "n_down": r["n_down"],
            "ifn_jak_mean_lfc": r["ifn_jak_module"]["mean_lfc"],
            "ifn_jak_rank_score": r["ifn_jak_module"]["rank_score"],
            "ifn_hits": r["ifn_jak_module"]["hit_genes"],
            "trm_core_mean_lfc": r["trm_core_module"]["mean_lfc"],
            "trm_hits": r["trm_core_module"]["hit_genes"],
            "delta_trm_score": r["trm_index"]["delta_trm_score"],
            "regen_mean_lfc": r["regen_module"]["mean_lfc"],
            "barrier_reversal_lfc": r["barrier_reversal_lfc"],
            "immune_suppression_lfc": r["immune_suppression_lfc"],
            "top_up_genes": [x["gene"] for x in r["top_up"]],
            "top_down_genes": [x["gene"] for x in r["top_down"]],
        }
        for r in g1["track1b_predictions"]
    ]
    _write_jsonl(data_dir / "gate1_small_molecules.jsonl", t1b_rows)

    # 3. Gate 2 Track 2A (PBMC cytokines under decoders/parse/)
    t2a_rows = [
        {
            "baseline_id": r["baseline_id"],
            "decoder": r["dataset"],
            "cytokine_label": r["cytokine_label"],
            "cytokine_genes": r["cytokine_genes"],
            "control_group": r["control_group"],
            "n_up": r["n_up"],
            "n_down": r["n_down"],
            "ifn_jak_mean_lfc": r["ifn_jak_module"]["mean_lfc"],
            "ifn_jak_up_hits": r["ifn_jak_module"]["n_up_hits"],
            "ifn_hits": r["ifn_jak_module"]["hit_genes"],
            "trm_cytotoxic_mean_lfc": r["trm_cytotoxic_module"]["mean_lfc"],
            "trm_cytotoxic_hits": r["trm_cytotoxic_module"]["hit_genes"],
            "delta_trm_score": r["trm_index"]["delta_trm_score"],
            "pv_vs_hc_pearson": r["pv_vs_hc_concordance"]["pearson_cellgemma"],
            "pv_vs_hc_sign_accuracy": r["pv_vs_hc_concordance"]["residual_sign_accuracy"],
            "top_up_genes": [x["gene"] for x in r["top_up"]],
            "top_down_genes": [x["gene"] for x in r["top_down"]],
        }
        for r in g2["track2a_cytokines"]
    ]
    _write_jsonl(data_dir / "gate2_pbmc_cytokines.jsonl", t2a_rows)

    # 4. Gate 2 Track 2B (T-cell CRISPRi under decoders/jurkat/)
    t2b_rows = [
        {
            "baseline_id": r["baseline_id"],
            "decoder": r["dataset"],
            "target_gene": r["target_gene"],
            "control_group": r["control_group"],
            "baseline_pv_cd8_counts": r["baseline_pv_cd8_counts"],
            "n_up": r["n_up"],
            "n_down": r["n_down"],
            "trm_cytotoxic_mean_lfc": r["trm_cytotoxic_module"]["mean_lfc"],
            "trm_cytotoxic_hits": r["trm_cytotoxic_module"]["hit_genes"],
            "delta_trm_score": r["trm_index"]["delta_trm_score"],
            "ifn_jak_mean_lfc": r["ifn_jak_module"]["mean_lfc"],
            "ifn_hits": r["ifn_jak_module"]["hit_genes"],
            "top_up_genes": [x["gene"] for x in r["top_up"]],
            "top_down_genes": [x["gene"] for x in r["top_down"]],
        }
        for r in g2["track2b_knockdowns"]
    ]
    _write_jsonl(data_dir / "gate2_jurkat_crispri.jsonl", t2b_rows)

    shutil.copyfile(GATE1_JSON, raw_dir / "cellgemma_gate1_benchmark.json")
    shutil.copyfile(GATE2_JSON, raw_dir / "cellgemma_immune_benchmark.json")
    if CURE_JSON.is_file():
        cure = json.loads(CURE_JSON.read_text(encoding="utf-8"))
        _write_jsonl(
            data_dir / "cure_escape_drivers.jsonl",
            [
                {
                    "escape_rank": r["escape_rank"],
                    "cytokine": r["cytokine"],
                    "family": r["family"],
                    "escape_tier": r["escape_tier"],
                    "ifn_jak_lfc": r["ifn_jak_lfc"],
                    "ifn_up_hits": r["ifn_up_hits"],
                    "delta_trm_score": r["delta_trm_score"],
                    "max_skin_log2fc": r["triangulation"]["max_skin_log2fc"],
                    "gwas_genes": [g["gene"] for g in r["triangulation"]["gwas_hits"]],
                    "kg_drugs": [d["drug"] for d in r["triangulation"]["kg_drugs"]],
                    "ifn_hits": r["ifn_hits"],
                }
                for r in cure["axis3a_escape_drivers"]
            ],
        )
        _write_jsonl(
            data_dir / "cure_combinatorial_rescues.jsonl",
            [
                {
                    "rescue_rank": r["rescue_rank"],
                    "combo_label": r["combo_label"],
                    "counter_cytokine": r["counter_cytokine"],
                    "family": r["family"],
                    "rescue_tier": r["rescue_tier"],
                    "meets_rescue_bar": r["meets_rescue_bar"],
                    "combo_ifn_jak_lfc": r["combo_ifn_jak_lfc"],
                    "rescue_delta_ifn_lfc": r["rescue_delta_ifn_lfc"],
                    "rescue_pct_ifn_reduction": r["rescue_pct_ifn_reduction"],
                    "combo_delta_trm_score": r["combo_delta_trm_score"],
                    "rescue_delta_trm": r["rescue_delta_trm"],
                    "max_skin_log2fc": r["triangulation"]["max_skin_log2fc"],
                    "gwas_genes": [g["gene"] for g in r["triangulation"]["gwas_hits"]],
                }
                for r in cure["axis3b_combinatorial_rescues"]
            ],
        )
        _write_jsonl(
            data_dir / "cure_pv_reprogramming.jsonl",
            cure["axis3b_pv_reprogramming"],
        )
        shutil.copyfile(CURE_JSON, raw_dir / "cellgemma_cure_pathway_screen.json")
    if ROBUST_JSON.is_file():
        rob = json.loads(ROBUST_JSON.read_text(encoding="utf-8"))
        contrasts = rob.get("contrasts_vs_storm", {})
        _write_jsonl(
            data_dir / "robustness_multiseed_arms.jsonl",
            [
                {
                    "arm": a["arm"],
                    "cytokines": a["cytokines"],
                    "role": a["role"],
                    "n_seeds": a["n_seeds"],
                    "ifn_jak_mean": a["ifn_jak_lfc"]["mean"],
                    "ifn_jak_sd": a["ifn_jak_lfc"]["sd"],
                    "ifn_jak_ci95_low": a["ifn_jak_lfc"]["ci95_low"],
                    "ifn_jak_ci95_high": a["ifn_jak_lfc"]["ci95_high"],
                    "delta_trm_mean": a["delta_trm_score"]["mean"],
                    "delta_trm_sd": a["delta_trm_score"]["sd"],
                    "delta_ifn_vs_storm": (
                        contrasts[a["arm"]]["ifn_jak_lfc"]["delta_mean"]
                        if a["arm"] in contrasts
                        else 0.0
                    ),
                    "welch_p_ifn_vs_storm": (
                        contrasts[a["arm"]]["ifn_jak_lfc"]["welch_p"]
                        if a["arm"] in contrasts
                        else 1.0
                    ),
                    "cxcl9_up_seeds": a["gene_reproducibility"]["CXCL9"]["up_seeds"],
                    "ido1_up_seeds": a["gene_reproducibility"]["IDO1"]["up_seeds"],
                    "cytotoxic_induction_seeds": a["cytotoxic_induction_seeds"],
                }
                for a in rob["arms"]
            ],
        )
        _write_jsonl(
            data_dir / "robustness_multiseed_runs.jsonl",
            [
                {
                    "arm": a["arm"],
                    "role": a["role"],
                    "seed": r["seed"],
                    "cache_key": r["cache_key"],
                    "ifn_jak_lfc": r["ifn_jak_lfc"],
                    "ifn_up_hits": r["ifn_up_hits"],
                    "delta_trm_score": r["delta_trm_score"],
                    "trm_cytotoxic_lfc": r["trm_cytotoxic_lfc"],
                    "induces_cytotoxins": r["induces_cytotoxins"],
                    "ifn_hits": r["ifn_hits"],
                    "top_up": r["top_up"],
                    "top_down": r["top_down"],
                }
                for a in rob["arms"]
                for r in a["per_seed"]
            ],
        )
        shutil.copyfile(ROBUST_JSON, raw_dir / "cellgemma_robustness_validation.json")
    (out_dir / "README.md").write_text(_build_dataset_card(g1, g2), encoding="utf-8")
    print(f"Built CellGemma benchmark dataset bundle in {out_dir}")
    return out_dir


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-id", default=DEFAULT_REPO_ID, help="Target HF Dataset repo ID.")
    parser.add_argument("--upload", action="store_true", help="Create repo (if needed) and upload.")
    parser.add_argument(
        "--message",
        default="feat(dataset): publish Vitiligo CellGemma Gate 1 & Gate 2 perturbation benchmark",
        help="HF commit message.",
    )
    args = parser.parse_args()

    out_dir = build_bundle()
    if not args.upload:
        return

    from huggingface_hub import HfApi

    api = HfApi()
    user = api.whoami()
    print(f"Authenticated as: {user.get('name')}")
    api.create_repo(repo_id=args.repo_id, repo_type="dataset", exist_ok=True)
    info = api.upload_folder(
        folder_path=str(out_dir),
        repo_id=args.repo_id,
        repo_type="dataset",
        commit_message=args.message,
    )
    print("Dataset published:", info)


if __name__ == "__main__":
    main()
