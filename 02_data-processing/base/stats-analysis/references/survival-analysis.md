# Survival and prognostic modelling

General protocol for a time-to-event endpoint (OS, PFS, recurrence), common in radiogenomics.
Lab implementation (which Cox runs, cut-point source, library) stays in
`02_data-processing/advanced/analysis/pipeline.md`.

## What to report

- **Kaplan-Meier curves + log-rank** for group comparison; median survival with 95% CI and
  numbers at risk under the x-axis.
- **Cox proportional hazards** when a multivariable/prognostic claim is made: HR with 95% CI and
  P per covariate or per risk group; state the tie method.
- **Proportional hazards** must be tested (e.g. Schoenfeld residuals); if violated, do not
  silently quote the HR — say PH failed. Time-varying coefficients, stratification, and RMST are
  journal-grade remedies, not automatic defaults.
- **C-index** (Harrell's) and **time-dependent AUC** at a prespecified horizon; **calibration at
  fixed time points** (e.g. 1/3/5-yr) when a prediction model is claimed.
- **Competing risks**: if non-event deaths compete, use cumulative incidence (Aalen-Johansen) and
  Fine-Gray, not naive KM.

## Cut-points and continuous scores

- Dichotomising a continuous score at an "optimal" cutpoint inflates significance. Derive any
  cut-off in training data and apply it unchanged to validation; also report the per-1-SD HR so
  the score stays continuous.
- Do not select the cut-point to maximise separation on the full cohort and then report the
  resulting P value as if pre-specified.

## Events and validation

- **EPV** for Cox = events per variable (aim 10-15, or Riley). A signature built on hundreds of
  features needs train-only construction before any Cox model on the score.
- Watch **immortal-time / lead-time bias** — define time-zero and exposure carefully.
- Independent validation of a prognostic signature is expected; report internal vs external
  honestly (→ `03_research/base/design-study/references/validation-strategy.md`).

## Reporting sentence

*"High versus low score (train-derived cut) was associated with overall survival (HR 2.1; 95% CI:
1.4, 3.2; P = .001; N = 180; events = 62; Schoenfeld PH P = .34). Per 1 SD, HR was 1.6 (95% CI:
1.2, 2.1). Log-rank P = .002. Multivariate Cox was not run."*

Fill only from the landed results artifact; never invent an HR, event count, or PH P.

## Reviewer hot-spots

Optimal cut-point on the same cohort; PH not tested; competing risks ignored; HR without CI;
multivariate Cox claimed when it was not run; signature overfit (Cox on raw high-dimensional
features); nested CV claimed when train-only selection was used; no external validation.
