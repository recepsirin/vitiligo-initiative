"""Unit and integrity tests for the relation-extractor structural audit and IAA scorer."""

from __future__ import annotations

import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from vitiligo.relations.validation_audit import (
    VALID_LABELS,
    analyze_snippet_flags,
    cohens_kappa,
    score_dual_annotations,
    wilson_ci,
)

ROOT = Path(__file__).resolve().parent.parent.parent
REL_DIR = ROOT / "docs" / "relations"
AUDIT_JSON = REL_DIR / "extractor-structural-audit.json"
BLIND_CSV = REL_DIR / "extractor-validation-blind-sheet.csv"
KEY_JSON = REL_DIR / "extractor-validation-key.json"
PROTOCOL_MD = REL_DIR / "extractor-validation-protocol.md"
AUDIT_SVG = ROOT / "docs" / "figures" / "methods" / "fig19_extractor_audit.svg"


def test_wilson_ci_and_cohens_kappa_math() -> None:
    """Exact Wilson 95% CI and unweighted/weighted Cohen's kappa match analytical references."""
    lo, hi = wilson_ci(45, 60)
    assert 0.62 < lo < 0.64
    assert 0.84 < hi < 0.85
    assert wilson_ci(0, 0) == (0.0, 0.0)

    # Perfect agreement -> kappa = 1.0
    perfect = cohens_kappa(
        ["CORRECT", "FALSE_POSITIVE_UNRELATED"] * 5, ["CORRECT", "FALSE_POSITIVE_UNRELATED"] * 5
    )
    assert perfect["kappa"] == 1.0
    assert perfect["observed_agreement"] == 1.0

    # Partial agreement on 4-way ordinal scale: linear weighted kappa >= unweighted on adjacent disagreements
    la = ["CORRECT", "CORRECT", "NEGATED_OR_HEDGED", "FALSE_POSITIVE_UNRELATED"] * 3
    lb = ["CORRECT", "NEGATED_OR_HEDGED", "NEGATED_OR_HEDGED", "FALSE_POSITIVE_UNRELATED"] * 3
    unw = cohens_kappa(la, lb, VALID_LABELS, linear_weights=False)
    wgt = cohens_kappa(la, lb, VALID_LABELS, linear_weights=True)
    assert 0.5 < unw["kappa"] < wgt["kappa"] < 1.0


def test_analyze_snippet_flags_detects_grounding_negation_and_hedging() -> None:
    """Deterministic linguistic flags detect entity grounding, negation, hedging, and co-admin."""
    s1 = "Topical ruxolitinib combined with NB-UVB may improve facial vitiligo repigmentation."
    f1 = analyze_snippet_flags(s1, ["ruxolitinib"], ["Vitiligo"])
    assert f1["both_entities_in_snippet"] is True
    assert f1["hedging_cue"] is True
    assert f1["coadmin_cue"] is True
    assert f1["negation_cue"] is False

    s2 = "The treatment did not show any significant association with disease relapse."
    f2 = analyze_snippet_flags(s2, ["drugA"], ["Vitiligo"])
    assert f2["both_entities_in_snippet"] is False
    assert f2["negation_cue"] is True


def test_score_dual_annotations_end_to_end(tmp_path: Path) -> None:
    """Dual-annotator scorer computes IAA, per-predicate Wilson CIs, disagreements, and rejects bad labels."""
    key_path = tmp_path / "key.json"
    key_path.write_text(
        json.dumps(
            {
                "items": {
                    "EXT-001": {
                        "predicate": "TREATS",
                        "score_bin": "[0.99, 1.00]",
                        "section_tier": "primary",
                        "vitiligo_anchored": True,
                    },
                    "EXT-002": {
                        "predicate": "TREATS",
                        "score_bin": "[0.80, 0.90)",
                        "section_tier": "secondary",
                        "vitiligo_anchored": True,
                    },
                    "EXT-003": {
                        "predicate": "INHIBITS",
                        "score_bin": "[0.95, 0.99)",
                        "section_tier": "primary",
                        "vitiligo_anchored": False,
                    },
                    "EXT-004": {
                        "predicate": "CAUSES",
                        "score_bin": "[0.90, 0.95)",
                        "section_tier": "secondary",
                        "vitiligo_anchored": True,
                    },
                }
            }
        ),
        encoding="utf-8",
    )

    def _write_csv(path: Path, rows: list[tuple[str, str, str]]) -> None:
        with path.open("w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["item_id", "label", "error_code", "notes"])
            for iid, lbl, err in rows:
                w.writerow([iid, lbl, err, ""])

    csv_a = tmp_path / "a.csv"
    csv_b = tmp_path / "b.csv"
    csv_adj = tmp_path / "adj.csv"

    _write_csv(
        csv_a,
        [
            ("EXT-001", "CORRECT", "NONE"),
            ("EXT-002", "DIRECTION_OR_POLARITY_ERROR", "WRONG_DIRECTION"),
            ("EXT-003", "CORRECT", "NONE"),
            ("EXT-004", "NEGATED_OR_HEDGED", "SPECULATION"),
        ],
    )
    _write_csv(
        csv_b,
        [
            ("EXT-001", "CORRECT", "NONE"),
            ("EXT-002", "DIRECTION_OR_POLARITY_ERROR", "WRONG_DIRECTION"),
            ("EXT-003", "CORRECT", "NONE"),
            ("EXT-004", "CORRECT", "NONE"),
        ],
    )
    _write_csv(
        csv_adj,
        [
            ("EXT-001", "CORRECT", "NONE"),
            ("EXT-002", "DIRECTION_OR_POLARITY_ERROR", "WRONG_DIRECTION"),
            ("EXT-003", "CORRECT", "NONE"),
            ("EXT-004", "NEGATED_OR_HEDGED", "SPECULATION"),
        ],
    )

    res = score_dual_annotations(csv_a, csv_b, key_path)
    assert res["n_shared_items"] == 4
    assert res["n_disagreements"] == 1
    assert res["gold_evaluation_mode"] == "dual_consensus_subset"
    assert res["overall_precision"]["correct"] == 2
    assert res["overall_precision"]["n"] == 3
    assert res["error_taxonomy_counts"] == {"WRONG_DIRECTION": 1}

    res_adj = score_dual_annotations(csv_a, csv_b, key_path, adjudicated_csv=csv_adj)
    assert res_adj["gold_evaluation_mode"] == "adjudicated_gold"
    assert res_adj["overall_precision"]["n"] == 4
    assert res_adj["overall_precision"]["correct"] == 2
    assert res_adj["by_predicate"]["TREATS"]["precision"] == 0.5

    bad_csv = tmp_path / "bad.csv"
    _write_csv(bad_csv, [("EXT-001", "MAYBE", "NONE")])
    with pytest.raises(ValueError, match="invalid label"):
        score_dual_annotations(bad_csv, csv_b, key_path)


def test_committed_extractor_audit_and_blinded_pack_integrity() -> None:
    """Committed structural audit JSON, 400-row blinded CSV, key JSON, and fig19 SVG are consistent."""
    for p in (AUDIT_JSON, BLIND_CSV, KEY_JSON, PROTOCOL_MD, AUDIT_SVG):
        assert p.exists(), f"Missing committed artifact: {p}"

    audit = json.loads(AUDIT_JSON.read_text(encoding="utf-8"))
    assert (
        audit["audit_scope"] == "automated_structural_and_corroboration_audit_not_human_precision"
    )
    cs = audit["corpus_summary"]
    assert cs["extractor_edges"] > 20_000
    assert cs["extractor_snippets"] > 40_000

    # Calibration curve must be strictly monotonic from [0.80,0.90) to [0.99,1.00]
    cal = audit["confidence_calibration_vs_independent_corroboration"]
    rates = [
        cal[b]["any_independent_rate"]
        for b in ("[0.80, 0.90)", "[0.90, 0.95)", "[0.95, 0.99)", "[0.99, 1.00]")
    ]
    assert rates == sorted(rates) and rates[-1] > rates[0] * 3.0

    # Blinded CSV must have exactly 400 rows, zero withheld metadata columns, and empty labels
    with BLIND_CSV.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        cols = set(reader.fieldnames or [])
        rows = list(reader)
    assert len(rows) == 400
    for forbidden in ("model_score", "corroborated_curated", "raw_biored_relation"):
        assert forbidden not in cols
    assert all(r["label"] == "" for r in rows)
    assert all(r["snippet"].strip() != "" for r in rows)

    key = json.loads(KEY_JSON.read_text(encoding="utf-8"))
    assert key["total_items"] == 400
    assert set(key["items"].keys()) == {r["item_id"] for r in rows}

    # SVG parses strictly as XML and leaks no private paths
    svg_txt = AUDIT_SVG.read_text(encoding="utf-8")
    assert "/Users/" not in svg_txt
    root = ET.fromstring(svg_txt)
    assert root.tag.endswith("svg")
