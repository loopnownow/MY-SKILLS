# radiomics — thin standing digest

House deltas for the radiomics / clinical / Combined modeling funnels. Cap stays
`02_data-processing/base/radiomics`. Lab number SSOT: `pipeline.md`; generic knowledge in the base
`02_data-processing/base/radiomics/references/` funnels and
`02_data-processing/base/stats-analysis/references/high-dimensional.md`.

## elements (writer-facing lab truths)

- **ICC:** radiomics keep if **ICC(A,1) ≥ 0.75** (intra & inter). Unspecified ICC model is not the lab.
- **Redundancy filter (optional, state it):** radiomics counterpart filter by `|r|` at a pre-specified
  cutoff (lab default `RAD_COR_CUTOFF = 0.95`), greedily dropping the lower-variance member of each
  surviving pair; it is a **second** filter after ICC, not a substitute. If the cutoff differs from the
  lab default, write the number in Methods.
- **Feature source semantics (owner-stated):** `fbn_32` = MRI-only features, `fbs_16` = CT-only,
  `both` = modality-agnostic features. Never relabel one for another.
- **LASSO = StratifiedKFold AUC path on TRAIN only**; lambda by CV AUC on the training set (do not write
  it as nested CV). Nested CV and multivariate Cox are *not implemented* — name them that way.
- **DeLong = paired model-comparison p**, not the CI; AUC 95% CI = 1000-replicate bootstrap.
- **Primary model = Combined;** RadScore is a component, not the headline.
- **Formal ROC = RadScore** score curves (+ Combined / named clinical comparators), not per-feature curves.

## code drift (closed 2026-12-11)

The ROC default pair used to contradict the lab policy. Fixed at the source (t20261211a, version SSOT
`{code_modules}\__init__.py`): module defaults ship **`ROC_PLOT_FEATURES = false` / `ROC_PLOT_SCORE_CURVES = true`**, matching
`pipeline.md` "Formal ROC curves (lab default)", and the module `getattr` fallbacks, console help text, and
`test_console_ui_round2` assertions were flipped with it. New runs now draw score curves (Clinical /
RadScore / block scores) and no per-feature curves by default.

A project whose `ref/settings.ini` still pins the old pair (`ROC_PLOT_FEATURES = true`) keeps drawing
per-feature curves — that is that project's explicit setting, not a stale default. Do not "fix" a
landed project's ini to make a figure change; re-running a landed project needs the owner's naming.

## cautions

- `TRAIN_RATIO = 1.0` is apparent performance on all data, not internal train/test validation — never
  write it up as validation.
- Do not change outcome / inclusion / cutoff / covariates / missingness "to make it run".
- After an exclusion list fires, re-check denominators (n drops in lockstep).
- Algorithm library is `{CODES}` (not under `base/radiomics/`); do not vendor `{code_modules}` Python here.
