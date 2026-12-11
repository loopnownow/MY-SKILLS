---
name: "radiomics"
domain: "02_data-processing"
trigger: ["radiomics", "影像组学", "LASSO", "RadScore", "组学特征筛选", "ICC", "delta-radiomics", "特征源", "fbn_32", "fbs_16"]
inputs: ["rad_feature_matrix", "group_0_1", "outcome_type", "icc_table_optional"]
outputs: ["radscore", "selected_features", "table2", "val_mode_report"]
tools: ["decision_tree"]
quality_control: "patient-level split + train-only selection + no nested-CV claim"
owner: "02_data-processing/base/radiomics/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Radiomics modeling funnel (feature selection → RadScore → validation)

Contract only for `radiomics`: scope, bans, phase names, pointers. The house working
method and the number SSOT live in `02_data-processing/advanced/analysis/pipeline.md`;
house deltas in `02_data-processing/advanced/analysis/radiomics-digest.md`. The three
funnel decision trees (radiomics / clinical / combined) live in `references/` beside this file.

This pack teaches the **feature-selection → score → validation** path for a radiomics
matrix. It does **not** teach imaging I/O / registration / ROI QC (use `preprocess-imaging`),
calibration / DCA / external-validation mechanics (use `model-evaluation`), generic test
selection / assumption checks (use `stats-analysis`), or sample size / EPV (use `calc-sample-size`).

## Scope

- Select features from a patient-level radiomics matrix without leaking the test set,
  build a **RadScore**, and validate it under the lab `VAL_MODE` contract.
- Own the radiomics funnel directly; host the clinical-selection funnel and the
  Combined/nomogram funnel as shared pipeline phases (their owners stay
  `stats-analysis` for clinical selection, `model-evaluation` for calibration/DCA/external).

## Hard gates (do not soften)

- **No nested CV.** LASSO is a StratifiedKFold **AUC path on TRAIN only**; never relabel
  train-only selection as nested CV. Nested CV and multivariate Cox are *not implemented* —
  name them that way, never write them as what the lab ran.
- **Fold-local preprocess.** Imputation, z-score, NZV, correlation filter, and AUC
  prefilter are fit **inside each fold on the fold-train** and applied to fold-val.
- **Patient-level split**, no patient spanning folds.
- **No re-selection on the test set.** Features stay locked; only the `VAL_MODE` contract
  decides threshold/refit.
- **Primary model = Combined** (RadScore is a component), never the LASSO model.
- DeLong = paired comparison **p**, not the CI; AUC 95% CI = 1000-replicate bootstrap.
- Formal ROC shows **RadScore** score curves (+ Combined / named comparators), not per-feature curves.
- Feature-source tokens: `fbn_32` = MRI-only, `fbs_16` = CT-only, `both` = modality-agnostic.

## Open these files

| File | Open when |
|---|---|
| [references/radiomics-funnel.md](references/radiomics-funnel.md) | Running radiomics feature selection / RadScore |
| [references/clinical-funnel.md](references/clinical-funnel.md) | Clinical feature selection / Clinical score |
| [references/combined-funnel.md](references/combined-funnel.md) | Combined model / nomogram assembly |
| [`../stats-analysis/references/high-dimensional.md`](../stats-analysis/references/high-dimensional.md) | Features ≫ samples: multiplicity, optimism, leakage, batch effects |

## Handoffs

- Imaging I/O / registration / ROI·mask QC / delta-habitat recipe → `preprocess-imaging`
- Calibration / DCA / external validation mechanics → `model-evaluation`
- Test selection / assumptions / Bayesian → `stats-analysis`
- n / power / Riley / EPV → `calc-sample-size`
- Missing values at analysis time → `../clean-data/impute/` (impute and record; ask if large-area)
