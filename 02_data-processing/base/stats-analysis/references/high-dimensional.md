# High-dimensional statistics — radiomics and multi-omics

The defining problem: **features ≫ samples**. Matched imaging+omics cohorts are small (often
n < 100) while features run to thousands (radiomics) or tens of thousands (genes). This breaks
naive analysis in three ways: multiplicity, overfitting/optimism, and leakage.

Lab implementation (which filter, which LASSO path, what is not implemented) stays in
`02_data-processing/advanced/analysis/pipeline.md`.

## 1. Multiple testing

- **Family-wise error (FWER)**: Bonferroni (strict); **Holm** (uniformly better than Bonferroni).
  Use when any false positive is costly / few tests.
- **False discovery rate (FDR)**: **Benjamini-Hochberg** (independent / positively dependent),
  Benjamini-Yekutieli (arbitrary dependence), Storey q-values. Use for discovery across many
  features/genes.
- **Pre-specify** the primary hypothesis (escapes correction); treat the feature-wide scan as
  exploratory and FDR-controlled.
- Report the **family** (how many tests) and the method.

## 2. Overfitting and optimism

- With p ≫ n, in-sample performance is meaningless.
- **Nested cross-validation** (outer loop estimates performance; inner loop does feature selection
  + tuning) is the textbook honest estimate. Single-loop CV with selection on all data is
  **optimistically biased**; do not relabel train-only selection as nested CV.
- **Dimensionality control**: reproducibility filter first, then penalty/selection on TRAIN.
- Watch **events per variable** → `calc-sample-size`.

## 3. Leakage (the silent killer)

Everything data-dependent must be fit on the **training set only**, then applied to
validation/test:

- feature scaling/normalisation, discretisation choices, ComBat harmonisation, feature selection,
  class balancing (SMOTE), imputation, and threshold selection.
- **Patient-level** splits; never let the same patient (or augmented copies) span folds.
- Temporal/site leakage: prefer temporal or external validation for the headline claim.

## 4. Batch / scanner effects (radiomics and sequencing)

- Radiomic features and gene expression both carry strong batch/scanner signal that mimics biology.
- **ComBat** (and `neuroCombat` / `ComBatHarmonization`; for RNA-seq, `sva::ComBat_seq`) removes
  batch while **preserving biological covariates** — include the biology in the model so it is
  not removed. Fit on training, transform test.
- Always test whether the "signal" is scanner/site: stratify, adjust, or show the effect survives
  harmonisation.

## 5. Correlation, not causation; and stability

- Report **effect sizes + CIs**, not just stars.
- Show **feature stability** only when it was actually computed. Do not invent bootstrap
  selection frequencies. A feature picked in 5% of bootstraps is not a biomarker.

## Reviewer hot-spots

Selection/harmonisation on all data; nested CV claimed when train-only selection was used;
thousands of tests with no correction; SMOTE before the split; "AUC 0.99" on n = 40 with 800
features; batch effect not addressed.
