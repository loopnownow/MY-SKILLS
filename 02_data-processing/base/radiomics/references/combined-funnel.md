# Combined model & nomogram funnel

Shared pipeline phase, housed under `radiomics` for one linear agent-run path.
**Owner stays `model-evaluation`** for calibration / DCA / external validation; Combined
assembly rules are in `02_data-processing/advanced/analysis/pipeline.md` (number SSOT).

## 0. Components

`RadScore` (radiomics funnel) + `Clinical` (clinical funnel) + per-modal-block scores
(`MODALITY_BLOCKS`, each block one sheet, `method=lasso|logistic`). Primary model = **Combined**.

## 1. Decision tree (action codes)

```
CB-SCORES collect the score columns: Clinical / RadScore / per-block scores (RadScore_<block name>)
CB-PICK   scores that enter Combined: COMBINED_BLOCKS whitelist / COMBINED_EXCLUDE removal
          (COMBINED_MODE: per_block[default]=clinical + each block separately; joint=clinical + all block scores in one GLM)
CB-CLIN   Combined's clinical columns = FORCE_MODEL_FEATURES; when a rad sheet exists, append the literal "RadScore" (the radiomics score, not a clinical column)
CB-FIT    fit the joint model (training set)
CB-NOMO   nomogram predictor source NOMOGRAM_SOURCE: post[default]=fitted scores | pre=features selected before fitting | both=exploratory
CB-FIG    the nomogram must not draw the right-side "max…pts" / "OR=" / "β=" annotations; axes show raw labels (including merged multi-level labels), FIGO keeps Roman numerals, do not write 0/1/2/3 codes
CB-VAL    validation (below)
```

## 2. Validation (`VAL_MODE`)

Features stay locked; no re-selection. Three modes (SSOT `pipeline.md` §Test-set scoring):

| Mode | Locked | Threshold | Meaning |
|---|---|---|---|
| `lock_threshold` (**default**) | features + coefs + **training** Youden | training cut + training calibration | independent test / external (prospective-style) |
| `apply_formula` | features + coefs | eval-layer logistic recalib + Youden | recalibration / threshold adaptation — not independent external |
| `refit` (explicit opt-in) | features only | refit coefs on eval outcomes + Youden | model update — not independent validation |

- `SUBGROUP_COL` ≠ outcome column → **evaluate only, do not retrain** (apply locked formula per stratum).
- External validation needs `EXTERNAL_FILE` + clinical sheet + radiomics sheet; no file = no external block.
- Calibration: `lock_threshold`/`refit` layers use the layer's predicted probabilities directly
  (`recalibrate=False`); `apply_formula` may recalibrate for display. HL uses the same quantile bins as the curve.
- Formal ROC = **RadScore** (+ Combined / named clinical comparators); not per-feature curves.

## 3. Hard bans

- Never tune the cut on the test set to maximise accuracy / AUC (Youden per split, training Youden under `lock_threshold`).
- External validation evaluates the whole cohort (no further subgroup split); a single external row does not concatenate a second test.
- Do not report `apply_formula` / `refit` as independent external AUC.
- Primary model stays Combined; do not promote RadScore alone or a block model as the headline.

## 4. Handoff

Calibration / DCA / net-benefit numbers + curves → `model-evaluation` (`{code_model_validation}`).
Nomogram prose / figure captions → `05_manuscript`. Number source is always the landed
`Results{subproject}.html` + `settings.ini`, never a recomputed set.
