# Radiomics feature-selection funnel → RadScore

Decide the path before fitting. Structure here is the contract; lab-default thresholds are
marked `[lab default]` and their numbers stay authoritative in
`02_data-processing/advanced/analysis/pipeline.md`. Implementation: `{code_modules}\stats\radiomics.py`
(+ `data_io.py`). This funnel is owned by `radiomics`.

## 0. Input contract

- rad matrix: one row per patient/lesion, ID in `RAD_ID_COL` (default `Patient_ID`), aligned to `cln`.
- `y` ∈ {0,1} (Group / outcome column, `OUTCOME_BINARIZE` applied first).
- Column roles: identity / `Name` / `StudyDate` live in `phi` and are never analysis columns or predictors (gate D101); `LABEL_COL` is retired — the ID column is the label, and `meta` marks `outcome_candidate` (the selected outcome must be a `scope=column` row with `outcome_candidate=true`, gate D102).
- Exclusions run **first** (false-classification / `EXCLUDE_*`), before any alignment or statistics.

## 1. Decision tree (action codes)

```
R-EXCL  exclusion list runs first (data_io.apply_sample_exclusion), before alignment/statistics
R-SRC   feature-source filter: fbn_32 (MRI-only) | fbs_16 (CT-only) | both (modality-agnostic); keep columns whose name carries the token
R-ICC   ICC filter [lab default: ICC(A,1) intra&inter ≥ 0.75]; DO_ICC_FILTER; ICC_REQUIRE_ROW decides the fate of rows without ICC
R-ZV    drop zero-variance features
R-IMP   median imputation (fit on the train median)
R-SCALE z-score centering/scaling (RAD_NORMALIZE on by default; off = imputed raw scale only)
R-NZV   drop near-zero-variance features (freq_ratio>19 and unique%<10)
R-CORR  Spearman high-correlation filter [lab default |r|>0.95], drop the lower-variance member of each surviving pair
R-PREF  AUC prefilter topk [lab default 25], keep by |AUC-0.5| ranking (only when n_features > topk)
R-SEL   {LASSO | LOGISTIC}, one of the two (branches below)
R-FIT   fit the selected features on the raw scale by OLS → RadScore
R-TBL2  Table 2 (same format as clinical Table 1, raw scale)
R-VAL   VAL_MODE three modes + external validation (see combined-funnel / pipeline.md)
```

### R-SEL = LASSO (`DO_LASSO`, default path)

1. StratifiedKFold (`LASSO_NFOLDS` [lab default 10]) on **TRAIN-only**, C path warm-start
   (L1 liblinear / elasticnet saga, `ALPHA`), pick C by **validation AUC**.
2. In-fold preprocessing (R-ZV→R-SCALE→R-NZV→R-CORR→R-PREF) is fit on fold-train only and applied to fold-val.
3. Features with non-zero coefficients enter; refit them on the whole training set through the same preprocessing pipeline.

### R-SEL = LOGISTIC (`DO_RAD_LOGISTIC`, off by default)

1. Univariate Logistic p < `RAD_LOGIT_UNI_P` [lab default 0.1].
2. Drop complete separation; drop univariate features with VIF ≥ `VIF_THRESHOLD_WARN` [lab default 5] one by one (highest first).
3. Multivariate p < `RAD_LOGIT_MV_P` [lab default 0.05] enters.
4. Optional FDR(BH) / FWER(Holm); family = every finite univariate p in this table (kept separate from the clinical Group-test family).
5. Do not call `select_clinical`, do not build Table 1; `FORCE_MODEL_FEATURES` stays clinical-only and never selects radiomics features.

## 2. Hard bans

- Do not do nested CV; do not write the TRAIN-only StratifiedKFold C path as nested CV.
- Preprocessing (imputation/scale/NZV/corr/AUC prefilter) must not run on the whole cohort before CV (leakage C-02).
- Do not re-select features on test/external; `refit` only re-estimates coefficients, it does not redo ICC / standardization / correlation filtering.
- Do not treat "AUC 0.99 on n=40, 800 features" as a result; do not invent bootstrap selection frequencies.
- `RAD_FEATURE_SOURCE` semantics are fixed: `fbn_32`=MRI-only, `fbs_16`=CT-only, `both`=modality-agnostic features.

## 3. RadScore & Table 2

- RadScore coefficients are on the **raw scale** (the OLS coefficients of LASSO / the OLS coefficients of Logistic, `RAD_SCORE_LINEAR=true`, the standing lab convention).
- Only the Logistic log-odds coefficients take the training-set preprocessing scale (`score_fit=logit`); `apply_locked_radscore` decides from method/score_fit whether to apply scale.
- Table 2 descriptive statistics use the raw (post-imputation) scale; variable display names go through `display_rad_feature` (strip markers, collapse double underscores).

## 4. Validation handoff

`VAL_MODE` → `combined-funnel.md` §Validation and `pipeline.md` §Test-set scoring. Once features are locked here,
the RadScore goes to Combined as a component.
