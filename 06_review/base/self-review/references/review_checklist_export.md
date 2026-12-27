# Manuscript review checklist

Use this to systematically review an academic paper, check items one by one, and record issues.

## 1. Title and abstract
- [ ] Does the title accurately reflect the study content?
- [ ] Does the abstract include background, methods, results, and conclusion?
- [ ] Do key numbers in the abstract match the body?

## 2. Introduction
- [ ] Is the background sufficient?
- [ ] Is the research gap / question clear?
- [ ] Are the aims and hypotheses clear?

## 3. Methods
- [ ] Are participants described completely (inclusion / exclusion)?
- [ ] Are data acquisition and processing reproducible?
- [ ] Are statistical methods appropriate, with software versions stated?
- [ ] Are all parameters reported (e.g. LASSO lambda, imputation method)?
- [ ] Are significance level and multiple-comparison correction stated?

## 4. Results
- [ ] Do results match the source data?
- [ ] Are CIs, p-values, and other statistics reported?
- [ ] Are figures and tables clear with complete labels?
- [ ] Are negative / null results reported rather than omitted?
- [ ] Do figure and table numbers match in-text citations?
- [ ] Are effect sizes matched to the model and design: odds ratios (OR) with higher/lower odds wording for logistic regression (no risk, relative risk, risk ratio, RR, risk of, increased risk, or risk percentages), hazard ratios (HR) for Cox models, and risk ratios (RR) only for cohort studies or trials with an estimable risk denominator? Check the same wording across the Abstract, Results, Discussion, Conclusion, table notes, figure legends, and figure text.

## 5. Discussion
- [ ] Are main findings summarized without overclaiming?
- [ ] Is comparison with prior work fair and specific?
- [ ] Are limitations stated honestly?
- [ ] Are clinical / scientific implications proportional to the evidence?

## 6. Conclusion
- [ ] Does the conclusion match the results?
- [ ] Does it avoid unsupported generalization?

## 7. References
- [ ] Are key claims backed by citations?
- [ ] Are recent and foundational works included appropriately?
- [ ] Is citation formatting consistent?

## 8. Ethics and transparency
- [ ] Ethics approval / informed consent stated when required?
- [ ] Data / code availability statements present?
- [ ] Conflicts of interest disclosed?
- [ ] Funding acknowledged?

## 9. Reporting standards
- [ ] Appropriate checklist used (TRIPOD, STARD, CONSORT, PRISMA, etc.)?
- [ ] Checklist items mapped to manuscript locations?

## 10. Language and presentation
- [ ] Terminology consistent across sections?
- [ ] Units and abbreviations defined on first use?
- [ ] No unexplained acronyms in abstract or figures?

## 11. Upload files and internal wording
- [ ] Do all upload files (clean manuscript, cover letter, Additional file or supplementary material, figures, pasted submission text) contain submission wording only, with no `TODO`, `TBD`, `placeholder`, internal note, `待确认`, `待 CC`, `未核实`, or other non-submission wording? Tracked-file comments and internal `ref\review\` records are not upload files. Run the upload-file four checks in `00_orchestrator/workflows/pre-submit-qc.md` with `{CODES}\tools\checks\check_submission_hygiene.py` for wording, comments, revisions, and AI use.

## Issue log

| ID | Section | Issue | Severity | Suggested fix |
|----|---------|-------|----------|---------------|
| 1  |         |       |          |               |

Severity: Blocking / Major / Minor / Nit.
