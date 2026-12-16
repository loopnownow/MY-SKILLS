# Statistical workflow and data-processing traceability

Canonical for 02 analysis workflow, light data traceability, result handover to 05, and 00 routing checks. Not a new fine ID. Statistics stay in `02_data-processing` (no `04` seat). Software-agnostic: do not make SPSS or any one engine a core dependency.

Merge into existing design-lock, `settings.ini`, results HTML, pre-stats hygiene, and G-STATS. Do not create a parallel Research Design Lock, a new Gate id, a `raw/processed` project scaffold, or a YAML manifest platform.

## 1. Design lock and analysis mode

Pre-stats lock stays in `03_research/base/design-study/references/design-lock.md` (`ref/design-lock.md`, owner-accepted). 00 already stops the statistics SOP when the lock is missing.

02 must not change a locked primary outcome, inclusion/exclusion, analysis population, pre-specified covariates, missing-data strategy, or primary model because a model failed, a P value was large, or the sample was thin. Propose an alternative only with the reason, the statistical consequence, and whether the research question would change; wait for CC to confirm. Record deviations (what changed, why, impact, approval).

Mark every analysis as one of:

- **Confirmatory:** pre-specified main analysis; report the locked endpoints, model, sample definition, and any deviation.
- **Extended:** pre-specified or confirmed sensitivity, subgroup, interaction, or supplementary analysis; say so, and mind multiplicity.
- **Exploratory:** data-driven or post hoc; label it exploratory in the results HTML, tables, and later prose. Do not write it as confirmatory evidence.

Radiomics feature selection, hyperparameter search, and subgroup mining on the same data are exploratory unless the lock already specified them. Do not upgrade an exploratory finding by restating it as a pre-specified result.

## 2. Dataset and sample-flow records (02 `clean-data`)

Use the existing project-root workbook and that project's `ref/settings.ini`. See `02_data-processing/base/clean-data/references/main-workbook-format.md`.

- A source export or collection sheet is read-only. Do not overwrite it with cleaning. The root `{短码}.xlsx` is the analysis-ready workbook the console reads; keep a raw copy under `ref/` or `ref/data/` when one exists.
- Record exclusions with reasons and counts so the sample flow can be checked against the results HTML.
- Record derived variables, recodes, unit conversions (values stored in SI; per-project old → new conversion recorded in `meta`: `unit_old`, `conversion_factor`, `conversion_offset`, `conversion_source`), and missingness handling (where, how, n affected). Categorical literal `Missing` is missing, not a category.
- The analysis-entry layer drops columns with strictly >50% missing (compute on `train` when `Split` exists, otherwise the whole analysis cohort; never `Patient_ID` / `Split` / `Group` / outcome / time). The pipeline must not mutate the input workbook; it keeps the machine receipt at `ref/qc_missingness_drop.json`, and the release / QC step mirrors the dropped columns and missing rates into the workbook `meta` / `qc`. The same dropped columns are removed from the Cox source frame (`cox_source`). The source layer and library keep them. Gate D104. The `clean-data` base layer does not drop columns; 20–50% large-area missingness still asks the owner (`02_data-processing/base/clean-data/impute/MODULE.md`).
- If the analysis data version changes, mark affected analyses as needing a rerun; do not leave 05 consuming stale HTML.

Official data version is the release date of the root `{短码}.xlsx` (see `02_data-processing/base/clean-data/references/main-workbook-format.md`, release and snapshots). Keep the official filename stable; store dated snapshots under `ref/data/`; the non-stat `changelog` sheet records `release_date`, `sheets_changed`, `n`, `reason`, `snapshot`. Current component as-of dates (`clin_asof`, `imaging_asof`, `qc_asof`) and the workbook keys live in `meta` (one long table with `scope` / `name` / `value`; per-column standard names, units, conversions, enums, roles, and `outcome_candidate`; gate D102). Do not give clinical, multimodal, and QC separate version numbers, and do not put the date in the official root filename.

- Do not invent a second directory tree or a standalone dataset-manifest database.

## 3. Statistical result contract

The project's executed results artifact landed by MY-CODES in this run (and the tables it emits), plus `settings.ini` for `VAL_MODE` and column keys, are the single source of numbers for 05, figure captions, and QC. Results produced by agents / MY-CODES default to PDF; when a human runs statistics from the HTML UI, results still default to HTML. HTML remains the UI / human-run product and a check draft; the number source is the landed MY-CODES artifact, not the HTML format as such. 05 does not recompute or transcribe a second set of numbers from raw software output. 00 G-STATS already forbids inventing n or AUC when the landed results artifact is missing. Agents / LLM doing subproject / project statistics, when main data exists, and for 02 QC / advance, must use MY-CODES: that project's `ref/settings.ini`, the project-root workbook, and `{code_modules}`. Do not substitute LLM / agent hand calculation, hand assembly, or project-local throwaway-script numbers for the official landing. Review, checking, QC articles, 07 response, and 02 base may hand-calculate according to the relevant `{SKILLS}` base, only for checking and critique; they must compare against the formal results, must not change official numbers, and must not write them into the manuscript as new results. Hard rule: `{RULES}/zones/zone-projects.md` (现行分析数字). Additions, changes, or moves under `{code_modules}` need CC's personal approval, with a detailed item list first.

Each formal analysis should state, in or next to that landed results artifact: analysis mode; analysis population and n (included / excluded with reasons when exclusions occurred); method and model specification; software and version when known; effect measure with estimate, 95% CI, and P when that model reports them. Leave inapplicable fields empty or `not_applicable`; never fill a missing field by guessing.

Model-specific fields must not be flattened to a generic estimate and P only. When the analysis includes that model, the landed results artifact or its tables must carry, or explicitly mark as `not_applicable`:

- Logistic / linear / Cox: OR, coefficient, or HR with 95% CI and P; for Cox, the proportional-hazards check; for logistic, calibration when a prediction model is claimed.
- ROC / AUC: AUC and 95% CI, sensitivity, specificity, the threshold and how it was chosen.
- Calibration: intercept, slope, and curve (Brier when used).
- DCA: threshold range, net benefit, and the comparison strategies.
- Validation: internal vs external, resampling or split rule, train / test n. `validation` remains an external set only.
- Radiomics / ML: feature-selection steps, split, leakage check, and (when reported) stability or tuning range.
- Seed: write `SEED` in that project's `ref/settings.ini` `[repro]` and record it in the run receipt; official numbers must come from a run that used that ini seed (hard rule: `{RULES}/zones/zone-projects.md` console and `ref\settings.ini`).

Lab pipeline hard rules and `VAL_MODE` stay in `02_data-processing/advanced/analysis/pipeline.md`. Reporting checklist: `02_data-processing/qc/report-checks.md`. 00 HTML gate: `02_data-processing/qc/html-results.md`.

## 4. Feasibility statuses (not a new gate)

Before or during formal tests, 02 judges whether the data, design, assumptions, and interpretation boundary support the planned analysis. This is not a new G- id; it sits in pre-stats hygiene, the design lock, and the pipeline.

- **PASS:** proceed as locked.
- **PASS_WITH_LIMITATION:** proceed, and record the limitation in the HTML / QC note.
- **REVISE_REQUIRED:** stop and ask CC; the plan must change.
- **BLOCKED:** do not run this analysis under the current data or design.

Do not treat “the model converged” as sufficient evidence it is appropriate. Do not auto-drop a variable only because it has many missings. Distinguish association, prediction, and causal claims. A prediction model that claims clinical use needs more than AUC (calibration and, when relevant, DCA).

Test choice: `02_data-processing/base/stats-analysis/references/test_selection_guide.md`.
