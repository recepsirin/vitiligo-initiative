# Draft Discussion Post for `google/cellgemma-e4b` Community Tab

*(Copy-paste ready for `https://huggingface.co/google/cellgemma-e4b/discussions` — strictly factual, pre-registered, zero hype.)*

---

**Title:** Pre-registered domain-shift benchmark of `google/cellgemma-e4b` on primary human vitiligo cohorts (small molecules vs. CRISPRi vs. PBMC cytokines)

Hi CellGemma team and community — thank you for open-sourcing `google/cellgemma-e4b` under Apache 2.0!

We ran a series of **pre-registered, reproducible evaluations** of `google/cellgemma-e4b` (on Apple M3 Pro MPS, `bfloat16`, exact prompt template + Stage-2 `ExpressionDecoder`s) across three primary human vitiligo cohorts (`GSE272551`, `GSE231794`, `GSE203262`) to map empirically **where zero-shot transfer holds and where assay/lineage mismatch breaks down**.

### Summary of Pre-Registered Benchmarks

All code, pre-registrations, and raw scored runs are open in [`re-cep/vitiligo-cellgemma-benchmark`](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark) and our static Space [`re-cep/vitiligo-curative-discovery#methods-architecture`](https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#methods-architecture).

| Modality & Decoder | Assay / Lineage Match | Pre-Registered Verdict | Measured Result |
|---|---|---|---|
| **Sanity (`tahoe` Panobinostat, A549)** | In-distribution | **PASS** | `249 up / 256 down`; reproduced 7/8 canonical HDACi markers (`+H3-3B`, `+H1-0`, `+HSPA5`, `+CALR`, `+H1-2`, `+H1-4`, `-MDM2`) |
| **Small molecules (`tahoe` → primary skin & T cells)** | Out-of-distribution | **FAIL** (Gate 1) | `GSE272551` 3D skin+melanocytes Crisaborole $r = +0.051$ ($p = 0.42$ vs. mean-shift $+0.026$); JAKi vs. off-target KG hubs AUROC `0.354–0.562` across `GSE231794` & `GSE203262` |
| **T-cell CRISPRi (`jurkat` → primary CD8⁺ T cells)** | Partial mismatch (CD4⁺ Jurkat → primary CD8⁺) | **FAIL** (Gate 2B) | Pos vs. skin-only neg AUROC `0.479`. Unexpressed skin controls (`KRT14` 0 counts, `EDNRB` 2 counts, `MITF` 40 counts) still downregulated `PRF1`/`NKG7`/`GZMB` (baseline regression toward Jurkat); exploratory target rankings withheld |
| **PBMC Cytokines (`parse` → primary human PBMCs)** | **Exact in-distribution match** | **PASS** (Gate 2A) | **AUROC `1.000`** ($p = 0.0286$) separating Th1/vitiligo drivers (`IFNG`, `IL15`, `IFNG+IL15`, `IFNB1`) from Th2/reg controls (`IL4`, `IL13`, `TGFB1`) on both `IFN_JAK_MODULE` (`+1.052` vs. `+0.171`) and our sealed $S_{\text{TRM}}$ relapse score (`+0.131` vs. `+0.010`) |

### Follow-Up Combinatorial Cytokine Screen (`decoders/parse/`, Screen V3)

Staying strictly inside the passing `parse` PBMC modality, we screened 16 candidate escape drivers and 10 combinatorial **`IFNG + IL15 + X`** storm rescues on `GSE231794` human PBMCs (triangulated with 105-biopsy lesional skin `GSE311770`, scRNA-seq `GSE298871`, and GWAS):

- **Negative clinical calibration held:** `IL17A` (`+0.041`) and `TNF` (`-0.057`, `0/16` hits) ranked at the bottom (matching clinical trial failures of anti-IL-17A and anti-TNF in vitiligo).
- **Redundant escape drivers:** All four $\gamma_c$-chain cytokines (`IL15 +1.04`, `IL2 +0.77`, `IL7 +0.67`, `IL21 +0.36`) and `TYK2`-axis Th1 inducers (`IL12A +1.28`, `IL27 +0.96`, `IFNB1 +0.88`, `IFNA2 +0.85`, `IL12B +0.84`) independently activated the IFN-γ/JAK module.
- **Top combinatorial rescue of `IFNG + IL15`:** Adding **`IL1RN`** (IL-1 receptor antagonist / anakinra) cut the `IFNG + IL15` IFN/JAK storm by **`-25.0%`** (`-0.316 LFC`, dropping `+CXCL11`, `+IDO1`, `+ISG15` and downregulating `-S100A9`, `-CCL3`, `-CCL4`) and reduced $\Delta S_{\text{TRM}}$ by **`-33%`**, converging with `35.1×` Langerhans-cell `IL1B` enrichment in vitiligo skin and the `NLRP1` GWAS locus.

### Practical Takeaways for Other Bio Teams Using CellGemma
1. **Assay/lineage matching matters enormously:** When the baseline cell type matches the decoder's training assay (`parse` PBMCs → `GSE231794` PBMCs), CellGemma's biological specificity — including 3-way combinatorial cytokine prompts (`IFNG+IL15+X`) — is strikingly strong.
2. **Always include unexpressed-gene negative controls for cross-lineage CRISPRi:** Feeding high-cytotoxicity primary CD8⁺ T cells into `decoders/jurkat/` produced a strong baseline-regression confounder that only unexpressed negative controls (`KRT14`, `EDNRB`) caught.
3. **Community question:** Are there plans or community efforts to train an open primary-keratinocyte or primary-PBMC small-molecule `ExpressionDecoder`? We would love to benchmark one against held-out human skin drug datasets like `GSE272551`.

Links:
- Dataset: https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark
- Interactive Space: https://huggingface.co/spaces/re-cep/vitiligo-curative-discovery#methods-architecture
- Code & Pre-registrations: https://github.com/recepsirin/vitiligo-initiative
