"""Unit tests for the deterministic validation, seal, mechanism, and safety ledger."""

from __future__ import annotations

from pathlib import Path

from vitiligo.reports.validation_ledger import build_validation_ledger, verify_preregistration_seals


def test_verify_preregistration_seals_all_17_pass() -> None:
    seals = verify_preregistration_seals()
    assert len(seals) == 17
    assert all(s["verified"] is True for s in seals), [s for s in seals if not s["verified"]]


def test_build_validation_ledger_populates_all_sections() -> None:
    ledger = build_validation_ledger()
    assert ledger["seals"]["total"] == 17
    assert ledger["seals"]["verified"] == 17
    assert ledger["seals"]["all_verified"] is True
    assert ledger["mechanisms"]["total"] == 6
    assert len(ledger["biomarker_and_perturbation_audits"]) == 6
    assert ledger["outcome1_activity_audit"] is not None
    assert (
        ledger["outcome1_activity_audit"]["all_registries"]["activity_trials_interventional"] == 83
    )
    assert ledger["outcome4_safety_audit"] is not None
    assert ledger["outcome4_safety_audit"]["n_trials_with_posted_ae"] == 30
    assert ledger["retrieval_benchmark"] is not None


def test_build_validation_ledger_degrades_gracefully_on_empty_root(tmp_path: Path) -> None:
    ledger = build_validation_ledger(root=tmp_path)
    assert ledger["seals"]["total"] == 17
    assert ledger["seals"]["verified"] == 0
    assert ledger["seals"]["all_verified"] is False
    assert ledger["mechanisms"]["total"] == 0
    assert ledger["biomarker_and_perturbation_audits"] == []
    assert ledger["outcome1_activity_audit"] is None
    assert ledger["outcome4_safety_audit"] is None
