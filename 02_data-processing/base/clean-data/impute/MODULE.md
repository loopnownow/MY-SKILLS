---
name: "impute"
domain: "02_data-processing"
trigger: ["插补", "补缺失", "MICE", "按组填", "缺失值", "大面积缺失"]
inputs: ["excel_or_csv", "group_column"]
outputs: ["imputed_table", "impute_qc", "backup"]
tools: ["Python"]
quality_control: "group-stratified; observed cells unchanged; align_decimals; ask if large-area missing; record every fill"
owner: "02_data-processing/base/clean-data/impute/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Group-stratified missing-value imputation

Thin contract for clean-data `impute/` (nested under `clean-data`): when to impute, which method class, and the iron rules. The house working method and the revision authority live in `02_data-processing/advanced/`; the engines live in `{CODES}` and are not copied into the skill tree.

**Prose SSOT — the analysis code lives in `stats-analysis`.** This pack says when to impute, which method, and what to check; `{CODES}` runs it:

```text
{code_clean_data}\impute_excel.py         # CLI: backup, per-sheet run, impute_qc
{code_clean_data}\mi_impute.py            # multiple imputation draw/pool
{code_modules}\utils\u_impute.py          # z_impute core + decimal alignment
{code_modules}\utils\u_outlier_detection.py
```

Do not copy these engines back into the skill tree, and do not treat a project-local fork as SSOT. Header / ID / cohort QC before fill → parent [`../MODULE.md`](../MODULE.md). Formula recalc on a hand-built workbook → `{code_model_validation}\recalc_xlsx.py`. Not an analysis-domain pack.

## Mission

Fill or flag missing cells on a clinical table without breaking the group structure, the observed decimals, or the leakage boundary; leave an auditable backup and a QC sheet.

Out of scope: modelling, LASSO, AUC/calibration (`stats-analysis` / `model-evaluation`); the analysis-entry >50% missing-column drop (analysis layer); header and ID QC (parent).

## Input

Minimum: one Excel/CSV table + a group column (cohort or split) + the intended use of the filled table. If the group column is missing, **ask**; a dummy group is a discouraged fallback. Never fill silently with a grand mean across outcome groups. Categorical columns use the literal `Missing`; treat `Missing` as missing (convert it to NA) before inventorying or imputing — never as a category.

## Analysis-time policy

When statistical analysis (the modelling pipeline, Table 1, models, or any reported estimate) finds missing values in the analysis table, do not ignore them, and do not silently switch the primary analysis to complete-case or drop a column so the run can proceed. The analysis-entry layer drops columns with strictly >50% missing (computed on `train` when `Split` exists, otherwise the whole cohort; never `Patient_ID` / `Split` / `Group` / outcome / time; the pipeline records the drop in `ref/qc_missingness_drop.json`, the release / QC step mirrors the dropped columns and rates into `meta` / `qc`, and the pipeline does not mutate the input workbook; gate D104). Columns that reach this pack are imputed only under the policy below; a >50% column is not imputed here.

1. **Inventory first.** For each involved variable, record n, the missing count and rate, the split (train/test separately once a split exists), and whether the pattern is scattered or block. Do not invent values.

2. **Large-area missingness — stop and ask the owner.** Do not impute, drop the variable, or listwise-delete until the owner answers. Any one of the following is large-area:
   - an analysis variable (a model covariate, a Table 1 or other reported clinical variable, or any variable that will enter the reported statistics) has a missing rate of **20% or more** in the analysis set (quote train and test separately if already split);
   - listwise deletion of the intended analysis would drop **10% or more** of rows;
   - block missingness (a whole modality missing, or a near-empty column);
   - missing values in the **outcome**, the **split** indicator, or an **ID** (IDs are never imputed).

   Missingness between 20% and 50% is large-area and still asks the owner. A column with strictly >50% missing is dropped at the analysis-entry layer before imputation, not imputed; never drop it silently and never fall back to complete-case. The drop is recorded in `ref/qc_missingness_drop.json` and mirrored into the workbook `meta` / `qc` by the release / QC step; the same columns are removed from the Cox source frame (`cox_source`) at analysis entry.

3. **Otherwise, impute and record.** Choose the method by variable type (see **Method by variable type**). A normal continuous variable uses `iterative` for a single fill, unless the paper or the owner named another allowed method. Backup the original table; do not overwrite the only original. After a train/test split, fit the imputer on training only and leave complete test-set values unchanged. Write `impute_qc` or an equivalent receipt: variables, n_miss before/after, method, seed, whether the fit was train-only, and a Methods sentence that matches what actually ran (do not call a single fill "MICE" or "multiple imputation"); record the seed (default follows the project ini / 66666). Carry that record into the analysis run and, when a manuscript is updated, into Methods.

## Workflow (decision nodes)

1. **Inspect**: shape, sheets, group levels and n, missingness pattern (block vs scattered), overwrite vs new file, backup. Recognise the categorical literal `Missing` and convert it to NA before inventorying or imputing (do not treat it as a category). Apply the analysis-time policy above: if missingness is large-area, stop and ask; otherwise plan to impute and record. Detail: [`references/checklist.md`](references/checklist.md).
2. **Decide single vs multiple** — this decides whether a CI is honest. Single fill for a completed table going into feature work; multiple imputation + Rubin pooling when a β/OR/HR/mean difference with CI is reported. `iterative` alone is single imputation; `mice` is its legacy alias and is **not** multiple imputation.
3. **Pick the method by variable type**, inside the named group. Normal continuous: single fill `iterative`; multiple imputation + Rubin pooling only when a CI is reported. Skewed or outlier-bearing continuous: default `knn`, and `missForest` when nonlinearity or interaction is obvious; omit within-group outliers from the fit, and leave observed outliers unchanged. Unordered categorical: logistic regression if binary, multinomial logistic if three or more levels. Longitudinal: linear interpolation between the two adjacent observed visits of the same patient. If it is unclear whether a continuous variable is normal or skewed / with outliers, ask the owner. `median` and `mean` stay only for the uses already named in [`references/methods.md`](references/methods.md). Detail and knobs: [`references/methods.md`](references/methods.md).
4. **Run** with an explicit group column (an explicitly named group always stratifies, whatever its name). CLI/Python entries: `{code_clean_data}\impute_excel.py`, `z_impute` in `{code_modules}\utils\u_impute.py`.
5. **Accept** only when the QC block passes: numeric missing cells → 0 (or residual low-information columns only), observed cells changed = 0, backup exists, `impute_qc` present.
6. **Hand off** filled table + QC to `stats-analysis`; post-split imputation fits on training rows only.


## Method by variable type

Choose the method from the variable type. Every method below is fitted inside the explicitly named group column. If that group column is missing, **ask**. Do not fill across groups. The other rules in this pack stay in force.

- **Normal continuous.** A single completed table uses `iterative`. Multiple imputation with Rubin pooling is used only when a β/OR/HR/mean difference with CI is reported. `iterative` alone is single imputation. `mice` remains its legacy alias and is not multiple imputation.
- **Skewed continuous, or continuous with outliers.** Look at the distribution and the outliers. If it is unclear whether the variable is normal or skewed / with outliers, ask the owner. Default `knn`. Use `missForest` when nonlinearity or interaction is obvious. Choose one of the two, do not run both as the filled result. When fitting, omit outliers from the fit. Within the named group, an outlier is an observed value greater than the group mean + 3 SD, or less than the group mean − 2 SD. Do not delete or change an observed outlier in the table.
- **Unordered categorical.** Binary: logistic regression imputation. Three or more levels: multinomial logistic imputation. Do not fill a category by rounding a continuous imputation to the nearest code.
- **Time series or longitudinal.** Within the same patient and the same named group, use linear interpolation only between the two adjacent observed visits. Do not interpolate across patients. Do not use forward fill or backward fill unless the owner names it. If the patient column or the visit order is missing, ask.

## Constraints (never)

- Never fill across groups without declaring it; independent strata only.
- Never change an observed cell; compare against the backup.
- Never round new values away from the observed decimal places (`align_decimals=True` default).
- Never skip the backup (default `<stem>_pre_impute.xlsx`).
- Never impute Name/ID, and never use the group column as a numeric feature.
- Never treat the literal `Missing` as an observed category; convert it to NA before imputing. Never impute a column that the analysis-entry layer drops for strictly >50% missing.
- Never silently drop a high-missing column or run a complete-case primary analysis when missing values were found during statistical analysis; ask if large-area, otherwise impute and record.
- Never put other drop-column thresholds in this pack; residual modelling-only filters belong to the modelling pipeline and still must not silently drop large-area missingness.
- **Leakage**: after a train/test split, fit the imputer on training and transform test. Do not impute the pooled table and then split; do not impute test rows from a model fitted on both.
- **MI reporting**: a Methods sentence that says only "MICE" or "multiple imputation" while the numbers came from one table is wrong. Say how many imputations and that they were pooled. For a model metric (e.g. AUC from a selection pipeline), do not attach a Rubin-pooled CI; run the whole pipeline inside each imputation and report the mean with the range or 2.5th-97.5th percentile across imputations.

## Output and handoff

- Imputed table (+ backup) and an `impute_qc` block: column / n_miss_before / n_miss_after / n_filled / ndigits_mean_obs.
- For MI: the `mi/` set, the estimates table, pooled estimates with FMI, and a Methods sentence naming `m` and pooling.
- Handoff: to `stats-analysis` for modelling; to `clean-data` parent when the problem was header/ID/cohort, not fill.
