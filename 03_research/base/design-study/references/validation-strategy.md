# Validation strategy — the spine of a generalisable imaging study

> **分工 / Role split (D2, keep both):** This file = **English spine** (validation ladder, honest external/prospective definitions, multi-center design). Chinese operational checklist → same-folder `validation.md`. Keep both languages; **do not merge**.

Validation type is what reviewers judge first. Decide it **before** modelling and describe it
honestly. Discrimination on the training distribution proves almost nothing.

## The validation ladder (weak → strong)

1. **Apparent (resubstitution)** — performance on training data. Not validation; never report alone.
2. **Internal cross-validation / bootstrap** — resampling within one cohort; corrects optimism
   but does **not** test transportability. Use **nested CV** if hyperparameters are tuned.
3. **Internal hold-out (split-sample)** — one random split; weak with small n; patient-level only.
4. **Temporal validation** — train on earlier period, test on later. Tests drift over time.
5. **Geographic / center-held-out validation** — leave whole center(s) out for test. Tests
   site/scanner transportability — the most common imaging failure mode.
6. **Fully external validation** — independent cohort, different institution(s), collected and
   labelled independently. The strongest single step short of prospective.
7. **Prospective validation** — applied to a future cohort under the intended workflow
   (→ `03_research/base/clinical-translation/`). The closest to clinical truth.

## What honestly counts as "external"

- **External** = a cohort the model never saw, ideally from different site(s)/scanner(s)/period,
  with the **entire** pipeline (preprocessing, feature selection, harmonisation, thresholds)
  frozen from training.
- **Not external:** randomly mixing multi-center data then holding out a fold; tuning the
  threshold on the "external" set; re-fitting harmonisation including the external data.
- If the only option is internal, **say "internal validation"** — do not dress it as external.

## Multi-center design: first questions

- How many centers? Patients, positives/events, and time span per center?
- Are scanner vendor/model, slice thickness, reconstruction kernel, MRI sequences, contrast
  phases, and acquisition parameters consistent across centers?
- Are case mix, treatment strategy, follow-up, and label definitions consistent across centers?
- Which centers train, which externally validate? Is temporal or geographic validation possible?
- Plan for harmonisation, domain adaptation, federated learning, or external test only?

## Multi-center design choices

| Strategy | What it shows | Watch-outs |
|---|---|---|
| Pooled training + internal split | Early model development | Weak evidence without a center-held-out test |
| Train one center, test on other centers (fully external) | Strong transportability claim | Performance drop expected; report it, don't hide it |
| Pooled training, leave one center out | Generalizability to an unseen site | Need ≥3 centers to be convincing; report per-center results |
| Leave-one-center-out CV | Uses every center as external in turn | Report the spread, not just the mean |
| Temporal validation | Robustness to drift | Define the cut date a priori; tests time, not geography |
| Geographic validation | External validity across regions | Stronger than temporal; name the sites |
| Federated learning | Privacy-preserving multi-center training | Heterogeneity, communication, harder reproducibility |

## Center-aware split

Prefer:

1. patient-level grouping always
2. center-level external validation when possible
3. temporal holdout within major centers if enough cases
4. no same-patient leakage across centers or timepoints
5. locked preprocessing and threshold before external validation

Avoid:

- random split after pooling all centers as the only validation
- center imbalance hidden inside aggregate AUC
- tuning the model on external-center performance
- reporting only average performance without center-specific failure analysis

## Center / scanner / batch effects

Cross-check: scanner vendor and field strength; CT slice thickness, reconstruction kernel,
contrast phase; MRI sequence parameters and vendor differences; PET reconstruction and SUV
normalization; ultrasound operator/equipment variability; segmentation protocol consistency.
Radiomic and deep features carry strong scanner/protocol signal that mimics biology.

Possible approaches:

- standardise acquisition inclusion criteria
- resampling and intensity normalization
- **ComBat / ComBat_seq** harmonisation with **biological covariates preserved**, **fit on
  training only**; show the target association **survives** harmonisation
- domain adaptation for deep learning
- center-stratified cross-validation; center as covariate or random effect when appropriate
- sensitivity analysis with and without harmonisation

Warnings:

- Fit harmonisation without leaking outcome or test information.
- Do not use external validation data to choose harmonisation strategy.
- Report performance before and after harmonisation if it materially changes results.
- Expect and **report** the external performance drop; an honest drop beats a suspicious non-drop.

## Partition hygiene (applies to every level)

- Split at the **patient level** — never let a patient's slices/lesions/sequences/timepoints/
  phases span train and test.
- Fit preprocessing, feature selection, normalisation, imputation, harmonisation, and
  augmentation on **training only**.
- Never use the test set for model selection, threshold choice, or early stopping.

## Reporting

Methods: center names or anonymised center IDs; patients and events per center; acquisition
parameter summary per center; split logic by center and time; preprocessing/harmonisation
details; whether model selection used any external-center information; center-specific and
pooled metrics.

Results: overall performance; center-specific performance; heterogeneity/subgroup analysis;
failure-center discussion; calibration and DCA in external cohorts when possible.

## Reporting sentence

*"Models were developed on centers A-C (patient-level 5-fold nested cross-validation, all
preprocessing and feature selection fit within training folds) and validated externally on
center D (n=…, different vendor and period), with the pipeline frozen; per-center performance
and ComBat-harmonised results are reported."*

## Output format

```text
Multicenter framing
- Center count and distribution:
- Main sources of difference:
- Target validation type:

Recommended split
- Train:
- Internal validation:
- External / temporal validation:

Handling center differences
- Image parameters:
- Labels / treatment:
- Harmonization / domain shift:

Reporting suggestions
- Tables:
- Figures:
- Methods text:

High-risk issues
- [pooled random split, center imbalance, test-center tuning]
```

## Red lines

- Do not call a pooled random split "external validation".
- Do not hide center-specific poor performance behind a pooled AUC.
- Do not assume harmonisation solves all scanner and protocol differences.
- Do not tune models on the external center and still claim independent validation.
- Do not ignore different label definitions, treatment protocols, or follow-up rules across centers.
