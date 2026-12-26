# Imputation task checklist

## Before run

- [ ] Confirm input path and sheet name (`cln` / `rad` / single table)
- [ ] Confirm group column (default `Group`) and levels (e.g. HC / SSD)
- [ ] Recognise the categorical literal `Missing` and convert it to NA before previewing or imputing (not a category)
- [ ] Preview missingness: column count, total missing cells, rates by variable and split, block vs scattered
- [ ] If missingness is large-area (20–50%; see MODULE.md analysis-time policy): **stop and ask the owner** — do not impute or drop yet
- [ ] A column with strictly >50% missing is dropped at the analysis-entry layer (train-based when `Split` exists, otherwise whole cohort; the pipeline keeps the receipt `ref/qc_missingness_drop.json` and does not mutate the input workbook; the release / QC step mirrors the dropped columns and rates into `meta` / `qc`; gate D104), never silently and never by complete-case fallback
- [ ] If not large-area: plan imputation, the backup, and the record (impute_qc / receipt / Methods sentence)
- [ ] Choose method by variable type, inside the named group: normal continuous uses single `iterative`, and multiple imputation + Rubin pooling only when a CI is reported; skewed or outlier-bearing continuous uses `knn` by default, or `missForest` when nonlinearity or interaction is obvious; unordered categorical uses logistic regression if binary, or multinomial logistic if three or more levels; longitudinal uses linear interpolation between the two adjacent observed visits of the same patient
- [ ] If it is unclear whether a continuous variable is normal or skewed / with outliers, ask the owner
- [ ] For a skewed or outlier-bearing continuous variable, omit within-group outliers from the fit (above group mean + 3 SD, or below group mean − 2 SD) and leave those observed outliers unchanged
- [ ] Block missing still asks the owner first; `median` stays available for the uses already named
- [ ] Plan backup path (default `<stem>_pre_impute.xlsx`)

## During run

- [ ] Run `{code_clean_data}\impute_excel.py`, or call `z_impute` from `{code_modules}\utils\u_impute.py`
- [ ] Log shows per-group n, filled cell count, method params

## After run

- [ ] Numeric missing-cell count dropped (ideally 0; low-variance columns may remain)
- [ ] **Observed values unchanged** (non-missing positions match the backup)
- [ ] New values’ decimal places ≈ mean decimal places of that column’s observed values
- [ ] `impute_qc` (or equivalent receipt) has: column, miss_before/after, n_filled, ndigits, method, seed, train-only fit or not, and a Methods sentence that matches the run
- [ ] Do not narrate ID / label / group columns as predictors in a leakage write-up

## Methods-ready example sentence

Pick the one that matches what actually ran. They are not interchangeable.

**Single imputation** (one completed table; fine for feature work, not for a reported CI):

> Missing values were imputed within outcome groups using [group-wise median / chained equations with Bayesian ridge / missForest]. Observed values were left unchanged. Imputed continuous values were rounded to the mean number of decimal places of non-missing observations in the same variable.

**Multiple imputation** (m completed datasets, pooled — required when a CI is reported):

> Missing values were imputed within outcome groups using chained equations with Bayesian ridge, generating m = [20] completed datasets. Each model was fitted separately in every completed dataset and estimates were combined using Rubin's rules; the mean fraction of missing information was [0.33].

**Pipeline metric under MI** (AUC and similar) — say it plainly, do not quote a Rubin CI:

> Predictive performance was estimated by repeating the full modelling pipeline in each of the m = [20] completed datasets; we report the mean [AUC] with the range across imputations.

## Forbidden

- Fill outcome-related missingness with the global mean across Group (unless the user explicitly asks)
- Impute on the test set using information outside the training set (if train/test already split, **fit the imputer on train only** then transform test — current CLI is “whole table by group”; post-split needs an extra script)
- Overwrite the only original file with no backup
- Treat the literal `Missing` as an observed category instead of converting it to NA before imputation
- Silently drop a high-missing column or switch the primary analysis to complete-case when missing values were found; 20–50% large-area missingness must be asked first, and >50% columns are dropped at the analysis-entry layer with a log
- Write “multiple imputation” or “MICE” while the numbers came from a single completed table
- Average AUCs across imputations and attach a Rubin-pooled CI to the average (Rubin's rules do not cover a pipelined metric; report the range instead)

## Forbidden

- Fill outcome-related missingness with the global mean across Group (unless the user explicitly asks)
- Impute on the test set using information outside the training set (if train/test already split, **fit the imputer on train only** then transform test — current CLI is “whole table by group”; post-split needs an extra script)
- Overwrite the only original file with no backup
- Treat the literal `Missing` as an observed category instead of converting it to NA before imputation
- Silently drop a high-missing column or switch the primary analysis to complete-case when missing values were found; 20–50% large-area missingness must be asked first, and >50% columns are dropped at the analysis-entry layer with a log
