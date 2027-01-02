"""Unit tests for the committed max_new_tokens=2048 CellGemma truncation sensitivity check."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
COMMITTED_JSON = ROOT / "docs" / "cellgemma-truncation-sensitivity.json"


def test_committed_truncation_sensitivity_json_integrity() -> None:
    """Committed 512 vs. 2048 token ablation JSON is finite, paired, and consistent."""
    assert COMMITTED_JSON.is_file()
    payload = json.loads(COMMITTED_JSON.read_text(encoding="utf-8"))
    # Ensure strict finite JSON serialization
    json.dumps(payload, allow_nan=False)

    assert payload["dataset"] == "tahoe"
    assert payload["baseline_id"] == "gse272551_mel300b_dmso"
    assert payload["causal_ladder_tier"] == "strictly_below_perturbation_in_vitro"

    base = payload["baseline_512"]
    exp = payload["expanded_2048"]
    assert base["max_new_tokens"] == 512
    assert exp["max_new_tokens"] == 2048
    assert base["decision"]["verdict"] == "FAIL"
    assert exp["decision"]["verdict"] == "FAIL"
    assert payload["verdict_changed"] is False

    paired = payload["paired_comparison"]
    assert [row["drug_name"] for row in paired] == ["crisaborole", "PF-07038124", "haloperidol"]
    for row in paired:
        assert row["output_tokens_512"] == 512
        assert row["output_tokens_2048"] == 2048
        assert row["total_emitted_genes_2048"] > row["total_emitted_genes_512"] * 3
        assert row["emitted_degs_2048"] > row["emitted_degs_512"]
        assert abs(row["r_2048"]) < 0.10
        assert abs(row["same_trajectory_512_prefix_r"]) < 0.10
        assert abs(row["untruncated_stage2_r"]) < 0.10
        assert row["untruncated_stage2_pvalue"] > 0.20

    # Off-target haloperidol still outperforms both active PDE4 inhibitors at 2048 tokens
    by_drug = {row["drug_name"]: row for row in paired}
    assert by_drug["haloperidol"]["r_2048"] > by_drug["crisaborole"]["r_2048"]
    assert by_drug["haloperidol"]["r_2048"] > by_drug["PF-07038124"]["r_2048"]

    # PF-07038124 exhibits late-stage midway_plus_tail sign collapse at 2048 tokens
    exp_by_drug = {row["drug_name"]: row for row in exp["arms"]}
    assert exp_by_drug["PF-07038124"]["sign_collapse_kind"] == "midway_plus_tail"
    assert exp_by_drug["PF-07038124"]["has_sign_collapse"] is True
