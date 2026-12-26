# Imputation method choice

## Speed and use (rule-of-thumb, ~41×170 scale)

| method | Typical time | Mechanism | When |
|--------|--------------|-----------|------|
| `median` | ~0.2 s | Within-group median | Block missing (whole modality gone), need speed, interpretability |
| `mean` | ~0.2 s | Within-group mean | Near-symmetric continuous variables |
| `iterative` | ~seconds | IterativeImputer + BayesianRidge | **Default for a normal continuous variable**, single fill; joint modeling of continuous features |
| `mice` | = `iterative` | Legacy alias — **single** chained imputation, not MICE / Rubin pooling | Name only if the Methods section really says MICE |
| `missForest` | tens of seconds-minutes | IterativeImputer + RandomForest | Skewed or outlier-bearing continuous variable when nonlinearity or interaction is obvious; also when the paper method name requires it |
| `knn` | — | KNNImputer, within the named group | **Default** for a skewed or outlier-bearing continuous variable, unless nonlinearity or interaction is obvious |

## missForest speed knobs

| Param | Default | Notes |
|------|---------|-------|
| `mf_n_trees` / `--mf-trees` | 30 | Often 100 historically; 30 usually enough |
| `max_iter` / `--max-iter` | 10 | Was 20 |
| `n_nearest_features` / `--n-nearest` | 32 | Per column, use only the k strongest predictors; `0`/`None`=all (slower) |
| `mf_max_depth` | 8 | Cap tree depth |
| `skip_complete` | True | Complete columns are not iteration targets |

Ultra-fast (quality second):

```text
--method missForest --mf-trees 10 --max-iter 5 --n-nearest 16
```

## Grouping rules

- **Must** stratify by outcome/cohort (`Group` / SSD·HC / case·control); do not fill missingness from the opposite group’s distribution.
- **An explicitly named `group_col` always stratifies.** The outcome guard only fires when no column is named: `z_impute(df)` skips a `Group` column whose name looks outcome-like, because that column is usually `y`. Name your cohort column explicitly, or pass `outcome_cols=["<outcome>"]` when `Group` is a cohort label.
- Within a group, if a column has < 2 non-missing or < 2 unique values → skip that column×group (or later median fallback).
- Whole column missing inside a group → cannot learn within-group; keep NaN or switch to a global strategy (this skill defaults to no cross-group fill).

## Block missing (e.g. DTI-only / IVIM-only)

Prefer `median` or `iterative`. missForest gains little on “whole modality missing” and is slow.

## Method by variable type

- **Normal continuous.** Single fill: `iterative`. Multiple imputation + Rubin pooling only when a reported estimate needs a CI.
- **Skewed continuous, or continuous with outliers.** Look at the distribution and the outliers first. If unsure which class the variable belongs to, ask the owner. Default `knn`. Use `missForest` when nonlinearity or interaction is obvious. Fit inside the named group.
- **Outliers omitted from the fit.** Within the named group, an outlier is an observed value greater than the group mean + 3 SD, or less than the group mean − 2 SD. Omit those values from the imputation fit. Do not delete them and do not change them in the table. Restore every observed cell, including outliers, after the fill.
- **Unordered categorical.** Binary: logistic regression imputation. Three or more levels: multinomial logistic imputation. Do not use nearest-round decoding of a continuous fill.
- **Time series or longitudinal.** Same patient, same named group, linear interpolation only between the two adjacent observed visits. No interpolation across patients. No forward fill or backward fill unless the owner names it. Ask if the patient column or the visit order is missing.

## Categorical variables

- Default: impute numeric columns only.
- Unordered categorical missing values use logistic regression imputation when the column has two levels, and multinomial logistic imputation when it has three or more levels.
- Do not decode an imputed category by rounding a continuous value to the nearest code.
- ID-like columns (almost all unique) are skipped automatically.
- Fit the categorical imputation inside the named group.

## Decimal alignment (on by default)

For newly filled cells:

```text
ndigits = round(mean(effective decimal places of non-missing observations in that column))
imputed_cell = round(value, ndigits)
```

Original non-missing cells **keep their values**. Off: `--no-align-decimals`.

## File-ops cautions (export and batch)

- Excel-origin Chinese CSV: read and write with `utf-8-sig` so a leading BOM does not become a column name.
- Batch rename or copy: dry-run first, write only on an explicit apply; an empty `ALLOWED_PREFIXES` matches every file, so do not treat emptiness as a safety filter.
- `if_exists="replace"` wipes a same-named table; say so in the log, and do not point it at a raw file.
- MATLAB folder-name tables: `table(folderNames', …)` transposes a row vector into a column; confirm orientation before writing.
- A column-name cleaning map must be saved; a median (or other) fallback must be logged. Do not silently fill.
