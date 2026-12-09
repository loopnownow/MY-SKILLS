# Analysis plan — first questions, task routing, leakage order

General analysis-planning protocol. It does not restate test mechanics
([test_selection_guide.md](test_selection_guide.md)), diagnostic-accuracy numbers
([diagnostic-accuracy.md](diagnostic-accuracy.md)), survival/agreement/high-dimensional detail
([survival-analysis.md](survival-analysis.md), [agreement-mrmc.md](agreement-mrmc.md),
[high-dimensional.md](high-dimensional.md)), or model evaluation
(`02_data-processing/base/model-evaluation/`).

## First questions

- Is the task diagnosis, subtyping, staging, prognosis, recurrence, treatment response,
  segmentation, or detection?
- Is the analysis unit patient, lesion, slice, scan, time point, or patch?
- What are sample size, positive/negative counts, events, censoring rate, and follow-up time?
- How are train / validation / test / external validation split? Patient-level and center-level?
- Inside which dataset did feature selection, scaling, imputation, ComBat, and threshold choice run?
- Which models: clinical, radiomics, deep learning, combined?
- What are the primary metrics and the prespecified primary endpoint?
- Are calibration, DCA, CIs, sensitivity analyses, and subgroups present?

## Study type → analysis route

| Task | Core model families | Main metrics | Must check |
|---|---|---|---|
| Binary classification | logistic regression, SVM, RF, XGBoost, neural net | AUC, sensitivity, specificity, PPV, NPV, calibration, DCA | threshold selection and leakage |
| Multiclass classification | multinomial models, tree ensembles, deep learning | macro/micro AUC, F1, balanced accuracy, confusion matrix | class imbalance |
| Prognosis | Cox, penalized Cox, RSF, DeepSurv | C-index, time-dependent AUC, calibration, KM | events per variable and censoring |
| Treatment response | logistic/Cox, delta-radiomics, longitudinal models | AUC, ORR/pCR metrics, PFS/OS metrics | response definition and time window |
| Segmentation | U-Net variants, nnU-Net, SAM-style models | Dice, IoU, Hausdorff, surface Dice | test-set independence and small lesions |
| Detection | detection networks, CAD pipelines | FROC, sensitivity per lesion, false positives per scan | lesion-level vs patient-level reporting |

## Sample size and events

- Start from number of patients, not number of images or slices.
- For binary prediction, report class counts and event fraction.
- For survival analysis, report number of events, median follow-up, censoring rate.
- For radiomics feature models, high-dimensional features require aggressive internal validation
  and shrinkage.
- Avoid many predictors with few events; prefer simpler models, fewer features, penalization, or
  prespecified features.
- Do not claim adequate power without a study-specific calculation or rationale
  (→ `calc-sample-size`).

## Leakage-sensitive pipeline (every step fit inside training only)

1. Split by patient first.
2. Fit imputation on training data.
3. Fit scaling/normalization on training data.
4. Fit harmonization parameters without leaking test labels; be cautious with ComBat.
5. Run feature stability filtering using training data or prespecified reproducibility data.
6. Run univariable screening, correlation filtering, LASSO/mRMR/RFE only inside training folds.
7. Tune hyperparameters inside validation or inner cross-validation.
8. Lock the final model before touching the test set.
9. Use external validation only once for final assessment.

## Feature selection

Options: variance / near-zero variance filter; reproducibility filter by ICC; correlation filter
for redundancy; mRMR or mutual information; LASSO or elastic net; recursive feature elimination;
tree-based importance; a clinical-prior feature set.

Warnings:

- Do not run feature selection on the full dataset before splitting.
- Do not report selected features as biologically important without stability or external evidence.
- Do not select features based on test-set performance.
- Repeat selection inside every resampling fold when reporting cross-validation performance.

## Metrics and reporting (minimum)

**Classification:** AUC with 95% CI; sensitivity, specificity, PPV, NPV; threshold selection
method; confusion matrix; calibration curve or slope/intercept; DCA when clinical utility is
claimed. Optional: PR-AUC for imbalanced data, Brier score, NRI only when justified, subgroup
analysis by center/scanner/stage/sex/age/treatment.

**Survival:** C-index with 95% CI; time-dependent AUC at clinically meaningful time points;
calibration at fixed time points; HR with CI if risk groups are used; KM curves with number at
risk; proportional-hazards check when using Cox. Do not dichotomize a risk score by an optimized
full-cohort cut-off; derive any cut-off in training data and apply it unchanged.

**Segmentation and detection:** patient-level and lesion-level metrics separately when both
matter; CIs or bootstrap uncertainty; failure cases and small-lesion performance when clinically
important; never use validation data for model selection and then call it independent.

## Output format

```text
Stats framing
- Task type:
- Analysis unit:
- Sample size / events:
- Current models:

Main risks
- [leakage, low events, class imbalance, missing calibration, weak validation]

Recommended stats route
- Data split:
- Feature selection:
- Models:
- Metrics:
- Sensitivity / subgroups:

Methods/Results still need
- [specific missing details]

Needs author confirmation
- [numbers and analysis facts]
```

## Red lines

- Do not equate image/slice count with independent sample size.
- Do not allow feature selection, scaling, imputation, or threshold tuning on test data.
- Do not treat AUC alone as sufficient evidence of clinical value.
- Do not fabricate p-values, confidence intervals, event counts, cut-offs, or sample-size calculations.
- Do not recommend complex models when event count and validation design cannot support them.
