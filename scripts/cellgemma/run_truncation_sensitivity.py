#!/usr/bin/env python3
"""Run an uncapped max_new_tokens=2048 sensitivity ablation on GSE272551 (`tahoe`).

Tests whether the Track 3A / Gate 1A `max_new_tokens=512` generation cap explains
`google/cellgemma-e4b` (`tahoe` decoder) failing zero-shot small-molecule transfer
on primary 3D pigmented human skin (`GSE272551`, `MEL-300-B`).

Evaluates the exact three locked Track 3A compounds (`crisaborole`, `PF-07038124`,
and off-target negative control `haloperidol` at `5.0 uM`, `seed=42`, `temperature=0.7`)
paired against the cached `max_new_tokens=512` runs without mutating any sealed
pre-registration artifact or cached 512-token prediction.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from vitiligo.cellgemma.baselines import (
    load_all_vitiligo_baselines,
    load_gse272551_ground_truth,
)
from vitiligo.cellgemma.benchmark import (
    GSE272551Eval,
    evaluate_gse272551_prediction,
    load_smiles_lookup,
)
from vitiligo.cellgemma.decoder import classify_sign_collapse, reconstruct_expression
from vitiligo.cellgemma.engine import CellGemmaRunner, PerturbationResult
from vitiligo.cellgemma.hardened_stats import fisher_z_ci
from vitiligo.cellgemma.multidecoder import TRACK3A_SPECS, evaluate_small_molecule_decoder

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_OUT_JSON = ROOT / "docs" / "cellgemma-truncation-sensitivity.json"
DEFAULT_CEILING_JSON = ROOT / "docs" / "cellgemma-noise-ceiling-audit.json"


def _load_deg_ceilings(ceiling_json: Path) -> dict[str, tuple[float, float]]:
    """Load cross-plate GSE272551 DEG split-half noise ceilings `(r_tot, r_sb)` per arm."""
    raw = json.loads(ceiling_json.read_text(encoding="utf-8"))
    arms = raw["cohorts"]["GSE272551"]["arms"]
    return {
        "crisaborole": (
            float(arms["crisaborole"]["cross_plate_degs"]["median_pearson_r"]),
            float(arms["crisaborole"]["cross_plate_degs"]["spearman_brown_ceiling"]),
        ),
        "PF-07038124": (
            float(arms["PF-07038124"]["cross_plate_degs"]["median_pearson_r"]),
            float(arms["PF-07038124"]["cross_plate_degs"]["spearman_brown_ceiling"]),
        ),
    }


def _evaluate_budget(
    *,
    runner: CellGemmaRunner,
    dataset: str,
    max_new_tokens: int,
    seed: int,
    temperature: float,
    batch_size: int,
    force_rerun: bool,
    deg_ceilings: dict[str, tuple[float, float]],
) -> dict[str, Any]:
    """Run (or load from cache) all 3 locked Track 3A drugs at one token budget."""
    baselines = load_all_vitiligo_baselines()
    mel_base = baselines["gse272551_mel300b_dmso"]
    smiles_lookup = load_smiles_lookup()
    gt_272551 = load_gse272551_ground_truth()

    results: list[PerturbationResult] = runner.predict_drugs_batch(
        baseline=mel_base,
        drugs=[(drug, smiles_lookup[drug.lower()]) for drug, _arm in TRACK3A_SPECS],
        concentration_um=5.0,
        dataset=dataset,
        seed=seed,
        temperature=temperature,
        max_new_tokens=max_new_tokens,
        batch_size=batch_size,
        force_rerun=force_rerun,
    )

    eval_objs: list[GSE272551Eval] = []
    rows: list[dict[str, Any]] = []
    for (drug_name, arm_key), res in zip(TRACK3A_SPECS, results, strict=True):
        ev = evaluate_gse272551_prediction(
            drug_name=drug_name,
            ground_truth_arm=arm_key,
            concentration_um=5.0,
            genes=res.genes,
            predicted_lfc=res.predicted_lfc,
            mean_shift_lfc=res.baseline_expr - res.ctrl_expr,
            up_genes=res.up_genes,
            down_genes=res.down_genes,
            ground_truth=gt_272551[arm_key],
        )
        eval_objs.append(ev)
        r_tot, r_sb = deg_ceilings[arm_key]
        ci_lo, ci_hi = fisher_z_ci(ev.pearson_cellgemma, ev.n_overlap_degs)
        sc = classify_sign_collapse(res.raw_text)
        non_fallback_pct = (
            round(100.0 * ev.n_residual_overlap / ev.n_overlap_degs, 2)
            if ev.n_overlap_degs > 0
            else 0.0
        )
        rows.append(
            {
                "decoder": dataset,
                "cache_key": res.cache_key,
                "max_new_tokens": max_new_tokens,
                "input_tokens": res.input_tokens,
                "output_tokens": res.output_tokens,
                "is_truncated": res.is_truncated,
                "elapsed_s": round(res.elapsed_s, 2),
                "device": res.device,
                "dtype": res.dtype,
                "n_up": len(res.up_genes),
                "n_down": len(res.down_genes),
                "n_total_emitted": len(res.up_genes) + len(res.down_genes),
                "sign_collapse_kind": sc["sign_collapse_kind"],
                "has_sign_collapse": sc["has_sign_collapse"],
                **asdict(ev),
                "pearson_ci95": [ci_lo, ci_hi],
                "non_fallback_deg_pct": non_fallback_pct,
                "biological_deg_ceiling_rtot": round(r_tot, 4),
                "biological_deg_ceiling_rsb": round(r_sb, 4),
                "pct_of_sb_ceiling": round(100.0 * ev.pearson_cellgemma / r_sb, 2),
            }
        )

    decision = evaluate_small_molecule_decoder(eval_objs)
    return {
        "max_new_tokens": max_new_tokens,
        "decision": decision,
        "n_truncated": sum(1 for r in rows if r["is_truncated"]),
        "n_runs": len(rows),
        "arms": rows,
        "_results": results,
    }


def build_truncation_sensitivity_payload(
    *,
    dataset: str = "tahoe",
    baseline_tokens: int = 512,
    expanded_tokens: int = 2048,
    seed: int = 42,
    temperature: float = 0.7,
    batch_size: int = 1,
    force_rerun: bool = False,
    ceiling_json: Path = DEFAULT_CEILING_JSON,
) -> dict[str, Any]:
    """Run paired baseline vs. expanded-token sensitivity comparison and build JSON payload."""
    deg_ceilings = _load_deg_ceilings(ceiling_json)
    runner = CellGemmaRunner()

    base_block = _evaluate_budget(
        runner=runner,
        dataset=dataset,
        max_new_tokens=baseline_tokens,
        seed=seed,
        temperature=temperature,
        batch_size=1,
        force_rerun=False,
        deg_ceilings=deg_ceilings,
    )
    exp_block = _evaluate_budget(
        runner=runner,
        dataset=dataset,
        max_new_tokens=expanded_tokens,
        seed=seed,
        temperature=temperature,
        batch_size=batch_size,
        force_rerun=force_rerun,
        deg_ceilings=deg_ceilings,
    )

    base_results: list[PerturbationResult] = base_block.pop("_results")
    exp_results: list[PerturbationResult] = exp_block.pop("_results")
    decoder, _mean_deltas, _genes = runner.get_decoder(dataset)
    gt_272551 = load_gse272551_ground_truth()

    paired_deltas: list[dict[str, Any]] = []
    for b_row, e_row, b_res, e_res in zip(
        base_block["arms"], exp_block["arms"], base_results, exp_results, strict=True
    ):
        arm_key = str(e_row["ground_truth_arm"])
        b_words = b_res.raw_text.split()
        e_words = e_res.raw_text.split()
        prefix_match = 0
        for bw, ew in zip(b_words, e_words, strict=False):
            if bw == ew:
                prefix_match += 1
            else:
                break

        # Exact same-trajectory 512-token prefix slice of the 2,048-token draw (controls for batch_size=3 vs 1 RNG shift)
        prefix_text = " ".join(e_words[: len(b_words)])
        up_p, dn_p, _rv_p, _pe_p, lfc_p = reconstruct_expression(
            raw_text=prefix_text,
            genes=e_res.genes,
            ctrl_expr=e_res.ctrl_expr,
            baseline=e_res.baseline_expr,
            decoder=decoder,
            is_truncated=True,
        )
        ev_prefix = evaluate_gse272551_prediction(
            drug_name=str(e_row["drug_name"]),
            ground_truth_arm=arm_key,
            concentration_um=5.0,
            genes=e_res.genes,
            predicted_lfc=lfc_p,
            mean_shift_lfc=e_res.baseline_expr - e_res.ctrl_expr,
            up_genes=up_p,
            down_genes=dn_p,
            ground_truth=gt_272551[arm_key],
        )

        # Full 2,048-token output decoded without the 550 truncation floor (`is_truncated=False`)
        up_u, dn_u, _rv_u, _pe_u, lfc_u = reconstruct_expression(
            raw_text=e_res.raw_text,
            genes=e_res.genes,
            ctrl_expr=e_res.ctrl_expr,
            baseline=e_res.baseline_expr,
            decoder=decoder,
            is_truncated=False,
        )
        ev_untrunc = evaluate_gse272551_prediction(
            drug_name=str(e_row["drug_name"]),
            ground_truth_arm=arm_key,
            concentration_um=5.0,
            genes=e_res.genes,
            predicted_lfc=lfc_u,
            mean_shift_lfc=e_res.baseline_expr - e_res.ctrl_expr,
            up_genes=up_u,
            down_genes=dn_u,
            ground_truth=gt_272551[arm_key],
        )

        paired_deltas.append(
            {
                "drug_name": e_row["drug_name"],
                "ground_truth_arm": arm_key,
                "r_512": b_row["pearson_cellgemma"],
                "r_2048": e_row["pearson_cellgemma"],
                "delta_r": round(e_row["pearson_cellgemma"] - b_row["pearson_cellgemma"], 4),
                "prefix_match_words_vs_batched_512": prefix_match,
                "same_trajectory_512_prefix_r": ev_prefix.pearson_cellgemma,
                "same_trajectory_512_prefix_emitted_degs": ev_prefix.n_residual_overlap,
                "same_trajectory_delta_r": round(
                    e_row["pearson_cellgemma"] - ev_prefix.pearson_cellgemma, 4
                ),
                "untruncated_stage2_r": ev_untrunc.pearson_cellgemma,
                "untruncated_stage2_pvalue": ev_untrunc.pearson_pvalue,
                "pct_ceiling_512": b_row["pct_of_sb_ceiling"],
                "pct_ceiling_2048": e_row["pct_of_sb_ceiling"],
                "delta_pct_ceiling": round(
                    e_row["pct_of_sb_ceiling"] - b_row["pct_of_sb_ceiling"], 2
                ),
                "emitted_degs_512": b_row["n_residual_overlap"],
                "emitted_degs_2048": e_row["n_residual_overlap"],
                "concordant_degs_512": b_row["n_residual_concordant"],
                "concordant_degs_2048": e_row["n_residual_concordant"],
                "output_tokens_512": b_row["output_tokens"],
                "output_tokens_2048": e_row["output_tokens"],
                "is_truncated_512": b_row["is_truncated"],
                "is_truncated_2048": e_row["is_truncated"],
                "total_emitted_genes_512": b_row["n_total_emitted"],
                "total_emitted_genes_2048": e_row["n_total_emitted"],
            }
        )

    return {
        "schema_version": "1.0",
        "experiment_id": "SENSITIVITY-CELLGEMMA-TAHOE-2048TOK-2027",
        "generated_at": datetime.now(UTC).isoformat(),
        "model_id": runner.model_id,
        "dataset": dataset,
        "baseline_id": "gse272551_mel300b_dmso",
        "concentration_um": 5.0,
        "seed": seed,
        "temperature": temperature,
        "baseline_512_batch_size_note": "cached Track 3A 512-token runs used left-padded batch_size=3",
        "expanded_2048_batch_size": batch_size,
        "causal_ladder_tier": "strictly_below_perturbation_in_vitro",
        "purpose": (
            "Post-audit reviewer sensitivity check testing whether relaxing Stage-1 "
            "max_new_tokens from 512 to 2048 rescues zero-shot small-molecule transfer "
            "on primary pigmented human 3D skin (GSE272551), including exact same-trajectory "
            "512-token prefix slices and raw non-truncated Stage-2 rank scaling."
        ),
        "baseline_512": base_block,
        "expanded_2048": exp_block,
        "paired_comparison": paired_deltas,
        "verdict_changed": base_block["decision"]["verdict"] != exp_block["decision"]["verdict"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", default="tahoe")
    parser.add_argument("--expanded-tokens", type=int, default=2048)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--temperature", type=float, default=0.7)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--force-rerun", action="store_true")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT_JSON)
    args = parser.parse_args()

    payload = build_truncation_sensitivity_payload(
        dataset=args.dataset,
        expanded_tokens=args.expanded_tokens,
        seed=args.seed,
        temperature=args.temperature,
        batch_size=args.batch_size,
        force_rerun=args.force_rerun,
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {args.out} ({args.out.stat().st_size:,} bytes)")
    print(
        f"Verdict: 512={payload['baseline_512']['decision']['verdict']} -> "
        f"{args.expanded_tokens}={payload['expanded_2048']['decision']['verdict']} "
        f"(changed={payload['verdict_changed']})"
    )
    for row in payload["paired_comparison"]:
        print(
            f"  {row['drug_name']:12s} | tok: {row['output_tokens_512']}->{row['output_tokens_2048']} "
            f"(trunc: {row['is_truncated_512']}->{row['is_truncated_2048']}) | "
            f"genes: {row['total_emitted_genes_512']}->{row['total_emitted_genes_2048']} | "
            f"DEGs: {row['emitted_degs_512']}->{row['emitted_degs_2048']} "
            f"(ok {row['concordant_degs_512']}->{row['concordant_degs_2048']}) | "
            f"r: {row['r_512']:+.4f}->{row['r_2048']:+.4f} (delta={row['delta_r']:+.4f}) | "
            f"%ceil: {row['pct_ceiling_512']:+.2f}%->{row['pct_ceiling_2048']:+.2f}%"
        )


if __name__ == "__main__":
    main()
