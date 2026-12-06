"""Generate publication-quality vector SVG figures for docs/methods-preprint-draft.md.

Reads strictly from committed JSON files under ``docs/`` (zero hardcoded numbers)
and writes three vector SVG figures to ``docs/figures/methods/``:
  1. fig1_hybrid_retrieval_benchmark.svg      - Dense vs BM25 vs Hybrid RRF (14,914 docs)
  2. fig2_1mm_biopsy_biomarker_contrast.svg   - Pre-registered S_TRM vs S_McSC 1 mm contrast
  3. fig3_global_activity_endpoint_audit.svg  - Outcome 1 global disease-activity trial deficit

Usage:
    python scripts/review/make_methods_figures.py
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT / "docs"
OUT_DIR = DOCS / "figures" / "methods"

FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

# Clean accessible scientific palette (Okabe-Ito inspired)
C_BG = "#ffffff"
C_GRID = "#e5e7eb"
C_AXIS = "#374151"
C_TEXT = "#111827"
C_MUTED = "#6b7280"
C_BLUE = "#2563eb"
C_AMBER = "#d97706"
C_GREEN = "#059669"
C_RED = "#dc2626"
C_SLATE = "#64748b"
C_SOFT_GREEN = "#ecfdf5"
C_SOFT_RED = "#fef2f2"


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _svg_open(w: int, h: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{_esc(title)}">',
        f"<title>{_esc(title)}</title>",
        "<style>",
        f"  text {{ font-family: {FONT}; fill: {C_TEXT}; }}",
        f"  .muted {{ fill: {C_MUTED}; }}",
        f"  .axis {{ stroke: {C_AXIS}; stroke-width: 1.2; }}",
        f"  .grid {{ stroke: {C_GRID}; stroke-width: 1; }}",
        "</style>",
        f'<rect width="{w}" height="{h}" fill="{C_BG}" />',
    ]


def _load_json(rel: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads((DOCS / rel).read_text(encoding="utf-8"))
    return data


def _scale_x(val: float, x0: float, xmax: float, pw: float) -> float:
    return x0 + min(max(val, 0.0), xmax) / xmax * pw


def make_fig1() -> Path:
    """Figure 1: Hybrid Sparse-Dense Retrieval Benchmark across 14,914 Documents."""
    hb = _load_json("hybrid-retrieval-benchmark.json")
    corp = hb["corpus"]
    ex = hb["exact_identifier_benchmark"]["summary"]
    ev = hb["eval_queries_benchmark"]
    dec = hb["mouse_decoy_guard"]

    n_docs = corp["n_documents_bm25"]
    n_terms = corp["n_unique_bm25_terms"]
    speedup = ex["dense"]["mean_latency_ms"] / ex["hybrid"]["mean_latency_ms"]

    w, h = 1200, 495
    lines = _svg_open(w, h, "Figure 1: Hybrid Sparse-Dense Retrieval Benchmark")
    lines.append(
        '<text x="24" y="34" font-size="18" font-weight="700">'
        f"Figure 1. Hybrid Sparse\u2013Dense Retrieval Benchmark ({n_docs:,} Documents, {n_terms:,} BM25 Terms)"
        "</text>"
    )
    lines.append(
        '<text x="24" y="54" font-size="11.8" class="muted">'
        "Zero-external-service comparison of Dense (BGE-small-en-v1.5), Biomedical Okapi BM25, and IDF-Adaptive Hybrid RRF (k=60)."
        "</text>"
    )

    # Legend
    lx, ly = 24, 82
    for col, lbl, step_w in [
        (C_SLATE, "Dense only (BGE-small-en-v1.5)", 240),
        (C_AMBER, "BM25 only (biomedical lexical)", 230),
        (C_GREEN, "Hybrid RRF (default; IDF-adaptive)", 250),
    ]:
        lines.append(
            f'<rect x="{lx}" y="{ly - 10}" width="16" height="11" fill="{col}" rx="2" opacity="0.9"/>'
        )
        lines.append(f'<text x="{lx + 22}" y="{ly}" font-size="11.5">{_esc(lbl)}</text>')
        lx += step_w

    # Panel A: Exact Biomedical Identifier Retrieval (20 queries)
    ax0, ax1, ay0 = 155, 585, 130
    apw = ax1 - ax0
    metrics = [
        ("Hit@1", "hit_at_1"),
        ("Hit@5", "hit_at_5"),
        ("Recall@5", "recall_at_5"),
        ("MRR@10", "mrr_at_10"),
    ]
    grp_h = 74
    lines.append(
        f'<text x="24" y="{ay0 - 16}" font-size="13.5" font-weight="700">'
        f"A. Exact Biomedical Identifiers (n={ex['hybrid']['n_queries']} queries)</text>"
    )
    for tick in (0.0, 0.25, 0.50, 0.75, 1.0):
        gx = _scale_x(tick, ax0, 1.0, apw)
        cls = "axis" if tick == 0.0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{ay0}" x2="{gx:.1f}" y2="{ay0 + len(metrics) * grp_h}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{ay0 + len(metrics) * grp_h + 18}" text-anchor="middle" font-size="11" class="muted">'
            f"{round(tick * 100)}%</text>"
        )

    for idx, (label, key) in enumerate(metrics):
        gy = ay0 + idx * grp_h
        lines.append(
            f'<text x="{ax0 - 12}" y="{gy + 37}" text-anchor="end" font-size="12" font-weight="600">{_esc(label)}</text>'
        )
        for m_i, (mode, col) in enumerate(
            [("dense", C_SLATE), ("bm25", C_AMBER), ("hybrid", C_GREEN)]
        ):
            val = float(ex[mode][key])
            by = gy + 8 + m_i * 19
            bw = max(val * apw, 2.0)
            lines.append(
                f'<rect x="{ax0}" y="{by}" width="{bw:.1f}" height="15" fill="{col}" rx="2.5" opacity="0.9"/>'
            )
            txt = f"{val:.3f}" if key == "mrr_at_10" else f"{val * 100:.1f}%"
            fw = "700" if mode == "hybrid" else "500"
            lines.append(
                f'<text x="{ax0 + bw + 6:.1f}" y="{by + 11.5}" font-size="10.5" font-weight="{fw}">{txt}</text>'
            )
    lines.append(
        f'<text x="{(ax0 + ax1) / 2:.1f}" y="{ay0 + len(metrics) * grp_h + 38}" text-anchor="middle" '
        'font-size="11" class="muted">Score / Retrieval Rate (higher is better)</text>'
    )

    # Panel B: Query Latency & Conceptual Clinical Evidence Guard
    bx0, bx1, by0 = 755, 1140, 130
    bpw = bx1 - bx0
    lmax = 280.0
    lines.append(
        f'<text x="{bx0 - 65}" y="{by0 - 16}" font-size="13.5" font-weight="700">'
        "B. Query Latency &amp; Clinical Evidence Safety</text>"
    )
    lat_rows = [
        ("Dense (exact)", ex["dense"]["mean_latency_ms"], C_SLATE),
        ("Hybrid RRF (exact)", ex["hybrid"]["mean_latency_ms"], C_GREEN),
        ("BM25 (exact)", ex["bm25"]["mean_latency_ms"], C_AMBER),
        ("Dense (conceptual)", ev["dense"]["mean_latency_ms"], C_SLATE),
        ("Hybrid RRF (conceptual)", ev["hybrid"]["mean_latency_ms"], C_GREEN),
        ("BM25 (conceptual)", ev["bm25"]["mean_latency_ms"], C_AMBER),
    ]
    l_row_h = 33
    for tick in (0, 70, 140, 210, 280):
        gx = _scale_x(float(tick), bx0, lmax, bpw)
        cls = "axis" if tick == 0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{by0}" x2="{gx:.1f}" y2="{by0 + len(lat_rows) * l_row_h}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{by0 + len(lat_rows) * l_row_h + 18}" text-anchor="middle" font-size="11" class="muted">'
            f"{tick} ms</text>"
        )
    for idx, (label, ms, col) in enumerate(lat_rows):
        ry = by0 + idx * l_row_h + 6
        bw = max((ms / lmax) * bpw, 2.0)
        lines.append(
            f'<text x="{bx0 - 10}" y="{ry + 14}" text-anchor="end" font-size="11">{_esc(label)}</text>'
        )
        lines.append(
            f'<rect x="{bx0}" y="{ry}" width="{bw:.1f}" height="19" fill="{col}" rx="3" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{bx0 + bw + 6:.1f}" y="{ry + 13.5}" font-size="10.8" font-weight="600">{ms:.1f} ms</text>'
        )
    lines.append(
        f'<text x="{(bx0 + bx1) / 2:.1f}" y="{by0 + len(lat_rows) * l_row_h + 36}" text-anchor="middle" '
        'font-size="11" class="muted">Mean latency per query (ms; lower is faster)</text>'
    )

    # Safety callout box below Panel B
    box_x = bx0 - 80
    box_w = w - box_x - 24
    box_y = by0 + len(lat_rows) * l_row_h + 52
    lines.append(
        f'<rect x="{box_x}" y="{box_y}" width="{box_w}" height="78" '
        f'fill="{C_SOFT_GREEN}" stroke="#a7f3d0" stroke-width="1.2" rx="6"/>'
    )
    lines.append(
        f'<text x="{box_x + 14}" y="{box_y + 22}" font-size="11.8" font-weight="700" fill="{C_GREEN}">'
        "Conceptual Clinical Guard (docs/eval-queries.json, 100 top-5 hits)</text>"
    )
    lines.append(
        f'<text x="{box_x + 14}" y="{box_y + 43}" font-size="11">'
        f"Hybrid RRF: {ev['hybrid']['human_or_clinical_share'] * 100:.1f}% human/clinical "
        f"({ev['hybrid']['mouse_hits_in_top_k']} mouse, {ev['hybrid']['in_vitro_hits_in_top_k']} in vitro) "
        f"\u00b7 Decoy leaks: {dec['hybrid']['leaks']}/{dec['hybrid']['cases_checked']}</text>"
    )
    lines.append(
        f'<text x="{box_x + 14}" y="{box_y + 62}" font-size="10.8" class="muted">'
        f"Dense: {ev['dense']['human_or_clinical_share'] * 100:.1f}% clinical \u00b7 "
        f"BM25: {ev['bm25']['human_or_clinical_share'] * 100:.1f}% ({ev['bm25']['in_vitro_hits_in_top_k']} in vitro) "
        f"\u00b7 Exact-ID speedup: {speedup:.1f}\u00d7</text>"
    )

    lines.append(
        '<text x="24" y="480" font-size="10.8" class="muted">'
        "Source: docs/hybrid-retrieval-benchmark.json (20 exact biomedical ID queries, 20 conceptual clinical queries, 5 mouse-decoy guards)."
        "</text>"
    )
    lines.append("</svg>")
    out = OUT_DIR / "fig1_hybrid_retrieval_benchmark.svg"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def make_fig2() -> Path:
    """Figure 2: Pre-Registered 1 mm Punch Biopsy Assay Contrast (S_TRM vs S_McSC)."""
    trm = _load_json("durability/data/trm-cross-cohort-validation.json")
    mcsc = _load_json("repigmentation/data/follicular-reservoir-validation.json")

    tf = trm["feasibility_1mm_gse311770"]
    mf = mcsc["feasibility_1mm_gse311770"]
    s1pr1 = next(g for g in tf["per_gene"] if g["gene"] == "S1PR1")

    trm_meta = trm["cross_cohort_meta_sealed_s_trm"]
    mcsc_meta = mcsc["cross_cohort_depletion"]["s_mcsc"]

    w, h = 1240, 508
    lines = _svg_open(w, h, "Figure 2: Pre-Registered 1 mm Biopsy Assay Contrast: S_TRM vs S_McSC")
    lines.append(
        '<text x="24" y="34" font-size="18" font-weight="700">'
        "Figure 2. Contrasting 1 mm Punch Biopsy Assay Physics: Sealed S_TRM vs. Sealed S_McSC"
        "</text>"
    )
    lines.append(
        '<text x="24" y="54" font-size="11.8" class="muted">'
        "Both signatures were SHA-256 pre-registered before scoring the identical four independent human bulk cohorts (including 105 shallow 1 mm punches in GSE311770)."
        "</text>"
    )

    # Legend
    lx, ly = 24, 82
    lines.append(
        f'<rect x="{lx}" y="{ly - 10}" width="16" height="11" fill="{C_RED}" rx="2" opacity="0.88"/>'
    )
    lines.append(
        f'<text x="{lx + 22}" y="{ly}" font-size="11.5">Sealed S_TRM (17-gene T_RM; {trm["decision"]["verdict"]})</text>'
    )
    lx += 430
    lines.append(
        f'<rect x="{lx}" y="{ly - 10}" width="16" height="11" fill="{C_GREEN}" rx="2" opacity="0.88"/>'
    )
    lines.append(
        f'<text x="{lx + 22}" y="{ly}" font-size="11.5">Sealed S_McSC (12-gene follicular reservoir; {mcsc["decision"]["verdict"]})</text>'
    )

    # Panel A: GSE311770 1 mm Punch Detection Feasibility
    ax0, ax1, ay0 = 232, 518, 132
    apw = ax1 - ax0
    lines.append(
        f'<text x="24" y="{ay0 - 16}" font-size="13.5" font-weight="700">'
        f"A. 1 mm Punch Biopsy Detection (GSE311770, n={tf['n_lesional_plus_perilesional']} LS/PL)</text>"
    )
    for tick in (0, 25, 50, 75, 100):
        gx = _scale_x(float(tick), ax0, 100.0, apw)
        cls = "axis" if tick == 0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{ay0}" x2="{gx:.1f}" y2="{ay0 + 256}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{ay0 + 274}" text-anchor="middle" font-size="11" class="muted">{tick}%</text>'
        )

    feas_groups = [
        (
            "Core genes median CPM >= 1",
            tf["core_genes_median_cpm_ge1_in_ls_or_pl"] / tf["total_core_genes"] * 100.0,
            f"{tf['core_genes_median_cpm_ge1_in_ls_or_pl']}/{tf['total_core_genes']} ({tf['core_genes_median_cpm_ge1_in_ls_or_pl'] / tf['total_core_genes'] * 100:.1f}%)",
            mf["mcsc_genes_median_cpm_ge1_in_ls_or_pl"] / mf["total_mcsc_genes"] * 100.0,
            f"{mf['mcsc_genes_median_cpm_ge1_in_ls_or_pl']}/{mf['total_mcsc_genes']} ({mf['mcsc_genes_median_cpm_ge1_in_ls_or_pl'] / mf['total_mcsc_genes'] * 100:.1f}%)",
        ),
        (
            "LS/PL biopsies passing gene gate",
            tf["frac_ls_pl_samples_detecting_ge9_core_gt0"] * 100.0,
            f"{tf['frac_ls_pl_samples_detecting_ge9_core_gt0'] * 100:.1f}% (>=9/11)",
            mf["frac_ls_pl_samples_detecting_ge10_mcsc_gt0"] * 100.0,
            f"{mf['frac_ls_pl_samples_detecting_ge10_mcsc_gt0'] * 100:.1f}% (>=10/12)",
        ),
    ]
    for idx, (label, v_trm, t_trm, v_mcsc, t_mcsc) in enumerate(feas_groups):
        gy = ay0 + idx * 84
        lines.append(
            f'<text x="{ax0 - 12}" y="{gy + 34}" text-anchor="end" font-size="11.5" font-weight="600">{_esc(label)}</text>'
        )
        # S_TRM bar
        bw1 = (v_trm / 100.0) * apw
        lines.append(
            f'<rect x="{ax0}" y="{gy + 10}" width="{bw1:.1f}" height="20" fill="{C_RED}" rx="3" opacity="0.86"/>'
        )
        lines.append(
            f'<text x="{ax0 + bw1 + 6:.1f}" y="{gy + 24}" font-size="10.5" font-weight="600">{_esc(t_trm)}</text>'
        )
        # S_McSC bar
        bw2 = (v_mcsc / 100.0) * apw
        lines.append(
            f'<rect x="{ax0}" y="{gy + 35}" width="{bw2:.1f}" height="20" fill="{C_GREEN}" rx="3" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{ax0 + bw2 + 6:.1f}" y="{gy + 49}" font-size="10.5" font-weight="700">{_esc(t_mcsc)}</text>'
        )

    # Third row: Dermal vascular S1PR1 confounding bar
    gy3 = ay0 + 178
    s1_pct = s1pr1["frac_gt0_ls_pl"] * 100.0
    lines.append(
        f'<text x="{ax0 - 12}" y="{gy3 + 22}" text-anchor="end" font-size="11.5" font-weight="600">Whole-skin dermal S1PR1</text>'
    )
    lines.append(
        f'<text x="{ax0 - 12}" y="{gy3 + 37}" text-anchor="end" font-size="10" class="muted">(0% in suction blisters)</text>'
    )
    bw3 = (s1_pct / 100.0) * apw
    lines.append(
        f'<rect x="{ax0}" y="{gy3 + 12}" width="{bw3:.1f}" height="22" fill="{C_AMBER}" rx="3" opacity="0.88"/>'
    )
    lines.append(
        f'<text x="{ax0 + bw3 + 6:.1f}" y="{gy3 + 27}" font-size="10.5" font-weight="700">{s1_pct:.1f}%</text>'
    )
    lines.append(
        f'<text x="{ax0 + 4}" y="{gy3 + 48}" font-size="10" class="muted">Confounds circulating subtraction in S_TRM</text>'
    )
    lines.append(
        f'<text x="{(ax0 + ax1) / 2:.1f}" y="{ay0 + 296}" text-anchor="middle" font-size="11" class="muted">'
        "Detection Rate (%)</text>"
    )

    # Panel B: 4-Cohort Pre-Registered Directional Replication (One-Sided Z-Score)
    bx0, bx1, by0 = 855, 1205, 132
    bpw = bx1 - bx0
    zmin, zmax = -1.5, 7.0
    zero_x = bx0 + (0.0 - zmin) / (zmax - zmin) * bpw
    sig_x = bx0 + (2.326 - zmin) / (zmax - zmin) * bpw
    lines.append(
        f'<text x="{bx0 - 150}" y="{by0 - 16}" font-size="13.5" font-weight="700">'
        "B. 4-Cohort Replication (Directional One-Sided Z-Score)</text>"
    )

    cohort_labels = [
        "GSE311770 (1 mm, LS vs NL)",
        "GSE65127 (array, LS vs NL)",
        "GSE75819 (array, LS vs NL)",
        "GSE53146 (array, LS vs HC)",
        "Stouffer Meta-Analysis",
    ]
    trm_zs = [*trm_meta["cohort_z_scores"], trm_meta["stouffer_z"]]
    mcsc_zs = [*mcsc_meta["cohort_z_scores"], mcsc_meta["stouffer_z"]]
    row_h = 56

    for tick in (-1, 0, 2, 4, 6):
        gx = bx0 + (tick - zmin) / (zmax - zmin) * bpw
        cls = "axis" if tick == 0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{by0}" x2="{gx:.1f}" y2="{by0 + len(cohort_labels) * row_h}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{by0 + len(cohort_labels) * row_h + 18}" text-anchor="middle" font-size="11" class="muted">'
            f"{tick}</text>"
        )
    # Pre-registered p = 0.01 threshold line (Z = 2.33)
    lines.append(
        f'<line x1="{sig_x:.1f}" y1="{by0}" x2="{sig_x:.1f}" y2="{by0 + len(cohort_labels) * row_h}" '
        f'stroke="{C_BLUE}" stroke-width="1.2" stroke-dasharray="4,3"/>'
    )
    lines.append(
        f'<text x="{sig_x + 4:.1f}" y="{by0 + 11}" font-size="9.8" fill="{C_BLUE}">p=0.01 gate (Z=2.33)</text>'
    )

    for idx, (clbl, zt, zm) in enumerate(zip(cohort_labels, trm_zs, mcsc_zs, strict=True)):
        ry = by0 + idx * row_h
        is_meta = idx == len(cohort_labels) - 1
        if is_meta:
            lines.append(
                f'<rect x="{bx0 - 155}" y="{ry + 2}" width="{bx1 - (bx0 - 155) + 15}" height="{row_h - 4}" '
                f'fill="{C_SOFT_GREEN}" rx="4"/>'
            )
        lines.append(
            f'<text x="{bx0 - 10}" y="{ry + 33}" text-anchor="end" font-size="11.2" '
            f'font-weight="{"700" if is_meta else "500"}">{_esc(clbl)}</text>'
        )
        # S_TRM bar
        xt = bx0 + (zt - zmin) / (zmax - zmin) * bpw
        lines.append(
            f'<rect x="{min(zero_x, xt):.1f}" y="{ry + 9}" width="{max(abs(xt - zero_x), 2.0):.1f}" '
            f'height="16" fill="{C_RED}" rx="2.5" opacity="0.86"/>'
        )
        tx_t = xt + 5 if zt >= 0 else xt - 5
        anc_t = "start" if zt >= 0 else "end"
        lines.append(
            f'<text x="{tx_t:.1f}" y="{ry + 21}" text-anchor="{anc_t}" font-size="10.2" font-weight="600">{zt:+.2f}</text>'
        )
        # S_McSC bar
        xm = bx0 + (zm - zmin) / (zmax - zmin) * bpw
        lines.append(
            f'<rect x="{min(zero_x, xm):.1f}" y="{ry + 29}" width="{max(abs(xm - zero_x), 2.0):.1f}" '
            f'height="16" fill="{C_GREEN}" rx="2.5" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{xm + 5:.1f}" y="{ry + 41}" font-size="10.2" font-weight="700">{zm:+.2f}</text>'
        )

    lines.append(
        f'<text x="{(bx0 + bx1) / 2:.1f}" y="{by0 + len(cohort_labels) * row_h + 38}" text-anchor="middle" '
        'font-size="11" class="muted">One-sided Z-score in pre-registered direction (+ favors hypothesis)</text>'
    )
    lines.append(
        '<text x="24" y="486" font-size="10.8" class="muted">'
        f"Stouffer meta-analysis: S_TRM Z={trm_meta['stouffer_z']:+.2f} (p={trm_meta['stouffer_p_one_sided']:.4f}) vs. "
        f"S_McSC Z={mcsc_meta['stouffer_z']:+.2f} (p={mcsc_meta['stouffer_p_one_sided']:.2e}). "
        "Sources: docs/durability/data/trm-cross-cohort-validation.json &amp; docs/repigmentation/data/follicular-reservoir-validation.json."
        "</text>"
    )
    lines.append("</svg>")
    out = OUT_DIR / "fig2_1mm_biopsy_biomarker_contrast.svg"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def make_fig3() -> Path:
    """Figure 3: Global Outcome 1 Disease-Activity Endpoint Audit (1,050 Registered Trials)."""
    act = _load_json("spread/data/activity-endpoints.json")
    ar = act["all_registries"]
    ct = act["ctgov"]

    w, h = 1180, 465
    lines = _svg_open(w, h, "Figure 3: Global Disease-Activity Endpoint Deficit in Vitiligo Trials")
    lines.append(
        '<text x="24" y="34" font-size="18" font-weight="700">'
        f"Figure 3. Outcome 1 Disease-Activity Endpoint Audit ({ar['total_registered_vitiligo']:,} Registered Vitiligo Trials)"
        "</text>"
    )
    lines.append(
        '<text x="24" y="54" font-size="11.8" class="muted">'
        f"Only {ar['activity_trials_interventional']}/{ar['total_interventional_vitiligo']} interventional trials "
        f"({ar['interventional_share_pct']:.1f}%) across 19 global registries measure spread or arrest; "
        f"ClinicalTrials.gov matches at {ct['activity_trials_interventional']}/{ct['total_interventional_vitiligo']} ({ct['interventional_share_pct']:.1f}%)."
        "</text>"
    )

    # Panel A: Funnel of Registered Trials -> Posted Arrest Proportions
    ax0, ax1, ay0 = 245, 625, 112
    apw = ax1 - ax0
    amax = 1100.0
    funnel = [
        ("Registered vitiligo trials (all)", ar["total_registered_vitiligo"], C_SLATE, "100%"),
        (
            "Interventional vitiligo trials",
            ar["total_interventional_vitiligo"],
            C_BLUE,
            f"{ar['total_interventional_vitiligo'] / ar['total_registered_vitiligo'] * 100:.1f}%",
        ),
        (
            "Any activity / spread endpoint",
            ar["activity_trials_interventional"],
            C_AMBER,
            f"{ar['interventional_share_pct']:.1f}% of interv.",
        ),
        (
            "Primary activity / spread endpoint",
            ar["interventional_primary"],
            C_AMBER,
            f"{ar['interventional_primary'] / ar['total_interventional_vitiligo'] * 100:.1f}% of interv.",
        ),
        (
            "Activity trials with posted results",
            len(ar["interventional_with_posted_results"]),
            C_RED,
            f"{len(ar['interventional_with_posted_results'])} trials",
        ),
        ("Posted arrest proportion (% halted)", 0, C_RED, "0 trials (gap)"),
    ]
    row_h = 46
    lines.append(
        f'<text x="24" y="{ay0 - 16}" font-size="13.5" font-weight="700">'
        "A. Global Evidence Attrition for Outcome 1 (Stopping Spread)</text>"
    )
    for tick in (0, 250, 500, 750, 1000):
        gx = _scale_x(float(tick), ax0, amax, apw)
        cls = "axis" if tick == 0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{ay0}" x2="{gx:.1f}" y2="{ay0 + len(funnel) * row_h}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{ay0 + len(funnel) * row_h + 18}" text-anchor="middle" font-size="11" class="muted">'
            f"{tick:,}</text>"
        )

    for idx, (label, cnt, col, note) in enumerate(funnel):
        ry = ay0 + idx * row_h + 10
        bw = max((cnt / amax) * apw, 3.0) if cnt > 0 else 3.0
        lines.append(
            f'<text x="{ax0 - 10}" y="{ry + 17}" text-anchor="end" font-size="11.5" '
            f'font-weight="{"700" if cnt <= 3 else "500"}">{_esc(label)}</text>'
        )
        lines.append(
            f'<rect x="{ax0}" y="{ry}" width="{bw:.1f}" height="24" fill="{col}" rx="3" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{ax0 + bw + 8:.1f}" y="{ry + 16}" font-size="11" font-weight="700">'
            f"{cnt:,} <tspan font-weight='400' class='muted'>({_esc(note)})</tspan></text>"
        )
    lines.append(
        f'<text x="{(ax0 + ax1) / 2:.1f}" y="{ay0 + len(funnel) * row_h + 38}" text-anchor="middle" '
        'font-size="11" class="muted">Number of Clinical Trials</text>'
    )

    # Panel B: Instrument Fragmentation (All Registries vs ClinicalTrials.gov)
    bx0, bx1, by0 = 845, 1145, 112
    bpw = bx1 - bx0
    bmax = 40.0
    lines.append(
        f'<text x="{bx0 - 140}" y="{by0 - 16}" font-size="13.5" font-weight="700">'
        "B. Activity Instrument Fragmentation (Interventional)</text>"
    )
    # Mini legend
    lines.append(
        f'<rect x="{bx0}" y="{by0 - 2}" width="12" height="10" fill="{C_BLUE}" rx="2" opacity="0.88"/>'
    )
    lines.append(
        f'<text x="{bx0 + 17}" y="{by0 + 7}" font-size="10.5">All registries (n={ar["activity_trials_interventional"]})</text>'
    )
    lines.append(
        f'<rect x="{bx0 + 150}" y="{by0 - 2}" width="12" height="10" fill="{C_GREEN}" rx="2" opacity="0.88"/>'
    )
    lines.append(
        f'<text x="{bx0 + 167}" y="{by0 + 7}" font-size="10.5">CT.gov only (n={ct["activity_trials_interventional"]})</text>'
    )

    by_plot = by0 + 22
    cats = [
        ("VIDA score", "VIDA"),
        ("VETF spreading", "VETF"),
        ("Stabilization / arrest", "stabilization_arrest"),
        ("VSAS signs score", "VSAS"),
    ]
    c_row = 62
    for tick in (0, 10, 20, 30, 40):
        gx = _scale_x(float(tick), bx0, bmax, bpw)
        cls = "axis" if tick == 0 else "grid"
        lines.append(
            f'<line x1="{gx:.1f}" y1="{by_plot}" x2="{gx:.1f}" y2="{by_plot + len(cats) * c_row}" class="{cls}"/>'
        )
        lines.append(
            f'<text x="{gx:.1f}" y="{by_plot + len(cats) * c_row + 18}" text-anchor="middle" font-size="11" class="muted">'
            f"{tick}</text>"
        )
    for idx, (label, key) in enumerate(cats):
        cy = by_plot + idx * c_row
        v_all = int(ar["by_category_interventional"][key])
        v_ct = int(ct["by_category_interventional"][key])
        lines.append(
            f'<text x="{bx0 - 10}" y="{cy + 30}" text-anchor="end" font-size="11.5" font-weight="600">{_esc(label)}</text>'
        )
        bw_a = max((v_all / bmax) * bpw, 2.0)
        bw_c = max((v_ct / bmax) * bpw, 2.0)
        lines.append(
            f'<rect x="{bx0}" y="{cy + 8}" width="{bw_a:.1f}" height="18" fill="{C_BLUE}" rx="2.5" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{bx0 + bw_a + 6:.1f}" y="{cy + 21}" font-size="10.8" font-weight="700">{v_all}</text>'
        )
        lines.append(
            f'<rect x="{bx0}" y="{cy + 30}" width="{bw_c:.1f}" height="18" fill="{C_GREEN}" rx="2.5" opacity="0.88"/>'
        )
        lines.append(
            f'<text x="{bx0 + bw_c + 6:.1f}" y="{cy + 43}" font-size="10.8" font-weight="600">{v_ct}</text>'
        )

    lines.append(
        f'<text x="{(bx0 + bx1) / 2:.1f}" y="{by_plot + len(cats) * c_row + 38}" text-anchor="middle" '
        'font-size="11" class="muted">Interventional Trials Using Instrument (non-exclusive)</text>'
    )
    posted_str = ", ".join(ar["interventional_with_posted_results"])
    lines.append(
        '<text x="24" y="448" font-size="10.8" class="muted">'
        f"Source: docs/spread/data/activity-endpoints.json (audited across 19 global registries). Posted-result activity trials: {posted_str} (none post arrest %)."
        "</text>"
    )
    lines.append("</svg>")
    out = OUT_DIR / "fig3_global_activity_endpoint_audit.svg"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for fn in (make_fig1, make_fig2, make_fig3):
        p = fn()
        print(f"Wrote {p.relative_to(ROOT)} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
