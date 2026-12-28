# Cross-manuscript QC (standards checklist; gate authority = 00)

Related checklist: `05_manuscript/qc/manuscript-local-qc.md`.
**Gate / scoring authority:** `00_orchestrator` (G-06). Standards checklist invoked by 00; Lee executes comments but does not self-certify.
**Owner (file seat):** `06_review` (checklist body); gate pass/fail = 00.

---

---
name: cross-manuscript-qc
owner: 06_review
audience: Lee
role: review
order:
  - statement_consistency
  - data_consistency
on_number_conflict: annotate_only
journal_language: en
user_summary_language: zh
runs_checks_from: 05_manuscript/qc/manuscript-local-qc.md
---

## Cross-manuscript and pre-submit QC (Lee)

Load on every pre-review and peer-review, after `06_review/advanced/review.md`. Journal-facing envelope stays English (`06_review/advanced/review.md`). The reason inside the Word comment stays Chinese, after the source tag. A user-facing pre-review summary stays Chinese. Do not swap that split.

call/require 03 citation-verify — do not self-certify lit (`03_research/advanced/verify-refs.md`). Lee does not skip it and does not sign the claim→ref table. Literature accuracy is joint with Victor. Statement consistency still comes first, then data consistency.

Ownership: see `00_orchestrator/references/ownership-contract.md`.

Run **statement consistency first** (the manuscript agrees with itself), then **data consistency**. Check ids and writing actions are the list in `05_manuscript/qc/manuscript-local-qc.md`. Statistical definitions are in `02_data-processing/qc/report-checks.md`.

When 02 has already written table signals or report checks, 06 reads that result. Keep each signal, its applicability note, and its skip reason. Do not rerun an inapplicable check, and do not turn a 02 signal into a misconduct verdict.

**Data conflict:** annotate every locus. Do not invent *n*, *P*, *t*, cutoff, quartile, overlap count, or a corrected statistic. Do not pick which of two printed numbers is right. A back-calculation in the comment is labeled an estimate and does not enter the manuscript.

### Order

1. Statement consistency (`06_review/advanced/review.md` §2).
2. Data consistency inside this manuscript (§3 there, plus the classes below).
3. Sister-paper cohort risk (this file).
4. Circular analysis and score identity.
5. Process language and placeholders, including figure legends.
6. Citation hygiene.
7. Integrity stop. Do not quiet-fix.

### Sister papers

Treat papers as related when they share a hospital, a scanner, or an ethics approval, or when the user names them as a set.

#### overlap_statement_and_citation

Each related paper needs an explicit overlap sentence (none, partial, or not yet quantified) and a citation of the other paper. Absence is a Major comment: split publication is unexplained. Ask for the sentence. Do not invent who was shared.

#### shared_table_sample_overlap

The same table (same cells) in two manuscripts is a Major until overlap is stated. Ask the authors to say whether the samples are the same participants. Do not assume independence.

#### sister_paper_p_reconciliation

The same biomarker and contrast with a conflicting *P* or effect across sister papers is a Major. Ask for a reconciliation note (different *n*, covariates, threshold, or subset) or an admission that the conflict is unresolved. Do not average the *P* values. Do not replace one paper's *P* with the other's.

### Same-family exclusion comparison

This comparison is part of QC-SIS. It is not a new fine id.

- **Family code.** Identify the family by the `family` value in `_diseases.csv`, not by the author short code in front of the project name.
- **Comparison range.** Other projects of the same family in `drafting`, `pre-submit`, and `reviewing`, and closed projects of that family in the family library.
- **Same batch first.** Decide whether the projects used the same batch of data before comparing exclusions. Prefer a source relationship the projects already recorded, then align case IDs. When the ID spellings differ, use only an ID crosswalk that the project already has. Do not match cases by name. If the cases cannot be aligned, state that the same batch cannot be confirmed, and do not compare exclusions.
- **Where exclusions come from.** `EXCLUDE_IDS`, `EXCLUDE_ROW`, and the exclusion file in `settings.ini`; the `exc` column of the main table; exclusion lists under `ref`; and cases that are in the shared source but are no longer in the analysis table. The `exc` column in `false_classification.xlsx` is a model misclassification list. Do not treat it as a cohort exclusion.
- **Shared cases only.** Compare only the cases confirmed to be shared. Report a case that one project excluded while the other still keeps it in the analysis set, and report a shared case whose exclusion reasons differ. Different sample sizes are not a mismatch when the excluded cases are the same. The same sample size is a mismatch when the excluded cases differ.
- **Roughly the same.** The common exclusions on the shared cohort should agree. A study-specific exclusion may differ, including poor image quality for one modality, a missing endpoint label, or a separate external-center or subgroup rule, when the exclusion reason or that study's design shows this. List those separately. If a difference cannot be shown to be study-specific, report it to 城城 and do not make the exclusions equal.
- **Check and report only.** Full QC and lean QC only write comments. Do not copy exclusions from one project to another, and do not change data.
- **Lean QC.** Lean QC runs this comparison only when the hand edit touched inclusion or exclusion, sample size, an exclusion list, or the analysis data (`00_orchestrator/workflows/qc-only.md`, lean branch).
- **No comparison.** If the family has only one project, or shared data cannot be confirmed, say that there is no horizontal exclusion comparison, and run the existing QC.

### Inside one manuscript

Use the check ids in `05_manuscript/qc/manuscript-local-qc.md`. Review actions:

| Id | Review action |
|---|---|
| stat_vs_threshold | Major if the printed statistic cannot meet the named voxel or cluster threshold. Point at both sentences. Do not replace either value. |
| correlation_implied_n | Major if *r* and *P* imply an *n* other than the stated analysis *n*. Ask which *n* was analyzed. |
| multiplicity_disclosure | Major when many ROI or voxel correlations omit both a correction and an exploratory label. |
| relative_denominator | Major when a relative measure has no denominator. Ask for the divisor and the units. |
| no_confirmatory_p_same_cohort | Major when selection, thresholding, and the group test share one cohort and the *P* is written as confirmatory. Ask for descriptive wording, or for nested CV / bootstrap if it was actually run. Do not write a nested-CV sentence the lab did not run. |
| nested_roi_collinearity | Major when nested ROIs are treated as independent tests. |
| score_transform_identity | Major when a score is an unnamed transform of one metric, or is tested as a separate biomarker. |
| pipeline_tokens_banned | Minor in one legend, Major if pipeline tokens remain in the body the authors call final. |
| source_attribution_banned | Minor. Delete "as stated by the source" and its cousins. The fact stays; the hedge goes. |
| placeholder_and_internal_labels_banned | Major. 待补, TBD, XX, and internal labels such as 标签未与方案核对 do not survive in the body. |
| agent_disclaimer_and_incomplete_claims_banned | Major. Disclaimer / CYA / 未做-class hedges do not survive in the body (AL-5). Word comments only, and the comment **must** include suggested replacement text. See `disclaimer-comment-only.md`. |
| repeated_disclaimer | Minor unless the same caveat is doing the work of a missing analysis. Keep one copy; prefer comment-only per AL-5. |
| empty_retrieval_and_scan_placeholders | Major. Empty queries and missing scan parameters are unfinished Methods. |
| cutoff_vs_included_distribution | Major when an included group's median, Q1, or minimum falls on the excluded side of the entry cutoff. |
| iqr_scale_sanity | Major when IQR exceeds the instrument range or contradicts the cutoff. |
| consecutive_same_cite | Minor. Cite once unless the next sentence adds a distinct claim. |
| claim_matches_source | Major when the sentence asserts something the cited work does not claim. Dual plan per `06_review/base/peer-review/references/review-envelope.md` §4.7. |
| no_unverified_cross_copy | Major. An author list or DOI copied from a sister manuscript is unverified. |
| year_volume_from_source | Major if a year or volume was changed without a source check. Ask to verify. Do not supply the "correct" year from memory. |

Voice and structure checks (paragraph lock, Intro opening citations, split names, "framework" wording) are **QCV**, not science: they live in `05_manuscript/qc/style-qc/style-qc.md` and run only at S4. This review re-runs the science ids above; it does not score voice.

### Comment shape

English envelope line: locator, defect, Please-request (`06_review/advanced/review.md` §4.9). Chinese reason in the Word comment after the source tag. `cannot_invent` when the fix needs a number the files do not contain.
