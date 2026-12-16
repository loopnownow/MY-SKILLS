# stats-analysis — thin standing digest

Bank proposal source: Downloads `Grok会话-技能草案-20261024.md` → archived under `{DEL}\harvest-park\by-fine-id\`. **Not** a new registry fine-id. Cap stays `base/stats-analysis`. Lab detail SSOT: `pipeline.md` (+ writer deltas in `methods.md`); generic knowledge in the base references.

## elements
- **Table 1:** three-row header (group / variable / n); Significance column immediately after P; categorical → positive % only.
- **Multivariable tables:** show all entered features, not only significant rows.
- **DeLong:** paired model-comparison **p** columns live in `ROC summary — train & test`; drop meaningless `Thr source`. AUC **CI** stays 1000-bootstrap — DeLong is not the CI.
- **Type inference (all lab sub-projects):** all-numeric column → continuous by default; English/roman/ordinal tokens stay categorical; override via `CLIN_FORCE_CATEGORICAL` / `CLIN_FORCE_CONTINUOUS`.
- **Clinical column roles:** identity, `Group`, current and sibling `OUTCOME_COLS`, and outcome-defining columns are system-skipped (not predictors). Under standard v1, `Name` / `StudyDate` / identity numbers live in `phi` and are never analysis columns (`cln` / `rad` / `qc` / `icc`); `LABEL_COL` is retired — the ID column is the label. `meta` marks `outcome_candidate`, `OUTCOME_COLS` remains the runtime selector, and every selected outcome must be a `scope=column` row with `outcome_candidate=true` (gate D102). Reader columns stay out of Table 1 and the model unless the owner names them in. Unused manuscript labs are not routinely skipped. List: `pipeline.md` (IDs and columns) and `02_data-processing/base/stats-analysis/references/clin-column-roles.md`.
- **Redundancy filter (optional, state it):** radiomics counterpart filter by `|r|` at a pre-specified cutoff (e.g. 0.75), greedily dropping the lower-variance member of each surviving pair; it is a **second** filter after ICC ≥ 0.75, not a substitute. If the cutoff differs from the lab default, write the number in Methods.

## process
- Always report train | validation side-by-side; never merged-only results.
- Default pairwise group comparisons; external validation → split inside external; `VAL_MODE` / `EXTERNAL_VAL_MODE` default = `lock_threshold` (independent; missing train lock -> unlocked raw AUC, no eval-y GLM); `apply_formula` = recalibration/threshold adaptation (not independent external); `refit` is explicit opt-in model-update only.
- Nomogram vars: hand-picked first; else Multivariate P<0.05 features.
- Skip re-running QC when results already exist.

## cautions
- Nomogram axes must show original string labels (incl. merged multi-level), never 0/1/2/3 codes; FIGO stays Roman.
- Do not change outcome / inclusion / cutoff / covariates / missingness “to make it run”.
- When analysis finds missing values: the analysis-entry layer drops columns with strictly >50% missing (train-based when `Split` exists, otherwise whole cohort; never `Patient_ID` / `Split` / `Group` / outcome / time; the pipeline keeps the receipt `ref/qc_missingness_drop.json` and does not mutate the input workbook; the release / QC step mirrors the dropped columns and rates into `meta` / `qc`; the same columns are removed from the Cox source frame; gate D104); below that, impute and record, or stop and ask for 20–50% large-area missingness; do not silently complete-case or drop columns (SSOT: `02_data-processing/base/clean-data/impute/MODULE.md`, analysis-time policy).
- After an exclusion list fires, re-check denominators (n must drop in lockstep).
- Algorithm library path is `{CODES}` (`GitHub\MY-CODES`) — **not** under `base/stats-analysis/`. Detail: `pipeline.md`, `../../qc/report-checks.md`.
