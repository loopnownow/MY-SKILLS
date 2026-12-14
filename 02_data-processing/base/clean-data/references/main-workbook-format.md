# Subproject-root main workbook fill standard (pre-stats)

Companion to `02_data-processing/base/clean-data/MODULE.md`: this file sets the layered structure of the standard main workbook **before statistics** (source layer / entry layer / analysis unit / label layer / config layer) and how it aligns with that project's `ref\settings.ini`. Header cleaning and the 22-column dictionary → `column-dictionary.md`; column roles (skip / force-include) → `02_data-processing/base/stats-analysis/references/clin-column-roles.md`; analysis gates and the ID policy SSOT → `02_data-processing/advanced/analysis/pipeline.md` and `02_data-processing/qc/pre-stats-table-hygiene.md`. The family-library 「主表」 merge convention is not here.

Fact authority: that project's executed results HTML, plus the I/O keys of its `ref\settings.ini` (`INPUT`, sheet names, ID columns, `LABEL_COL`, outcome / group keys). This file is the new-project default and the tidying target; it does not force-flatten historical exceptions that already run end to end.

Treat the standard main workbook as the **statistics entry**, not a bound volume of all raw material. Source tables are archived read-only; the root `{短码}.xlsx` is the one the console and `MY-CODES` read; formal numbers come only from the results HTML produced by that project's `settings.ini`, root data, and `MY-CODES` modules.

## 1 Source layer

- Exports / collected originals are read-only; do not overwrite-clean on the original.
- Archive by dated name into the `ref\` root or `ref\data\` (for example `wj2-20261205.xlsx`).
- A dated archive of a source table marks only the date that original was received or exported; it is not the entry layer's formal release number.
- Chinese or other source-language text may stay in the source table; when it must enter analysis, add a coded column or an English column at the entry layer; do not overwrite source-table cells.
- Exclusion reasons and counts must reconcile with the sample flow; derived variables, recodes, unit conversions, and missing-data handling must be recorded. When the data version changes, mark affected analyses for rerun. Do not build a second `raw/processed` scaffold or a standalone YAML manifest (`02_data-processing/base/stats-analysis/references/analysis-workflow.md` §2).

## 2 Entry layer

- The main workbook lives at the subproject root: `{lab_root}\<stage>\<project>\<project>.xlsx`, with the file name matching the folder short code. This root copy is the analysis entry the console and statistics read; do not move the root xlsx without the owner naming it.
- `INPUT` holds that file name relative to the project root (for example `wlz_MCI.xlsx`); do not write a retired drive letter or an old Git root. In general do not point `INPUT` at `ref\tmp` or at an untidied Chinese file name; if this round's analysis must use a derived subset (for example `ref\tmp\` or `*_mean.xlsx`), `INPUT` must point at the one **actually used this round**, and the relation between the two is written in `ref\README.md` or the ledger; do not mix them silently.
- An empty `INPUT` counts as not started (rule: `{RULES}\zones\zone-projects.md`). Do not put an untidied draft path there to pretend the run has started.
- Statistical output, results HTML, intermediate summary tables, univariate tables, and correlation matrices are not the main workbook; do not promote them to the subproject root as `INPUT`, and do not stuff them into the entry workbook or overwrite the root master.
- New-project default sheet names follow, **with this exact case**, and must match the ini character for character:

| Sheet | Purpose | When needed |
|---|---|---|
| `cln` | clinical sheet | almost always |
| `rad` | radiomics or imaging-parameter sheet | when radiomics / quantitative imaging features exist |
| `qc` | extraction / preprocessing QC | when repeatability or extraction QC exists |
| `icc` | ICC results | when intra / inter ICC exists |

- When there is no radiomics and clinical plus quantitative parameters already sit in one sheet (for example `RawData` only), follow the sheet names already written in that project's ini; do not build empty `rad` / `cln` just to match the default.
- When `qc` / `icc` are unused, leave the matching ini keys empty; do not write the string `null` as a fake sheet name.
- Extra worksheets are allowed (crosswalk ledger, merge notes, codebook, `changelog`, internal/external split subsets, backfill notes, fill logs, second modality). Statistics read and write only the sheets named in the ini; an extra sheet must not be renamed to hijack `cln` / `rad`.
- For a new project do not use `Sheet1` (or a Chinese notes page) as the statistics entry. It may stay during collection, but before statistics start it should be tidied into the sheets above (or the project's agreed sheet names) and the ini updated.
- The **first row of every statistics-entry sheet is the header**. Do not leave a title row or a blank row above the header.
- **The first column is the identity key**, with a column name exactly the project's `CLIN_ID_COL` / `RAD_ID_COL`. `cln` and `rad` use the same ID set and the same spelling (including case and underscores); do not have `Patient_ID` on one side and `patient_id` on the other.
- New projects recommend `Patient_ID`. A workbook already exported from DICOM and entirely `PatientId` may keep it. Both are legal; do not mix them inside one project. On finding `Pateint_ID`, correct the spelling only in that project (to the `Patient_ID` or `PatientId` that table already uses); a skills wording change must not batch-rename other projects.
- Read and write IDs as text, keeping leading zeros. A name cannot stand in for an ID. `LABEL_COL` defaults to that project's ID column; do not default it to `Name`. Name columns use `Name` / `PatientName` and are not predictors (detail: `02_data-processing/base/stats-analysis/references/clin-column-roles.md`).
- A header may carry a unit; numeric cells keep the number only, with no unit inside the cell (cleaning detail: `column-dictionary.md`).
- Do not use a secrets page, an HIS password, or a redundant directly-identifying identity page as a statistics-entry sheet. If a collection base table carries names, the statistics entry still keys on the ID column.
- A separate worksheet named exactly `PHI` may be added to the root `{短码}.xlsx` for that project's patient sensitive fields: name, phone, national ID, and address (MY-RULES `My rule.md` §P1). It is not a statistics-entry sheet, is not written into `settings.ini`, and statistics do not read it. Its first column is the project's existing ID column, aligned with `cln` and `rad`. Analysis sheets keep the ID and do not keep name, phone, national ID, or address. Inpatient and outpatient numbers are not forced onto `PHI` by this clause. Existing projects are not given this sheet and are not stripped of those columns unless the owner names that tidying. A dated snapshot under `ref\data\` copies the whole workbook, so a snapshot that contains `PHI` stays on this machine and is not sent out.
- When sheet names and the ini disagree, tidy the main workbook first, or ask the owner to name the ini change that round. Do not guess sheet names inside an analysis script, and do not change shared module defaults to accommodate a messy table. For historical projects that already run end to end, do not batch-change structure without the owner naming it.

### Release and snapshots

- Clinical, multimodal (for example `rad`), and QC are controlled together in one entry-layer workbook; do not invent a separate version number per source, and do not keep historical versions as several dated root tables.
- The formal version number is the date the whole workbook was released, in `YYYY-MM-DD` form. The root formal entry stays `{短码}.xlsx`; do not write the date into that file name, or `INPUT` breaks.
- After each whole-workbook lock the root file name stays unchanged, and a snapshot `{短码}-YYYY-MM-DD.xlsx` is saved under `ref\data\`. A second lock on the same day uses `{短码}-YYYY-MM-DD-2.xlsx`, and so on. Working temporary backups may keep the existing `bak-` naming; they do not replace a formal snapshot.
- Add a `changelog` sheet at the entry layer that does not enter statistics (it must not be renamed to hijack `cln` / `rad` / `qc`). Record at least: `release_date`, `sheets_changed`, `n`, `reason`, `snapshot`, plus `clin_asof`, `imaging_asof`, `qc_asof` (each source's data as-of date). Do not invent new ini keys for versioning.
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
- Identity columns such as name are not predictors.

### IHC

When IHC is written into the entry layer (the standard main workbook): if the source cell has a concrete number (for example Ki67 `0.30` or a percentage), the analysis cell keeps the number only and the unit goes in the header; with no number, use the English binary `Positive` / `Negative`. When one cell holds both a number and a positive/negative call, the analysis cell takes the number. Raw text stays in the source table or an extra column. Existing English `Positive` / `Negative` is not overwritten. Do not code a positive as a fake number. A tumor-marker detection limit (for example `<2.00`) is still taken as the threshold number; this clause does not apply to it.

Merging when there is no number: 弱阳, 局灶阳, patchy, `Focal_positive`, `±` are recorded as `Positive`. ARID1A-type 「缺失 / 保留」 markers: 缺失, 失表达, `Focal_loss` / 局部缺失 are recorded as `Negative`; 保留, `Retained`, 正常表达 are recorded as `Positive`. Two results in one cell (semicolon and so on) that fall on the same side are merged; when they conflict the analysis cell is left empty and the raw text goes to an extra column or the log; do not pick one on your own, and do not fill `Negative` as if blank. The mapping table is [`ihc-coding.md`](ihc-coding.md).

A blank in binary IHC (not done or not recorded) is filled into the analysis cell as `Negative`, but a 「原为缺失」 record must be kept: source-layer originals are not changed; the entry layer records every cell in an extra table or log with `Patient_ID`, column, raw text (empty), written value `Negative`, rule. Do not write these fills as formal clinical results. The following blank values are not subject to "Blank means negative": numeric markers (for example Ki67) must not be filled `Negative` or `0`; markers that are not a positive/negative binary (for example p53 `Wild_type` / `Mutant`) must not be filled `Negative`; non-IHC columns such as lymph-node status are not covered by this clause. This file is a tidying target; for historical projects that already run end to end, migrate to it only when the owner names the tidying.

## 5 Config layer

- Fill only keys the module already has; do not invent ini key names. Common I/O keys: `INPUT`, `RAD_SHEET` / `CLIN_SHEET` / `QC_SHEET` / `ICC_SHEET`, `RAD_ID_COL` / `CLIN_ID_COL`, `LABEL_COL`, `GROUP_COL_KEYWORD`, `OUTCOME_COLS`, `EXCLUDE_FILE` (and the exclusion-related keys).
- `LABEL_COL` equals the ID column; `OUTCOME_COLS` / `GROUP_COL_KEYWORD` must match the entry-table column names and the positive label.
- Write `SPLIT_COL` (usually `split`) only when there is an internal split, with values `training` / `test`; `validation` means an external centre, external time point, or external scanner only, so do not randomly carve one part out of the same pool and call it a validation set. With no split, leave `SPLIT_COL` empty and do not add a `split` column on your own.
- Do not write `EXCLUDE_FILE` as the main workbook itself; if it is the same file as the main workbook, must confirm that the exclusion uses the named sheet / column.
- **Until the ini is complete and the gold standard is coded, do not run formal statistics and do not revise the manuscript.**
- Formal numbers come only from the results produced by that project's `settings.ini`, root data, and `MY-CODES` modules; do not hand-calculate, hand-assemble, or substitute a leftover old figure or log for the formal landed result.

## 6 Pre-stats alignment (required)

Before starting `stats-analysis` or console statistics, check against that project's ini, not against memory or the default:

1. Read the I/O keys in `ref\settings.ini`: `INPUT`, sheet names, ID columns, `LABEL_COL`, outcome and group keys, `SPLIT_COL` (if any), `EXCLUDE_FILE` (if any).
2. Confirm the file `INPUT` points at exists, and that sheet names, headers, and ID columns match the ini **character for character**, and that `cln` / `rad` align by ID.
3. Confirm the gold standard / group / endpoint have been coded per the label layer, and the analysis unit is stated.
4. On a mismatch, tidy the main workbook first, or ask the owner to name the ini change. Do not change shared code defaults to accommodate one project, and do not silently change sheet or column names of a historical project that already runs end to end.
5. After it passes, move on to `pre-stats-table-hygiene` and formal statistics.

A project that already runs end to end but whose sheet names or ID spelling differ from the section 2–3 defaults (for example `CTA` / `RawData` / `analysis`, `subject_id`, `LABEL_COL=Name`) only needs its ini and tables kept consistent. Migrate to the default only when the owner names the structural change.
