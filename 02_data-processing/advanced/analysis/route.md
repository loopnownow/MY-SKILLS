# 02_data-processing advanced route -- top layer

## Top-layer flow (2026-10-30 rebind)

1. **base thin first pass** stats/figures fine-IDs (`stats-analysis`, `calc-sample-size`, `model-evaluation`, `draw-flowchart`, `plot-figures`, ...): contracts only, pack data beside them
2. **00 QC** (G-FACT / G-STATS; score, cite the advanced anchor)
3. **02 advanced revise loop** -- lab pipeline / report-checks / figures (the house method lives here); may re-trigger a base fine id when 00 says needed -> re-gate at 00

Fine IDs for stats-analysis / figures are **not** renamed.

Algorithm library entity = `{CODES}` (`GitHub\MY-CODES`). Do **not** split the `modules` package out of that tree (`{code_modules}` stays inside `{CODES}`). Not under `base\stats-analysis`.

**Number conflict:** `Results*.html` wins over a companion `.xlsx`. Flag both loci; the workbook does not override the HTML. Detail: `console-ui.md` §6.


## Standing thin digests (2026-10-24)

Stats fine-IDs (norms / hard constraints / path pointers only; detail stays in methods/pipeline):

- `stats-analysis` → `stats-analysis-digest.md` (Table 1 / DeLong-as-p / type-inference)
- `model-evaluation` → `model-evaluation-digest.md` (panel order / VIF scope / leakage)
- `calc-sample-size` → `calc-sample-size-digest.md` (ban a-priori-not-performed / no derivation-as-results)
- `radiomics` → `radiomics-digest.md` (ICC / redundancy filter / feature-source semantics / ROC drift)

Figure digests (already wired from `figures.md`): `draw-flowchart-digest.md`, `plot-figures-digest.md`.


## Advanced load order

1. General statistics knowledge -> `02_data-processing/base/stats-analysis/references/` and
   `02_data-processing/base/model-evaluation/references/`; lab deltas -> `methods.md`
   (index: `module-notes.md`)
2. Already-reported numbers / polish checks -> `02_data-processing/qc/report-checks.md`
3. Pipeline implementation rules -> `pipeline.md`
4. Console UI / results HTML -> `console-ui.md`
5. Figures (palette + claim plan) -> `figures.md`
6. Cooperation -> `handoff.md`
