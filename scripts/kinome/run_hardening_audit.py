#!/usr/bin/env python3
"""Run peer-review hardening checks (full-proteome ChEMBL selectivity + ortholog residue homology).

Usage:
    python scripts/kinome/run_hardening_audit.py
    python scripts/kinome/run_hardening_audit.py --offline
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from vitiligo.kinome.hardening_audit import (
    render_hardening_markdown,
    run_hardening_audit,
)

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_JSON_OUT = ROOT / "docs" / "kinome" / "data" / "kinome-hardening-audit.json"
DEFAULT_MD_OUT = ROOT / "docs" / "kinome" / "kinome-hardening-audit.md"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--json-out", default=str(DEFAULT_JSON_OUT))
    parser.add_argument("--md-out", default=str(DEFAULT_MD_OUT))
    args = parser.parse_args()

    result = run_hardening_audit(allow_network=not args.offline)
    json_path = Path(args.json_out)
    md_path = Path(args.md_out)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_hardening_markdown(result), encoding="utf-8")

    sc = result["check1_full_proteome_selectivity"]["classification_counts"]
    p50 = result["check2_human_mouse_residue_homology"]["primary_ge_050"]
    s25 = result["check2_human_mouse_residue_homology"]["sensitivity_ge_025"]
    print(f"Check 1 (Full-Proteome Selectivity): {sc}")
    print(
        f"Check 2 (Residue Homology): Primary >=0.50 exact={p50['n_exact_homologous_residue']}/{p50['n_conserved_pairs']} "
        f"({p50['pct_exact_homologous']}%), +/-2aa={p50['pct_exact_or_motif']}% | "
        f"Sens >=0.25 exact={s25['n_exact_homologous_residue']}/{s25['n_conserved_pairs']} "
        f"({s25['pct_exact_homologous']}%), +/-2aa={s25['pct_exact_or_motif']}%"
    )
    print(f"Wrote {json_path} and {md_path}")


if __name__ == "__main__":
    main()
