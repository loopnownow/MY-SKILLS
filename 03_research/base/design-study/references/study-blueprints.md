# Study blueprints — the seven design templates

Pick the template that matches the clinical question. Every blueprint ends with a validation plan
([validation-strategy.md](validation-strategy.md)) and a reporting guideline
(→ `05_manuscript/qc/check-reporting/`).

> House tiering (minimum-viable vs stronger, and what raises the venue) lives in
> `03_research/advanced/design/study-blueprints.md`. This file is the design skeleton only.

## 1. Diagnostic accuracy (test vs reference standard)

- **Question:** does the imaging/AI test correctly classify disease vs a reference standard?
- **Required:** consecutive or prospectively enrolled cohort, credible reference standard, real
  prevalence reported, sensitivity/specificity/AUC with CIs, pre-specified operating point.
- **Guideline:** STARD 2015 (+ CLAIM if AI); QUADAS-2 if part of a review.

## 2. Prediction / prognosis model

- **Question:** does an imaging-derived score predict an outcome (recurrence, survival, response)?
- **Required:** patient-level split, discrimination **and calibration**, decision-curve analysis,
  internal validation, EPV respected, prespecified predictors or train-only selection.
- **Guideline:** TRIPOD+AI (2024) + PROBAST(-AI).

## 3. Treatment-response / longitudinal

- **Question:** does imaging (baseline or delta) predict response or progression?
- **Required:** defined response criteria (e.g. RECIST / disease-specific), baseline+follow-up
  imaging registered, outcome ascertained uniformly across centers.
- **Guideline:** TRIPOD+AI / STARD as applicable; report longitudinal acquisition consistency.

## 4. Segmentation / detection

- **Question:** can the model delineate/detect the target reproducibly?
- **Required:** high-quality reference masks and annotation protocol, Dice/HD/sensitivity with
  CIs, held-out test, failure cases shown.
- **Guideline:** CLAIM; report annotation protocol (→ `preprocess-imaging`).

## 5. Radiomics signature

- **Question:** do hand-crafted features predict the endpoint?
- **Required:** IBSI-compliant features, segmentation reproducibility (ICC), feature selection
  **inside** training only, model + calibration, internal validation.
- **Guideline:** CLEAR (reporting) + METRICS/RQS (quality) + IBSI.

## 6. Radiogenomics / imaging-multi-omics

- **Question:** what biology underlies an imaging phenotype?
- **Required:** matched imaging∩omics cohort (state the intersection n), FDR-controlled
  association, bounded interpretation, documented omics accessions.
- **Guideline:** CLEAR / IBSI for the imaging side; report data accessions.

## 7. Reader / clinical-utility study

- **Question:** does AI change radiologist performance or workflow?
- **Required:** MRMC design, washout, with/without AI, reader experience reported; primary
  outcome pre-specified (→ `03_research/base/clinical-translation/`).
- **Guideline:** CLAIM + reader-study statistics (MRMC → `stats-analysis`).
