---
name: "clean-data"
domain: "02_data-processing"
trigger: ["Excel", "CSV", "临床数据", "表头", "缺失值", "ID", "队列"]
inputs: ["clinical_table"]
outputs: ["qc_notes", "analysis_ready_table"]
quality_control: "headers; missingness inventory; unique patient ID; patient-level split; pre-stats structural hygiene"
owner: "02_data-processing/base/clean-data/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Clinical tables (Excel / CSV)

Thin contract for clean-data: scope, bans, phase names, and pointers. The house working method and the revision authority live in `02_data-processing/advanced/`; pack data (`references/`) stays beside it as data.

**clean-data** front: research **clinical Excel/CSV** — headers, missingness, ID integrity, and cohort columns. Nested `impute/` points at the fill/outlier code in `{code_model_validation}`. Writing the workbook itself (formulas, styling, formatting) is ordinary `openpyxl` work — do it in the analysis script, not here.

Imaging data-availability statements live in `preprocess-imaging` [`data.md`](../preprocess-imaging/references/data.md), not here. Column semantics for ingest — the 22-column source dictionary, measured alias table, value enums, the six per-sheet questions, and the **Standard column dictionary v1** — live in [`references/column-dictionary.md`](references/column-dictionary.md); the gates stay in this MODULE. Entry-layer sheets (`meta` / `phi` / `changelog`), v1 value domains, SI units, and the analysis-entry >50% drop rule live in [`references/main-workbook-format.md`](references/main-workbook-format.md).

Tables that report **only aggregates** (n, mean(SD), AUC, sens/spec, P) are not clean-data input: reconstruct subject-level **synthetic** rows per [`restore-from-summary.md`](../../advanced/restore-from-summary.md).

## Mission

Turn one clinical workbook into an analysis-ready table whose header, ID, cohort and missingness are proven, not assumed; write the QC note that later stages rely on. It does not model, select, or report.

Out of scope: LASSO / nomogram / ROC / DCA (`stats-analysis`); fill/outlier implementation (`impute/`); formulas/styling; HIS/EMR credentials; reporting checklists.

## Input

Minimum: the workbook (xlsx/csv) + which sheet + the analysis unit (usually patient). The three required columns below must exist or be mapped by the user. If the split column exists but its semantics are unclear (train/test vs external validation), ask before touching it.

For a lab subproject, that workbook is the root main workbook named in the project's `ref/settings.ini` (`INPUT`, sheet names, ID columns). Fill and align it per [`references/main-workbook-format.md`](references/main-workbook-format.md) before the header / ID / cohort pass below.

## Required columns

1. **Patient ID** — one identifier per analysis unit, a pseudonym or `fuid`, never a name. Keep as text (`dtype={id_col: str}`) so leading zeros survive. Identity fields, `Name`, and `StudyDate` live in the `phi` sheet, not in analysis sheets.
2. **Split / cohort** — `train` / `test`. **Validation = external only** (another centre, time, or device). Never carve a random slice of the same pool and call it validation. Never label the train set "Development set".
3. **Outcome** — the endpoint column(s) used later; multiple outcome columns are allowed. `meta` marks each `outcome_candidate`; `settings.ini` `OUTCOME_COLS` remains the runtime selector and every selected outcome must be a `scope=column` row with `outcome_candidate=true` (gate D102). Do not recode an outcome after seeing test AUC.

Optional but usual: site, timepoint, visit date, exclusion flag. Group-stratified impute also needs a group column ([`impute/`](impute/)).

## Workflow (decision nodes)

1. **Identify** file, sheet, analysis unit and the three required columns.
2. **Header pass**: header = raw first data row after dropping title/spacer rows; unique non-empty names; units recorded; normalise before judging (`\xa0`/spaces, full-width, peel units off the name, Chinese name wins on variants); never merge semantically different columns; name empty cells explicitly (`col_<i>`). Check the 22-column source dictionary and the Standard column dictionary v1. Store values in SI; record old → new unit conversion in `meta`.
3. **Missingness inventory before imputing**: columns with NA, total missing cells, block vs scattered; missing rate first, cause second (a fixable block layout is not missing data). Categorical literal `Missing` is missing, not a category. The base layer does not drop columns; the analysis-entry layer drops columns with strictly >50% missing (train-based when `Split` exists, otherwise whole cohort; never `Patient_ID` / `Split` / `Group` / outcome / time; the pipeline keeps the machine receipt `ref/qc_missingness_drop.json`, the release / QC step mirrors the dropped columns and rates into `meta` / `qc`, and the pipeline does not mutate the input workbook; gate D104).
4. **ID pass**: unique at the declared unit; duplicates stop and are resolved, never averaged; joins on ID (+timepoint), never row index; a name alone is never a key. IDs are pseudonyms / `fuid`, and identity fields stay in `phi` (never in `cln` / `rad` / `qc` / `icc`). When the join key is not yet in the table, climb the ladder in [`references/identity-keys.md`](references/identity-keys.md): a study key (`StudyUid`) or an accession / check number outranks every patient key, and cohort membership is proven by intersecting keys, never by name, pinyin, age, date, ID shape, or file name. When age or sex is derived from a mainland China 18-character resident ID, keep the ID as text and accept a checksum character `X` (`[0-9]{17}[0-9Xx]`); never gate on `\d{18}`, which silently drops every `X`-ending ID. Derive the birth date from characters 7-14 and sex from character 17 (odd male, even female), and record every excluded row with its reason. A shorter registration or inpatient number (e.g., 10 digits) is not a resident ID; never derive age or sex from it.
5. **Split / leakage pass**: split patients, not rows/lesions/slices; after the split, every data-dependent step fits on the train split only; validation means external.
6. **Pre-stats structural hygiene review** (required before `stats-analysis`, on the analysis-ready clinical table): extend the missingness inventory already taken in step 3 — do not start a second missingness system; in the same pass, inventory implicit missing tokens such as 未查 / 空 / `.`. Check column format uniformity (one column, one dtype / unit / codebook: mixed number/text, mixed date formats, units written inside cells). Flag only structurally impossible values (negative age, a proportion >100%, impossible dates). Do not cite concrete laboratory reference intervals in base (no ALT / Hb cutoffs here; lab analyte range review is advanced + `{lib_root}\_lab-ref-ranges\`). Write an evidence table into the workspace review ledger (column, issue type, n/examples, blocking or not). Do not silently impute, drop rows, or coerce types to tidy the table. Do not self-declare "QC passed".
7. **Write the QC note** (shape, dtypes, missingness table, ID verdict, split verdict, hygiene evidence table + ledger pointer), then hand off the table + note to 00 S2. Fill/outliers → `impute/`; formal tests wait on 00 S2 (see `stats-analysis`).

Workspace review ledger (this is not the cleanup ledger below): keep it in the project workspace (default `ref/review/pre-stats-hygiene-ledger`, table or TSV; do not pre-create an empty file). Do not re-review data already reviewed in that ledger. If there has been manual correction, re-review only the corrected portion.

## Constraints (never)

- **No LASSO / paper model fitting** here — preparation only.
- No column drop at the clean-data base layer: the >50% missing-column drop happens at the analysis-entry layer per `references/main-workbook-format.md`; the base layer keeps the column and records its missingness. The pipeline receipt is `ref/qc_missingness_drop.json`; the release / QC step mirrors the dropped columns and rates into `meta` / `qc`; the same dropped columns are removed from the Cox source frame (`cox_source`). Gate D104.
- Never treat the categorical literal `Missing` as a category when inventorying or imputing.
- **No HIS login** and no hospital-system passwords, tokens, or VPN secrets in this pack or in table files.
- Never invent or "repair" a missing value, ID, or cohort membership to make the table tidy.
- Do not fabricate data. Do not invent an observed value, an ID, cohort membership, or a replacement number for an implausible or mismatched cell. If the source is absent, leave the cell empty and report the gap.
- Missing values may be imputed, but only under [`impute/MODULE.md`](impute/MODULE.md): record every fill, do not change observed cells, ask the owner before imputing large-area missingness (20–50%), and do not impute a column with more than 50% missing (that drop belongs to the analysis-entry layer).
- An assistant must not change a data value on its own. It may give a suggestion, state what is unreasonable, and state what needs attention.
- Never report a variable or a source as absent before the key ladder in [`references/identity-keys.md`](references/identity-keys.md) is exhausted; when no shared key exists, report the missing key instead of substituting names or dates.
- Never overwrite a source export or collection sheet in place; write cleaning and derived fields to the analysis-ready workbook (or another owner-named file). Record exclusion reasons and counts, plus recodes, unit conversions, and missingness handling (`../stats-analysis/references/analysis-workflow.md` §2).
- Never silently impute, drop rows, or coerce types during the pre-stats hygiene review to tidy the table.
- Never self-declare that hygiene or QC has passed; 00 loads `02_data-processing/qc/pre-stats-table-hygiene.md` at Gate (S2). Specialists do not self-invoke `qc/`.
- Do not re-review data already reviewed in the workspace hygiene ledger; after a manual correction, re-review only the corrected portion.
- Never force a person onto every row; the person-ID column may legitimately be NULL in most sheets.
- Never drop or fill columns on a modeller's NA threshold here; the analysis-entry >50% drop belongs to the analysis layer, and large-area missingness (20–50%) still asks the owner before imputation (`impute/MODULE.md`).
- Never treat imaging `data.md` as this fine id's body.
- Formula recalc / error scan on a hand-built workbook goes to `{code_model_validation}\recalc_xlsx.py`, not a manual recheck.

## Output and handoff

- Analysis-ready table + short QC note: sheet/shape/dtypes, header verdict, units, missingness table (block vs scattered), ID uniqueness, split semantics, pre-stats hygiene evidence table and workspace ledger pointer.
- Handoff: table + hygiene note to 00 S2 (`02_data-processing/qc/pre-stats-table-hygiene.md`); missing/outlier implementation → `clean-data` `impute/`; formal tests → `stats-analysis` only after that S2 pass (or a documented `NOT_APPLICABLE`); radiomics/leakage audit on feature matrices → `stats-analysis`; imaging I/O + availability statements → `preprocess-imaging`; reporting checklists → `05_manuscript/qc/check-reporting/`. Lab analyte range review is not in base: see `02_data-processing/advanced/lab-ref-review.md` + `{lib_root}\_lab-ref-ranges\`.

## Disk and ledger cleanup loop

When this fine id is used to clean or reconcile tables on disk (not the header / ID / cohort pass above), close the loop in five steps:

1. Read-only evidence of the current baseline.
2. Read-only scan that writes a candidate TSV.
3. Dry-run plus a ledger skeleton, with no execute yet.
4. After the owner agrees, run with an explicit `--execute`.
5. Re-run the gates and paste the raw output.

After execute, the on-disk file count and byte total must match the baseline except for additions that are already on the ledger. Do not use `mtime` to decide which copy is newer; cleanup of duplicate files (often under `ref\tmp\` backups, kept by default) must be named by the owner.

Ledger reconciliation has three states:

- On disk but missing from the ledger → add a row and set `needs_owner=1`.
- In the ledger but missing on disk → keep the row and note where it went.
- Counts disagree → recompute from the disk.

Gates must not skip or go false-green. Moves are always "to `{DEL}` + ledger". Empty directories
are removed only after a confirmed 0-file check. Unowned staging is neither a project tree nor an
archive, and the folder name may carry PHI: assign ownership or pack it before moving. HIS /
Selenium scrape implementations stay out of this skill and out of the repo; only offline replay
acceptance belongs here (same wall as `{RULES}\core\network-security.md`). An archive is not encryption;
identifiers printed by a gate are a warning, not a reason to send the file out; de-identification
needs the owner to name it.
