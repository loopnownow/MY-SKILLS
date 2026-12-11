# Study blueprints — house tiering (minimum-viable vs stronger)

> **Role split (D2, keep both):** the seven generic design skeletons (question / required
> elements / reporting guideline) live in
> `03_research/base/design-study/references/study-blueprints.md`. This page keeps only the house
> judgement: what is publishable now, what raises the tier, and what it costs. Design contract /
> feasibility / archetypes → sibling `study-design.md`.

For each design type, the **minimum-viable (MVP)** version is what is publishable now; the
**stronger** version is what reaches a higher tier. Every blueprint must end with a validation
plan (`03_research/base/design-study/references/validation-strategy.md`) and a reporting
guideline (→ `05_manuscript/qc/check-reporting/`).

## 1. Diagnostic accuracy

- **MVP:** prospective or consecutive retrospective cohort, credible reference standard, CIs, real prevalence.
- **Stronger:** multi-reader comparison (radiologist vs AI vs radiologist+AI), external cohort,
  reader study (→ `03_research/base/design-study/references/clinical-translation/`).

## 2. Prediction / prognosis model

- **MVP:** discrimination + calibration + DCA, internal validation (bootstrap/CV), EPV respected.
- **Stronger:** external/temporal validation, comparison vs established clinical model, net
  benefit across thresholds, subgroup stability.

## 3. Treatment-response / longitudinal

- **MVP:** defined response criteria, registered baseline+follow-up imaging, uniform ascertainment.
- **Stronger:** delta-radiomics with reproducibility shown, multi-center, time-to-event modelling.

## 4. Segmentation / detection

- **MVP:** high-quality masks, Dice/HD/sensitivity with CIs, held-out test, failure cases shown.
- **Stronger:** multi-center/scanner test, inter-observer reference, downstream-task impact
  (does better segmentation improve the clinical endpoint?).

## 5. Radiomics signature

- **MVP:** IBSI features, ICC reproducibility, selection inside training only, calibration, internal validation.
- **Stronger:** external validation, biological correlate, comparison vs deep features or clinical model.

## 6. Radiogenomics / imaging-multi-omics

- **MVP:** matched imaging∩omics cohort, FDR-controlled association, bounded interpretation.
- **Stronger:** independent validation cohort, multi-omics integration, single-cell/spatial
  linkage via habitats.

## 7. Reader / clinical-utility study

- **MVP:** MRMC design, washout, with/without AI, reader experience reported.
- **Stronger:** prospective, real-workflow, time and confidence outcomes, harm analysis.

## Blueprint output skeleton

```text
Clinical question:
Target population / setting:
Primary endpoint (estimand):
Comparator / baseline:
Design type: [1-7 above]
MVP version:        [what's publishable now]
Stronger version:   [what raises the tier] + extra cost
Unit of analysis:   patient / lesion / slice  (default: patient)
Validation:         [→ validation-strategy.md]
Reporting guideline:[→ `05_manuscript/qc/check-reporting/`]
Binding constraint: [the one number everything hinges on]
```
