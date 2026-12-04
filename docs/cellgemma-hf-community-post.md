# Draft Discussion Post for `google/cellgemma-e4b` Community Tab

*(Copy-paste ready for `https://huggingface.co/google/cellgemma-e4b/discussions` — strictly factual, pre-registered, zero hype.)*

---

**Title:** Pre-registered 8-decoder domain-shift & multi-seed robustness benchmark of `google/cellgemma-e4b` on primary human vitiligo cohorts

Hi CellGemma team and community — thank you for open-sourcing `google/cellgemma-e4b` under Apache 2.0!

We ran a 5-stage series of **pre-registered, reproducible evaluations** of `google/cellgemma-e4b` (on Apple M3 Pro MPS, `bfloat16`, exact prompt template + Stage-2 `ExpressionDecoder`s) covering **8 of the 13 pretrained decoders** (`parse`, `dong`, `tahoe`, `l1000`, `emeraldbay`, `sciplex`, `jurkat`, `tisch`) across three primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`) to map empirically **where zero-shot transfer holds, where assay/lineage mismatch breaks down, and where multi-cytokine combinatorial prompts exhibit stochastic mode-switching**.

### Summary Across All 8 Benchmarked Decoders (Gates 1–3, V3–V5)

All code, pre-registrations, and raw scored runs (a unified **219-row `default` split** plus 13 specialized configs) are open in [`re-cep/vitiligo-cellgemma-benchmark`](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark) and our static Space [`re-cep/vitiligo-curative-discovery#combinations-cytokines`](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#combinations-cytokines).

| Modality & Decoder | Assay / Lineage Match | Pre-Registered Verdict | Measured Result |
|---|---|---|---|
| **Sanity (`tahoe` Panobinostat, A549)** | In-distribution | **PASS** | `249 up / 256 down`; reproduced 7/8 canonical HDACi markers (`+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`) |
| **All 4 Small-Molecule Decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex` → `GSE272551` 3D pigmented skin)** | Out-of-distribution (cancer lines → primary skin) | **FAIL (0 of 4 decoders)** (Gate 1 & Gate 3A) | Crisaborole $r = +0.051$ (`tahoe`), $+0.027$ (`l1000`), $+0.081$ (`emeraldbay`), $+0.085$ (`sciplex`) ($p = 0.18\text{--}0.73$); `PF-07038124` $r = -0.096$ to $+0.034$; `tahoe` JAKi AUROC `0.354–0.562` |
| **T-cell CRISPRi (`jurkat` → primary CD8⁺ T cells)** | Partial mismatch (CD4⁺ Jurkat → primary CD8⁺) | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479`. Unexpressed skin controls (`KRT14` 0 counts, `EDNRB` 2 counts, `MITF` 40 counts) still downregulated `PRF1`/`NKG7`/`GZMB` (baseline regression toward Jurkat); exploratory target rankings withheld |
| **Clinical TME Therapies (`tisch` → healthy primary CD8⁺ T cells)** | Out-of-distribution (TME → peripheral blood) | **FAIL / Non-Transfer** (Gate 3C) | `0/16` IFN/JAK hits across `Anti-PD-1`, `Anti-PD-1 + Anti-CTLA-4`, `Chemotherapy`, `Cisplatin`; PV CD8⁺ concordance $r = +0.021$ to $-0.096$ |
| **Single PBMC Cytokines (`parse` → primary human PBMCs)** | **Exact in-distribution match** | **PASS** (Gate 2A & V3 Axis 3A) | **AUROC `1.000`** ($p = 0.0286$) on both `IFN_JAK_MODULE` (`+1.052` vs. `+0.171`) and sealed $S_{\text{TRM}}$ (`+0.131` vs. `+0.010`); clinical negatives `IL17A` (`+0.041`) and `TNF` (`-0.057`, `0/16`) ranked at bottom; mapped $\gamma_c$ (`IL15`/`IL2`/`IL7`/`IL21`) and `TYK2` (`IL12A/B`/`IL27`/`IFNA2`/`IFNB1`) escape axes |
| **Single & Combinatorial PBMC Cytokines (`dong` → primary human PBMCs, 5 seeds)** | **Exact in-distribution match** | **Calibration PASS; 2.7× Lower Var (`D1`); `D4 SPECIFIC`** (Gate 3B) | **AUROC `1.000`** ($p = 0.0286$) on calibration (`IFNG+IL15 +0.806` [14/16 hits] vs. `IL4 +0.264 [-IRF1, +SOCS1]`, `IL13 +0.262`, `TGFB1 +0.327`). Cut storm baseline SD in half (`0.038` vs. `0.078`) and cut triple-storm `IFNG+IL15+IL1B+IL1RN` SD **`2.7×`** (`0.139` vs. `0.376`, `0/5` cytotoxic). Stage-1 bimodal switching on opposing `IL1RN` still persisted (`2/5` suppressed vs. `3/5` storm, `-9.6%`, $p=0.242$); `IL10` `-7.3%` ($p=0.089$) |
| **3–4 Cytokine Combinatorial Rescues (`parse`, 5 seeds × 8 arms)** | Combinatorially OOD (`\n\n`-joined opposing cytokines) | **H1–H3 FAIL; H4 SPECIFIC** (Audit V4) | Single-seed (`seed=42`) rescues for `IL22` (`-18.3%`) and `IL4` (`-15.8%`) collapsed to null across 5 seeds (`+0.8%` $p=0.89$; `-0.3%` $p=0.94$). `IL1RN` showed bimodal switching (`3/5` suppressed, `2/5` storm, `-8.0%`, $p=0.331$; triple-storm `-17.8%`, $p=0.255$). Co-stimulating storms (`IFNG+IL15+IL1B` `+1.255±0.030`; `IFNG+IL15+IL7` `+1.247±0.042`) replicated tightly (`H4 SPECIFIC`) |

### Practical Takeaways for Other Bio Teams Using CellGemma

1. **In-distribution human PBMC cytokine stimulation works remarkably well across BOTH `parse` AND `dong`:** Exact baseline matching (`GSE231794` PBMCs) produced independent `AUROC 1.000` separation in both decoders and clean negative calibration against failed clinical targets (`IL17A`, `TNF`).
2. **Use `dong` alongside `parse` — and always run multi-seed ensembles ($N \ge 5$) for opposing multi-cytokine prompts at `T = 0.7`:** `dong` cuts combinatorial variance `2.0–2.7×` vs. `parse` and eliminates cytotoxic outlier draws (`0/5`), but opposing-cytokine bimodality (`IL1RN` against `IFNG+IL15`) persists in both decoders because it originates in the shared Stage-1 8B Gemma-4 backbone.
3. **0 of 4 pretrained small-molecule decoders (`tahoe`, `l1000`, `emeraldbay`, `sciplex`) transfer zero-shot to primary pigmented human skin (`GSE272551`):** Uniformly near-zero `r` (`-0.096` to `+0.085`), while A549 Panobinostat passes cleanly (`7/8`). Likewise, cross-lineage CRISPRi (`jurkat` → primary CD8⁺) requires unexpressed-gene negative controls (`KRT14`, `EDNRB`), and `tisch` requires tumor-infiltrating rather than peripheral blood baselines.
4. **Community question:** Are there plans or community efforts to train an open primary-keratinocyte/melanocyte or primary-PBMC small-molecule `ExpressionDecoder`? We have locked, held-out human skin drug ground truth (`GSE272551`) ready to benchmark any community decoder immediately.

Links:
- Dataset (`default` unified 219-row split + 13 specialized configs across 8 decoders): https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark
- Interactive Space: https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#combinations-cytokines
- Code & Pre-registrations: https://github.com/recepsirin/vitiligo-initiative
