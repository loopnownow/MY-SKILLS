---
name: "stats-analysis"
domain: "02_data-processing"
trigger: ["选检验", "Mann-Whitney", "t-test", "Bayesian", "回归实现", "statsmodels"]
inputs: ["outcome_type", "n_groups", "paired_flag", "normality"]
outputs: ["named_test", "model_notes"]
tools: ["decision_tree"]
quality_control: "two independent groups + continuous non-normal -> Mann-Whitney U"
owner: "02_data-processing/base/stats-analysis/MODULE.md"
---

trigger is documentation only; not independently discoverable.

# Statistical test selection (plus Bayesian / assumption notes)

Contract only for stats-analysis: scope, bans, phase names, and pointers. The house working method and the revision authority live in `02_data-processing/advanced/analysis/stats-analysis-digest.md`; pack data (`references/`) stays beside it as data.

Choose an appropriate test and check the assumptions that justify it. This pack does **not** teach sample-size/power (use `calc-sample-size`) or calibration / DCA / external validation (use `model-evaluation`).

Lab stats policy stays in `02_data-processing/advanced/analysis/`.

Do not start formal tests until `ref/design-study.md` exists and `ref/design-lock.md` has been owner-accepted (see `03_research/base/design-study/` pre-stats lock). If the lock is missing or unaccepted, stop and return to `design-study`.

Do not start formal tests until the pre-stats structural hygiene note / workspace review ledger exists and 00 S2 for that pass has completed (standard: `02_data-processing/qc/pre-stats-table-hygiene.md`), or the table is documented as `NOT_APPLICABLE` (for example imaging-only or score-only packets with no clinical table). Keep the design-lock requirement above.

## When to use

- Which test matches the outcome, grouping, pairing, and normality?
- What to do when an assumption fails (Welch, non-parametric, transform)
- How to report the chosen test (test, assumption check, effect size, CI; house wording in `05_manuscript/advanced/Aitor-format.md`)
- Bayesian re-analysis, priors, credible intervals, or a reviewer Bayesian sensitivity check (allowed when pre-specified; report priors, ROPE and sensitivity)
- Running the in-pack assumption-check helper

## Open these files

| File | Open when |
|---|---|
| [references/analysis-workflow.md](references/analysis-workflow.md) | Analysis mode, HTML result contract for 05, sample-flow records, feasibility statuses |
| [references/test_selection_guide.md](references/test_selection_guide.md) | Choosing the test |
| [references/analysis-plan.md](references/analysis-plan.md) | Planning an analysis: first questions, task→route table, leakage order, feature selection, metric minima |
| [references/diagnostic-accuracy.md](references/diagnostic-accuracy.md) | Sensitivity/specificity/PPV/NPV, proportion CIs, paired McNemar, clustered lesions |
| [references/survival-analysis.md](references/survival-analysis.md) | Time-to-event endpoint, Cox/PH, C-index, competing risks, cut-point policy |
| [references/agreement-mrmc.md](references/agreement-mrmc.md) | Kappa/ICC/Bland-Altman and reader-study MRMC |
| [references/high-dimensional.md](references/high-dimensional.md) | Features ≫ samples: multiplicity, optimism, leakage, batch effects |
| [references/clin-column-roles.md](references/clin-column-roles.md) | Which clinical / ID / name / date / reader columns hook to skip, remove, or reader keys |
| [`../clean-data/references/main-workbook-format.md`](../clean-data/references/main-workbook-format.md) | Confirm the project-root workbook and `settings.ini` I/O keys match before formal tests |
| `{CODES}\tools\stats-analysis\assumption_checks.py` | Programmatic normality / variance / outlier checks |

Power / effect-size planning - `../calc-sample-size/references/effect_sizes_and_power.md`.

## Quick reference

Choose by design first (outcome type, grouping, pairing, events per variable), then check assumptions; normality is an input, not the decision rule. Full decision guidance: `02_data-processing/base/stats-analysis/references/test_selection_guide.md`. Report the test, the assumption check, and the effect size.

## Assumption rule

Always state which assumptions were checked and what was done if they failed. Mild normality
violations with n > 30 per group may still support a parametric test; otherwise use the
non-parametric alternative or Welch variants. Assumption theory and remedy tables are general statistical knowledge and are not restated here; ask a statistician before departing from the pre-specified plan.

## Model-to-effect-size wording

- Logistic regression, including cross-sectional and case-control designs, reports odds ratios (OR). Use higher/lower odds wording, not risk, relative risk, risk ratio, RR, risk of, increased risk, or risk percentages.
- Cox regression reports hazard ratios (HR).
- Risk ratios (RR) are allowed only for a cohort study or trial that truly estimates risk with a defined time denominator or risk set. Cross-sectional and denominator-free studies must not use risk wording or present OR as RR.
- Keep the effect measure and wording consistent across the Abstract, Results, Discussion, Conclusion, table notes, figure legends, figure text, and internal reports. Never relabel OR as RR. Hard gate: `{RULES}\projects\manuscript-docx.md` §M6. Report-only scan: `{CODES}\tools\checks\check_effect_size_wording.py`.

The checker lives in `{CODES}\tools\stats-analysis\`.

Import the helper from `{CODES}\tools\stats-analysis\assumption_checks.py` (module name `assumption_checks`).

## Handoffs

- Radiomics / clinical / Combined modeling funnels - `radiomics`
- n / power / Riley - `calc-sample-size`
- Calibration / DCA / external validation - `model-evaluation`
- Plots - `plot-figures`
- Missing values found during analysis - `../clean-data/impute/` (analysis-time policy: impute and record; ask if large-area)
