# Sample-size methods — fixed-N studies, prediction models, reader studies

General sample-size protocol. Effect-size formulas and power tools →
[effect_sizes_and_power.md](effect_sizes_and_power.md). Lab policy (which number a manuscript may
claim) stays in `02_data-processing/advanced/analysis/pipeline.md` + `02_data-processing/qc/report-checks.md`.

## Retrospective study with a fixed N

Do **not** compute post-hoc / observed power from the P value already obtained; that number
restates the P value (BMJ/JAMA-style statistical review rejects it). Use one of these four and
name which in Methods:

1. **Pre-study power.** Effect size from literature or a pilot; show the enrolled N meets it
   (alpha 0.05 two-sided; power 0.80/0.90).
2. **Events, not a two-group formula.** Multivariable logistic/Cox, radiomics, and prediction
   models use events-per-variable **10-15**, and Riley minimum sample size when the journal
   expects it. A classical two-group formula does not cover these.
3. **Minimum detectable effect (N already fixed).** Report the MDES at 80% power next to a
   clinically meaningful difference. Do not call it observed power.
4. **Precision.** When the aim is an estimate rather than a test, size N from the CI half-width.

A 10-20% drop-out allowance is a planned exclusion, not a gate, and is never added after the fact
to a retrospective cohort whose N is already the analysis N.

## Reviewer response

If asked for post-hoc power, refuse it. Offer the CI width, or the MDES at 80% power against a
clinical difference. Small N goes in Limitations as a possible type II error, not as a calculated
observed power.

## Diagnostic accuracy (sensitivity/specificity)

Sensitivity is estimated only in **diseased** patients, specificity in **non-diseased** — so
prevalence drives how many total patients you need (approach 4). Powering a hypothesis
(sensitivity ≥ a target) is approach 1, or approach 3 when N is already fixed.

- To estimate sensitivity `Se` with half-width `w` at 95%:
  `n_diseased ≈ 1.96² · Se(1−Se) / w²`, then `n_total ≈ n_diseased / prevalence`.

## AUC

Power to detect an AUC vs 0.5, or a difference between two AUCs (Hanley-McNeil / Obuchowski).
Inputs: expected AUCs, correlation (paired), allocation, prevalence. With N already fixed, report
the MDES on the AUC difference (approach 3). Do not report observed power.

## Prediction models — EPV and Riley

Approach 2. Rule of thumb: **events-per-variable 10-15** (development) — still crude.

- Use **Riley et al. minimum sample size** when the journal expects it: targets small optimism,
  precise overall risk, and a calibration slope ~1. For **external validation**, target enough
  **events** (often ≥ 100 events and ≥ 100 non-events) for stable calibration.
- Do not substitute a classical two-group formula.

## MRMC reader studies

Power depends on **#readers × #cases**, the AUC difference, and variance components
(between-reader, within-reader). Use OR/DBM power tools; pilot variance estimates make this far
more reliable. Pre-study power (approach 1) or, if the reader×case grid is fixed, the MDES
(approach 3). Not observed power.

## High-dimensional radiomics/omics

No single n powers thousands of features. Pre-specify the **primary** comparison and power that
(approach 1 or 3); size a prediction model with approach 2. Treat the feature scan as
FDR-controlled discovery; plan an **independent validation** cohort rather than relying on one
small cohort.

## Methods wording

Name which of the four approaches was used, the inputs that are real (literature or pilot effect,
alpha, target power, event count, or the CI half-width / MDES), and whether the enrolled N met
that target. Numbers come from that calculation or from the enrolled cohort. Do not invent them.

## Reviewer hot-spots

No sample-size justification; EPV below 10; post-hoc / observed power from the obtained P; a
two-group formula on a prediction model; an MDES written up as observed power; a 10-20% drop-out
tacked on after N is fixed; reader study with too few readers; test/validation set with too few
events for calibration.
