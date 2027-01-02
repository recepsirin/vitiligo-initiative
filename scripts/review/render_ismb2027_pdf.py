#!/usr/bin/env python3
"""Render a 2-column OUP Bioinformatics-style PDF preview of the ISMB/ECCB 2027 Proceedings draft
and programmatically verify that it fits strictly within ISMB's hard 9-page limit.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
TEX_PATH = ROOT / "docs" / "ismb2027" / "cellgemma_ismb2027_proceedings.tex"
BIB_PATH = ROOT / "docs" / "ismb2027" / "references.bib"
OUT_HTML = ROOT / "exports" / "preprints" / "vitiligo-cellgemma-ismb2027-draft.html"
OUT_PDF = ROOT / "exports" / "preprints" / "vitiligo-cellgemma-ismb2027-draft.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

FIG_SVGS = {
    "fig1_cellgemma_transfer_map": ROOT
    / "docs"
    / "figures"
    / "cellgemma"
    / "fig1_cellgemma_transfer_map.svg",
    "fig2_cellgemma_cytokine_hardened_stats": ROOT
    / "docs"
    / "figures"
    / "cellgemma"
    / "fig2_cellgemma_cytokine_hardened_stats.svg",
    "fig3_cellgemma_immunome_and_qc": ROOT
    / "docs"
    / "figures"
    / "cellgemma"
    / "fig3_cellgemma_immunome_and_qc.svg",
    "fig4_cellgemma_failure_mechanisms": ROOT
    / "docs"
    / "figures"
    / "cellgemma"
    / "fig4_cellgemma_failure_mechanisms.svg",
}


def _inline_svg(key: str) -> str:
    raw = FIG_SVGS[key].read_text(encoding="utf-8")
    raw = re.sub(r"<\?xml[^>]*\?>", "", raw).strip()
    return raw


def _parse_bib_entries(bib_text: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for block in re.split(r"\n(?=@)", bib_text.strip()):
        m_key = re.match(r"@\w+\{([^,]+),", block)
        if not m_key:
            continue
        key = m_key.group(1).strip()

        def _field(name: str, b: str = block) -> str:
            m = re.search(rf"\b{name}\s*=\s*\{{(.*?)\}}(?:,|\s*\n)", b, re.S)
            if not m:
                return ""
            val = re.sub(r"\s+", " ", m.group(1)).strip()
            val = val.replace("{", "").replace("}", "").replace("\\texttt", "")
            return val

        author = _field("author").replace(" and ", ", ")
        title = _field("title")
        journal = _field("journal") or _field("publisher") or _field("howpublished")
        year = _field("year")
        vol = _field("volume")
        pages = _field("pages").replace("--", "&ndash;")
        doi = _field("doi")
        url = _field("url")
        ref = f"{author} ({year}). {title}. <em>{journal}</em>"
        if vol:
            ref += f", {vol}"
            if pages:
                ref += f":{pages}"
        if doi:
            ref += f". doi:{doi}"
        elif url:
            ref += f". {url}"
        entries.append((key, ref + "."))
    return entries


def build_html() -> str:
    bib_items = _parse_bib_entries(BIB_PATH.read_text(encoding="utf-8"))
    ref_html = "\n".join(f"<li>{text}</li>" for _k, text in bib_items)
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>ISMB/ECCB 2027 Proceedings Draft &mdash; CellGemma Transfer-Boundary Audit</title>
<style>
  @page {{
    size: letter;
    margin: 0.54in 0.54in 0.56in 0.54in;
    @bottom-center {{ content: counter(page); font-family: Georgia, serif; font-size: 8pt; color: #555; }}
  }}
  body {{
    font-family: "Times New Roman", Times, Georgia, serif;
    font-size: 8.5pt;
    line-height: 1.22;
    color: #111;
    margin: 0;
  }}
  .banner {{
    font-family: -apple-system, Helvetica, Arial, sans-serif;
    font-size: 7.4pt;
    color: #1d4ed8;
    border-bottom: 1.2px solid #1d4ed8;
    padding-bottom: 3px;
    margin-bottom: 7px;
    display: flex;
    justify-content: space-between;
  }}
  h1 {{
    font-size: 13.2pt;
    line-height: 1.16;
    margin: 0 0 4px 0;
    font-weight: 700;
  }}
  .authors {{
    font-size: 8.8pt;
    margin: 0 0 2px 0;
  }}
  .affil {{
    font-size: 7.7pt;
    color: #444;
    margin: 0 0 7px 0;
  }}
  .abstract {{
    background: #f8fafc;
    border-top: 1px solid #cbd5e1;
    border-bottom: 1px solid #cbd5e1;
    padding: 5px 8px;
    margin-bottom: 8px;
    font-size: 8.0pt;
    line-height: 1.20;
  }}
  .abstract p {{ margin: 0 0 3px 0; }}
  .abstract p:last-child {{ margin-bottom: 0; }}
  .cols {{
    column-count: 2;
    column-gap: 0.22in;
  }}
  h2 {{
    font-family: -apple-system, Helvetica, Arial, sans-serif;
    font-size: 9.2pt;
    font-weight: 700;
    color: #0f172a;
    margin: 7px 0 3px 0;
    break-after: avoid;
  }}
  h3 {{
    font-family: -apple-system, Helvetica, Arial, sans-serif;
    font-size: 8.3pt;
    font-weight: 700;
    margin: 5px 0 2px 0;
    break-after: avoid;
  }}
  p {{ margin: 0 0 4px 0; text-align: justify; }}
  ul, ol {{ margin: 2px 0 4px 15px; padding: 0; }}
  li {{ margin-bottom: 2px; }}
  code {{ font-family: Menlo, Consolas, monospace; font-size: 7.5pt; }}
  figure {{
    margin: 5px 0;
    padding: 3px;
    border: 0.6px solid #e2e8f0;
    background: #fff;
    break-inside: avoid;
  }}
  figure.span-all {{
    column-span: all;
    margin: 6px 0;
  }}
  figure svg {{
    width: 100%;
    height: auto;
    display: block;
  }}
  figcaption {{
    font-size: 7.2pt;
    line-height: 1.16;
    color: #334155;
    margin-top: 2px;
    text-align: left;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 7.0pt;
    line-height: 1.14;
    margin: 4px 0 6px 0;
    break-inside: avoid;
  }}
  .table-span {{
    column-span: all;
    margin: 5px 0;
    break-inside: avoid;
  }}
  th, td {{
    border-bottom: 0.5px solid #cbd5e1;
    padding: 2px 3.5px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    border-top: 1px solid #0f172a;
    border-bottom: 0.9px solid #0f172a;
    font-weight: 700;
    background: #f8fafc;
  }}
  .sep-row td {{
    border-top: 1px solid #334155;
  }}
  .tcap {{
    font-size: 7.4pt;
    font-weight: 700;
    margin-bottom: 2px;
    color: #0f172a;
    break-after: avoid;
  }}
  .refs {{
    font-size: 7.0pt;
    line-height: 1.14;
    padding-left: 15px;
  }}
  .refs li {{ margin-bottom: 1.5px; }}
</style>
</head>
<body>
<div class="banner">
  <span><strong>ISMB/ECCB 2027 PROCEEDINGS DRAFT</strong> · Target COSI: MLCSB (OUP <em>Bioinformatics</em> Format Preview)</span>
  <span>Deadline: Jan 14, 2027 · Hard Limit: &le; 9 Pages</span>
</div>

<h1>Where CellGemma Transfers and Where It Does Not: A Pre-Registered Empirical Audit Across Eight Pretrained Decoders and Three Primary Human Vitiligo Cohorts</h1>
<p class="authors"><strong>Recep Sirin</strong><sup>1,*</sup></p>
<p class="affil"><sup>1</sup>Independent Researcher, The Vitiligo Initiative · Zenodo v1.7.0 Archive: <code>doi:10.5281/zenodo.25637393</code></p>

<div class="abstract">
  <p><strong>Motivation:</strong> Single-cell perturbation foundation models are proposed for zero-shot therapeutic screening, yet external audits rarely map where domain transfer holds versus breaks in primary human tissue under pre-registered gates and biological noise ceilings.</p>
  <p><strong>Results:</strong> We ran a six-stage, SHA-256 pre-registered audit (<code>PREREG-CELLGEMMA</code> V1&ndash;V6; 515 <code>bfloat16</code> runs plus a 3-run 2,048-token ablation) of <code>google/cellgemma-e4b</code> across 8 of 13 pretrained <code>ExpressionDecoder</code> modules (<code>parse</code>, <code>dong</code>, <code>tahoe</code>, <code>l1000</code>, <code>emeraldbay</code>, <code>sciplex</code>, <code>jurkat</code>, <code>tisch</code>) on three human vitiligo cohorts: PDE4-inhibitor 3D skin (<code>GSE272551</code>), suction-blister skin (<code>GSE203262</code>), and 135,256 PBMCs across 8 donors (<code>GSE231794</code>). Only the two in-distribution PBMC cytokine decoders (<code>parse</code>, <code>dong</code>) passed (AUROC = 1.000, <em>g</em> = +5.49/+7.00; pooled exact perm <em>p</em> = 3.33&times;10<sup>&minus;4</sup>; 16-cytokine <em>p</em> = 1.25&times;10<sup>&minus;4</sup>). Across 84 6-lineage contrasts, <code>parse</code> and <code>dong</code> correlated at <em>r</em> = 0.751 (<em>r</em> = 0.809 after filtering 87/296 [29.4%] Stage-1 sign-collapse runs). Conversely, 0/4 cancer-line small-molecule decoders transferred to 3D skin (<em>r</em> = &minus;0.096 to +0.085; &minus;10.4% to +8.9% of DEG ceilings <em>r</em><sub>SB</sub> = 0.925&ndash;0.959), staying null at <code>max_new_tokens=2048</code> (<code>tahoe</code> crisaborole <em>r</em> = +0.057, haloperidol <em>r</em> = +0.079). <code>jurkat</code> CRISPRi failed unexpressed skin-control specificity (AUROC = 0.479), <code>tisch</code> hit 0/16 IFN/JAK genes (0.14%&ndash;3.76% non-fallback), and 5-seed rescues failed (<code>parse</code> <em>p</em> &ge; 0.255; <code>dong</code> <em>p</em> &ge; 0.089).</p>
  <p><strong>Availability and Implementation:</strong> Apache-2.0 code, seals, Vitiligo-Bench v1.0, and runs: Zenodo (<code>https://doi.org/10.5281/zenodo.25637393</code>), GitHub (<code>https://github.com/recepsirin/vitiligo-initiative</code>), Hugging Face (<code>vitiligo-initiative/vitiligo-cellgemma-benchmark</code>). Strictly below <code>perturbation_in_vitro</code>.</p>
</div>

<div class="cols">
<h2>1 Introduction</h2>
<p>Virtual-cell foundation models aim to predict transcriptional responses to unseen drugs, cytokines, and genetic perturbations directly from baseline single-cell profiles. Google DeepMind's <code>google/cellgemma-e4b</code> (Apache-2.0) [16] pairs a Gemma 4 language-model backbone with a gene-native vocabulary (Stage 1, emitting ranked <code>+GENE</code>/<code>-GENE</code> residual tokens) and lightweight dataset-specific MLP decoders (Stage 2, <code>ExpressionDecoder</code>, trained across 13 chemical, CRISPR, cytokine, and clinical TME cohorts) that add predicted residuals onto a static dataset-wide <code>mean_delta_global</code> prior.</p>
<p>When translational researchers deploy such models in an autoimmune disease like non-segmental vitiligo&mdash;where IFN-&gamma;/CXCL10-driven CD8<sup>+</sup> tissue-resident memory T cells (<em>T</em><sub>RM</sub>) destroy epidermal melanocytes [1&ndash;3]&mdash;the practical question is not held-out correlation on cancer cell lines, but <em>where zero-shot transfer holds versus silently breaks on primary human tissue</em>. Three evaluation hazards routinely obscure that boundary: (i) evaluating against an unknown experimental noise floor; (ii) omitting unexpressed negative controls and static <code>mean_delta_global</code> baselines; and (iii) relying on single-seed stochastic generations or tiny-<em>n</em> AUROCs without reporting discrete permutation floors, effect sizes, or Stage-1 decoding artifacts.</p>
<p>To map <code>google/cellgemma-e4b</code>'s transfer boundary cleanly, we executed six sequential, SHA-256 pre-registered benchmarks (<code>PREREG-CELLGEMMA</code> V1&ndash;V6; 515 scored runs plus a 3-run 2,048-token sensitivity ablation) spanning 8 pretrained decoders across three primary human vitiligo cohorts (<code>GSE272551</code>, <code>GSE203262</code>, <code>GSE231794</code>) [4&ndash;6], paired with a model-free 5-cohort biological split-half noise-ceiling audit, hardened small-sample statistics, and an open model-agnostic benchmark harness (<code>Vitiligo-Bench v1.0</code>). Every failed modality was halted under its locked stop rule, excluded from downstream discovery rankings, and published verbatim [17].</p>

<h2>2 Methods</h2>
<h3>2.1 Primary Human Vitiligo Cohorts and Baselines</h3>
<p>All prompts were built from real primary human profiles normalized strictly to each decoder's native library-size target (1,543 for <code>tahoe</code>; 10,000 for <code>parse</code>, <code>dong</code>, <code>jurkat</code>, <code>l1000</code>, <code>emeraldbay</code>, <code>sciplex</code>, <code>tisch</code>) and log1p-transformed:</p>
<ol>
  <li><strong>3D pigmented human skin (<code>GSE272551</code> [4]):</strong> 24 RNA-seq profiles across Low-GF and High-GF plates treated 72 h with PDE4 inhibitors (crisaborole, PF-07038124, 5 &mu;M) vs. DMSO, supplying empirical DESeq2 ground truth (168&ndash;365 DEGs/arm) and direct cross-plate biological split-half ceilings.</li>
  <li><strong>Suction-blister skin (<code>GSE203262</code> [5]):</strong> 19,550 single cells from 6 patients supplying lesional keratinocyte and T-cell baselines plus the derivation cohort for the locked 17-gene <em>S</em><sub>TRM</sub> relapse index.</li>
  <li><strong>Vitiligo PBMCs (<code>GSE231794</code> [6]):</strong> 135,256 QC PBMCs across 5 progressive vitiligo donors (PV1&ndash;PV5) and 3 healthy controls (HC1&ndash;HC3), partitioned into pooled PBMC, CD8<sup>+</sup>, 6 mutually exclusive immune lineages, and 8 individual donor replicates.</li>
</ol>

<h3>2.2 Deterministic Inference Contract and Hardened Statistics</h3>
<p>Every run used the verbatim <code>google/cellgemma-e4b</code> preamble, Gemma 4 turn wrapper (<code>add_special_tokens=False</code>), top-1,000 ranked baseline genes, RDKit canonical desalted SMILES, and official <code>kg_sentences.json</code> strings. Primary audit runs executed in <code>bfloat16</code> (<em>T</em> = 0.7, <code>max_new_tokens=512</code>, seeds [42, 101, 202, 303, 404] for multi-seed tracks, seed 42 for single-seed tracks) with SHA-256 request caching; a dedicated 3-run <code>tahoe</code> sensitivity check expanded the Stage-1 budget 4&times; to <code>max_new_tokens=2048</code> under identical prompts and seed 42. Truncated outputs applied an <code>eff_up</code>/<code>eff_dn</code> floor of 550; Stage-1 sign collapse was flagged deterministically.</p>
<p>Six pre-registered stages tested: V1 (<code>tahoe</code> A549 Panobinostat sanity check + <code>GSE272551</code> + 6 JAKi vs. 4 hub suspects); V2 (<code>parse</code> 4 Th1 vs. 3 Th2/reg cytokines + <code>jurkat</code> 30 CRISPRi KDs incl. 6 unexpressed skin negatives); V3 (16-cytokine screen + exploratory rescues); V4 (5-seed robustness on 8 combinatorial arms); V5 (<code>l1000</code>, <code>emeraldbay</code>, <code>sciplex</code>, <code>dong</code>, <code>tisch</code>); and V6 (296-run dual-decoder 6-lineage &amp; 8-donor atlas). Hardened statistics compute exact exhaustive permutation <em>p</em>-values with discrete floors 1/C(<em>n</em><sub>1</sub>+<em>n</em><sub>2</sub>, <em>n</em><sub>1</sub>), bias-corrected Hedges' <em>g</em>, 10k stratified bootstrap or Fisher-<em>z</em> 95% CIs, median-centered Brown-Forsythe variance tests, and raw-matrix split-half ceilings <em>r</em><sub>SB</sub> = 2<em>r</em><sub>tot</sub>/(1+<em>r</em><sub>tot</sub>).</p>

<h2>3 Results</h2>
<h3>3.1 Eight-Decoder Transfer-Boundary Map</h3>
<p>After passing the official in-distribution <code>tahoe</code> Panobinostat A549 sanity check (249 up / 256 down; 7/8 canonical HDACi markers recovered), zero-shot vitiligo transfer divided sharply along lineage and modality alignment (Table 1; Fig. 1). Only the two in-distribution human PBMC cytokine decoders (<code>parse</code>, <code>dong</code>) passed pre-registered gates, while 0/4 cancer-line small-molecule decoders [7&ndash;9], immortalized T-cell CRISPRi (<code>jurkat</code> [10]), and clinical TME decoding (<code>tisch</code> [11]) passed.</p>

<div class="table-span">
<div class="tcap">Table 1. Pre-registered transfer-boundary verdicts across 8 pretrained <code>google/cellgemma-e4b</code> decoders (515 deterministic <code>bfloat16</code> runs).</div>
<table>
  <thead><tr><th>Decoder</th><th>Training Modality</th><th>Vitiligo Target</th><th>Verdict</th><th>Headline Hardened Metric</th></tr></thead>
  <tbody>
    <tr><td><code>parse</code></td><td>Human PBMC cytokines</td><td><code>GSE231794</code> PBMCs</td><td><strong>PASS</strong></td><td>AUROC 1.000, <em>g</em>=+5.49 (floor 1/35); pooled <em>p</em>=3.33&times;10<sup>&minus;4</sup>; 10v6 <em>p</em>=1.25&times;10<sup>&minus;4</sup></td></tr>
    <tr><td><code>dong</code></td><td>Combinatorial PBMC cytokines</td><td><code>GSE231794</code> PBMCs</td><td><strong>PASS</strong></td><td>AUROC 1.000, <em>g</em>=+7.00 (floor 1/35); triple-storm SD 2.70&times; lower (95% CI [1.16, 7.41])</td></tr>
    <tr><td><code>tahoe</code></td><td>Cancer scRNA small molecules</td><td><code>GSE272551</code> + 2 cohorts</td><td><strong>FAIL</strong></td><td>Crisaborole <em>r</em>=+0.051 (5.3% of <em>r</em><sub>SB</sub>=0.959; +0.057 at 2,048 tok); JAKi AUROC 0.375&ndash;0.500</td></tr>
    <tr><td><code>l1000</code></td><td>Bulk cancer small molecules</td><td><code>GSE272551</code> 3D skin</td><td><strong>FAIL</strong></td><td>Crisaborole <em>r</em>=+0.027 (2.8% ceiling); neg. ctrl Haloperidol <em>r</em>=+0.037</td></tr>
    <tr><td><code>emeraldbay</code></td><td>Cancer scRNA small molecules</td><td><code>GSE272551</code> 3D skin</td><td><strong>FAIL</strong></td><td>Crisaborole <em>r</em>=+0.081 (8.4% ceiling, <em>p</em>=0.20); PF-07038124 <em>r</em>=&minus;0.011</td></tr>
    <tr><td><code>sciplex</code>*</td><td>Cancer scRNA small molecules</td><td><code>GSE272551</code> 3D skin</td><td><strong>FAIL*</strong></td><td>Crisaborole <em>r</em>=+0.085 (<em>p</em>=0.18); Haloperidol <em>r</em>=+0.095 (unadjusted 1-index offset)</td></tr>
    <tr><td><code>jurkat</code></td><td>Immortalized T-cell CRISPRi</td><td><code>GSE231794</code> PV CD8<sup>+</sup></td><td><strong>FAIL</strong></td><td>AUROC 0.479 (95% CI [0.167, 0.792], <em>g</em>=0.00) vs. unexpressed skin controls</td></tr>
    <tr><td><code>tisch</code></td><td>Clinical TME (<code>TISCH2</code>)</td><td><code>GSE231794</code> CD8<sup>+</sup></td><td><strong>FAIL</strong></td><td>0/16 IFN/JAK hits; 0.14%&ndash;3.76% non-fallback across 1,464 DEGs; prior sign flips</td></tr>
  </tbody>
</table>
</div>

<figure class="span-all">
  {_inline_svg("fig1_cellgemma_transfer_map")}
  <figcaption><strong>Figure 1.</strong> Transfer-boundary map and small-molecule noise-ceiling deficit across 12 Track 3A runs on <code>GSE272551</code> DEGs compared against static <code>mean_delta_global</code> baselines and empirical cross-plate split-half ceilings (<em>r</em><sub>SB</sub> = 0.959 Crisaborole, 0.925 PF-07038124).</figcaption>
</figure>

<h3>3.2 Small-Molecule Domain Shift, Noise Ceilings, and 2,048-Token Sensitivity</h3>
<p>Across all 12 primary Track 3A runs on <code>GSE272551</code> (<code>max_new_tokens=512</code>), zero pairs beat static <code>mean_delta_global</code> at <em>p</em> &lt; 0.05 (Table 2; Fig. 1B). Model-free cross-plate split-half analysis ruled out assay noise: whole-transcriptome reproducibility reached <em>r</em><sub>tot</sub> = +0.454 (<em>r</em><sub>SB</sub> = 0.624) for crisaborole and +0.442 (<em>r</em><sub>SB</sub> = 0.613) for PF-07038124, while DESeq2 DEG ceilings reached <em>r</em><sub>tot</sub> = +0.921 (<em>r</em><sub>SB</sub> = 0.959) and +0.860 (<em>r</em><sub>SB</sub> = 0.925), with cross-PDE4i DEG agreement <em>r</em> = +0.966 (584 DEGs). All four cancer-line decoders captured only &minus;10.4% to +8.9% of the ceiling, and off-target haloperidol matched or outperformed PDE4 inhibitors in 3/4 decoders.</p>
<p>To test directly whether Stage-1 truncation at 512 tokens explains this failure, we ran a 3-run 4&times;-budget sensitivity ablation on <code>tahoe</code> (<code>max_new_tokens=2048</code>, seed 42, unpadded <code>batch_size=1</code>; Table 2, bottom). Total emitted genes rose nearly 4&times; (247&ndash;255 &rarr; 940&ndash;999) and emitted DEG overlap rose 4&ndash;6&times; (2&ndash;6 &rarr; 12&ndash;24 DEGs), yet the verdict remained <strong>FAIL</strong>: balanced crisaborole moved from <em>r</em> = +0.051 (or +0.062 on its own 512-token prefix slice) to +0.057 (<em>p</em> = 0.363, +6.0% of ceiling), PF-07038124 remained negative at <em>r</em> = &minus;0.023 (<em>p</em> = 0.668, &minus;2.4%; own prefix &minus;0.072), and off-target haloperidol (<em>r</em> = +0.079, +8.2%, 24/254 DEGs; own prefix +0.070) still beat both active PDE4 inhibitors. Removing the Stage-2 550 truncation floor (<code>is_truncated=False</code>) left all three equally null (+0.060, &minus;0.048, +0.067; all <em>p</em> &ge; 0.286). Longer generation also triggered late-stage <code>midway_plus_tail</code> sign collapse on PF-07038124 (788+/155&minus;), causing residual sign concordance (19/24, 79.2%) to echo the 79.0% positive base rate of observed PF-07038124 DEGs (324/410) while correlation stayed null. In Gate 1B, <code>tahoe</code> also failed JAKi separation across PV CD8<sup>+</sup> T cells (AUROC 0.500, <em>g</em> = +0.04), lesional T cells (0.375), and lesional keratinocytes (0.396, hallucinating <code>+CD8A</code>/<code>+GZMB</code>).</p>

<div class="table-span">
<div class="tcap">Table 2. Full 12-run Track 3A small-molecule benchmark (<code>max_new_tokens=512</code>) and paired 2,048-token <code>tahoe</code> sensitivity check on <code>GSE272551</code> (5 &mu;M; ceilings <em>r</em><sub>SB</sub> = 0.959 crisaborole, 0.925 PF-07038124).</div>
<table>
  <thead><tr><th>Decoder (Budget)</th><th>Drug (5 &mu;M)</th><th>DEGs</th><th>CellGemma <em>r</em></th><th>95% Fisher-<em>z</em> CI</th><th>Prior <em>r</em></th><th>% <em>r</em><sub>SB</sub></th><th>Emit. DEGs</th><th>Stage-1 QC</th></tr></thead>
  <tbody>
    <tr><td><code>tahoe</code> (512)</td><td>Crisaborole</td><td>254</td><td>+0.051</td><td>[&minus;0.073, +0.173]</td><td>+0.026</td><td>+5.3%</td><td>2/254</td><td>125+/127&minus; (bal.)</td></tr>
    <tr><td><code>tahoe</code> (512)</td><td>PF-07038124</td><td>364</td><td>&minus;0.096</td><td>[&minus;0.197, +0.007]</td><td>&minus;0.160</td><td>&minus;10.4%</td><td>4/364</td><td>127+/128&minus; (bal.)</td></tr>
    <tr><td><code>tahoe</code> (512)</td><td>Haloperidol (neg)</td><td>254</td><td>+0.093</td><td>[&minus;0.031, +0.213]</td><td>+0.026</td><td>+9.7%</td><td>6/254</td><td>127+/120&minus; (bal.)</td></tr>
    <tr><td><code>l1000</code> (512)</td><td>Crisaborole</td><td>168</td><td>+0.027</td><td>[&minus;0.125, +0.178]</td><td>+0.001</td><td>+2.8%</td><td>3/168</td><td>111+/119&minus;</td></tr>
    <tr><td><code>l1000</code> (512)</td><td>PF-07038124</td><td>266</td><td>+0.034</td><td>[&minus;0.087, +0.154]</td><td>+0.060</td><td>+3.7%</td><td>2/266</td><td>95+/119&minus;</td></tr>
    <tr><td><code>l1000</code> (512)</td><td>Haloperidol (neg)</td><td>168</td><td>+0.037</td><td>[&minus;0.115, +0.187]</td><td>+0.001</td><td>+3.9%</td><td>5/168</td><td>117+/96&minus;</td></tr>
    <tr><td><code>emeraldbay</code> (512)</td><td>Crisaborole</td><td>254</td><td>+0.081</td><td>[&minus;0.043, +0.202]</td><td>&minus;0.006</td><td>+8.4%</td><td>3/254</td><td>126+/128&minus;</td></tr>
    <tr><td><code>emeraldbay</code> (512)</td><td>PF-07038124</td><td>365</td><td>&minus;0.011</td><td>[&minus;0.114, +0.091]</td><td>&minus;0.052</td><td>&minus;1.2%</td><td>5/365</td><td>126+/127&minus;</td></tr>
    <tr><td><code>emeraldbay</code> (512)</td><td>Haloperidol (neg)</td><td>254</td><td>+0.035</td><td>[&minus;0.089, +0.157]</td><td>&minus;0.006</td><td>+3.6%</td><td>5/254</td><td>127+/126&minus;</td></tr>
    <tr><td><code>sciplex</code>* (512)</td><td>Crisaborole</td><td>247</td><td>+0.085</td><td>[&minus;0.040, +0.208]</td><td>+0.064</td><td>+8.9%</td><td>5/247</td><td>39+/205&minus; (1-idx*)</td></tr>
    <tr><td><code>sciplex</code>* (512)</td><td>PF-07038124</td><td>353</td><td>&minus;0.045</td><td>[&minus;0.149, +0.059]</td><td>&minus;0.012</td><td>&minus;4.9%</td><td>3/353</td><td>123+/124&minus; (1-idx*)</td></tr>
    <tr><td><code>sciplex</code>* (512)</td><td>Haloperidol (neg)</td><td>247</td><td>+0.095</td><td>[&minus;0.030, +0.217]</td><td>+0.064</td><td>+9.9%</td><td>12/247</td><td>118+/120&minus; (1-idx*)</td></tr>
    <tr class="sep-row"><td><code>tahoe</code> (2,048 sens.)</td><td>Crisaborole</td><td>254</td><td>+0.057</td><td>[&minus;0.066, +0.179]</td><td>+0.026</td><td>+6.0%</td><td>12/254</td><td>500+/499&minus; (bal.)</td></tr>
    <tr><td><code>tahoe</code> (2,048 sens.)</td><td>PF-07038124</td><td>364</td><td>&minus;0.023</td><td>[&minus;0.125, +0.080]</td><td>&minus;0.160</td><td>&minus;2.4%</td><td>24/364</td><td>788+/155&minus; (collapse)</td></tr>
    <tr><td><code>tahoe</code> (2,048 sens.)</td><td>Haloperidol (neg)</td><td>254</td><td>+0.079</td><td>[&minus;0.045, +0.200]</td><td>+0.026</td><td>+8.2%</td><td>24/254</td><td>477+/463&minus; (bal.)</td></tr>
  </tbody>
</table>
</div>

<h3>3.3 Hardened PBMC Cytokine Calibration &amp; Multi-Seed Variance</h3>
<p>Because an individual 4-vs-3 test has discrete floor 1/C(7,4) = 0.0286, we hardened calibration across effect sizes, pooled independent decoders, and the 16-cytokine Axis 3A screen (Table 3; Fig. 2). Pooling standardized within-decoder scores tightened exact permutation significance to <em>p</em> = 3.33&times;10<sup>&minus;4</sup> (1/3,003, <em>g</em> = +7.44; <em>p</em> = 7.77&times;10<sup>&minus;5</sup> including clinically failed TNF), and the 16-cytokine panel hit <em>p</em> = 1.25&times;10<sup>&minus;4</sup> (1/8,008, <em>g</em> = +3.55). Conversely, 5-seed combinatorial rescues failed replication (<code>parse</code>: <code>IL22</code> <em>p</em> = 0.891, <code>IL4</code> <em>p</em> = 0.940, <code>IL1RN</code> <em>p</em> = 0.331 dual / 0.255 triple; <code>dong</code>: <code>IL1RN</code> <em>p</em> = 0.242, <code>IL4</code> <em>p</em> = 0.238, <code>IL10</code> <em>p</em> = 0.089) due to Stage-1 backbone bimodality; <code>dong</code> compressed triple-storm SD 2.70&times; (0.139 vs. 0.376, bootstrap 95% CI [1.16, 7.41], Brown-Forsythe <em>p</em> = 0.148).</p>

<div class="tcap">Table 3. Hardened small-sample PBMC cytokine calibration (<code>GSE231794</code>).</div>
<table>
  <thead><tr><th>Test (<code>IFN_JAK</code> LFC)</th><th><em>n</em></th><th><em>g</em></th><th>Gap</th><th>Exact <em>p</em> (Floor)</th></tr></thead>
  <tbody>
    <tr><td><code>parse</code> (Th1/ctrl)</td><td>4v3</td><td>+5.49</td><td>+0.613</td><td>0.0286 (1/35)</td></tr>
    <tr><td><code>dong</code> (Th1/ctrl)</td><td>4v3</td><td>+7.00</td><td>+0.346</td><td>0.0286 (1/35)</td></tr>
    <tr><td><strong>Pooled <em>z</em></strong></td><td>8v6</td><td><strong>+7.44</strong></td><td>+1.257<em>z</em></td><td><strong>3.33&times;10<sup>&minus;4</sup></strong> (1/3,003)</td></tr>
    <tr><td><strong>Pooled+TNF <em>z</em></strong></td><td>8v8</td><td><strong>+6.96</strong></td><td>+1.178<em>z</em></td><td><strong>7.77&times;10<sup>&minus;5</sup></strong> (1/12,870)</td></tr>
    <tr><td><strong>Axis 3A (<code>parse</code>)</strong></td><td>10v6</td><td><strong>+3.55</strong></td><td>+0.088</td><td><strong>1.25&times;10<sup>&minus;4</sup></strong> (1/8,008)</td></tr>
  </tbody>
</table>

<figure class="span-all">
  {_inline_svg("fig2_cellgemma_cytokine_hardened_stats")}
  <figcaption><strong>Figure 2.</strong> Hardened PBMC cytokine calibration (<strong>A</strong>) and 5-seed multi-cytokine stability (<strong>B</strong>) on <code>GSE231794</code>, illustrating non-overlapping gaps, pooled exact <em>p</em> = 3.33&times;10<sup>&minus;4</sup>, null combinatorial rescues, and <code>dong</code>'s 2.70&times; SD compression.</figcaption>
</figure>

<h3>3.4 Immunome Atlas, Sign-Collapse QC, &amp; 8-Donor Blunting</h3>
<p>Across 84 matched 6-lineage contrasts (168 runs, Track 4A), <code>parse</code> and <code>dong</code> agreed at <em>r</em> = 0.751 (95% CI [0.640, 0.832], <em>p</em> = 1.92&times;10<sup>&minus;16</sup>, 95.2% sign concordance; Fig. 3A). Stage-1 sign-collapse QC flagged 87/296 atlas runs (29.4%: 52/168 Track 4A, 35/128 Track 4B; Fig. 3B). Filtering to balanced pairs (<em>n</em> = 47) lifted concordance to <em>r</em> = 0.809 ([0.679, 0.889], <em>p</em> = 6.14&times;10<sup>&minus;12</sup>). Across 8 individual donors (Track 4B), <code>parse</code> showed CD8<sup>+</sup> IL15 &Delta;<em>S</em><sub>TRM</sub> ceiling blunting in vitiligo donors (<em>g</em> = &minus;4.26, exact perm <em>p</em> = 1/56 = 0.0179; Fig. 3C), while <code>dong</code> moved concordantly (&minus;0.031, <em>g</em> = &minus;0.36, one-sided exact perm <em>p</em> = 0.357, Welch <em>p</em> = 0.51) without reaching significance.</p>

<figure class="span-all">
  {_inline_svg("fig3_cellgemma_immunome_and_qc")}
  <figcaption><strong>Figure 3.</strong> Dual-decoder 6-lineage Immunome Atlas and Stage-1 sign-collapse QC (296 runs): cross-decoder correlation lifting 0.751 &rarr; 0.809 after QC (<strong>A</strong>), collapse modes (<strong>B</strong>), and 8-donor CD8<sup>+</sup> IL15 &Delta;<em>S</em><sub>TRM</sub> blunting (<strong>C</strong>).</figcaption>
</figure>

<h3>3.5 Silent Failure Modes Caught Only by Controls</h3>
<p>Two out-of-distribution failure mechanisms demonstrate why naive scoring without negative controls or prior decomposition misleads (Fig. 4):</p>
<ol>
  <li><strong>Lineage-regression false positives (<code>jurkat</code> CRISPRi):</strong> <code>KD:JAK1</code> (&minus;0.291) and <code>KD:STAT1</code> (&minus;0.191) appeared plausible alone, yet unexpressed skin-only controls with 0&ndash;40 baseline counts in CD8<sup>+</sup> T cells (<code>KRT14</code> &minus;0.190, <code>MITF</code> &minus;0.163, <code>EDNRB</code> &minus;0.114) produced identical cytotoxic drops (8 positive vs. 6 skin negatives: AUROC 0.479, CI [0.167, 0.792], <em>g</em> = 0.00, <em>p</em> = 0.575).</li>
  <li><strong>Non-fallback sparsity and prior sign flips (<code>tisch</code>):</strong> Across 1,464 PV CD8<sup>+</sup> DEGs, per-sample non-fallback rates spanned 0.14%&ndash;3.76% with 0/16 IFN/JAK hits. On Anti-PD-1 + Anti-CTLA-4 (38 emitted DEGs), Stage-1 sign concordance was 11/38 (28.9%, <em>p</em> = 0.0139), Stage-2 <code>res_vec</code> was 15/38 (39.5%), and total <code>pred-ctrl</code> was 16/38 (42.1%) vs. 17/38 (44.7%) for static <code>mean_shift</code> alone. On <code>NKG7</code>, Stage 1 emitted <code>-NKG7</code> and Stage 2 predicted <code>res_vec</code> = &minus;0.321, yet adding <code>mean_shift</code> = +0.434 flipped total <code>pred-ctrl</code> to +0.113.</li>
</ol>

<figure class="span-all">
  {_inline_svg("fig4_cellgemma_failure_mechanisms")}
  <figcaption><strong>Figure 4.</strong> Pre-registered control mechanisms catching silent errors: <code>jurkat</code> CRISPRi unexpressed skin negatives (<strong>A</strong>) and <code>tisch</code> three-way sign decomposition, <code>NKG7</code> prior-flip waterfall, and non-fallback sparsity (<strong>B</strong>).</figcaption>
</figure>

<h3>3.6 Vitiligo-Bench v1.0 External Submission Contract</h3>
<p>To make these four primary-tissue transfer gates reusable across virtual-cell architectures (<code>scGPT</code>, <code>Geneformer</code>, <code>STATE</code>, <code>UCE</code>, or fine-tuned perturbation decoders), we package the exact ground-truth DEGs, biological noise ceilings, negative-control panels, and locked decision rules into an offline, model-agnostic harness (<code>Vitiligo-Bench v1.0</code>; Table 4). External models emit one JSON file scored locally via <code>scripts/cellgemma/evaluate_submission.py</code>, stamping deterministic <code>submission_sha256</code> and <code>ground_truth_sha256</code> hashes alongside Fisher-<em>z</em> CIs, exact permutation <em>p</em>-values, and ceiling-normalized scores against zero-shift and static-prior baselines.</p>

<div class="tcap">Table 4. Locked pass gates and reference leaderboard in <code>Vitiligo-Bench v1.0</code>.</div>
<table>
  <thead><tr><th>Task</th><th>Locked Pass Gate</th><th>Ceiling / Reference</th></tr></thead>
  <tbody>
    <tr><td>T1: 3D Skin PDE4i (<code>GSE272551</code>)</td><td>Cov &ge;50%, mean <em>r</em> &ge;0.25, &ge;25% <em>r</em><sub>SB</sub>, &Delta;<sub>halo</sub> &ge;0.10</td><td>Ceil. 0.942; prior &minus;0.067; best <code>emeraldbay</code> +0.035 (FAIL)</td></tr>
    <tr><td>T2: PBMC Cytokines (<code>GSE231794</code>)</td><td>AUROC &ge;0.85, <em>g</em> &ge;1.50, perm <em>p</em> &lt;0.05</td><td>Null 0.500; <code>dong</code> <em>g</em>=+7.00, <code>parse</code> <em>g</em>=+5.49 (PASS)</td></tr>
    <tr><td>T3: CD8<sup>+</sup> CRISPRi Specificity</td><td>AUROC &ge;0.75 vs. skin &amp; all 10 negs, <em>p</em> &lt;0.05</td><td>Null 0.500; <code>jurkat</code> 0.479 vs. skin negs (FAIL)</td></tr>
    <tr><td>T4: 8-Donor IL15 Blunting</td><td>Direction PV &lt; HC, exact perm <em>p</em> &lt;0.05</td><td><code>parse</code> &minus;0.174 (<em>p</em>=0.0179, PASS); <code>dong</code> &minus;0.031 (FAIL)</td></tr>
  </tbody>
</table>

<h2>4 Discussion and Limitations</h2>
<p>Zero-shot <code>google/cellgemma-e4b</code> transfer succeeded cleanly only when both cell lineage and perturbation modality matched training (<code>parse</code>, <code>dong</code>), motivating four mandatory evaluation guardrails for primary-tissue foundation-model audits: (i) model-free split-half noise ceilings [12, 13]; (ii) unexpressed negative controls alongside static <code>mean_delta_global</code> baselines; (iii) Stage-1 sign-collapse QC and &ge;5-seed combinatorial testing; and (iv) separate reporting of Stage-1 sign, Stage-2 <code>res_vec</code>, total <code>pred-ctrl</code>, and non-fallback fraction. Together with our clinical context [14, 15], <code>Vitiligo-Bench v1.0</code> provides a standardized primary-tissue yardstick so future perturbation models must clear explicit noise ceilings and specificity traps before guiding translational prioritization [17].</p>
<p><strong>Limitations:</strong> (1) All 12 primary Track 3A runs reached <code>max_new_tokens=512</code> (applying an <code>eff_up</code>/<code>eff_dn</code> floor of 550); while our 4&times;-budget (2,048-token) <code>tahoe</code> sensitivity check confirmed that longer generation does not rescue transfer (crisaborole <em>r</em> = +0.057, PF-07038124 <em>r</em> = &minus;0.023, haloperidol <em>r</em> = +0.079), <code>tahoe</code> still truncated at 2,048 tokens and exhibited late-stage <code>midway_plus_tail</code> collapse on PF-07038124; (2) <code>sciplex</code> carries an unadjusted 1-index gene offset (<code>FAIL*</code>; excluding it still leaves 0/3 un-caveated decoders passing); (3) Track 3C <code>tisch</code> used <em>n</em> = 1 (seed 42) and multi-seed variance used <em>N</em> = 5; (4) every prediction sits strictly below <code>perturbation_in_vitro</code>.</p>

<h2>Funding &amp; Competing Interests</h2>
<p>No external funding; no competing interests. Exclusively public, de-identified NCBI GEO cohorts were analyzed; IRB approval was not required.</p>

<h2>References</h2>
<ol class="refs">
{ref_html}
</ol>
</div>
</body>
</html>
"""
    return html


def main() -> None:
    assert TEX_PATH.is_file(), f"Missing {TEX_PATH}"
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={OUT_PDF}",
            f"file://{OUT_HTML.resolve()}",
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    reader = PdfReader(str(OUT_PDF))
    n_pages = len(reader.pages)
    print(f"Wrote {OUT_PDF} ({OUT_PDF.stat().st_size:,} bytes, {n_pages} pages)")
    if n_pages > 9:
        raise SystemExit(f"ISMB 2027 hard limit exceeded: {n_pages} > 9 pages!")
    print(f"PASS: strictly within ISMB/ECCB 2027 9-page limit ({n_pages}/9 pages)")


if __name__ == "__main__":
    main()
