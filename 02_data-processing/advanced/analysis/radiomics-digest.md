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

## code drift (open; needs owner naming)

`pipeline.md` states the lab policy **`ROC_PLOT_FEATURES = false` / `ROC_PLOT_SCORE_CURVES = true`**
(no per-feature curves; draw score curves), but the module gold default still ships
`ROC_PLOT_FEATURES = true` / `ROC_PLOT_SCORE_CURVES = false`. Until `{code_modules}` defaults or a
project ini are changed under a separate owner naming, new/uncorrected runs may still plot feature
curves. Agent behavior: follow the lab policy in `pipeline.md` for ROC packs; do **not** adopt the
stale module default as if it were the standing rule. Changing `{code_modules}` itself needs 城城's
personal approval with a detailed item list first (hard rule: `{RULES}/zones/zone-projects.md`).

## cautions

- `TRAIN_RATIO = 1.0` is apparent performance on all data, not internal train/test validation — never
  write it up as validation.
- Do not change outcome / inclusion / cutoff / covariates / missingness "to make it run".
- After an exclusion list fires, re-check denominators (n drops in lockstep).
- Algorithm library is `{CODES}` (not under `base/radiomics/`); do not vendor `{code_modules}` Python here.
