# Subproject-root main workbook fill standard (pre-stats)

Companion to `02_data-processing/base/clean-data/MODULE.md`: this file sets the layered structure of the standard main workbook **before statistics** (source layer / entry layer / analysis unit / label layer / config layer) and how it aligns with that project's `ref\settings.ini`. Standard v1 sheet and value definitions below; header cleaning and the 22-column source dictionary → `column-dictionary.md` (which also holds the Standard column dictionary v1); column roles (skip / force-include) → `02_data-processing/base/stats-analysis/references/clin-column-roles.md`; analysis gates and the ID policy SSOT → `02_data-processing/advanced/analysis/pipeline.md` and `02_data-processing/qc/pre-stats-table-hygiene.md`. The family-library 「主表」 merge convention is not here.

Fact authority: that project's executed results HTML, plus the I/O keys of its `ref\settings.ini` (`INPUT`, sheet names, ID columns, outcome / group keys). `LABEL_COL` is retired: the ID column is the label column, and new docs / ini omit `LABEL_COL`; the code keeps a legacy read for compatibility only. This file is the new-project default and the tidying target; it does not force-flatten historical exceptions that already run end to end.

Treat the standard main workbook as the **statistics entry**, not a bound volume of all raw material. Source tables are archived read-only; the root `{短码}.xlsx` is the one the console and `MY-CODES` read; formal numbers come only from the results HTML produced by that project's `settings.ini`, root data, and `MY-CODES` modules.

## 1 Source layer

- Exports / collected originals are read-only; do not overwrite-clean on the original.
- Archive by dated name into the `ref\` root or `ref\data\` (for example `wj2-20261205.xlsx`).
- A dated archive of a source table marks only the date that original was received or exported; it is not the entry layer's formal release number.
- Chinese or other source-language text may stay in the source table; when it must enter analysis, add a coded column or an English column at the entry layer; do not overwrite source-table cells.
- Locating the source for a still-missing variable: climb the key ladder in [`identity-keys.md`](identity-keys.md) (study key first). A name, a date, an ID shape, or the folder a file sits in never proves a cohort. Value mapping for IHC → [`ihc-coding.md`](ihc-coding.md).
- Exclusion reasons and counts must reconcile with the sample flow; derived variables, recodes, unit conversions, and missing-data handling must be recorded. When the data version changes, mark affected analyses for rerun. Do not build a second `raw/processed` scaffold or a standalone YAML manifest (`02_data-processing/base/stats-analysis/references/analysis-workflow.md` §2).

## 2 Entry layer

- The main workbook lives at the subproject root: `{lab_root}\<stage>\<project>\<project>.xlsx`, with the file name matching the folder short code. This root copy is the analysis entry the console and statistics read; do not move the root xlsx without the owner naming it.
- `INPUT` holds that file name relative to the project root (for example `wlz_MCI.xlsx`); do not write an absolute drive letter or a Git root. In general do not point `INPUT` at `ref\tmp` or at an untidied Chinese file name; if this round's analysis must use a derived subset (for example `ref\tmp\` or `*_mean.xlsx`), `INPUT` must point at the one **actually used this round**, and the relation between the two is written in `ref\README.md` or the ledger; do not mix them silently.
- An empty `INPUT` counts as not started (rule: `{RULES}\zones\zone-projects.md`). Do not put an untidied draft path there to pretend the run has started.
- Statistical output, results HTML, intermediate summary tables, univariate tables, and correlation matrices are not the main workbook; do not promote them to the subproject root as `INPUT`, and do not stuff them into the entry workbook or overwrite the root master.
- New-project default sheet names follow, **with this exact lowercase case**, and must match the ini character for character:

| Sheet | Purpose | When needed |
|---|---|---|
| `cln` | clinical sheet | almost always |
| `rad` | radiomics or imaging-parameter sheet | when radiomics / quantitative imaging features exist |
| `qc` | extraction / preprocessing QC | when repeatability or extraction QC exists |
| `icc` | ICC results | when intra / inter ICC exists |
| `meta` | per-project data description (column metadata + workbook keys) | always for a new project |
| `phi` | sensitive identity fields (fixed 20-column sheet; the family `_PHI` library remains the identity source) | always on current project workbooks |
| `changelog` | whole-workbook release history | always at release |

- New projects use this 7-sheet set. Per CC 2026-12-28, all current project workbooks carry the fixed `phi` sheet (see below), while the family `<family>\_PHI\<family>db` remains the identity source; adding `phi` alone does not make a historical workbook a v1 seven-sheet contract workbook. Other historical sheet migrations remain one at a time only when the owner names them. Gate D100 checks 7-sheet compliance (report-only initially).
- `dict` is only the global dictionary `{RAW}\dict.db` (test names, units, ranges, enums, regex, conversions). It is not a workbook sheet; do not add a `dict` sheet.
- Crosswalk, merge notes, ledgers, and subset lists go under `ref/`, not as extra sheets. Do not add arbitrary sheets.
- `meta`, `phi`, and `changelog` are not statistics-entry sheets: do not write their names into `settings.ini` as data-sheet keys. `phi` is never read by the console, preview, or analysis (see below).
- When there is no radiomics and clinical plus quantitative parameters already sit in one sheet (for example `RawData` only), follow the sheet names already written in that project's ini; do not build empty `rad` / `cln` just to match the default.
- When `qc` / `icc` are unused, leave the matching ini keys empty; do not write the string `null` as a fake sheet name.
- For a new project do not use `Sheet1` (or a Chinese notes page) as the statistics entry. It may stay during collection, but before statistics start it should be tidied into the sheets above (or the project's agreed sheet names) and the ini updated.
- The **first row of every statistics-entry sheet is the header**. Do not leave a title row or a blank row above the header.
- **The first column is the identity key**, with a column name exactly the project's `CLIN_ID_COL` / `RAD_ID_COL`. `cln` and `rad` use the same ID set and the same spelling (including case and underscores); do not have `Patient_ID` on one side and `patient_id` on the other.
- New projects use `Patient_ID` (correct spelling); do not create `Pateint_ID`. A legacy workbook already exported from DICOM and entirely `PatientId` keeps that spelling until the owner names a migration; do not mix both inside one project. On finding `Pateint_ID`, correct the spelling only in that project. The analysis value is a pseudonym or `fuid`, never a name. Only when `phi` exists and `fuid` matches the `phi` ids is `fuid` used as `Patient_ID`; otherwise use a project pseudonym (`P001` ...). Identity fields live in `phi`.
- Read and write IDs as text, keeping leading zeros. A name cannot stand in for an ID. The ID column is the label column; `LABEL_COL` is retired and is omitted from new docs and ini. Name and date columns live in `phi` and are never analysis columns (detail: `02_data-processing/base/stats-analysis/references/clin-column-roles.md`).
- Row order is frozen at ingest: the entry table is sorted once by 「姓名」 (pinyin collation, ties by the patient key) at ingest and then follows that order through every fill or reconcile; a fill updates cells in place, a new patient appends at the end, and rows are never re-sorted afterwards. Sorting is display-only on a copy; an owner-named re-sort snapshots before and after, adds a changelog entry, and lists the downstream artifacts to rerun.
- A header may carry a unit; numeric cells keep the number only, with no unit inside the cell (cleaning detail: `column-dictionary.md`).
- Do not use a secrets page, an HIS password, or a redundant directly-identifying identity page as a statistics-entry sheet. If a collection base table carries names, the statistics entry still keys on the ID column.
- When sheet names and the ini disagree, tidy the main workbook first, or ask the owner to name the ini change that round. Do not guess sheet names inside an analysis script, and do not change shared module defaults to accommodate a messy table. For historical projects that already run end to end, do not batch-change structure without the owner naming it.

### `meta` sheet (data description)

`meta` is the per-project data-description sheet (it replaces the old per-project `dict`). It is descriptive: `settings.ini` `OUTCOME_COLS` remains the runtime source of truth for which outcome is selected.

- Machine layout: one sheet `meta`, one header row, one long table with a `scope` column. Header: `scope | name | value | cluster | full_name | dtype | unit_si | unit_old | conversion_factor | conversion_offset | conversion_source | enum_values | decimals | plausible_low | plausible_high | role | outcome_candidate | derivation | reader | source | note`.
- `scope=workbook`: `name` is a workbook key (`release_date`, `clin_asof`, `imaging_asof`, `qc_asof`, `period_unit`, `standard_version`, `unit_system`, `id_policy`, `dropped_columns`) and `value` is its value.
- `scope=column`: `name` is the standard column name (not `standard_name`); the remaining fields carry the column metadata.
- `outcome_candidate` is `true` / `false` (case-insensitive).
- A legacy workbook may have an unrelated `meta` sheet. Recognise a sheet as v1 `meta` only when its header contains `scope`, `name`, and `outcome_candidate`; never fail a legacy workbook for lacking v1 `meta`.
- Multiple outcome columns are allowed; `meta` marks `outcome_candidate` per outcome column. `OUTCOME_COLS` remains the runtime selector; when a v1 `meta` sheet exists, every selected `OUTCOME_COLS` entry must exist as a `scope=column` row with `outcome_candidate=true` (fail loud). Workbooks with no `meta`, or only an unrelated legacy `meta`, are exempt. Outcomes are never predictors. Gate D102.
- Abbreviation full names live in `meta` and the global dictionary (`full_name_en`). The global dictionary is the authority for full names, units, decimals, and conversions; `meta` records the project's application of them.
- Manual / human-read values record `reader = doctor`; instrument read = `instrument`; unknown = blank.
- Current as-of dates live here (`clin_asof`, `imaging_asof`, `qc_asof`); the `changelog` sheet keeps the release history.

### `phi` sheet (sensitive fields)

- The fixed `phi` worksheet has these 20 columns in this order: `Patient_ID`, `uid`, `Name`, `Name_Suffix`, `Sex`, `BirthDate`, `StudyDate`, `Phone`, `ID_Card`, `Address`, `Outpatient_No`, `Inpatient_No`, `Pathology_No`, `Imaging_No`, `Sample_No`, `Physical_Exam_No`, `MRN`, `Other_No`, `ID_Status`, `Note`.
- Every current project workbook carries the `phi` sheet. It has one row per `person` row, in the person table's row order; `Patient_ID` = `uid` = `family_uid`. Identity values mirror the family `<family>\_PHI\<family>db`: the matching `id` row plus `id_number` values by kind (outpatient, inpatient, pathology, imaging, sample, mrn, other, phone), with the `id` table's own `*_no` and `phone` columns also included. Same-uid same-kind multiple values are de-duplicated, sorted and joined with `; `. `Name_Suffix`, `StudyDate` and `Physical_Exam_No` have no source and stay blank; `ID_Status` = `id.id_status`; `Note` = `id.note`. A person row with no `id` record remains in `phi` with blank identity fields. Values are mirrored as stored, without further masking or unmasking. The family `_PHI` library remains the identity source.
- `phi` is fixed non-statistical: never in `settings.ini`, never read by the console, preview, export, or analysis, never offered as a sheet. Gate D101.
- §P1 is not relaxed: `Name`, ID card, phone, and address never appear in `cln`, `rad`, `qc`, or `icc`. Analysis sheets keep the ID only.
- `StudyDate` lives in `phi`, not in `cln`. Temporal analyses use derived intervals / durations in `cln` (for example `Time_to_Event` in months); never re-introduce a raw date into `cln`.
- Per CC 2026-12-28, all current project workbooks carry the fixed `phi` sheet; the family `_PHI` library is retained, and the non-statistical `phi` rules above are unchanged. A dated snapshot under `ref\data\` copies the whole workbook, so a snapshot that contains `phi` stays on this machine and is not sent out.

### Standard value domains (v1)

- `Split` = `train` / `test`. `validation` means an external centre, time point, or scanner only.
- `Sex` = `Male` / `Female` / `Missing`.
- Binary results = `Positive` / `Negative` / `Missing`; IHC follows the rule below (any `+` = `Positive`, `-` / 阴性 / 未见 = `Negative`, 未查 / 未做 / blank = `Missing`).
- `Smoking` = `Never` / `Former` / `Current` / `Missing`.
- Categorical missing uses the literal `Missing`; numeric missing stays blank / NULL. One column, one domain.
- Legacy DB-layer values (`M` / `F` / `U`, `0` / `1`, `training`) are kept for now and mapped via `meta`; existing projects are not mass-migrated. New entry-layer values use the v1 enums.
- Manual / human-read values record `reader = doctor` in `meta` (reader field).

### Units

- Store values in SI. Per-project old → new conversion is recorded in `meta` (`unit_old`, `conversion_factor`, `conversion_offset`, `conversion_source`). `map.csv` keeps the source → target mapping; the global dictionary holds `unit_si`, `unit_old`, conversion, and conversion source.
- Assay-dependent conversions (D-dimer FEU/DDU, troponin, and similar) stop and go to review; no silent conversion.
- `decimals` (0–2 per item; integer analytes / scales 0) lives in the global dictionary; do not force 1–2 decimals everywhere.

### Analysis-entry missingness drop

- The analysis-entry layer drops columns with **strictly >50%** missing. If `Split` exists, compute missingness on `train`; otherwise use the whole analysis cohort.
- Never drop `Patient_ID`, `Split`, `Group`, outcome, or time columns.
- The drop happens at the analysis entry: the pipeline must not mutate the input workbook. The pipeline keeps the machine receipt at `ref/qc_missingness_drop.json` (dropped columns and missing rates); the release / QC step mirrors those dropped columns and rates into the workbook `meta` / `qc` (`meta` workbook key `dropped_columns`, or a `qc` row). The source layer and library keep the columns.
- The same dropped columns are removed from the Cox source frame (`cox_source`), so Cox cannot reintroduce a dropped column; the pre-filter baseline frame follows the post-drop column list. Gate D104.
- The `clean-data` base layer itself does not drop columns. Missingness between 20% and 50% is still large-area and asks the owner before imputation (SSOT: `02_data-processing/base/clean-data/impute/MODULE.md`).
- Historical projects are not changed unless the owner names the migration.

### Release and snapshots

- Clinical, multimodal (for example `rad`), and QC are controlled together in one entry-layer workbook; do not invent a separate version number per source, and do not keep historical versions as several dated root tables.
- The formal version number is the date the whole workbook was released, in `YYYY-MM-DD` form. The root formal entry stays `{短码}.xlsx`; do not write the date into that file name, or `INPUT` breaks.
- After each whole-workbook lock the root file name stays unchanged, and a snapshot `{短码}-YYYY-MM-DD.xlsx` is saved under `ref\data\`. A second lock on the same day uses `{短码}-YYYY-MM-DD-2.xlsx`, and so on. Working temporary backups may keep the existing `bak-` naming; they do not replace a formal snapshot.
- The `changelog` sheet is retained at the entry layer and does not enter statistics: record at least `release_date`, `sheets_changed`, `n`, `reason`, `snapshot`. Current as-of dates (`clin_asof`, `imaging_asof`, `qc_asof`) live in `meta`. Do not invent new ini keys for versioning.
- A newly arrived source table or modality export is archived under `ref\data\` first; after QC and the entry-layer writes, do one whole-workbook release and snapshot. Do not stuff raw imaging or oversized exports into this formal workbook.
- This clause is a tidying target; for historical projects that already run end to end, add snapshots and `changelog` only when the owner names the tidying. Keep the existing 「数据版本变了，受影响的分析须标记重跑」; do not delete it.

## 3 Analysis unit

- One row represents one analysis unit only, stated clearly in the ledger / `merge_notes` / codebook (for example one row per patient, per image, per lesion).
- If a row is an image or a lesion, keep a separate patient-level key (outpatient number, pathology number, and so on) for splitting and clustering; do not use an image number that is one-to-one with the row, or a row-level `Patient_ID`, as the patient-level `split`.
- `n` must match the analysis unit: image-level and patient-level counts must not be reported as one and the same `n`.

## 4 Label layer

- Gold standard, group, endpoint, and physician / model diagnosis must first be coded into **one shared English category set** before they are written into the ini outcome / group keys.
- Free-text gold standard: keep the raw text column and add a coded column; do not overwrite the raw text.
- Columns still being collected stay in the table, but do not start a run on them as a complete cohort, and do not report formal numbers from them.
- **Cell contents of the standard main workbook are written in English** (categorical values, diagnostic labels, and free text that enters the root main workbook must be translated or coded into English). Headers may keep the project's existing column names (Chinese or English), but do not write untranslated Chinese values into analysis cells. Collection base tables and source tables under `ref\data\` (or the `ref\` root) may keep their source language; Chinese raw text stays in the source table or an extra column. An existing English value must not be overwritten with an unchecked translation. This file is a tidying target; for historical projects that already run end to end and still hold Chinese in cells, migrate to English only when the owner names the tidying.
- Multiple outcome columns are allowed; `meta` marks `outcome_candidate`. `settings.ini` `OUTCOME_COLS` remains the runtime selector, and a gate / consistency check must ensure every selected outcome is `meta`-marked. Outcomes are never predictors.
- Identity columns (identity numbers, `Name`, `StudyDate`) live in `phi` and are never predictors or analysis columns. Under v1 analysis sheets do not carry them.

### IHC

When IHC is written into the entry layer (the standard main workbook): if the source cell has a concrete number (for example Ki67 `0.30` or a percentage), the analysis cell keeps the number only and the unit goes in the header; with no number, use the English binary `Positive` / `Negative`, with categorical missing `Missing`. When one cell holds both a number and a positive/negative call, the analysis cell takes the number. Raw text stays in the source table or an extra column. Existing English `Positive` / `Negative` is not overwritten. Do not code a positive as a fake number. A tumor-marker detection limit (for example `<2.00`) is still taken as the threshold number; this clause does not apply to it.

Merging when there is no number: any `+` (`1+` / `2+` / `3+`, or 「+」) is recorded as `Positive`; 弱阳, 局灶阳, patchy, `Focal_positive`, `±` are recorded as `Positive`. `-` / `－` / `—` / 阴性 / 未见 are recorded as `Negative`. ARID1A-type 「缺失 / 保留」 markers: 缺失, 失表达, `Focal_loss` / 局部缺失 are recorded as `Negative`; 保留, `Retained`, 正常表达 are recorded as `Positive`. Two results in one cell (semicolon and so on) that fall on the same side are merged; when they conflict the analysis cell is left empty and the raw text goes to an extra column or the log; do not pick one on your own, and do not fill `Negative` as if blank. `未查` / `未做` / blank in binary IHC is recorded as `Missing`, not `Negative`; record `reader = doctor` in `meta` for manual interpretation. The old rule that a blank binary IHC cell meant `Negative` is retired: source-layer originals are not changed, and historical projects that already run end to end migrate only when the owner names the tidying. Numeric markers (for example Ki67) must not be filled `Negative`, `Missing`, or `0`; markers that are not a positive/negative binary (for example p53 `Wild_type` / `Mutant`) must not be filled `Negative`; non-IHC columns such as lymph-node status are not covered. The mapping table is [`ihc-coding.md`](ihc-coding.md).

## 5 Config layer

- Fill only keys the module already has; do not invent ini key names. Common I/O keys: `INPUT`, `RAD_SHEET` / `CLIN_SHEET` / `QC_SHEET` / `ICC_SHEET`, `RAD_ID_COL` / `CLIN_ID_COL`, `GROUP_COL_KEYWORD`, `OUTCOME_COLS`, `SPLIT_COL`, `EXCLUDE_FILE` (and the exclusion-related keys).
- `OUTCOME_COLS` / `GROUP_COL_KEYWORD` must match the entry-table column names and the positive label; every selected outcome must be `meta`-marked `outcome_candidate`. The ID column is the label column; `LABEL_COL` is retired from new docs and ini (legacy read only).
- Write `SPLIT_COL` (usually `split`) only when there is an internal split, with values `train` / `test`; `validation` means an external centre, external time point, or external scanner only, so do not randomly carve one part out of the same pool and call it a validation set. With no split, leave `SPLIT_COL` empty and do not add a `split` column on your own.
- Do not write `EXCLUDE_FILE` as the main workbook itself; if it is the same file as the main workbook, must confirm that the exclusion uses the named sheet / column.
- **Until the ini is complete and the gold standard is coded, do not run formal statistics and do not revise the manuscript.**
- Formal numbers come only from the results produced by that project's `settings.ini`, root data, and `MY-CODES` modules; do not hand-calculate, hand-assemble, or substitute a leftover old figure or log for the formal landed result.

## 6 Pre-stats alignment (required)

Before starting `stats-analysis` or console statistics, check against that project's ini, not against memory or the default:

1. Read the I/O keys in `ref\settings.ini`: `INPUT`, sheet names, ID columns, outcome and group keys, `SPLIT_COL` (if any), `EXCLUDE_FILE` (if any).
2. Confirm the file `INPUT` points at exists, and that sheet names, headers, and ID columns match the ini **character for character**, and that `cln` / `rad` align by ID. Confirm `phi` is not referenced by the ini.
3. Confirm the gold standard / group / endpoint have been coded per the label layer, the analysis unit is stated, and the selected outcomes are `meta`-marked.
4. On a mismatch, tidy the main workbook first, or ask the owner to name the ini change. Do not change shared code defaults to accommodate one project, and do not silently change sheet or column names of a historical project that already runs end to end.
5. After it passes, move on to `pre-stats-table-hygiene` and formal statistics.

A project that already runs end to end but whose sheet names or ID spelling differ from the section 2–3 defaults (for example `CTA` / `RawData` / `analysis`, `subject_id`) only needs its ini and tables kept consistent. Migrate to the default only when the owner names the structural change.
