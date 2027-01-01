# Manuscript-number checkability (lab-ref-ranges)

Use: when writing or reviewing, check whether the dependent variable can be checked against the library. This is **not** clinical decision support and does not replace the institutional LIS or a physician's judgement. Never use this library to auto-rewrite manuscript numbers.

## Workbook contract

Workbook SSOT: `{lib_root}\_lab-ref-ranges\lab-reference-ranges.xlsx`, consistent with `schema.yaml`. Six sheets: `01_query` / `02_alias_map` / `03_sources` / `04_gaps` / `05_dictionary` / `06_qc_rules`.

- `record_id` pattern: `^(LAB|CLN|PTH)\d{2}-\d{2}([a-z0-9-]*)?$`.
- Enums: `category` = lab|clinical|pathology|score; `context` = ri_normal|cohort_control|cohort_disease|study_cutoff|path_category; `population` by region or `unspecified`; `confidence` = quoted|mapped|lit_filled|gap; `source_tier` separates the manuscript, papers, site protocols, guidelines and the literature; `check_role` = unit_guard|physio_ceiling|claim_crosscheck|display_only.
- `01_query` column groups: identity and aliases, context, nullable numeric values (mean / quantile / interval / cutoff), provenance and QC.
- Resolve aliases before matching (`alias-map.tsv`).
- A public-guideline source mapping only maps a standard number onto a set of `canonical_id`; a locus that still needs confirmation stays a gap, and nothing is invented.

Failure codes (comments only, no manuscript edit): `LAB-RI-MISMATCH` / `LAB-UNIT-MISMATCH` / `CN-R-UNPROVENANCED` / `LAB-PHYSIO-SOFT` / `LAB-EXTREME-REVIEW` / `LAB-CONTEXT-CONFUSED`.

Rebuild-script pointer (MY-CODES `tools\lab-reference\`): extract mentions → rebuild the workbook. When in use, filter by `canonical_id` × `context` × `population` × `confidence`. Prefer local or home-country rows; use the corresponding row only when the manuscript cites a Western guideline. Chinese and Western intervals must sit on separate rows; never overwrite a home-country row with a Western value.

## Context re-classification

- A Table-1 description carrying a mean / median / SD / IQR → `cohort_*`, not `study_cutoff`.
- Keep `study_cutoff` only for a true dichotomy (an inequality threshold, or wording such as 「阈值 / 截断 / 诊断标准」).
- Pathology categories default to `path_category` (except where an explicit IHC percentage threshold is given).
- A control or healthy keyword → `cohort_control`; otherwise default to `cohort_disease` (rows may be split by hand).

A missing interval goes into `04_gaps`. With no institutional interval, keep the gap. A site-protocol extract is stored only after the owner approves it and only after de-identification. Never put a PHI-bearing LIS export into the site seat.

## Cautions

- **Never invent** an interval or a descriptive statistic. A blank plus `04_gaps` beats a fake number.
- A hard gate must not block a merge merely because a reference interval disagrees, with no manual override path.
- Do not treat a cohort Table-1 descriptive statistic as an institutional reference interval, and do not treat an author's dichotomy threshold as an LIS interval. That is a process failure (`LAB-CONTEXT-CONFUSED`), not a reason to change numbers.
- The workbook, the mention list and the extraction log are data bodies; this skill extracts no values and no manuscript filenames.
