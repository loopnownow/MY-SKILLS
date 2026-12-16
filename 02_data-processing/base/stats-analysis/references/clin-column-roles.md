# Clinical column roles

Standing hook list for lab clinical + radiomics statistics. Policy SSOT for short rules remains `02_data-processing/advanced/analysis/pipeline.md` (IDs and columns). This file names which columns hook to which keys.

Workbook path, default sheet names (`cln` / `rad` / `qc` / `icc`, plus the non-statistics `meta` / `phi` / `changelog`), and `INPUT` alignment: `02_data-processing/base/clean-data/references/main-workbook-format.md`.

Do not treat disease-specific `CLIN_FORCE_*` lists, radiomics prefix-exclude lists, or one project's unused-lab skip list as library defaults. Those stay project configuration.

## Role rank

`SKIP_CLIN_FEATURES` (no Table 1, no nomogram / model) outranks `FORCE_REMOVE_FEATURES` (Table 1 yes, nomogram / model no). Overlap stays in skip. Skip columns and force-remove columns cannot enter `FORCE_MODEL_FEATURES` or automatic clinical selection.

`FORCE_INTER_FEATURES` is kept for ini compatibility and does not participate in selection.

## System default skip (implicit locked skip)

The names below are skipped by default. They do not have to be copied into `SKIP_CLIN_FEATURES`. Writing them there is still allowed as a defensive listing. Implementation in MY-CODES should match this list (see Alignment with MY-CODES); this skills ticket does not change that code.

### Identity columns (never predictors)

- The project's `CLIN_ID_COL` / `RAD_ID_COL` value
- `Patient_ID`
- `PatientId` (legacy workbook spelling)
- `patient_id`
- `Pateint_ID` (spelling error of `Patient_ID`; still treated as an ID alias)
- `File_ID`
- `record_id`, and every column to the left of `record_id`
- `subject_id` when it is the subject identifier

New projects use `Patient_ID` (correct spelling); do not create `Pateint_ID`. The analysis value is a pseudonym or `fuid`, never a name. A legacy DICOM-derived sheet that already uses `PatientId` keeps it until the owner names a migration; do not mix both spellings inside one project. When `Pateint_ID` is found, correct the spelling on that project only.

### Name columns (v1: `phi` only; legacy skip)

Under standard v1, `Name` lives in the `phi` sheet and is never an analysis column (`cln` / `rad` / `qc` / `icc`). If a legacy sheet still carries these columns, they stay system-skipped:

- `PatientName`
- `Name` / `name`, when the column is a name column (the usual case)

If a sheet stores an identifier in a column literally named `Name`, it is still not a clinical predictor: treat it as an ID column (`CLIN_ID_COL` / `RAD_ID_COLS`), not as a Table 1 covariate. Skipped because they are name columns, not because of any label default.

### Date columns (v1: `phi` only; legacy skip)

- `StudyDate` lives in `phi` under v1, not in `cln`. Temporal analyses use derived intervals / durations in `cln` (for example `Time_to_Event` in months).
- A legacy sheet that still carries `StudyDate` remains system-skipped.

### Group, endpoints, and outcome-defining columns (never predictors)

- `Group` / `group`
- Every name in `OUTCOME_COLS` (the current endpoint and its siblings)
- Time-to-event columns for those endpoints (for example a recurrence-time column next to a recurrence label)
- Columns that define the grouping outcome (leaving them in the model produces a circular AUC)

Multiple outcome columns are allowed; `meta` marks each `outcome_candidate`. `settings.ini` `OUTCOME_COLS` remains the runtime selector, and every selected outcome must be a `scope=column` row with `outcome_candidate=true` (gate D102). Outcomes are never predictors of each other or of another outcome.

If an outcome-defining column should not appear in Table 1, it stays in this system skip (or is listed in `SKIP_CLIN_FEATURES`). If the owner wants it described in Table 1 but kept out of the model, use `FORCE_REMOVE_FEATURES`.

### Label column

`LABEL_COL` is retired: the ID column is the label column. New docs and ini omit `LABEL_COL`; the code keeps a legacy read for compatibility only. Do not write a new `LABEL_COL` default and do not default it to `Name`.

## Owner-named skip

Add a column to `SKIP_CLIN_FEATURES` only when the owner names it. Labs that are merely unused in the manuscript are not routinely skipped.

## Reader columns

Reader / rater columns stay out of Table 1 and out of the model unless the owner names them in. Manual / human-read values record `reader = doctor` in `meta`; instrument read = `instrument`; unknown = blank.

When the owner names them in as comparators, hook them to `READER_COLS` (ROC / NRI / DCA only). Use `FORCE_CLIN_FOR_ROC` only when the owner also wants those comparator curves drawn.

Do not default to `FORCE_REMOVE_FEATURES` + `READER_COLS`. That pair would put the readers into Table 1. Putting a reader column into Table 1 is a separate owner request.

## `FORCE_MODEL_FEATURES` and type forcing

Non-empty `FORCE_MODEL_FEATURES` is the sole clinical selection source (Selected / Clinical score / Combined clinical columns / single-clinical ROC). Empty: candidate-pool multivariate p < `ROC_MV_P_THRESHOLD`, as in `pipeline.md`. Skip columns, force-remove columns, and unnamed reader columns cannot be selected.

`CLIN_FORCE_CONTINUOUS` / `CLIN_FORCE_CATEGORICAL` only override a wrong type inference. Do not promote a disease-specific force list to a library default.

## Radiomics non-feature columns

`RAD_ID_COLS` holds non-feature columns on the radiomics sheet (ID, `Group`, a name column used as an ID). `RAD_FEATURE_DISPLAY_STRIP` changes display names only. `RAD_FEATURE_PREFIX_EXCLUDE` is a per-project choice for raw maps or traces that should not enter LASSO / logistic; do not write a library-wide prefix list.

## Alignment with MY-CODES (not in this ticket)

Skills policy above is the intended behaviour. A later `进codes` ticket should align, without expanding the work here:

- `modules/config/defaults.py`: `LABEL_COL` is retired (legacy read only); new docs / ini omit it; do not default it to `Name`
- `modules/stats/data_io.py` `_skip_nonfeature_cols`: implicit skip must include the identity names listed above (including `PatientId` and typo `Pateint_ID`), plus any legacy `PatientName` / `Name` / `name` / `StudyDate` still present; selected outcomes should be checked against `meta` `outcome_candidate` (gate D102); `phi` / `meta` / `changelog` are not statistics-entry sheets and `phi` must never be read (gate D101)
- `test/ref/settings.ini` should follow the same new-project defaults when that template is next edited under a codes ticket (`Split` values `train` / `test`; no `LABEL_COL`)

Until that alignment lands, a project may still list these names in `SKIP_CLIN_FEATURES` as a defensive copy of the system list.
