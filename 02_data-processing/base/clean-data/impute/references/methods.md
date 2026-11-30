# Imputation method choice

## Speed and use (rule-of-thumb, ~41×170 scale)

| method | Typical time | Mechanism | When |
|--------|--------------|-----------|------|
| `median` | ~0.2 s | Within-group median | Block missing (whole modality gone), need speed, interpretability |
| `mean` | ~0.2 s | Within-group mean | Near-symmetric continuous variables |
| `iterative` | ~seconds | IterativeImputer + BayesianRidge | **Default**; joint modeling of continuous features |
| `mice` | = `iterative` | Legacy alias — **single** chained imputation, not MICE / Rubin pooling | Name only if the Methods section really says MICE |
| `missForest` | tens of seconds-minutes | IterativeImputer + RandomForest | Strong nonlinearity/interactions; when the paper method name requires it |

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

## Categorical variables

- Default: impute numeric columns only.
- When needed: `--include-categorical` or `include_categorical=True` (encode → impute → nearest-round decode).
- ID-like columns (almost all unique) are skipped automatically.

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
