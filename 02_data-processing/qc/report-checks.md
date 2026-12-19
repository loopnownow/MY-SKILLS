# Report checks (science QC: QCS)

**Class:** QCS (science). Style, typography and voice are **not** checked here; they belong to QCV (`05_manuscript/qc/style-qc/style-qc.md`) and house format (`05_manuscript/advanced/Aitor-format.md` § DOCX typography).

**Evidence rule:** every check must name the artifact it is checked against (data table, model output, results table, source full text). Missing artifact = `UNVERIFIABLE`, never `PASS`. A check with no evidence requirement is not a check.

**Applicability tags:** `[universal]` any study; `[lab default]` this lab's convention, overridable by the design or the owner; `[study-specific]` only when the design or metadata require it; `[optional diagnostic]` run on request, not a gate.

## Part A — Statistical reporting checklist

Use when checking reported Results and Methods against the underlying outputs. Style and typography are out of scope here.

---

### Before submitting: verify each item

#### General
- [ ] All P values reported as exact values when ≤ 0.05 (e.g., P = 0.002), and as comparison when > 0.05 (e.g., P = 0.12 or P > 0.05)
- [ ] CI dash/encoding and decimal places follow house format, not a science rule: `05_manuscript/advanced/Aitor-format.md` § DOCX typography (en dash allowed, U+2212 allowed for signed numbers, no spaces around the dash)
- [ ] All AUCs reported with 95% CI in parentheses
- [ ] Sensitivity, specificity, NPV, PPV all reported as percentages with 1 decimal place
- [ ] Effect sizes reported (OR, HR, RR) with 95% CI when applicable
- [ ] ICC reported with model/type and 95% CI for inter/intra-observer agreement; **ICC > 0.75 is a lab default convention, not a universal cut-off** `[lab default]`

#### Continuous variables
- [ ] Distribution described with the statistic used (mean ± SD, or median (IQR)) and the reason `[universal]`
- [ ] Normality checked and reported (Shapiro-Wilk for small *n*; D'Agostino-Pearson or QQ plot for larger *n*) as **one input, not the test-selection rule** `[universal]`
- [ ] Test choice justified by design (paired vs independent, number of groups, event counts) **and** assumptions checked (independence, variance, distribution); normality alone does not force t-test vs Mann-Whitney `[universal]`
- [ ] Effect size with 95% CI reported next to the test statistic `[universal]`

#### Categorical variables
- [ ] Reported as N (%)
- [ ] Chi-square test for large samples (expected count ≥ 5 in each cell)
- [ ] Fisher's exact test for small samples (expected count < 5)

#### Split wording (body vs Figure 1)
- [ ] Manuscript **BODY** internal split is **training / test** (training set / test set)
- [ ] Figure 1 is the study flowchart read from Materials and Methods (not an enrollment-only figure). Cohort row: **Training Cohort / Test Cohort**, plus **Validation Cohort** only when Methods states an external cohort. Training-set downsampling is not an eligibility exclusion.
- [ ] **External validation** only for an other-hospital cohort; never a same-hospital random split
- [ ] Never `Development set`; never `hold-out` as the test-set name

#### Diagnostic performance
- [ ] AUC of X (95% CI: X-X) reported for training and test whenever a test set exists `[universal]`
- [ ] ROC curve AUC with 95% CI (`95% CI: X–X`; en dash or ASCII hyphen, no spaces; Unicode minus U+2212 also allowed for signed numbers)
- [ ] AUC comparison by a stated method (DeLong, or a named paired bootstrap); DeLong is not the only valid method `[universal]`
- [ ] Optimal threshold reported (typically Youden index; disclose per split)
- [ ] Sensitivity + specificity + PPV + NPV at threshold
- [ ] Calibration: calibration plot + calibration-in-the-large / slope; Hosmer-Lemeshow P is one signal only, and **a non-significant P alone is not "good calibration"** (binning- and power-dependent) `[universal]`
- [ ] DCA: net benefit across a plausible threshold range, **only when a decision threshold/utility is pre-specified**; without pre-specified utility it stays an optional diagnostic `[study-specific]`

#### Radiomics-specific
- [ ] Narrative states the modelling pipeline actually used (feature selection, model, validation); LASSO + nomogram is a **lab default template**, not a required narrative `[lab default]`
- [ ] When LASSO is used: lambda selection stated (e.g. 10-fold CV on the training set); do not describe it as nested CV unless nested CV was run `[lab default]`
- [ ] Number of features before and after selection both stated
- [ ] Rad-score formula in prose (no LASSO-feature table)
- [ ] Training **and** test AUC of X (95% CI: X-X) both reported
- [ ] Feature stability reported if attempted (state the ICC or CV threshold used; `ICC or CV < 10%` is a lab default) `[lab default]`

#### Survival analysis (when applicable)
- [ ] HR (95% CI) reported, not just P value
- [ ] Kaplan-Meier curves with log-rank P value
- [ ] Cox multivariate: covariates listed, HRs all reported

#### Metabolomics-specific
- [ ] Multivariate model type stated (sPLS-DA, PLS-DA, OPLS-DA)
- [ ] VIP threshold stated (lab default: VIP > 1.0) `[lab default]`
- [ ] Metabolite changes: direction (increase/decrease) + group comparison explicit
- [ ] Enrichment analysis: database cited (KEGG, MetaboAnalyst)
- [ ] Pathway names italicized if gene names involved

---

### Common statistical errors to correct

| Error | Correction |
|---|---|
| "P < 0.05" for all significant results | Report exact P (P = 0.003) |
| "Wilcoxon test" | "Wilcoxon signed-rank test" (paired) or "Mann-Whitney U test" (unpaired) |
| "95%CI: 0.80-0.93" | "95% CI: 0.80–0.93" (en dash or ASCII hyphen, space after `%`; Unicode minus U+2212 also allowed for signed numbers) |
| "AUC=0.86" (one set only) | "AUC of X (95% CI: X-X)" in training **and** test |
| Missing normality justification | Add Shapiro-Wilk result or note |
| HR/OR without CI | Always add "(95% CI: X-X)" |
| Per-unit OR on a proportion-scale predictor (0-1) whose observed range is far below 1 | Report the OR per a stated increment the data supports ("per 10% increase" / "per 1 SD"); a "per 1.0" OR is a 0-to-100% extrapolation, not a clinical effect |
| SD vs SEM confusion in figure legends | Clarify: "error bars represent SD" or "error bars represent SEM" |
| "Significant difference" without test | Name the test and report statistic |
| p value without effect size | Add Cohen's d / AUC / OR depending on context |
| "Missing values were imputed" + a CI, with no imputation count | Say single or multiple; for multiple give m and "combined using Rubin's rules" |
| "MICE" / "multiple imputation" but the numbers came from one completed table | Rewrite: that is single chained imputation; do not claim MI |
| "Pooled AUC (95% CI)" from Rubin's rules | Rubin does not cover a pipelined metric; report the mean across imputations with its range |
| Imputation described without saying it was fit on training data only | Fit on train, transform test; any other order leaks |

---

### Software citation templates

- R: *"R software (version X.X; R Foundation for Statistical Computing, Vienna, Austria)"*
- Python: *"Python (version X.X; Python Software Foundation)"*
- pyradiomics: *"pyradiomics (version X.X; https://pyradiomics.readthedocs.io)"*
- ITK-SNAP: *"ITK-SNAP (version X.X; www.itksnap.org)"*
- SPSS: *"SPSS Statistics software (version X.X; IBM Corp., Armonk, NY, USA)"*
- MedCalc: *"MedCalc Statistical Software (version X.X; MedCalc Software, Ostend, Belgium)"*


#### Stats consistency audit (reported numbers)
- [ ] Table 1 continuous means checked against N where GRIM applies — see `report-checks.md` (this file)
- [ ] In-text NHST lines (t/F/chi-square/r) recomputed or flagged vs reported *P*
- [ ] HR/OR/RR 95% CI directionally consistent with reported *P*
- [ ] Raw assay tables (if in scope) pointed to `02_data-processing/advanced/table-signals.md`, not handled only here
- [ ] **stat_vs_threshold** — printed *t*/*F*/*z* meets the stated voxel-wise or cluster-forming threshold
- [ ] **correlation_implied_n** — *n* implied by *r* and *P* matches the stated analysis *n*
- [ ] **multiplicity_disclosure** — ROI or voxel correlation family names a correction or an exploratory label
- [ ] **relative_denominator** — "relative" / normalized measures name the denominator and the units
- [ ] **no_confirmatory_p_same_cohort** — selection + threshold + group test on one cohort is not written as a confirmatory *P*
- [ ] **nested_roi_collinearity** — nested ROIs are not treated as independent tests
- [ ] **score_transform_identity** — a score that transforms one metric says so
- [ ] **cutoff_vs_included_distribution** — included-group median, Q1, and minimum sit on the included side of the cutoff
- [ ] **iqr_scale_sanity** — IQR lies inside the instrument range
- [ ] **sister_paper_p_reconciliation** — conflicting *P* on the same biomarker across sister papers is flagged, not averaged
- [ ] **or_unit_extrapolation** — a per-unit OR sits inside the predictor's observed range; otherwise a rescaled OR for the reported increment is stated


---

### Part B — Stats consistency (reported results)

## Stats consistency (reported results)

Use when polishing or reviewing **already reported** numbers (Table 1, NHST lines, HR/OR with CI).
Raw measurement tables → `02_data-processing/advanced/table-signals.md`.

### Division of labor

| Mechanism | Owns |
|---|---|
| G-FACT (00) | Pipeline number drift across 02→05→06 |
| This note | Academic reporting consistency signals |
| `02_data-processing/advanced/table-signals.md` (02) | Raw measurement tables |
| Part A of this file | Lab statistical reporting items; style/format out of scope (QCV) |
| `05_manuscript/qc/style-qc/style-qc.md` | Style/voice report (QCV, soft; S4 only) |
| `05_manuscript/qc/manuscript-local-qc.md` | Writing actions for the same check ids |
| `06_review/qc/cross-manuscript-qc.md` | Review: annotate conflicts; do not invent numbers |

### Checks

#### GRIM / Table 1 mean vs N
- See skill-library extract / scrutiny: https://github.com/lorenz-walthert/scrutiny
- Flag means that cannot arise from integer sum / N at the reported decimals
- Integer-sum models only; not every continuous physical mean
- Skip GRIM when the reported mean is not from integer or fixed-step scores, when N is missing, or when the reported decimals cannot be recovered.
- GRIMMER checks a reported SD against the same integer-sum and decimal conditions. Skip it when the variable is continuous and not quantized, or when SD or N is missing.
- SPRITE looks for a discrete reconstruction consistent with the reported mean and SD. A feasible reconstruction does not show that the source data are real. Skip SPRITE when the scale bounds or the item count are unknown.
- Write the skip reason. Do not treat a skipped check as a pass, and do not treat a failed applicability check as misconduct.

#### NHST vs reported p
- Upstream: https://github.com/hplisiecki/statcheck_python
- Consistency error: statistic and p disagree
- Decision error: significance call flips after recompute

#### Effect size 95% CI vs p
- Log-scale SE ≈ (ln U − ln L) / (2×1.96); Z ≈ ln(effect)/SE
- Signal if CI crosses null while p is called significant (or magnitude mismatch)
- Rounding / one-sided / adjusted p can explain mild gaps

#### Effect-scale extrapolation (`or_unit_extrapolation`)
- `ln OR` is linear in the increment, so `OR(Δ) = OR(1)^Δ` and both CI endpoints take the same power; state the rescaled value for an increment the data supports.
- Flag when: the predictor is a proportion or fraction (0-1), the printed unit is 1.0, and the observed range is far smaller (worked case: KI67 stored 0.00-0.40); the CI spans two or more orders of magnitude; the same predictor's estimate moves by 2x or more between the univariable and the adjusted table; or that slope's SE is several times the SE of the other terms in the same table.
- Meaning: a sparse or near-monotone upper tail, or a unit the data cannot support. The raw per-unit number is not reportable as an effect size.
- Evidence: the landed results artifact table (number SSOT) plus the predictor's raw range and level count.
- Convention and fix live in `02_data-processing/advanced/analysis/pipeline.md` § Effect scale; sparse-events alternative in `02_data-processing/base/stats-analysis/references/test_selection_guide.md` (rare events: exact logistic or Firth).

#### Optional batch p-curve
- Pile-up of significant p near 0.04-0.05 is a selective-reporting **risk signal** in a batch
- Not a default gate for a single small study

#### Statistic vs threshold (`stat_vs_threshold`)
- A printed *t*, *F*, or *z* must meet the voxel-wise or cluster-forming α named in Methods at the stated df
- A statistic that only reaches a looser α contradicts the threshold sentence
- Flag both loci. Do not replace either number. A critical-value note in a comment is an estimate

#### Correlation *n* (`correlation_implied_n`)
- Recompute the two-sided *P* from the reported *r* (or ρ) and the stated analysis *n*
- *t* = *r* √((*n*−2) / (1−*r*²)), df = *n*−2. Disagreement beyond rounding means that *n* is not the analysis *n*
- The enrollment *n* of one group is not automatically the correlation *n*
- Flag. Do not invent a complete-case *n*

#### Multiplicity (`multiplicity_disclosure`)
- Many ROI-wise or voxel-wise correlations need a named family and a named correction, or an explicit uncorrected / exploratory label
- Silence is a fail. Do not run a correction the paper did not run

#### Relative units (`relative_denominator`)
- "Relative", normalized, ratio, or scaled measures name the denominator (global mean, reference region, or the real divisor) and the units
- An undefined denominator is not interpretable. Do not guess it from the variance

#### Circular analysis (`no_confirmatory_p_same_cohort`)
- Feature or ROI selection, threshold selection, and the group or performance test on the same participants, without nested CV or a bootstrap optimism correction, do not support a confirmatory *P*
- Report the *P* as descriptive / apparent
- Nested CV is not a lab default (`pipeline.md`). Do not write that it was run unless the user confirms it
- Do not invent an adjusted *P*

#### Nested ROIs and score identity (`nested_roi_collinearity`, `score_transform_identity`)
- A parent region and its subregions in one model or one uncorrected family are dependent. Name that
- A score that is a linear (or other) transform of a single metric is that metric under a new label. State the transform. It is not a second biomarker

#### Inclusion vs scale (`cutoff_vs_included_distribution`, `iqr_scale_sanity`)
- Median, Q1, and minimum of an included group must fall on the included side of the entry cutoff
- IQR (Q3−Q1) must lie inside the instrument's possible range
- Flag the contradiction. Do not rewrite the cutoff or the quartile

#### Sister-paper *P* (`sister_paper_p_reconciliation`)
- The same biomarker and contrast with a conflicting *P* across related papers is a conflict to annotate
- Do not average *P* values. Reconciliation text belongs to 05; the review comment belongs to 06

### Into 06

Self-review / peer-review: cite this note; do not restate algorithms in 06.
Runnable helpers stay with Loopnow/Build — not A repo scripts.
On conflict, annotate only. Never invent the replacement number.


Cross-manuscript / sister-paper: `06_review/qc/cross-manuscript-qc.md`.
Manuscript local QC: `05_manuscript/qc/manuscript-local-qc.md`.
Style/voice QC report: `05_manuscript/qc/style-qc/style-qc.md`.
