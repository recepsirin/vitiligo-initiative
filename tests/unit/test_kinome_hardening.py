"""Unit tests for the peer-review hardening audit (full-proteome selectivity & residue homology)."""

from __future__ import annotations

import json
from pathlib import Path

from vitiligo.kinome.hardening_audit import align_protein_pair, evaluate_full_proteome_selectivity


def test_align_protein_pair_handles_indel_offset() -> None:
    """Needleman-Wunsch aligns homologous residues accurately across an N-terminal insertion."""
    seq_h = "MAAAAASDDDDDK"  # S at 1-based pos 7
    seq_m = "MAAAASDDDDDK"  # S at 1-based pos 6
    aln = align_protein_pair(seq_h, seq_m)
    assert aln["human_to_mouse"][7] == 6
    assert aln["identity_pct"] > 90.0


def test_full_proteome_selectivity_demotes_external_primary_target() -> None:
    """A drug whose primary curated MoA & higher potency is external (e.g. JAK3) gets demoted."""
    seal25 = {
        "arm3_gate_r3_polypharmacology_selectivity": {
            "clean_immune_topical_novel_candidates": [
                {
                    "pref_name": "CLEANP38",
                    "molecule_chembl_id": "CHEMBL_CLEAN",
                    "max_phase": 3.0,
                    "selectivity_class": "CLEAN_AXIS_SELECTIVE_IMMUNE",
                    "topical_class": "TOPICAL_PHYSCHEM_FEASIBLE",
                    "peak_kinase": "MAPK14",
                    "peak_pchembl": 8.3,
                    "safety_details": {"strict_zero_oncology_verified": True},
                }
            ],
            "clean_regen_topical_novel_candidates": [],
            "dual_conflict_viable_topical_candidates": [
                {
                    "pref_name": "JAK3DRUG",
                    "molecule_chembl_id": "CHEMBL_JAK3",
                    "max_phase": 2.0,
                    "selectivity_class": "POLYPHARMACOLOGY_DUAL_AXIS_CONFLICT",
                    "topical_class": "TOPICAL_PHYSCHEM_FEASIBLE",
                    "peak_kinase": "PRKCD",
                    "peak_pchembl": 7.1,
                    "safety_details": {"strict_zero_oncology_verified": True},
                }
            ],
        },
        "all_non_oncology_viable_drugs": [],
        "arm4_gate_r4_assay_cascade_and_safety": {
            "per_kinase_dossier": [
                {"kinase_symbol": "MAPK14", "target_chembl_id": "CHEMBL260"},
                {"kinase_symbol": "PRKCD", "target_chembl_id": "CHEMBL2996"},
            ]
        },
    }
    hcache = {
        "parent_to_mids": {"CHEMBL_CLEAN": ["CHEMBL_CLEAN"], "CHEMBL_JAK3": ["CHEMBL_JAK3"]},
        "all_mechanisms": [
            {
                "molecule_chembl_id": "CHEMBL_CLEAN",
                "target_chembl_id": "CHEMBL260",
                "action_type": "INHIBITOR",
                "mechanism_of_action": "p38 inhibitor",
            },
            {
                "molecule_chembl_id": "CHEMBL_JAK3",
                "target_chembl_id": "CHEMBL2148",
                "action_type": "INHIBITOR",
                "mechanism_of_action": "JAK3 inhibitor",
            },
        ],
        "all_human_activities": [
            {
                "molecule_chembl_id": "CHEMBL_CLEAN",
                "target_chembl_id": "CHEMBL260",
                "pchembl_value": "8.3",
            },
            {
                "molecule_chembl_id": "CHEMBL_JAK3",
                "target_chembl_id": "CHEMBL2996",
                "pchembl_value": "7.1",
            },
            {
                "molecule_chembl_id": "CHEMBL_JAK3",
                "target_chembl_id": "CHEMBL2148",
                "pchembl_value": "8.6",
            },
        ],
        "target_meta": {
            "CHEMBL260": {
                "target_type": "SINGLE PROTEIN",
                "organism": "Homo sapiens",
                "pref_name": "MAPK14",
                "gene_symbols": ["MAPK14"],
            },
            "CHEMBL2996": {
                "target_type": "SINGLE PROTEIN",
                "organism": "Homo sapiens",
                "pref_name": "PRKCD",
                "gene_symbols": ["PRKCD"],
            },
            "CHEMBL2148": {
                "target_type": "SINGLE PROTEIN",
                "organism": "Homo sapiens",
                "pref_name": "JAK3",
                "gene_symbols": ["JAK3"],
            },
        },
    }
    res = evaluate_full_proteome_selectivity(seal25, hcache)
    by_name = {r["pref_name"]: r for r in res["drug_profiles"]}
    assert by_name["CLEANP38"]["full_proteome_selectivity_class"] == "ON_TARGET_SELECTIVE_LEAD"
    assert (
        by_name["JAK3DRUG"]["full_proteome_selectivity_class"]
        == "EXTERNAL_PRIMARY_TARGET_REPURPOSING"
    )


def test_committed_hardening_audit_contract() -> None:
    """Committed hardening audit verifies 17/17 exact primary site homology & catches external targets."""
    root = Path(__file__).resolve().parents[2]
    data = json.loads(
        (root / "docs" / "kinome" / "data" / "kinome-hardening-audit.json").read_text(
            encoding="utf-8"
        )
    )
    assert data["license"]["excluded_from_apache_kg"] is True

    p50 = data["check2_human_mouse_residue_homology"]["primary_ge_050"]
    assert p50["n_conserved_pairs"] == 17
    assert p50["n_exact_homologous_residue"] == 17
    assert p50["pct_exact_homologous"] == 100.0

    s25 = data["check2_human_mouse_residue_homology"]["sensitivity_ge_025"]
    assert s25["n_conserved_pairs"] == 112
    assert s25["n_exact_homologous_residue"] >= 90

    by_drug = {r["pref_name"]: r for r in data["check1_full_proteome_selectivity"]["drug_profiles"]}
    assert (
        by_drug["DECERNOTINIB"]["full_proteome_selectivity_class"]
        == "EXTERNAL_PRIMARY_TARGET_REPURPOSING"
    )
    assert (
        by_drug["TANZISERTIB"]["full_proteome_selectivity_class"]
        == "EXTERNAL_PRIMARY_TARGET_REPURPOSING"
    )
    assert by_drug["BMS-582949"]["full_proteome_selectivity_class"] == "ON_TARGET_SELECTIVE_LEAD"
    assert by_drug["NETARSUDIL"]["full_proteome_selectivity_class"] == "ON_TARGET_SELECTIVE_LEAD"
    assert by_drug["TIDEGLUSIB"]["full_proteome_selectivity_class"] == "ON_TARGET_SELECTIVE_LEAD"
