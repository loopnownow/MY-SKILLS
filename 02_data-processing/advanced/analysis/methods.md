# Lab statistics deltas (02 advanced)

House statistics policy only. The general statistics knowledge was moved to the base fine-id
references on 2026-12-09; do not re-grow a handbook here.

**General knowledge (base):**

- analysis planning / leakage order / metric minima → `02_data-processing/base/stats-analysis/references/analysis-plan.md`
- test selection → `02_data-processing/base/stats-analysis/references/test_selection_guide.md`
- diagnostic accuracy → `02_data-processing/base/stats-analysis/references/diagnostic-accuracy.md`
- survival → `02_data-processing/base/stats-analysis/references/survival-analysis.md`
- agreement / MRMC → `02_data-processing/base/stats-analysis/references/agreement-mrmc.md`
- high-dimensional / omics → `02_data-processing/base/stats-analysis/references/high-dimensional.md`
- discrimination / calibration / DCA → `02_data-processing/base/model-evaluation/references/discrimination-calibration-utility.md`
- sample-size methods → `02_data-processing/base/calc-sample-size/references/sample-size-methods.md`

**House implementation SSOT:** `02_data-processing/advanced/analysis/pipeline.md`. The rows below
are the lab truths a writer must not contradict; `pipeline.md` carries the operative detail and
the live-module table. Do not re-state a different runner, default, or cut-point source than
`pipeline.md`.

## House truths (writer-facing)

| Lab truth | Consequence for prose |
|---|---|
| Version SSOT is `{code_modules}\__init__.py` `__version__` | Never restate a different pipeline version here |
| AUC 95% CI = 1000-replicate bootstrap (`_boot_auc_ci`) | Do not quote a DeLong analytic interval as the lab CI |
| DeLong = paired model-comparison **p** (Sun & Xu 2014 midranks) | Report it as a p; it is not the AUC CI |
| `VAL_MODE` = `lock_threshold` (default) / `apply_formula` / `refit`; features never re-selected | Report refit / recalibration as model update, never as independent validation |
| `DO_COX = False` (default); optional univariable Cox uses `statsmodels` `PHReg`, Breslow | Never write lifelines / `CoxPHFitter` as the lab runner; multimodal Cox is not implemented |
| Hosmer-Lemeshow: quantile bins, df = G−2, written to the results table, not drawn | Never show HL as the figure or as the sole calibration claim |
| Radiomics reproducibility filter: ICC(A,1) ≥ 0.75 | Do not write an unspecified "ICC > 0.75" |
| Nested CV and multivariate Cox are **not implemented**; habitat-tree `LassoCV` ≠ paper primary | Never claim nested CV; never quote habitat-tree coefficients as the result |
| Survival group cut = **train-median** (not outcome-optimised) | Do not describe an optimal Youden cut on the same cohort |
| Primary model = **Combined** (RadScore is a component) | Nomogram and headline model are Combined |
| DCA runs from `modules.pipeline`, not `dcurves` / R `rmda` | Numbers must come from the landed results artifact |
| LASSO = StratifiedKFold AUC path on **TRAIN only** | Do not describe selection on the full cohort |

## Threshold doctrine

Never tune the cut on the test set to maximise accuracy. `pipeline.md` § Test-set scoring is how
the lab implements that; the generic rule is in the base model-evaluation reference.

## Red lines

- Do not vendor `{code_root}` Python into this skill.
- Do not restate a lab default that contradicts `pipeline.md`.
- Do not copy general statistics text back into this page; add it to the base reference instead.
