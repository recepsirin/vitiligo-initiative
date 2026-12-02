# Draft Discussion Post for `google/cellgemma-e4b` Community Tab

*(Copy-paste ready for `https://huggingface.co/google/cellgemma-e4b/discussions` — strictly factual, pre-registered, zero hype.)*

---

**Title:** Pre-registered domain-shift & multi-seed robustness benchmark of `google/cellgemma-e4b` on primary human vitiligo cohorts

Hi CellGemma team and community — thank you for open-sourcing `google/cellgemma-e4b` under Apache 2.0!

We ran a 4-stage series of **pre-registered, reproducible evaluations** of `google/cellgemma-e4b` (on Apple M3 Pro MPS, `bfloat16`, exact prompt template + Stage-2 `ExpressionDecoder`s) across three primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`) to map empirically **where zero-shot transfer holds, where assay/lineage mismatch breaks down, and where multi-cytokine combinatorial prompts exhibit stochastic mode-switching**.

### Summary of Pre-Registered Benchmarks (Gates 1–4)

All code, pre-registrations, and raw scored runs (including all 40 multi-seed draws) are open in [`re-cep/vitiligo-cellgemma-benchmark`](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark) and our static Space [`re-cep/vitiligo-curative-discovery#combinations-cytokines`](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#combinations-cytokines).

| Modality & Decoder | Assay / Lineage Match | Pre-Registered Verdict | Measured Result |
|---|---|---|---|
| **Sanity (`tahoe` Panobinostat, A549)** | In-distribution | **PASS** | `249 up / 256 down`; reproduced 7/8 canonical HDACi markers (`+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`) |
| **Small molecules (`tahoe` → primary skin & T cells)** | Out-of-distribution | **FAIL** (Gate 1) | `GSE272551` 3D skin+melanocytes Crisaborole $r = +0.051$ ($p = 0.42$ vs. mean-shift $+0.026$); JAKi vs. off-target KG hubs AUROC `0.354–0.562` across `GSE231794` & `GSE203262` |
| **T-cell CRISPRi (`jurkat` → primary CD8⁺ T cells)** | Partial mismatch (CD4⁺ Jurkat → primary CD8⁺) | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479`. Unexpressed skin controls (`KRT14` 0 counts, `EDNRB` 2 counts, `MITF` 40 counts) still downregulated `PRF1`/`NKG7`/`GZMB` (baseline regression toward Jurkat); exploratory target rankings withheld |
| **Single PBMC Cytokines (`parse` → primary human PBMCs)** | **Exact in-distribution match** | **PASS** (Gate 2A & V3 Axis 3A) | **AUROC `1.000`** ($p = 0.0286$) on both `IFN_JAK_MODULE` (`+1.052` vs. `+0.171`) and sealed $S_{\text{TRM}}$ (`+0.131` vs. `+0.010`); clinical negatives `IL17A` (`+0.041`) and `TNF` (`-0.057`, `0/16`) ranked at bottom; mapped $\gamma_c$ (`IL15`/`IL2`/`IL7`/`IL21`) and `TYK2` (`IL12A/B`/`IL27`/`IFNA2`/`IFNB1`) escape axes |
| **3–4 Cytokine Combinatorial Rescues (`parse`, 5 seeds × 8 arms)** | Combinatorially OOD (`\n\n`-joined opposing cytokines) | **H1–H3 FAIL; H4 SPECIFIC** (Audit V4) | Single-seed (`seed=42`) rescues for `IL22` (`-18.3%`) and `IL4` (`-15.8%`) collapsed to null across 5 seeds (`+0.8%` $p=0.89$; `-0.3%` $p=0.94$). `IL1RN` showed **bimodal trajectory switching** (`3/5` suppressed seeds `+0.95–0.99`, `2/5` full-storm seeds `+1.29–1.30`, mean `-8.0%`, $p=0.331$; triple-storm `IFNG+IL15+IL1B+IL1RN` mean `-17.8%`, $p=0.255$). By contrast, co-stimulating storms (`IFNG+IL15+IL1B` `+1.255±0.030`; `IFNG+IL15+IL7` `+1.247±0.042`) was tightly reproducible (`H4 SPECIFIC`) |

### Practical Takeaways for Other Bio Teams Using CellGemma

1. **In-distribution single-cytokine PBMC stimulation (`decoders/parse/`) works remarkably well:** Exact baseline matching (`GSE231794` PBMCs) produced `AUROC 1.000` separation and clean negative calibration against failed clinical targets (`IL17A`, `TNF`).
2. **Always run multi-seed ensembles ($N \ge 5$) for concatenated multi-cytokine prompts at `T = 0.7`:** Because Parse 10M trains on single cytokines, concatenating opposing cytokines (`IFNG+IL15+IL1RN`) induces bimodal autoregressive attractor switching across seeds, creating strong single-seed winner's curse if evaluated at `N = 1`.
3. **Always include unexpressed-gene negative controls for cross-lineage CRISPRi:** Feeding high-cytotoxicity primary CD8⁺ T cells into `decoders/jurkat/` produced a baseline-regression confounder that only unexpressed negative controls (`KRT14`, `EDNRB`) caught.
4. **Community question:** Are there plans or community efforts to train an open primary-keratinocyte or primary-PBMC small-molecule `ExpressionDecoder`, or multi-cytokine combinatorial fine-tuning data? We would love to benchmark one against held-out human skin drug datasets like `GSE272551`.

Links:
- Dataset (9 splits including all 40 multi-seed draws): https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark
- Interactive Space: https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#combinations-cytokines
- Code & Pre-registrations: https://github.com/recepsirin/vitiligo-initiative
