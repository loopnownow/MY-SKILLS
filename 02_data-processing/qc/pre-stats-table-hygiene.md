# Pre-stats table hygiene (02 qc — standards only)

**Owner:** `00_orchestrator` at Gate (S2). Specialists do not self-invoke this file or self-declare a pass.
**When:** after `clean-data` and before `stats-analysis`, on clinical / tabular data that need structural hygiene.
**NOT_APPLICABLE:** imaging-only or score-only tables with no clinical lab/tabular hygiene need — document the reason; never a silent pass.
**Repair owner:** Loopnow / `clean-data`.
**This file is a gate standard, not a fix recipe.** First-pass execution stays in `02_data-processing/base/clean-data/MODULE.md`.

Workbook location, sheet names, and ini `INPUT` / ID alignment are prepared in `clean-data` per `02_data-processing/base/clean-data/references/main-workbook-format.md`; they are not this gate. Sample-flow and source-file read-only rules: `02_data-processing/base/stats-analysis/references/analysis-workflow.md` §2. Feasibility statuses in that file are not a new Gate id.

Lab reference-interval comparison is **not** in this gate. That review is advanced + existing Hook C / UU-4: `02_data-processing/advanced/lab-ref-review.md` and `{lib_root}\_lab-ref-ranges\qc\gate-hooks.md`.

## Must-check (PTH)

| Id | Check | Fail → |
|---|---|---|
| PTH-1 | Missingness inventory is present and extends the `clean-data` missingness pass (including implicit tokens such as 未查 / 空 / `.`); do not treat a second competing missingness system as evidence | Loopnow / `clean-data` |
| PTH-2 | Column dtype / format / unit / codebook uniformity has been reviewed (mixed number/text, mixed date formats, units inside cells) | Loopnow / `clean-data` |
| PTH-3 | Structural plausibility flags have been reviewed (impossible values only: negative age, a proportion >100%, impossible dates). Do not require laboratory RI cutoffs here | Loopnow / `clean-data` |
| PTH-4 | No silent repairs: the review did not silently impute, drop rows, or coerce types to tidy the table | Loopnow / `clean-data` |
| PTH-5 | Workspace review ledger rules respected: do not re-review data already reviewed in that ledger; if there has been manual correction, re-review only the corrected portion | Loopnow / `clean-data` |

Ledger default: project `ref/review/pre-stats-hygiene-ledger` (table or TSV; do not pre-create an empty file). Evidence table columns: column, issue type, n/examples, blocking or not. This ledger is not `ref/review/issue-ledger.yaml` and not the `clean-data` disk-cleanup ledger.

**PASS:** PTH-1–5 clean or commented, with `Evidence_required`.
**FAIL:** a required check is missing, silent repair is found, or ledger re-review rules were broken → Loopnow / `clean-data`.

When a data problem is found, stop before formal statistics and require one manual review by the owner. Do not require a default second manual review. The assistant must not change the value. The assistant may give a suggestion, explain what is unreasonable, and note what needs attention. Missing-value imputation stays under `clean-data` `impute/` and is not a silent correction of a flagged problem.
**UNVERIFIABLE:** required evidence is missing — never a silent PASS.
**NOT_APPLICABLE:** out of domain, with a one-line reason.

A check without `Evidence_required` cannot pass.
