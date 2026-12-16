# Clinical feature-selection funnel → Clinical score

Shared pipeline phase, housed under `radiomics` for one linear agent-run path.
**Owner stays `stats-analysis`** (registry code pointer covers `{code_modules}\stats`
which holds `clinical.py` / `selectors.py`). Threshold SSOT: `02_data-processing/advanced/analysis/pipeline.md`.

## 0. Input contract

- `cln` sheet, ID in `CLIN_ID_COL`, aligned to rad.
- Column *role* is decided before *selection*: identity, `Name`, `StudyDate` (these live in `phi`
  and are never analysis columns), `Group`, `OUTCOME_COLS`, and outcome-defining columns are never
  predictors. `meta` marks `outcome_candidate`; `OUTCOME_COLS` remains the runtime selector; every
  selected outcome must be a `scope=column` row with `outcome_candidate=true` (gate D102).

## 1. Column typing (before selection)

```
C-TYPE  decide continuous vs categorical: non-empty level count ≤ ORDINAL_MAX_LEVELS [lab default 5] → categorical, else continuous.
        CLIN_FORCE_CONTINUOUS / CLIN_FORCE_CATEGORICAL override the default.
        All-numeric columns default to continuous; English labels / Roman numerals / ordinal tokens stay categorical.
C-ROLE  implicit system skips (in effect even when not written into SKIP_CLIN_FEATURES): CLIN_ID_COL, identity columns,
        Group/group, OUTCOME_COLS, legacy name columns (PatientName/Name/name) and StudyDate in old workbooks
        (`Name` / `StudyDate` live in `phi` under v1). LABEL_COL is retired: the ID column is the label.
C-SKIP  SKIP_CLIN_FEATURES (out of Table1, out of the model) > FORCE_REMOVE_FEATURES (in Table1, out of the model).
        Overlaps stay in skip. Reader columns do not enter Table1 / the model unless the owner names them.
```

## 2. Decision tree (action codes)

```
C-FORCE FORCE_MODEL_FEATURES non-empty? → the manual list is the only selection source (Selected/Clinical/Combined clinical columns / single-clinical ROC)
C-POOL  FORCE_MODEL_FEATURES empty → candidate pool:
        1. univariate Logistic p < TABLE1_P_THRESHOLD [lab default 0.1]
        2. drop complete separation
        3. drop univariate VIF ≥ VIF_THRESHOLD_WARN [lab default 5]
        4. multivariate p < ROC_MV_P_THRESHOLD [lab default 0.05] enters
C-STEP  AIC backward stepwise = informational, does not enter the model (never drop a feature because of it)
C-FIT   entered variables raw-scale OLS → Clinical score (CLIN_SCORE_LINEAR=true, the standing lab convention)
C-TBL   univariate / multivariate tables: the multivariate table lists every entered feature (not only the significant rows); column order Variable, OR, 95% CI, P, VIF, Significance
```

## 3. Hard bans

- Do not change the locked outcome, population, covariates, missing-data strategy, or primary model just because a model failed / a P value was large / the sample was thin (design-lock).
- `FORCE_INTER_FEATURES` is a retained compatibility key and **does not take part in selection**.
- Do not use the Table 1 between-group p as a candidate-pool entry criterion.
- Do not re-select clinical features on test/external; do not casually write unused lab columns into `SKIP_CLIN_FEATURES` (unless the owner names them).

## 4. Handoff

Clinical score → Combined / nomogram (`combined-funnel.md`). Missing-value handling → `clean-data/impute/`.
