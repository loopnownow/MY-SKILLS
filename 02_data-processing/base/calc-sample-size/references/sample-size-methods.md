# Sample-size methods — fixed-N studies, prediction models, reader studies

General sample-size protocol. Effect-size formulas and power tools →
[effect_sizes_and_power.md](effect_sizes_and_power.md). Lab policy (which number a manuscript may
claim) stays in `02_data-processing/advanced/analysis/pipeline.md` + `02_data-processing/qc/report-checks.md`.

**Runnable half:** `{code_data_processing}\stats-analysis\calc_sample_size.py` (light: numpy / scipy /
statsmodels only). `--list-modes` prints every mode and its required flags. A number in Methods must
come from that CLI or from the enrolled cohort — never from a mode the CLI does not implement.

## Which mode does this design need?

Three study shapes, three calculation directions. Pick the row that matches the design **before** you
compute; a two-group formula on a prediction model is the single most common reviewer objection.

| Shape | Question asked | CLI mode | Needs |
|---|---|---|---|
| **Prospective** | How many do I need to detect an effect? | `survival` | hazard ratio, event rate, allocation |
| Prospective | | `two-prop` | anticipated rates in both arms |
| Prospective | | `two-mean` | difference, SD, allocation |
| **Retrospective** | Given fixed N, how precise is my estimate? | `auc-single` | expected AUC, target CI half-width |
| Retrospective | Is my N enough to compare two AUCs? | `auc-compare` | both AUCs, correlation, allocation |
| **High-dimensional / big data** | Do I have enough events per predictor? | `epv` | #predictors, target EPV, prevalence |
| High-dimensional / big data | Riley minimum sample size | `riley` | #predictors, expected Nagelkerke R², prevalence |

## Prospective study — forward calculation

This is the only shape that computes N **before** the data exist. Name the mode and its inputs in
Methods; do not back-fill the number after the results are known.

### Survival / time-to-event (log-rank)

Power is driven by the **number of events**, not the number of patients, so an event rate is a required
input (Schoenfeld):

`E = (z₁₋α/₂ + z₁₋β)² / (p₁·p₂·(ln HR)²)`, then `N = E / event_rate`

`p₁`,`p₂` are the allocation fractions. Divide by the *anticipated* event rate over the recruitment
window, and state that rate's basis (prior cohort, registry, or pilot).

### Two-arm rate difference

`n₁ = (z₁₋α/₂·√(p̄(1−p̄)(1+1/r)) + z₁₋β·√(p₁(1−p₁) + p₂(1−p₂)/r))² / (p₁−p₂)²`, `n₂ = r·n₁`

`r` is the allocation ratio n₂/n₁ and `p̄` the allocation-weighted average rate.

### Two-arm mean difference

`n₁ = (z₁₋α/₂ + z₁₋β)²·σ²·(1+1/r) / δ²`, `n₂ = r·n₁`

State whether σ is pooled from prior work or is a conservative assumption. Do not use the observed SD
of the current sample to size the study that produced it.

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

### Single AUC — precision, not power (`auc-single`)

When the aim is to estimate discrimination, size N from the CI half-width `w` using the Hanley-McNeil
standard error:

`Q₁ = AUC/(2−AUC)`, `Q₂ = 2AUC²/(1+AUC)`

`SE = √{[AUC(1−AUC) + (n_pos−1)(Q₁−AUC²) + (n_neg−1)(Q₂−AUC²)] / (n_pos·n_neg)}`

Solve for `n_pos` with `z₁₋α/₂·SE = w`; `n_neg` follows from the case/control ratio. **Prevalence drives
the total**, so state it. The CLI reports positive and negative counts separately — quote both, not just
the total.

### Two correlated AUCs (`auc-compare`)

`Var(Δ) = SE₁² + SE₂² − 2ρ·SE₁·SE₂`, sized against `z₁₋α/₂ + z₁₋β` for `Δ = |AUC₁ − AUC₂|`.

This is a **correlation approximation, not a DeLong variance decomposition**. It is acceptable for
planning; it is not the number a reported paired comparison is tested with (that comes from the analysis,
`{code_modules}\stats`). Say "planned with a correlation approximation" rather than naming DeLong.

## Prediction models — EPV and Riley

Approach 2. Rule of thumb: **events-per-variable 10-15** (development) — still crude.

- Use **Riley et al. minimum sample size** when the journal expects it: targets small optimism,
  precise overall risk, and a calibration slope ~1. For **external validation**, target enough
  **events** (often ≥ 100 events and ≥ 100 non-events) for stable calibration.
- Do not substitute a classical two-group formula.

### EPV floor (`epv`)

`events = EPV × #predictors`, then `N = events / prevalence`.

An EPV of 10 is a **floor, not a power calculation**. If the CLI says 120 events and you have 80, the
design is under-powered no matter what the total N looks like.

### Riley criterion 1 (`riley`)

Riley's four criteria are not interchangeable; the CLI implements **criterion 1 only** (shrinkage):

`n = p / [(S−1)·ln(1 − R²_CS/S)]`, with `S` the target shrinkage (0.9 default)

Nagelkerke R² is converted to Cox-Snell first: `R²_CS = R²_Nag × [1 − (φ^φ·(1−φ)^(1−φ))²]`, where `φ` is
prevalence. Criteria 2-4 (small absolute difference in R², small difference between apparent and adjusted
R², precise residual SD) are **not implemented** — cross-check with `pmsampsize::pmsampsize(type="b")`
before quoting Riley in a protocol, and say which criterion you used.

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
