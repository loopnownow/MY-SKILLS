# SOP: statistics

**Owner:** `00_orchestrator`. Cross-skill only. Modeling / LASSO / ROC / DCA stay in `02_data-processing`.

Use when the user picks this SOP, or says radiomics full pipeline / habitat flow / imaging-to-model (and this SOP was chosen), or directory detection finds imaging/ROI without `*-results.html`.

If `ref/project-state.yaml` is missing, copy `../../00_orchestrator/templates/project-state.yaml` into the project `ref/` and fill only what the user stated. Do not invent ethics or n. Set `pipeline.sop: statistics`.

## Sequence

0. **Session fine-id pick (`00`)** — every independent run needs a fine-id pick. If `session_picked_fine_ids` already covers the fine ids this task needs, reuse the session lock. Otherwise enter `00` session-pick and ask which catalog ids to attach. Load only the picked ids. Do not auto-load all catalog ids. Advanced layers are not a fine-id pick. Gate **G0**.
0b. **Design lock** — `ref/design-study.md` must exist, and `ref/design-lock.md` must exist and be owner-accepted (`03_research/base/design-study/` and `03_research/qc/research-stage-artifacts.md`). If either file is missing or the lock is unaccepted, stop. Do not run methods, pipeline, or gate **G-STATS**. Do not change a locked endpoint, population, covariates, or primary model because of results. Mark each analysis confirmatory / extended / exploratory (`02_data-processing/base/stats-analysis/references/analysis-workflow.md`). If feasibility is `REVISE_REQUIRED` or `BLOCKED`, pause and ask the owner; this is not a new Gate id.
1. **PHI (`N2`)** — before tables or clinical extraction. Unknown PHI → stop. Gate **G-PHI**.
2. **Workspace** — folder names, `exc` first, ID align: `{RULES}\core\workspace-layout.md`. Table batch stays `02_data-processing` (`clean-data` when picked this run). File check: analysis-ready table exists. Handoff `02`.
3. **Methods / prep (`02_data-processing`)** — live `preprocess-imaging` for ROI/QC (if picked), then live `radiomics` for the modeling funnels (radiomics/clinical/Combined selection → RadScore → `VAL_MODE`; if picked) and live `stats-analysis` / `preprocess-imaging` for IBSI/radiomics/habitat **preparation** (if picked). The live imaging chain is the Python/ANTsPy entry under `{code_preprocess_imaging}` (see `02_data-processing/base/preprocess-imaging/references/rs-fmri-pipeline.md`).
4. **Feature matrix (`02_data-processing`)** — extraction / habitat prep. Hand a patient-level table to `02_data-processing`. No feature selection on the full cohort.
5. **Missing-value handling (`02_data-processing`, live `clean-data` when picked) then pipeline (`02_data-processing`)** — inventory missingness; a literal `Missing` is converted to NA before imputation; impute and record, or stop and ask the owner for 20–50% large-area missing (SSOT: `02_data-processing/base/clean-data/impute/MODULE.md`, analysis-time policy). At the analysis-entry layer, drop columns with strictly `>50%` missing (computed on `train` when a split exists, otherwise the whole analysis cohort; never drop `Patient_ID` / `Split` / `Group` / outcome / time columns; the pipeline keeps the machine receipt `ref/qc_missingness_drop.json` and does not mutate the input workbook; the release / QC step mirrors dropped columns and rates into `meta` / `qc`; the same columns are removed from the Cox source frame; gate D104; source and library keep them). Do not silently drop otherwise or switch to complete-case. Then `python -m modules.pipeline`. `VAL_MODE`, columns, and `SEED` only from `settings.ini` (default 66666; hard rule in `{RULES}/zones/zone-projects.md`).
6. **Stop for numbers** — one `*-results.html` per endpoint. File check + gate **G-STATS**. Do not write a manuscript in this SOP unless the user also picks `sci-manuscript` (node **N3**).

## Do not

- Rebuild DICOM batch / DL packs that are not in this repo.
- Put DCA/nomogram code in `02_data-processing`.
- Re-select features on the test set.
- Route literature through 00 to 03 (never through 05/06).
- Auto-load every registry live id.
- Invent n or AUC when HTML is missing.
- Let 05 recompute numbers or fill missing HTML fields. 05 consumes the executed HTML and its tables only.

## Next

Offer `sci-manuscript` if HTML exists (N3 WRITE). Copy `../../00_orchestrator/templates/handoff.yaml` as `02 → 05` when they accept.
