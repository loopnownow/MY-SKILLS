# Lab clinical + radiomics pipeline rules

Analysis mode, HTML result contract, and feasibility statuses (not a new Gate id): `02_data-processing/base/stats-analysis/references/analysis-workflow.md`.

**Owner:** `02_data-processing`. Implementation lives in gold `{code_modules}` (projects point at it; do not keep a per-project `modules` copy — layout in `{RULES}\core\workspace-layout.md`). Coding conventions → `stats-analysis` + `02_data-processing/advanced/coding.md`.

Formal tests wait on the `clean-data` pre-stats hygiene ledger and 00 S2 (`02_data-processing/qc/pre-stats-table-hygiene.md`). When lab analyte columns exist, review them in `02_data-processing/advanced/lab-ref-review.md` against `{lib_root}\_lab-ref-ranges\`. This file does not restate those checks and does not replace `table-signals.md`.

Do **not** re-select features on the test set. Train-only LASSO / clinical selection. Patient-level split.

## Test-set scoring (`VAL_MODE`)

Features stay locked. Three options, no new screening:

| Mode | What is locked | Test-set threshold | When |
|------|----------------|--------------------|------|
| `lock_threshold` (**default**) | Feature list + coefficients + **training** Youden | Apply the training cut and training calibration | Independent test / external performance (prospective-style lock) |
| `apply_formula` | Feature list + coefficients | Evaluation-layer logistic recalibration + Youden | Recalibration / threshold adaptation — **not** unbiased independent external validation; do not report as standalone external performance |
| `refit` (explicit opt-in only) | Feature list | Refit coefficients on the evaluation layer using that layer's outcomes; Youden on that layer | Model update / refit analysis — **not** independent validation; never report as independent test or external AUC |

Calibration plots for `lock_threshold` / `refit` use the layer's predicted probabilities directly (`plot_calibration(..., recalibrate=False)`). Do not refit a display-only logistic on those layers; `apply_formula` may still recalibrate for display. HL uses the same quantile bins as the curve.

General threshold doctrine (never tune the cut on the test set to maximise accuracy) is in `02_data-processing/base/model-evaluation/references/discrimination-calibration-utility.md`. These three modes are how the lab implements it; the writer-facing deltas are in `02_data-processing/advanced/analysis/methods.md`.

## Live lab modules

Version SSOT is `{code_modules}\__init__.py` `__version__`. Do not restate a different number here.

Do **not** vendor `{CODES}` Python into this skill. Implementation stays in `modules/`.
Paper numbers come from `python -m modules.pipeline` → `Results{subproject}.html` (e.g. `Resultsperfusion.html`). Manuscript numbers come only from that page. `{endpoint}-results.html` and `results.html` are read as well. Habitat-tree `LassoCV` is a coding helper, **not** the paper primary.

| Topic | Live behavior | Not the lab |
|-------|---------------|-------------|
| AUC 95% CI | 1000-replicate bootstrap (`_boot_auc_ci`) | DeLong *intervals* |
| DeLong | Paired model-comparison **p** (Sun & Xu 2014 midranks). `ROC_METRICS` columns `DeLong vs {model}`. | CI method; unpaired DeLong; pROC as the lab runner |
| LASSO | StratifiedKFold **AUC path on TRAIN only** | Nested CV (not implemented) |
| Survival | KM + log-rank always. Optional univariable Cox: `statsmodels` `PHReg`, Breslow. Library default `DO_COX = False`. Contrasts: High vs Low at **train-median** cut, and **per 1 SD**. Report HR, 95% CI, P, N, Events, Schoenfeld `PH_p`. | lifelines / `CoxPHFitter`; multivariate Cox (not implemented); Cox on by default |
| Hosmer-Lemeshow | Quantile bins matching the calibration curve (`DEFAULT_N_BINS = 8`). χ² with **df = G−2**; empty/0-1 expectation bins out of G. Written to `HL_METRICS` + results HTML (`_hl_metrics_html`); **not** drawn on the plot. | HL as the sole calibration claim; HL *intervals*; claiming modules have no HL |
| Calibration `recalibrate` | `plot_calibration(..., recalibrate=True)` default refits a display logistic on that layer then bins (legacy). For `lock_threshold` / `refit` validation layers set **`recalibrate=False`** (use the layer probabilities as-is). | Always recalibrating the locked / refit layer for the figure |
| Primary model | **Combined** (named primary; nomogram in manuscript prose) | Habitat-tree `LassoCV` as the headline model |
| ICC | Radiomics keep if **ICC(A,1) ≥ 0.75** | Unspecified ICC model |
| DCA | Net-benefit curves from `modules.pipeline`; numbers land in the results artifact | `dcurves` / R `rmda` as the lab runner |
| Clinical selection | Non-empty `FORCE_MODEL_FEATURES` → Selected / Clinical score / Combined clinical cols / single-clinical ROC. Empty → candidate-pool multivariate p < `ROC_MV_P_THRESHOLD`. Candidate pool: univariate Logistic p < `TABLE1_P_THRESHOLD`, drop complete separation, drop univariate VIF ≥ `VIF_THRESHOLD_HIGH`. Table 1 between-group p does not decide pool entry. AIC stepwise is informational only and does not enter the model. Univariate Logistic includes **VIF**. | Nested CV; stepwise as the fitted model |
| Youden | **Per split** on `refit` / `apply_formula`; training Youden only under `lock_threshold` | Cut tuned to maximise test accuracy |

Nested CV and multivariate Cox may be named as *not implemented*. Never write them as lab defaults.


## Multi-group sheets

A Group column may have 3, 4, or more levels (e.g. `dll_OV`). Modes:

- all groups (no row filter) — **lab default for every project except `dll_OV`**
- pick any two levels (positive / negative)
- all pairwise (every unordered pair)

Default lock: `GROUP_KEEP = []` (no row filter), `PAIRWISE_GROUPS = []`, `PAIRWISE_ALL = false`. Do not invent a two-group keep list or turn on pairwise. The only standing exception is `dll_OV` (multi-level Group, pairwise on). User must explicitly ask before screening or pairwise on any other project.

Not limited to three groups. Console keys: `GROUP_KEEP`, `PAIRWISE_GROUPS`, `PAIRWISE_ALL`.

Pairwise is the same pagination case as multiple outcomes:

- ≥3 pairs → second tab row: Public | Each pair. Each pair page picks positive / negative.
- Multiple outcomes **and** ≥3 pairs → outcome row first; pair row only after entering an outcome
- Output dirs are `{outcome}/{pos_display}_vs_{neg_display}` (single endpoint still uses the outcome column name as the parent). Pairwise PNG/QC live only in the pair folder — do not leave `{outcome}/PNG`
- Per-pair overrides: `PAIRWISE_OVERRIDES[outcome][pos_value_vs_neg_value]`; folder name follows display names. Missing keys inherit that outcome, then public
- `GROUP_LEVEL_DISPLAY` maps Group-column values to short labels (e.g. `Clear Cell Carcinoma` → `CCC`). Pair folders and legends default to these names. Table 1 group headers and legends use short display names (`GROUP_LEVEL_DISPLAY` when a level is mapped; otherwise `GROUP_DISPLAY_POS` / `GROUP_DISPLAY_NEG`). Positive/negative are chosen on the pair page, not the public group card.
- Do not infer groups from ID prefixes in the console (`GROUP_FROM_ID` stays off unless that project's ini sets it)

## IDs and columns

Standing hook rules and the default-skip name list: `02_data-processing/base/stats-analysis/references/clin-column-roles.md`.

Project-root main workbook path, the 7-sheet set (`cln` / `rad` / `qc` / `icc` / `meta` / `phi` / `changelog`), and `INPUT` alignment: `02_data-processing/base/clean-data/references/main-workbook-format.md`. Gate D100 covers 7-sheet compliance. `meta` describes the data (`outcome_candidate`, units, conversions, reader; one long table with `scope` / `name` / `value`, gate D102); `phi` holds identity fields and is never a statistics-entry sheet (never in `settings.ini`, never read by the console, preview, export, or analysis; gate D101).

- New projects use `Patient_ID` (correct spelling); `LABEL_COL` is retired and omitted from new docs / ini — the ID column is the label column. Do not default a label to `Name`.
- `CLIN_ID_COL` is the ID and label column (the new-project default). The ID value is a pseudonym or `fuid`, never a name.
- A legacy DICOM-derived sheet may keep `PatientId` until the owner names a migration; do not mix spellings inside one project. The typo `Pateint_ID` is an ID alias; when found, correct the spelling on that project (do not batch-rename other projects in a skills-only change).
- Radiomics ID columns stay as aligned; do not rename the feature matrix.
- Identity columns are not predictors: `CLIN_ID_COL`, `Patient_ID`, `PatientId`, `patient_id`, typo `Pateint_ID`, `File_ID`, `record_id`, and every column to the left of `record_id`.
- Under v1, identity numbers, `Name`, and `StudyDate` live only in `phi` and are never analysis columns; legacy workbooks that still carry them remain system-skipped.
- Outcomes listed in `OUTCOME_COLS` are never used as predictors of each other. `Group` / `group`, sibling endpoints, and columns that define the grouping outcome are not predictors. Multiple outcome columns are allowed; `meta` marks `outcome_candidate`, `OUTCOME_COLS` remains the runtime selector, and every selected outcome must be a `scope=column` row with `outcome_candidate=true` (gate D102).
- Clinical column roles, skip first: `SKIP_CLIN_FEATURES` (no Table 1, no nomogram) outranks `FORCE_REMOVE_FEATURES` (Table 1 yes, nomogram no). Overlap stays in skip. Implicit locked skip (system default; these names do not have to be copied into `SKIP_CLIN_FEATURES`) is: `CLIN_ID_COL`, the identity names above, `Group` / `group`, `OUTCOME_COLS`, and any legacy `PatientName` / `Name` / `name` (when they are name columns) and `StudyDate`. Identity / `Name` / `StudyDate` are skipped because they are identifiers, and under v1 they live in `phi`.
- Reader columns stay out of Table 1 and out of the model unless the owner names them in. When named in as comparators, use `READER_COLS`. Do not default to `FORCE_REMOVE_FEATURES` + `READER_COLS` (that would put them in Table 1). Putting a reader column into Table 1 is a separate owner request.
- Labs that are merely unused in the manuscript are not routinely added to `SKIP_CLIN_FEATURES`; skip them only when the owner names them.
- Clinical Table 1 types apply to every lab project / subproject: a raw column that is all numbers (including integer 0-6 such as `Reproductive_History`) is **continuous** by default. English labels and roman/ordinal tokens stay categorical. `CLIN_FORCE_CATEGORICAL` / `CLIN_FORCE_CONTINUOUS` override. `ORDINAL_MAX_LEVELS` does not reclassify raw integer columns as counts.
- User-facing endpoints are `OUTCOME_COLS` only (single endpoint = one-item list). `GROUP_SOURCE_COL` is a runtime slot written by `set_outcome`, not a console key. Output dirs are `{outcome}` or `{outcome}/{pos_display}_vs_{neg_display}` when pairwise; `SUBPROJECT_BY_OUTCOME` still remaps the parent.
- Sub-outcome grouping comes from that outcome column: running `response_6m` uses `response_6m` levels (then collapsed to 0/1 via `OUTCOME_BINARIZE`). Even if the sheet already has `Group`, do not use it or another outcome column as this sub-outcome's grouping. Fall back to `Group` / `GROUP_COL_KEYWORD` only when the current outcome column is missing.
- `SUBGROUP_COL`: when different from the outcome column, **evaluate only — do not retrain**. Train the primary model on the full cohort by outcome (nomogram / RadScore / Clinical); then apply the locked formula to each level of this column (ROC, calibration, DCA). `GROUP_KEEP` / pairwise lists only decide which strata to evaluate — they do not filter training rows and do not trigger pairwise retrain. Empty or equal to the current outcome = no stratified evaluation.
- Public page has three independent dropdowns (do not follow each other): `VAL_MODE` internal validation, `SUBGROUP_VAL_MODE` subgroup validation, `EXTERNAL_VAL_MODE` external validation. Options order: `lock_threshold` (default; independent) / `apply_formula` / `refit` (opt-in model update only). None re-select features (不重筛). Subgroup blank = `apply_formula`. External blank = `lock_threshold` (independent external). Neither follows internal `VAL_MODE`. Illegal VAL_MODE raises ValueError (no silent fallback). If the console copy says blank follows internal validation, these two sentences win.
- External validation evaluates the whole cohort (no further subgroup split). Requires `EXTERNAL_FILE` + dual sheets; multiple rows concatenate horizontally, a single row does not. List key `EXTERNAL_TESTS` (start page may hold several).
- `FORCE_INTER_FEATURES`: key kept for compatibility, **does not participate in selection**. Missing key inherits public/ini; one outcome's override does not write into others. With multi-outcome console, edit only on each outcome page (public page does not draw it).
- `FORCE_MODEL_FEATURES`: when non-empty, is the sole clinical selection source (Selected / Clinical score / Combined clinical cols / single-clinical ROC). When empty, use candidate-pool multivariate p < `ROC_MV_P_THRESHOLD`. Candidate pool: univariate Logistic p < `TABLE1_P_THRESHOLD`, drop complete separation, drop univariate VIF ≥ `VIF_THRESHOLD_HIGH`. Table 1 between-group p does not decide pool entry. Skip cols and force-remove cols cannot be selected. Missing key inherits public; per-outcome overrides do not affect each other. Console “nomogram variables” = this manual list.
- `FORCE_CLIN_FOR_ROC`: draws extra ROC/NRI/DCA lines only; **must not** drop columns already in `FORCE_MODEL` from the nomogram/Combined.
- **Formal ROC curves (lab default):** formal statistics ROC plots show **RadScore** (with Combined and any clinical single-variable / named comparator curves the experiment design already requires). Do **not** draw individual radiomics / LASSO feature curves unless the owner names those feature curves that turn.
- `ref/settings.ini` for that default: `ROC_PLOT_FEATURES = false` (no per-feature curves: selected clinical columns + radiomics LASSO features); `ROC_PLOT_SCORE_CURVES = true` (draw score curves: Clinical / RadScore / block scores as applicable). `ROC_PLOT_EXCLUDE` only hides named **model** curves from the figure (tables still compute them); it does **not** replace turning off per-feature curves. Example: `ROC_PLOT_EXCLUDE = ["Clinical"]` still leaves LASSO feature curves on if `ROC_PLOT_FEATURES` stays true.
- Module gold defaults now match this policy (`ROC_PLOT_FEATURES = false` / `ROC_PLOT_SCORE_CURVES = true`; the version SSOT stays `{code_modules}\__init__.py` and is not restated here). A project whose `ref/settings.ini` sets `ROC_PLOT_FEATURES = true` keeps plotting per-feature curves — that is an explicit project choice, not the default. Re-running a landed project still needs the owner's naming.
- **Nomogram / Combined:** clinical cols = `FORCE_MODEL_FEATURES`; when radiomics is present add **RadScore** (literal `RadScore` in `FORCE_MODEL` is the radiomics score, not a clinical col). Dropdown must include RadScore when a rad sheet exists. Figure **must not** draw right-side `max … pts` / `OR=` / `β=` side notes.
- **External validation:** requires `EXTERNAL_FILE` + clinical sheet + radiomics sheet; default sheet names with no file = **no external validation** (do not pass the main-table input off as external); when disabled the report omits the locked-nomogram external block.
- **Advanced-analysis report gates:** when `DO_NRI` / `DO_DAG` / `DO_MEDIATION` are off, omit those report blocks (default False).
- **Sample exclusion:** `DO_EXCLUDE_*` / `EXCLUDE_*` are **project-level**, not outcome overrides; blank-option copy is “blank = default …”.

## Radiomics Logistic and preprocess

`DO_RAD_LOGISTIC` defaults off. Off, that run stays on the LASSO path. On, that run screens radiomics with logistic regression and skips LASSO. RadScore stays the shared score for ROC, the combined model, the nomogram, and SHAP.

Radiomics logistic uses its own keys: `RAD_LOGIT_UNI_P`, `RAD_LOGIT_MV_P`, `RAD_LOGIT_VIF`, and `DO_RAD_FIRTH` (default off). Do not borrow clinical `TABLE1_P_THRESHOLD`, `ROC_MV_P_THRESHOLD`, `VIF_THRESHOLD_HIGH`, or `DO_FIRTH`. Numeric defaults for these keys stay in `config/defaults.py`.

The funnel has the same shape as clinical selection: univariate p, drop complete separation, drop high univariate VIF, then multivariate p. Thresholds come from `RAD_LOGIT_*`. This path does not call `select_clinical` and does not build Table 1. `FORCE_MODEL_FEATURES` stays clinical-only.

Preprocess is fit on the training set. Validation layers reuse that imputation and standardization. `refit` re-estimates coefficients only. It does not redo ICC, standardization, or the correlation filter.

Radiomics preprocess (ICC, correlation filter, prefix strip) sits above LASSO and is shared by both radiomics paths. There is no master switch. Clinical preprocess (force continuous, force count, skip columns) sits above clinical selection. There is no master switch.

Validation modes keep the clinical meanings: default `lock_threshold` locks coefficients and the training Youden (independent metrics; missing train ROC_LOCK must not refit on eval y — unlocked raw AUC only); `apply_formula` locks coefficients then may recalibrate and recalculate Youden on that layer (recalibration / threshold adaptation, not independent external validation); `refit` locks the feature list and re-estimates coefficients on the evaluation layer (model update — not independent validation).

## Missingness and HTML

- Inventory missingness before the run. The analysis-entry layer drops columns with strictly >50% missing (compute on `train` when `Split` exists, otherwise the whole analysis cohort; never drop `Patient_ID` / `Split` / `Group` / outcome / time). The drop is an analysis-entry operation: the pipeline must not mutate the input workbook; it keeps the machine receipt at `ref/qc_missingness_drop.json`, and the release / QC step mirrors the dropped columns and missing rates into the workbook `meta` / `qc` (`meta` key `dropped_columns`, or a `qc` row). The same dropped columns are removed from the Cox source frame (`cox_source`), so Cox cannot reintroduce a dropped column; the pre-filter baseline frame follows the post-drop column list. The source layer and library keep them. Gate D104. Below that threshold, impute and record, or stop and ask the owner for 20–50% large-area missingness (SSOT: `02_data-processing/base/clean-data/impute/MODULE.md`, analysis-time policy). Categorical literal `Missing` is missing, not a category. Do not silently drop columns or switch the primary analysis to complete-case.
- Results HTML: if a survival curve is drawn twice (sidebar + main), keep the **main** pane only.

## Run

From the project folder, after the console or `settings.ini` is set.

Settings pitfalls: `TRAIN_RATIO=1.0` fits and evaluates on the same rows; that is apparent performance on all data, not internal train/test validation, and must not be written up as such. Variables that define the grouping outcome are not predictors: if they should not appear in Table 1 they belong in the implicit skip / `SKIP_CLIN_FEATURES`; if they should be described in Table 1, use `FORCE_REMOVE_FEATURES`. Leaving them in the model produces a circular AUC. Do not use `float(x or 0.7)`-style fallbacks that swallow a legitimate `0`. Every run must have `SEED` written under `[repro]` in that project's `ref/settings.ini` (lab default `66666`). Do not change `SEED` on a project that already has official landed results; keep a pre-existing different value as-is. Hard rule: `{RULES}/zones/zone-projects.md` (console and `ref\settings.ini`).

```text
python -m modules.pipeline
```

One `Results{subproject}.html` per subproject. Numbers in the manuscript come only from that page. `{endpoint}-results.html` and `results.html` are read as well.

## HTML Logistic tables

- Multivariate Logistic tables (candidate-pool and Selected) use the **same column order** as Univariate: Variable, OR, 95% CI, P value, VIF, Significance (`***` p<0.001, `**` p<0.01, `*` p<0.05).

## Effect scale (continuous clinical predictors)

- A logistic OR is per **one unit of the modelled predictor**. Report it per an increment the data supports and state that increment in the table and in Methods: proportion or fraction markers → **per +0.10 (10 percentage points)**; otherwise **per 1 SD**. A "per 1.0" OR on a 0-1 column is a 0-to-100% extrapolation and must not be written as a clinical effect.
- Rescaling is exact and needs no refit: `OR(Δ) = OR(1)^Δ`, both CI endpoints to the same power. Worked case (yt_RDL_DD train, 2026-12-14 run): KI67 stored 0.00-0.40, univariable OR 260.99 per 1.0 (2.098-32468.761) becomes **1.74 (1.08-2.83) per +0.10**. A rescaled figure is the landed model restated, not a new model, and the landed artifact keeps its per-1.0 row; making the rescaled number the landed result needs the modelled scale changed and a re-run (`{code_modules}` item, owner-approved), never a hand-edited results table.
- Sparse or near-monotone tails (few patients at the top, all in one outcome group; the slope's SE several times the other terms) inflate the per-unit OR and its CI. Use Firth (`DO_FIRTH`; radiomics `DO_RAD_FIRTH`) or exact logistic (`02_data-processing/base/stats-analysis/references/test_selection_guide.md`, rare events), and report the wide interval as a limitation. Do not dichotomise the predictor at a data-driven cut-point; a pre-specified clinical cut must be declared in the design, not chosen from this table.

## Figures (panels)

- **Survival:** horizontally combine `km_overall` and `km_by_combined_risk` into `panel_survival.png` (A = overall cohort | B = Combined high/low risk). Panel letters follow `FIGURE_PANEL_LABEL_POS` (lab default: lower-left). The results-page Survival section embeds **only** this panel — do not place two single KMs side by side.
- **Nomogram & Calibration panel:** trim near-white margins, then scale panel A width to equal B+C (including the gap) so A's left edge aligns with B's outer edge and A's right edge aligns with C's outer edge.

## Console keys (display)

- `DO_VIF` — §4 switches / ICC.
- `DO_FIGURE_PANELS` — §5b figures / display.
- `DO_NOMOGRAM` — nomogram / combined model control (UI shows one switch). `DO_COMBINED_MODEL` remains ini-compat only; do not expose a second UI control.
- `DO_QC_REPORT` — left pane Data preview / QC.

UI density, choice persistence, no-Chinese results HTML, external-validation same schema, and switch-gated optional figures: see `02_data-processing/advanced/analysis/console-ui.md`.
