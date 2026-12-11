# Peer-review comments: reference-interval and unit hooks

This lane takes only 「审稿评论怎么出」 and does not restate the workbook column contract of `self-review` (see that skill's `lab-ref-audit.md`). This library serves only 「文中声称的参考区间 / 单位 / 截断是否可压」; the output is a comment, not diagnostic advice. Do not insert knowledge-base numbers into the body.

## Wording and usable rows

- Applicable language clues: 「normal range」, 参考区间 / 参考范围 / 正常值, or a stated unit for the indicator.
- Rows usable with confidence: `context=ri_normal` and `confidence` quoted or lit_filled; with only a `gap` row, `NOT_APPLICABLE`.
- The comment should cite the `record_id`, state the population and assay-method caveats, and quote the manuscript sentence.

## Process

1. Resolve with the alias table first, then match against the query table.
2. Hook A (integrity / fact pre-check): the claimed interval or unit agrees with the same-unit reference limits in the knowledge base, or the manuscript gives a checkable guideline / protocol source → pass; otherwise comment `LAB-RI-MISMATCH` or `LAB-UNIT-MISMATCH`.
3. Hook B (claim-number alignment): 「正常为 X–Y」 must have a knowledge-base `record_id` or an external source; 「截断为 X」 must match the direction + value + unit of the `study_cutoff` row. Otherwise comment `CN-R-UNPROVENANCED` and ask the author to supply the source, or to state that this is a study dichotomy and not an institutional reference interval.
4. A Table-1 mean±SD / median [IQR] counts as a cohort description only and needs no reference interval. A pathology grade label follows `path_category` and is display-only.
5. After detection, only name the locus and leave a comment; a human makes the manuscript edit.

## Cautions

- Not clinical decision support; do not write a review comment as treatment advice or a fraud allegation (a physiological soft ceiling is an audit hint only).
- When the method is unknown and the rows depend on a method stratum, mark it `NOT_APPLICABLE`; do not force a verdict.
- The same `NOT_APPLICABLE` rule holds when an imaging surrogate is mislabelled as a laboratory indicator.
- Do not paste the whole self-review schema again in this lane.
