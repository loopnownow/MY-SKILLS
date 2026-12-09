# Model evaluation — discrimination, calibration, clinical utility

A clinical prediction model needs **three** things reported: **discrimination**, **calibration**,
and **clinical utility**. AUC alone is not enough (TRIPOD+AI, PROBAST). Lab runners and exact
defaults (bootstrap counts, HL binning, `VAL_MODE`) stay in
`02_data-processing/advanced/analysis/pipeline.md`.

## Discrimination — ROC/AUC

- Report AUC with a 95% CI **and say how the interval was obtained** (bootstrap vs analytic).
  Do not quote a DeLong analytic CI as if it were the lab's bootstrap interval.
- Report sensitivity/specificity at the operating point actually used, and state where that
  point came from (pre-specified clinical target, training-derived, or locked). Never pick the
  cut that maximises test-set accuracy.

## Comparing AUCs (DeLong is a p, not a CI)

- **Paired** comparison (same cases): DeLong test for two AUCs; report the P value, not an
  interval. A lab-specific midrank implementation is a house detail (→ pipeline).
- DeLong does **not** supply the AUC confidence interval.
- Unpaired DeLong and bootstrap-of-the-difference are journal-grade options.
- For models vs readers in a reader study use **MRMC** (→
  `02_data-processing/base/stats-analysis/references/agreement-mrmc.md`), not a plain DeLong,
  because both readers and cases are random.

## Calibration (frequently missing → reviewer flag)

- **Calibration plot**: predicted probability (x) vs observed frequency (y) with a loess/binned
  curve; ideal = diagonal.
- **Calibration slope** (ideal 1) and **intercept / calibration-in-the-large** (ideal 0).
- **Brier score** (lower better); decompose if useful.
- **Hosmer-Lemeshow** is a summary test with known binning sensitivity; never report HL alone and
  never as the sole calibration claim — always show the curve. Exact binning/df is a house detail
  (→ pipeline).

## Clinical utility — decision-curve analysis (DCA)

- Plots **net benefit** vs threshold probability against "treat all" / "treat none".
- Answers "is using this model better than default strategies across plausible thresholds?"
- Use the lab's implementation (→ pipeline) rather than an ad-hoc package if the numbers feed a
  manuscript.
- DCA is required when the paper claims decision support; it does not replace calibration.

## Threshold selection — say where it came from

Pre-specify (clinical target sensitivity) or derive on training; never pick the threshold that
maximises test-set accuracy. If a locked-threshold mode is used, missing train lock data must
fail the threshold metrics rather than refit on evaluation outcomes.

## Reporting sentence

*"The Combined model discriminated well (AUC 0.88; 95% CI: 0.84, 0.92; 1000 bootstrap) and was
well calibrated (slope 0.96, intercept 0.02; Brier 0.11). Decision-curve analysis showed positive
net benefit across threshold probabilities of 0.10-0.40. Versus the clinical model, DeLong
P = .004."*

## Reviewer hot-spots

AUC-only; DeLong quoted as the AUC CI; threshold tuned on the test set; no calibration;
optimistic (no external/independent test); nested CV claimed when train-only selection was used;
class imbalance ignored (report PR-AUC / sensitivity at clinical prevalence too).
